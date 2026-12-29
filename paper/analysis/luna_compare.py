"""One-step Luna (Decisions API) against Luna and Haiku with reasoning off/on and Jev 1.16, same items."""
import json, collections, numpy as np, sys
sys.argv=["x","none"]
from load import *
from codex1 import flip, bh, groups
D=answers(ONESTEP,test_ids()); W=wide(); G=groups(); V=json.load(open("ledger/verdicts.json")); ev=eval_items()
off,on,hon,J=W["gpt-6-luna-no-reasoning"],W["gpt-6-luna-reasoning"],W["claude-haiku-5.5-thinking"],W["jev-1.16.0"]
ids=list(D); print("answered",sum("probs" in D[i] for i in ids),"of",len(D),"refused, counted as wrong",sum("probs" not in D[i] for i in ids),"cost $%.3f"%sum(r.get("usd",0) for r in D.values()),"served",{r.get("served") for r in D.values()},"reasoning/output tokens",sum(r.get("tout",0) for r in D.values()))
fam=collections.defaultdict(list); [fam[D[i]["family"]].append(i) for i in ids]
A=lambda R,I: float(np.mean([ok(R[i]) for i in I])); T={f:dict(dec=A(D,I),off=A(off,I),on=A(on,I),jev=A(J,I)) for f,I in fam.items()}
RP=[f for f in V if V[f]["v"]=="reasoning pays"]; FE=[f for f in V if V[f]["v"]=="fast is enough"]
for n,S in (("all kinds",list(T)),("28 reasoning pays",RP),("30 fast is enough",FE)): print("%-20s"%n,{k:(round(np.mean([T[f][k] for f in S]),3),sum(T[f][k]>=.9 for f in S)) for k in ("off","dec","on","jev")},"(mean, kinds >=.9)")
dem=collections.defaultdict(list); [dem[V[f]["demand"]].append(f) for f in V]
for d,S in dem.items(): print("  %-9s %2d"%(d,len(S)),{k:round(np.mean([T[f][k] for f in S]),3) for k in ("off","dec","on","jev")})
for n,a,b in (("Luna reasoning on - off (chat)",on,off),("Luna reasoning on - one-step",on,D),("Luna one-step - chat off",D,off),("Jev 1.16 - Luna one-step",J,D)):
    P,M={},{}
    for f,I in fam.items(): d=np.array([ok(a[i])-ok(b[i]) for i in I],float); M[f]=d.mean(); P[f]=flip(d,np.array([G[i] for i in I]))
    Q=bh(P); print("%-32s mean %+.3f | ahead >=10 pts & q<.05: %d | behind: %d"%(n,np.mean(list(M.values())),sum(M[f]>=.1-1e-9 and Q[f]<.05 for f in M),sum(M[f]<=-.1+1e-9 and Q[f]<.05 for f in M)),"of the 28:",sum(M[f]>=.1-1e-9 and Q[f]<.05 for f in RP))
al=[i for i in ids if i in ev]; print("leaderboard set, refusals wrong: n",len(al),"acc %.4f"%np.mean([ok(D[i]) for i in al])); E_=[i for i in al if "probs" in D[i]]; c=np.array([max(D[i]["probs"].values()) for i in E_]); a=np.array([ok(D[i]) for i in E_],float); b=np.minimum((c*10).astype(int),9)
print("leaderboard set n",len(E_),"acc %.4f"%a.mean(),"ECE %.4f"%(sum(abs((c[b==z]-a[b==z]).sum()) for z in range(10))/len(a)),"p50 ms %.0f"%np.median([D[i]["ms"] for i in E_]),"$/1k %.4f"%(1000*np.mean([D[i]["usd"] for i in E_])),"exact .5 ties",sum(abs(x-.5)<1e-9 for x in c)); json.dump(T,open("ledger/luna_decisions.json","w"),indent=1)
