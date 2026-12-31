"""Report card for one model -> results/cards/<model>/{card.json, card.md, card.html, failed.jsonl}. The JSON is for agents, the HTML for people."""
import html, json, os
import duckdb
from .core import FAMILIES, DEMANDS
from .models import ALL
from .run import slug
from .score import summary, by_family, by_sector, bins, threshold, wilson

from .core import test_files
def items(ids):
    c = duckdb.connect(); c.execute("create table t(id varchar)"); c.executemany("insert into t values (?)", [[i] for i in ids]); q = c.execute("select a.* from " + test_files() + " a join t using(id)"); n = [d[0] for d in q.description]
    return {r[0]: dict(zip(n, r)) for r in q.fetchall()}

def curve(rs):
    """Error rate against the share of answers acted on, most certain first."""
    a = sorted(rs, key=lambda r: -r["conf"]); w = 0; out = []
    for i, r in enumerate(a, 1):
        w += not r["ok"]
        if i == len(a) or a[i]["conf"] != r["conf"]: out.append([round(i / len(a), 4), round(w / i, 4), round(r["conf"], 4)])
    return out[:: max(1, len(out) // 120)] + out[-1:]

def build(model, answers):
    from . import families  # noqa: F401
    rs = list(answers.values()); F = {}
    for f, x in sorted(by_family(rs).items()):
        s = summary(x, model); fam = FAMILIES.get(f); F[f] = {**s, "vertical": fam.vertical, "demand": fam.demand, "label_origin": fam.origin, "act_at_5pct_error": threshold(x, .05), "decision": fam.decision}
    D = {}
    for k in DEMANDS:
        x = [r for r in rs if FAMILIES[r["family"]].demand == k]
        if x: D[k] = summary(x, model)
    wrong = sorted((r for r in rs if not r["ok"]), key=lambda r: -r["conf"]); I = items([r["id"] for r in wrong])
    failed = [{"id": r["id"], "family": r["family"], "answer": r.get("answer"), "probability": r["conf"], "right_answer": r["label"], "error": r.get("error"), "content": I[r["id"]]["state"], "question": I[r["id"]]["question"], "options": json.loads(I[r["id"]]["options"]), "label_origin": I[r["id"]]["label_origin"], "evidence": json.loads(I[r["id"]]["evidence"]), "source_url": I[r["id"]]["source_url"]} for r in wrong if r["id"] in I]
    return {"model": model, "mode": ALL[model][2] if model in ALL else None, "overall": summary(rs, model), "calibration": bins([r for r in rs if "probs" in r]), "error_by_coverage": curve([r for r in rs if "probs" in r]), "by_sector": {k: summary(v, model) for k, v in by_sector(rs).items()}, "by_demand": D, "families": F}, failed

P = lambda x: "-" if x is None else "%.1f%%" % (100 * x)
def write(model, answers, out="results/cards"):
    c, failed = build(model, answers); d = os.path.join(out, slug(model)); os.makedirs(d, exist_ok=True); o = c["overall"]
    json.dump(c, open(d + "/card.json", "w"), indent=1); open(d + "/failed.jsonl", "w").write("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in failed))
    rows = sorted(c["families"].items(), key=lambda z: z[1]["accuracy"]); cost = "$%.3f" % o["usd_per_1000"] if o.get("usd_per_1000") is not None else "not known"
    T = lambda t: "%s of answers can be acted on at probability %.2f or more" % (P(t["coverage"]), t["threshold"]) if t else "no threshold reaches it"
    md = ["# Report card: %s" % model, "", "%d test items, %d task families. Accuracy **%s** (95%% interval %s to %s). A call that failed counts as wrong (%d)." % (o["n"], len(rows), P(o["accuracy"]), P(o["ci"][0]), P(o["ci"][1]), o["failed"]), "",
          "| Measure | Value |", "|---|---|", "| Cost per 1,000 decisions | %s |" % cost, "| Response time, median / 95th percentile | %s / %s ms |" % (round(o["p50_ms"]) if o["p50_ms"] else "-", round(o["p95_ms"]) if o["p95_ms"] else "-"), "| Calibration error (0 is best) | %.3f |" % o["ece"], "| Brier score (0 is best) | %.3f |" % o["brier"], "| Share of decisions code can take at 5%% error | %s |" % P(o["cover_5"]), "",
          "## Task families, weakest first", "", "| Family | Needs | Accuracy | 95% interval | Acting at 5% error |", "|---|---|---|---|---|"] + ["| %s | %s | %s | %s to %s | %s |" % (f, s["demand"], P(s["accuracy"]), P(s["ci"][0]), P(s["ci"][1]), T(s["act_at_5pct_error"])) for f, s in rows]
    md += ["", "## Wrong answers given with the most confidence", ""] + ["- `%s`: answered **%s** at %.2f, right answer **%s**. Label from: %s. Evidence: `%s`" % (x["id"], x["answer"], x["probability"], x["right_answer"], x["label_origin"].replace("_", " "), json.dumps(x["evidence"], ensure_ascii=False)[:220]) for x in failed[:15]]
    open(d + "/card.md", "w").write("\n".join(md) + "\n"); open(d + "/card.html", "w").write(page(c, failed)); return d, c

def page(c, failed):
    o = c["overall"]; e = html.escape; W = 300
    cal = "".join('<circle cx="%.0f" cy="%.0f" r="%.1f"/>' % (30 + b["conf"] * 250, 260 - b["acc"] * 250, 3 + 9 * (b["n"] / o["n"]) ** .5) for b in c["calibration"]); mx = max([.05] + [p[1] for p in c["error_by_coverage"]])
    cov = " ".join("%.1f,%.1f" % (30 + p[0] * 250, 260 - p[1] / mx * 240) for p in c["error_by_coverage"])
    tr = "".join("<tr><td>%s<td>%s<td class=n>%s<td><i style='width:%.0f%%'></i><td class=n>%s" % (f.replace("_", " "), s["demand"], P(s["accuracy"]), 100 * s["accuracy"], P(s["cover_5"])) for f, s in sorted(c["families"].items(), key=lambda z: z[1]["accuracy"]))
    fl = "".join("<details><summary>%s <b>%s</b> at %.2f, right answer <b>%s</b></summary><pre>%s</pre><p>%s</p><pre>%s</pre><a href='%s'>source</a></details>" % (x["family"].replace("_", " "), e(str(x["answer"])), x["probability"], e(x["right_answer"]), e(x["content"][:2500]), e(x["question"]), e(json.dumps(x["evidence"], ensure_ascii=False, indent=1)[:900]), e(x["source_url"])) for x in failed[:40])
    st = lambda a, b: "<div><span>%s</span><strong>%s</strong></div>" % (a, b)
    return """<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width"><title>%s report card</title><style>:root{color-scheme:light dark}body{font:15px/1.5 system-ui;max-width:860px;margin:32px auto;padding:0 16px}h1{font-size:26px}.s{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:16px}.s span{display:block;font-size:13px;opacity:.7}.s strong{font-size:22px;font-weight:600}svg{width:%dpx;max-width:100%%}svg line,svg polyline{stroke:currentColor;fill:none}circle{fill:light-dark(#3a2bff,#8f87ff);opacity:.8}polyline{stroke:light-dark(#3a2bff,#8f87ff)!important;stroke-width:2}text{font-size:11px;fill:currentColor}table{border-collapse:collapse;width:100%%}td,th{padding:4px 8px;border-bottom:1px solid #8883;text-align:left}.n{text-align:right;font-variant-numeric:tabular-nums}td i{display:block;height:8px;background:light-dark(#3a2bff,#8f87ff);border-radius:0 4px 4px 0}td:nth-child(4){width:160px}pre{white-space:pre-wrap;overflow-wrap:anywhere;font-size:12px;background:#8881;padding:8px}figure{display:inline-block;margin:16px 24px 0 0}</style><h1>%s</h1><p>%d test items in %d task families. Accuracy %s (95%% interval %s to %s).</p><div class=s>%s</div>
<figure><figcaption>Calibration: stated probability (across) against share right (up)</figcaption><svg viewBox="0 0 300 280"><line x1=30 y1=260 x2=280 y2=10 stroke-dasharray=4 opacity=.5 /><line x1=30 y1=260 x2=280 y2=260 /><line x1=30 y1=260 x2=30 y2=10 />%s<text x=26 y=274>0</text><text x=268 y=274>100%%</text><text x=0 y=16>100%%</text></svg></figure>
<figure><figcaption>Error rate (up) against share of answers acted on (across)</figcaption><svg viewBox="0 0 300 280"><line x1=30 y1=260 x2=280 y2=260 /><line x1=30 y1=260 x2=30 y2=10 /><polyline points="%s"/><text x=26 y=274>0</text><text x=268 y=274>100%%</text><text x=0 y=24>%s</text></svg></figure>
<h2>Task families, weakest first</h2><table><tr><th>Family<th>Needs<th class=n>Accuracy<th><th class=n>Actionable at 5%% error</tr>%s</table><h2>Most confident wrong answers</h2>%s""" % (e(c["model"]), W, e(c["model"]), o["n"], len(c["families"]), P(o["accuracy"]), P(o["ci"][0]), P(o["ci"][1]), st("Cost per 1,000", "$%.3f" % o["usd_per_1000"] if o.get("usd_per_1000") is not None else "-") + st("Median response", "%d ms" % o["p50_ms"] if o["p50_ms"] else "-") + st("Calibration error", "%.3f" % o["ece"]) + st("Actionable at 5% error", P(o["cover_5"])), cal, cov, P(mx), tr, fl)
