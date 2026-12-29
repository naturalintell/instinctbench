---
pretty_name: InstinctBench
language: [en]
license: other
license_name: mixed-public-sources
license_link: https://huggingface.co/datasets/naturalinc/instinctbench#licences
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

<p align="center">
<a href="https://natural.inc/instinctbench/"><img class="block dark:hidden" src="https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/assets/hero-light.png" alt="InstinctBench, by Natural Intelligence. The largest open benchmark of System One models for finance" width="100%"><img class="hidden dark:block" src="https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/assets/hero-dark.png" alt="InstinctBench, by Natural Intelligence. The largest open benchmark of System One models for finance" width="100%"></a>
</p>

<p align="center">
<a href="https://github.com/naturalintell/instinctbench"><img class="block dark:hidden mx-auto" src="https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/assets/star-light.png" alt="Star us on GitHub" width="340"><img class="hidden dark:block mx-auto" src="https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/assets/star-dark.png" alt="Star us on GitHub" width="340"></a>
</p>

<p align="center">
<b>The largest open benchmark of System One models for finance.</b><br>
1.4 million decisions of 92 kinds, from filings, rules, markets and courts,<br>
each with an answer no model wrote. Free and open source.
</p>

<p align="center">
<a href="#quick-start">Quick start</a> · <a href="#when-reasoning-pays">When reasoning pays</a> · <a href="#leaderboard">Leaderboard</a> · <a href="#score-your-model">Score your model</a> · <a href="#for-ai-agents">For AI agents</a> · <a href="https://natural.inc/instinctbench/">Explore the decisions</a>
</p>

System One models, such as TypeSafe's Jev, answer in one step with a probability. InstinctBench shows, for finance and compliance decisions, how often they are right and where reasoning helps a model.

<img class="block dark:hidden" src="https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/assets/stats-light.png" alt="1,385,714 decisions, 92 kinds of decision, 815,969 documents and entities, 24 areas of finance, 13 models scored, 0 answers written by a model" width="100%"><img class="hidden dark:block" src="https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/assets/stats-dark.png" alt="1,385,714 decisions, 92 kinds of decision, 815,969 documents and entities, 24 areas of finance, 13 models scored, 0 answers written by a model" width="100%">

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

## When reasoning pays

We asked two models, Claude Haiku 5.5 and GPT-6 Luna, the same questions with reasoning off and on. **In 28 of 92 kinds of decision, reasoning clearly helped. In 30, the fast answer was already right at least 90% of the time.**

<img class="block dark:hidden" src="https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/assets/reasoning-light.png" alt="Average accuracy with reasoning off and on. finding what the text says: 97% to 98%; choosing the publisher's category: 79% to 82%; matching near-identical names or terms: 86% to 88%; checking a statement against its source: 92% to 99%; arithmetic or a multi-step rule: 75% to 98%; predicting what happened later: 61% to 68%" width="100%"><img class="hidden dark:block" src="https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/assets/reasoning-dark.png" alt="Average accuracy with reasoning off and on. finding what the text says: 97% to 98%; choosing the publisher's category: 79% to 82%; matching near-identical names or terms: 86% to 88%; checking a statement against its source: 92% to 99%; arithmetic or a multi-step rule: 75% to 98%; predicting what happened later: 61% to 68%" width="100%">

<img class="block dark:hidden" src="https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/assets/kinds-light.png" alt="Each kind of decision by accuracy without and with reasoning. Reasoning pays: 28, Fast is enough: 30, Hard for both: 12, No clear gap: 22" width="100%"><img class="hidden dark:block" src="https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/assets/kinds-dark.png" alt="Each kind of decision by accuracy without and with reasoning. Reasoning pays: 28, Fast is enough: 30, Hard for both: 12, No clear gap: 22" width="100%">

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

Claude Sonnet 5.6 with thinking answers the most decisions right, 92.7%. Jev 1.16 gets 85.5% at about 1/210 of the price, in 71 ms. That is its introductory price, which doubles on 1 January 2027.

<img class="block dark:hidden" src="https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/assets/leaderboard-light.png" alt="Accuracy against price per 1,000 decisions. claude-sonnet-5.6 (thinking) 92.7%, $2.349; gpt-6.2-sol (reasoning, high) 92.3%, $1.259; gpt-6.2-sol (reasoning, medium) 92.2%, $0.924; gpt-6-luna (reasoning) 89.5%, $0.102; claude-haiku-5.5 (thinking) 89.4%, $0.162; jev-1.16.0 85.5%, $0.011; gpt-6-luna (no reasoning) 81.5%, $0.040; gpt-6-luna (one step) 81.0%, $0.032; gemini-3.5-flash-lite (minimal) 81.0%, $0.134; jev-1.14.0 80.7%, $0.022; claude-haiku-5.5 (no thinking) 79.2%, $0.076; jev-1.13.0 78.8%, $0.022; grok-4.3 (no reasoning) 75.6%, $0.659" width="100%"><img class="hidden dark:block" src="https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/assets/leaderboard-dark.png" alt="Accuracy against price per 1,000 decisions. claude-sonnet-5.6 (thinking) 92.7%, $2.349; gpt-6.2-sol (reasoning, high) 92.3%, $1.259; gpt-6.2-sol (reasoning, medium) 92.2%, $0.924; gpt-6-luna (reasoning) 89.5%, $0.102; claude-haiku-5.5 (thinking) 89.4%, $0.162; jev-1.16.0 85.5%, $0.011; gpt-6-luna (no reasoning) 81.5%, $0.040; gpt-6-luna (one step) 81.0%, $0.032; gemini-3.5-flash-lite (minimal) 81.0%, $0.134; jev-1.14.0 80.7%, $0.022; claude-haiku-5.5 (no thinking) 79.2%, $0.076; jev-1.13.0 78.8%, $0.022; grok-4.3 (no reasoning) 75.6%, $0.659" width="100%">

| Model | Mode | Accuracy (95% interval) | Calibration error | Safe to act on | Median ms | $ per 1,000 |
|---|---|---|---|---|---|---|
| claude-sonnet-5.6 (thinking) | slow | 92.7% (91.8 to 93.5) | 0.018 | 95% | 1127 | 2.349 |
| gpt-6.2-sol (reasoning, high) | slow | 92.3% (91.4 to 93.1) | 0.049 | 94% | 840 | 1.259 |
| gpt-6.2-sol (reasoning, medium) | slow | 92.2% (91.3 to 93.0) | 0.048 | 93% | 782 | 0.924 |
| gpt-6-luna (reasoning) | slow | 89.5% (88.5 to 90.5) | 0.055 | 85% | 839 | 0.102 |
| claude-haiku-5.5 (thinking) | slow | 89.4% (88.3 to 90.3) | 0.025 | 85% | 1193 | 0.162 |
| jev-1.16.0 | fast | 85.5% (84.3 to 86.6) | 0.042 | 78% | 71 | 0.011 |
| gpt-6-luna (no reasoning) | fast | 81.5% (80.2 to 82.7) | 0.130 | 19% | 550 | 0.040 |
| gpt-6-luna (one step) | fast | 81.0% (79.7 to 82.2) | 0.055 | 60% | 130 | 0.032 |
| gemini-3.5-flash-lite (minimal) | fast | 81.0% (79.7 to 82.2) | 0.137 | 0% | 499 | 0.134 |
| jev-1.14.0 | fast | 80.7% (79.4 to 82.0) | 0.034 | 59% | 70 | 0.022 |
| claude-haiku-5.5 (no thinking) | fast | 79.2% (77.8 to 80.5) | 0.068 | 0% | 605 | 0.076 |
| jev-1.13.0 | fast | 78.8% (77.4 to 80.1) | 0.058 | 55% | 68 | 0.022 |
| grok-4.3 (no reasoning) | fast | 75.6% (74.2 to 77.0) | 0.124 | 0% | 540 | 0.659 |

Open-weight decision models, run on the same items, have [their own table](https://github.com/naturalintell/instinctbench/blob/main/results/open/README.md).

- **Safe to act on** is the share of answers code can accept on the model's own probability while keeping errors at 5%.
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
| What probability is safe to act on? | Run `python -m instinctbench threshold jev-1.16.0 claim_vs_prospectus --max-error 0.05` in the [repo](https://github.com/naturalintell/instinctbench) |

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
| `source`, `source_id`, `source_url` | the public record |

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

<img class="block dark:hidden" src="https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/assets/contents-light.png" alt="Decisions by area of finance. public-finance 168,231; company-filings 120,601; enforcement-legal 76,632; regulation 74,061; insurance 70,498; funds 70,204; esg-climate 69,206; central-banks 67,435; banking 67,433; derivatives-commodities 58,318; entities-ownership 57,407; pensions 56,109; venture-innovation 52,065; private-markets 51,699; politics-influence 48,100; public-markets 47,159; real-estate 46,514; trade-supply-chain 35,467; credit 35,402; research-text 30,066; macro 25,421; fixed-income 24,295; households-labor 21,118; crypto 12,273" width="100%"><img class="hidden dark:block" src="https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/assets/contents-dark.png" alt="Decisions by area of finance. public-finance 168,231; company-filings 120,601; enforcement-legal 76,632; regulation 74,061; insurance 70,498; funds 70,204; esg-climate 69,206; central-banks 67,435; banking 67,433; derivatives-commodities 58,318; entities-ownership 57,407; pensions 56,109; venture-innovation 52,065; private-markets 51,699; politics-influence 48,100; public-markets 47,159; real-estate 46,514; trade-supply-chain 35,467; credit 35,402; research-text 30,066; macro 25,421; fixed-income 24,295; households-labor 21,118; crypto 12,273" width="100%">

The records come from [Open Financial Data](https://huggingface.co/datasets/naturalinc/open-financial-data).

## Next to other benchmarks

| Benchmark | Released size | Covers |
|---|---|---|
| **InstinctBench** | 1,385,714 decisions | finance and regulated work, 92 kinds |
| [Muhakeme](https://huggingface.co/datasets/Sengil/muhakeme-tr-banking-decisions) | 1,126,177 questions | finance: Turkish banking, made for training; 3,642 are test questions |
| [EnvLoop Financial Decision Bench](https://huggingface.co/datasets/EnvLoop/financial-decision-bench) | 176,400 rows | finance: 58,800 cases, each in three languages |
| [JevFinBench](https://arxiv.org/abs/2612.07148) | 47,264 test questions | financial risk, 31 tasks |
| [FinDecisionMark](https://h2o.ai/blog/2026/findecisionmark) | 2,605 private questions | finance; scores 27 models |
| [OmniDecisionBench](https://arxiv.org/abs/2611.28924) | 192,975 records | general, with images |
| [XDecideBench](https://arxiv.org/abs/2611.01370) | 153,875 questions | general, 122 languages |
| [System1-Arena](https://arxiv.org/abs/2610.21244) | 92,125 questions | general, 105 tasks; also 138 interactive environments and 30 models |
| [MMDM](https://arxiv.org/abs/2611.14309) | 5,448 questions | general, 16 categories |
| [TypedBench](https://arxiv.org/abs/2610.11392) | seven generators | general, templated tasks |

“Largest” counts released decisions, among the benchmarks for System One models in finance that we could find on 28 December 2026. Ours has 1,385,714, of which 1,090,251 are for training. The next largest, Muhakeme, has 1,126,177, of which 1,100,127 are for training. Counting test items alone it is still the largest: 155,858, against 47,264 in JevFinBench. JevFinBench also describes a training pool of 4.4 million cases, which is not part of its release.

System1-Arena asks a similar question across general tasks, and covers more models and interactive work. InstinctBench goes deep on one field: public financial and regulatory records, with the origin of every answer stated.

## Know before you use it

- **Answers were balanced, then thinned.** Removing shared documents left some training sets uneven. Real work is far less balanced: errors are rare. Expect different error rates on your own data.
- **Publishers make mistakes too.** An answer is what the publisher filed, and a careful reader would sometimes disagree.
- **No expert panel has read it.** Code checked every item. The rule errors in `real_errors` were also reviewed by AI systems, and the AI agent that built the set read a sample of them, seeing the answers.
- **Some kinds need only a few lines of code.** They test whether a model can do it, not whether it should.
- **Models may have seen the records.** They are public, and mostly American and in English.
- **It names people.** Some records are complaints or sanctions entries, and some keep a printed phone number or email. A person charged is presumed innocent. Do not use this to decide anything about a person.

[How it was built and how verdicts were set](https://huggingface.co/datasets/naturalinc/instinctbench/blob/main/docs/method.md)

## Licences

Our questions, answers and results are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and the [code](https://github.com/naturalintell/instinctbench) is Apache 2.0. Each source record keeps its publisher's terms.

**One kind is for non-commercial use only:** `pension_funding_status`, with credit to Public Plans Data. Leave it out of commercial work.

[Terms and credit for every source](https://huggingface.co/datasets/naturalinc/instinctbench/blob/main/docs/licences.md). See a licence we got wrong? [Tell us](https://huggingface.co/datasets/naturalinc/instinctbench/discussions).

<sub>Contains public sector information licensed under the Open Government Licence v3.0, and Parliamentary information licensed under the Open Parliament Licence v3.0. No agency listed endorses this dataset.</sub>

## Citation

```bibtex
@misc{instinctbench,
  title  = {InstinctBench: an open benchmark of System One models for finance},
  author = {{Natural Intelligence}},
  year   = {2026},
  url    = {https://huggingface.co/datasets/naturalinc/instinctbench}
}
```

<p align="center">Built by <a href="https://natural.inc">Natural Intelligence</a></p>
