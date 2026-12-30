"""results/open/*.jsonl -> results/open/README.md (the table) and results/open/eval_results/<model>.yaml (Hugging Face's results format, for a model's own page).
Run: PYTHONPATH=. python scripts/open_results.py COMMIT   (the commit the answers are published at)"""
import glob, os, sys
from instinctbench.models import OPEN
from instinctbench.run import slug
from instinctbench.score import read, summary
COMMIT = sys.argv[1] if len(sys.argv) > 1 else "main"; DATE = "2026-12-27"; DATASET = "naturalinc/instinctbench"
P = lambda x: "%.1f%%" % (100 * x)
rows = []
os.makedirs("results/open/eval_results", exist_ok=True)
for n, (_, _, _, cfg, _, _) in OPEN.items():
    p = "results/open/%s.jsonl" % slug(n)
    if not os.path.exists(p): continue
    s = summary(list(read(p).values()))
    if s["n"] != 3663: sys.exit("%s has %d of 3,663 items: finish the run first" % (n, s["n"]))
    rows.append((s["accuracy"], n, cfg, s)); src = "https://github.com/naturalintell/instinctbench/blob/%s/%s" % (COMMIT, p)
    note = "BF16 GGUF in llama.cpp, one pass, no reasoning. 3,663 items, %d failed and counted as wrong." % s["failed"]
    open("results/open/eval_results/%s.yaml" % slug(n), "w").write("".join('- dataset:\n    id: %s\n    task_id: %s\n  value: %.4f\n  date: "%s"\n  source:\n    url: %s\n    name: "InstinctBench: every answer"\n  notes: "%s"\n' % (DATASET, t, s[k], DATE, src, note) for t, k in (("accuracy", "accuracy"), ("calibration_error", "ece"))))
rows.sort(key=lambda r: -r[0])
md = ["# Open models", "", "Open-weight decision models on the 3,663 finance items of version 0.2.0. The items of the other sectors have not been run on them, and names in 107 of these items were replaced by letters since. We ran each one ourselves with llama.cpp 1.2.0 at full BF16 precision, in one pass without reasoning. An item a model could not answer counts as wrong.", "",
      "| Model | Accuracy | 95% interval | Calibration error | Failed items | Every answer |", "|---|---|---|---|---|---|"]
md += ["| [%s](https://huggingface.co/%s) | %s | %s to %s | %.3f | %d | [%s.jsonl](%s.jsonl) |" % (n, c["repo"], P(a), P(s["ci"][0]), P(s["ci"][1]), s["ece"], s["failed"], slug(n), slug(n)) for a, n, c, s in rows]
md += ["", "The files run are the conversions llama.cpp's maintainers publish: " + ", ".join("`%s`" % c["gguf"] for _, _, c, _ in rows) + ". Response times are left out: these ran on a laptop.", "",
       "No finance or legal expert has read the items built from real errors.", "", "## Run it yourself", "", "```bash", "llama-server -hf ggml-org/Kev-4B-GGUF:BF16 --port 8091 -np 2 -c 32768 -b 16384 -ub 16384 --no-mmproj", "python -m instinctbench.run kev-4b --workers 2", "python scripts/open_results.py", "```", "",
       "The batch size matters. With llama.cpp's default, every item over 512 tokens fails.", ""]
open("results/open/README.md", "w").write("\n".join(md)); print("\n".join(md[4:6 + len(rows)]))
