"""Shared helpers for the workspace removal test's item building (item authoring spec, version 2.1 with
amendments 17 and 18).

Nothing here reads a model. Everything runs on the Mac, from the free downloads recorded in
docs/2026-11-27-workspace-removal-downloads.md, which live outside git in the main checkout's
.hf-cache.nosync/ folder.
"""
import json, os, random, re, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.normpath(os.path.join(HERE, ".."))
DATA = os.path.join(EXP, "data")


def find_cache():
    """The ignored download cache sits in the main checkout; walk up from this file to find it."""
    d = EXP
    while d != "/":
        c = os.path.join(d, ".hf-cache.nosync")
        if os.path.isdir(c):
            return c
        d = os.path.dirname(d)
    raise SystemExit("No .hf-cache.nosync folder above " + EXP)


CACHE = os.environ.get("WRT_CACHE") or find_cache()

# ---------- tokenisers and chat templates ----------
_TOKS = None


def toks():
    global _TOKS
    if _TOKS is None:
        from tokenizers import Tokenizer
        _TOKS = {"qwen": Tokenizer.from_file(os.path.join(CACHE, "qwen3.5-4b-tokenizer", "tokenizer.json")),
                 "gemma": Tokenizer.from_file(os.path.join(CACHE, "gemma-3-4b-it-tokenizer", "tokenizer.json"))}
    return _TOKS


_TEMPLATES = None


def templates():
    global _TEMPLATES
    if _TEMPLATES is None:
        from jinja2.sandbox import ImmutableSandboxedEnvironment
        env = ImmutableSandboxedEnvironment(trim_blocks=True, lstrip_blocks=True)

        def raise_exception(m):
            raise Exception(m)
        env.globals["raise_exception"] = raise_exception
        q = open(os.path.join(CACHE, "qwen3.5-4b-tokenizer", "chat_template.jinja")).read()
        g = json.load(open(os.path.join(CACHE, "gemma-3-4b-it-tokenizer", "chat_template.json")))["chat_template"]
        _TEMPLATES = {"qwen": env.from_string(q), "gemma": env.from_string(g)}
    return _TEMPLATES


def render(model, user, assistant_prefix=""):
    """The prompt as the model sees it: its own chat template with thinking off (spec section 8, the chat
    format), then any forced reply. Step 0 confirms the reply opening on the real models."""
    msgs = [{"role": "user", "content": user}]
    t = templates()[model]
    if model == "qwen":
        s = t.render(messages=msgs, add_generation_prompt=True, enable_thinking=False)
    else:
        s = t.render(messages=msgs, add_generation_prompt=True, bos_token="<bos>")
    return s + assistant_prefix


def ids(model, text):
    return toks()[model].encode(text, add_special_tokens=False).ids


def pieces(model, text):
    """Tokens with the leading-space marks removed, as section 8 compares them."""
    return [t.replace("▁", " ").replace("Ġ", " ") for t in toks()[model].encode(text, add_special_tokens=False).tokens]


def first_token(model, cand):
    """A candidate's first token, scored at the start of the reply with no leading space (section 8), with
    any leading space mark set aside."""
    return pieces(model, cand)[0].lstrip(" ")


def n_tokens(model, text):
    return len(ids(model, text))


# ---------- word starts and the no-copy rule (spec section 8) ----------
def is_alnum(ch):
    return ch.isalnum()


def word_starts(text):
    """Positions that are a word start: the start of the text, or after any character that is not a letter
    or a digit (spec section 8, RT-580)."""
    return {i for i in range(len(text)) if i == 0 or not is_alnum(text[i - 1])}


TRAIL_PUNCT = ".,;:!?\"'»«“”’‘)]}…"


def strip_trailing(c):
    return c.rstrip(TRAIL_PUNCT)


def token_word_starts(model, text, starts=None):
    """The set of token strings (space marks set aside) that start a word in the text."""
    starts = word_starts(text) if starts is None else starts
    enc = toks()[model].encode(text, add_special_tokens=False)
    out = set()
    for tok, (a, b) in zip(enc.tokens, enc.offsets):
        s = tok.replace("▁", " ").replace("Ġ", " ").lstrip(" ")
        if not s:
            continue
        # the token's first non-space character in the text
        i = a
        while i < b and text[i].isspace():
            i += 1
        if i < b and i in starts:
            out.add(s)
    return out


class Prompt:
    """One twin's prompt text, prepared once for the no-copy tests."""

    def __init__(self, text):
        self.text = text
        # one character for one character: "İ".lower() is two characters, which would shift every later position
        self.low = "".join(ch.lower()[0] for ch in text)
        self.starts = word_starts(text)
        self.tws = {m: token_word_starts(m, text, self.starts) for m in ("qwen", "gemma")}

    def word_at_start(self, s, standalone=False):
        s = "".join(ch.lower()[0] for ch in s)
        i = self.low.find(s)
        while i != -1:
            if i in self.starts:
                end = i + len(s)
                if not standalone or end == len(self.low) or not is_alnum(self.low[end]):
                    return True
            i = self.low.find(s, i + 1)
        return False


def no_copy_fail(prompt, cand, context=None):
    """Spec section 8. Returns the reason a candidate fails, or None. `prompt` is a Prompt over the opening
    line, the passage, the task line and any forced reply of the twin being checked. Where section 8's table
    scores the candidate after some text (family 2's forced reply), pass that text as `context` and the
    candidate in its scored form (with its leading space): its first token is then read in that context."""
    c = strip_trailing(cand)
    for m in ("qwen", "gemma"):
        if context is None:
            ft = first_token(m, c)
        else:
            t = first_token_in_context(m, context, c)
            ft = toks()[m].id_to_token(t[0]).replace("▁", " ").replace("Ġ", " ").lstrip(" ") if t else ""
        if ft and ft in prompt.tws[m]:
            return f"test 1: first token '{ft}' starts a word ({m})"
    c = c.strip()
    letters = sum(ch.isalpha() for ch in c)
    if len(c) <= 2:
        if prompt.word_at_start(c, standalone=True):
            return "short candidate stands alone as a word"
    elif letters >= 3 and prompt.word_at_start(c):
        return "test 2: the whole candidate starts a word"
    return None


def distinct_first_tokens(cands):
    for m in ("qwen", "gemma"):
        fts = [first_token(m, strip_trailing(c)) for c in cands]
        if len(set(fts)) < len(fts):
            return False, m
    return True, None


def first_token_in_context(model, context, cand):
    """The candidate's first token when it follows the given text (section 8's table, family 2: the forced
    reply's last piece)."""
    a, b = ids(model, context), ids(model, context + cand)
    k = 0
    while k < len(a) and k < len(b) and a[k] == b[k]:
        k += 1
    return tuple(b[k:k + 1])


def distinct_first_tokens_in_context(context, cands):
    for m in ("qwen", "gemma"):
        fts = [first_token_in_context(m, context, c) for c in cands]
        if len(set(fts)) < len(fts):
            return False
    return True


def reply_boundary_ok(user, cand, assistant_prefix=""):
    """Spec section 6 (RT-584): the prompt's tokens up to the reading point must be an exact first part of the
    tokens of the same prompt with the candidate added, under both tokenisers."""
    for m in ("qwen", "gemma"):
        p = render(m, user, assistant_prefix)
        a, b = ids(m, p), ids(m, p + cand)
        if b[:len(a)] != a:
            return False
    return True


# ---------- the slices (spec section 2) ----------
SLICES = (("reserve", 0.15), ("A", 0.425), ("B", 0.425))


def half_up(x):
    """Round half up, by John's ruling of 2026-12-11 (spec section 19): 4.5 books is 5."""
    import math
    return int(math.floor(x + 0.5))


def cut(keys, seed=0):
    """Cut a list of source keys once into the three slices with one shuffle, seed 0 by default (section 2). The
    keys are sorted first, so the cut does not depend on reading order. The reserve slice takes 15%, rounded half up
    (section 19); half A takes half of the rest, rounded half up; half B the remainder."""
    ks = sorted(keys)
    random.Random(seed).shuffle(ks)
    n = len(ks)
    r = float(os.environ.get("WRT_WHATIF_RESERVE", "0.15"))   # what-if only; the spec fixes 0.15
    a = half_up(n * r)
    b = a + half_up((n - a) / 2)
    return {"reserve": ks[:a], "A": ks[a:b], "B": ks[b:]}


# ---------- the content lists ----------
def load_json(name):
    return json.load(open(os.path.join(DATA, name)))


def languages():
    return load_json("languages.json")["families"]


def authors(kept_only=True):
    a = load_json("authors.json")["authors"]
    return [r for r in a if not r["dropped"]] if kept_only else a


def nfc(s):
    return unicodedata.normalize("NFC", s)
