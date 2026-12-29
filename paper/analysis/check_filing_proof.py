"""For each real_filing_error_term item: does the later value in `evidence`, put in the labelled term, make the signed sum fit the tolerance, and is the later filing a different one?"""
import os, json, collections, duckdb
q = duckdb.connect().execute("select id,state,label,options,evidence,source_id from read_parquet(?) where family='real_filing_error_term'", [os.environ["BENCH"] + "/data/release/real_errors/test/part-0.parquet"]).fetchall()
n = collections.Counter(); ex = {}
for i, s, l, o, e, src in q:
    e = json.loads(e) if isinstance(e, str) else e; s = json.loads(s); n["items"] += 1
    k = next((k for k in e if "value" in k and "later" in k or k in ("later_value", "later_value")), None)
    t = [x for x in s["terms"] if x["tag"] == e["wrong_tag"] and x["value"] == e["filed_value"]]; t = [x for x in t if x["role"] == l] or t; n["label role is that term"] += len(t) == 1 and (t[0]["role"] == l or l.startswith(t[0]["role"]))
    if k is None or len(t) != 1: n["no value or term"] += 1; ex.setdefault("shape", (i, l, o, e, s["terms"])); continue
    sg = lambda x: -1 if x["sign"] == "-" else 1
    r = sum(sg(x) * (float(e[k]) if x is t[0] else x["value"]) for x in s["terms"]); f = sum(sg(x) * x["value"] for x in s["terms"])
    n["original fails"] += abs(f) > s["rounding_tolerance"]; n["corrected holds"] += abs(r) <= s["rounding_tolerance"] + 1e-6
    if abs(r) > s["rounding_tolerance"] + 1e-6: ex.setdefault("bad", (i, l, e, r, s["rounding_tolerance"]))
    a = [v for v in e.values() if isinstance(v, str) and len(v) == 20 and v.count("-") == 2]; n["later filing named"] += bool(a); n["later filing differs"] += any(v not in src for v in a)
print(dict(n)); print(ex)
