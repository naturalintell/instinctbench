"""data/items -> data/release: the published layout, plus the checks a reader would want to repeat.

  items/{train,validation,test}/*.parquet   generated families
  real_errors/test/*.parquet                errors that were in the published record (evaluation only)
  eval/test.parquet                         the fixed evaluation set every leaderboard model is run on
"""
import glob, json, os, sys
import duckdb
from . import families  # noqa: F401
from .core import FAMILIES, h
OUT = "data/release"; EVAL_N = 40
ACC = r"\d{10}-\d{2}-\d{6}"   # SEC accession number: one filing

def main():
    c = duckdb.connect(); gen = [k for k, f in FAMILIES.items() if not f.real]; real = [k for k, f in FAMILIES.items() if f.real]
    ls = lambda ks: "[" + ",".join("'data/items/%s.parquet'" % k for k in ks) + "]"
    c.execute("create table r as select * replace('test' as split) from read_parquet(%s)" % ls(real))
    c.execute("create table g as select * from read_parquet(%s)" % ls(gen))
    n0 = c.execute("select count(*) from g").fetchone()[0]
    # nothing from a document in the real-error set may sit in train or validation
    c.execute("delete from g where split<>'test' and \"group\" in (select \"group\" from r)")
    cites = {json.loads(l)["citation"].replace(" § ", " ").replace("§ ", "") for l in open("core/cfr_amendment.jsonl")}
    c.execute("create table ct(x varchar)"); c.executemany("insert into ct values (?)", [[x] for x in sorted(cites)])
    c.execute("delete from g where split<>'test' and source='ecfr' and source_id in (select id from 'data/raw/ecfr.parquet' where citation in (select x from ct))")
    n1 = c.execute("select count(*) from g").fetchone()[0]
    # Some kinds split by issuer, position or fund, and one SEC filing covers many of those. An item leaves train or validation
    # when its filing is also in a later split, of any kind. The test split is not touched, so scores on it do not change.
    for t in ("g", "r"): c.execute("alter table %s add column filing varchar" % t); c.execute("update %s set filing=nullif(regexp_extract(source_id,'%s'),'')" % (t, ACC))
    test = "select filing from g where split='test' and filing is not null union select filing from r where filing is not null"
    c.execute("delete from g where split='validation' and filing in (%s)" % test)
    c.execute("delete from g where split='train' and filing in (%s union select filing from g where split='validation' and filing is not null)" % test)
    n2 = c.execute("select count(*) from g").fetchone()[0]
    crossing = c.execute("select count(*) from (select filing from (select filing,split from g union all select filing,split from r) where filing is not null group by 1 having count(distinct split)>1)").fetchone()[0]
    for t in ("g", "r"): c.execute("alter table %s drop column filing" % t)
    for d in ("items/train", "items/validation", "items/test", "real_errors/test", "eval"): os.makedirs(OUT + "/" + d, exist_ok=True)
    for f in glob.glob(OUT + "/*/*/*.parquet"): os.remove(f)
    for s in ("train", "validation", "test"):
        c.execute("copy (select * from g where split='%s' order by family,id) to '%s/items/%s/part-0.parquet' (format parquet, compression zstd, row_group_size 20000)" % (s, OUT, s))
    c.execute("copy (select * from r order by family,id) to '%s/real_errors/test/part-0.parquet' (format parquet, compression zstd)" % OUT)
    # evaluation set: the first EVAL_N test items per family in hash order, so nobody chose them
    c.execute("create table a as select * from g where split='test' union all select * from r")
    c.create_function("hh", lambda x: h("eval-v1", x) % (1 << 60), ["VARCHAR"], "BIGINT")
    c.execute("copy (select * from a qualify row_number() over (partition by family order by hh(id))<=%d order by family,id) to '%s/eval/test.parquet' (format parquet, compression zstd)" % (EVAL_N, OUT))
    q = lambda s: c.execute(s).fetchall(); bad = {}
    bad["ids used twice"] = q("select count(*)-count(distinct id) from a")[0][0] + q("select count(*)-count(distinct id) from g")[0][0]
    bad["documents in two splits"] = q("select count(*) from (select \"group\" from (select \"group\",split from g union all select \"group\",split from r) group by 1 having count(distinct split)>1)")[0][0]
    bad["SEC filings in two splits"] = crossing
    bad["labels not among the options"] = q("select count(*) from a where not json_exists(options,'$.\"'||label||'\"')")[0][0]
    bad["same content and options in train and test"] = q("select count(*) from (select family,state,options from g group by all having count(distinct split)>1)")[0][0]
    bad["label word in the id"] = q("select count(*) from a where position(label in split_part(id,'-',2))>0 and length(label)>3")[0][0]
    S = {"items": n2, "real_errors": q("select count(*) from r")[0][0], "dropped_for_real_errors": n0 - n1, "dropped_for_shared_filings": n1 - n2, "families": len(gen) + len(real), "verticals": q("select count(distinct vertical) from a")[0][0],
         "splits": dict(q("select split,count(*) from g group by 1")), "origins": dict(q("select label_origin,count(*) from (select label_origin from g union all select label_origin from r) group by 1")), "types": dict(q("select type,count(*) from g group by 1")),
         "source_documents": q("select count(distinct \"group\") from g")[0][0], "eval_items": q("select count(*) from '%s/eval/test.parquet'" % OUT)[0][0], "checks": bad}
    json.dump(S, open("data/release_stats.json", "w"), indent=1); print(json.dumps(S, indent=1))
    if any(bad.values()): sys.exit("a check failed")
if __name__ == "__main__": main()
