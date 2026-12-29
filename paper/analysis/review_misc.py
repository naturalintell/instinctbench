import json, collections, numpy as np
from load import *
W=wide(); r=q(f"select id,evidence,state,label from '{REL}/real_errors/test/part-0.parquet' where family='real_filing_error_term'"); n=u=0
for i,e,s,l in r:
    if json.loads(e)["cause"]!="sign_flip": continue
    d=json.loads(s); S=d["signed_sum_of_terms"]; tol=max(d.get("rounding_tolerance",1.5),2)
    c=[t["role"] for t in d["terms"] if t["value"] is not None and abs(S-2*(1 if t["sign"]=="+" else -1)*t["value"])<=tol]; n+=1; u+= c==[l]
print("sign-flip items",n,"exactly one term whose sign flip restores the identity, and it is the label:",u)
F=json.load(open("ledger/baselines_fair.json"))["families"] if os.path.exists("ledger/baselines_fair.json") else {}
print(sorted([(f,round(x["base"],2),round(max(x["haiku"],x["luna"]),2)) for f,x in F.items() if x["base"]>=max(x["haiku"],x["luna"])]))
q2=lambda c: q(f"select {c} from '{REL}/real_errors/test/part-0.parquet' group by 1,2 order by 1,2"); print(q2("family,label,count(*)")[:12] if False else q(f"select family,count(*),count(*) filter(where type='noul' and label='yes') from '{REL}/real_errors/test/part-0.parquet' group by 1"))
