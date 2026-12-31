"""results/open/*.jsonl -> results/open/README.md (the table) and results/open/eval_results/<model>.yaml (Hugging Face's results format, for a model's own page).
Run: PYTHONPATH=. python scripts/open_results.py COMMIT   (the commit the answers are published at)"""
import os, sys
from instinctbench import families  # noqa: F401
from instinctbench.models import OPEN
from instinctbench.names import MODELS, SITE
from instinctbench.run import slug
from instinctbench.score import by_sector, current, read, summary
COMMIT = sys.argv[1] if len(sys.argv) > 1 else "main"; DATE = {"laya": "2026-12-30"}; LAST = "2026-12-31"; DATASET = "naturalinc/instinctbench"; OLD = 3663      # finance items of version 0.2.0
P = lambda x: "%.1f%%" % (100 * x); N = lambda x: format(x, ",")
ids = current(); rows = {True: [], False: []}
os.makedirs("results/open/eval_results", exist_ok=True)
for n, (_, _, _, cfg, _, _) in OPEN.items():
    p = "results/open/%s.jsonl" % slug(n)
    if not os.path.exists(p): continue
    r = read(p); now = {i: v for i, v in r.items() if i in ids}; full = len(now) == len(ids)
    if not full and len(r) != OLD: sys.exit("%s has %s of %s items: finish the run first" % (n, N(len(now)), N(len(ids))))
    r = list((now if full else r).values()); s = summary(r); rows[full].append((s["accuracy"], n, cfg, s, by_sector(r))); src = "https://github.com/naturalintell/instinctbench/blob/%s/%s" % (COMMIT, p)
    note = "BF16 GGUF in llama.cpp, one pass, no reasoning. %s items%s, %d failed and counted as wrong." % (N(s["n"]), "" if full else " (finance, version 0.2.0)", s["failed"])
    open("results/open/eval_results/%s.yaml" % slug(n), "w").write("".join('- dataset:\n    id: %s\n    task_id: %s\n  value: %.4f\n  date: "%s"\n  source:\n    url: %s\n    name: "InstinctBench: every answer"\n  notes: "%s"\n' % (DATASET, t, s[k], DATE.get(slug(n), LAST) if full else "2026-12-27", src, note) for t, k in (("accuracy", "accuracy"), ("calibration_error", "ece"))))
for v in rows.values(): v.sort(key=lambda r: -r[0])
def table(R):
    return ["| Model | Right | 95% interval | Calibration error | Failed items | Every answer |", "|---|---|---|---|---|---|"] + ["| [%s](https://huggingface.co/%s) | %s | %s to %s | %.3f | %d | [%s.jsonl](%s.jsonl) |" % (MODELS[n][0], c["repo"], P(a), P(s["ci"][0]), P(s["ci"][1]), s["ece"], s["failed"], slug(n), slug(n)) for a, n, c, s, _ in R]
md = ["# Open models", "", "Open-weight decision models on the same %s test items as every other model. They are part of [the ranking](%sleaderboard/). We ran each one ourselves with llama.cpp 1.2.0 at full BF16 precision, in one pass without reasoning. An item a model could not answer counts as wrong." % (N(len(ids)), SITE), "", *table(rows[True])]
if rows[False]: md += ["", "## Run on finance only", "", "On the %s finance items of version 0.2.0. Names in 107 of them were replaced by letters since." % N(OLD), "", *table(rows[False])]
allr = rows[True] + rows[False]
md += ["", "The files run are the conversions llama.cpp's maintainers publish: " + ", ".join("`%s`" % c["gguf"] for _, _, c, _, _ in allr) + ". Response times are left out: these ran on a laptop.", "",
       "Most finance answers come from a first run on December 27, 2026. The other sectors, and the finance items whose text changed since, were answered on December 30 and 31. Before that second run, each model was asked at least 100 finance items again, to check that it still gave the same answers.", "",
       "No expert in any of these fields has read the items.", "", "## Run it yourself", "", "```bash", "llama-server -hf ggml-org/Kev-4B-GGUF:BF16 --port 8091 -np 2 -c 32768 -b 16384 -ub 16384 --no-mmproj", "python -m instinctbench.run kev-4b --workers 2", "PYTHONPATH=. python scripts/open_results.py", "```", "",
       "The batch size matters. With llama.cpp's default, every item over 512 tokens fails. The longest item has about 11,700 tokens. If these settings need more memory than you have, `-np 1 -c 3072 -b 3072 -ub 3072` is enough for all but %d items, and the command can be run again with a larger size for those."  % max(sum((x.get("tin") or 0) > 3072 for x in read("results/open/%s.jsonl" % slug(n)).values()) for n in OPEN), ""]
open("results/open/README.md", "w").write("\n".join(md)); print("\n".join(table(rows[True]) + table(rows[False])[2:]))
