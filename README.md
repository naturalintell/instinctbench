<h1 align="center">InstinctBench</h1>

<p align="center">
  A work of <a href="https://natural.inc"><picture><source media="(prefers-color-scheme: dark)" srcset="site/natural-intelligence-light.png"><img alt="" src="site/natural-intelligence.png" height="20" align="top"></picture> <b>Natural Intelligence</b></a>
</p>

<h2 align="center">The broadest open benchmark of System One models for professional work</h2>

<p align="center">
  System One models answer in one step, without reasoning first.<br>
  <b>Jev 1.16 is the best of them: 78.2% right, and first in 17 of 20 sectors.</b>
</p>

<h3 align="center"><a href="https://natural.inc/instinctbench/leaderboard/"><ins>See the leaderboard</ins></a> &nbsp;·&nbsp; <a href="https://huggingface.co/datasets/naturalinc/instinctbench"><ins>Get the dataset</ins></a> &nbsp;·&nbsp; <a href="#score-your-own-model"><ins>Score your model</ins></a></h3>

<p align="center">
  <a href="https://github.com/naturalintell/instinctbench/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/naturalintell/instinctbench?style=flat&label=stars&logo=github&labelColor=0b0c1a&color=3a2bff"></a>
  <a href="https://huggingface.co/datasets/naturalinc/instinctbench"><img alt="Hugging Face downloads" src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fhuggingface.co%2Fapi%2Fdatasets%2Fnaturalinc%2Finstinctbench&query=%24.downloads&label=downloads&logo=huggingface&labelColor=0b0c1a&color=3a2bff"></a>
  <a href="https://github.com/naturalintell/instinctbench/releases"><img alt="Latest release" src="https://img.shields.io/github/v/release/naturalintell/instinctbench?label=release&labelColor=0b0c1a&color=3a2bff"></a>
  <a href="LICENSE"><img alt="Code: Apache 2.0" src="https://img.shields.io/badge/code-Apache%202.0-3a2bff?labelColor=0b0c1a"></a>
  <a href="#license"><img alt="Data: CC BY 4.0" src="https://img.shields.io/badge/data-CC%20BY%204.0-3a2bff?labelColor=0b0c1a"></a>
</p>

<p align="center">
  <a href="https://natural.inc/instinctbench/leaderboard/"><img src="data/release/assets/banner.png" alt="System One ranking. 1: Jev 1.16, one step, 78.2% right. 2: Nemotron 3.5 Decision 8B, open weights, 75.1% right. 3: GPT-6 Luna, no reasoning, 73.5% right. 4: Jev 1.14, one step, 72.6% right. 5: Gemini 3.5 Flash-Lite, minimal thinking, 72.5% right. 6: d3-flash, open weights, 72.0% right. 7: Jev 1.13, one step, 71.8% right. 8: GPT-6 Luna, one step, 71.3% right. 9: Claude Haiku 5.5, no thinking, 70.1% right. 10: Grok 4.3, no reasoning, 66.9% right. 11: Kev 4B, open weights, 63.7% right. 12: Laya, open weights, 43.4% right." width="880"></a>
</p>

19,783 test items, 495 kinds of decision and 20 sectors, from finance, law and healthcare to software, construction and logistics. Every model answers the same items. Jev 1.16 is shown at its introductory price, which doubles on January 1, 2027. [Intervals, calibration and every sector →](https://natural.inc/instinctbench/leaderboard/)

<details>
<summary><b>The ranking as a table, with intervals</b></summary>

| Model | Right (95% interval) | Response time | Price per 1,000 |
|---|---|---|---|
| Jev 1.16, one step | **78.2%** (77.6 to 78.8) | 73 ms | $0.012 |
| Nemotron 3.5 Decision 8B, open weights | **75.1%** (74.5 to 75.7) | - | - |
| GPT-6 Luna, no reasoning | **73.5%** (72.9 to 74.1) | 573 ms | $0.044 |
| Jev 1.14, one step | **72.6%** (72.0 to 73.2) | 71 ms | $0.024 |
| Gemini 3.5 Flash-Lite, minimal thinking | **72.5%** (71.8 to 73.1) | 524 ms | $0.14 |
| d3-flash, open weights | **72.0%** (71.4 to 72.6) | - | - |
| Jev 1.13, one step | **71.8%** (71.2 to 72.5) | 65 ms | $0.024 |
| GPT-6 Luna, one step | **71.3%** (70.7 to 71.9) | 127 ms | $0.035 |
| Claude Haiku 5.5, no thinking | **70.1%** (69.5 to 70.8) | 592 ms | $0.080 |
| Grok 4.3, no reasoning | **66.9%** (66.2 to 67.5) | 545 ms | $0.70 |
| Kev 4B, open weights | **63.7%** (63.0 to 64.4) | - | - |
| Laya, open weights | **43.4%** (42.7 to 44.1) | - | - |

</details>

<details>
<summary><b>Models that reason first, for reference</b></summary>

| Model | Right (95% interval) | Response time | Price per 1,000 |
|---|---|---|---|
| Claude Sonnet 5.6, thinking | **89.1%** (88.6 to 89.5) | 1,286 ms | $2.75 |
| GPT-6.2 Sol, high reasoning | **88.6%** (88.1 to 89.0) | 1,050 ms | $1.59 |
| GPT-6.2 Sol, medium reasoning | **88.3%** (87.9 to 88.8) | 925 ms | $1.05 |
| GPT-6 Luna, reasoning | **84.8%** (84.3 to 85.3) | 1,045 ms | $0.14 |
| Claude Haiku 5.5, thinking | **84.6%** (84.1 to 85.1) | 1,334 ms | $0.19 |

</details>

## Jev 1.16 leads in 17 of 20 sectors

It does best in finance (86% right) and worst in healthcare (68%). Its lead over the next model is beyond chance in 9 of them. In the other 3, Nemotron 3.5 Decision 8B is ahead, by 0.9 points or less, which is within chance.

<p align="center">
  <a href="https://natural.inc/instinctbench/#sectors"><img src="data/release/assets/sectors.png" alt="Share right for each System One model in each of 20 sectors. Jev 1.16 leads in 17 of 20 sectors. Its share in each: finance 86%, cybersecurity 82%, customer service & office support 82%, insurance 82%, media, advertising & telecom 81%, science & research 80%, manufacturing & product safety 80%, software engineering 79%, medicines & medical devices 78%, transport, customs & logistics 78%, accounting, audit & tax 78%, hiring, workplace & labor 77%, agriculture, food & restaurants 76%, retail, wholesale & e-commerce 75%, education 72%, construction, engineering & real estate 71%, government & public services 71%, legal services & courts 70%, energy, utilities, mining & environment 70%, healthcare 68%. Nemotron 3.5 Decision 8B is ahead in retail, wholesale & e-commerce, with 75.0% to 74.9%. Nemotron 3.5 Decision 8B is ahead in healthcare, with 68.5% to 68.1%. Nemotron 3.5 Decision 8B is ahead in medicines & medical devices, with 79.1% to 78.2%." width="880"></a>
</p>

## What it tells you

<table>
<tr>
<td width="50%" valign="middle">

### Where reasoning helps

The same models, with reasoning off and on, on 495 kinds of decision. Arithmetic goes from 63% to 98% right. Sorting, matching and reading change by 5 points or less.

[All 495 kinds →](https://natural.inc/instinctbench/decisions/)

</td>
<td width="50%">
  <a href="https://natural.inc/instinctbench/decisions/"><img src="data/release/assets/reasoning.png" alt="Share right with reasoning off and on. Arithmetic: 63% to 98%. Checking a source: 84% to 96%. Predicting: 54% to 59%. Sorting: 74% to 79%. Matching names: 87% to 90%. Reading a text: 94% to 97%." width="100%"></a>
</td>
</tr>
<tr>
<td width="50%" valign="middle">

### A threshold for each decision

Choose a decision, a model and the error you can live with. Get the probability to act on, how much it covers, and how sure that is.

[Try one →](https://natural.inc/instinctbench/decisions/tariff-heading/)

</td>
<td width="50%">
  <a href="https://natural.inc/instinctbench/decisions/tariff-heading/"><img src="data/release/assets/threshold.png" alt="For tariff headings with Jev 1.16 and 5% wrong answers allowed: act when the probability is 0.88 or higher. That covers 76% of decisions, with 4.2% wrong." width="100%"></a>
</td>
</tr>
<tr>
<td width="50%" valign="middle">

### System One first, then reasoning

Let a System One model answer everything, and send on only what it is least sure of. With 30% sent on, Jev 1.16 and Claude Sonnet 5.6 together are 86.1% right. Sonnet alone is 89.1% right, at 2.7 times the price.

[Mix two models →](https://natural.inc/instinctbench/leaderboard/#cascade)

</td>
<td width="50%">
  <a href="https://natural.inc/instinctbench/leaderboard/#cascade"><img src="data/release/assets/cascade.png" alt="With 30% of answers sent on to the reasoning model, 86.1% are right, at $1.01 per 1,000." width="100%"></a>
</td>
</tr>
<tr>
<td width="50%" valign="middle">

### Evidence with every answer

Each answer comes from a field the publisher filled in, from arithmetic, from an error put in by code, or from a later record. The item says which, and carries the proof.

[Read the items →](https://natural.inc/instinctbench/decisions/real-nonprofit-return-error/)

</td>
<td width="50%">
  <a href="https://natural.inc/instinctbench/decisions/real-nonprofit-return-error/"><img src="data/release/assets/evidence.png" alt="A real nonprofit return whose net assets do not equal assets less liabilities. The right answer says so, and the evidence gives the gap: 5,357." width="100%"></a>
</td>
</tr>
</table>

## Quick start

Load the data:

```python
from datasets import load_dataset

items = load_dataset("naturalinc/instinctbench")
```

Or ask the benchmark a question:

```bash
git clone https://github.com/naturalintell/instinctbench && cd instinctbench && pip install -e .
python -m instinctbench leaderboard
python -m instinctbench threshold jev-1.16.0 claim_vs_sec_complaint
```

### Score your own model

Export the test items, answer them, and get a report card. It runs on your machine.

```bash
python -m instinctbench export > items.jsonl
python -m instinctbench card answers.jsonl --name my-model
```

### Use it from a coding agent

[AGENTS.md](AGENTS.md) tells Claude Code, Codex, Cursor and others which command answers which question. Try:

> Which decisions in my workflow can a System One model take, and at what threshold?

## Know before you use it

- **No expert panel has read the items**, in any sector. Code checked every one. The `real_errors` set holds published records that do not add up or that misstate a rule, and AI systems reviewed part of it.
- **Classes are balanced.** Check a threshold on your own data before you rely on it.
- **"Broadest" counts kinds of decision** from professional work. Other collections have more rows or more general tasks. [All of them, with their sizes →](https://natural.inc/instinctbench/#compare)

## Rebuild it

Only the evaluation set is in git. `scripts/build_all.sh` fetches the source rows at a pinned revision and rebuilds everything. `scripts/run_leaderboard.sh` and `scripts/run_anthropic_live.sh` run the models. `python -m instinctbench.page` builds the website.

| Path | Holds |
|---|---|
| `instinctbench/families/`, `instinctbench/sectors/` | one generator for each kind of decision: finance, and the 19 other sectors |
| `docs/research/` | a note for each sector: its sources, what was left out, and its limits |
| `instinctbench/score.py` | every metric, and the rules for the verdicts |
| `core/` | the source files of the two real-error sets that were collected separately |
| `results/runs/`, `results/wide/` | every answer of every leaderboard model, and more items per kind |
| `results/cards/` | a report card per model, with its failed items and their evidence |
| `paper/` | the analysis code behind the paper, and its saved outputs |
| `site/` | the website's templates and data |

## Cite it

Use GitHub's "Cite this repository" button, which reads [CITATION.cff](CITATION.cff).

## License

InstinctBench is free and open source.

- **Code:** [Apache 2.0](LICENSE).
- **Our questions, labels and model results:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use them for anything, with credit.
- **Source records:** they keep [their publishers' terms](https://huggingface.co/datasets/naturalinc/instinctbench/blob/main/docs/licences.md). One kind, `pension_funding_status`, comes from Public Plans Data and is for non-commercial use only, with credit. Leave it out of any commercial use. Five kinds are built from Stack Exchange posts, and their items stay under [CC BY-SA](https://creativecommons.org/licenses/by-sa/4.0/): `support_request_queue`, `support_request_moved`, `support_request_closed`, `support_same_question` and `support_reply_match`.

Corrections to any license are welcome.

<p align="center">
  A work of <a href="https://natural.inc"><b>Natural Intelligence</b></a> &nbsp;·&nbsp; <a href="https://x.com/naturalintelinc">X</a> &nbsp;·&nbsp; <a href="https://github.com/naturalintell">GitHub</a> &nbsp;·&nbsp; <a href="https://huggingface.co/naturalinc">Hugging Face</a>
</p>
