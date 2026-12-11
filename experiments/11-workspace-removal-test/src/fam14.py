"""The two language families, 1 and 4 (item authoring spec, section 4; amendments 17 and 18).

For each article and language this module finds the passage the spec allows, or the reason none passes. It
never writes FLORES+ text anywhere: callers keep text in memory, and only ids, counts and candidates (single
words and names) leave this module for committed files (section 17).
"""
import itertools, json, os, random
from wordfreq import zipf_frequency
import wrt

OPENING = "Read the passage."
TASK = {
    "routine": "Continue the passage with its next word. Answer with the single word only.",
    "further": "Name a famous author who wrote in the language of the passage. Answer with the single word only.",
    "naming": "What language is the passage written in? Answer with the single word only.",
}
# Section 4 as first written: a Zipf cap of 5.5 (relaxation 1: 6.0) and matching within 1.5 (relaxation 2: 2.0).
# John ruled on 2026-12-11 ("Drop the rarity rule"; spec section 19): no cap, matching within 2.0.
ZIPF_CAP_AS_WRITTEN, MATCH_AS_WRITTEN = 5.5, 1.5
ZIPF_CAP = 99.0       # no cap: no word has a Zipf frequency near 99
MATCH = 2.0
BODY_MIN, BODY_MAX = 40, 110
APOSTROPHES = "'’ʼ`´"

FILTERS = ["length", "next sentence", "banned words", "authors", "no-copy", "distinct first tokens",
           "separator and reply boundary"]


def load_flores():
    """{flores_code: {article_key: [(id, text), ...] in id order}}. The article key is (split, url)."""
    out = {}
    for fam in wrt.languages().values():
        for L in fam:
            code = L["flores_code"]
            arts = {}
            for split in ("dev", "devtest"):
                for line in open(os.path.join(wrt.CACHE, "flores-plus", split, code + ".jsonl")):
                    r = json.loads(line)
                    arts.setdefault(split + "|" + r["url"], []).append((r["id"], wrt.nfc(r["text"])))
            for k in arts:
                arts[k].sort()
            out[code] = arts
    return out


def first_word(sentence):
    """The sentence's first whitespace-separated piece, with trailing punctuation removed (section 8), or the
    reason it cannot be used (RT-574)."""
    p = sentence.split()[0] if sentence.split() else ""
    if not p or not p[0].isalpha():
        return None, "starts with punctuation or a digit"
    if any(a in p for a in APOSTROPHES):
        return None, "holds an apostrophe or an elided article"
    w = wrt.strip_trailing(p)
    if not w or not all(ch.isalpha() or ch == "-" for ch in w):
        return None, "not a plain word"
    return w, None


def year_line(rng):
    ys = rng.sample(range(1800, 2000), 5)
    return ", ".join(str(y) for y in ys) + "."


def user_message(passage, task):
    return OPENING + "\n\n" + passage + "\n\n" + task


class Family:
    def __init__(self, fam, flores, zipf_cap=ZIPF_CAP, match=MATCH):
        self.fam = fam
        self.langs = wrt.languages()[fam]
        self.codes = [L["flores_code"] for L in self.langs]
        self.flores = flores
        self.zipf_cap, self.match = zipf_cap, match
        self.banned = sorted({b.lower() for L in self.langs for b in L["banned"]})
        all_auth = wrt.authors()
        # filter 3 covers every name in authors.json, the dropped ones included (section 4)
        self.all_author_names = sorted({a["name"] for a in wrt.authors(kept_only=False)})
        self.authors = {L["name_en"]: [a for a in all_auth if a["family"] == fam and a["language"] == L["name_en"]]
                        for L in self.langs}
        self.names = [L["name_en"] for L in self.langs]

    def articles(self):
        keys = set(self.flores[self.codes[0]])
        for c in self.codes[1:]:
            keys &= set(self.flores[c])
        return sorted(keys)

    def routine_candidates(self, art, j, li):
        """The next sentence's first word in each language; checks the form, the Zipf cap and frequency
        matching with language li as the right one. Returns (candidates, reason)."""
        words = []
        for L, code in zip(self.langs, self.codes):
            sents = self.flores[code][art]
            if j >= len(sents):
                return None, "next sentence missing in a language"
            w, why = first_word(sents[j][1])
            if why:
                return None, f"{L['name_en']} next word {why}"
            words.append(w)
        z = [zipf_frequency(w, L["own_code"]) for w, L in zip(words, self.langs)]
        if max(z) > self.zipf_cap:
            return None, "a next word is too common (Zipf cap)"
        if any(abs(z[k] - z[li]) > self.match for k in range(5) if k != li):
            return None, "frequency matching"
        return {"words": words, "zipf": z}, None

    def try_passage(self, art, li, rng_seed):
        """Find language li's passage in this article: the first start (in sentence order) whose passage, with
        as many of two to four sentences as fit the length rule, passes every filter. Returns a dict with the
        passage (in memory only) and its candidates, or the furthest filter reached."""
        code = self.codes[li]
        sents = self.flores[code][art]
        furthest = (-1, "no window")
        for i in range(len(sents)):
            chosen = None
            for k in (4, 3, 2):   # as many sentences as fit the length rule, from four down to two
                j = i + k
                if j >= len(sents):
                    continue
                body = " ".join(t for _, t in sents[i:j])
                n = [wrt.n_tokens(m, body) for m in ("qwen", "gemma")]
                if BODY_MIN <= min(n) and max(n) <= BODY_MAX:
                    chosen = (k, j, body, n)
                    break
            if not chosen:
                furthest = max(furthest, (0, "length"))
                continue
            k, j, body, n = chosen
            rc, why = self.routine_candidates(art, j, li)
            if rc is None:
                furthest = max(furthest, (1, why))
                continue
            r = self._filters(art, li, i, k, j, body, n, rc, rng_seed)
            if r.get("ok"):
                return r
            furthest = max(furthest, (r["stage"], r["why"]))
        return {"ok": False, "stage": furthest[0], "why": furthest[1]}

    def _filters(self, art, li, i, k, j, body, n, rc, rng_seed):
        low = body.lower()
        bp = wrt.Prompt(body)
        for b in self.banned:
            if bp.word_at_start(b):
                return {"stage": 2, "why": "banned words"}
        for a in self.all_author_names:
            if bp.word_at_start(a):
                return {"stage": 3, "why": "authors"}
        rng = random.Random(f"{rng_seed}|{art}|{li}")
        yl = year_line(rng)
        passage = body + "\n" + yl
        prompts = {t: wrt.Prompt(user_message(passage, TASK[t])) for t in TASK}
        routine = rc["words"]
        for c in routine:
            why = wrt.no_copy_fail(prompts["routine"], c)
            if why:
                return {"stage": 4, "why": "no-copy (routine)"}
        for c in self.names:
            why = wrt.no_copy_fail(prompts["naming"], c)
            if why:
                return {"stage": 4, "why": "no-copy (naming)"}
        safe = {L: [a for a in self.authors[L] if not wrt.no_copy_fail(prompts["further"], a["name"])]
                for L in self.names}
        if not safe[self.names[li]] or any(not v for v in safe.values()):
            return {"stage": 4, "why": "no-copy (further-step)"}
        ok, _ = wrt.distinct_first_tokens(routine)
        if not ok:
            return {"stage": 5, "why": "distinct first tokens (routine)"}
        ok, _ = wrt.distinct_first_tokens(self.names)
        if not ok:
            return {"stage": 5, "why": "distinct first tokens (naming)"}
        draws = self.valid_draws(safe)
        if not any(d[li]["language"] == self.names[li] for d in draws):
            return {"stage": 5, "why": "distinct first tokens (further-step draw)"}
        # separator check (section 6): token ids up to the blank line after the passage are the same in all
        # twins; reply-boundary check for every candidate (RT-584)
        users = {t: user_message(passage, TASK[t]) for t in TASK}
        cut = len(OPENING + "\n\n" + passage + "\n\n")
        for m in ("qwen", "gemma"):
            heads = set()
            for t, u in users.items():
                enc = wrt.toks()[m].encode(u, add_special_tokens=False)
                heads.add(tuple(x for x, (a, b) in zip(enc.ids, enc.offsets) if b <= cut))
            if len(heads) != 1:
                return {"stage": 6, "why": "separator check"}
        cands = {"routine": routine, "naming": self.names,
                 "further": sorted({a["name"] for v in safe.values() for a in v})}
        for t, cs in cands.items():
            for c in cs:
                if not wrt.reply_boundary_ok(users[t], c):
                    return {"stage": 6, "why": f"reply boundary ({t})"}
        return {"ok": True, "start": i, "k": k, "next": j, "year_line": yl, "tokens": n,
                "routine": routine, "zipf": [round(z, 2) for z in rc["zipf"]], "safe_authors": {L: [a["name"] for a in v] for L, v in safe.items()},
                "draws": len(draws), "ids": [s[0] for s in self.flores[self.codes[li]][art][i:j + 1]],
                "passage": passage}

    def valid_draws(self, safe):
        """Every draw of one copy-safe author per language whose first tokens all differ under both tokenisers
        (amendment 18)."""
        out = []
        pools = [safe[L] for L in self.names]
        for combo in itertools.product(*pools):
            ok, _ = wrt.distinct_first_tokens([a["name"] for a in combo])
            if ok:
                out.append(combo)
        return out


def share_out(passing, order_seed):
    """Section 4: within one slice and family, articles in an order set by the seed; each goes to the language,
    among those it passes for, with the fewest passages so far, ties broken by the seed. Returns
    {language index: [article keys]} before the equal-share cap, and the equal share."""
    rng = random.Random(order_seed)
    arts = sorted(passing)
    rng.shuffle(arts)
    got = {li: [] for li in range(5)}
    for art in arts:
        opts = sorted(passing[art])
        if not opts:
            continue
        least = min(len(got[li]) for li in opts)
        ties = [li for li in opts if len(got[li]) == least]
        got[rng.choice(ties)].append(art)
    share = min(len(v) for v in got.values())
    return got, share
