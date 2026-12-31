---
pretty_name: InstinctBench
language: [en, fr, "no"]
license: other
license_name: mixed-public-sources
license_link: https://huggingface.co/datasets/naturalinc/instinctbench#licenses
task_categories: [text-classification, zero-shot-classification, question-answering]
tags: [finance, regulation, accounting, agriculture-food, construction-real-estate, cybersecurity, education, energy-environment, healthcare, hr-labor, insurance, legal, manufacturing, media-telecom, office-support, pharma-devices, public-administration, retail-wholesale, science-research, software, transport-logistics, benchmark, calibration, system-one, decision-models, jev, llm-evaluation, compliance, system-1, system-2]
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
- config_name: finance
  data_files:
  - {split: train, path: items/train/part-0.parquet}
  - {split: validation, path: items/validation/part-0.parquet}
  - {split: test, path: items/test/part-0.parquet}
- config_name: accounting
  data_files:
  - {split: train, path: items/train/accounting.parquet}
  - {split: validation, path: items/validation/accounting.parquet}
  - {split: test, path: items/test/accounting.parquet}
- config_name: agriculture-food
  data_files:
  - {split: train, path: items/train/agriculture-food.parquet}
  - {split: validation, path: items/validation/agriculture-food.parquet}
  - {split: test, path: items/test/agriculture-food.parquet}
- config_name: construction-real-estate
  data_files:
  - {split: train, path: items/train/construction-real-estate.parquet}
  - {split: validation, path: items/validation/construction-real-estate.parquet}
  - {split: test, path: items/test/construction-real-estate.parquet}
- config_name: cybersecurity
  data_files:
  - {split: train, path: items/train/cybersecurity.parquet}
  - {split: validation, path: items/validation/cybersecurity.parquet}
  - {split: test, path: items/test/cybersecurity.parquet}
- config_name: education
  data_files:
  - {split: train, path: items/train/education.parquet}
  - {split: validation, path: items/validation/education.parquet}
  - {split: test, path: items/test/education.parquet}
- config_name: energy-environment
  data_files:
  - {split: train, path: items/train/energy-environment.parquet}
  - {split: validation, path: items/validation/energy-environment.parquet}
  - {split: test, path: items/test/energy-environment.parquet}
- config_name: healthcare
  data_files:
  - {split: train, path: items/train/healthcare.parquet}
  - {split: validation, path: items/validation/healthcare.parquet}
  - {split: test, path: items/test/healthcare.parquet}
- config_name: hr-labor
  data_files:
  - {split: train, path: items/train/hr-labor.parquet}
  - {split: validation, path: items/validation/hr-labor.parquet}
  - {split: test, path: items/test/hr-labor.parquet}
- config_name: insurance
  data_files:
  - {split: train, path: items/train/insurance.parquet}
  - {split: validation, path: items/validation/insurance.parquet}
  - {split: test, path: items/test/insurance.parquet}
- config_name: legal
  data_files:
  - {split: train, path: items/train/legal.parquet}
  - {split: validation, path: items/validation/legal.parquet}
  - {split: test, path: items/test/legal.parquet}
- config_name: manufacturing
  data_files:
  - {split: train, path: items/train/manufacturing.parquet}
  - {split: validation, path: items/validation/manufacturing.parquet}
  - {split: test, path: items/test/manufacturing.parquet}
- config_name: media-telecom
  data_files:
  - {split: train, path: items/train/media-telecom.parquet}
  - {split: validation, path: items/validation/media-telecom.parquet}
  - {split: test, path: items/test/media-telecom.parquet}
- config_name: office-support
  data_files:
  - {split: train, path: items/train/office-support.parquet}
  - {split: validation, path: items/validation/office-support.parquet}
  - {split: test, path: items/test/office-support.parquet}
- config_name: pharma-devices
  data_files:
  - {split: train, path: items/train/pharma-devices.parquet}
  - {split: validation, path: items/validation/pharma-devices.parquet}
  - {split: test, path: items/test/pharma-devices.parquet}
- config_name: public-administration
  data_files:
  - {split: train, path: items/train/public-administration.parquet}
  - {split: validation, path: items/validation/public-administration.parquet}
  - {split: test, path: items/test/public-administration.parquet}
- config_name: retail-wholesale
  data_files:
  - {split: train, path: items/train/retail-wholesale.parquet}
  - {split: validation, path: items/validation/retail-wholesale.parquet}
  - {split: test, path: items/test/retail-wholesale.parquet}
- config_name: science-research
  data_files:
  - {split: train, path: items/train/science-research.parquet}
  - {split: validation, path: items/validation/science-research.parquet}
  - {split: test, path: items/test/science-research.parquet}
- config_name: software
  data_files:
  - {split: train, path: items/train/software.parquet}
  - {split: validation, path: items/validation/software.parquet}
  - {split: test, path: items/test/software.parquet}
- config_name: transport-logistics
  data_files:
  - {split: train, path: items/train/transport-logistics.parquet}
  - {split: validation, path: items/validation/transport-logistics.parquet}
  - {split: test, path: items/test/transport-logistics.parquet}
---

<h1 align="center">InstinctBench</h1>

<p align="center">
<a href="https://natural.inc"><img class="block dark:hidden mx-auto" src="https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/assets/maker-light.png" alt="A work of Natural Intelligence" width="260"><img class="hidden dark:block mx-auto" src="https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/assets/maker-dark.png" alt="A work of Natural Intelligence" width="260"></a>
</p>

<p align="center">
<b>The broadest open benchmark of System One models for professional work</b>
</p>

<p align="center">
System One models answer in one step, without reasoning first.<br>
<b>Jev 1.16 is the best of them: 78.2% right, and first in 17 of 20 sectors.</b>
</p>

<p align="center">
<a href="https://natural.inc/instinctbench/">Website</a> · <a href="https://natural.inc/instinctbench/leaderboard/">Leaderboard</a> · <a href="https://natural.inc/instinctbench/decisions/">Decisions</a> · <a href="https://github.com/naturalintell/instinctbench">GitHub</a> · <a href="#score-your-model">Score your model</a>
</p>

<p align="center">
<a href="https://github.com/naturalintell/instinctbench"><img alt="GitHub stars" src="https://img.shields.io/github/stars/naturalintell/instinctbench?style=flat&label=stars&logo=github&labelColor=0b0c1a&color=3a2bff" style="display:inline;margin:0 2px"></a>
<a href="https://github.com/naturalintell/instinctbench/releases"><img alt="Latest release" src="https://img.shields.io/github/v/release/naturalintell/instinctbench?label=release&labelColor=0b0c1a&color=3a2bff" style="display:inline;margin:0 2px"></a>
<a href="https://github.com/naturalintell/instinctbench/blob/main/LICENSE"><img alt="Code: Apache 2.0" src="https://img.shields.io/badge/code-Apache%202.0-3a2bff?labelColor=0b0c1a" style="display:inline;margin:0 2px"></a>
<a href="#licenses"><img alt="Data: CC BY 4.0" src="https://img.shields.io/badge/data-CC%20BY%204.0-3a2bff?labelColor=0b0c1a" style="display:inline;margin:0 2px"></a>
</p>

<p align="center">
<a href="https://natural.inc/instinctbench/leaderboard/"><img src="https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/assets/banner.png" alt="System One ranking. 1: Jev 1.16, one step, 78.2% right. 2: Nemotron 3.5 Decision 8B, open weights, 75.1% right. 3: GPT-6 Luna, no reasoning, 73.5% right. 4: Jev 1.14, one step, 72.6% right. 5: Gemini 3.5 Flash-Lite, minimal thinking, 72.5% right. 6: d3-flash, open weights, 72.0% right. 7: Jev 1.13, one step, 71.8% right. 8: GPT-6 Luna, one step, 71.3% right. 9: Claude Haiku 5.5, no thinking, 70.1% right. 10: Grok 4.3, no reasoning, 66.9% right. 11: Kev 4B, open weights, 63.7% right. 12: Laya, open weights, 43.4% right." width="880"></a>
</p>

19,783 test items, 495 kinds of decision and 20 sectors, from finance, law and healthcare to software, construction and logistics. Every model answers the same items. Jev 1.16 is shown at its introductory price, which doubles on January 1, 2027.

<details>
<summary><b>The ranking as a table, with intervals and calibration</b></summary>

| Model | How it answers | Right (95% interval) | Usable at 5% error | Calibration error | Response time | Price per 1,000 |
|---|---|---|---|---|---|---|
| Jev 1.16 | one step | **78.2%** (77.6 to 78.8) | 56% | 0.053 | 73 ms | $0.012 |
| Nemotron 3.5 Decision 8B | open weights | **75.1%** (74.5 to 75.7) | 48% | 0.121 | - | - |
| GPT-6 Luna | no reasoning | **73.5%** (72.9 to 74.1) | 0% | 0.184 | 573 ms | $0.044 |
| Jev 1.14 | one step | **72.6%** (72.0 to 73.2) | 39% | 0.049 | 71 ms | $0.024 |
| Gemini 3.5 Flash-Lite | minimal thinking | **72.5%** (71.8 to 73.1) | 0% | 0.191 | 524 ms | $0.14 |
| d3-flash | open weights | **72.0%** (71.4 to 72.6) | 36% | 0.059 | - | - |
| Jev 1.13 | one step | **71.8%** (71.2 to 72.5) | 34% | 0.064 | 65 ms | $0.024 |
| GPT-6 Luna | one step | **71.3%** (70.7 to 71.9) | 31% | 0.071 | 127 ms | $0.035 |
| Claude Haiku 5.5 | no thinking | **70.1%** (69.5 to 70.8) | 0% | 0.113 | 592 ms | $0.080 |
| Grok 4.3 | no reasoning | **66.9%** (66.2 to 67.5) | 0% | 0.166 | 545 ms | $0.70 |
| Kev 4B | open weights | **63.7%** (63.0 to 64.4) | 13% | 0.021 | - | - |
| Laya | open weights | **43.4%** (42.7 to 44.1) | 0% | 0.201 | - | - |

- **Usable at 5% error** is the share of answers you could act on without a review while at most 5% of them are wrong, going by the model's own probability. At 0%, no cutoff gets there.
- **Calibration error** is how far stated probabilities are from the real hit rate. Lower is better.
- **Two kinds of model are here.** Jev, one-step GPT-6 Luna and the models with open weights are decision models: they are built to answer this way and return their own probabilities. The others are general models with reasoning off or at its lowest setting, asked to state a probability, which is a weaker signal.
- **Open weights** marks models that we ran ourselves on a laptop. They have no price, and their response times cannot be compared. [Every answer, and how to run them](https://github.com/naturalintell/instinctbench/tree/main/results/open).

</details>

<details>
<summary><b>Models that reason first, for reference</b></summary>

| Model | How it answers | Right (95% interval) | Usable at 5% error | Calibration error | Response time | Price per 1,000 |
|---|---|---|---|---|---|---|
| Claude Sonnet 5.6 | thinking | **89.1%** (88.6 to 89.5) | 85% | 0.025 | 1,286 ms | $2.75 |
| GPT-6.2 Sol | high reasoning | **88.6%** (88.1 to 89.0) | 84% | 0.056 | 1,050 ms | $1.59 |
| GPT-6.2 Sol | medium reasoning | **88.3%** (87.9 to 88.8) | 83% | 0.057 | 925 ms | $1.05 |
| GPT-6 Luna | reasoning | **84.8%** (84.3 to 85.3) | 70% | 0.073 | 1,045 ms | $0.14 |
| Claude Haiku 5.5 | thinking | **84.6%** (84.1 to 85.1) | 71% | 0.018 | 1,334 ms | $0.19 |

Claude Sonnet 5.6, thinking is 11 points ahead of Jev 1.16, at 230 times the price and 18 times the response time.

</details>

## Jev 1.16 leads in 17 of 20 sectors

It does best in finance (86% right) and worst in healthcare (68%). Its lead over the next model is beyond chance in 9 of them. In the other 3, Nemotron 3.5 Decision 8B is ahead, by 0.9 points or less, which is within chance.

<p align="center">
<a href="https://natural.inc/instinctbench/#sectors"><img src="https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/assets/sectors.png" alt="Share right for each System One model in each of 20 sectors. Jev 1.16 leads in 17 of 20 sectors. Its share in each: finance 86%, cybersecurity 82%, customer service & office support 82%, insurance 82%, media, advertising & telecom 81%, science & research 80%, manufacturing & product safety 80%, software engineering 79%, medicines & medical devices 78%, transport, customs & logistics 78%, accounting, audit & tax 78%, hiring, workplace & labor 77%, agriculture, food & restaurants 76%, retail, wholesale & e-commerce 75%, education 72%, construction, engineering & real estate 71%, government & public services 71%, legal services & courts 70%, energy, utilities, mining & environment 70%, healthcare 68%. Nemotron 3.5 Decision 8B is ahead in retail, wholesale & e-commerce, with 75.0% to 74.9%. Nemotron 3.5 Decision 8B is ahead in healthcare, with 68.5% to 68.1%. Nemotron 3.5 Decision 8B is ahead in medicines & medical devices, with 79.1% to 78.2%." width="880"></a>
</p>

## Quick start

```python
from datasets import load_dataset

test = load_dataset("naturalinc/instinctbench", "eval", split="test")
print(test[0]["state"], test[0]["question"], test[0]["options"], test[0]["label"])
```

| Config | Rows | What it is for |
|---|---|---|
| `eval` | 19,783 | Scoring a model. Every leaderboard model answers these. |
| `items` (default) | 6,012,613 | Training and larger tests: `train` 4,762,298, `validation` 599,348, `test` 650,967 |
| `real_errors` | 56,019 | Testing on published records that do not add up or misstate a rule |
| `families` | 495 | One row per kind of decision: what it is, how hard it is, where its answers come from |
| `leaderboard`, `scores` | 17, 8,415 | Results by model, and by model and kind of decision |

Every sector is also a config of its own: `load_dataset("naturalinc/instinctbench", "transport-logistics")`.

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

We asked two models, Claude Haiku 5.5 and GPT-6 Luna, the same questions with reasoning off and on. **In 172 of 495 kinds of decision, reasoning clearly helped. In 111, the fast answer was already right at least 90% of the time.**

<p align="center">
<img src="https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/assets/reasoning.png" alt="Average accuracy with reasoning off and on. Reading a text: 94% to 97%; Sorting: 74% to 79%; Matching names: 87% to 90%; Checking a source: 84% to 96%; Arithmetic: 63% to 98%; Predicting: 54% to 59%" width="620">
</p>

Open a group to see its decisions. The two figures are accuracy with reasoning off and on.

<details>
<summary><b>Reasoning pays: 172 kinds (accuracy rises 10 points or more)</b></summary>

| Kind | The step it stands for | Off | On |
|---|---|---|---|
| `transfer_stay_payment` | Price a hospital stay that ended in a transfer | 25% | 100% |
| `guideline_range` | Check the range in a presentence report | 25% | 100% |
| `federal_withholding` | Compute the tax withheld in a payroll run | 26% | 99% |
| `aid_return_on_withdrawal` | Work out the refund of federal aid when a student leaves mid-term | 28% | 100% |
| `mine_penalty_amount` | Check a proposed mine safety penalty before paying or contesting it | 27% | 99% |
| `work_guarantee_owed` | Settle a seasonal worker's contract at its end | 29% | 100% |
| `premium_rebate_owed` | Check a premium rebate filing | 29% | 100% |
| `carrier_maintenance_measure` | Check a carrier's safety score before giving it freight | 31% | 100% |
| `electricity_bill_amount` | Check a customer's electricity bill | 32% | 98% |
| `flight_times_wrong_entry` | Clear a flight record before crew pay and delay codes are settled | 32% | 97% |
| `depreciation_deduction` | Compute yearly tax depreciation for the asset register | 35% | 100% |
| `promotion_pay_rate` | Set pay on a promotion | 35% | 99% |
| `appeal_deadline` | Docket the deadline for an appeal | 37% | 100% |
| `snap_benefit_amount` | Work out a household's food benefit from verified income and costs | 37% | 100% |
| `per_diem_total` | Check a travel claim against the per diem rates | 38% | 100% |
| `income_tax_on_wages` | Check the tax line of a simple return | 38% | 100% |
| `driver_hours_limit` | Check a driver's log before the next dispatch | 35% | 97% |
| `household_premium` | Quote a family health premium | 40% | 100% |
| `engine_audit_decision` | Apply a sequential sampling plan during a production audit | 37% | 97% |
| `trademark_maintenance_window` | Docket the upkeep of a registration | 36% | 93% |
| `real_benefit_payment_error` | Find benefit payments that were wrong | 43% | 99% |
| `type_a_program_count` | Pick the programs that a single audit must test | 44% | 99% |
| `comp_weekly_benefit` | Set or check the weekly payment on a lost-time claim | 44% | 100% |
| `pupil_mistake` | Find the misunderstanding behind a pupil's wrong answers before teaching it again | 44% | 98% |
| `spreadsheet_formula_result` | Check a formula in a sheet | 46% | 100% |
| `real_retail_barcode_check_digit` | Reject a mistyped barcode before it enters the product file | 41% | 93% |
| `meeting_local_time` | Put a meeting into a calendar in another time zone | 48% | 99% |
| `route_origin_validity` | Accept, drop or down-rank a route by its RPKI state. | 48% | 99% |
| `cron_next_run` | Check a schedule before it goes live | 49% | 100% |
| `change_inside_window` | Approve the time of a change | 46% | 97% |
| `fridge_energy_limit_check` | Check the figures on an energy label before release | 49% | 100% |
| `real_ad_running_total` | Check a spending report before it is accepted. | 50% | 100% |
| `coursework_reaches_pass` | Decide who has passed the coursework, and whose record is incomplete | 50% | 100% |
| `greenhouse_reporting_first_exit` | Tell a facility from when it no longer has to file a greenhouse gas report | 51% | 100% |
| `nursing_hours_standard` | Flag a nursing home that is short of staff | 51% | 100% |
| `sql_query_result` | Check a query before trusting its number | 51% | 100% |
| `import_duty_due` | Check a customs entry before it is filed | 52% | 99% |
| `mixture_skin_hazard` | Classify a chemical product from its recipe sheet | 51% | 97% |
| `return_request_decision` | Accept, cut or refuse a return | 54% | 100% |
| `real_recall_device_identifier` | Accept or query a device identifier in a recall notice | 53% | 99% |
| `cattle_average_price_check` | Check the average price in a cattle market report before a formula contract settles on it | 54% | 100% |
| `customs_entry_missing_fact` | Send an incomplete customs entry back, or charge it | 52% | 98% |
| `payroll_tax_check` | Check employee payroll taxes before a pay run | 54% | 99% |
| `auction_bid_to_cover` | Compute a figure the record leaves out | 56% | 100% |
| `kitchen_score_check` | Check the score on an inspection sheet before it is published | 55% | 99% |
| `member_cost_share` | Tell a member, or a claims system, what the member owes | 57% | 99% |
| `drug_protection_in_force` | Check when a generic medicine could be launched | 57% | 100% |
| `cheapest_shop_for_quantity` | Choose where to buy a given quantity when shops run multi-buy offers | 56% | 98% |
| `filing_which_figure_is_wrong` | Send the right cell back for re-keying | 58% | 99% |
| `cot_open_interest_check` | Validate a market data load | 58% | 100% |
| `next_hop_for_address` | Trace where traffic for an address goes before changing a route. | 57% | 99% |
| `short_interest_percent_check` | Check a derived figure | 58% | 99% |
| `real_filing_error_term` | Pick the figure to check against the filing | 27% | 67% |
| `cvss_score_matches_vector` | Check a severity score before it drives a deadline | 51% | 91% |
| `organic_residue_limit` | Hold or release a lot offered as organic after a residue test | 60% | 100% |
| `pay_falls_below_minimum` | Plan pay rises around the minimum wage | 53% | 93% |
| `control_chart_signal` | Stop a line when a process goes out of control | 58% | 98% |
| `payment_application` | Apply a payment to the invoices it covers | 61% | 100% |
| `retail_barcode_check_digit` | Reject a mistyped barcode before it enters the product file | 52% | 92% |
| `was_price_allowed` | Clear a price reduction claim before it is advertised | 61% | 100% |
| `invoice_line_check` | Check the arithmetic of a supplier invoice | 56% | 95% |
| `real_pay_gap_contradiction` | Check a pay gap report before it is published | 59% | 98% |
| `call_time_allowed` | Hold or place a sales call. | 58% | 97% |
| `pack_total_active_ingredient` | Work out the quantity of a controlled or costly substance in a shipment | 62% | 99% |
| `prevailing_wage_level` | Check an offer against a wage floor | 63% | 100% |
| `lei_checksum` | Validate an identifier | 53% | 90% |
| `split_purchase` | Review purchasing card activity for split purchases | 60% | 97% |
| `political_ad_report_on_time` | Check the deadline before an advert goes out, or after it did. | 63% | 100% |
| `energy_report_adds_up` | Accept or send back a building's yearly energy report | 63% | 100% |
| `real_percent_error` | Check the figures of a paper before it is printed | 62% | 98% |
| `snap_budget_correct` | Check a caseworker's budget before the benefit is issued | 63% | 100% |
| `planned_retirement_kept` | Decide whether to count on a plant that is planned to close | 36% | 71% |
| `fund_fee_table_check` | Check a fee table before publication | 65% | 100% |
| `flood_building_payment` | Work out or check the payment on an adjusted claim | 65% | 100% |
| `record_disposal_due` | Destroy, transfer or keep a file | 65% | 100% |
| `amendment_applied` | Check a consolidated legal text | 66% | 99% |
| `yield_curve_inverted` | Trigger a market rule | 67% | 100% |
| `real_barcode_error` | Find wrong barcodes in a published register | 62% | 95% |
| `dangerous_goods_segregation` | Load a truck with mixed dangerous goods | 63% | 95% |
| `filing_totals_check` | Accept or reject figures extracted from a filing | 68% | 100% |
| `p_value_for_statistic` | Check a reported p-value against its test statistic | 69% | 100% |
| `irish_planning_appeal` | Advise whether an appeal is worth its cost and delay | 41% | 72% |
| `assessment_ratio_check` | Check a derived figure | 71% | 100% |
| `percent_total_missing` | Check the figures of a paper before it is printed | 68% | 97% |
| `mine_penalty_after_contest` | Decide whether a mine safety penalty is worth contesting | 11% | 40% |
| `enrolment_table_adds_up` | Accept or return an enrolment return before it is filed | 73% | 100% |
| `retention_period` | Set how long a kind of record is kept | 21% | 47% |
| `recall_refund_or_fix` | Choose the remedy of a recall | 57% | 82% |
| `spec_dual_units_check` | Check a specification before it is issued: a wrong conversion ends up in the building | 75% | 99% |
| `funding_request_adds_up` | Check a funding request before it is filed. | 75% | 100% |
| `patent_claim_reference` | Check the formalities of a claim set before filing | 71% | 95% |
| `real_spec_unit_mismatch` | Find conversion errors in a published specification | 75% | 99% |
| `incident_report_on_time` | Check that an incident report met its deadline | 76% | 100% |
| `firewall_lets_through` | Find out why a connection fails | 75% | 99% |
| `rental_building_audit_tier` | Schedule the next inspection of an apartment building | 74% | 98% |
| `air_quality_category` | Turn monitor readings into the public air quality category | 76% | 100% |
| `real_meeting_weekday` | Catch a wrong date before people travel | 76% | 100% |
| `real_net_contents_mismatch` | Check the net quantity on a label before it goes to print | 76% | 100% |
| `chain_proposal_outcome` | Anticipate a governance outcome | 53% | 76% |
| `real_ballot_total_wrong` | Check a tally of ballots before it is certified | 76% | 100% |
| `real_travel_claim_total` | Accept or return an expense claim | 77% | 100% |
| `alternate_airport_needed` | File an instrument flight plan | 76% | 99% |
| `real_qualification_credit_mismatch` | Query a register entry before a course is funded on it | 77% | 100% |
| `bank_highest_capital_ratio` | Rank institutions on a ratio not in the data | 78% | 100% |
| `discharge_reportable_noncompliance` | Decide which permit holders go on the quarterly noncompliance report | 78% | 100% |
| `factory_output_next_month` | Plan staff and materials for the next month | 51% | 73% |
| `complaint_raises_standard` | Send a complaint to the right part of the code. | 53% | 75% |
| `real_specimen_coordinate_error` | Repair specimen coordinates before a map or a model uses them | 78% | 100% |
| `change_is_on_branch` | Tell whether a fix is in the release branch | 78% | 100% |
| `workflow_starts` | Predict which checks a push will start | 79% | 100% |
| `grain_contract_spec` | Accept, reject or query a grain shipment against the contract | 79% | 100% |
| `readmission_measures_counted` | Check a hospital's readmission penalty | 80% | 100% |
| `real_p_value_too_small` | Find p-values in a manuscript that do not fit the statistics | 78% | 98% |
| `fails_to_deliver_value` | Apply a value threshold | 80% | 100% |
| `pension_funding_status` | Band plans by funding | 80% | 100% |
| `standard_for_title` | Cite the right standard in a specification, or check that a cited one fits | 73% | 92% |
| `sba_guarantee_within_cap` | Apply a policy limit | 81% | 100% |
| `job_training_level` | Check whether a job is at the skill level that a work permit or pay band asks for | 66% | 85% |
| `real_type_a_threshold` | Check the program threshold in a single audit before it is filed | 81% | 100% |
| `fcm_net_capital_check` | Validate a regulatory return | 81% | 99% |
| `hazard_label_check` | Check a chemical label against the classification before printing | 81% | 99% |
| `access_request_outcome` | Tell a requester what to expect, and plan the review of a request | 39% | 57% |
| `bank_balance_sheet_check` | Accept or reject an extracted balance sheet | 82% | 100% |
| `veterans_appeal_granted` | Advise a veteran on an appeal | 53% | 71% |
| `function_was_altered` | Review a generated or edited function | 73% | 91% |
| `residue_presumptive_violation` | Pick out laboratory results that need a call to the regulator | 58% | 75% |
| `largest_change_in_series` | Find an event in a series | 83% | 100% |
| `real_impossible_caller_id` | Block calls that show a number nobody can own. | 83% | 100% |
| `issue_priority` | Decide what to work on first | 30% | 47% |
| `tests_catch_the_bug` | Tell whether the tests are good enough to rely on | 83% | 100% |
| `file_survives_commands` | Decide whether a command is safe to run | 83% | 100% |
| `issue_outcome` | Decide which reports to look into first | 31% | 47% |
| `sql_queries_agree` | Accept a rewritten query | 84% | 100% |
| `exempt_return_form` | Decide which return a client must file | 82% | 98% |
| `real_nonprofit_return_error` | Accept or reject a filed return | 85% | 100% |
| `principal_diagnosis_edit` | Catch a claim that will be returned for its first diagnosis | 68% | 83% |
| `paediatric_study_waived` | Decide whether to ask for a waiver or to plan paediatric studies | 58% | 73% |
| `federal_job_grade` | Set the grade of a position | 64% | 79% |
| `migration_before_or_after_deploy` | Order the steps of a deploy | 69% | 84% |
| `pension_plan_accounts_check` | Validate a filing before it goes in | 86% | 100% |
| `vendor_severity_rating` | Plan updates by the vendor's own rating | 45% | 60% |
| `flood_claim_dates_conflict` | Stop a claim record with impossible dates before it is paid | 85% | 100% |
| `audit_material_weakness` | Grade the severity of a finding | 53% | 66% |
| `mp_interest_category` | Classify a conflict-of-interest disclosure | 71% | 85% |
| `nonprofit_return_check` | Accept or reject an extracted return | 87% | 100% |
| `dam_hazard_class` | Screen dams for the class that sets design, inspection and emergency plan duties | 44% | 57% |
| `broadband_funding_outcome` | Check which funding requests need more evidence before they are filed. | 51% | 64% |
| `renewable_project_decision` | Judge how likely a wind, solar or battery project is to get permission | 48% | 60% |
| `civil_judgment_winner` | Value a claim before trial | 50% | 63% |
| `exception_to_raise` | Choose the error a caller can handle | 69% | 82% |
| `capital_or_operating` | Decide whether a purchase is capitalised or expensed | 75% | 87% |
| `bridge_summary_checks` | Check the summary of a bridge inspection before it is filed, and notice when the record is incomplete | 88% | 100% |
| `capacity_use_check` | Check the ratios in a production report | 88% | 100% |
| `access_request_institution` | Send a request for records to the institution that holds them | 55% | 68% |
| `version_installed` | Predict what a dependency update pulls in | 88% | 100% |
| `effect_size_from_scores` | Read how large a tested programme's effect was before buying it | 88% | 100% |
| `citation_class` | Rank an inspection finding by how serious it is | 55% | 67% |
| `meeting_invite_check` | Check a calendar entry against the notice | 87% | 99% |
| `device_risk_class` | Set the risk class of a device before choosing the route to market | 60% | 72% |
| `real_cfr_amendment_error` | Check a consolidated legal text | 83% | 95% |
| `new_drug_application_type` | Predict the review class of a planned application | 80% | 91% |
| `readmission_penalty_next_year` | Plan a hospital's revenue for next year | 42% | 54% |
| `entity_other_name_match` | Resolve two records to one entity | 67% | 78% |
| `generator_technology` | Fill in or check the technology field of a generator record | 41% | 52% |
| `real_bug_still_in_code` | Tell whether a fix is in the version a customer runs | 71% | 81% |
| `form_d_amounts_check` | Validate a filing before it goes in | 90% | 100% |
| `procedure_code_from_table` | Build a procedure code from the operation performed | 88% | 98% |
| `flood_building_rating_era` | Put a building into the right rating group | 90% | 100% |
| `tariff_ruling_chapter` | Route goods to the right part of the tariff before entry | 70% | 81% |
| `grain_lot_grade` | Grade a lot of grain from its inspection factors | 90% | 100% |
| `curriculum_aim_year` | Place a learning aim or a teaching resource in the right school year | 37% | 47% |
| `api_error_status` | Return the right status, and decide whether to try again | 81% | 91% |

</details>

<details>
<summary><b>Fast is enough: 111 kinds (90% or more without reasoning)</b></summary>

| Kind | The step it stands for | Off | On |
|---|---|---|---|
| `discount_window_record_check` | Validate a loan tape | 90% | 100% |
| `program_output` | Predict what a piece of code does before running it | 90% | 99% |
| `roll_call_result` | Compute an outcome from a tally | 91% | 100% |
| `union_election_tally` | Read an election tally and see whether a hearing on challenges is needed | 91% | 100% |
| `bdc_loan_marked_below_90` | Build a watch list | 91% | 100% |
| `real_low_risk_claim` | Check a grantee's claim to low-risk status | 91% | 100% |
| `standard_drug_name_match` | Map a product to the standard drug list before ordering or billing | 92% | 99% |
| `spec_cited_standard_listed` | Check the references of a specification before it is issued | 92% | 99% |
| `po_invoice_mismatch` | Match an invoice to its purchase order before paying it | 94% | 100% |
| `diagnosis_age_conflict` | Catch a wrong age or a wrong diagnosis on a claim | 90% | 96% |
| `real_hospital_report_error` | Accept or reject a filed cost report | 92% | 98% |
| `contract_silent_change` | Compare a returned draft with the agreed text | 94% | 100% |
| `billing_code_description` | Match a billed item to the right procedure code | 94% | 99% |
| `listing_answers_question` | Answer a customer's question from the listing, or say that it is not stated | 93% | 98% |
| `diagnosis_codes_together` | Check two codes against the notes before a claim goes out | 94% | 99% |
| `organisation_name_match` | Link an affiliation to an organisation identifier | 92% | 96% |
| `claim_vs_fed_document` | Check a generated sentence against its source before it is used | 96% | 100% |
| `real_water_violation_value` | Send a violation record back to the state before it is published | 96% | 100% |
| `diagnosis_code_lookup` | Turn a documented diagnosis into a code | 91% | 95% |
| `rule_code_title` | Place a new rule in the right title of the code | 93% | 97% |
| `main_mesh_heading` | Index an article with the right subject heading | 91% | 95% |
| `control_behind_test` | File audit evidence under the right control | 93% | 97% |
| `statement_in_news_story` | Check a claim in a summary against the story before it runs. | 93% | 97% |
| `command_for_task` | Pick the command to run | 94% | 97% |
| `team_that_must_review` | Ask the right people for a review | 93% | 97% |
| `import_code_industry` | Map trade lines to industries | 92% | 95% |
| `audit_finding_fix` | Attach the right remediation to an audit finding | 93% | 96% |
| `breach_type` | Classify an incident for a breach notice | 92% | 95% |
| `system_past_support` | Find the systems that no longer get security updates | 97% | 100% |
| `vehicle_movement_before_crash` | Record what each driver was doing when liability is assessed | 93% | 96% |
| `crash_form_check` | Check a claim form against the driver's or the police description | 92% | 95% |
| `diff_matches_message` | Check a commit before approving it | 91% | 94% |
| `claim_vs_sec_complaint` | Check a generated sentence against its source before it is used | 96% | 99% |
| `claim_vs_fed_paper` | Check a generated sentence against its source before it is used | 97% | 99% |
| `loan_within_conforming_limit` | Apply an eligibility rule from a table | 97% | 100% |
| `case_citation_check` | Cite-check a brief | 97% | 100% |
| `immigration_petition_type` | Sort an immigration case by the kind of petition | 92% | 95% |
| `installed_version_affected` | Decide whether a dependency has to be updated | 98% | 100% |
| `attack_technique_of_act` | Tag observed attacker behavior with its technique | 92% | 94% |
| `policy_wording_meaning` | Check a summary of cover against the policy wording | 97% | 100% |
| `recall_covers_vehicle` | Decide whether to stop the sale of a vehicle on the lot | 98% | 100% |
| `bank_item_for_definition` | Map a bank's data field to the regulatory report item | 91% | 93% |
| `vehicle_recall_component` | Match a defect to a supplier | 90% | 92% |
| `setting_passes_audit` | Mark a configuration check as passed or failed | 98% | 100% |
| `citation_statement_check` | Check a sentence of an inspection report against the findings | 97% | 99% |
| `contract_entry_matches_notice` | Check a contract entry against the published notice before it is registered | 98% | 100% |
| `issue_component` | File an issue under the right part of the product | 92% | 94% |
| `claim_vs_regulation` | Check a generated sentence against its source before it is used | 98% | 100% |
| `rule_action_type` | Decide whether a rule already binds | 94% | 96% |
| `trademark_class` | Classify the goods and services in a trademark application | 93% | 95% |
| `drug_label_section` | Put a statement in the right section of a label | 91% | 92% |
| `delivery_matches_order` | Book in a delivery, or stop it at the goods-in desk | 98% | 100% |
| `shipping_paper_matches_table` | Accept or refuse a dangerous goods consignment at the counter | 98% | 100% |
| `claim_vs_prospectus` | Check a generated sentence against its source before it is used | 99% | 100% |
| `indicator_for_definition` | Find the right series | 97% | 98% |
| `inventory_entry_matches_flaw` | Check a vulnerability tracker entry against the original notice | 96% | 97% |
| `plan_benefit_statement` | Check what a member is told about cover before it is sent | 98% | 99% |
| `patent_claim_parent` | Proofread claim dependencies before filing | 94% | 96% |
| `recall_unit_check` | Tell a customer whether their unit can belong to a recall | 99% | 100% |
| `support_reply_match` | Pick the stored reply that answers a request | 92% | 94% |
| `aviation_probable_cause` | Draw the cause of an occurrence from the facts on file | 95% | 96% |
| `prospectus_section` | Segment a long document | 99% | 100% |
| `typed_record_check` | Check a typed record against its source | 99% | 100% |
| `claim_vs_medicines_alert` | Check a safety message to customers against the regulator's alert | 99% | 100% |
| `command_does_what_is_asked` | Approve or stop a command that an agent wants to run | 91% | 92% |
| `api_operation_for_task` | Pick the tool or call that does the job | 99% | 100% |
| `fed_release_topic` | Route a regulator's release to a desk | 94% | 95% |
| `claim_vs_doj_release` | Check a generated sentence against its source before it is used | 99% | 100% |
| `xbrl_tag_for_definition` | Tag a reported figure | 91% | 91% |
| `chain_vote_tally` | Compute an outcome from a tally | 99% | 100% |
| `notice_issuing_agency` | Route a notice to an owner | 99% | 99% |
| `occupation_for_duties` | Assign an occupation code | 99% | 99% |
| `contract_goods_works_services` | Apply the right procurement threshold | 91% | 92% |
| `recall_record_answer` | Answer a question about a recall from its record, or say that the record is silent | 99% | 100% |
| `electronics_shelf` | Choose the shelf of a new product | 92% | 92% |
| `function_description` | Find the function that does what is needed | 93% | 94% |
| `retraction_reason` | Record why a paper was withdrawn | 94% | 94% |
| `treasury_security_type` | Classify a holding | 99% | 100% |
| `emissions_allowances_surrendered` | Check a compliance obligation | 100% | 100% |
| `duplicate_payment` | Stop a duplicate supplier payment | 99% | 99% |
| `recalled_lot_match` | Check stock on the shelf against a recall notice | 100% | 100% |
| `denied_claim_treatment_type` | Route an appealed claim to the right clinical reviewer | 96% | 96% |
| `appeal_reasoning_direction` | Check that a decision letter's reasons support the recorded result | 98% | 99% |
| `plan_cost_lookup` | Answer a member's question from the plan summary, or say that the summary is silent | 100% | 100% |
| `cot_speculators_net_long` | Read a position off a table | 100% | 100% |
| `regulation_heading_match` | Find the governing section | 96% | 96% |
| `storm_casualties_reported` | Flag a claim for special handling | 97% | 97% |
| `disaster_federal_share` | Recover a rate from two amounts | 100% | 100% |
| `real_balance_sheet_mismatch` | Accept or reject a filed statement | 100% | 100% |
| `recall_reached_state` | Tell a store chain whether a recall touches its states | 100% | 100% |
| `course_equivalent_at_other_college` | Give transfer credit for a course taken at another college | 93% | 93% |
| `job_ad_answer_check` | Check an answer to an applicant before it is sent | 100% | 100% |
| `contract_clause_heading` | Find and label clauses in contract review | 97% | 97% |
| `unsafe_product_category` | File a reported product in the category list of a market surveillance office | 90% | 90% |
| `news_headline` | Attach the right headline to a story in a content system. | 100% | 100% |
| `notice_open_to_whom` | Check whether a firm may bid before work on an offer starts | 100% | 100% |
| `contract_term_date_or_unstated` | Take the term of a contract from a notice, and see when it is not there | 99% | 99% |
| `bank_enforcement_type` | Classify a regulator's document | 92% | 92% |
| `ruling_subject` | Find the tax issue in a client's question and file it under the right Code section | 93% | 92% |
| `program_code_for_description` | Code a new program or course for state and federal reporting | 97% | 97% |
| `discharge_within_limit` | Screen discharge reports for exceedances before a person reads them | 94% | 94% |
| `job_notice_matches_order` | Check a job notice against the approved job order | 99% | 99% |
| `claim_presented_date` | Check whether a claim was brought in time | 99% | 99% |
| `news_code_for_definition` | Map the topic codes of two news systems onto each other. | 96% | 95% |
| `recall_same_defect_two_countries` | Match a foreign recall notice to a campaign already on file | 99% | 98% |
| `allergen_statement_names` | Check the allergen statement of a food label against its ingredients | 98% | 98% |
| `release_that_has_the_change` | Tell a user which version they need | 100% | 99% |
| `questioned_cost_amount` | Read the amount to recover from an audit finding, or ask for it because it is not stated | 95% | 95% |
| `device_recall_cause` | Send a recall to the team that has to fix the cause | 90% | 89% |
| `real_typo_in_text` | Proofread documentation and messages | 95% | 94% |
| `advisory_names_fixed_version` | Read the version to update to out of a security notice | 97% | 95% |

</details>

<details>
<summary><b>Hard for both: 104 kinds (below 75% even with reasoning)</b></summary>

| Kind | The step it stands for | Off | On |
|---|---|---|---|
| `flaw_attack_automatable` | Decide which flaws to patch out of the normal cycle | 61% | 70% |
| `rule_on_schedule` | Plan around the date an agency gives for a rule | 40% | 50% |
| `flaky_test_or_not` | Tell a flaky test from a broken one | 65% | 74% |
| `pesticide_signal_word` | Set storage and protective equipment for a pesticide before the label is at hand | 57% | 66% |
| `calgary_discretionary_use` | Route an application at intake: discretionary ones need review and notice to neighbours | 60% | 69% |
| `civil_case_ending` | Set the litigation budget and strategy when a case is opened | 37% | 47% |
| `mot_worst_defect` | Decide whether a vehicle may leave the workshop | 65% | 74% |
| `la_inspection_result` | Plan the next trade, or a check of the site before the inspector comes | 32% | 41% |
| `outbreak_cause` | Choose what to test for first in an outbreak | 51% | 60% |
| `rule_significance` | Decide which draft rules go to the White House for review and need an economic analysis | 42% | 50% |
| `card_merchant_category` | Categorise a card transaction for the expense ledger | 57% | 65% |
| `phone_number_type` | Rate, route or block a call by the kind of number. | 55% | 64% |
| `qualification_subject_area` | File a new unit or qualification under the right subject area for funding and reporting | 59% | 67% |
| `drug_recall_severity` | Triage a product event before the regulator rules | 52% | 59% |
| `federal_purchase_category` | File a purchase under the right product or service group so that suppliers find it | 57% | 64% |
| `real_corrected_wording` | Spot which of two versions of a sentence is wrong | 63% | 70% |
| `kitchen_reinspection_grade` | Forecast which restaurants will not recover before the re-inspection | 35% | 42% |
| `flaw_severity` | Set the priority of a newly published flaw | 57% | 64% |
| `device_cleared_within_90_days` | Plan a launch date around a premarket review | 50% | 58% |
| `licences_fit_together` | Decide whether a dependency may be added | 67% | 75% |
| `civil_case_duration` | Tell a client how long the case will take | 17% | 24% |
| `company_sector_from_name` | Enrich a customer record | 53% | 59% |
| `pay_gap_report_late` | Decide whom to remind before a reporting deadline | 49% | 55% |
| `insurance_complaint_moved_insurer` | Decide which complaints to look at again before the regulator does | 51% | 57% |
| `petition_accepted` | Check a petition against the rules before it is published | 46% | 52% |
| `retailer_gone_in_three_years` | Judge how long a small shop is likely to last before giving it credit | 48% | 54% |
| `nyc_housing_violation_class` | Set the deadline for a repair: 90 days, 30 days or 24 hours | 54% | 60% |
| `england_next_inspection_grade` | Choose which schools to visit or support before their next inspection | 43% | 49% |
| `money_fund_holding_category` | Classify a holding from its name | 67% | 73% |
| `protein_structure_class` | File a new structure under the right class | 63% | 69% |
| `device_recall_severity` | Triage a product event before the regulator rules | 65% | 70% |
| `uk_product_risk_level` | Set the risk level of an unsafe product | 55% | 60% |
| `fuel_runs_out_next_week` | Send the tanker earlier to a station that is likely to run dry | 69% | 74% |
| `which_version_is_fixed` | Choose between two candidate patches | 68% | 73% |
| `school_admissions_decision` | Judge before a dispute over school places whether an objection or a change is likely to succeed | 66% | 71% |
| `support_request_closed` | Answer a request as it stands, or send it back | 48% | 53% |
| `order_line_later_credited` | Pick the order lines to check before they leave the warehouse | 41% | 46% |
| `complaint_leads_to_notice` | Decide which complaints to inspect first | 53% | 58% |
| `eu_corrigendum_reading` | Catch an error in a published legal text | 55% | 59% |
| `petition_support` | Plan which petitions will need a Government response | 24% | 28% |
| `correction_by_publisher` | Decide who is responsible for an error before a correction is published | 67% | 71% |
| `fix_belongs_on_stable` | Pick the fixes that go into a maintenance release | 47% | 52% |
| `mine_injury_severity` | Set a reserve from a first report | 63% | 67% |
| `unhealthy_air_next_day` | Decide today whether to warn people about tomorrow's air | 61% | 65% |
| `story_filed_under_topic` | Tag a story for topic pages and alerts. | 65% | 69% |
| `commit_introduced_bug` | Decide how much testing a change needs | 53% | 57% |
| `spill_case_open_after_year` | Plan staff for spill cases that will take long | 51% | 55% |
| `commit_later_reverted` | Decide which changes need a second look before they are merged | 50% | 54% |
| `cleared_device_later_recalled` | Decide which newly cleared devices to watch more closely | 52% | 56% |
| `orphan_designation_dropped` | Judge whether a rare-disease programme will be kept going | 52% | 55% |
| `proxy_vote_cast` | Predict a policy decision | 48% | 51% |
| `grant_activity_category` | Match an opportunity to a programme | 66% | 69% |
| `france_recall_category` | File a French recall notice under the right product category | 72% | 75% |
| `real_college_figure_corrected` | Send a finance return back with a question before it is published | 52% | 55% |
| `violation_severity_class` | Rank violations before deciding on enforcement | 58% | 61% |
| `pull_request_merged` | Decide which pull requests to review first | 60% | 63% |
| `commit_that_caused_bug` | Find the change that broke something | 68% | 71% |
| `log_level` | Choose what wakes somebody up | 61% | 64% |
| `mine_accident_class` | Code a safety incident | 71% | 74% |
| `hospital_discharge_destination` | Plan beds and services after a hospital stay | 32% | 35% |
| `citation_reduced_on_appeal` | Decide whether an appeal of a penalty is worth it | 50% | 53% |
| `licence_category` | Decide whether a dependency may be used in a product | 69% | 72% |
| `denied_claim_overturned` | Decide which denied claims to look at again before an appeal | 51% | 53% |
| `occupation_for_job_description` | Code a survey answer to an occupation | 72% | 74% |
| `fresh_item_runs_out_tomorrow` | Order more of a fresh product for tomorrow, or not | 60% | 62% |
| `fuel_stock_out_length` | Tell customers when a sold-out product will be back | 43% | 45% |
| `fund_holding_asset_class` | Classify a holding from its name | 66% | 68% |
| `house_sale_price_band` | Check an appraisal or an asking price against comparable sales | 58% | 60% |
| `water_limit_exceeded_again` | Decide which water systems need a closer look after a first exceedance | 55% | 57% |
| `medicare_claim_improper` | Choose which claims to pull for a medical record review | 56% | 58% |
| `copyright_renewed` | Choose which old books to check first before a library puts them online. | 57% | 58% |
| `aviation_accident_event` | Code an occurrence report in a safety management system | 61% | 62% |
| `kitchen_next_inspection` | Choose which kitchens to inspect first | 67% | 68% |
| `irish_planning_refused` | Judge the chance of refusal before an application is lodged or a site is bought | 50% | 52% |
| `opinion_role` | Check that a quotation comes from the binding opinion | 63% | 64% |
| `employment_claim_type` | Spot the claims in a client's account | 71% | 72% |
| `mot_fails_next_year` | Decide which vehicles of a fleet to repair ahead of the inspection | 60% | 61% |
| `aircraft_defect_comes_back` | Pick the repairs that need a second look | 55% | 56% |
| `nyc_construction_violation_class` | Set the order of follow-up inspections and the penalty range | 50% | 50% |
| `audit_finding_category` | Order audit findings by severity | 60% | 61% |
| `us_school_closes_next_year` | Warn families and staff early, and plan places when schools close | 74% | 74% |
| `vacancy_cancelled` | Plan for vacancies that will not be filled | 56% | 57% |
| `sale_still_on_next_month` | Buy now or wait: judge how long a competitor's promotion will run | 64% | 64% |
| `referee_verdict` | Turn a referee report into an editorial decision | 60% | 60% |
| `commit_change_type` | Sort changes for the changelog and the next version number | 68% | 68% |
| `invoice_paid_late` | Flag invoices that are likely to be paid late | 54% | 54% |
| `diagnosis_severity_level` | Decide whether a second diagnosis raises the payment | 68% | 68% |
| `ambulance_call_outcome` | Estimate how many calls will need a hospital bed | 33% | 33% |
| `food_recall_severity` | Rank an incoming food recall by urgency before the regulator has classified it | 64% | 64% |
| `crash_worst_injury` | Set a first injury reserve and choose who handles the claim | 67% | 67% |
| `sba_loan_charged_off` | Triage applications for manual underwriting | 56% | 55% |
| `audit_finding_part` | Draft and check audit findings in the standard five parts | 72% | 71% |
| `audit_finding_repeats` | Judge whether a corrective action will hold | 58% | 58% |
| `brand_reported_again` | Decide which brands go on the watch list of a market surveillance office | 75% | 74% |
| `country_income_group` | Band a country | 67% | 65% |
| `flood_alert_escalates` | Decide when to call in staff after a flood alert | 76% | 74% |
| `sentence_vs_guideline_range` | Advise on the likely sentence | 35% | 33% |
| `paper_later_retracted` | Choose which papers to check again before relying on them | 58% | 55% |
| `sanctions_alias_match` | Clear or escalate a screening hit | 63% | 59% |
| `care_grade_next_inspection` | Choose which care services to inspect first | 51% | 47% |
| `outbreak_over_two_weeks` | Plan staff and visits while a home has an outbreak | 61% | 57% |
| `vendor_fix_shipped` | Decide whether to wait for a vendor update or to work around a flaw now | 68% | 64% |
| `learner_course_result` | Decide which adult learners a tutor calls first | 46% | 41% |
| `flood_claim_paid` | Sort new flood claims for a field inspection or a quick close | 58% | 53% |

</details>

<details>
<summary><b>No clear gap: 107 kinds (everything else)</b></summary>

| Kind | The step it stands for | Off | On |
|---|---|---|---|
| `support_request_moved` | Send a misrouted request to the right queue | 81% | 91% |
| `product_recalled_from_buyers` | Decide whether a dangerous product must be recalled from buyers or only taken off the shelves | 67% | 76% |
| `curriculum_aim_builds_on` | Check what pupils must already know before a topic is taught | 71% | 80% |
| `fed_document_type` | Route an archive page to the right collection | 67% | 75% |
| `flaw_exploited_later` | Predict which published flaws attackers will use | 68% | 76% |
| `course_funding_type` | Assign the course type that sets state approval and funding | 70% | 78% |
| `planned_generator_outcome` | Judge which planned plants will be there in time | 74% | 82% |
| `federal_job_series` | Classify a new position | 77% | 85% |
| `next_version_number` | Choose the version number of a release | 76% | 84% |
| `flight_arrives_late` | Warn a connecting passenger or a waiting truck before departure | 70% | 78% |
| `tariff_ruling_code` | Pick the commodity code for a customs entry | 84% | 92% |
| `kitchen_closed_by_inspector` | Tell which inspection findings mean an immediate closure | 77% | 84% |
| `arrival_weather_turns_low` | Hold a departure or plan extra fuel before the weather is known | 77% | 84% |
| `industry_of_product` | Sort a supplier or a plant into its industry | 87% | 94% |
| `broadcast_complaint_upheld` | Settle a complaint with the viewer, or defend the broadcast. | 70% | 77% |
| `log_line_source` | Find the component behind a line in the log | 72% | 79% |
| `line_item_statement` | Place an extracted line item | 78% | 85% |
| `tariff_heading` | Classify goods for customs | 78% | 84% |
| `kitchen_inspection_item` | Code an inspector's note to the right item of the food service form | 75% | 81% |
| `support_next_step` | Take the next step under a written policy, or hand the case over | 78% | 85% |
| `truck_out_of_service` | Decide whether a truck can leave the yard with these defects | 69% | 76% |
| `disaster_damage_category` | Assign a claim category | 81% | 87% |
| `support_case_type` | Recognise what a customer wants | 80% | 86% |
| `translation_matches` | Check a translation before it is sent out | 88% | 94% |
| `question_department` | Route a parliamentary question to the department that has to answer it | 76% | 83% |
| `conclusion_agrees` | Check that a summary of a study states the direction of its result correctly | 85% | 91% |
| `faulty_file` | Find where a reported bug sits | 71% | 78% |
| `small_business_award_agency` | Match a technology to a buyer | 75% | 81% |
| `insider_transaction_code` | Separate signal trades from tax withholding | 70% | 75% |
| `research_award_directorate` | Classify funded research | 79% | 84% |
| `flaw_access_needed` | Judge who could use a flaw before deciding how fast to patch | 74% | 79% |
| `unsafe_product_risk` | Name the hazard of a product defect in a risk assessment | 86% | 91% |
| `uk_occupation_code` | Code job titles for a pay survey or a statistical return | 84% | 89% |
| `aircraft_defect_system` | Code a defect report so that failures can be counted by system | 77% | 82% |
| `patent_ipc_class` | Route a patent application to the right examining unit | 88% | 93% |
| `proxy_proposal_sponsor` | Route a ballot item | 76% | 81% |
| `network_equipment_type` | Sort purchase lines by type before an eligibility check. | 76% | 81% |
| `support_request_queue` | Route a request to the right queue | 88% | 93% |
| `citizen_request_type` | Log a call to the city under the right request type, which decides the crew that gets it | 73% | 77% |
| `rule_dropped` | Judge which announced rules are likely to happen before preparing for them | 72% | 77% |
| `la_permit_type` | Send an application to the right counter and fee schedule | 89% | 93% |
| `task_from_another_job` | Check a draft job description before it is posted | 86% | 90% |
| `cited_authority` | Find the authority for a point of law | 78% | 82% |
| `pesticide_product_type` | File a pesticide by its ingredients in a farm's chemical register | 80% | 84% |
| `spec_division` | File a clause, a submittal or a question under the right part of the specifications | 73% | 77% |
| `vehicle_complaint_component` | Route a product complaint | 88% | 92% |
| `trademark_disclaimer` | Spot descriptive words in a proposed mark | 85% | 88% |
| `test_file_for_change` | Pick the tests to run or extend for a change | 76% | 80% |
| `same_product_listing` | Merge or keep apart two supplier records of a product | 78% | 81% |
| `xbrl_debit_or_credit` | Set the sign of an extracted figure | 74% | 77% |
| `bill_policy_area` | Route a bill to a policy desk | 78% | 81% |
| `journal_entry_account` | Post a transaction to the right general ledger account | 81% | 84% |
| `detection_rule_technique` | Tag a detection rule with the technique it covers | 86% | 89% |
| `breach_data_location` | Record where exposed data was kept | 87% | 90% |
| `complaint_program` | Route a complaint from the public to the right team | 72% | 75% |
| `caller_number_reported_again` | Choose which reported numbers to block or trace first. | 74% | 77% |
| `museum_object_class` | Catalogue a new object from its label text. | 78% | 81% |
| `support_same_question` | Find the earlier request that a new one repeats | 86% | 89% |
| `industry_for_job_description` | Code a survey answer to an industry | 82% | 85% |
| `nserc_evaluation_group` | Route a proposal to a review committee | 79% | 82% |
| `rail_accident_cause` | Code the cause of an accident for the regulator and for repairs | 77% | 80% |
| `private_issuer_industry` | Classify a private company from its name | 75% | 77% |
| `audit_finding_requirement` | Route an audit finding | 88% | 91% |
| `audit_questioned_costs` | Find money at risk | 86% | 88% |
| `uk_tax_topic` | Route a tax question to the right team | 85% | 87% |
| `same_flaw_in_vendor_notice` | Match a scanner finding to the vendor's notice | 88% | 90% |
| `device_review_panel` | Send a device file to the right review panel | 79% | 82% |
| `canada_drug_schedule` | Decide how a medicine may be sold | 87% | 89% |
| `line_item_tag` | Tag a reported figure | 90% | 92% |
| `pesticide_restricted_use` | Decide whether a farm supply counter may sell a product to a buyer without a licence | 83% | 86% |
| `flaw_weakness_type` | Tag a flaw with its weakness type | 89% | 92% |
| `apprenticeship_for_duties` | Choose the apprenticeship that fits a job | 85% | 87% |
| `industry_code_match` | Give a plant its industry code | 89% | 91% |
| `issue_team` | Route an issue to the team that owns it | 80% | 82% |
| `defense_for_technique` | Assign a hardening task to the right security program | 88% | 91% |
| `chain_proposal_type` | Decide which proposals need a security review | 84% | 86% |
| `payment_account_code` | Code a supplier invoice to the right expense account | 81% | 83% |
| `audit_finding_recommendation` | Match a recommendation to the finding it answers | 88% | 90% |
| `nih_institute` | Refer a grant application to the right institute | 74% | 76% |
| `bank_fails_within_two_years` | Flag counterparties for credit review | 87% | 89% |
| `injury_event_code` | Code an incident report for the safety log | 80% | 81% |
| `document_kind` | File an incoming document under the right type | 80% | 82% |
| `grocery_shelf_category` | Put a new grocery line on the right shelf | 84% | 86% |
| `storm_event_type` | Assign a cause of loss | 86% | 87% |
| `food_product_industry_code` | Code a product by its name when an incident report comes in | 81% | 82% |
| `bridge_falls_to_poor` | Choose which fair bridges to repair before they become poor | 79% | 80% |
| `advisory_is_duplicate` | Merge duplicate security reports | 85% | 86% |
| `work_injury_cause` | Code the cause on a first report of injury | 86% | 87% |
| `merge_company_records` | Merge two records in a customer or supplier file, or keep them apart | 83% | 84% |
| `licence_of_notice` | Record the licence of a file in a dependency | 86% | 87% |
| `doj_case_topic` | Classify adverse news | 85% | 86% |
| `work_injury_nature` | Code a first report of injury | 86% | 87% |
| `diagnosis_payment_category` | Sort a hospital stay into its payment category | 83% | 83% |
| `essential_skill` | Write the requirements of a vacancy | 79% | 79% |
| `device_incident_outcome` | Decide what kind of report an incident needs, and how fast | 85% | 85% |
| `device_problem_code` | Code an incident so that trends can be counted | 90% | 90% |
| `preprint_subject` | File a new manuscript under the right subject | 80% | 80% |
| `study_type` | Screen abstracts for an evidence review | 83% | 82% |
| `issue_type` | Sort new issues | 77% | 77% |
| `works_tender_trade` | Pick out the tenders a contractor should bid for | 87% | 87% |
| `retracted_paper_field` | Route a document by subject | 77% | 76% |
| `device_type_for_clearance` | Choose the product code for a new device | 90% | 89% |
| `study_evidence_tier` | Decide whether a programme qualifies for money reserved for proven programmes | 80% | 79% |
| `injured_body_part` | Fill in the injury log from an incident report | 85% | 84% |
| `complaint_product` | Route a complaint | 78% | 76% |
| `charity_purpose` | Classify a donee | 87% | 83% |
| `college_closes_within_three_years` | Pick the colleges whose finances and teach-out plans a regulator reviews first | 80% | 75% |

</details>

<details>
<summary><b>Reasoning hurts: 1 kinds (accuracy falls 10 points or more)</b></summary>

| Kind | The step it stands for | Off | On |
|---|---|---|---|
| `sf_permit_expires` | Pick the open permits to follow up before they lapse | 73% | 54% |

</details>

## System One first, then reasoning

Let Jev 1.16 answer everything, and send the 30% it is least sure of to Claude Sonnet 5.6. Together they are **86.1% right, for $1.01 per 1,000**. Sonnet alone is 89.1% right, for $2.75. [Mix two models](https://natural.inc/instinctbench/leaderboard/#cascade)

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
| Can a System One model take this decision? | [`index/families.jsonl`](https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/index/families.jsonl): match `decision` or `question`, then read `verdict` |
| Which model is best for it? | [`index/scores.jsonl`](https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/index/scores.jsonl): filter on `family`, compare `accuracy_low` |
| Which System One model is best, and what does it cost? | [`index/leaderboard.jsonl`](https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/index/leaderboard.jsonl) |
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
| `family`, `vertical`, `sector` | the kind of decision, its area and its sector |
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
| Filled in by the publisher | `publisher_field` | 47% | The tag a company put on a number in its filing |
| Settled by a later record | `later_record` | 20% | Whether the bank closed within two years |
| Worked out by code | `arithmetic` | 17% | A ratio from two published amounts |
| Published values, kept or changed by code | `injected_error` | 16% | One figure in a fee table altered, or none |

[Where the answers of every kind come from](https://huggingface.co/datasets/naturalinc/instinctbench/blob/main/docs/families.md)

## What's inside

The finance records come from [Open Financial Data](https://huggingface.co/datasets/naturalinc/open-financial-data). The records of the other sectors were fetched from their publishers, and [every address, date and checksum](https://github.com/naturalintell/instinctbench/tree/main/instinctbench/sectors) is kept.

| Sector | Config | Areas | Kinds | Decisions | Publishers |
|---|---|---|---|---|---|
| Finance | `finance` | 24 | 92 | 1,385,546 | 41 |
| Accounting, audit & tax | `accounting` | 6 | 24 | 260,651 | 9 |
| Agriculture, food & restaurants | `agriculture-food` | 4 | 18 | 210,231 | 9 |
| Construction, engineering & real estate | `construction-real-estate` | 8 | 20 | 283,583 | 13 |
| Cybersecurity | `cybersecurity` | 5 | 22 | 247,409 | 8 |
| Education | `education` | 4 | 19 | 188,754 | 9 |
| Energy, utilities, mining & environment | `energy-environment` | 6 | 19 | 262,820 | 8 |
| Healthcare | `healthcare` | 5 | 20 | 227,352 | 7 |
| Hiring, workplace & labor | `hr-labor` | 5 | 19 | 221,365 | 13 |
| Insurance | `insurance` | 8 | 22 | 366,453 | 8 |
| Legal services & courts | `legal` | 7 | 20 | 182,089 | 10 |
| Manufacturing & product safety | `manufacturing` | 6 | 19 | 157,667 | 10 |
| Media, advertising & telecom | `media-telecom` | 6 | 19 | 252,919 | 12 |
| Customer service & office support | `office-support` | 4 | 19 | 224,755 | 10 |
| Medicines & medical devices | `pharma-devices` | 4 | 20 | 190,322 | 5 |
| Government & public services | `public-administration` | 6 | 19 | 247,419 | 9 |
| Retail, wholesale & e-commerce | `retail-wholesale` | 5 | 18 | 227,002 | 10 |
| Science & research | `science-research` | 6 | 20 | 251,672 | 15 |
| Software engineering | `software` | 7 | 46 | 425,543 | 25 |
| Transport, customs & logistics | `transport-logistics` | 6 | 20 | 255,080 | 12 |

<details>
<summary><b>Decisions by area</b></summary>

| Sector | Area | Kinds | Decisions |
|---|---|---|---|
| Finance | Public finance, tax & spending | 8 | 168,225 |
| Finance | Company filings & registries | 9 | 120,601 |
| Customer service & office support | Help desk & customer service | 7 | 120,501 |
| Accounting, audit & tax | Payables & receivables | 7 | 102,991 |
| Cybersecurity | Vulnerability triage | 6 | 101,156 |
| Software engineering | Configuration & operations | 10 | 99,401 |
| Healthcare | Medical coding | 7 | 93,808 |
| Energy, utilities, mining & environment | Spills, complaints & violations | 4 | 92,748 |
| Software engineering | Code review & change risk | 10 | 91,927 |
| Cybersecurity | Dependency & vendor advisories | 7 | 91,748 |
| Insurance | Health claims & medical necessity | 5 | 91,452 |
| Hiring, workplace & labor | Vacancies & job adverts | 5 | 89,064 |
| Transport, customs & logistics | Aviation safety & flight operations | 6 | 87,652 |
| Legal services & courts | Courts & litigation | 7 | 83,830 |
| Finance | Enforcement, sanctions & courts | 5 | 76,630 |
| Finance | Laws, rules & rulemaking | 6 | 73,901 |
| Finance | Insurance | 4 | 70,498 |
| Finance | Funds & asset management | 5 | 70,204 |
| Agriculture, food & restaurants | Pesticides & residues | 5 | 69,537 |
| Retail, wholesale & e-commerce | Deliveries & stock | 4 | 69,378 |
| Finance | ESG, climate & environment | 5 | 69,206 |
| Hiring, workplace & labor | Jobs, skills & occupation codes | 5 | 68,237 |
| Finance | Central banks & monetary policy | 4 | 67,435 |
| Finance | Banking | 4 | 67,433 |
| Retail, wholesale & e-commerce | Product listings & catalogues | 4 | 66,682 |
| Insurance | Workers' compensation | 3 | 66,224 |
| Software engineering | Bugs & issue triage | 7 | 63,842 |
| Construction, engineering & real estate | Bridges & dams | 3 | 63,804 |
| Government & public services | Requests, petitions & questions to government | 4 | 63,796 |
| Medicines & medical devices | Device classification & clearance | 5 | 62,369 |
| Agriculture, food & restaurants | Restaurant & kitchen inspections | 5 | 61,803 |
| Medicines & medical devices | Device recalls & incident reports | 6 | 61,651 |
| Software engineering | Code behaviour | 5 | 61,338 |
| Science & research | Literature indexing | 4 | 60,476 |
| Manufacturing & product safety | Unsafe products & recalls | 7 | 59,611 |
| Education | Curriculum & assessment | 5 | 59,547 |
| Media, advertising & telecom | Telecom services & numbering | 4 | 59,454 |
| Finance | Derivatives, commodities & energy | 3 | 58,318 |
| Finance | Entities, ownership & governance | 3 | 57,407 |
| Government & public services | Planning & review of federal rules | 4 | 56,566 |
| Finance | Pensions & retirement | 4 | 56,109 |
| Media, advertising & telecom | Adverts & marketing calls | 5 | 55,249 |
| Customer service & office support | Records, documents & forms | 5 | 54,309 |
| Medicines & medical devices | Medicine labels, packs & alerts | 5 | 54,028 |
| Construction, engineering & real estate | Planning permission & zoning | 3 | 53,746 |
| Legal services & courts | Patents & trademarks | 4 | 53,246 |
| Insurance | Health plans & cost sharing | 3 | 52,798 |
| Finance | Venture, startups & innovation | 4 | 52,065 |
| Construction, engineering & real estate | Building permits & inspections | 3 | 51,801 |
| Finance | Private markets | 3 | 51,699 |
| Accounting, audit & tax | Audit & assurance | 4 | 51,500 |
| Healthcare | Care homes & inspections | 5 | 50,746 |
| Insurance | Property & flood claims | 3 | 50,685 |
| Science & research | Specimens, structures & registers | 3 | 50,022 |
| Software engineering | Packages, licences & releases | 7 | 49,951 |
| Agriculture, food & restaurants | Food recalls & product safety | 5 | 49,872 |
| Energy, utilities, mining & environment | Discharges & drinking water | 4 | 48,187 |
| Finance | Politics, lobbying & public opinion | 3 | 48,100 |
| Construction, engineering & real estate | Building & housing violations | 2 | 48,000 |
| Media, advertising & telecom | Network operations | 2 | 48,000 |
| Government & public services | Access to government records | 2 | 48,000 |
| Science & research | Research funding | 2 | 47,999 |
| Education | Courses & qualifications | 5 | 47,907 |
| Finance | Public markets & trading | 2 | 47,159 |
| Finance | Real estate & housing | 2 | 46,514 |
| Transport, customs & logistics | Vehicle recalls & roadworthiness | 4 | 45,970 |
| Media, advertising & telecom | News & publishing | 4 | 44,280 |
| Retail, wholesale & e-commerce | Customers, credit & returns | 3 | 43,880 |
| Education | College finance, student aid & evidence | 6 | 43,333 |
| Accounting, audit & tax | Tax | 5 | 43,179 |
| Manufacturing & product safety | Production & industry codes | 4 | 42,514 |
| Science & research | Retractions & reported statistics | 6 | 41,418 |
| Healthcare | Emergency & hospital care | 2 | 41,235 |
| Government & public services | Official statistics & coding | 2 | 40,042 |
| Insurance | Underwriting & pricing | 2 | 39,965 |
| Energy, utilities, mining & environment | Power plants, tariffs & outages | 4 | 39,850 |
| Hiring, workplace & labor | Pay, hours & leave | 5 | 39,798 |
| Transport, customs & logistics | Road freight & driver rules | 3 | 38,359 |
| Media, advertising & telecom | Books, rights & museum collections | 2 | 38,214 |
| Education | School inspection & planning | 3 | 37,967 |
| Transport, customs & logistics | Customs classification & duty | 4 | 37,828 |
| Customer service & office support | Scheduling & travel | 5 | 36,637 |
| Finance | Trade & supply chains | 2 | 35,467 |
| Finance | Credit & lending | 3 | 35,402 |
| Cybersecurity | Hardening & control audits | 4 | 30,404 |
| Energy, utilities, mining & environment | Air quality & greenhouse gases | 3 | 30,400 |
| Insurance | Motor claims | 3 | 30,396 |
| Software engineering | Tests & continuous integration | 4 | 30,370 |
| Finance | Research, news & financial text | 2 | 30,066 |
| Healthcare | Hospital payment & reports | 4 | 29,889 |
| Government & public services | Public buying | 4 | 29,382 |
| Agriculture, food & restaurants | Grain grading & livestock markets | 3 | 29,019 |
| Science & research | Patent filings | 2 | 28,994 |
| Insurance | Complaints & market conduct | 2 | 28,895 |
| Software engineering | Data & SQL | 3 | 28,714 |
| Accounting, audit & tax | Bookkeeping & ledgers | 3 | 28,497 |
| Retail, wholesale & e-commerce | Prices & offers | 3 | 26,844 |
| Energy, utilities, mining & environment | Floods & project approval | 2 | 25,871 |
| Energy, utilities, mining & environment | Mine violations & penalties | 2 | 25,764 |
| Finance | Macro & national statistics | 3 | 25,421 |
| Finance | Fixed income & securitization | 3 | 24,295 |
| Construction, engineering & real estate | Building energy | 1 | 24,000 |
| Transport, customs & logistics | Rail accidents | 1 | 24,000 |
| Construction, engineering & real estate | Building specifications | 5 | 23,108 |
| Science & research | Peer review & corrections | 3 | 22,763 |
| Legal services & courts | Criminal sentencing | 2 | 22,153 |
| Accounting, audit & tax | Government & nonprofit accounting | 3 | 21,879 |
| Transport, customs & logistics | Dangerous goods | 2 | 21,271 |
| Finance | Households, labor & consumers | 2 | 21,118 |
| Manufacturing & product safety | Aircraft part defects | 2 | 20,481 |
| Retail, wholesale & e-commerce | Packs, barcodes & labels | 4 | 20,218 |
| Cybersecurity | Threat detection & attack mapping | 3 | 19,663 |
| Hiring, workplace & labor | Safety at work | 2 | 16,034 |
| Manufacturing & product safety | Chemical hazard classes | 2 | 15,536 |
| Construction, engineering & real estate | Construction tenders & bids | 1 | 15,442 |
| Customer service & office support | Registers, matching & data entry | 2 | 13,308 |
| Manufacturing & product safety | Quality control & testing | 2 | 13,205 |
| Accounting, audit & tax | Payroll | 2 | 12,605 |
| Medicines & medical devices | Medicine approval & development plans | 4 | 12,274 |
| Finance | Crypto & digital assets | 3 | 12,273 |
| Healthcare | Outbreaks & public health | 2 | 11,674 |
| Legal services & courts | Contracts | 2 | 10,214 |
| Government & public services | Benefits casework | 3 | 9,633 |
| Hiring, workplace & labor | Unions & labour disputes | 2 | 8,232 |
| Media, advertising & telecom | Broadcast standards | 2 | 7,722 |
| Manufacturing & product safety | Product rules & labels | 2 | 6,320 |
| Legal services & courts | Employment law | 2 | 6,086 |
| Insurance | Policy wording | 1 | 6,038 |
| Legal services & courts | Administrative appeals & immigration | 2 | 4,723 |
| Cybersecurity | Breach reports | 2 | 4,438 |
| Construction, engineering & real estate | Rental buildings & property values | 2 | 3,682 |
| Legal services & courts | Legislation | 1 | 1,837 |

</details>

## Next to other benchmarks

| Benchmark | Released size | Covers |
|---|---|---|
| **InstinctBench** | 6,068,632 decisions | 20 sectors of professional work, 495 kinds |
| [jev-decisions-v1](https://huggingface.co/datasets/samatv256/jev-decisions-v1) | 11,978,080 records | Steps of AI agents, made for training; 354,635 are test records |
| [tasksource-jev-typed-decisions](https://huggingface.co/datasets/tasksource/tasksource-jev-typed-decisions) | 6.31 million rows | General: 754 text tasks from public research datasets, also images, made for training; 77,087 are test rows |
| [Typed Decisions for Cybersecurity](https://huggingface.co/datasets/ericlewis/cybersec-typed-decisions) | 6,259,789 decisions | Security, 16 sets, 1,452,257 records; 72,711 are test records |
| [Muhakeme](https://huggingface.co/datasets/Sengil/muhakeme-tr-banking-decisions) | 1,126,177 questions | Finance: Turkish banking, made for training; 3,642 are test questions |
| [Social Routing Bench](https://huggingface.co/datasets/sonrayll/social-routing-bench) | 949,206 evaluation instances | General: which subreddit a post belongs to |
| [OmniDecisionBench](https://arxiv.org/abs/2611.28924) | 192,975 records | General, with images |
| [EnvLoop Financial Decision Bench](https://huggingface.co/datasets/EnvLoop/financial-decision-bench) | 176,400 rows | Finance: 58,800 cases, each in three languages |
| [XDecideBench](https://arxiv.org/abs/2611.01370) | 153,875 questions | General, 122 languages |
| [LDM Decision Bench](https://huggingface.co/datasets/esube-ai/LDM-Bench) | 137,294 public rows | 34 job categories, 161 tasks, also images, audio and video; 40 models; 99,087 more rows are private |
| [System1-Arena](https://arxiv.org/abs/2610.21244) | 92,125 questions | General, 105 tasks; also 138 interactive environments and 30 models |
| [JevFinBench](https://arxiv.org/abs/2612.07148) | 43,264 questions | Financial risk, 30 tasks; also 4,000 cases unlike the training data |
| [MMDM](https://arxiv.org/abs/2611.14309) | 5,448 questions | General, 16 categories |
| [FinDecisionMark](https://h2o.ai/blog/2026/findecisionmark) | 2,605 private questions | Finance; scores 27 models |
| [TypedBench](https://arxiv.org/abs/2610.11392) | seven generators | General, templated tasks |

These are the benchmarks and large collections for System One models that we could find on December 30, 2026. Collections without a test split are left out. "Broadest" counts kinds of decision taken from professional work: 495 here, and 161 tasks in the next, LDM Decision Bench, which covers more kinds of media and more models. InstinctBench is not the largest collection: jev-decisions-v1, tasksource-jev-typed-decisions and Typed Decisions for Cybersecurity have more rows, Social Routing Bench has more test instances, and tasksource-jev-typed-decisions has more tasks, taken from general research datasets. Of our 6,068,632 decisions, 4,762,298 are for training and 706,986 are for testing.

System1-Arena asks a similar question across general tasks, and covers more models and interactive work. InstinctBench uses published records from professional work, and states the origin of every answer.

## Know before you use it

- **Answers were balanced, then thinned.** Removing shared documents left some training sets uneven. Real work is far less balanced: errors are rare. Expect different error rates on your own data.
- **Publishers make mistakes too.** An answer is what the publisher filed, and a careful reader would sometimes disagree.
- **No expert panel has read it.** Code checked every item. The rule errors in `real_errors` were also reviewed by AI systems, and the AI agent that built the set read a sample of them, seeing the answers.
- **Some kinds need only a few lines of code.** They test whether a model can do it, not whether it should.
- **Models may have seen the records.** They are public, and mostly American and in English.
- **It names people.** Officials, authors, artists and people in the news keep their names, and so do entries on sanctions lists. Private people were taken out by code, with lists of American names, so rarer names and lone surnames remain. In three finance kinds about crimes and lawsuits, letters now stand for names. By our estimate from samples, a surname is still there in 2 to 5% of the items on press releases and 10 to 20% of those on SEC complaints. A person charged is presumed innocent. Do not use this to decide anything about a person.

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
