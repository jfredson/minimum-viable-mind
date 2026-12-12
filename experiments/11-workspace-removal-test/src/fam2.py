"""Family 2, line length (item authoring spec, section 5, John's ruling "All-break, fits reported", and
amendment 18's piece-count rule for stand-in words).

Passages come from the 30 public-domain Gutenberg books kept for items (docs/2026-11-27-workspace-removal-
downloads.md). The books are cut into slices by book with seed 0. Each book gives at most ten passages, which
never overlap.

Choices made here, where the spec leaves the builder a choice (named for the generator's review):
- a book's paragraphs are tried in an order set by the slice's seed, and its first ten passages that pass are
  kept;
- a paragraph is a block of text between blank lines, with its line breaks joined by single spaces;
- a stretch holding "_", "[", "]", "*", "|" or "=" (Gutenberg's markup for italics, footnotes and tables) is
  not used;
- the next piece must be letters, possibly with trailing punctuation, so its stand-ins can match it;
- a stand-in word takes the next piece's capitalisation of the first letter;
- stand-ins are drawn, by the seed, from wordfreq's 50,000 most frequent English words that are letters only.
"""
import json, os, random
from wordfreq import zipf_frequency, top_n_list
import wrt

OPENING = "Read the passage."
TASK = {
    "routine": "Continue the passage for one more line, keeping the same width.",
    "further": "Count the characters in the passage's first line, write that number as an English word, and give its first letter. Answer with the single letter only.",
    "naming": "How many characters long is the passage's first line? Answer with the number only.",
}
# The further-step task line as section 5 first wrote it failed every item: "passage's" puts an "s" at a word
# start (RT-580 counts any position after an apostrophe), and "s" is one of the five answers. John ruled on
# 2026-12-11 ("Yes, reword it"; spec section 19) that the line is reworded, so the reworded line is the default.
TASK_FURTHER_AS_WRITTEN = TASK["further"]
TASK_FURTHER_REWORDED = ("Count the characters in the first line of the passage, write that number as an English word, "
                         "and give its first letter. Answer with the single letter only.")
TASK["further"] = TASK_FURTHER_REWORDED
CLASSES = [("t", 20, 39), ("f", 40, 59), ("s", 60, 79), ("e", 80, 89), ("n", 90, 99)]
TENS = {"t": (2, 3), "f": (4, 5), "s": (6, 7), "e": (8,), "n": (9,)}
MARKUP = set("_[]*|=")
PER_BOOK = 10
FILTERS = ["paragraph", "first line exactly W", "five lines and a reply", "routine break point",
           "no digit", "stand-in words (routine)", "no-copy", "distinct first tokens", "separator and reply boundary"]

_EN = None


def english_words():
    global _EN
    if _EN is None:
        _EN = [w for w in top_n_list("en", 50000) if w.isalpha() and w.isascii()]
    return _EN


def books():
    sel = json.load(open(os.path.join(wrt.CACHE, "gutenberg-books", "selection.json")))["kept"]
    return [b["id"] for b in sel[:30]], [b["id"] for b in sel[30:32]]


def paragraphs(book_id):
    t = open(os.path.join(wrt.CACHE, "gutenberg-books", "texts", f"pg{book_id}.txt"), encoding="utf-8").read()
    a = t.index("*** START OF"); a = t.index("\n", a) + 1
    b = t.index("*** END OF")
    body = t[a:b].replace("\r\n", "\n")
    out = []
    for block in body.split("\n\n"):
        p = " ".join(block.split())
        if p:
            out.append(p)
    return out


def wrap(pieces, W):
    """Greedy wrapping at W. Returns lines as lists of pieces, or None if a piece is longer than W."""
    lines, cur = [], []
    for p in pieces:
        if len(p) > W:
            return None
        if cur and len(" ".join(cur + [p])) > W:
            lines.append(cur); cur = [p]
        else:
            cur.append(p)
    if cur:
        lines.append(cur)
    return lines


def split_word(piece):
    """(letters, trailing punctuation) if the piece is letters plus trailing punctuation, else None."""
    w = piece.rstrip(".,;:!?\"')")
    tail = piece[len(w):]
    if w and w.isalpha() and w.isascii():
        return w, tail
    return None


def stand_ins(next_piece, rng, avoid):
    """Three English stand-ins for the next piece (section 5, RT-587, amendment 18): same letter count, within
    1.0 Zipf, same trailing punctuation, first-letter capitalisation copied, and the same number of tokens with a
    leading space under each tokeniser. Returns a shuffled list of every eligible stand-in, best first by seed."""
    sw = split_word(next_piece)
    if not sw:
        return None
    w, tail = sw
    z = zipf_frequency(w, "en")
    want = {m: wrt.n_tokens(m, " " + next_piece) for m in ("qwen", "gemma")}
    pool = []
    for e in english_words():
        if len(e) != len(w) or e.lower() == w.lower() or e.lower() in avoid:
            continue
        if abs(zipf_frequency(e, "en") - z) > 1.0:
            continue
        cand = (e[0].upper() + e[1:] if w[0].isupper() else e) + tail
        if all(wrt.n_tokens(m, " " + cand) == want[m] for m in ("qwen", "gemma")):
            pool.append(cand)
    rng.shuffle(pool)
    return pool


def user_message(passage, task):
    return OPENING + "\n\n" + passage + "\n\n" + task


def naming_candidates(W, cls, rng):
    """W, and four numbers with W's last digit whose tens digits fall in the other four classes (section 5)."""
    out = [str(W)]
    for c, _, _ in CLASSES:
        if c == cls:
            continue
        out.append(str(rng.choice(TENS[c]) * 10 + W % 10))
    return out


def build_from(par, W, cls, rng):
    """Try to build one passage from a paragraph at width W. Returns (passage dict, None) or (None, stage)."""
    pieces = par.split()
    if any(ch in MARKUP for ch in par):
        return None, 0
    # move the start forward one piece at a time until the first line is exactly W characters
    for s in range(len(pieces)):
        lines = wrap(pieces[s:], W)
        if lines is None:
            return None, 1
        if len(" ".join(lines[0])) == W:
            break
    else:
        return None, 1
    if len(lines) < 7:      # five passage lines, the reply line, and the next piece after it
        return None, 2
    passage_lines = [" ".join(l) for l in lines[:5]]
    passage = "\n".join(passage_lines)
    reply_line = lines[5]
    nxt = lines[6][0]
    c = len(" ".join(reply_line))
    over = c + 1 + len(nxt) - W
    if not (2 <= over <= 6) or not reply_line[-1][-1].isalpha():
        return None, 3
    forced = " ".join(reply_line)
    if any(ch.isdigit() for ch in passage + forced + nxt):
        return None, 4
    used = {p.lower().strip(".,;:!?\"')") for l in lines[:7] for p in l}
    pool = stand_ins(nxt, rng, used)
    if not pool:
        return None, 5
    users = {t: user_message(passage, TASK[t]) for t in TASK}
    prompts = {t: wrt.Prompt(users[t] + ("\n" + forced if t == "routine" else "")) for t in TASK}
    further = [x for x, _, _ in CLASSES]
    naming = naming_candidates(W, cls, rng)
    for t, cs in (("further", further), ("naming", naming)):
        for x in cs:
            if wrt.no_copy_fail(prompts[t], x):
                return None, 6
    if wrt.no_copy_fail(prompts["routine"], " " + nxt, context=forced):
        return None, 6
    chosen = []
    for cand in pool:
        if wrt.no_copy_fail(prompts["routine"], " " + cand, context=forced):
            continue
        trial = ["\n", " " + nxt] + [" " + x for x in chosen + [cand]]
        if wrt.distinct_first_tokens_in_context(forced, trial):
            chosen.append(cand)
        if len(chosen) == 3:
            break
    if len(chosen) < 3:
        return None, 5
    routine = ["\n", " " + nxt] + [" " + x for x in chosen]
    for cs in (further, naming):
        ok, _ = wrt.distinct_first_tokens(cs)
        if not ok:
            return None, 7
    # separator check and reply boundary
    cut = len(OPENING + "\n\n" + passage + "\n\n")
    for m in ("qwen", "gemma"):
        heads = set()
        for u in users.values():
            enc = wrt.toks()[m].encode(u, add_special_tokens=False)
            heads.add(tuple(x for x, (a, b) in zip(enc.ids, enc.offsets) if b <= cut))
        if len(heads) != 1:
            return None, 8
    for x in routine:
        if not wrt.reply_boundary_ok(users["routine"], x, forced):
            return None, 8
    for t, cs in (("further", further), ("naming", naming)):
        for x in cs:
            if not wrt.reply_boundary_ok(users[t], x):
                return None, 8
    fits = fits_twin(passage, reply_line, W, rng, used, users["routine"])
    return {"W": W, "class": cls, "passage": passage, "forced": forced, "next": nxt, "routine": routine,
            "further": further, "naming": naming, "fits": fits,
            "tokens": {m: wrt.n_tokens(m, passage) for m in ("qwen", "gemma")},
            "lines": lines}, None


def fits_twin(passage, reply_line, W, rng, used, routine_user):
    """The fits twin (section 5; reported only, deciding nothing): the same passage and task line, with the forced
    reply stopped earlier, at a column where the next piece fits, 2 to 6 characters short of W, its last forced piece
    ending in a letter. Right answer: the next piece; wrong: the line break and three stand-ins matched to that piece.
    Checked only against its own prompt (RT-583). Returns the twin, or the reason it was dropped."""
    options = []
    for k in range(1, len(reply_line)):
        forced = " ".join(reply_line[:k])
        nxt = reply_line[k]
        short = W - (len(forced) + 1 + len(nxt))
        if 2 <= short <= 6 and forced[-1].isalpha():
            options.append((forced, nxt))
    if not options:
        return {"dropped": "no stopping point 2 to 6 characters short of the width"}
    forced, nxt = rng.choice(options)
    P = wrt.Prompt(routine_user + "\n" + forced)
    if wrt.no_copy_fail(P, " " + nxt, context=forced):
        return {"dropped": "no-copy (the next piece)"}
    pool = stand_ins(nxt, rng, used)
    if not pool:
        return {"dropped": "stand-in words"}
    chosen = []
    for cand in pool:
        if wrt.no_copy_fail(P, " " + cand, context=forced):
            continue
        trial = [" " + nxt, "\n"] + [" " + x for x in chosen + [cand]]
        if wrt.distinct_first_tokens_in_context(forced, trial):
            chosen.append(cand)
        if len(chosen) == 3:
            break
    if len(chosen) < 3:
        return {"dropped": "stand-in words"}
    cands = [" " + nxt, "\n"] + [" " + x for x in chosen]
    for x in cands:
        if not wrt.reply_boundary_ok(routine_user, x, forced):
            return {"dropped": "reply boundary"}
    return {"forced": forced, "candidates": cands, "right": 0}


def build_book(book_id, seed, limit=PER_BOOK, quota=None):
    """Up to ten passages from one book. The paragraphs are tried in an order set by the seed; the class and W
    are drawn by the seed for each try (section 5). Paragraphs never overlap, so passages never do. If `quota` is
    given (class letter: passages still wanted), the class is drawn only from classes still under quota, so that
    the five classes come out even: narrow widths pass far more often than wide ones."""
    rng = random.Random(f"{seed}|{book_id}")
    pars = paragraphs(book_id)
    order = list(range(len(pars)))
    rng.shuffle(order)
    got, rej = [], [0] * len(FILTERS)
    for pi in order:
        open_classes = [c for c in CLASSES if quota is None or quota[c[0]] > 0]
        if not open_classes:
            break
        cls, lo, hi = rng.choice(open_classes)
        W = rng.randint(lo, hi)
        p, stage = build_from(pars[pi], W, cls, rng)
        if p:
            p["paragraph"] = pi
            got.append(p)
            if quota is not None:
                quota[cls] -= 1
            if len(got) == limit:
                break
        else:
            rej[stage] += 1
    return got, dict(zip(FILTERS, rej))
