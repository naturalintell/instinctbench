"""python -m instinctbench.site -> site/data: every number the website shows, read from the runs. Then `python -m instinctbench.page` builds the site."""
import glob, json, os, re
import duckdb
from . import families  # noqa: F401
from .card import write
from .core import FAMILIES
from .models import ALL
from .run import load, slug
from .sources import SECTORS, area_name, licences, sector_of
from . import score as S
def main():
    R = S.runs(); G = S.gaps(); I = sorted(load(), key=lambda x: (x["family"], x["id"])); st = json.load(open("data/release_stats.json")); W = S.read("results/wide/jev-1.16.0.jsonl"); now = S.current(wide=True)
    os.makedirs("site/data/items", exist_ok=True)
    for f in glob.glob("site/data/items/*.json"): os.remove(f)
    done = set.intersection(*map(set, R.values())); X = [x for x in I if x["id"] in done]; R = {m: {i: v for i, v in r.items() if i in done} for m, r in R.items()}     # a new kind is shown without scores until every model has answered it
    L = licences(); src = {}; [src.setdefault(x["family"], set()).update(s for s in re.split(r"[,;+ ]+", x["source"]) if s) for x in I]; nc = {x["family"] for x in I if any("Non-commercial" in L[s][1] for s in x["source"].split(","))}; models = []
    for m, r in R.items():
        s = S.summary(list(r.values()), m); _, c = write(m, r); pin, pout = ALL[m][4:]
        models.append({"name": m, "slug": slug(m), "mode": ALL[m][2], **{k: s[k] for k in ("n", "accuracy", "ci", "ece", "brier", "cover_5", "p50_ms", "p95_ms", "timed", "usd_per_1000")}, "calibration": c["calibration"],
                       "conf": [round(r[x["id"]]["conf"], 3) for x in X], "ok": "".join(str(int(r[x["id"]]["ok"])) for x in X), "nano": [round((r[x["id"]].get("tin", 0) * pin + r[x["id"]].get("tout", 0) * pout) * 1000) for x in X]})
    wide = {}
    for i, r in W.items():
        if i in now: wide.setdefault(r["family"], []).append([round(r["conf"], 3), int(r["ok"])])
    cnt = dict(duckdb.execute("select family,count(*) from read_parquet(['data/release/items/*/*.parquet','data/release/real_errors/test/*.parquet']) group by 1").fetchall())
    F = [{"id": f.name, "sector": sector_of(f.vertical), "vertical": f.vertical, "area": area_name(f.vertical), "sources": sorted(src[f.name]), "demand": f.demand, "origin": f.origin, "noncommercial": f.name in nc, "label_source": f.label_source, "question": f.question or "", "decision": f.decision, "real": f.real, "items": cnt[f.name], **{k: G.get(f.name, {}).get(k) for k in ("n", "fast", "slow", "gap", "ci", "q", "verdict")}} for f in FAMILIES.values() if f.name in src]
    json.dump({"stats": st, "sectors": [{"id": s, "name": SECTORS[s].name if s in SECTORS else "Finance"} for s in ("finance", *SECTORS) if any(f["sector"] == s for f in F)], "families": F, "of": [x["family"] for x in X], "models": models, "sources": [[s, *L[s]] for s in sorted(set().union(*src.values()))], "wide": {"model": "jev-1.16.0", "families": wide}}, open("site/data/main.json", "w"), separators=(",", ":"))
    by = {}
    for x in I: by.setdefault(x["family"], []).append({"id": x["id"], "state": x["state"], "question": x["question"], "options": json.loads(x["options"]), "label": x["label"], "evidence": json.loads(x["evidence"]), "url": x["source_url"], "answers": {slug(m): [r[x["id"]].get("answer"), round(r[x["id"]]["conf"], 3)] for m, r in R.items() if x["id"] in r}})
    area = {}
    for f, x in by.items(): area.setdefault(FAMILIES[f].vertical, {})[f] = x
    for v, x in area.items(): json.dump(x, open("site/data/items/%s.json" % v, "w"), ensure_ascii=False, separators=(",", ":"))
    print("site/data", len(by), "families,", os.path.getsize("site/data/main.json") // 1024, "KB main,", sum(map(os.path.getsize, glob.glob("site/data/items/*.json"))) // 1024, "KB items")
if __name__ == "__main__": main()
