"""How the source study classes the later change behind each real_filing_error_term item, and which generated items use a later filing. Usage: <strict.parquet>"""
import sys, os, re, json, collections, duckdb
from fractions import Fraction as Fr
c = duckdb.connect(); q = lambda s: c.execute(s).fetchall(); R = os.environ["BENCH"] + "/data/release/"; P = sys.argv[1]
j = lambda k: "json_extract_string(evidence,'$.%s')" % k
c.execute(f"create table e as select id,source_id accn,{j('later_filing')} lf,{j('wrong_tag')} tag,cast({j('filed_value')} as double) fv,cast({j('later_value')} as double) cv,json_extract_string(state,'$.period') period from '{R}real_errors/test/part-0.parquet' where family='real_filing_error_term'")
r = q(f"select e.id,list(distinct s.change_class),bool_and(s.other_filed>s.filed) from e join '{P}' s on s.strict and s.accn=e.accn and s.wrong_tag=e.tag and s.other_accn=e.lf and abs(s.reported-e.fv)<=1e-6*(1+abs(e.fv)) and abs(s.other_value-e.cv)<=1e-6*(1+abs(e.cv)) group by 1")
print("matched", len(r), "class", collections.Counter("+".join(sorted(x[1])) for x in r), "later in every match", sum(x[2] for x in r))
for s in ("train", "validation"):
    a = f"(select id,unnest(regexp_extract_all(source_id||' '||source_url,'\\d{{10}}-\\d{{2}}-\\d{{6}}')) a from '{R}items/{s}/part-0.parquet')"
    print("uses a later filing:", s, q(f"select count(distinct id),count(distinct a) from {a} where a in (select lf from e)"))
print("test items behind them", q(f"select count(*) from e where lf in (select unnest(regexp_extract_all(source_id||' '||source_url,'\\d{{10}}-\\d{{2}}-\\d{{6}}')) from read_parquet(['{R}items/train/part-0.parquet','{R}items/validation/part-0.parquet']))"))
n = collections.Counter()
for sp, s, l in q(f"select split,state,label from read_parquet('{R}items/*/part-0.parquet') where family='filing_totals_check'"):
    v = {k: int(m.replace(",", "").replace("$", "")) for k, m in re.findall(r"^(Total assets|Total liabilities|Stockholders' equity): (-?\$[\d,]+)$", s, re.M)}
    if l == "yes" and len(v) == 3 and len(re.findall(r"^[^:\n]+: -?\$", s, re.M)) == 3:
        d = abs(v["Total assets"] - v["Total liabilities"] - v["Stockholders' equity"]); n[sp, d] += d > 1
print("filing totals, yes, gap over $1", {k: v for k, v in n.items() if v})
print(q(f"select state,label from '{R}items/test/part-0.parquet' where family='assessment_ratio_check' limit 1"))
