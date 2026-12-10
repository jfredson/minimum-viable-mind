"""Build data/languages.json from two saved Wikidata answers (item authoring spec, section 3).

Inputs (saved by the session on 2026-11-27, kept in data/wikidata/):
  languages_wikidata.json  -- wbgetentities for the ten languages' English Wikipedia articles
  countries_wikidata.json  -- SPARQL: current sovereign states (P31 Q3624078, no P576) whose
                              official languages (P37) include the language
Banned words for a language = its own name and its label in each language of its set, plus the
labels of its official-language countries in each language of its set. Multi-word labels such as
"język francuski" keep their last word. Matching is lower-cased, at a word start, as a prefix.
"""
import json, sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "..", "data")
L = json.load(open(os.path.join(D, "wikidata", "languages_wikidata.json")))["entities"]
C = json.load(open(os.path.join(D, "wikidata", "countries_wikidata.json")))["results"]["bindings"]
SETS = {
    "family1": [("French", "Q150", "fra_Latn", "fr"), ("German", "Q188", "deu_Latn", "de"),
                ("Spanish", "Q1321", "spa_Latn", "es"), ("Italian", "Q652", "ita_Latn", "it"),
                ("Portuguese", "Q5146", "por_Latn", "pt")],
    "family4": [("Polish", "Q809", "pol_Latn", "pl"), ("Finnish", "Q1412", "fin_Latn", "fi"),
                ("Hungarian", "Q9067", "hun_Latn", "hu"), ("Greek", "Q9129", "ell_Grek", "el"),
                ("Turkish", "Q256", "tur_Latn", "tr")],
}
EXTRA_LANG_ITEMS = {"Q9129": ["Q36510"]}   # Modern Greek is Cyprus's official language on Wikidata
# Excluded by the author, with reason: Spanish is not an official language of the United States at
# national level, and banning that country would remove news passages for no gain in the further-step
# shortcut it is meant to close.
EXCLUDE = {("Q1321", "United States")}
countries = {}
for b in C:
    q = b["lang"]["value"].rsplit("/", 1)[-1]; name = b["cLabel_en"]["value"]
    labels = dict(x.split(":", 1) for x in b["labels"]["value"].split("|"))
    countries.setdefault(q, []).append((name, labels))
def last_word(s): return s.split()[-1]
out = {"source": "Wikidata, read 2026-11-27 (saved answers in data/wikidata/)", "families": {}}
for fam, langs in SETS.items():
    codes = [c for *_, c in langs]
    rows = []
    for en, q, corpus, own in langs:
        lab = L[q]["labels"]
        names = sorted({last_word(lab[c]["value"]) for c in codes if c in lab} | {en})
        cs = []
        for qq in [q] + EXTRA_LANG_ITEMS.get(q, []):
            for name, labels in countries.get(qq, []):
                if (q, name) in EXCLUDE: continue
                cs.append({"en": name, "labels": sorted({labels[c] for c in codes if c in labels})})
        banned = sorted({w.lower() for w in names} | {l.lower() for c in cs for l in c["labels"]})
        rows.append({"name_en": en, "wikidata": q, "wikipedia": "https://en.wikipedia.org/wiki/" + L[q]["sitelinks"]["enwiki"]["title"].replace(" ", "_"),
                     "flores_code": corpus, "own_code": own, "names_in_set": names, "official_in": cs, "banned": banned})
    out["families"][fam] = rows
json.dump(out, open(os.path.join(D, "languages.json"), "w"), ensure_ascii=False, indent=1)
print({f: [(r["name_en"], len(r["banned"])) for r in v] for f, v in out["families"].items()})
