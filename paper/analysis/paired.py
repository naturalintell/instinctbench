import json, collections, numpy as np
from load import *
rng=np.random.default_rng(5); ev,R=leaderboard(); ids=sorted(ev); u,inv=np.unique([ev[i]["group"] for i in ids],return_inverse=True); by=[np.where(inv==k)[0] for k in range(len(u))]
def ece(c,a,k): b=np.minimum((c[k]*10).astype(int),9); return abs(np.bincount(b,c[k]-a[k],10)).sum()/len(k)
X={m:(np.array([conf(R[m][i],False) for i in ids]),np.array([ok(R[m][i]) for i in ids],float)) for m in ("jev-1.16.0","jev-1.14.0")}
D=[ece(*X["jev-1.16.0"],k)-ece(*X["jev-1.14.0"],k) for k in (np.concatenate([by[j] for j in rng.integers(0,len(u),len(u))]) for _ in range(1500))]
al=np.arange(len(ids)); print("calibration error 1.16 minus 1.14: %.4f"%(ece(*X["jev-1.16.0"],al)-ece(*X["jev-1.14.0"],al)),np.percentile(D,[2.5,97.5]).round(4))
F=json.load(open("ledger/baselines_fair.json")); W=wide(); G=dict(q(f"select id,\"group\" from '{REL}/items/test/part-0.parquet'")); P={};M={}
for f,c in F["correct"].items():
    d=collections.defaultdict(float)
    for i,v in c.items(): d[G[i]]+=v-(ok(W["claude-haiku-5.5-thinking"][i])+ok(W["gpt-6-luna-reasoning"][i]))/2
    s=np.array([x for x in d.values() if x]); M[f]=sum(d.values())/len(c); P[f]=1. if not len(s) else (1+(abs((rng.choice([-1,1],(10000,len(s)))*s).sum(1))>=abs(s.sum())-1e-9).sum())/10001
o=sorted(P,key=P.get); z,Q=1.,{}
for i in range(len(o),0,-1): z=min(z,P[o[i-1]]*len(o)/i); Q[o[i-1]]=z
print("baseline ahead of reasoning mean, q<.05:",sum(M[f]>0 and Q[f]<.05 for f in o),[(f,round(M[f],2)) for f in o if M[f]>0 and Q[f]<.05]); print("reasoning ahead, q<.05:",sum(M[f]<0 and Q[f]<.05 for f in o))
