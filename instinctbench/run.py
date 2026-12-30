"""python -m instinctbench.run "<model>" [--n PER_FAMILY] [--workers W] [--max-usd X] [--wide]
Runs one model over the evaluation set. Answers go to results/runs/<model>.jsonl as they arrive; a second run continues.
Open models go to results/open/ and are asked at INSTINCTBENCH_URL (default http://127.0.0.1:8091), where llama-server must be running.
--wide uses more test items per family than the fixed evaluation set (for cheap models).
--tune asks about validation items instead, into results/tune/. A threshold is chosen on those and tested on test items (instinctbench threshold)."""
import argparse, json, os, re, threading, time
from concurrent.futures import ThreadPoolExecutor
import duckdb, httpx
from .core import h, released, test_files
from .models import ALL, OPEN, Fail, call, key
slug = lambda n: re.sub(r"[^a-z0-9.]+", "-", n.lower()).strip("-")
def load(n=None, wide=False, tune=False):
    if tune:
        q = "select * from " + released("items/validation")
    elif wide: q = "select * from " + test_files()
    else: q = "select * from 'data/release/eval/test.parquet'"
    c = duckdb.connect().execute(q); names = [d[0] for d in c.description]; by = {}
    for r in c.fetchall(): x = dict(zip(names, r)); by.setdefault(x["family"], []).append(x)
    out = []
    for f in by: out += sorted(by[f], key=lambda x: h("eval-v1", x["id"]) % (1 << 60))[:n]
    return sorted(out, key=lambda x: h("order", x["id"]))
def main():
    a = argparse.ArgumentParser(); a.add_argument("model"); a.add_argument("--n", type=int); a.add_argument("--workers", type=int, default=16); a.add_argument("--max-usd", type=float, default=2.0); a.add_argument("--wide", action="store_true"); a.add_argument("--tune", action="store_true"); a.add_argument("--sector"); a.add_argument("--limit", type=int); a.add_argument("--timed", action="store_true", help="ask again where the stored answer has no response time (batch answers)"); a = a.parse_args()
    items = load(a.n, a.wide, a.tune); items = [x for x in items if a.sector in (None, x.get("sector", "finance"))][:a.limit]; kind = "tune" if a.tune else "wide" if a.wide else "open" if a.model in OPEN else "runs"; os.makedirs("results/" + kind, exist_ok=True); path = "results/%s/%s.jsonl" % (kind, slug(a.model)); done = set(); spent = 0.0; pin, pout = ALL[a.model][4:]
    if os.path.exists(path):
        for l in open(path):
            r = json.loads(l); spent += r["usd"]
            if "error" not in r and (not a.timed or "ms" in r) or r.get("error") == "refused": done.add(r["id"])      # a refusal is an answer: it counts as wrong and is not asked again
    todo = [x for x in items if x["id"] not in done]; k = key(ALL[a.model][0]); lock = threading.Lock(); st = {"ok": 0, "err": 0, "usd": spent, "stop": None}; f = open(path, "a"); t0 = time.time()
    with httpx.Client(timeout=180, limits=httpx.Limits(max_connections=a.workers, max_keepalive_connections=a.workers)) as cl:
        def go(it):
            for i in range(6):
                if st["stop"] or st["usd"] >= a.max_usd: return
                try: r = call(cl, a.model, it, k); break
                except Fail as e:
                    if not e.retry or i == 5: r = {"error": str(e)[:200]}; break
                    time.sleep(e.wait if e.wait is not None else min(30, 1.5 * 2 ** i))
                except (httpx.HTTPError, KeyError) as e:
                    if i == 5: r = {"error": type(e).__name__}; break
                    time.sleep(2 ** i)
            usd = (r.get("tin", 0) * pin + r.get("tout", 0) * pout) / 1e6; rec = {"id": it["id"], "family": it["family"], "label": it["label"], **r, "usd": usd, "tries": i + 1}
            if "probs" in rec: rec["probs"] = {a: round(b, 4) for a, b in rec["probs"].items()}; rec["ms"] = round(rec["ms"], 1)
            if re.search(r"credit_balance|insufficient_quota", str(r.get("error"))): st["stop"] = r["error"]; return      # no answer was refused or wrong: nothing to write down
            with lock:
                st["usd"] += usd; st["err" if "error" in r else "ok"] += 1; f.write(json.dumps(rec) + "\n"); f.flush()
                if st["err"] > 30 and st["err"] > st["ok"]: st["stop"] = "too many errors"
                if re.search(r"HTTP (401|402|403)|credit_balance|insufficient_quota", str(r.get("error"))): st["stop"] = r["error"]
        with ThreadPoolExecutor(a.workers) as ex: list(ex.map(go, todo))
    print("%-34s asked %d ok %d err %d  total $%.3f  %.0fs %s" % (a.model, len(todo), st["ok"], st["err"], st["usd"], time.time() - t0, st["stop"] or ("BUDGET" if st["usd"] >= a.max_usd else "")))
if __name__ == "__main__": main()
