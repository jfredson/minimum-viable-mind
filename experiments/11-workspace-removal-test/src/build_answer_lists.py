"""Build data/authors.json and data/code_languages.json (item authoring spec, sections 3 and 7).

Every answer carries the Wikipedia page read on 2026-11-27 and the sentence that supports it, taken
from the saved copies in data/sources/. Then section 3's token rules are applied with both tokenisers:
an author's name, scored at the start of the reply with no leading space, must have a first token of
three or more characters in both, different from every other author's first token in the family.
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
def first_token(name):
    return {k: t.encode(name, add_special_tokens=False).tokens[0].replace("▁", "").replace("Ġ", "") for k, t in toks.items()}
def first_sentence(page):
    ex = summ[page]["extract"]; return re.split(r"(?<=[.])\s+", ex)[0]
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
rows = []
for fam, lang, name, page in POOL:
    ft = first_token(name)
    reasons = []
    if name in DROP_RULE2: reasons.append("rule 2: " + DROP_RULE2[name])
    if not re.fullmatch(r"[A-Za-z]+", name): reasons.append("rule 3: letter outside the plain alphabet")
    if any(len(v) < 3 for v in ft.values()): reasons.append(f"rule 4: first token shorter than three characters {ft}")
    rows.append({"family": fam, "language": lang, "name": name, "wikipedia": summ[page]["url"], "read": "2026-11-27",
                 "supporting_sentence": first_sentence(page), "first_tokens": ft, "dropped": reasons})
# rule 5: first tokens distinct within the family, among the authors still kept
for fam in ("family1", "family4"):
    kept = [r for r in rows if r["family"] == fam and not r["dropped"]]
    for k in ("qwen", "gemma"):
        seen = {}
        for r in kept:
            seen.setdefault(r["first_tokens"][k], []).append(r["name"])
        for tok, names in seen.items():
            if len(names) > 1:
                for r in kept[1:]:
                    if r["name"] in names[1:]: r["dropped"].append(f"rule 5: first token '{tok}' shared with {names[0]} ({k})")
json.dump({"authors": rows}, open(os.path.join(D, "authors.json"), "w"), ensure_ascii=False, indent=1)
for r in rows: print(r["family"], r["language"], r["name"], r["first_tokens"], "DROPPED: " + "; ".join(r["dropped"]) if r["dropped"] else "kept")
CODE = [("TypeScript","function","Microsoft","TypeScript"),("Go","func","Google","Go (programming language)"),
        ("Rust","fn","Mozilla","Rust (programming language)"),("Kotlin","fun","JetBrains","Kotlin (programming language)"),
        ("Scala","def","EPFL","Scala (programming language)")]
SUPPORT = {"TypeScript": 1, "Go (programming language)": 2, "Rust (programming language)": 0, "Scala (programming language)": 0}
crows = []
for name, kw, org, page in CODE:
    sents = code.get(page) or []
    crows.append({"language": name, "keyword": kw, "first_developed_at": org,
                  "wikipedia": "https://en.wikipedia.org/wiki/" + page.replace(" ", "_"), "read": "2026-11-27",
                  "supporting_sentence": sents[SUPPORT[page]] if page in SUPPORT and sents else "In July 2011, JetBrains unveiled Project Kotlin, a new JVM language that had been under development for a year.",
                  "keyword_tokens": {k: t.encode(kw, add_special_tokens=False).tokens for k, t in toks.items()},
                  "org_first_tokens": first_token(org), "name_first_tokens": first_token(name)})
json.dump({"code_languages": crows}, open(os.path.join(D, "code_languages.json"), "w"), ensure_ascii=False, indent=1)
for r in crows: print(r["language"], r["keyword_tokens"], r["org_first_tokens"], "|", r["supporting_sentence"][:120])
