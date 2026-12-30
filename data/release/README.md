---
pretty_name: InstinctBench
language: [en]
license: other
license_name: mixed-public-sources
license_link: https://huggingface.co/datasets/naturalinc/instinctbench#licenses
task_categories: [text-classification, zero-shot-classification, question-answering]
tags: [finance, regulation, benchmark, calibration, system-one, decision-models, jev, llm-evaluation, compliance, system-1, system-2]
size_categories: ["1M<n<10M"]
configs:
- config_name: items
  default: true
  data_files:
  - {split: train, path: items/train/*.parquet}
  - {split: validation, path: items/validation/*.parquet}
  - {split: test, path: items/test/*.parquet}
- config_name: real_errors
  data_files:
  - {split: test, path: real_errors/test/*.parquet}
- config_name: eval
  data_files:
  - {split: test, path: eval/test.parquet}
- config_name: families
  data_files:
  - {split: train, path: index/families.parquet}
- config_name: leaderboard
  data_files:
  - {split: train, path: index/leaderboard.parquet}
- config_name: scores
  data_files:
  - {split: train, path: index/scores.parquet}
---

<h1 align="center">InstinctBench</h1>

<p align="center">
<a href="https://github.com/naturalintell/instinctbench"><img alt="GitHub stars" src="https://img.shields.io/github/stars/naturalintell/instinctbench?style=flat&label=stars&logo=github&color=2a6fdb" style="display:inline;margin:0 2px"></a>
<a href="https://github.com/naturalintell/instinctbench/releases"><img alt="Latest release" src="https://img.shields.io/github/v/release/naturalintell/instinctbench?label=release&color=e8622c" style="display:inline;margin:0 2px"></a>
<a href="https://github.com/naturalintell/instinctbench/blob/main/pyproject.toml"><img alt="Python 3.10 or newer" src="https://img.shields.io/badge/Python-3.10%2B-0e9aa7?logo=python&logoColor=white" style="display:inline;margin:0 2px"></a>
<a href="https://github.com/naturalintell/instinctbench/blob/main/LICENSE"><img alt="Code: Apache 2.0" src="https://img.shields.io/badge/code-Apache%202.0-2da44e" style="display:inline;margin:0 2px"></a>
<a href="#licenses"><img alt="Data: CC BY 4.0" src="https://img.shields.io/badge/data-CC%20BY%204.0-7a52cc" style="display:inline;margin:0 2px"></a>
<a href="https://x.com/naturalintelinc"><img alt="Natural Intelligence on X" src="https://img.shields.io/badge/X-000000?logo=x&logoColor=white" style="display:inline;margin:0 2px"></a>
</p>

<p align="center">
<b>The largest open benchmark of System One models</b><br>
1.4 million decisions of 92 kinds. See which you can trust to a model that answers in one step.<br>
Finance comes first.
</p>

<p align="center">
<a href="https://natural.inc/instinctbench/">Website</a> · <a href="https://natural.inc/instinctbench/leaderboard/">Leaderboard</a> · <a href="https://natural.inc/instinctbench/decisions/">Decisions</a> · <a href="https://github.com/naturalintell/instinctbench">GitHub</a> · <a href="#score-your-model">Score your model</a>
</p>

<p align="center">
<a href="https://natural.inc"><img class="block dark:hidden mx-auto" src="https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/assets/maker-light.png" alt="A work of Natural Intelligence" width="260"><img class="hidden dark:block mx-auto" src="https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/assets/maker-dark.png" alt="A work of Natural Intelligence" width="260"></a>
</p>

<p align="center">
<a href="https://natural.inc/instinctbench/"><img src="https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/assets/banner.png" alt="One of the decisions: did a US bank with these figures fail within two years? Jev 1.16 says yes, 65%, in 84 ms, and is right." width="720"></a>
</p>

System One models, also called decision models, answer in one step with a probability. TypeSafe's Jev was the first. InstinctBench shows which decisions you can trust to them, and where it pays to let a model reason first.

## Quick start

```python
from datasets import load_dataset

test = load_dataset("naturalinc/instinctbench", "eval", split="test")
print(test[0]["state"], test[0]["question"], test[0]["options"], test[0]["label"])
```

| Config | Rows | What it is for |
|---|---|---|
| `eval` | 3,663 | Scoring a model. Every leaderboard model answers these. |
| `items` (default) | 1,380,137 | Training and larger tests: `train` 1,090,251, `validation` 139,605, `test` 150,281 |
| `real_errors` | 5,577 | Testing on published records that do not add up or misstate a rule |
| `families` | 92 | One row per kind of decision: what it is, how hard it is, where its answers come from |
| `leaderboard`, `scores` | 13, 1,196 | Results by model, and by model and kind of decision |

<details>
<summary><b>Load one kind of decision, or use pandas or DuckDB</b></summary>

```python
import duckdb

duckdb.sql("""
    SELECT state, question, options, label
    FROM 'hf://datasets/naturalinc/instinctbench/items/test/*.parquet'
    WHERE family = 'claim_vs_prospectus' LIMIT 5
""").show()
```

```python
import pandas as pd

families = pd.read_json("hf://datasets/naturalinc/instinctbench/index/families.jsonl", lines=True)
print(families[families.verdict == "fast is enough"][["family", "decision"]])
```

</details>

## What a decision looks like

> **26-Week Bill, auctioned 1980-06-23**<br>
> Total tendered: $5,726,880,000<br>
> Total accepted: $3,500,005,000
>
> What was the bid-to-cover ratio (total tendered divided by total accepted), to two decimals?
>
> A. 1.94 &nbsp; B. 1.77 &nbsp; **C. 1.64** &nbsp; D. 1.85

The model returns an option and a probability. Here code worked out the answer from the two amounts. Some decisions are yes or no, some pick one of several options, and some pick a level on a scale.

## Where reasoning helps

We asked two models, Claude Haiku 5.5 and GPT-6 Luna, the same questions with reasoning off and on. **In 28 of 92 kinds of decision, reasoning clearly helped. In 30, the fast answer was already right at least 90% of the time.**

<p align="center">
<img src="https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/assets/reasoning.png" alt="Average accuracy with reasoning off and on. Reading a text: 97% to 98%; Sorting: 79% to 82%; Matching names: 86% to 88%; Checking a source: 92% to 99%; Arithmetic: 75% to 98%; Predicting: 61% to 68%" width="620">
</p>

Open a group to see its decisions. The two figures are accuracy with reasoning off and on.

<details>
<summary><b>Reasoning pays: 28 kinds (accuracy rises 10 points or more)</b></summary>

| Kind | The step it stands for | Off | On |
|---|---|---|---|
| `auction_bid_to_cover` | Compute a figure the record leaves out | 56% | 100% |
| `filing_which_figure_is_wrong` | Send the right cell back for re-keying | 58% | 99% |
| `cot_open_interest_check` | Validate a market data load | 58% | 100% |
| `short_interest_percent_check` | Check a derived figure | 58% | 99% |
| `real_filing_error_term` | Pick the figure to check against the filing | 27% | 67% |
| `prevailing_wage_level` | Check an offer against a wage floor | 63% | 100% |
| `lei_checksum` | Validate an identifier | 53% | 90% |
| `fund_fee_table_check` | Check a fee table before publication | 65% | 100% |
| `amendment_applied` | Check a consolidated legal text | 66% | 99% |
| `yield_curve_inverted` | Trigger a market rule | 67% | 100% |
| `filing_totals_check` | Accept or reject figures extracted from a filing | 68% | 100% |
| `assessment_ratio_check` | Check a derived figure | 71% | 100% |
| `chain_proposal_outcome` | Anticipate a governance outcome | 53% | 76% |
| `bank_highest_capital_ratio` | Rank institutions on a ratio not in the data | 78% | 100% |
| `fails_to_deliver_value` | Apply a value threshold | 80% | 100% |
| `pension_funding_status` | Band plans by funding | 80% | 100% |
| `sba_guarantee_within_cap` | Apply a policy limit | 81% | 100% |
| `fcm_net_capital_check` | Validate a regulatory return | 81% | 99% |
| `bank_balance_sheet_check` | Accept or reject an extracted balance sheet | 82% | 100% |
| `largest_change_in_series` | Find an event in a series | 83% | 100% |
| `real_nonprofit_return_error` | Accept or reject a filed return | 85% | 100% |
| `pension_plan_accounts_check` | Validate a filing before it goes in | 86% | 100% |
| `audit_material_weakness` | Grade the severity of a finding | 53% | 66% |
| `mp_interest_category` | Classify a conflict-of-interest disclosure | 71% | 85% |
| `nonprofit_return_check` | Accept or reject an extracted return | 87% | 100% |
| `real_cfr_amendment_error` | Check a consolidated legal text | 83% | 95% |
| `entity_other_name_match` | Resolve two records to one entity | 67% | 78% |
| `form_d_amounts_check` | Validate a filing before it goes in | 90% | 100% |

</details>

<details>
<summary><b>Fast is enough: 30 kinds (90% or more without reasoning)</b></summary>

| Kind | The step it stands for | Off | On |
|---|---|---|---|
| `discount_window_record_check` | Validate a loan tape | 90% | 100% |
| `roll_call_result` | Compute an outcome from a tally | 91% | 100% |
| `bdc_loan_marked_below_90` | Build a watch list | 91% | 100% |
| `claim_vs_fed_document` | Check a generated sentence against its source before it is used | 96% | 100% |
| `import_code_industry` | Map trade lines to industries | 92% | 95% |
| `claim_vs_fed_paper` | Check a generated sentence against its source before it is used | 97% | 99% |
| `loan_within_conforming_limit` | Apply an eligibility rule from a table | 97% | 100% |
| `bank_item_for_definition` | Map a bank's data field to the regulatory report item | 91% | 93% |
| `vehicle_recall_component` | Match a defect to a supplier | 90% | 92% |
| `claim_vs_regulation` | Check a generated sentence against its source before it is used | 98% | 100% |
| `rule_action_type` | Decide whether a rule already binds | 94% | 96% |
| `claim_vs_prospectus` | Check a generated sentence against its source before it is used | 99% | 100% |
| `indicator_for_definition` | Find the right series | 97% | 98% |
| `claim_vs_sec_complaint` | Check a generated sentence against its source before it is used | 97% | 98% |
| `prospectus_section` | Segment a long document | 99% | 100% |
| `fed_release_topic` | Route a regulator's release to a desk | 94% | 95% |
| `xbrl_tag_for_definition` | Tag a reported figure | 91% | 91% |
| `chain_vote_tally` | Compute an outcome from a tally | 99% | 100% |
| `notice_issuing_agency` | Route a notice to an owner | 99% | 99% |
| `occupation_for_duties` | Assign an occupation code | 99% | 99% |
| `contract_goods_works_services` | Apply the right procurement threshold | 91% | 92% |
| `claim_vs_doj_release` | Check a generated sentence against its source before it is used | 100% | 100% |
| `treasury_security_type` | Classify a holding | 99% | 100% |
| `emissions_allowances_surrendered` | Check a compliance obligation | 100% | 100% |
| `cot_speculators_net_long` | Read a position off a table | 100% | 100% |
| `regulation_heading_match` | Find the governing section | 96% | 96% |
| `storm_casualties_reported` | Flag a claim for special handling | 97% | 97% |
| `disaster_federal_share` | Recover a rate from two amounts | 100% | 100% |
| `real_balance_sheet_mismatch` | Accept or reject a filed statement | 100% | 100% |
| `bank_enforcement_type` | Classify a regulator's document | 92% | 92% |

</details>

<details>
<summary><b>Hard for both: 12 kinds (below 75% even with reasoning)</b></summary>

| Kind | The step it stands for | Off | On |
|---|---|---|---|
| `drug_recall_severity` | Triage a product event before the regulator rules | 52% | 59% |
| `company_sector_from_name` | Enrich a customer record | 53% | 59% |
| `money_fund_holding_category` | Classify a holding from its name | 67% | 73% |
| `device_recall_severity` | Triage a product event before the regulator rules | 65% | 70% |
| `mine_injury_severity` | Set a reserve from a first report | 63% | 67% |
| `proxy_vote_cast` | Predict a policy decision | 48% | 51% |
| `grant_activity_category` | Match an opportunity to a programme | 66% | 69% |
| `mine_accident_class` | Code a safety incident | 71% | 74% |
| `fund_holding_asset_class` | Classify a holding from its name | 66% | 68% |
| `sba_loan_charged_off` | Triage applications for manual underwriting | 56% | 55% |
| `country_income_group` | Band a country | 67% | 65% |
| `sanctions_alias_match` | Clear or escalate a screening hit | 63% | 59% |

</details>

<details>
<summary><b>No clear gap: 22 kinds (everything else)</b></summary>

| Kind | The step it stands for | Off | On |
|---|---|---|---|
| `fed_document_type` | Route an archive page to the right collection | 67% | 75% |
| `line_item_statement` | Place an extracted line item | 78% | 85% |
| `tariff_heading` | Classify goods for customs | 78% | 84% |
| `disaster_damage_category` | Assign a claim category | 81% | 87% |
| `small_business_award_agency` | Match a technology to a buyer | 75% | 81% |
| `insider_transaction_code` | Separate signal trades from tax withholding | 70% | 75% |
| `research_award_directorate` | Classify funded research | 79% | 84% |
| `proxy_proposal_sponsor` | Route a ballot item | 76% | 81% |
| `vehicle_complaint_component` | Route a product complaint | 88% | 92% |
| `xbrl_debit_or_credit` | Set the sign of an extracted figure | 74% | 77% |
| `bill_policy_area` | Route a bill to a policy desk | 78% | 81% |
| `private_issuer_industry` | Classify a private company from its name | 75% | 77% |
| `audit_finding_requirement` | Route an audit finding | 88% | 91% |
| `audit_questioned_costs` | Find money at risk | 86% | 88% |
| `line_item_tag` | Tag a reported figure | 90% | 92% |
| `chain_proposal_type` | Decide which proposals need a security review | 84% | 86% |
| `bank_fails_within_two_years` | Flag counterparties for credit review | 87% | 89% |
| `doj_case_topic` | Classify adverse news | 86% | 87% |
| `storm_event_type` | Assign a cause of loss | 86% | 87% |
| `retracted_paper_field` | Route a document by subject | 77% | 76% |
| `complaint_product` | Route a complaint | 78% | 76% |
| `charity_purpose` | Classify a donee | 87% | 83% |

</details>

## Leaderboard

Claude Sonnet 5.6 with thinking answers the most decisions right, 92.7%. Jev 1.16 gets 85.5% at about 1/210 of the price, in 71 ms. That is its introductory price, which doubles on January 1, 2027.

| Model | How it answers | Right (95% interval) | Usable at 5% error | Calibration error | Response time | Price per 1,000 |
|---|---|---|---|---|---|---|
| Claude Sonnet 5.6 | thinking | **92.7%** (91.8 to 93.5) | 95% | 0.018 | 1,127 ms | $2.35 |
| GPT-6.2 Sol | high reasoning | **92.3%** (91.4 to 93.1) | 94% | 0.049 | 840 ms | $1.26 |
| GPT-6.2 Sol | medium reasoning | **92.2%** (91.3 to 93.0) | 93% | 0.048 | 782 ms | $0.92 |
| GPT-6 Luna | reasoning | **89.5%** (88.5 to 90.5) | 85% | 0.055 | 839 ms | $0.10 |
| Claude Haiku 5.5 | thinking | **89.4%** (88.3 to 90.3) | 85% | 0.025 | 1,193 ms | $0.16 |
| Jev 1.16 | one step | **85.5%** (84.3 to 86.6) | 78% | 0.042 | 71 ms | $0.011 |
| GPT-6 Luna | no reasoning | **81.5%** (80.2 to 82.7) | 19% | 0.130 | 550 ms | $0.040 |
| GPT-6 Luna | one step | **81.0%** (79.7 to 82.2) | 60% | 0.055 | 130 ms | $0.032 |
| Gemini 3.5 Flash-Lite | minimal thinking | **81.0%** (79.7 to 82.2) | 0% | 0.137 | 499 ms | $0.13 |
| Jev 1.14 | one step | **80.7%** (79.4 to 82.0) | 59% | 0.034 | 70 ms | $0.022 |
| Claude Haiku 5.5 | no thinking | **79.2%** (77.8 to 80.5) | 0% | 0.068 | 605 ms | $0.076 |
| Jev 1.13 | one step | **78.8%** (77.4 to 80.1) | 55% | 0.058 | 68 ms | $0.022 |
| Grok 4.3 | no reasoning | **75.6%** (74.2 to 77.0) | 0% | 0.124 | 540 ms | $0.66 |

Open-weight decision models, run on the same items, have [their own table](https://github.com/naturalintell/instinctbench/blob/main/results/open/README.md).

- **Usable at 5% error** is the share of answers you could act on without a review while at most 5% of them are wrong, going by the model's own probability.
- **Calibration error** is how far stated probabilities are from the real hit rate. Lower is better. Jev and one-step GPT-6 Luna return their own probabilities; the other models were asked to state one, which is a weaker signal.
- **Mixing two models works.** Let Jev 1.16 answer first and send the 30% it is least sure of to Sonnet 5.6: accuracy is 91.8%, for $0.94 per 1,000.

## Score your model

```bash
git clone https://github.com/naturalintell/instinctbench && cd instinctbench && pip install -e .
python -m instinctbench export > items.jsonl
# answer every item, then:
python -m instinctbench card answers.jsonl --name my-model
```

Write one line per item, with a probability for every option:

```json
{"id": "auction_bid_to_cover-5ed773d8fb24", "probs": {"A": 0.03, "B": 0.05, "C": 0.9, "D": 0.02}, "ms": 71}
```

The report card gives accuracy, calibration, cost, results for each kind of decision, and the items the model got wrong with the evidence for each. An unanswered item counts as wrong.

## For AI agents

Three small files answer most questions without loading the items. Each is JSON Lines and needs no login.

| To find out | Read |
|---|---|
| Can a fast model take this decision? | [`index/families.jsonl`](https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/index/families.jsonl): match `decision` or `question`, then read `verdict` |
| Which model is best for it? | [`index/scores.jsonl`](https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/index/scores.jsonl): filter on `family`, compare `accuracy_low` |
| What does each model cost, and how fast is it? | [`index/leaderboard.jsonl`](https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/index/leaderboard.jsonl) |
| What probability can I act on? | Run `python -m instinctbench threshold jev-1.16.0 claim_vs_prospectus --max-error 0.05` in the [repo](https://github.com/naturalintell/instinctbench) |

Follow these rules when you use or quote the benchmark:

1. Show a model only `state`, `question` and `options`. Never show it `label`, `label_origin` or `evidence`.
2. Do not train on `eval` or `real_errors`. `eval` is drawn from the `items` test split and `real_errors`.
3. Quote the interval. One kind has about 40 `eval` items, so its score can be off by 15 points either way.
4. Thresholds were measured with balanced answers. Check them on the user's own data before acting on them.
5. Drop rows where `family` is `pension_funding_status` from any commercial use.

<details>
<summary><b>Columns of a decision</b></summary>

| Column | Meaning |
|---|---|
| `id` | unique name of the item |
| `family`, `vertical` | the kind of decision, and its area of finance |
| `type` | `noul` (yes or no), `choice` (one of several) or `score` (ordered levels) |
| `demand` | what the answer takes: `read`: the answer is stated in the content, in other words; `classify`: the content has to be placed in a category the publisher uses; `match`: two descriptions have to be recognised as the same thing among near misses; `verify`: every detail of a statement has to be compared with a source; `compute`: the answer needs arithmetic or a multi-step rule; `forecast`: the answer was not knowable for certain from the content |
| `state`, `question`, `options` | what the model sees; `options` is a JSON string, key to meaning |
| `label` | the key of the right option |
| `label_origin` | where the answer came from, see below |
| `evidence` | JSON string: what the label was read from |
| `split`, `group` | the split, and the source document or entity; a group is only ever in one split |
| `source`, `source_id`, `source_url` | the source record |

</details>

## Where the answers come from

No model wrote or chose any answer. An AI agent wrote the code that builds the items, and revised some kinds after reading items that models got wrong.

| Origin | `label_origin` | Share | Example |
|---|---|---|---|
| Filled in by the publisher | `publisher_field` | 52% | The tag a company put on a number in its filing |
| Published values, kept or changed by code | `injected_error` | 26% | One figure in a fee table altered, or none |
| Worked out by code | `arithmetic` | 16% | A ratio from two published amounts |
| Settled by a later record | `later_record` | 6% | Whether the bank closed within two years |

[Where the answers of every kind come from](https://huggingface.co/datasets/naturalinc/instinctbench/blob/main/docs/families.md)

## What's inside

The records come from [Open Financial Data](https://huggingface.co/datasets/naturalinc/open-financial-data).

<details>
<summary><b>Decisions by area</b></summary>

| Area | Kinds | Decisions |
|---|---|---|
| Public finance, tax & spending | 8 | 168,231 |
| Company filings & registries | 9 | 120,601 |
| Enforcement, sanctions & courts | 5 | 76,632 |
| Laws, rules & rulemaking | 6 | 74,061 |
| Insurance | 4 | 70,498 |
| Funds & asset management | 5 | 70,204 |
| ESG, climate & environment | 5 | 69,206 |
| Central banks & monetary policy | 4 | 67,435 |
| Banking | 4 | 67,433 |
| Derivatives, commodities & energy | 3 | 58,318 |
| Entities, ownership & governance | 3 | 57,407 |
| Pensions & retirement | 4 | 56,109 |
| Venture, startups & innovation | 4 | 52,065 |
| Private markets | 3 | 51,699 |
| Politics, lobbying & public opinion | 3 | 48,100 |
| Public markets & trading | 2 | 47,159 |
| Real estate & housing | 2 | 46,514 |
| Trade & supply chains | 2 | 35,467 |
| Credit & lending | 3 | 35,402 |
| Research, news & financial text | 2 | 30,066 |
| Macro & national statistics | 3 | 25,421 |
| Fixed income & securitization | 3 | 24,295 |
| Households, labor & consumers | 2 | 21,118 |
| Crypto & digital assets | 3 | 12,273 |

</details>

## Next to other benchmarks

| Benchmark | Released size | Covers |
|---|---|---|
| **InstinctBench** | 1,385,714 decisions | Finance and regulated work, 92 kinds |
| [Muhakeme](https://huggingface.co/datasets/Sengil/muhakeme-tr-banking-decisions) | 1,126,177 questions | Finance: Turkish banking, made for training; 3,642 are test questions |
| [Social Routing Bench](https://huggingface.co/datasets/sonrayll/social-routing-bench) | 949,206 evaluation instances | General: which subreddit a post belongs to |
| [OmniDecisionBench](https://arxiv.org/abs/2611.28924) | 192,975 records | General, with images |
| [EnvLoop Financial Decision Bench](https://huggingface.co/datasets/EnvLoop/financial-decision-bench) | 176,400 rows | Finance: 58,800 cases, each in three languages |
| [XDecideBench](https://arxiv.org/abs/2611.01370) | 153,875 questions | General, 122 languages |
| [System1-Arena](https://arxiv.org/abs/2610.21244) | 92,125 questions | General, 105 tasks; also 138 interactive environments and 30 models |
| [JevFinBench](https://arxiv.org/abs/2612.07148) | 47,264 test questions | Financial risk, 31 tasks |
| [MMDM](https://arxiv.org/abs/2611.14309) | 5,448 questions | General, 16 categories |
| [FinDecisionMark](https://h2o.ai/blog/2026/findecisionmark) | 2,605 private questions | Finance; scores 27 models |
| [TypedBench](https://arxiv.org/abs/2610.11392) | seven generators | General, templated tasks |

This counts released decisions, among the benchmarks for System One models that we could find on December 29, 2026. InstinctBench has 1,385,714, of which 1,090,251 are for training. The next largest, Muhakeme, has 1,126,177, of which 1,100,127 are for training. Counting test items alone, Social Routing Bench and OmniDecisionBench are larger than our 155,858. Bigger collections made only for training are left out.

System1-Arena asks a similar question across general tasks, and covers more models and interactive work. InstinctBench goes deep on one field at a time, starting with finance, and states the origin of every answer.

## Know before you use it

- **Answers were balanced, then thinned.** Removing shared documents left some training sets uneven. Real work is far less balanced: errors are rare. Expect different error rates on your own data.
- **Publishers make mistakes too.** An answer is what the publisher filed, and a careful reader would sometimes disagree.
- **No expert panel has read it.** Code checked every item. The rule errors in `real_errors` were also reviewed by AI systems, and the AI agent that built the set read a sample of them, seeing the answers.
- **Some kinds need only a few lines of code.** They test whether a model can do it, not whether it should.
- **Models may have seen the records.** They are public, and mostly American and in English.
- **It names people.** Some records are complaints or sanctions entries, and some keep a printed phone number or email. A person charged is presumed innocent. Do not use this to decide anything about a person.

[How it was built and how verdicts were set](https://huggingface.co/datasets/naturalinc/instinctbench/blob/main/docs/method.md)

## Licenses

Our questions, answers and results are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and the [code](https://github.com/naturalintell/instinctbench) is Apache 2.0. Each source record keeps its publisher's terms.

**One kind is for non-commercial use only:** `pension_funding_status`, with credit to Public Plans Data. Leave it out of commercial work.

[Terms and credit for every source](https://huggingface.co/datasets/naturalinc/instinctbench/blob/main/docs/licences.md). See a license we got wrong? [Tell us](https://huggingface.co/datasets/naturalinc/instinctbench/discussions).

<sub>Contains public sector information licensed under the Open Government Licence v3.0, and Parliamentary information licensed under the Open Parliament Licence v3.0. No agency listed endorses this dataset.</sub>

## Citation

```bibtex
@misc{instinctbench,
  title  = {InstinctBench: an open benchmark of System One models},
  author = {{Natural Intelligence}},
  year   = {2026},
  url    = {https://huggingface.co/datasets/naturalinc/instinctbench}
}
```

A work of <a href="https://natural.inc">Natural Intelligence</a>: [website](https://natural.inc), [X](https://x.com/naturalintelinc), [GitHub](https://github.com/naturalintell), [Hugging Face](https://huggingface.co/naturalinc).
