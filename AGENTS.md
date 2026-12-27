# First Pass: instructions for agents

A benchmark that shows which finance and regulated-work decisions a fast model can take. Run everything from the repo root. Every read command takes `--json`.

| The user wants | Run |
|---|---|
| to know what is measured | `python -m firstpass families` |
| a threshold for one decision | `python -m firstpass threshold <model> <family> --max-error 0.05` |
| to split a workflow between fast and slow models | `python -m firstpass route`, then `python -m firstpass cascade <fast> <slow>` |
| a report card for a model on the leaderboard | `python -m firstpass card <model>` |
| a report card for their own model | `python -m firstpass export > items.jsonl`, answer every item, then `python -m firstpass card answers.jsonl --name <name>` |
| to see what a new checkpoint broke | `python -m firstpass compare <old> <new>` (each a model or an answers file) |
| to understand one failure | `python -m firstpass show <item-id>` |
| fast against slow, per family | `python -m firstpass leaderboard` |

An answers file has one line per item: `{"id": "...", "probs": {"<option key>": 0.9, ...}, "ms": 71}`. Give a probability for every option. An item without an answer counts as wrong.

## How to report results

- Give the interval, not only the score. One family has about 40 leaderboard items, so 95% can mean anything from 83% to 99%.
- Thresholds were measured on class-balanced items. Tell the user to check the threshold on their own data.
- Only say a family "needs reasoning" when `leaderboard` lists it under "reasoning pays".
- Map the user's decision to a family by its `stands_for` field. If none fits, say so.

## Rules for changing the benchmark

1. No model may write, choose or correct a label.
2. `label_source` says in plain words where the answer comes from. Do not claim more checking than happened.
3. `evidence`, `label` and `label_origin` never go into a prompt.
4. After changing a family: `python -m firstpass.build <family>`, `python -m firstpass.finalize`, `python -m firstpass.baselines <family>`, `python -m unittest discover -s tests`. If a cheap baseline is far above the commonest answer in an injected-error family, look for a leak.
5. Do not train on `eval` or `real_errors`.
6. Keys come from the environment or `~/.env`. Never print, log or commit one. Model runs cost money: `firstpass.run` stops at `--max-usd`.
