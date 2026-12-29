import json, collections, numpy as np
from load import *
ev, R = leaderboard(); out = {}
def ece(c, a, n=10):
    b = np.minimum((np.array(c) * n).astype(int), n - 1); c, a = np.array(c), np.array(a, float)
    return sum(abs(c[b == k].sum() - a[b == k].sum()) for k in range(n)) / len(c)
def cover(c, a, e):
    o = np.argsort(-np.array(c), kind="stable"); c = np.array(c)[o]; w = np.cumsum(1 - np.array(a, float)[o]); best = 0
    for i in range(len(c)):
        if i + 1 < len(c) and c[i + 1] == c[i]: continue
        if w[i] / (i + 1) <= e: best = (i + 1) / len(c)
    return best
def wil(k, n, z=1.96):
    p = k / n; d = 1 + z*z/n; m = p + z*z/2/n; s = z*((p*(1-p)/n + z*z/4/n/n) ** .5); return (m - s) / d, (m + s) / d
for m, r in R.items():
    g = [x for x in r.values() if "probs" in x]; a = [ok(x) for x in r.values()]; k = sum(a)
    d = dict(n=len(r), missing=len(set(ev) - set(r)), failed=len(r) - len(g), acc=k / len(r), ci=wil(k, len(r)), labels_match=all(x["label"] == ev[i]["label"] for i, x in r.items()),
      ece=ece([conf(x) for x in g], [ok(x) for x in g]), ece_noflip=ece([conf(x, False) for x in g], [ok(x) for x in g]), below_chance=sum(x["probs"][x["answer"]] < 1/len(x["probs"]) for x in g), mean_conf=float(np.mean([conf(x) for x in g])),
      cover5=cover([conf(x) if "probs" in x else 0 for x in r.values()], a, .05), distinct_conf=len({round(conf(x), 3) for x in g}))
    ms = sorted(x["ms"] for x in g if "ms" in x); d["timed"] = len(ms); d["p50"] = ms[len(ms) // 2] if ms else None; d["batch"] = sum(bool(x.get("batch")) for x in g); d["served"] = dict(collections.Counter(x.get("served") for x in g)); d["retried"] = sum(x.get("tries", 1) > 1 for x in g)
    if m in LEADER: i, o = LEADER[m]; d["usd1k"] = 1000 * np.mean([(x["tin"] * i + x["tout"] * o) / 1e6 for x in g]); d["tout"] = float(np.mean([x["tout"] for x in g])); d["tout_median"] = float(np.median([x["tout"] for x in g]))
    out[m] = d; print("%-30s n%d miss%d fail%d lab%s acc %.4f (%.3f-%.3f) ece %.3f noflip %.3f below %d meanc %.3f cov5 %.3f p50 %s timed %d batch %d usd %.4f tout %.0f/%.0f dc %d retry %d %s" % (m, d["n"], d["missing"], d["failed"], d["labels_match"], d["acc"], *d["ci"], d["ece"], d["ece_noflip"], d["below_chance"], d["mean_conf"], d["cover5"], d["p50"] and round(d["p50"]), d["timed"], d["batch"], d.get("usd1k", 0), d.get("tout", 0), d.get("tout_median", 0), d["distinct_conf"], d["retried"], d["served"]))
F, L = R["jev-1.16.0"], R["claude-sonnet-5.6-thinking"]
I = sorted(F, key=lambda i: (conf(F[i]), i)); n = len(I); c = round(.3 * n); up = set(I[:c]); usd = lambda r, p: (r["tin"] * p[0] + r["tout"] * p[1]) / 1e6
out["cascade30"] = dict(acc=np.mean([ok(L[i]) if i in up else ok(F[i]) for i in I]), usd1k=1000 * (sum(usd(F[i], LEADER["jev-1.16.0"]) for i in I) + sum(usd(L[i], LEADER["claude-sonnet-5.6-thinking"]) for i in up)) / n)
print("cascade", out["cascade30"]); json.dump(out, open("ledger/recompute.json", "w"), indent=1, default=float)
