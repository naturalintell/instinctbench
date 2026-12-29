"""Verdicts under uncertainty: recomputation, bootstrap stability, each pair alone, and a real System One model on the same items."""
import json, collections, numpy as np
from scipy.stats import binomtest
from load import *
rng = np.random.default_rng(20261228); W = wide(); pub = {json.loads(l)["family"]: json.loads(l) for l in open(REL + "/index/families.jsonl")}
meta = {i: (f, g, d, t, l) for i, f, g, d, t, l in q(f"select id,family,\"group\",demand,type,label from read_parquet(['{REL}/items/test/part-0.parquet','{REL}/real_errors/test/part-0.parquet'])")}
HQ, HS, LQ, LS, J = (W[k] for k in ("claude-haiku-5.5-no-thinking", "claude-haiku-5.5-thinking", "gpt-6-luna-no-reasoning", "gpt-6-luna-reasoning", "jev-1.16.0"))
ids = sorted(set(HQ) & set(HS) & set(LQ) & set(LS)); fam = collections.defaultdict(list)
for i in ids: fam[meta[i][0]].append(i)
print("items", len(ids), "families", len(fam), "per family", collections.Counter(len(v) for v in fam.values()), "failures", {k: sum("error" in r for r in v.values()) for k, v in W.items()})
def bh(p):
    p = np.asarray(p); o = np.argsort(p); q = np.minimum.accumulate((p[o] * len(p) / np.arange(1, len(p) + 1))[::-1])[::-1]; r = np.empty_like(q); r[o] = np.minimum(q, 1); return r
def signflip(d, B=20000):
    d = d[d != 0]
    if len(d) == 0: return 1.
    s = rng.choice([-1, 1], size=(B, len(d))); return (1 + (abs((s * d).sum(1)) >= abs(d.sum()) - 1e-9).sum()) / (B + 1)
def verdict(gap, q_, fast, slow): return "reasoning pays" if gap >= .1 - 1e-12 and q_ < .05 else "reasoning hurts" if gap <= -.1 + 1e-12 and q_ < .05 else "fast is enough" if fast >= .9 - 1e-12 else "hard for both" if slow < .75 - 1e-12 else "no clear gap"
T = {}
for f, I in fam.items():
    A = {k: np.array([ok(r[i]) for i in I], float) for k, r in (("hq", HQ), ("hs", HS), ("lq", LQ), ("ls", LS))}; I2 = [i for i in I if i in J]
    d = ((A["hs"] - A["hq"]) + (A["ls"] - A["lq"])) / 2; g = [meta[i][1] for i in I]
    T[f] = dict(n=len(I), groups=len(set(g)), demand=meta[I[0]][2], fast=(A["hq"].mean() + A["lq"].mean()) / 2, slow=(A["hs"].mean() + A["ls"].mean()) / 2, gap=d.mean(), p=signflip(d), haiku=(A["hq"].mean(), A["hs"].mean()), luna=(A["lq"].mean(), A["ls"].mean()),
        jev_n=len(I2), jev=float(np.mean([ok(J[i]) for i in I2])) if I2 else None, A=A, g=g, ph=signflip(A["hs"] - A["hq"]), pl=signflip(A["ls"] - A["lq"]))
F = sorted(T); q_ = bh([T[f]["p"] for f in F]); qh = bh([T[f]["ph"] for f in F]); ql = bh([T[f]["pl"] for f in F])
for f, a, b, c in zip(F, q_, qh, ql): x = T[f]; x["q"] = a; x["v"] = verdict(x["gap"], a, x["fast"], x["slow"]); x["vh"] = verdict(x["haiku"][1] - x["haiku"][0], b, *x["haiku"]); x["vl"] = verdict(x["luna"][1] - x["luna"][0], c, *x["luna"])
print("verdicts", collections.Counter(x["v"] for x in T.values()), "differs from published", [(f, T[f]["v"], pub[f]["verdict"]) for f in F if T[f]["v"] != pub[f]["verdict"]])
print("clustered families", [(f, T[f]["n"], T[f]["groups"]) for f in F if T[f]["groups"] < .9 * T[f]["n"]])
print("haiku alone", collections.Counter(x["vh"] for x in T.values()), "luna alone", collections.Counter(x["vl"] for x in T.values()), "agree", sum(x["vh"] == x["vl"] for x in T.values()), "both pays", sum(x["vh"] == x["vl"] == "reasoning pays" for x in T.values()))
print("cross", collections.Counter((x["vh"], x["vl"]) for x in T.values()).most_common())
# bootstrap by source document: how often does each family keep its verdict (significance kept through the re-estimated p by normal approx.)
from math import erfc, sqrt
B = 2000; keep = collections.Counter(); dist = {f: collections.Counter() for f in F}; reps = {}
for f in F:
    x = T[f]; gs = sorted(set(x["g"])); idx = [np.array([k for k, z in enumerate(x["g"]) if z == u]) for u in gs]; M = np.stack([np.bincount(rng.integers(0, len(gs), len(gs)), minlength=len(gs)) for _ in range(B)])
    w = np.zeros((B, x["n"]));
    for c, k in enumerate(idx): w[:, k] = M[:, [c]]
    s = w.sum(1); mean = lambda a: (w * a).sum(1) / s; fa = mean((x["A"]["hq"] + x["A"]["lq"]) / 2); sl = mean((x["A"]["hs"] + x["A"]["ls"]) / 2); reps[f] = (fa, sl, sl - fa, (sl - fa).std())
P = np.array([[erfc(abs(g) / max(reps[f][3], 1e-9) / sqrt(2)) for g in reps[f][2]] for f in F]); Q = np.stack([bh(P[:, b]) for b in range(B)], 1); tot = collections.defaultdict(list)
for b in range(B):
    c = collections.Counter()
    for k, f in enumerate(F): v = verdict(reps[f][2][b], Q[k, b], reps[f][0][b], reps[f][1][b]); dist[f][v] += 1; c[v] += 1
    for v in ("reasoning pays", "fast is enough", "hard for both", "no clear gap"): tot[v].append(c[v])
print("bootstrap counts 2.5/50/97.5", {v: np.percentile(z, [2.5, 50, 97.5]).tolist() for v, z in tot.items()})
for f in F: T[f]["stable"] = dist[f][T[f]["v"]] / B; T[f]["fast_lo"], T[f]["fast_hi"] = np.percentile(reps[f][0], [2.5, 97.5]); T[f]["gap_lo"], T[f]["gap_hi"] = np.percentile(reps[f][2], [2.5, 97.5]); T[f]["slow_lo"], T[f]["slow_hi"] = np.percentile(reps[f][1], [2.5, 97.5])
for v in ("reasoning pays", "fast is enough", "hard for both", "no clear gap"):
    z = [f for f in F if T[f]["v"] == v]; print("%-15s %d  stable>=.95: %d  >=.8: %d" % (v, len(z), sum(T[f]["stable"] >= .95 for f in z), sum(T[f]["stable"] >= .8 for f in z)), "| unstable:", ", ".join("%s %.2f" % (f, T[f]["stable"]) for f in z if T[f]["stable"] < .8))
FE = [f for f in F if T[f]["v"] == "fast is enough"]; print("fast enough with lower bound>=.9:", sum(T[f]["fast_lo"] >= .9 for f in FE), "| fast enough but significant gain q<.05:", [(f, round(T[f]["gap"], 3)) for f in FE if T[f]["q"] < .05])
RP = [f for f in F if T[f]["v"] == "reasoning pays"]; print("pays with gap lower bound>=.1:", sum(T[f]["gap_lo"] >= .1 for f in RP), "| q<.05 anywhere:", sum(T[f]["q"] < .05 for f in F))
print("== Jev 1.16 in one step on the same items"); print("n shared", sorted({T[f]["jev_n"] for f in F}))
for v in ("reasoning pays", "fast is enough", "hard for both", "no clear gap"):
    z = [f for f in F if T[f]["v"] == v and T[f]["jev"] is not None]; print("%-15s jev>=.9: %d of %d" % (v, sum(T[f]["jev"] >= .9 for f in z), len(z)))
for f in sorted(RP, key=lambda f: -T[f]["jev"]): x = T[f]; k = round(x["jev"] * x["jev_n"]); lo, hi = binomtest(k, x["jev_n"]).proportion_ci(method="wilson"); x["jev_lo"], x["jev_hi"] = lo, hi; print("  %-34s off %.2f on %.2f | jev %.3f (%.2f-%.2f) n%d" % (f, x["fast"], x["slow"], x["jev"], lo, hi, x["jev_n"]))
print("fast is enough but jev<.9:", [(f, round(T[f]["fast"], 2), round(T[f]["jev"], 2)) for f in FE if T[f]["jev"] < .9])
print("demand means", {d: (sum(1 for f in F if T[f]["demand"] == d), *[round(float(np.mean([T[f][k] for f in F if T[f]["demand"] == d])), 3) for k in ("fast", "slow", "jev")]) for d in sorted({x["demand"] for x in T.values()})})
json.dump({f: {k: v for k, v in x.items() if k not in "Ag"} for f, x in T.items()}, open("ledger/verdicts.json", "w"), indent=1, default=float)
