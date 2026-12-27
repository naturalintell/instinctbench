"""python -m instinctbench.site -> site/data: everything the leaderboard and explorer page shows, read from the runs."""
import glob, json, os, re, shutil
import duckdb
from . import families  # noqa: F401
from .card import write
from .core import FAMILIES
from .models import M
from .run import load, slug
from . import score as S
HELD = {"pension_funding_status"}   # the publisher states no open licence: scores are shown, records are not
def main():
    R = S.runs(); G = S.gaps(); I = sorted(load(), key=lambda x: (x["family"], x["id"])); st = json.load(open("data/release_stats.json")); W = S.read("results/wide/jev-1.16.0.jsonl"); now = S.current(wide=True)
    os.makedirs("site/data/items", exist_ok=True); os.makedirs("site/cards", exist_ok=True)
    for f in glob.glob("site/data/items/*.json") + glob.glob("site/cards/*.html"): os.remove(f)
    L = json.load(open(os.path.join(os.path.dirname(__file__), "licences.json"))); models = []
    for m, r in R.items():
        s = S.summary(list(r.values()), m); d, c = write(m, r); h = open(d + "/card.html").read()
        for f in HELD: h = re.sub("<details><summary>%s <b>.*?</details>" % f.replace("_", " "), "", h, flags=re.S)
        open("site/cards/%s.html" % slug(m), "w").write(h); pin, pout = M[m][4:]
        models.append({"name": m, "slug": slug(m), "mode": M[m][2], **{k: s[k] for k in ("n", "accuracy", "ci", "ece", "brier", "cover_5", "p50_ms", "p95_ms", "timed", "usd_per_1000")}, "calibration": c["calibration"],
                       "conf": [round(r[x["id"]]["conf"], 3) for x in I], "ok": "".join(str(int(r[x["id"]]["ok"])) for x in I), "nano": [round((r[x["id"]].get("tin", 0) * pin + r[x["id"]].get("tout", 0) * pout) * 1000) for x in I]})
    wide = {}
    for i, r in W.items():
        if i in now: wide.setdefault(r["family"], []).append([round(r["conf"], 3), int(r["ok"])])
    cnt = dict(duckdb.execute("select family,count(*) from read_parquet(['data/release/items/*/*.parquet','data/release/real_errors/test/*.parquet']) group by 1").fetchall())
    F = [{"id": f.name, "vertical": f.vertical, "demand": f.demand, "origin": f.origin, "held": f.name in HELD, "label_source": f.label_source, "question": f.question or "", "decision": f.decision, "real": f.real, "items": cnt[f.name], **{k: G[f.name][k] for k in ("n", "fast", "slow", "gap", "ci", "q", "verdict")}} for f in FAMILIES.values()]
    json.dump({"stats": st, "families": F, "of": [x["family"] for x in I], "models": models, "sources": [[s, *L[s]] for s in sorted({s for x in I for s in re.split(r"[,;+ ]+", x["source"]) if s})], "wide": {"model": "jev-1.16.0", "families": wide}}, open("site/data/main.json", "w"), separators=(",", ":"))
    by = {}
    for x in I:
        if x["family"] in HELD: continue
        by.setdefault(x["family"], []).append({"id": x["id"], "state": x["state"], "question": x["question"], "options": json.loads(x["options"]), "label": x["label"], "evidence": json.loads(x["evidence"]), "url": x["source_url"], "answers": {slug(m): [r[x["id"]].get("answer"), round(r[x["id"]]["conf"], 3)] for m, r in R.items()}})
    area = {}
    for f, x in by.items(): area.setdefault(FAMILIES[f].vertical, {})[f] = x
    for v, x in area.items(): json.dump(x, open("site/data/items/%s.json" % v, "w"), ensure_ascii=False, separators=(",", ":"))
    print("site/data", len(by), "families,", os.path.getsize("site/data/main.json") // 1024, "KB main,", sum(map(os.path.getsize, glob.glob("site/data/items/*.json"))) // 1024, "KB items")
if __name__ == "__main__": main()
