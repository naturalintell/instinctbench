"""Documents other than SEC filings that still sit in two splits, matched on a normalised id or URL."""
import re, collections, sys
from load import *
con.execute(f"create table t as select id,family,split,source,source_id sid,source_url url,evidence ev from '{REL}/items/*/part-0.parquet' union all select id,family,'test',source,source_id,source_url,evidence from '{REL}/real_errors/test/part-0.parquet'")
R=q("select id,family,split,source,sid,url,ev from t")
urls=collections.Counter(r[5] for r in R)
print("URLs shared by the most items:",[(u,n) for u,n in urls.most_common(25)])
def show(name,key):
    D=collections.defaultdict(list)
    for r in R:
        k=key(r)
        if k: D[k].append(r)
    X={k:v for k,v in D.items() if len({r[2] for r in v})>1}; print("==",name,"keys",len(D),"in two splits",len(X)); c=collections.Counter()
    for v in X.values(): c[tuple(sorted({(r[1],r[2]) for r in v}))]+=1
    for k,n in c.most_common(12): print("  ",n,k)
    [print("     e.g.",k,[(r[1],r[2],r[4],r[5]) for r in v][:3]) for k,v in list(X.items())[:3]]
show("Federal Register document number",lambda r:(re.search(r"(?:/d/|federal-register:|^)((?:19|20)\d\d-\d{4,6}|[A-Z]\d-\d{4,6})\b",r[5] or "") or re.search(r"\b((?:19|20)\d\d-\d{4,6})\b",r[4] or "") if "federal" in (r[3] or "") else None) and (re.search(r"(?:/d/|federal-register:)((?:19|20)\d\d-\d{4,6}|[A-Z]\d-\d{4,6})",(r[5] or "")+" "+(r[4] or "")) or [None,None])[1])
show("CFR section, chunk suffix removed",lambda r: re.sub(r"#\d+$","",r[4]) if r[3] and "ecfr" in r[3] and r[4] else None)
show("specific URL (under 60 items)",lambda r: re.sub(r"#.*$","",r[5]) if r[5] and urls[r[5]]<60 and len(r[5])>35 and "sec.gov/Archives" not in r[5] and "browse-edgar" not in r[5] else None)
show("source and id, chunk suffix removed",lambda r:(r[3],re.sub(r"#\d+$","",r[4])) if r[4] and r[4]!="None" and not re.search(r"\d{10}-\d\d-\d{6}",r[4]) and "connecticut" not in r[3] else None)
