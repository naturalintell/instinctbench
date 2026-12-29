import json, collections, numpy as np
from load import *
D=answers(ONESTEP,test_ids()); W=wide(); F=[r for r in D.values() if "probs" not in r]
print("failures",collections.Counter(str(r["error"])[:160] for r in F),collections.Counter(r["family"] for r in F).most_common(8),"cost",sum(r.get("usd",0) for r in F))
ok_=[r for r in D.values() if "probs" in r]
def ties(r): m=max(r["probs"].values()); return sum(abs(v-m)<1e-9 for v in r["probs"].values())
t=[r for r in ok_ if ties(r)>1]; print("ties",len(t),"noul",sum("yes" in r["probs"] for r in t),"ours correct",np.mean([ok(r) for r in t]),"expected if broken at random",np.mean([(r["probs"][r["label"]]>=max(r["probs"].values())-1e-9)/ties(r) for r in t])); print(collections.Counter(r["family"] for r in t).most_common(8))
fam=collections.defaultdict(list); [fam[r["family"]].append((r["probs"][r["label"]]>=max(r["probs"].values())-1e-9)/ties(r)) for r in ok_]; [fam[r["family"]].append(0.) for r in F]; print("macro acc with fractional ties, refusals wrong",np.mean([np.mean(v) for v in fam.values()]))
b=collections.defaultdict(list)
for r in ok_:
    if "yes" in r["probs"]: b["pred yes"].append(r["answer"]=="yes"); b["true yes"].append(r["label"]=="yes")
print({k:round(float(np.mean(v)),3) for k,v in b.items()})
# best-threshold check for yes/no kinds: is weakness a threshold issue?
for f in ("sba_guarantee_within_cap","assessment_ratio_check","bank_balance_sheet_check","pension_funding_status","auction_bid_to_cover"):
    R=[r for r in ok_ if r["family"]==f]; print(f,len(R),"acc %.3f"%np.mean([ok(r) for r in R]),"jev %.3f"%np.mean([ok(W["jev-1.16.0"][r["id"]]) for r in R]), end=" ")
    if "yes" in R[0]["probs"]: p=np.array([r["probs"]["yes"] for r in R]); y=np.array([r["label"]=="yes" for r in R]); print("best threshold acc %.3f"%max(np.mean((p>=z)==y) for z in np.unique(np.r_[p,1.1])))
    else: print()
