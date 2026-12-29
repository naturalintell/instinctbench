"""data/items -> data/release: the published layout, plus the checks a reader would want to repeat.

  items/{train,validation,test}/*.parquet   generated families
  real_errors/test/*.parquet                errors that were in the published record (evaluation only)
  eval/test.parquet                         the fixed evaluation set every leaderboard model is run on
"""
import re, glob, json, os, sys
import duckdb
from . import families  # noqa: F401
from .core import FAMILIES, h
OUT = "data/release"; EVAL_N = 40
# Labelled "yes", but the figures shown round to a different last digit than the one stated.
WRONG = ["short_interest_percent_check-" + k for k in ("bc3baac5254c", "6c4df9bfc1c0", "98f35c868e20", "cc29b43e0d88", "e36e60e97f4d")] + ["assessment_ratio_check-08ac3dd2d337"]
# One name per published document, however a kind writes its id: SEC accession number, Federal Register number, Federal Reserve release page.
DOC = r"""coalesce(nullif(regexp_extract(source_id,'\d{10}-\d{2}-\d{6}'),''),
  'fr:'||nullif(regexp_extract(source_url,'federalregister\.gov/(?:d|documents/\d+/\d+/\d+)/([A-Z0-9]+-\d+)',1),''),
  nullif(regexp_extract(source_url,'federalreserve\.gov/newsevents/[^#?]+\.(?:htm|pdf)'),''),
  case when source='nsf-awards' then 'nsf:'||source_id
    when source='sbir-sttr-awards' and source_id not in ('','None') then case when label='nsf' then 'nsf:'||source_id
      when label='health' and regexp_matches(source_id,'[A-Z]{2}\d{6}') then 'nih:'||regexp_extract(source_id,'[A-Z]{2}\d{6}') else 'award:'||label||':'||source_id end end)"""
# The same record under another id: a research project's title without its phase, and a long text that is the same once digits, spaces and punctuation go.
TITLE = r"""case when source='sbir-sttr-awards' then nullif(regexp_replace(regexp_replace(lower(split_part(state,chr(10),1)),'\b(sbir|sttr|phase|i|ii|iib)\b','','g'),'[^a-z0-9]','','g'),'') end"""
TWIN = r"""case when length(state)>500 then md5(regexp_replace(lower(state),'[^a-z]','','g')) end"""

def main():
    c = duckdb.connect(); gen = [k for k, f in FAMILIES.items() if not f.real]; real = [k for k, f in FAMILIES.items() if f.real]
    ls = lambda ks: "[" + ",".join("'data/items/%s.parquet'" % k for k in ks) + "]"
    c.execute("create table r as select * replace('test' as split) from read_parquet(%s)" % ls(real))
    c.execute("create table g as select * from read_parquet(%s)" % ls(gen))
    c.executemany("delete from g where id=?", [[x] for x in WRONG])
    n0 = c.execute("select count(*) from g").fetchone()[0]
    # nothing from a document in the real-error set may sit in train or validation
    c.execute("delete from g where split<>'test' and \"group\" in (select \"group\" from r)")
    # an error may cite a paragraph, the regulation items carry whole sections: compare title and section
    cites = {re.match(r"\d+ CFR [\w.]+(?:-\w+)*", json.loads(l)["citation"].replace("§ ", ""))[0] for l in open("core/cfr_amendment.jsonl")}
    c.execute("create table ct(x varchar)"); c.executemany("insert into ct values (?)", [[x] for x in sorted(cites)])
    c.execute("delete from g where split<>'test' and source='ecfr' and regexp_replace(source_id,'#\\d+$','') in (select id from 'data/raw/ecfr.parquet' where citation in (select x from ct))")
    # nor from the later filing that settles a real-error item
    LATER = "select json_extract_string(evidence,'$.later_filing') from r where json_extract_string(evidence,'$.later_filing') is not null"; ACC = "regexp_extract(source_id,'\\d{10}-\\d{2}-\\d{6}')"
    c.execute("delete from g where split<>'test' and %s in (%s)" % (ACC, LATER))
    n1 = c.execute("select count(*) from g").fetchone()[0]
    # Some kinds split by issuer, position or fund, and one filing covers many of those. An item leaves train or validation when its
    # document is also in a later split, of any kind. Validation comes before train, so that small kinds keep enough items to tune on.
    # The test split is not touched, so scores on it do not change.
    keys = {"doc": DOC, "title": TITLE, "twin": TWIN}; crossing = {}
    for t in ("g", "r"):
        for k, expr in keys.items(): c.execute("alter table %s add column %s varchar" % (t, k)); c.execute("update %s set %s=%s" % (t, k, expr))
    for s, later in (("validation", "'test'"), ("train", "'validation','test'")):
        c.execute("delete from g where split='%s' and (%s)" % (s, " or ".join("coalesce({0} in (select {0} from g where split in ({1}) and {0} is not null union select {0} from r where {0} is not null),false)".format(k, later) for k in keys)))
    n2 = c.execute("select count(*) from g").fetchone()[0]
    for k in keys: crossing[k] = c.execute("select count(*) from (select {0} from (select {0},split from g union all select {0},split from r) where {0} is not null group by 1 having count(distinct split)>1)".format(k)).fetchone()[0]
    for t in ("g", "r"):
        for k in keys: c.execute("alter table %s drop column %s" % (t, k))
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
    bad["split keys in two splits"] = q("select count(*) from (select \"group\" from (select \"group\",split from g union all select \"group\",split from r) group by 1 having count(distinct split)>1)")[0][0]
    bad["published documents in two splits"] = crossing["doc"]; bad["repeated records in two splits"] = crossing["title"] + crossing["twin"]
    bad["training items from a later filing that settles a real-error item"] = q("select count(*) from g where split<>'test' and %s in (%s)" % (ACC, LATER))[0][0]
    bad["labels not among the options"] = q("select count(*) from a where not json_exists(options,'$.\"'||label||'\"')")[0][0]
    bad["same content and options in train and test"] = q("select count(*) from (select family,state,options from g group by all having count(distinct split)>1)")[0][0]
    bad["label word in the id"] = q("select count(*) from a where position(label in split_part(id,'-',2))>0 and length(label)>3")[0][0]
    S = {"items": n2, "real_errors": q("select count(*) from r")[0][0], "dropped_for_real_errors": n0 - n1, "dropped_for_shared_documents": n1 - n2, "families": len(gen) + len(real), "verticals": q("select count(distinct vertical) from a")[0][0],
         "splits": dict(q("select split,count(*) from g group by 1")), "origins": dict(q("select label_origin,count(*) from (select label_origin from g union all select label_origin from r) group by 1")), "types": dict(q("select type,count(*) from g group by 1")),
         "source_documents": q("select count(distinct \"group\") from g")[0][0], "eval_items": q("select count(*) from '%s/eval/test.parquet'" % OUT)[0][0], "checks": bad}
    json.dump(S, open("data/release_stats.json", "w"), indent=1); print(json.dumps(S, indent=1))
    if any(bad.values()): sys.exit("a check failed")
if __name__ == "__main__": main()
