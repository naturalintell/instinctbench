# InstinctBench

**The largest open benchmark of System One models for finance.** 1.4 million decisions of 92 kinds, from filings, rules, markets and courts, each with an answer no model wrote. Free and open source.

System One models, such as TypeSafe's Jev, are fast, single-step models that return a typed answer with a probability. InstinctBench shows, kind by kind, how often they are right and where reasoning helps a model.

Each answer comes from a field the publisher filled in, from arithmetic, from an error put in by code, or from a later record. The [dataset card](https://huggingface.co/datasets/naturalinc/instinctbench) says where the label of every family came from, and carries the leaderboard and the known limits.

[Leaderboard and explorer](https://natural.inc/instinctbench/) · [Dataset](https://huggingface.co/datasets/naturalinc/instinctbench) · [Next to other benchmarks, and what "largest" counts](https://huggingface.co/datasets/naturalinc/instinctbench#next-to-other-benchmarks)

No finance or legal expert has read the `real_errors` items, which come from published records that do not add up or misstate a rule. Code checked them, and AI systems reviewed part of them.

## Use it

```bash
pip install -e .
python -m instinctbench leaderboard
python -m instinctbench threshold jev-1.16.0 claim_vs_sec_complaint
python -m instinctbench card jev-1.16.0
```

Agents should start with [AGENTS.md](AGENTS.md). To score your own model, export the items, answer them, and ask for a card:

```bash
python -m instinctbench export > items.jsonl
python -m instinctbench card answers.jsonl --name my-model
```

## Rebuild it

The full data is not in git; only the evaluation set is. `scripts/build_all.sh` fetches the source rows at a pinned revision and rebuilds everything. `scripts/run_leaderboard.sh` and `scripts/run_anthropic_live.sh` run the models.

| Path | Holds |
|---|---|
| `instinctbench/families/` | one generator per task family |
| `instinctbench/score.py` | every metric, and the rules for the fast-against-slow verdicts |
| `core/` | the source files of the two real-error sets that were collected separately |
| `results/runs/` | every answer of every leaderboard model |
| `results/wide/` | the same for more items per family, used for the fast-against-slow comparison |
| `results/cards/` | a report card per model, with its failed items and their evidence |
| `paper/` | the analysis code behind the paper, and its saved outputs |

## Cite it

Use GitHub's "Cite this repository" button, which reads [CITATION.cff](CITATION.cff).

## Licence

InstinctBench is free and open source.

- **Code:** [Apache 2.0](LICENSE).
- **Our questions, labels and model results:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use them for anything, with credit.
- **Source records:** they keep the terms of their publishers, listed in the dataset card. One family, `pension_funding_status`, comes from Public Plans Data and may be used for non-commercial purposes only, with credit. Leave it out of any commercial use.

Corrections to any licence are welcome.
