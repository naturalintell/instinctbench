"""Follow-ups: reasoning tokens actually used, trained baselines vs models, natural prevalence, real errors, split leakage."""
import json, collections, sys, numpy as np
from load import *
ev, R = leaderboard(); part = sys.argv[1]
if part == "tokens":
    W = wide()
    for m, r in list(R.items()) + [("wide " + k, v) for k, v in W.items()]:
        t = np.array([x.get("tout", 0) for x in r.values()]); b = [x for x in r.values()]
        if t.max() > 0: print("%-34s median %d p90 %d share<=25 %.2f | acc when<=25 %.3f, >25 %.3f" % (m, np.median(t), np.percentile(t, 90), (t <= 25).mean(), np.mean([ok(x) for x in b if x.get("tout", 0) <= 25] or [np.nan]), np.mean([ok(x) for x in b if x.get("tout", 0) > 25] or [np.nan])))
if part == "base":
    B = json.load(open(BENCH + "/data/baselines.json")); V = json.load(open("ledger/verdicts.json")); by = collections.defaultdict(list)
    for i, x in ev.items(): by[x["family"]].append(i)
    c = collections.Counter(); rows = []
    for f, v in V.items():
        b = max(z for k, z in B[f].items() if k != "test_n"); tr = max([z for k, z in B[f].items() if k in ("words", "numbers")] or [0]); rows.append((f, b, tr, v["fast"], v["slow"], v["jev"], B[f]["test_n"]))
    print("trained baseline exists", sum(r[2] > 0 for r in rows), "| >= fast", sum(r[2] >= r[3] for r in rows if r[2]), "| >= slow", sum(r[2] >= r[4] for r in rows if r[2]), "| >= jev", sum(r[2] >= r[5] for r in rows if r[2]))
    print([(r[0], round(r[2], 2), round(r[3], 2), round(r[4], 2), round(r[5], 2)) for r in sorted(rows, key=lambda r: r[4] - r[2]) if r[2] >= r[4]])
    inj = {f for (f,) in q(f"select distinct family from '{REL}/eval/test.parquet' where label_origin='injected_error'")}; print("injected-error trained", sorted([(round(r[2], 2), r[0]) for r in rows if r[0] in inj], reverse=True))
if part == "prev":
    S = json.load(open(BENCH + "/data/build_stats.json")); n = 0
    for f, s in S.items():
        if len(s.get("natural_labels", {})) == 2:
            a, b = s["natural_labels"], s["labels"]; pa = min(a.values()) / sum(a.values()); pb = min(b.values()) / sum(b.values())
            if abs(pa - pb) > .03: print("%-34s minority: candidates %.3f released %.3f" % (f, pa, pb)); n += 1
    print(n, "binary families shifted;", sum(s["conflicts_dropped"] for s in S.values()), "conflicting contents dropped")
if part == "real":
    for m, r in R.items():
        d = collections.defaultdict(list)
        for i, x in r.items():
            if ev[i]["family"].startswith("real_"): d[ev[i]["family"]].append(ok(x))
        print("%-30s" % m, {k: round(float(np.mean(v)), 2) for k, v in sorted(d.items())})
if part == "leak":
    P = f"['{REL}/items/train/part-0.parquet','{REL}/items/validation/part-0.parquet','{REL}/items/test/part-0.parquet','{REL}/real_errors/test/part-0.parquet']"
    print("groups in >1 split", q(f"select count(*) from (select \"group\" from read_parquet({P}) group by 1 having count(distinct split)>1)"))
    print("source_id (same source) in >1 split", q(f"select family,count(*) c from (select family,source,source_id from read_parquet({P}) where source_id<>'' group by all having count(distinct split)>1) group by 1 order by c desc limit 15"))
    print("identical state in train and test", q(f"select family,count(*) c from (select family,state from read_parquet({P}) group by all having bool_or(split='train') and bool_or(split='test')) group by 1 order by 2 desc limit 10"))
    print("total groups incl. real", q(f"select count(distinct \"group\"),count(distinct source||source_id) from read_parquet({P})"))
    print("groups per family smallest", q(f"select family,count(distinct \"group\") c,count(*) n from read_parquet({P}) group by 1 order by 2 limit 14"))
