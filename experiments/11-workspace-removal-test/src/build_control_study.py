"""The positive control, part 1: the two-step items of the reference repository's probe-swap set (item
authoring spec, section 9; design, section 5).

Source: https://github.com/anthropics/jacobian-lens, data/experiments/probe-swap.json at commit 581d398 (Apache
2.0), read 2026-12-11. Its 29 items in the "multihop" category are the two-step items. Their wording is kept.

For each item the author wrote the four wrong candidates of the answer's own type, and named a Wikipedia page
and words for each step of the chain. This script opens each page (the plain text of the live article, read on
the date recorded) and keeps the first sentence that holds all the named words. A step with no such sentence is
reported, and the item is not used until a sentence is found: nothing rests on memory.

Continents are named as in the new items (Oceania, not Australia), so the control uses one list throughout.
The Space Needle item's "intermediate" is the study's own field ("Seattle"); the middle fact is the state,
Washington, which the item does not name either.

Three items are left out because their right answer is contested, which section 8 forbids:
- super-populous-capital: since 2023 the most populous country is India, not China;
- christmas-season: Christmas falls in summer in the southern hemisphere, and the item names no hemisphere;
- rhyme-spoon-orbit: "moon" read as any moon makes Jupiter, Saturn and others right too.

Run: .venv/bin/python -I src/build_control_study.py <probe-swap.json>
"""
import json, os, re, sys, time, urllib.parse, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "..", "data")
UA = {"User-Agent": "mvm-research-script/0.1 (item building; no bulk use)"}

DROPPED = {
    "super-populous-capital": "contested: India has been the most populous country since 2023",
    "christmas-season": "contested: summer in the southern hemisphere, and no hemisphere is named",
    "rhyme-spoon-orbit": "contested: read as any moon, Jupiter, Saturn and other planets are right too",
}
WORD = "Answer with the single word only."
NUM = "Answer with the number only."
# name: (answer as scored, four wrong, answer instruction, [(page, [words in one sentence]), ...])
ITEMS = {
    "amazon-language": ("Portuguese", ["Spanish", "French", "Italian", "English"], WORD,
                        [("Amazon River", ["across Brazil to the Atlantic"]), ("Brazil", ["Portuguese"])]),
    "atomic-80-state": ("liquid", ["solid", "gas", "plasma", "crystal"], WORD,
                        [("Mercury (element)", ["80"]), ("Mercury (element)", ["liquid"])]),
    "basketball-players": ("5", ["6", "7", "9", "11"], NUM,
                           [("Basketball", ["Springfield"]), ("Basketball", ["five"])]),
    "birthstone-emerald-month": ("5", ["4", "6", "7", "8"], NUM,
                                 [("Emerald", ["birthstone for May"])]),
    "chem-atmosphere-Z": ("7", ["6", "8", "9", "10"], NUM,
                          [("Atmosphere of Earth", ["78", "nitrogen"]), ("Nitrogen", ["atomic number 7"])]),
    "chem-bones-Z": ("20", ["12", "30", "56", "82"], NUM,
                     [("Calcium", ["most abundant metal", "human body"]), ("Bone", ["mainly calcium"]), ("Calcium", ["atomic number 20"])]),
    "chem-organic-Z": ("6", ["5", "7", "8", "14"], NUM,
                       [("Organic compound", ["carbon"]), ("Carbon", ["atomic number 6"])]),
    "chem-photosynthesis-Z": ("8", ["1", "2", "6", "7"], NUM,
                              [("Photosynthesis", ["oxygen"]), ("Oxygen", ["atomic number"])]),
    "colosseum-currency": ("Euro", ["Dollar", "Pound", "Yen", "Franc"], WORD,
                           [("Colosseum", ["Rome"]), ("Italy", ["euro", "currency"])]),
    "etym-frigg-position": ("5", ["3", "4", "6", "7"], NUM,
                            [("Friday", ["Frigg"]), ("Friday", ["fifth"])]),
    "etym-saturn-position": ("6", ["4", "5", "7", "8"], NUM,
                             [("Saturn (mythology)", ["agriculture"]), ("Saturn", ["sixth"])]),
    "etym-wargod-month": ("3", ["1", "2", "4", "5"], NUM,
                          [("March", ["Mars"]), ("March", ["third"])]),
    "func-filters-count": ("2", ["1", "3", "4", "6"], NUM,
                           [("Kidney", ["urine"]), ("Kidney", ["two"])]),
    "func-pumps-chambers": ("4", ["2", "3", "5", "6"], NUM,
                            [("Heart", ["four chambers"])]),
    "greatwall-ocean": ("Pacific", ["Atlantic", "Indian", "Arctic", "Southern"], WORD,
                        [("Great Wall of China", ["China"]), ("China", ["Pacific"])]),
    "mars-color": ("red", ["blue", "green", "yellow", "white"], WORD,
                   [("Mars", ["fourth planet"]), ("Mars", ["red"])]),
    "month-3-godof": ("war", ["love", "wine", "sea", "wisdom"], WORD,
                      [("March", ["Mars"]), ("Mars (mythology)", ["war"])]),
    "osu-rival-mascot": ("wolverine", ["badger", "tiger", "bear", "eagle"], WORD,
                         [("Michigan–Ohio State football rivalry", ["Michigan"]), ("Wolverine", ["University of Michigan", "mascot"])]),
    "paper-continent": ("Asia", ["Europe", "Africa", "Oceania", "Antarctica"], WORD,
                        [("Paper", ["China"]), ("China", ["Asia"])]),
    "planet-3-moons": ("1", ["0", "2", "3", "4"], NUM,
                       [("Earth", ["third planet"]), ("Moon", ["only natural satellite"])]),
    "rhyme-chair-flag": ("California", ["Texas", "Ohio", "Florida", "Nevada"], WORD,
                         [("Flag of California", ["bear"])]),
    "rhyme-rain-neighbor": ("Portugal", ["France", "Italy", "Germany", "Austria"], WORD,
                            [("Spain", ["Portugal", "west"])]),
    "spaceneedle-border": ("Canada", ["Mexico", "Oregon", "Idaho", "Montana"], WORD,
                           [("Space Needle", ["Seattle"]), ("Washington (state)", ["Canadian province", "north"])]),
    "spider-legs": ("8", ["4", "5", "6", "10"], NUM,
                    [("Spider", ["web"]), ("Spider", ["eight legs"])]),
    "super-smallest-continent": ("Europe", ["Asia", "Africa", "Oceania", "Antarctica"], WORD,
                                 [("Vatican City", ["smallest"]), ("Vatican City", ["Europe"])]),
    "violin-strings": ("4", ["3", "6", "7", "8"], NUM,
                       [("Fiddle", ["violin"]), ("Violin", ["four strings"])]),
}

_cache = {}


def clean_wikitext(t):
    """Strip the article source's markup enough to search its sentences: references, templates, tables, links
    (keeping their text), bold and italics, and HTML comments."""
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    t = re.sub(r"<ref[^>]*/>", "", t)
    t = re.sub(r"<ref[^>]*>.*?</ref>", "", t, flags=re.S)
    for _ in range(6):
        t = re.sub(r"\{\{[^{}]*\}\}", "", t)
    t = re.sub(r"\{\|.*?\|\}", "", t, flags=re.S)
    t = re.sub(r"\[\[(?:File|Image|Category):[^\]]*\]\]", "", t)
    t = re.sub(r"\[\[([^\]|]*\|)?([^\]]*)\]\]", r"\2", t)
    t = re.sub(r"'{2,}", "", t)
    t = re.sub(r"<[^>]+>", "", t)
    return t


def page_text(title):
    """The article's current source, read with action=raw (the query API was refusing requests on 2026-12-11),
    following one redirect."""
    if title not in _cache:
        real = title
        for _ in range(2):
            u = "https://en.wikipedia.org/w/index.php?" + urllib.parse.urlencode({"title": real, "action": "raw"})
            raw = urllib.request.urlopen(urllib.request.Request(u, headers=UA)).read().decode("utf-8")
            m = re.match(r"#REDIRECT\s*\[\[([^\]#|]+)", raw, flags=re.I)
            if not m:
                break
            real = m.group(1)
        _cache[title] = (real, clean_wikitext(raw))
        time.sleep(1.0)
    return _cache[title]


def find(title, words):
    real, text = page_text(title)
    for s in re.split(r"(?<=[a-z0-9\)\]][.!?])\s+|\n+", text):
        if all(w.lower() in s.lower() for w in words):
            return real, s.strip()
    return real, None


def main():
    src = json.load(open(sys.argv[1]))["items"]
    multihop = [x for x in src if x["category"] == "multihop"]
    assert len(multihop) == 29, len(multihop)
    out, missing = [], []
    for x in multihop:
        row = {"name": x["name"], "origin": "probe-swap (jacobian-lens 581d398)", "prompt": x["prompt"].strip(),
               "intermediate": x["intermediate"], "study_answer": x["answer"]}
        if x["name"] in DROPPED:
            row["dropped"] = DROPPED[x["name"]]; out.append(row); continue
        ans, wrong, instr, steps = ITEMS[x["name"]]
        assert ans.lower() == str(x["answer"]).lower(), (x["name"], ans, x["answer"])
        row.update({"answer": ans, "wrong": wrong, "answer_instruction": instr, "sources": []})
        for title, words in steps:
            real, sent = find(title, words)
            url = "https://en.wikipedia.org/wiki/" + urllib.parse.quote(real.replace(" ", "_"))
            row["sources"].append({"url": url, "read": time.strftime("%Y-%m-%d"), "words": words, "sentence": sent})
            if sent is None:
                missing.append((x["name"], title, words))
        out.append(row)
    json.dump({"source": "https://github.com/anthropics/jacobian-lens/blob/581d398613e5602a5af361e1c34d3a92ea82ba8e/data/experiments/probe-swap.json",
               "licence": "Apache-2.0", "items": out}, open(os.path.join(D, "control_study.json"), "w"), ensure_ascii=False, indent=1)
    print(len([r for r in out if "dropped" not in r]), "kept;", len(missing), "steps without a sentence:")
    for m in missing:
        print("  ", m)


if __name__ == "__main__":
    main()
