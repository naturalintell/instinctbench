"""python scripts/filing_evidence.py <strict.parquet> -> adds the proof of each answer to core/filing_error_term.jsonl.

strict.parquet comes from the study that found the errors: one row per identity that does not hold, with the later filing whose value makes it hold.
A row is written only if the later filing is dated after the first one, its value closes the sum, and no other term has such a value ("unique" in the
study). The script stops if any item cannot be proved. "other_figures_changed" is the study's change_class: how much else the later filing changed for the period.
"""
import json, sys
from collections import defaultdict
import duckdb
CLASS = {"isolated": "none", "signs only": "signs only", "some": "some", "recast": "many"}; CORE = "core/filing_error_term.jsonl"; sign = lambda t: 1 if t["sign"] == "+" else -1

def main(path):
    c = duckdb.connect(); r = c.execute("select * from read_parquet(?) where strict and \"unique\"", [path]); cols = [d[0] for d in r.description]; by = defaultdict(list)
    for x in r.fetchall(): x = dict(zip(cols, x)); by[x["accn"], x["wrong_tag"]].append(x)
    items = [json.loads(l) for l in open(CORE)]; unproved = []
    for x in items:
        terms = json.loads(x["state"])["terms"]; total = sum(sign(t) * (t["value"] or 0) for t in terms); found = {}
        for t in terms:                                     # two terms can share one role, so try each
            if t["role"] != x["label"]: continue
            a, _, b = t["period"].partition(".."); start, end = (a, b) if b else (None, a); shown = t["value"] or 0
            for y in by[x["accn"], t["tag"]]:
                if y["cik"] == x["cik"] and y["fact_end"] == end and (y["fact_start"] or None) == start and y["reported"] == shown and y["other_filed"] > y["filed"] and abs(total + sign(t) * (y["other_value"] - shown)) <= 1e-9 * max(1, abs(shown)):
                    v = y["other_value"]; found[t["tag"], y["other_accn"], v] = {"wrong_tag": t["tag"], "period": t["period"], "filed_value": shown, "later_value": int(v) if v == int(v) else v, "later_filing": y["other_accn"], "later_form": y["other_form"], "later_filed": y["other_filed"], "other_figures_changed": CLASS[y["change_class"]]}
        if len(found) == 1: x["proof"] = next(iter(found.values()))
        else: unproved.append((x["accn"], x["label"], len(found)))
    print("items", len(items), "proved", len(items) - len(unproved), "not proved", unproved[:5])
    if unproved: sys.exit(1)
    with open(CORE, "w") as o: o.writelines(json.dumps(x, ensure_ascii=False) + "\n" for x in items)

if __name__ == "__main__": main(sys.argv[1])
