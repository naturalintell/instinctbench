"""How many items each way of closing the filing overlap would remove."""
from load import *
con.execute(f"create table t as select id,family,split,source,source_id sid,\"group\" g, regexp_extract(source_id,'\\d{{10}}-\\d{{2}}-\\d{{6}}') acc from '{REL}/items/*/part-0.parquet' union all select id,family,'test',source,source_id,\"group\",regexp_extract(source_id,'\\d{{10}}-\\d{{2}}-\\d{{6}}') from '{REL}/real_errors/test/part-0.parquet'")
con.execute("create table k as select *, case when acc<>'' then 'acc:'||acc when coalesce(sid,'')<>'' then source||'|'||sid end key from t")
print("no id at all", q("select family,count(*) from k where key is null group by 1"))
for nm, key in (("SEC accession only", "case when acc<>'' then key end"), ("any record id", "key")):
    con.execute(f"create or replace table x as select *, {key} kk from k")
    con.execute("create or replace table te as select distinct kk from x where split='test' and kk is not null; create or replace table va as select distinct kk from x where split='validation' and kk is not null")
    con.execute("create or replace table d as select *, kk in (select kk from te) intest, kk in (select kk from va) inval from x")
    a = q("select split,count(*) filter(where intest),count(*) from d group by 1 order by 1"); print("==", nm, "| shares with test:", a)
    # validation kept = not in test; train must avoid test and what remains of validation
    con.execute("create or replace table vk as select distinct kk from d where split='validation' and not coalesce(intest,false) and kk is not null")
    print("  drop from validation (vs test)", q("select count(*) from d where split='validation' and intest")[0][0], "| from train (vs test)", q("select count(*) from d where split='train' and intest")[0][0], "| from train (vs test or kept validation)", q("select count(*) from d where split='train' and (intest or kk in (select kk from vk))")[0][0])
    for r in q("select family,count(*) filter(where split='train') tr,count(*) filter(where split='train' and intest) a,count(*) filter(where split='train' and (intest or kk in (select kk from vk))) b,count(*) filter(where split='validation') v,count(*) filter(where split='validation' and intest) c from d group by 1 having b>0 or c>0 order by b desc"): print("   %-34s train %6d drop %6d (3-way %6d) | validation %5d drop %5d" % r)
print("same id, different groups, examples:"); 
for f in ("assessment_ratio_check","small_business_award_agency"):
    print(f, q(f"select key,count(*),count(distinct g),count(distinct split) from k where family='{f}' group by 1 order by 2 desc limit 4"))
print(q("select state,source_url,source_id from (select * from '%s/items/*/part-0.parquet') where family='assessment_ratio_check' and source_id=(select sid from k where family='assessment_ratio_check' group by 1 order by count(*) desc limit 1) limit 3" % REL))
