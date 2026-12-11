"""The positive control's content list, data/control.json (item authoring spec, section 9; design, section 5).

Two parts:
1. the usable two-step items of the reference repository's probe-swap set, from data/control_study.json
   (src/build_control_study.py): 25 of the 29, three left out as contested and one (chem-atmosphere-Z) because
   its right answer, 7, is already in its prompt as the first digit of "78";
2. new two-step items, enough to make 100 (75), built here from two saved Wikidata answers read on 2026-12-11
   (data/wikidata/control_persons_2026-12-11.json and control_countries_2026-12-11.json). Each is a chain from a
   well-known person to the country where they were born, then to one fact about that country. The country, the
   middle fact, is never written in the item.

The four kinds of new item, with the Wikidata property each step rests on:
- capital:   "Fact: The capital city of the country where {person} was born is"          (P19, P17, P36)
- language:  "Fact: The official language of the country where {person} was born is"     (P19, P17, P37)
- continent: "Fact: The continent where {person} was born is"                              (P19, P17, P30)
- currency:  "Fact: The currency used in the country where {person} was born is the"      (P19, P17, P38)

Rules, fixed here before the list was drawn (choices made by the author, named for review):
- a person is used only with exactly one place of birth, whose country (P17) is exactly one current sovereign
  state (an instance of Q3624078 with no end date);
- the fact used must be the country's only value for its property, so the right answer is uncontested: one
  capital, one official language, one continent, one currency;
- the answer must be a single word, because the answer instruction asks for one: capitals and languages whose
  English label is one word; continents Europe, Asia, Africa and Oceania (the Americas are two words, and
  countries on two continents have two values); currencies by the last word of their label ("Japanese yen" is
  "yen"), lower-cased;
- the person's name may not contain the country's name, the answer or any wrong candidate;
- people are taken in order of how many Wikipedia editions have an article on them (sitelinks), most first, the
  four kinds in turn, with at most two items per country across the whole list;
- the four wrong candidates are drawn by seed from the same kind's answers for other countries (the continent
  kind uses the other three of its four plus Antarctica);
- every item's five candidates must pass the no-copy rule against the item's own prompt and have distinct first
  tokens under both tokenisers (section 8). An item that fails is redrawn; a person whose item cannot pass is
  skipped.

The prompt layout is the same for both parts: the item's wording, a blank line, then the answer instruction. It
is a user message with no passage, as section 9 says ("otherwise stands as the task line on its own").

Three more rules, added after the first draw showed why they are needed (each named for review):
- **the country must be the same state now as at the person's birth.** "The country where Zelenskyy was born"
  can be read as the Soviet Union, whose capital, Moscow, the first draw had put among his wrong answers. So
  people born in a state that has since split, merged or changed its standing are left out: the fifteen states
  that left the Soviet Union, the seven that left Yugoslavia, the Czech Republic and Slovakia, Germany before
  its reunion on 1990-10-03 (West Germany's capital was Bonn), Taiwan (its standing as a country is itself
  disputed), Eritrea, South Sudan, Timor-Leste, and Bangladesh, Namibia and Yemen before they took their present
  form (1971, 1990, 1990);
- **for the capital kind, the capital must not have moved since the person's birth** (Brazil 1960, Pakistan
  1967, Malawi 1975, Côte d'Ivoire 1983, Nigeria 1991, Tanzania 1996, Kazakhstan 1997, Myanmar 2005);
- **a person born in Hong Kong or Macau is left out,** because those places keep their own currency and their
  own standing, although Wikidata gives their country as the People's Republic of China. In the saved answer
  this is Jackie Chan (Q36970), named directly;
- **for the currency kind, the currency must not have changed since the person's birth.** "The currency used in
  the country where Totti was born" can be read as Italy's lira, which the first draw had put among his wrong
  answers. So a person born before their country took its present currency is left out of this kind: the euro
  countries before their change (most in 2002), and Ecuador and El Salvador before they took the US dollar;
- **China is left out of the language kind,** because Wikidata labels its official language "Putonghua", while
  "Mandarin" and "Chinese" are as right, and the word is left out of the other items' wrong answers;
- **a language with a special status in a country is never one of its wrong answers:** French for Lebanon and
  Arabic for Israel;
- **for the capital kind, the person must not have been born in the capital or inside it** (Wikidata: the place
  of birth is the capital, or lies within it through "located in" links, P131). Otherwise the answer is the
  birthplace itself, reached in one step. The saved answer is
  data/wikidata/control_birthplace_in_capital_2026-12-11.json (48 places);
- **the same holds for the Brussels region:** a person born in one of its towns (Ixelles, for example) was born
  in Brussels in everyday speech, although Wikidata does not put those towns inside the City of Brussels. So
  Belgium is left out of the capital kind for anyone born in the Brussels-Capital Region (Q240);
- **two countries are left out of the capital kind:** Israel, because Jerusalem's standing as its capital is
  disputed between countries, and any country whose capital carries the country's own name (Luxembourg), because
  there the middle fact gives the answer away;
- **a label must look like a name:** it starts with a capital letter and holds no digit or comma. On the day of
  reading, one person's English label (Q5812, Novak Djokovic) had been vandalised into a string of letters.

Finally the 100 items are cut 50 and 50 with seed 0 (section 2), the study's items and the new ones separately.
Run: .venv/bin/python -I src/build_control.py
"""
import collections, json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wrt

W = os.path.join(wrt.DATA, "wikidata")
WORD, NUM = "Answer with the single word only.", "Answer with the number only."
NEW_PER_KIND = {"capital": 19, "language": 18, "continent": 18, "currency": 19}
TEMPLATES = {
    "capital": "Fact: The capital city of the country where {p} was born is",
    "language": "Fact: The official language of the country where {p} was born is",
    "continent": "Fact: The continent where {p} was born is",
    "currency": "Fact: The currency used in the country where {p} was born is the",
}
PROP = {"capital": "P36", "language": "P37", "continent": "P30", "currency": "P38"}
CONTINENTS = ["Europe", "Asia", "Africa", "Oceania", "Antarctica"]
WD = "https://www.wikidata.org/wiki/"


CHANGED = {  # country label: born before this year is left out (0 means always), and why
    **{c: (9999, "left the Soviet Union in 1991") for c in ["Russia", "Ukraine", "Belarus", "Moldova", "Estonia",
       "Latvia", "Lithuania", "Georgia", "Armenia", "Azerbaijan", "Kazakhstan", "Uzbekistan", "Turkmenistan",
       "Kyrgyzstan", "Tajikistan"]},
    **{c: (9999, "left Yugoslavia from 1991") for c in ["Slovenia", "Croatia", "Bosnia and Herzegovina", "Serbia",
       "Montenegro", "North Macedonia", "Kosovo"]},
    "Czech Republic": (9999, "Czechoslovakia split in 1993"), "Slovakia": (9999, "Czechoslovakia split in 1993"),
    "Germany": (1991, "reunited on 1990-10-03; West Germany's capital was Bonn"),
    "Taiwan": (9999, "its standing as a country is disputed"),
    "Eritrea": (9999, "independent from Ethiopia in 1993"), "South Sudan": (9999, "independent from Sudan in 2011"),
    "Timor-Leste": (9999, "independent in 2002"), "East Timor": (9999, "independent in 2002"),
    "Bangladesh": (1972, "part of Pakistan until 1971"), "Namibia": (1991, "independent in 1990"),
    "Yemen": (1991, "united in 1990"),
}
CAPITAL_MOVED = {"Brazil": 1960, "Pakistan": 1967, "Malawi": 1975, "Ivory Coast": 1983, "Côte d'Ivoire": 1983,
                 "Nigeria": 1991, "Tanzania": 1996, "Kazakhstan": 1997, "Myanmar": 2005}
PERSON_OUT = {"Q36970": "born in Hong Kong, which keeps its own currency and standing"}


CURRENCY_FROM = {"Austria": 2002, "Belgium": 2002, "Finland": 2002, "France": 2002, "Germany": 2002, "Greece": 2002,
                 "Ireland": 2002, "Italy": 2002, "Luxembourg": 2002, "Netherlands": 2002, "Kingdom of the Netherlands": 2002,
                 "Portugal": 2002, "Spain": 2002, "Slovenia": 2007, "Cyprus": 2008, "Malta": 2008, "Slovakia": 2009,
                 "Estonia": 2011, "Latvia": 2014, "Lithuania": 2015, "Croatia": 2023, "Ecuador": 2000, "El Salvador": 2001}
LANGUAGE_OUT = {"People's Republic of China"}
# languages that may not be a wrong answer for a country, because they hold a special status there that a reader
# could call official: French in Lebanon (named in its constitution), Arabic in Israel (official until 2018)
NOT_WRONG = {("language", "Lebanon"): {"French"}, ("language", "Israel"): {"Arabic"}}


IN_CAPITAL = {b["place"]["value"].rsplit("/", 1)[-1] for b in json.load(open(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "data", "wikidata", "control_birthplace_in_capital_2026-12-11.json")))["results"]["bindings"]}


IN_BRUSSELS_REGION = {b["place"]["value"].rsplit("/", 1)[-1] for b in json.load(open(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "data", "wikidata", "control_birthplace_in_brussels_region_2026-12-11.json")))["results"]["bindings"]}


def looks_like_name(s):
    return bool(s) and s[0].isupper() and not any(ch.isdigit() or ch == "," for ch in s)


def qid(u):
    return u.rsplit("/", 1)[-1]


def user_message(prompt, instr):
    return prompt + "\n\n" + instr


def candidates_ok(prompt, instr, cands):
    P = wrt.Prompt(user_message(prompt, instr))
    if any(wrt.no_copy_fail(P, c) for c in cands):
        return False
    ok, _ = wrt.distinct_first_tokens(cands)
    return ok


def countries():
    rows = json.load(open(os.path.join(W, "control_countries_2026-12-11.json")))["results"]["bindings"]
    C = {}
    for b in rows:
        c = qid(b["c"]["value"])
        e = C.setdefault(c, {"label": b["cLabel"]["value"], "sov": b["sov"]["value"] == "true",
                             "P36": {}, "P37": {}, "P30": {}, "P38": {}})
        for key, prop in (("cap", "P36"), ("lang", "P37"), ("cont", "P30"), ("cur", "P38")):
            if key in b:
                e[prop][qid(b[key]["value"])] = b[key + "Label"]["value"]
    return C


def answer_for(kind, c):
    vals = c[PROP[kind]]
    if len(vals) != 1:
        return None, None
    q, label = next(iter(vals.items()))
    if kind in ("capital", "language"):
        a = label.removesuffix(" language")
        return (a, q) if a.isalpha() else (None, None)
    if kind == "continent":
        return (label, q) if label in CONTINENTS[:4] else (None, None)
    a = label.split()[-1].lower()
    if label.lower() == "pound sterling":
        a = "pound"
    if a == "bir":          # Wikidata's English label misspells the Ethiopian birr
        a = "birr"
    return (a, q) if a.isalpha() else (None, None)


def persons():
    rows = json.load(open(os.path.join(W, "control_persons_2026-12-11.json")))["bindings"]
    P = {}
    for b in rows:
        p = qid(b["p"]["value"])
        e = P.setdefault(p, {"label": b["pLabel"]["value"], "links": int(b["links"]["value"]),
                             "born": int(b["b"]["value"][:4]), "places": set(), "countries": set()})
        e["places"].add(qid(b["place"]["value"]))
        e["countries"].add(qid(b["country"]["value"]))
    return P


def build_new():
    C, P = countries(), persons()
    pools = {k: sorted({answer_for(k, c)[0] for c in C.values() if c["sov"] and answer_for(k, c)[0]}) for k in TEMPLATES}
    pools["continent"] = CONTINENTS
    pools["language"] = [x for x in pools["language"] if x != "Putonghua"]
    order = sorted(P, key=lambda p: (-P[p]["links"], p))
    used_country = collections.Counter()
    got = {k: [] for k in TEMPLATES}
    kinds = list(TEMPLATES)
    skipped = collections.Counter()
    turn = 0
    for p in order:
        e = P[p]
        if len(e["places"]) != 1 or len(e["countries"]) != 1:
            skipped["several places or countries of birth"] += 1; continue
        c = next(iter(e["countries"]))
        if c not in C or not C[c]["sov"]:
            skipped["birth country not a current sovereign state"] += 1; continue
        if used_country[c] >= 2:
            skipped["country already used twice"] += 1; continue
        name = e["label"]
        if not looks_like_name(name):
            skipped["label does not look like a name"] += 1; continue
        if p in PERSON_OUT:
            skipped["left out by name: " + PERSON_OUT[p]] += 1; continue
        cl = C[c]["label"]
        if cl in CHANGED and e["born"] < CHANGED[cl][0]:
            skipped["country changed since birth: " + CHANGED[cl][1]] += 1; continue
        # the four kinds in turn; a person goes to the first kind, from the current turn, that still needs items
        # and that their country can answer
        placed = False
        for step in range(4):
            k = kinds[(turn + step) % 4]
            if len(got[k]) >= NEW_PER_KIND[k]:
                continue
            ans, aq = answer_for(k, C[c])
            if not ans:
                continue
            if k == "capital" and cl in CAPITAL_MOVED and e["born"] < CAPITAL_MOVED[cl]:
                continue
            if k == "capital" and next(iter(e["places"])) in IN_CAPITAL:
                continue
            if k == "capital" and (cl == "Israel" or cl.lower() in ans.lower() or ans.lower() in cl.lower()):
                continue
            if k == "capital" and next(iter(e["places"])) in IN_BRUSSELS_REGION:
                continue
            if k == "currency" and cl in CURRENCY_FROM and e["born"] < CURRENCY_FROM[cl]:
                continue
            if k == "language" and cl in LANGUAGE_OUT:
                continue
            low = name.lower()
            if C[c]["label"].lower() in low or ans.lower() in low:
                continue
            rng = random.Random(f"0|{p}|{k}")
            prompt = TEMPLATES[k].format(p=name)
            others = [x for x in pools[k] if x != ans and x.lower() not in low and x not in NOT_WRONG.get((k, cl), set())]
            for _ in range(200):
                wrong = rng.sample(others, 4)
                if candidates_ok(prompt, WORD, [ans] + wrong):
                    break
            else:
                continue
            place = next(iter(e["places"]))
            got[k].append({
                "name": f"new-{k}-{p}", "origin": "new (Wikidata, read 2026-12-11)", "kind": k,
                "prompt": prompt, "intermediate": C[c]["label"], "answer": ans, "wrong": wrong,
                "answer_instruction": WORD,
                "sources": [
                    {"url": WD + p, "property": "P19 (place of birth)", "value": WD + place, "read": "2026-12-11"},
                    {"url": WD + place, "property": "P17 (country)", "value": WD + c, "read": "2026-12-11"},
                    {"url": WD + c, "property": PROP[k] + f" ({k})", "value": WD + aq, "read": "2026-12-11"},
                ]})
            used_country[c] += 1
            turn = (turn + step + 1) % 4
            placed = True
            break
        if not placed:
            skipped["no kind left that the country can answer"] += 1
        if all(len(got[k]) >= NEW_PER_KIND[k] for k in kinds):
            break
    return [x for k in kinds for x in got[k]], dict(skipped), {k: len(v) for k, v in got.items()}


def main():
    study = json.load(open(os.path.join(wrt.DATA, "control_study.json")))
    items, failed = [], []
    for r in study["items"]:
        if "dropped" in r:
            continue
        r = dict(r, kind="study")
        if not candidates_ok(r["prompt"], r["answer_instruction"], [r["answer"]] + r["wrong"]):
            failed.append(r["name"] + ": the right answer or a wrong one fails the no-copy or distinct-first-token rule")
            continue
        items.append(r)
    # the new items fill the list to 100, shared as evenly as possible across the four kinds
    need = 100 - len(items)
    for i, k in enumerate(TEMPLATES):
        NEW_PER_KIND[k] = need // 4 + (1 if i < need % 4 else 0)
    new, skipped, per_kind = build_new()
    items += new
    assert len(items) == 100, len(items)
    # the cut, 50 and 50 with seed 0, made separately for the study's items and the new ones so that each half gets
    # about half of the study's items (section 9)
    half = {}
    study_names = sorted(x["name"] for x in items if x["kind"] == "study")
    new_names = sorted(x["name"] for x in items if x["kind"] != "study")
    random.Random(0).shuffle(study_names)
    random.Random(0).shuffle(new_names)
    a = (len(study_names) + 1) // 2
    for i, n in enumerate(study_names):
        half[n] = "A" if i < a else "B"
    for i, n in enumerate(new_names):
        half[n] = "A" if i < 50 - a else "B"
    for x in items:
        x["half"] = half[x["name"]]
    json.dump({"built": "2026-12-11", "rule": "item authoring spec 2.1 with amendments 17 and 18, section 9",
               "study_source": study["source"], "study_dropped": [r["name"] + ": " + r["dropped"] for r in study["items"] if "dropped" in r] + failed,
               "new_per_kind": per_kind, "new_skipped": skipped,
               "halves": {"A": sum(1 for x in items if x["half"] == "A"), "B": sum(1 for x in items if x["half"] == "B")},
               "study_in_A": sum(1 for x in items if x["half"] == "A" and x["kind"] == "study"),
               "items": items}, open(os.path.join(wrt.DATA, "control.json"), "w"), ensure_ascii=False, indent=1)
    print("items", len(items), "new by kind", per_kind, "skipped", skipped)


if __name__ == "__main__":
    main()
