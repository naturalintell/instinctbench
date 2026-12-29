import duckdb,sys
from load import OLD,REL; A,B=OLD+"/data/release",REL
c=duckdb.connect()
for p in ("items/train/part-0","items/validation/part-0","items/test/part-0","real_errors/test/part-0","eval/test"):
    a,b="'%s/%s.parquet'"%(A,p),"'%s/%s.parquet'"%(B,p); n=lambda s:c.execute(s).fetchone()[0]
    print("%-26s old %8d new %8d | only in old %6d only in new %d"%(p,n(f"select count(*) from {a}"),n(f"select count(*) from {b}"),n(f"select count(*) from (select * from {a} except all select * from {b})"),n(f"select count(*) from (select * from {b} except all select * from {a})")))
