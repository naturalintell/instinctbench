"""R3-R5 again with items joined when they share a split key or a published document (connected components within a kind)."""
import json, re, collections, sys, numpy as np
sys.argv=["x","none"]
from load import *
from codex1 import flip, bh
import luna_audit as _  # prints the tie audit
M={}
for i,g,s,u in q(f"select id,\"group\",source_id,source_url from '{REL}/items/test/part-0.parquet' union all select id,\"group\",source_id,source_url from '{REL}/real_errors/test/part-0.parquet'"):
    a=re.search(r"\d{10}-\d{2}-\d{6}",s or ""); f=re.search(r"federalregister\.gov/(?:d|documents/\d+/\d+/\d+)/([A-Z0-9]+-\d+)",u or ""); M[i]=(g,a[0] if a else f[1] if f else None)
FULL={}
for (i,f) in q(f"select id,family from '{REL}/items/test/part-0.parquet' union all select id,family from '{REL}/real_errors/test/part-0.parquet'"): FULL.setdefault(f,[]).append(i)
WIDE=False
def cl(ids,f):
    P={}
    def find(x):
        P.setdefault(x,x)
        while P[x]!=x: P[x]=P[P[x]]; x=P[x]
        return x
    for i in (FULL[f] if WIDE else ids):
        g,d=M[i]
        if d: P[find(("d",d))]=find(("g",g))
        else: find(("g",g))
    n={}; return np.array([n.setdefault(find(("g",M[i][0])),len(n)) for i in ids])
W=wide(); D=answers(ONESTEP,test_ids()); h,H,l,L,J=(W[k] for k in ("claude-haiku-5.5-no-thinking","claude-haiku-5.5-thinking","gpt-6-luna-no-reasoning","gpt-6-luna-reasoning","jev-1.16.0"))
fam=collections.defaultdict(list); [fam[H[i]["family"]].append(i) for i in H]
def run(name,fn,F):
    P,m,n={},{},{}
    for f,I in F.items(): d=np.array([fn(f,i) for i in I],float); c=cl(I,f); m[f]=d.mean(); n[f]=len(set(c)); P[f]=flip(d,c)
    Q=bh(P); print("%-34s >=10 pts & q<.05: %d ahead %d behind | any size: %d ahead %d behind"%(name,sum(m[f]>=.1-1e-9 and Q[f]<.05 for f in m),sum(m[f]<=-.1+1e-9 and Q[f]<.05 for f in m),sum(m[f]>0 and Q[f]<.05 for f in m),sum(m[f]<0 and Q[f]<.05 for f in m))); return m,Q,n
def frac(r): 
    if "probs" not in r: return 0.
    x=max(r["probs"].values()); return (r["probs"][r["label"]]>=x-1e-9)/sum(abs(v-x)<1e-9 for v in r["probs"].values())
for WIDE in (False,True):
  print("--- links through","all test items of the kind" if WIDE else "sampled items only")
  a4=run("R4 Luna on - one-step",lambda f,i:ok(L[i])-ok(D[i]),fam); print("    borderline:",[(f,round(a4[0][f],3),round(a4[1][f],3),a4[2][f]) for f in a4[0] if a4[0][f]>=.1-1e-9 and .01<a4[1][f]<.3])
  run("R3 on - off, two pairs",lambda f,i:(ok(H[i])-ok(h[i])+ok(L[i])-ok(l[i]))/2,fam); run("R4 with fractional ties",lambda f,i:ok(L[i])-frac(D[i]),fam); run("Chat reasoning - Jev 1.16",lambda f,i:(ok(H[i])+ok(L[i]))/2-ok(J[i]),fam)
  C=json.load(open("ledger/baselines_fair.json"))["correct"]; m,Q,n=run("R5 classifier - reasoning mean",lambda f,i:C[f][i]-(ok(H[i])+ok(L[i]))/2,{f:list(c) for f,c in C.items()})
  print([(f,round(m[f],3),round(Q[f],3),n[f]) for f in sorted(m,key=lambda f:-m[f]) if m[f]>.03][:9])
