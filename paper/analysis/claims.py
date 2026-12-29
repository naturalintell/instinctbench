"""Sensitivity checks for the claims in the outline."""
import json, collections, sys, numpy as np
from load import *
rng = np.random.default_rng(7); part = sys.argv[1]; ev, R = leaderboard(); F, L = R["jev-1.16.0"], R["claude-sonnet-5.6-thinking"]
gmap = {i: x["group"] for i, x in ev.items()}
def boot(vals, B=4000):  # vals dict id->np value(s); resample source documents
    gs = collections.defaultdict(list); [gs[gmap[i]].append(v) for i, v in vals.items()]
    s = np.array([np.sum(v, 0) for v in gs.values()], float); n = np.array([len(v) for v in gs.values()]); k = rng.integers(0, len(n), (B, len(n)))
    r = np.array([s[j].sum(0) / n[j].sum() for j in k]); return np.percentile(r, [2.5, 97.5], axis=0)
if part == "cascade":   # threshold chosen on one half of the documents, applied to the other
    ids = sorted(ev); C = {i: F[i]["probs"][F[i]["answer"]] for i in ids}; S = sorted(set(gmap.values())); out = []; price = lambda r, p: (r["tin"]*p[0]+r["tout"]*p[1])/1e6
    for _ in range(300):
        rng.shuffle(S); A = set(S[:len(S)//2]); a = sorted(C[i] for i in ids if gmap[i] in A); t = a[int(.3*len(a))]; b = [i for i in ids if gmap[i] not in A]
        out.append((np.mean([C[i] < t for i in b]), np.mean([ok(L[i]) if C[i] < t else ok(F[i]) for i in b]), np.mean([ok(F[i]) for i in b]), np.mean([ok(L[i]) for i in b])))
    print("held-out cascade sent/acc/jev/sonnet", np.mean(out, 0).round(4), "sd", np.std(out, 0).round(4))
    # family macro mean and random deferral
    r = [np.mean([ok(L[i]) if rng.random() < .3 else ok(F[i]) for i in ids]) for _ in range(200)]; print("random 30% deferral", np.mean(r).round(4))
    d = {i: ok(L[i]) - (ok(L[i]) if C[i] < sorted(C.values())[int(.3*len(C))] else ok(F[i])) for i in ids}; print("sonnet minus cascade", np.mean(list(d.values())).round(4), boot(d).round(4))
    for m in (.021, .042):
        jc = np.mean([F[i]["tin"]*m/1e6 for i in ids])*1000; up = set(sorted(ids, key=lambda i: (C[i], i))[:round(.3*len(ids))]); print("jev price", m, "jev/1k", round(jc, 4), "cascade/1k", round(jc + 1000*sum(price(L[i], (2, 10)) for i in up)/len(ids), 3))
if part == "thresh":   # threshold for 5% error chosen on half, checked on the other half
    for m in ("claude-sonnet-5.6-thinking", "jev-1.16.0", "jev-1.14.0", "gpt-6-luna-reasoning", "nemotron-3.5-decision-8b"):
        r = R[m]; ids = [i for i in ev if "probs" in r[i]]; c = np.array([r[i]["probs"][r[i]["answer"]] for i in ids]); a = np.array([ok(r[i]) for i in ids]); g = np.array([gmap[i] for i in ids]); u = np.unique(g); E = []; V = []
        for _ in range(300):
            A = np.isin(g, rng.choice(u, len(u)//2, replace=False)); t = None
            for x in np.unique(c[A]):
                k = A & (c >= x)
                if 1 - a[k].mean() <= .05: t = x; break
            if t is None: V.append(0); continue
            k = ~A & (c >= t); E.append(1 - a[k].mean()); V.append(k.sum() / (~A).sum())
        print("%-30s held-out error %.3f (95th pct %.3f) coverage %.3f exceed5%% %.2f" % (m, np.mean(E), np.percentile(E, 95), np.mean(V), np.mean(np.array(E) > .05)))
if part == "ece":   # calibration intervals and same-interface groups
    for m, r in R.items():
        ids = [i for i in ev if "probs" in r[i]]; c = np.array([max(r[i]["probs"].values()) if m.startswith(("jev", "nem", "d3", "kev", "laya")) else r[i]["probs"][r[i]["answer"]] for i in ids]); a = np.array([ok(r[i]) for i in ids], float); b = np.minimum((c*10).astype(int), 9)
        def e(k): return sum(abs((c[k][b[k] == z] - a[k][b[k] == z]).sum()) for z in range(10))/len(k)
        bs = [e(rng.integers(0, len(ids), len(ids))) for _ in range(400)]; nf = [sum(abs((c[b == z] - y[b == z]).sum()) for z in range(10))/len(c) for y in (rng.random((200, len(c))) < c)]
        print("%-30s ECE %.3f [%.3f,%.3f] noise floor %.3f | conf-acc %+.3f | Brier(answer) %.4f" % (m, e(np.arange(len(ids))), *np.percentile(bs, [2.5, 97.5]), np.mean(nf), (c - a).mean(), ((c - a)**2).mean()))
if part == "jevver":   # Jev versions on the 'reasoning pays' kinds, leaderboard items
    V = json.load(open("ledger/verdicts.json")); RP = [f for f in V if V[f]["v"] == "reasoning pays"]; fam = collections.defaultdict(list); [fam[x["family"]].append(i) for i, x in ev.items()]
    for m in ("jev-1.13.0", "jev-1.14.0", "jev-1.16.0", "nemotron-3.5-decision-8b", "d3-flash", "kev-4b", "gemini-3.5-flash-lite-minimal", "grok-4.3-no-reasoning", "gpt-6-luna-no-reasoning", "claude-haiku-5.5-no-thinking"):
        a = [np.mean([ok(R[m][i]) for i in fam[f]]) for f in RP]; print("%-30s mean %.3f  kinds>=.9: %d of %d" % (m, np.mean(a), sum(x >= .9 for x in a), len(a)))
