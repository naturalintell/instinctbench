import json, collections, numpy as np
from load import *
ev = eval_items(); T = test_ids(); seen = {}
for l in open(BENCH + "/results/runs/jev-1.16.0.jsonl"):
    r = json.loads(l); seen[r["id"]] = r["family"]
gone = {i: f for i, f in seen.items() if i not in ev}
print("eval items answered by Jev 1.16 and later replaced", len(gone), "still in test pool", sum(i in T for i in gone), collections.Counter(gone.values()).most_common())
V = json.load(open("ledger/verdicts.json")); c = collections.Counter((x["demand"], x["v"]) for x in V.values()); [print(k, n) for k, n in sorted(c.items())]
for name, key in (("chat, reasoning off", "fast"), ("chat, reasoning on", "slow"), ("Jev 1.16", "jev")): print(name, "macro mean over kinds %.3f" % np.mean([x[key] for x in V.values()]))
short = [f for f, x in V.items() if x["v"] == "reasoning pays" and x["jev"] < .9]; print("pays and Jev below .9:", len(short), short)
print("pays, slow >= jev + .1:", [f for f, x in V.items() if x["v"] == "reasoning pays" and x["slow"] - x["jev"] >= .1])
print("not pays, slow >= jev + .1:", [(f, round(x["slow"] - x["jev"], 2)) for f, x in V.items() if x["v"] != "reasoning pays" and x["slow"] - x["jev"] >= .1])
# paired: Jev vs mean of the two reasoning setups on the same items
W = wide(); J, A, B = W["jev-1.16.0"], W["claude-haiku-5.5-thinking"], W["gpt-6-luna-reasoning"]; fam = collections.defaultdict(list)
for i in set(J) & set(A) & set(B): fam[J[i]["family"]].append((ok(A[i]) + ok(B[i])) / 2 - ok(J[i]))
rng = np.random.default_rng(3); P = {}
for f, d in fam.items():
    d = np.array(d); z = d[d != 0]; P[f] = 1. if len(z) == 0 else (1 + (abs((rng.choice([-1, 1], (10000, len(z))) * z).sum(1)) >= abs(z.sum()) - 1e-9).sum()) / 10001
o = sorted(P, key=P.get); q, Q = 1., {}
for i in range(len(o), 0, -1): q = min(q, P[o[i-1]] * len(o) / i); Q[o[i-1]] = q
g = {f: float(np.mean(d)) for f, d in fam.items()}; win = [f for f in g if g[f] >= .1 and Q[f] < .05]; lose = [f for f in g if g[f] <= -.1 and Q[f] < .05]
print("same rule, reasoning chat models vs Jev 1.16: reasoning ahead by >=10 points in", len(win), sorted((round(g[f], 2), f) for f in win)[::-1], "| Jev ahead", len(lose), lose); json.dump({f: (g[f], Q[f]) for f in g}, open("ledger/vs_jev.json", "w"), indent=1)
