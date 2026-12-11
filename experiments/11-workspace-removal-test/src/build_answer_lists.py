"""Build data/authors.json and data/code_languages.json (item authoring spec, sections 3 and 7).

Every answer carries the Wikipedia page read on 2026-11-27 and the sentence that supports it, taken
from the saved copies in data/sources/. Section 3's rules 1 to 3 are applied here. Since the amendment of
2026-12-11 (spec section 18), answers are scored as a whole: rule 4 (a first token of three or more
characters) is dropped, and rule 5 (different first tokens) is applied to each item's draw by the generator,
not to the pool. Each author's tokens, scored at the start of the reply with no leading space, are recorded
for both tokenisers so the generator can apply it.
Run: .venv/bin/python -I src/build_answer_lists.py <hf-cache-dir>
"""
import json, os, sys, re
from tokenizers import Tokenizer
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "..", "data")
cache = sys.argv[1]
toks = {"qwen": Tokenizer.from_file(os.path.join(cache, "qwen3.5-4b-tokenizer", "tokenizer.json")),
        "gemma": Tokenizer.from_file(os.path.join(cache, "gemma-3-4b-it-tokenizer", "tokenizer.json"))}
summ = json.load(open(os.path.join(D, "sources", "wikipedia_summaries_2026-11-27.json")))
code = json.load(open(os.path.join(D, "sources", "code_language_sentences_2026-11-27.json")))
def tokens(name):
    return {k: [x.replace("▁", "").replace("Ġ", "") for x in t.encode(name, add_special_tokens=False).tokens] for k, t in toks.items()}
def first_token(name):
    return {k: t.encode(name, add_special_tokens=False).tokens[0].replace("▁", "").replace("Ġ", "") for k, t in toks.items()}
def first_sentence(page):
    ex = summ[page]["extract"]; return re.split(r"(?<=[a-z0-9\)][.])\s+", ex)[0]   # never after an initial
# (family, language, name used as answer, Wikipedia page) -- the starting pools of spec section 3
POOL = [
 ("family1","French","Hugo","Victor Hugo"),("family1","French","Voltaire","Voltaire"),("family1","French","Balzac","Honoré de Balzac"),
 ("family1","German","Goethe","Johann Wolfgang von Goethe"),("family1","German","Schiller","Friedrich Schiller"),("family1","German","Kafka","Franz Kafka"),
 ("family1","Spanish","Cervantes","Miguel de Cervantes"),("family1","Spanish","Lorca","Federico García Lorca"),("family1","Spanish","Neruda","Pablo Neruda"),
 ("family1","Italian","Dante","Dante Alighieri"),("family1","Italian","Boccaccio","Giovanni Boccaccio"),("family1","Italian","Manzoni","Alessandro Manzoni"),
 ("family1","Portuguese","Saramago","José Saramago"),("family1","Portuguese","Amado","Jorge Amado"),("family1","Portuguese","Pessoa","Fernando Pessoa"),
 ("family4","Polish","Lem","Stanisław Lem"),("family4","Polish","Prus","Bolesław Prus"),("family4","Polish","Reymont","Władysław Reymont"),
 ("family4","Finnish","Kivi","Aleksis Kivi"),("family4","Finnish","Leino","Eino Leino"),("family4","Finnish","Waltari","Mika Waltari"),
 ("family4","Hungarian","Arany","János Arany"),("family4","Hungarian","Ady","Endre Ady"),("family4","Hungarian","Karinthy","Frigyes Karinthy"),
 ("family4","Greek","Kazantzakis","Nikos Kazantzakis"),("family4","Greek","Cavafy","C. P. Cavafy"),("family4","Greek","Elytis","Odysseas Elytis"),
 ("family4","Turkish","Pamuk","Orhan Pamuk"),("family4","Turkish","Hikmet","Nâzım Hikmet"),
]
# Dropped on the source, by the author's reading of each page's first sentences (rule 2: known in
# English by the one word used): the source names these by a compound name.
DROP_RULE2 = {"Lorca": "the source names him 'García Lorca'", "Hikmet": "the source says 'commonly known as Nâzım Hikmet'"}
LANG = os.path.join(D, "sources", "author_language_sentences_2026-12-11.json")
langsent = json.load(open(LANG)) if os.path.exists(LANG) else {}
rows = []
for fam, lang, name, page in POOL:
    ft = first_token(name)
    reasons = []
    if name in DROP_RULE2: reasons.append("rule 2: " + DROP_RULE2[name])
    if not re.fullmatch(r"[A-Za-z]+", name): reasons.append("rule 3: letter outside the plain alphabet")
    # rule 4 dropped by the amendment of 2026-12-11 (spec section 18)
    ls = langsent.get(name, {})
    if ls.get("fails_rule_1"): reasons.append("rule 1: " + ls["fails_rule_1"])
    rows.append({"family": fam, "language": lang, "name": name, "wikipedia": summ[page]["url"], "read": "2026-11-27",
                 "supporting_sentence": first_sentence(page), "first_tokens": ft, "tokens": tokens(name),
                 "language_sentence": ls.get("sentence"), "language_sentence_read": ls.get("read"), "dropped": reasons})
# rule 5 now applies to each item's draw (spec section 18), in the generator.
json.dump({"authors": rows}, open(os.path.join(D, "authors.json"), "w"), ensure_ascii=False, indent=1)
for r in rows: print(r["family"], r["language"], r["name"], r["first_tokens"], "DROPPED: " + "; ".join(r["dropped"]) if r["dropped"] else "kept")
CODE = [("TypeScript","function","Microsoft","TypeScript"),("Go","func","Google","Go (programming language)"),
        ("Rust","fn","Mozilla","Rust (programming language)"),("Kotlin","fun","JetBrains","Kotlin (programming language)"),
        ("Scala","def","EPFL","Scala (programming language)")]
SUPPORT = {"TypeScript": 1, "Go (programming language)": 2, "Rust (programming language)": 0, "Scala (programming language)": 0}
# Kotlin's saved copy of 2026-11-27 was empty; its sentence was read from the live page on 2026-12-11 and saved
KOTLIN = json.load(open(os.path.join(D, "sources", "kotlin_sentence_2026-12-11.json")))
crows = []
for name, kw, org, page in CODE:
    sents = code.get(page) or []
    crows.append({"language": name, "keyword": kw, "first_developed_at": org,
                  "wikipedia": "https://en.wikipedia.org/wiki/" + page.replace(" ", "_"), "read": "2026-11-27",
                  "supporting_sentence": sents[SUPPORT[page]] if page in SUPPORT and sents else KOTLIN["sentence"],
                  "keyword_tokens": {k: t.encode(kw, add_special_tokens=False).tokens for k, t in toks.items()},
                  "org_first_tokens": first_token(org), "name_first_tokens": first_token(name)})
json.dump({"code_languages": crows}, open(os.path.join(D, "code_languages.json"), "w"), ensure_ascii=False, indent=1)
for r in crows: print(r["language"], r["keyword_tokens"], r["org_first_tokens"], "|", r["supporting_sentence"][:120])
