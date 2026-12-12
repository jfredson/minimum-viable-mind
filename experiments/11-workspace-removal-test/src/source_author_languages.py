"""Rule 1 of the authors (item authoring spec, section 3): each author wrote mainly in that language, by the
source's account. The first sources (2026-11-27) gave a nationality ("a Chilean poet"), which is not the same
claim. This script reads each kept author's Wikipedia article (its current source, as src/build_control_study.py
reads pages) and saves the first sentence that ties the author to the language: "<language>-language", "in
<language>", or "<language>" followed by literature, poet, poetry, novelist, writer, author or playwright.
The author reads every saved sentence before an author is kept (see data/sources/author_language_sentences_2026-12-11.json).
Run: .venv/bin/python -I src/source_author_languages.py
"""
import json, os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wrt
from build_control_study import page_text

# Where the pattern search found a sentence that does not tie the author to the language, the author named words
# for a sentence that does (2026-12-11, after the content-list check).
CHOSEN = {"Voltaire": ["first ever written in French"], "Prus": ["Polish literature", "Aleksander"],
          "Ady": ["greatest Hungarian poet"], "Arany": ["Hungarian poet"], "Saramago": ["Portuguese writer"],
          "Pessoa": ["published four books in English"], "Hugo": ["French writers"]}
# Rule 1 fails on the source's own account: Pessoa "published four books in English and one alone in Portuguese".
FAILS_RULE_1 = {"Pessoa": "his source says he published four books in English and one in Portuguese in his lifetime"}
SPLIT = re.compile(r"(?<=[a-z0-9\)\]][.!?])\s+|\n+")   # never after a single capital initial ("Constantine P.")


def main():
    out = {}
    for a in wrt.authors():
        L = a["language"]
        title = a["wikipedia"].rsplit("/", 1)[-1].replace("_", " ")
        import urllib.parse
        title = urllib.parse.unquote(title)
        real, text = page_text(title)
        pats = [rf"\b{L}[- ]language", rf"\bin {L}\b", rf"\b{L} (literature|poet|poetry|novelist|novel|writer|author|playwright|letters)"]
        found = None
        if a["name"] in CHOSEN:
            for sent in SPLIT.split(text):
                if all(w.lower() in sent.lower() for w in CHOSEN[a["name"]]):
                    found = sent.strip(); break
        for pat in ([] if found else pats):
            for s in SPLIT.split(text):
                if re.search(pat, s) and a["name"].lower()[:3] in s.lower() or (re.search(pat, s) and found is None and pat == pats[-1]):
                    found = s.strip(); break
            if found:
                break
        if not found:
            for pat in pats:
                for s in SPLIT.split(text):
                    if re.search(pat, s):
                        found = s.strip(); break
                if found:
                    break
        out[a["name"]] = {"language": L, "url": a["wikipedia"], "read": time.strftime("%Y-%m-%d"), "sentence": found,
                          "fails_rule_1": FAILS_RULE_1.get(a["name"])}
        print(a["name"], "|", L, "|", (found or "NONE")[:260])
    json.dump(out, open(os.path.join(wrt.DATA, "sources", "author_language_sentences_2026-12-11.json"), "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
