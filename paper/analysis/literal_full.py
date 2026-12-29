import re,os,duckdb
from load import *
c=duckdb.connect(); G=os.environ["BENCH"]+"/data/release/items/test/part-0.parquet"
sq=lambda s:re.sub(r"\s+"," ",s).strip(); D={}
for f,s,l in c.execute(f"select family,state,label from '{G}' where family like 'claim_vs_%'").fetchall():
    a,b=s.rsplit("STATEMENT",1); a,b=sq(a),sq(b); D.setdefault(f,[]).append(((b in a)==(l=="yes"),(b.lower() in a.lower())==(l=="yes")))
for f,v in sorted(D.items()): print(f,len(v),"case kept %.1f"%(100*sum(x[0] for x in v)/len(v)),"case ignored %.1f"%(100*sum(x[1] for x in v)/len(v)))
