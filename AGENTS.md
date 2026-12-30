# InstinctBench: instructions for agents

A benchmark that shows which decisions in professional work a fast model can take, sector by sector. Run everything from the repo root. Every read command takes `--json`, and most take `--sector`.

| The user wants | Run |
|---|---|
| to know which sectors are covered | `python -m instinctbench sectors` |
| to know what is measured | `python -m instinctbench families`, or `--sector <sector>` for one |
| a threshold for one decision | `python -m instinctbench threshold <model> <family> --max-error 0.05` |
| to split a workflow between fast and slow models | `python -m instinctbench route`, then `python -m instinctbench cascade <fast> <slow>` |
| a report card for a model on the leaderboard | `python -m instinctbench card <model>` |
| a report card for their own model | `python -m instinctbench export > items.jsonl`, answer every item, then `python -m instinctbench card answers.jsonl --name <name>` |
| to see what a new checkpoint broke | `python -m instinctbench compare <old> <new>` (each a model or an answers file) |
| to know which System One model is best | `python -m instinctbench leaderboard` (System One models first; `--sector` for one field) |
| to understand one failure | `python -m instinctbench show <item-id>` |
| where reasoning helps, per family | `python -m instinctbench leaderboard` (end of the output) |

An answers file has one line per item: `{"id": "...", "probs": {"<option key>": 0.9, ...}, "ms": 71}`. Give a probability for every option. An item without an answer counts as wrong.

## How to report results

- Give the interval, not only the score. One family has about 40 leaderboard items, so 95% can mean anything from 83% to 99%.
- Thresholds were measured on class-balanced items. Tell the user to check the threshold on their own data.
- Only say reasoning helps on a family when `leaderboard` lists it under "reasoning pays".
- Map the user's decision to a family by its `stands_for` field. If none fits, say so. Do not carry a result over from another sector.

## Rules for changing the benchmark

1. No model may write, choose or correct a label.
2. `label_source` says in plain words where the answer comes from. Do not claim more checking than happened.
3. `evidence`, `label` and `label_origin` never go into a prompt.
4. After changing a family: `python -m instinctbench.build <family>`, `python -m instinctbench.finalize`, `python -m instinctbench.baselines <family>`, `python -m unittest discover -s tests`. If a cheap baseline is far above the commonest answer in an injected-error family, look for a leak.
5. Do not train on `eval` or `real_errors`.
6. Keys come from the environment or `~/.env`. Never print, log or commit one. Model runs cost money: `instinctbench.run` stops at `--max-usd`.
7. The website, the dataset card and the pictures take their names and their claim from `instinctbench/names.py`, and their numbers from the results. After a change: `python -m instinctbench.site` (needs the full data), `python -m instinctbench.page`, `python -m instinctbench.datacard`, `python scripts/figures.py`. The README is written by hand, and a test compares its leaderboard with the results.
