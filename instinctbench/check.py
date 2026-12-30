"""The gate a sector passes before it is merged.  python -m instinctbench.check <sector> [--quick]
Reads data/items (run instinctbench.build first). FAIL blocks a merge. LOOK needs a reason in docs/research/<sector>.md.
python -m instinctbench.check <sector> --read 5   prints items of each family without the answer, then the answers at the end, for a careful read."""
import argparse, hashlib, json, os, re, subprocess, sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
import duckdb
from . import families  # noqa: F401
from .core import DEMANDS, FAMILIES, ORIGINS
from .private import named
from .sources import MAX_RAW_MB, RAW, SECTORS, SOURCES, sector_of

BAD_LICENCE = re.compile(r"(?i)non.?commercial|\bNC\b|no.?deriv|\bND\b|unknown|unclear|not stated|all rights")
def bad_licence(s):
    """A term that forbids commercial use, changes or both, or no term at all. "For commercial and non-commercial purposes" is a permission."""
    return BAD_LICENCE.search(re.sub(r"(?i)\bcommercial (?:and|or|as well as) non.?commercial\b|\bnon.?commercial (?:and|or|as well as) commercial\b", "any", s))
PRIVATE = re.compile(r"\b\d{3}-\d{2}-\d{4}\b|[\w.+-]+@(?:gmail|yahoo|hotmail|outlook|aol|icloud)\.\w+", re.I)

def ids(name): return hashlib.sha256("".join(sorted("%s%s%s" % r for r in duckdb.execute("select id,label,md5(options) from 'data/items/%s.parquet'" % name).fetchall())).encode()).hexdigest()

def one(name):
    f = FAMILIES[name]; F, L = [], []; p = "data/items/%s.parquet" % name
    if not os.path.exists(p): return name, ["not built"], [], {}
    q = lambda s: duckdb.execute(s.replace("{t}", "'%s'" % p)).fetchall()
    n, g, te, docs = q("select count(*),count(distinct \"group\"),count(*) filter(split='test'),count(distinct source_id) from {t}")[0]; labs = Counter(dict(q("select label,count(*) from {t} group by 1")))
    if not n: return name, ["no items"], [], {}
    if f.real:
        if n < 60: F.append("%d real records, at least 60 needed" % n)
    else:
        if n < 1500: F.append("%d items, at least 1,500 needed" % n)
        elif n < 5000: L.append("%d items" % n)
        if te < 100: F.append("%d test items, at least 100 needed" % te)
        if g < 60: F.append("only %d split groups" % g)
    if q("select max(c) from (select count(*) c from {t} group by \"group\")")[0][0] > .1 * n: L.append("one split group holds more than 10% of the items")
    if f.options and len(labs) < len(f.options): L.append("labels never used: %s" % sorted(set(f.options) - set(labs)))
    if max(labs.values()) / n > .7: L.append("one label is %.0f%% of the items" % (100 * max(labs.values()) / n))
    e = q("select count(*) filter(evidence in ('{}','')),count(*) filter(source_url=''),max(length(state)),avg(length(state)),count(*) filter(length(state)>4000) from {t}")[0]
    if e[0]: (L if f.origin == "injected_error" else F).append("%d items without evidence" % e[0])
    if e[1]: F.append("%d items without a source address" % e[1])
    if e[4] > .1 * n: L.append("%d items longer than 4,000 characters" % e[4])
    for t in f.tables:
        if t not in SOURCES: F.append("source %r is not declared" % t)
        elif bad_licence(SOURCES[t].licence): F.append("licence of %s: %s" % (t, SOURCES[t].licence))
    if not (f.question and f.label_source and f.decision): F.append("question, label_source or decision is empty")
    if q("select count(*) from {t} where date<>'' and not regexp_full_match(date,'(19|20)\\d\\d(-\\d\\d){0,2}')")[0][0]: F.append("dates must be YYYY, YYYY-MM or YYYY-MM-DD")
    new, dated = q("select count(*) filter(date>='2026-07'),count(*) filter(date<>'') from {t}")[0]
    if not dated and f.origin != "arithmetic": L.append("no item has a date")
    S = q("select state,options,label from {t} where split='test' order by id limit 1500"); hit = tot = pick = 0
    for s, o, l in S:
        o = json.loads(o); low = s.lower(); v = {k: str(x).lower() for k, x in o.items()}
        if f.type == "choice" and len(v[l]) > 3:
            tot += 1; m = [k for k in v if v[k] in low]; hit += m == [l]
        if PRIVATE.search(s): pick += 1
    if tot and hit / tot > .5 and f.demand != "read": L.append("the text of the right option, and no other, stands in the content of %.0f%% of items" % (100 * hit / tot))
    if pick: F.append("%d test items show what looks like a private identifier or address" % pick)
    if not f.options and f.type == "choice":
        pos = Counter(l for _, _, l in S); ln = sum(all(len(str(x)) < len(str(z[l])) for k2, x in z.items() if k2 != l) for _, o, l in S for z in [json.loads(o)]) / len(S); k = sum(len(json.loads(o)) for _, o, _ in S) / len(S)
        if max(pos.values()) / len(S) > 1.6 / k: F.append("the right answer sits at one letter too often: %s" % dict(pos))
        if ln > 2.2 / k: L.append("the right option is the longest in %.0f%% of items" % (100 * ln))
    from .baselines import one as base
    who = sum(1 for (s,) in q("select state from {t}") if named(s))
    if who: L.append("%d items may name a person: python -m instinctbench.private %s --show 40" % (who, name))
    B = base(name)[1]; best = max(B.get(k, 0) for k in ("words", "numbers", "overlap", "majority"))
    if f.origin == "injected_error" and best > B["majority"] + .12: F.append("a cheap method gets %.0f%% where the commonest answer gets %.0f%%: the way errors are made leaks" % (100 * best, 100 * B["majority"]))
    elif best > .97: F.append("a cheap method gets %.0f%%: nothing is measured" % (100 * best))
    elif best > .92: L.append("a cheap method gets %.0f%%" % (100 * best))
    return name, F, L, {"items": n, "test": te, "groups": g, "chars": round(e[3]), "baseline": round(best, 3), "majority": round(B["majority"], 3), "dated": round(dated / n, 2), "since_july_2026": new}

def read(names, k):
    out, ans = [], []
    for n in names:
        f = FAMILIES[n]
        for i, (d, s, q, o, l, e, u) in enumerate(duckdb.execute("select id,state,question,options,label,evidence,source_url from 'data/items/%s.parquet' where split='test' order by md5(id) limit %d" % (n, k)).fetchall(), 1):
            out.append("=== %s %d (%s, %s)\n%s\n\nQ: %s\n%s\n" % (n, i, f.origin, f.demand, s, q, "\n".join("  %s: %s" % z for z in json.loads(o).items()))); ans.append("%s %d: %s   evidence %s   %s" % (n, i, l, e[:400], u))
    print("\n".join(out) + "\n######## ANSWERS\n" + "\n".join(ans))

def main():
    a = argparse.ArgumentParser(); a.add_argument("names", nargs="+"); a.add_argument("--quick", action="store_true", help="skip the rebuild that shows the build gives the same items twice"); a.add_argument("--read", type=int); a = a.parse_args()
    from .build import pick
    N = pick(a.names)
    if a.read: return read([n for n in N if os.path.exists("data/items/%s.parquet" % n)], a.read)
    fails = 0; W = int(os.environ.get("INSTINCTBENCH_WORKERS", 4))
    with ProcessPoolExecutor(W) as ex: R = list(ex.map(one, N))
    if not a.quick:
        old = {n: ids(n) for n in N if os.path.exists("data/items/%s.parquet" % n)}
        subprocess.run([sys.executable, "-m", "instinctbench.build", *N], env={**os.environ, "PYTHONHASHSEED": "7"}, stdout=subprocess.DEVNULL, check=True)
        for n, F, _, _ in R:
            if n in old and ids(n) != old[n]: F.append("a second build gives other items: something depends on set order or on the clock")
    for n, F, L, s in R:
        fails += bool(F); print("%-6s %-40s %s" % ("FAIL" if F else "LOOK" if L else "ok", n, s)); [print("         FAIL " + x) for x in F]; [print("         LOOK " + x) for x in L]
    for s in SECTORS.values():
        ks = [n for n in N if sector_of(FAMILIES[n].vertical) == s.id]
        if not ks: continue
        c = lambda w: dict(Counter(getattr(FAMILIES[n], w) for n in ks)); mb = sum(os.path.getsize("%s/%s.parquet" % (RAW, k)) for k, x in SOURCES.items() if x.sector == s.id and os.path.exists("%s/%s.parquet" % (RAW, k))) / 1e6; im = sum(os.path.getsize("data/items/%s.parquet" % n) for n in ks if os.path.exists("data/items/%s.parquet" % n)) / 1e6
        print("\n%s: %d families in %d areas, %d items, %d sources\n  origins %s\n  demands %s\n  types %s\n  source rows %.0f MB (limit %d), items %.0f MB (limit 120)" % (s.id, len(ks), len({FAMILIES[n].vertical for n in ks}), sum(r[3].get("items", 0) for r in R if r[0] in ks), len({t for n in ks for t in FAMILIES[n].tables}), c("origin"), c("demand"), c("type"), mb, MAX_RAW_MB, im))
        for w, need in (("origin", ORIGINS), ("demand", DEMANDS)):
            if len(ks) > 5 and set(need) - set(c(w)): print("  LOOK no family with %s: %s" % (w, ", ".join(sorted(set(need) - set(c(w))))))
    print("\n%d of %d families fail" % (fails, len(N))); sys.exit(bool(fails))
if __name__ == "__main__": main()
