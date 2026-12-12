"""The supply count for family 2, line length (item authoring spec, sections 1 step 3 and 5).

Counts how many passages each slice's books yield, filter by filter, with the further-step task line as
section 5 writes it and with the proposed rewording. Writes data/supply/supply-count-family-2.json. Nothing
written holds book text, only counts.
Run: ../../.venv/bin/python -I src/supply_count_family2.py
"""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wrt, fam2

SEED = {"reserve": 1, "A": 2, "B": 3}     # as in src/supply_count.py
NEED = {"reserve": 40, "A": 60, "B": 60}


def main():
    t0 = time.time()
    items, padding = fam2.books()
    slices = wrt.cut(items, seed=0)
    report = {"date": time.strftime("%Y-%m-%d"), "books_for_items": len(items), "padding_books": padding,
              "slices": {k: v for k, v in slices.items()}, "need": NEED, "runs": {}}
    runs = (("reworded, rounded half up (ruled 2026-12-11)", fam2.TASK_FURTHER_REWORDED),) if "--ruled" in sys.argv else \
        (("as written", fam2.TASK_FURTHER_AS_WRITTEN), ("proposed rewording", fam2.TASK_FURTHER_REWORDED))
    for label, line in runs:
        fam2.TASK["further"] = line
        run = {}
        for sl, bs in slices.items():
            per_book, rej = {}, {}
            for b in bs:
                got, r = fam2.build_book(b, SEED[sl])
                per_book[b] = len(got)
                for k, v in r.items():
                    rej[k] = rej.get(k, 0) + v
            classes = {}
            run[sl] = {"books": len(bs), "passages_by_book": per_book, "total": sum(per_book.values()),
                       "need": NEED[sl], "short": sum(per_book.values()) < NEED[sl], "rejections": rej}
            print(label, sl, len(bs), "books,", sum(per_book.values()), "passages, need", NEED[sl], flush=True)
        report["runs"][label] = run
    fam2.TASK["further"] = fam2.TASK_FURTHER_REWORDED
    path = os.path.join(wrt.DATA, "supply", "supply-count-family-2" + ("-ruled-2026-12-11" if "--ruled" in sys.argv else "") + ".json")
    json.dump(report, open(path, "w"), indent=1)
    print("written", path, f"in {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
