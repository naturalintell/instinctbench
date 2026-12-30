"""data/items -> data/release: the published layout, plus the checks a reader would want to repeat.

  items/{train,validation,test}/<sector>.parquet   generated families (finance: part-0.parquet)
  real_errors/test/<sector>.parquet                errors that were in the published record (evaluation only)
  eval/test.parquet                         the fixed evaluation set every leaderboard model is run on

Finance is taken as published (BASE), so its items, and the scores on them, stay the same when a sector is added. With every finance family
rebuilt in data/items, or with --rebuild-finance, it is made again from the source rows instead.
"""
import re, glob, json, os, sys, urllib.request
import duckdb
from . import families  # noqa: F401
from .core import FAMILIES, h, shard
from .masking import MASKED, learn, mask_item
from .sources import sector_of
OUT = "data/release"; EVAL_N = 40
BASE = "https://huggingface.co/datasets/naturalinc/instinctbench/resolve/b63b643cfe17db5df843c9d4adb02c76396ec608/"      # version 0.2.0, finance only
COLS = "id,family,vertical,type,demand,label_origin,state,question,options,label,split,\"group\",source,source_id,source_url,evidence"
def base():
    """The published finance items -> data/base/, once."""
    os.makedirs("data/base", exist_ok=True); P = {}
    for k in ("items/train", "items/validation", "items/test", "real_errors/test"):
        P[k] = "data/base/%s.parquet" % k.replace("/", "-")
        if not os.path.exists(P[k]): urllib.request.urlretrieve(BASE + k + "/part-0.parquet", P[k] + ".part"); os.rename(P[k] + ".part", P[k])
    return P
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
    c = duckdb.connect(); c.execute("set memory_limit='10GB'; set preserve_insertion_order=false"); have = lambda k: os.path.exists("data/items/%s.parquet" % k)
    money = [k for k, f in FAMILIES.items() if ".families." in f.fn.__module__]; added = [k for k in FAMILIES if k not in money]; missing = [k for k in added if not have(k)]
    if missing: sys.exit("not built: %s" % " ".join(missing))
    fresh = "--rebuild-finance" in sys.argv or all(map(have, money)); gen = [k for k, f in FAMILIES.items() if not f.real]; real = [k for k, f in FAMILIES.items() if f.real]
    ls = lambda ks: "read_parquet([" + ",".join("'data/items/%s.parquet'" % k for k in ks) + "])"; ACC = "regexp_extract(source_id,'\\d{10}-\\d{2}-\\d{6}')"; LATER = "select json_extract_string(evidence,'$.later_filing') from r where json_extract_string(evidence,'$.later_filing') is not null"
    for t in "rg": c.execute("create table %s (%s, doc varchar, date varchar)" % (t, ",".join(x + " varchar" for x in COLS.split(","))))
    if fresh:
        c.execute("insert into r select * replace('test' as split) from (select %s,doc,date from %s)" % (COLS, ls([k for k in money if FAMILIES[k].real]))); c.execute("insert into g select %s,doc,date from %s" % (COLS, ls([k for k in money if not FAMILIES[k].real])))
        c.executemany("delete from g where id=?", [[x] for x in WRONG]); n0 = c.execute("select count(*) from g").fetchone()[0]
        # nothing from a document in the real-error set may sit in train or validation
        c.execute("delete from g where split<>'test' and \"group\" in (select \"group\" from r)")
        # an error may cite a paragraph, the regulation items carry whole sections: compare title and section
        cites = {re.match(r"\d+ CFR [\w.]+(?:-\w+)*", json.loads(l)["citation"].replace("§ ", ""))[0] for l in open("core/cfr_amendment.jsonl")}
        c.execute("create table ct(x varchar)"); c.executemany("insert into ct values (?)", [[x] for x in sorted(cites)])
        c.execute("delete from g where split<>'test' and source='ecfr' and regexp_replace(source_id,'#\\d+$','') in (select id from 'data/raw/ecfr.parquet' where citation in (select x from ct))")
        # nor from the later filing that settles a real-error item
        c.execute("delete from g where split<>'test' and %s in (%s)" % (ACC, LATER))
    else:
        B = base(); c.execute("insert into r select %s,'','' from '%s'" % (COLS, B["real_errors/test"]))
        for k in ("train", "validation", "test"): c.execute("insert into g select %s,'','' from '%s'" % (COLS, B["items/" + k]))
    # people's names go from three kinds about crimes and lawsuits; ids, answers and numbers stay
    X = c.execute("select id,state,evidence from g where family in %s order by id" % str(MASKED)).fetchall(); learn(X); X = [(x[0], x[1], *mask_item(x[1], x[2])) for x in X]
    bad_mask = sum(re.findall(r"\d+", a) != re.findall(r"\d+", b) for _, a, b, _ in X); masked = sum(a != b for _, a, b, _ in X)
    c.execute("create table m(id varchar, state varchar, evidence varchar)"); c.executemany("insert into m values (?,?,?)", [(i, b, e) for i, a, b, e in X if a != b]); c.execute("update g set state=m.state, evidence=m.evidence from m where g.id=m.id"); c.execute("drop table m")
    kept = c.execute("select count(*) from g").fetchone()[0]; before = {r[0] for r in c.execute("select id from g where split='test' union all select id from r").fetchall()}
    ar, ag = [k for k in added if FAMILIES[k].real], [k for k in added if not FAMILIES[k].real]
    if ar: c.execute("insert into r select * replace('test' as split) from (select %s,doc,date from %s)" % (COLS, ls(ar)))
    if ag: c.execute("insert into g select %s,doc,date from %s" % (COLS, ls(ag))); c.execute("delete from g where split<>'test' and \"group\" in (select \"group\" from r)")
    n1 = c.execute("select count(*) from g").fetchone()[0]
    # Some kinds split by issuer, position or fund, and one filing covers many of those. An item leaves train or validation when its
    # document is also in a later split, of any kind. Validation comes before train, so that small kinds keep enough items to tune on.
    # The test split is not touched, so scores on it do not change.
    keys = {"dockey": "coalesce(nullif(doc,'')," + DOC[len("coalesce("):], "title": TITLE, "twin": TWIN}; crossing = {}
    for t in ("g", "r"):
        for k, expr in keys.items(): c.execute("alter table %s add column %s varchar" % (t, k)); c.execute("update %s set %s=%s" % (t, k, expr))
    for s, later in (("validation", "'test'"), ("train", "'validation','test'")):
        c.execute("delete from g where split='%s' and (%s)" % (s, " or ".join("coalesce({0} in (select {0} from g where split in ({1}) and {0} is not null union select {0} from r where {0} is not null),false)".format(k, later) for k in keys)))
    n2 = c.execute("select count(*) from g").fetchone()[0]
    for k in keys: crossing[k] = c.execute("select count(*) from (select {0} from (select {0},split from g union all select {0},split from r) where {0} is not null group by 1 having count(distinct split)>1)".format(k)).fetchone()[0]
    for t in ("g", "r"):
        for k in keys: c.execute("alter table %s drop column %s" % (t, k))
    for t in ("g", "r"): c.execute("alter table %s drop column doc" % t); c.execute("alter table %s add column sector varchar" % t); c.executemany("update %s set sector=? where vertical=?" % t, [[sector_of(v), v] for v in {f.vertical for f in FAMILIES.values()}])
    for d in ("items/train", "items/validation", "items/test", "real_errors/test", "eval"): os.makedirs(OUT + "/" + d, exist_ok=True)
    for f in glob.glob(OUT + "/*/*/*.parquet"): os.remove(f)
    for x, s in c.execute("select distinct sector,split from g order by 1,2").fetchall():
        c.execute("copy (select * from g where split='%s' and sector='%s' order by family,id) to '%s/%s' (format parquet, compression zstd, row_group_size 20000)" % (s, x, OUT, shard("items/" + s, x)))
    for (x,) in c.execute("select distinct sector from r order by 1").fetchall(): c.execute("copy (select * from r where sector='%s' order by family,id) to '%s/%s' (format parquet, compression zstd)" % (x, OUT, shard("real_errors/test", x)))
    # evaluation set: the first EVAL_N test items per family in hash order, so nobody chose them
    c.execute("create table a as select * from g where split='test' union all select * from r")
    c.create_function("hh", lambda x: h("eval-v1", x) % (1 << 60), ["VARCHAR"], "BIGINT")
    c.execute("copy (select * from a qualify row_number() over (partition by family order by hh(id))<=%d order by family,id) to '%s/eval/test.parquet' (format parquet, compression zstd)" % (EVAL_N, OUT))
    q = lambda s: c.execute(s).fetchall(); bad = {}
    bad["ids used twice"] = q("select count(*)-count(distinct id) from a")[0][0] + q("select count(*)-count(distinct id) from g")[0][0]
    bad["split keys in two splits"] = q("select count(*) from (select \"group\" from (select \"group\",split from g union all select \"group\",split from r) group by 1 having count(distinct split)>1)")[0][0]
    bad["published documents in two splits"] = crossing["dockey"]; bad["repeated records in two splits"] = crossing["title"] + crossing["twin"]
    bad["training items from a later filing that settles a real-error item"] = q("select count(*) from g where split<>'test' and %s in (%s)" % (ACC, LATER))[0][0]
    bad["labels not among the options"] = q("select count(*) from a where not json_exists(options,'$.\"'||label||'\"')")[0][0]
    bad["same content and options in train and test"] = q("select count(*) from (select family,state,options from g group by all having count(distinct split)>1)")[0][0]
    bad["published test items lost or added under an old kind"] = len(before - {x[0] for x in q("select id from a")})
    bad["numbers changed while names were replaced"] = bad_mask
    bad["label word in the id"] = q("select count(*) from a where position(label in split_part(id,'-',2))>0 and length(label)>3")[0][0]
    # 1,319 and 60,204 were counted when version 0.2.0 was made from the source rows
    S = {"items": n2, "real_errors": q("select count(*) from r")[0][0], "names_replaced_in": masked, "dropped_for_real_errors": n0 - kept if fresh else 1319, "dropped_for_shared_documents": n1 - n2 + (0 if fresh else 60204), "families": len(gen) + len(real), "verticals": q("select count(distinct vertical) from a")[0][0], "sectors": q("select sector,count(distinct family),count(*) from (select sector,family from g union all select sector,family from r) group by 1 order by 1"),
         "splits": dict(q("select split,count(*) from g group by 1")), "origins": dict(q("select label_origin,count(*) from (select label_origin from g union all select label_origin from r) group by 1")), "types": dict(q("select type,count(*) from g group by 1")),
         "source_documents": q("select count(distinct \"group\") from g")[0][0], "eval_items": q("select count(*) from '%s/eval/test.parquet'" % OUT)[0][0], "files": sorted(os.path.relpath(f, OUT) for p in ("items/*/*", "real_errors/*/*") for f in glob.glob("%s/%s.parquet" % (OUT, p))), "checks": bad}
    json.dump(S, open("data/release_stats.json", "w"), indent=1); print(json.dumps(S, indent=1))
    if any(bad.values()): sys.exit("a check failed")
if __name__ == "__main__": main()
