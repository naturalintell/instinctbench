"""Checks prompted by Codex review 1. Each part recomputes from released files with our own code."""
import json, re, sys, collections, numpy as np
from load import *
part = sys.argv[1] if len(sys.argv) > 1 else ""; rng = np.random.default_rng(11)
def flip(d, g, B=10000, by=True):
    """Two-sided sign-flip p for the item mean; signs are shared within a split key when by=True."""
    d = np.asarray(d, float)
    s = np.array([d[g == k].sum() for k in np.unique(g)]) if by else d
    s = s[s != 0]
    if len(s) == 0: return 1.
    if len(s) <= 13:
        z = (np.array(np.meshgrid(*[[-1, 1]] * len(s))).reshape(len(s), -1).T * s).sum(1); return float(np.mean(abs(z) >= abs(s.sum()) - 1e-9))
    z = (rng.choice([-1, 1], (B, len(s))) * s).sum(1); return float((1 + (abs(z) >= abs(s.sum()) - 1e-9).sum()) / (B + 1))
def bh(P):
    o = sorted(P, key=P.get); q, Q = 1., {}
    for i in range(len(o), 0, -1): q = min(q, P[o[i-1]] * len(o) / i); Q[o[i-1]] = q
    return Q
def groups():
    return dict(q(f"select id,\"group\" from '{REL}/items/test/part-0.parquet' union all select id,\"group\" from '{REL}/real_errors/test/part-0.parquet'"))
if part == "leak":
    r = q(f"select family,split,source_id from '{REL}/items/*/part-0.parquet'"); acc = re.compile(r"\d{10}-\d{2}-\d{6}"); T = collections.defaultdict(lambda: collections.defaultdict(list))
    for f, s, i in r:
        m = acc.search(i or ""); T[f][s].append(m[0] if m else i)
    n = 0; allT = collections.defaultdict(set)
    for f in T:
        for k in T[f]["train"]:
            if k and acc.fullmatch(k): allT[k].add(f)
    tot = hit = cross = 0
    for f in sorted(T):
        tr = set(T[f]["train"]) - {None, ""}; te = T[f]["test"]; h = sum(x in tr for x in te); c = sum(x in allT for x in te); tot += len(te); hit += h; cross += (c > 0 and sum(bool(allT.get(x)) or x in tr for x in te)) or h
        if h or c: print("%-34s test %5d share id with train, same kind %5d (%.0f%%); any kind %5d" % (f, len(te), h, 100*h/len(te), c))
    print("all test", tot, "same-kind overlap", hit, "any-kind overlap (accession numbers) or same-kind", cross)
if part == "cluster":
    W = wide(); G = groups(); H, h, L, l, J = (W[m] for m in ("claude-haiku-5.5-thinking", "claude-haiku-5.5-no-thinking", "gpt-6-luna-reasoning", "gpt-6-luna-no-reasoning", "jev-1.16.0")); fam = collections.defaultdict(list)
    for i in H: fam[H[i]["family"]].append(i)
    for nm, fn in (("reasoning on - off, mean of pairs", lambda i: (ok(H[i])-ok(h[i])+ok(L[i])-ok(l[i]))/2), ("reasoning chat models - Jev 1.16", lambda i: (ok(H[i])+ok(L[i]))/2-ok(J[i])), ("Jev 1.16 - chat, reasoning off", lambda i: ok(J[i])-(ok(h[i])+ok(l[i]))/2)):
        for by in (False, True):
            P, D = {}, {}
            for f, ids in fam.items(): d = np.array([fn(i) for i in ids]); D[f] = d.mean(); P[f] = flip(d, np.array([G[i] for i in ids]), by=by)
            Q = bh(P); print(nm, "| by split key" if by else "| by item", {c: (sum(D[f] >= c - 1e-9 and Q[f] < .05 for f in D), sum(D[f] <= -c + 1e-9 and Q[f] < .05 for f in D)) for c in (.05, .1, .15)}, "significant any size", sum(Q[f] < .05 and D[f] > 0 for f in D))
            if by: print("   >=.1 but not significant:", [(f, round(D[f], 3), round(Q[f], 3)) for f in D if D[f] >= .1 - 1e-9 and Q[f] >= .05]); json.dump({f: [D[f], Q[f]] for f in D}, open("ledger/cluster_%s.json" % nm[:8].strip().replace(" ", "_").replace("-", ""), "w"), indent=1)
if part == "front":
    ev, R = leaderboard(); ids = sorted(ev); g = np.array([ev[i]["group"] for i in ids]); u, inv = np.unique(g, return_inverse=True); K = rng.integers(0, len(u), (3000, len(u)))
    def ci(d): s = np.bincount(inv, d); n = np.bincount(inv); return np.percentile([s[k].sum()/n[k].sum() for k in K], [2.5, 97.5]).round(4)
    A = {m: np.array([ok(R[m][i]) for i in ids], float) for m in R}; cost = {m: np.array([(R[m][i].get("tin", 0)*p[0]+R[m][i].get("tout", 0)*p[1])/1e3 for i in ids]) for m, p in LEADER.items()}
    raw = {m: np.array([conf(R[m][i], False) if "probs" in R[m][i] else 0 for i in ids]) for m in R}
    for m in A:
        c = raw[m]; b = np.minimum((c*10).astype(int), 9); e = sum(abs((c[b == z]-A[m][b == z]).sum()) for z in range(10))/len(c); print("%-30s acc %.4f raw-ECE %.4f cost %.4f" % (m, A[m].mean(), e, cost[m].mean() if m in cost else 0))
    o = np.argsort(raw["jev-1.16.0"], kind="stable"); 
    for up in ("claude-sonnet-5.6-thinking", "gpt-6.2-sol-reasoning-medium", "gpt-6-luna-reasoning", "claude-haiku-5.5-thinking"):
        for sh in (.1, .2, .3, .5):
            k = np.zeros(len(ids), bool); k[o[:round(sh*len(ids))]] = True; a = np.where(k, A[up], A["jev-1.16.0"]); print("Jev->%-28s %.0f%% acc %.4f cost %.4f at 2x Jev price %.4f" % (up, sh*100, a.mean(), (cost["jev-1.16.0"]+k*cost[up]).mean(), (2*cost["jev-1.16.0"]+k*cost[up]).mean()))
            if sh == .3 and "sonnet" in up: print("   Sol medium alone minus this mix", (A["gpt-6.2-sol-reasoning-medium"]-a).mean().round(4), ci(A["gpt-6.2-sol-reasoning-medium"]-a))
    W = wide(); print("answer changes between two runs of the same item:")
    for m in W:
        s = [i for i in ids if i in W[m] and "answer" in W[m][i] and "answer" in R[m][i]]; ts = sum(W[m][i] == R[m][i] for i in s); print("  %-30s n %d changed %d identical records %d | acc run1 %.4f run2 %.4f" % (m, len(s), sum(W[m][i]["answer"] != R[m][i]["answer"] for i in s), ts, np.mean([ok(R[m][i]) for i in s]), np.mean([ok(W[m][i]) for i in s])))
if part == "term":
    ev, R = leaderboard(); W = wide(); r = q(f"select id,evidence,options,state,label from '{REL}/real_errors/test/part-0.parquet' where family='real_filing_error_term'"); C = {x[0]: json.loads(x[1])["cause"] for x in r}; print(collections.Counter(C.values()), "options", collections.Counter(len(json.loads(x[2])) for x in r))
    for m in W:
        a = collections.defaultdict(list); [a[C[i]].append(ok(W[m][i])) for i in C if i in W[m]]; print("  %-30s" % m, {k: (round(float(np.mean(v)), 2), len(v)) for k, v in a.items()})
    for x in r[:2]: print(x[3][:700], x[2], x[4], x[1], "\n")
