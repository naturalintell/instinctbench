# Analysis code

Independent checks of the benchmark, and the code behind the numbers in the InstinctBench paper. The scripts read the released files and the saved model answers. They don't import the benchmark's own scoring code.

```bash
pip install duckdb numpy scipy scikit-learn matplotlib huggingface_hub
hf download naturalinc/instinctbench --repo-type dataset --revision v0.2.0 --include "items/*" "real_errors/*" --local-dir data/release
paper/run.sh analysis/recompute.py      # the leaderboard, worked out again
paper/run.sh analysis/verdicts.py       # where reasoning pays
paper/run.sh analysis/luna_compare.py   # GPT-6 Luna in one step against the chat models
```

Run these from the repo root. `BENCH` points at another copy of the repo.

- `make_paper.py`, `leak_control.py` and `compare_releases.py` also need version 0.1.0. Set `BENCH_OLD` to a checkout of tag `v0.1.0` with its data in `data/release`.
- `filing_change_class.py` reads a file from the source study of the filing items, which is not released. Its output is in `ledger/`.
- `ledger/` holds the saved outputs. `ledger/numbers.json` has every number the paper uses.
