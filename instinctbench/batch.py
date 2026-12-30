"""Anthropic models through the Message Batches API (half price, no live latency).
python -m instinctbench.batch submit "<model>" [N] | collect "<model>" [N]   (N items per family, into results/wide)     Latency comes from the live answers of instinctbench.run."""
import json, os, sys, time
import httpx
from .models import M, prompt, schema, spread, key, Fail
from .run import load, slug
U = "https://api.anthropic.com/v1/messages/batches"
def main(cmd, name, wide=None):
    k = key("anthropic"); H = {"x-api-key": k, "anthropic-version": "2026-10-21"}; _, model, _, cfg, pin, pout = M[name]; d = "results/%s/%s" % ("wide" if wide else "runs", slug(name)); path = d + ".jsonl"; st = d + ".batch.json"; items = {x["id"]: x for x in (load(int(wide), True) if wide else load())}
    done = {r["id"] for r in map(json.loads, open(path)) if "error" not in r or "refus" in r["error"]} if os.path.exists(path) else set()
    if cmd == "submit":
        todo = [x for i, x in items.items() if i not in done]; R = []; ids = {}
        for n, x in enumerate(todo):
            b = {"model": model, "max_tokens": 8000 if cfg["think"] else 200, "messages": [{"role": "user", "content": prompt(x)}], "output_config": {"format": {"type": "json_schema", "schema": schema(json.loads(x["options"]))}}, "thinking": {"type": "adaptive" if cfg["think"] else "disabled"}}
            if cfg["think"]: b["output_config"]["effort"] = cfg["effort"]
            ids["r%d" % n] = x["id"]; R.append({"custom_id": "r%d" % n, "params": b})
        r = httpx.post(U, headers=H, json={"requests": R}, timeout=300); r.raise_for_status(); json.dump({"id": r.json()["id"], "ids": ids}, open(st, "w")); print(name, "submitted", len(R))
    else:
        s = json.load(open(st)); d = httpx.get(U + "/" + s["id"], headers=H, timeout=60).json(); print(name, d["processing_status"], d["request_counts"])
        if d["processing_status"] != "ended" or s.get("collected"): return
        usd = ok = bad = 0
        with open(path, "a") as f:
            for l in httpx.get(d["results_url"], headers=H, timeout=600).text.splitlines():
                r = json.loads(l); it = items.get(s["ids"][r["custom_id"]])
                if not it or it["id"] in done: continue     # rebuilt since, or already answered
                rec = {"id": it["id"], "family": it["family"], "label": it["label"], "batch": True, "usd": 0}
                if r["result"]["type"] != "succeeded": rec["error"] = r["result"]["type"]
                else:
                    m = r["result"]["message"]; u = m["usage"]; rec.update(tin=u["input_tokens"], tout=u["output_tokens"], served=m["model"], usd=(u["input_tokens"] * pin + u["output_tokens"] * pout) / 1e6)
                    try:
                        if m["stop_reason"] != "end_turn": raise Fail("stopped: " + m["stop_reason"])
                        j = json.loads(next(b["text"] for b in m["content"] if b["type"] == "text")); rec["probs"] = {a: round(b, 4) for a, b in spread(json.loads(it["options"]), j["answer"], j["probability"]).items()}; rec["answer"] = j["answer"]
                    except (Fail, ValueError, KeyError, StopIteration) as e: rec["error"] = str(e)[:100] or type(e).__name__
                usd += rec["usd"] / 2; ok += "error" not in rec; bad += "error" in rec; f.write(json.dumps(rec) + "\n")
        s["collected"] = True; json.dump(s, open(st, "w")); print("  ok %d failed %d, billed about $%.2f at the batch price" % (ok, bad, usd))
if __name__ == "__main__": main(*sys.argv[1:4])
