---
pretty_name: InstinctBench
language: [en]
license: other
license_name: mixed-public-sources
license_link: https://huggingface.co/datasets/naturalinc/instinctbench#sources-and-licences
task_categories: [text-classification, zero-shot-classification, question-answering]
tags: [finance, regulation, benchmark, calibration, decision-models, system-1, system-2]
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
---

# InstinctBench

**The largest open benchmark of System One models for finance.** 1.4 million decisions of 92 kinds, from filings, rules, markets and courts, each with an answer no model wrote. Free and open source.

System One models are fast, single-step models that return a typed answer with a probability. InstinctBench shows which decisions they can take, and which need a model that reasons.

```python
from datasets import load_dataset
items = load_dataset("naturalinc/instinctbench")                 # train, validation, test
errors = load_dataset("naturalinc/instinctbench", "real_errors")   # errors that were in the published record
fixed = load_dataset("naturalinc/instinctbench", "eval")          # the set every leaderboard model answers
```

1,440,972 generated items and 5,577 items built on real errors, in 92 task families across 24 verticals, from 848,720 source documents. **No model wrote or chose any answer.** Each comes from a field the publisher filled in, from arithmetic, from an error put in by code, or from a later record.

## Leaderboard

3,663 test items, up to 40 per family, chosen by hash. A failed call counts as wrong. "Actionable" is the share of decisions code can take on the model's own probability while keeping the error at 5%, with the threshold chosen on these same items. Response times were measured from one machine and include the network.

| Model | Mode | Accuracy (95% interval) | Calibration error | Brier | Actionable at 5% error | Median ms | $ per 1,000 |
|---|---|---|---|---|---|---|---|
| claude-sonnet-5.6 (thinking) | slow | 92.7% (91.8 to 93.5) | 0.018 | 0.113 | 95% | 1127 | 2.348 |
| gpt-6.2-sol (reasoning, high) | slow | 92.3% (91.4 to 93.1) | 0.049 | 0.129 | 94% | 840 | 1.259 |
| gpt-6.2-sol (reasoning, medium) | slow | 92.2% (91.3 to 93.0) | 0.048 | 0.131 | 93% | 782 | 0.924 |
| gpt-6-luna (reasoning) | slow | 89.5% (88.5 to 90.5) | 0.055 | 0.171 | 85% | 839 | 0.102 |
| claude-haiku-5.5 (thinking) | slow | 89.4% (88.3 to 90.3) | 0.025 | 0.160 | 85% | 1193 | 0.162 |
| jev-1.16.0 | fast | 85.5% (84.3 to 86.6) | 0.042 | 0.200 | 78% | 71 | 0.011 |
| gpt-6-luna (no reasoning) | fast | 81.5% (80.2 to 82.7) | 0.130 | 0.324 | 19% | 550 | 0.040 |
| gemini-3.5-flash-lite (minimal) | fast | 81.0% (79.7 to 82.2) | 0.137 | 0.336 | 0% | 499 | 0.134 |
| jev-1.14.0 | fast | 80.7% (79.4 to 82.0) | 0.034 | 0.262 | 59% | 70 | 0.022 |
| claude-haiku-5.5 (no thinking) | fast | 79.2% (77.8 to 80.5) | 0.068 | 0.327 | 0% | 605 | 0.076 |
| jev-1.13.0 | fast | 78.8% (77.4 to 80.1) | 0.058 | 0.286 | 55% | 68 | 0.022 |
| grok-4.3 (no reasoning) | fast | 75.6% (74.2 to 77.0) | 0.124 | 0.402 | 0% | 540 | 0.659 |

Jev returns its own probabilities. The other models were asked to state one, which is a weaker signal and is why their calibration is worse; one that states the same high probability for every answer has no actionable share.

## Where instinct is enough

Two models (Claude Haiku 5.5, GPT-6 Luna) answered the same items with reasoning off and on, up to 150 items per family. The rules were fixed before the results were read; q is the false discovery rate over all families.

- **Reasoning pays** (gap of 10 points or more, q below 0.05): 28 families. `auction_bid_to_cover` +44, `cot_open_interest_check` +42, `filing_which_figure_is_wrong` +42, `short_interest_percent_check` +41, `real_filing_error_term` +41, `prevailing_wage_level` +37, `lei_checksum` +37, `fund_fee_table_check` +35, `amendment_applied` +33, `yield_curve_inverted` +32, `filing_totals_check` +32, `assessment_ratio_check` +29, `chain_proposal_outcome` +23, `bank_highest_capital_ratio` +22, `fails_to_deliver_value` +20, `pension_funding_status` +20, `sba_guarantee_within_cap` +19, `fcm_net_capital_check` +18, `bank_balance_sheet_check` +18, `largest_change_in_series` +17, `real_nonprofit_return_error` +15, `pension_plan_accounts_check` +14, `audit_material_weakness` +14, `mp_interest_category` +13, `nonprofit_return_check` +13, `real_cfr_amendment_error` +12, `entity_other_name_match` +11, `form_d_amounts_check` +10
- **Reasoning hurts** (gap of -10 points or less, q below 0.05): 0 families
- **Fast is enough** (90% or more with reasoning off): 30 families. `discount_window_record_check` +10, `roll_call_result` +9, `bdc_loan_marked_below_90` +9, `claim_vs_fed_document` +4, `import_code_industry` +3, `claim_vs_fed_paper` +3, `loan_within_conforming_limit` +3, `bank_item_for_definition` +2, `vehicle_recall_component` +2, `claim_vs_regulation` +2, `rule_action_type` +2, `claim_vs_prospectus` +1, `indicator_for_definition` +1, `claim_vs_sec_complaint` +1, `prospectus_section` +1, `chain_vote_tally` +1, `contract_goods_works_services` +1, `fed_release_topic` +1, `notice_issuing_agency` +1, `occupation_for_duties` +1, `xbrl_tag_for_definition` +1, `claim_vs_doj_release` +0, `emissions_allowances_surrendered` +0, `treasury_security_type` +0, `cot_speculators_net_long` +0, `disaster_federal_share` +0, `real_balance_sheet_mismatch` +0, `regulation_heading_match` +0, `storm_casualties_reported` +0, `bank_enforcement_type` -0
- **Hard for both** (below 75% with reasoning on): 12 families. `drug_recall_severity` +8, `company_sector_from_name` +6, `money_fund_holding_category` +5, `device_recall_severity` +5, `mine_injury_severity` +4, `grant_activity_category` +3, `proxy_vote_cast` +3, `mine_accident_class` +3, `fund_holding_asset_class` +2, `sba_loan_charged_off` -1, `country_income_group` -2, `sanctions_alias_match` -4
- **No clear gap** (everything else): 22 families. `fed_document_type` +8, `line_item_statement` +7, `tariff_heading` +7, `disaster_damage_category` +6, `small_business_award_agency` +6, `insider_transaction_code` +5, `research_award_directorate` +5, `proxy_proposal_sponsor` +5, `vehicle_complaint_component` +4, `bill_policy_area` +3, `xbrl_debit_or_credit` +3, `audit_finding_requirement` +3, `audit_questioned_costs` +3, `private_issuer_industry` +3, `line_item_tag` +2, `chain_proposal_type` +2, `bank_fails_within_two_years` +2, `doj_case_topic` +1, `storm_event_type` +1, `retracted_paper_field` -1, `complaint_product` -2, `charity_purpose` -4

| What the answer takes | Families | Reasoning off | Reasoning on | Reasoning pays in |
|---|---|---|---|---|
| The answer is stated in the content, in other words. | 6 | 97% | 98% | 0 |
| The content has to be placed in a category the publisher uses. | 37 | 79% | 82% | 2 |
| Two descriptions have to be recognised as the same thing among near misses. | 9 | 86% | 88% | 1 |
| Every detail of a statement has to be compared with a source. | 8 | 92% | 99% | 2 |
| The answer needs arithmetic or a multi-step rule. | 27 | 75% | 98% | 22 |
| The answer was not knowable for certain from the content. | 5 | 61% | 68% | 1 |

## Columns

| Column | Meaning |
|---|---|
| `id`, `family`, `vertical` | the item, its task family and its corpora-factory vertical |
| `type` | `noul` (yes or no), `choice` (one of several) or `score` (ordered levels) |
| `demand` | what the answer takes: `read`: the answer is stated in the content, in other words; `classify`: the content has to be placed in a category the publisher uses; `match`: two descriptions have to be recognised as the same thing among near misses; `verify`: every detail of a statement has to be compared with a source; `compute`: the answer needs arithmetic or a multi-step rule; `forecast`: the answer was not knowable for certain from the content |
| `state`, `question`, `options` | what the model sees; `options` is JSON, key to meaning |
| `label` | the right option key |
| `label_origin` | where the answer came from, see below |
| `evidence` | JSON: what the label was read from. Never show it to a model under test |
| `group` | the source document or entity; a group is only ever in one split |
| `source`, `source_id`, `source_url` | the public record |

## Where every label came from

- `publisher_field` (754,493 items): A structured field the publisher filled in (an XBRL tag, a statutory code, a form field).
- `arithmetic` (237,729 items): Computed by code from the content shown, under a rule stated in the question.
- `injected_error` (376,595 items): Published values are left as they are or changed by code in one recorded place.
- `later_record` (77,732 items): A record dated after the text shown: a closing, a charge-off, a vote, a correction.

| Family | Vertical | Items | Origin | Where the label comes from | Cheap baseline |
|---|---|---|---|---|---|
| `bank_item_for_definition` | banking | 24,000 | publisher field | The item name the Federal Reserve's data dictionary (MDRM) gives for the definition. Wrong options are items of the same report form. | 72% |
| `bank_balance_sheet_check` | banking | 24,000 | injected error | FDIC BankFind year-end figures. Half are shown as published; in the other half code changed one figure. Only reports whose published figures balance are used. | 76% |
| `bank_fails_within_two_years` | banking | 3,440 | later record | The FDIC list of failed banks, joined by certificate number. The bank's name is withheld so the answer cannot be recalled. | 92% |
| `bank_highest_capital_ratio` | banking | 16,000 | arithmetic | Equity divided by assets, computed from the FDIC figures shown. | 27% |
| `fed_document_type` | central-banks | 24,000 | publisher field | The document series under which the Board of Governors published the file. | 93% |
| `fed_release_topic` | central-banks | 4,332 | publisher field | The press release category on federalreserve.gov. | 98% |
| `discount_window_record_check` | central-banks | 24,000 | injected error | Federal Reserve discount window loan records. In half of them code moved one date or changed the term. | 87% |
| `claim_vs_fed_document` | central-banks | 15,104 | injected error | Federal Open Market Committee documents. Half of the statements are a sentence of the passage; in the other half code replaced one number, often with another number from the same passage. In both halves code may print numbers and dates in another form ($2 million for $2,000,000). | 52% |
| `claim_vs_sec_complaint` | enforcement-legal | 11,836 | injected error | SEC complaints, orders and judgments. Half of the statements are a sentence of the passage; in the other half code replaced one number, often with another number from the same passage. In both halves code may print numbers and dates in another form ($2 million for $2,000,000). | 51% |
| `claim_vs_doj_release` | enforcement-legal | 24,000 | injected error | US Department of Justice press releases. Half of the statements are a sentence of the passage; in the other half code replaced one number, often with another number from the same passage. In both halves code may print numbers and dates in another form ($2 million for $2,000,000). | 52% |
| `claim_vs_regulation` | regulation | 15,898 | injected error | Sections of the Code of Federal Regulations. Half of the statements are a sentence of the passage; in the other half code replaced one number, often with another number from the same passage. In both halves code may print numbers and dates in another form ($2 million for $2,000,000). | 51% |
| `claim_vs_prospectus` | funds | 24,000 | injected error | Mutual fund prospectus text filed with the SEC. Half of the statements are a sentence of the passage; in the other half code replaced one number, often with another number from the same passage. In both halves code may print numbers and dates in another form ($2 million for $2,000,000). | 63% |
| `claim_vs_fed_paper` | research-text | 6,066 | injected error | Federal Reserve Board working papers. Half of the statements are a sentence of the passage; in the other half code replaced one number, often with another number from the same passage. In both halves code may print numbers and dates in another form ($2 million for $2,000,000). | 50% |
| `xbrl_tag_for_definition` | company-filings | 4,584 | publisher field | The element whose documentation text this is in the FASB US GAAP taxonomy. Wrong options are elements with overlapping names. | 50% |
| `xbrl_debit_or_credit` | company-filings | 4,188 | publisher field | The balance attribute in the FASB US GAAP taxonomy. | 85% |
| `line_item_statement` | company-filings | 19,850 | publisher field | The statement code of the line in the company's own XBRL presentation. Labels that companies place on more than one statement are left out. | 80% |
| `line_item_tag` | company-filings | 23,868 | publisher field | The company's own XBRL tag for the line. Wrong options are other tags on the same statement of the same filing. | 66% |
| `filing_totals_check` | company-filings | 23,850 | injected error | Figures the company tagged in XBRL. Only sets whose published figures satisfy the relations are used; in half of them code changed one figure. | 57% |
| `filing_which_figure_is_wrong` | company-filings | 16,094 | injected error | Figures the company tagged in XBRL, one of them changed by code. Only the changes that the two relations pin to one figure or one pair are used; options are figures the relations can separate. | 53% |
| `insider_transaction_code` | company-filings | 24,000 | publisher field | The transaction code box of the filed form. | 81% |
| `complaint_product` | credit | 193 | publisher field | The product the consumer selected on the CFPB complaint form. Only issue and sub-issue pairs that occur under one product are used. | 91% |
| `sba_loan_charged_off` | credit | 14,120 | later record | The final loan status in the SBA's 7(a) file, recorded years after approval. Borrower and lender names are withheld. The loan term is left out because the SBA file rewrites it after a default, which would give the answer away. | 57% |
| `sba_guarantee_within_cap` | credit | 21,089 | arithmetic | Guaranteed amount divided by approved amount, computed from the SBA record and compared with the limit in the question. | 94% |
| `chain_proposal_type` | crypto | 5,700 | publisher field | The message type inside the proposal transaction. Proposals with several kinds of message are left out. | 93% |
| `chain_vote_tally` | crypto | 3,726 | arithmetic | Computed from the on-chain tally under the rule in the question. Only proposals where the rule gives the outcome the chain recorded are used. | 99% |
| `chain_proposal_outcome` | crypto | 2,850 | later record | The final status recorded on chain after voting closed. | 82% |
| `cot_open_interest_check` | derivatives-commodities | 24,000 | injected error | CFTC Commitments of Traders figures; in half of them code changed one figure. | 61% |
| `cot_speculators_net_long` | derivatives-commodities | 24,000 | arithmetic | Comparison of two figures in the CFTC Commitments of Traders record shown. | 97% |
| `fcm_net_capital_check` | derivatives-commodities | 10,318 | injected error | Monthly CFTC reports of futures commission merchants; in half of them code changed one figure. | 68% |
| `auction_bid_to_cover` | fixed-income | 11,143 | arithmetic | Division of two figures in the Treasury auction record. | 26% |
| `treasury_security_type` | fixed-income | 11,154 | publisher field | The security type in the Treasury's auction record. The original term is left out, so a reopened bond has to be recognised from its dates and coupon. | 100% |
| `yield_curve_inverted` | fixed-income | 1,998 | arithmetic | Comparison of the yields in the Treasury's daily par yield curve. | 90% |
| `fund_holding_asset_class` | funds | 20,546 | publisher field | The asset category on the fund's Form N-PORT. | 68% |
| `money_fund_holding_category` | funds | 24,000 | publisher field | The investment category on Form N-MFP. | 87% |
| `prospectus_section` | funds | 24,000 | publisher field | The XBRL block the fund filed the text under. | 100% |
| `fund_fee_table_check` | funds | 24,000 | injected error | Fee tables tagged in XBRL by the fund; in half of them code changed one line. | 60% |
| `form_d_amounts_check` | private-markets | 24,000 | injected error | Form D notices filed with the SEC; in half of them code changed one amount. | 68% |
| `private_issuer_industry` | private-markets | 24,000 | publisher field | The industry group ticked on Form D. Related boxes are merged; 'other' boxes are left out. | 70% |
| `bdc_loan_marked_below_90` | private-markets | 17,129 | arithmetic | Fair value divided by cost, from the lender's own XBRL schedule of investments. | 84% |
| `short_interest_percent_check` | public-markets | 24,000 | injected error | ASIC daily short position reports; in half of them code changed the percentage or one count. | 74% |
| `fails_to_deliver_value` | public-markets | 23,164 | arithmetic | Product of the two figures in the SEC's fails-to-deliver file. | 99% |
| `pension_plan_accounts_check` | pensions | 24,000 | injected error | Schedule H of Form 5500 as filed with the Department of Labor; in half of them code changed one amount. | 65% |
| `pension_funding_status` | pensions | 5,989 | arithmetic | Assets divided by liabilities, checked against the ratio the plan reported. | 86% |
| `proxy_proposal_sponsor` | pensions | 2,120 | publisher field | The proponent field in the New York City Comptroller's proxy voting record. | 80% |
| `proxy_vote_cast` | pensions | 24,000 | later record | The vote instruction in the Comptroller's record, cast after the proposal was published. | 73% |
| `rule_action_type` | regulation | 5,093 | publisher field | The ACTION line of the Federal Register document, which is removed from the text shown. | 93% |
| `notice_issuing_agency` | regulation | 24,000 | publisher field | The agency on the Federal Register record. Agency names and acronyms are removed from the text shown. | 66% |
| `regulation_heading_match` | regulation | 15,340 | publisher field | The section heading in the eCFR. Wrong options are headings from the same CFR part or the nearest parts. | 64% |
| `amendment_applied` | regulation | 13,490 | injected error | The instruction is written by code from a paragraph of the CFR and applied by code. In half of the items code then puts in one error: the change is not made, made in the wrong place, made with a wrong word or number, or a second change is added. | 51% |
| `bill_policy_area` | politics-influence | 24,000 | publisher field | The policy area that Congressional Research Service legislative analysts assigned on congress.gov. | 79% |
| `roll_call_result` | politics-influence | 17,480 | arithmetic | Computed from the party tallies and required to agree with the result the House Clerk recorded. The totals are left out. | 99% |
| `mp_interest_category` | politics-influence | 6,621 | publisher field | The register category. | 80% |
| `bank_enforcement_type` | enforcement-legal | 2,432 | publisher field | The action type in the Comptroller of the Currency's enforcement search. | 98% |
| `doj_case_topic` | enforcement-legal | 15,791 | publisher field | The topic tag on justice.gov. | 92% |
| `sanctions_alias_match` | enforcement-legal | 22,573 | publisher field | The alias table of the OFAC sanctions list. Negatives pair a party with the alias of another listed party that shares a word or a spelling with it. | 60% |
| `lei_checksum` | entities-ownership | 12,000 | arithmetic | ISO 7064 mod 97-10, computed. Half are identifiers from the GLEIF file; in the other half code changed one or two characters. | 53% |
| `entity_other_name_match` | entities-ownership | 21,407 | publisher field | The other-name fields of the GLEIF record. Negatives take the other name of a different entity in the same country that shares a word with it. | 60% |
| `company_sector_from_name` | entities-ownership | 24,000 | publisher field | The company's own SIC 2007 code at Companies House, grouped into sections. Many names say little, so this family has a low ceiling. | 41% |
| `occupation_for_duties` | households-labor | 5,118 | publisher field | The title of the occupation in the Department of Labor's wage file. Wrong options are occupations of the same major group. | 64% |
| `prevailing_wage_level` | households-labor | 16,000 | arithmetic | Comparison with the four published wage levels. The levels come from the Department of Labor; the offer is drawn by code, sometimes as an annual salary for 2,080 hours. | 91% |
| `storm_event_type` | insurance | 24,000 | publisher field | The event type in the NOAA Storm Events Database. | 86% |
| `storm_casualties_reported` | insurance | 6,498 | publisher field | The death and injury counts in the NOAA Storm Events Database. | 93% |
| `disaster_damage_category` | insurance | 24,000 | publisher field | The damage category code on the FEMA project record. | 82% |
| `disaster_federal_share` | insurance | 16,000 | arithmetic | Federal share obligated divided by project amount on the FEMA record. | 98% |
| `indicator_for_definition` | macro | 3,744 | publisher field | The indicator name in World Development Indicators metadata. Wrong options come from the same topic. | 76% |
| `largest_change_in_series` | macro | 20,000 | arithmetic | Largest year-on-year difference in the World Development Indicators values shown. | 9% |
| `country_income_group` | macro | 1,677 | publisher field | The income group in the World Bank country file. The country's name is withheld. | 76% |
| `audit_finding_requirement` | public-finance | 24,000 | publisher field | The compliance requirement code the auditor entered on the federal audit form. | 91% |
| `audit_material_weakness` | public-finance | 24,000 | publisher field | The auditor's check boxes on the federal audit form. The two terms are masked in the text. | 71% |
| `audit_questioned_costs` | public-finance | 24,000 | publisher field | The questioned costs box on the federal audit form. | 84% |
| `grant_activity_category` | public-finance | 24,000 | publisher field | The category code on grants.gov. Opportunities with more than one code are left out. | 87% |
| `contract_goods_works_services` | public-finance | 24,000 | publisher field | The main procurement category on the UK government notice. | 84% |
| `charity_purpose` | public-finance | 24,000 | publisher field | The 'what the charity does' classification in the Charity Commission register. Charities with more than one purpose are left out. | 86% |
| `nonprofit_return_check` | public-finance | 23,939 | injected error | IRS Form 990 figures as filed; in half of them code changed one figure. | 62% |
| `loan_within_conforming_limit` | real-estate | 22,515 | arithmetic | Comparison with the FHFA limit for the county and number of units. The limits are published; the loan amount is drawn by code. | 99% |
| `assessment_ratio_check` | real-estate | 24,000 | injected error | Connecticut property sale records; in half of them code changed the ratio or one amount. | 73% |
| `retracted_paper_field` | research-text | 24,000 | publisher field | The subject code in the Retraction Watch database. Papers coded in more than one field are left out. | 87% |
| `tariff_heading` | trade-supply-chain | 18,806 | publisher field | The position of the line in the US Harmonized Tariff Schedule. Wrong options are headings of the same chapter. | 50% |
| `import_code_industry` | trade-supply-chain | 16,661 | publisher field | The NAICS code the Census Bureau assigns to the import code. | 91% |
| `research_award_directorate` | venture-innovation | 24,000 | publisher field | The directorate on the NSF award record. | 85% |
| `small_business_award_agency` | venture-innovation | 19,434 | publisher field | The agency on the SBIR/STTR award record. Agency names and acronyms are masked. | 77% |
| `device_recall_severity` | venture-innovation | 4,278 | later record | The FDA's classification, made after the firm started the recall. | 70% |
| `drug_recall_severity` | venture-innovation | 4,519 | later record | The FDA's classification, made after the firm started the recall. | 73% |
| `mine_accident_class` | esg-climate | 20,000 | publisher field | The accident classification on the MSHA report. | 79% |
| `mine_injury_severity` | esg-climate | 20,000 | later record | The degree of injury on the MSHA record, settled once lost days were known. | 62% |
| `vehicle_complaint_component` | esg-climate | 5,387 | publisher field | The component field of the NHTSA complaint. Complaints filed under more than one component are left out. | 85% |
| `vehicle_recall_component` | esg-climate | 15,376 | publisher field | The component name on the NHTSA recall campaign. | 89% |
| `emissions_allowances_surrendered` | esg-climate | 8,444 | arithmetic | Comparison of two figures in the EU emissions trading log. All shortfalls are as published. | 73% |
| `real_nonprofit_return_error` | public-finance | 366 | arithmetic | IRS Form 990 figures exactly as filed. The returns that do not add up are the filers' own errors; each is paired with a return that does. | 50% |
| `real_balance_sheet_mismatch` | company-filings | 306 | arithmetic | Values exactly as the company tagged them in XBRL. The mismatches are the companies' own errors; each is paired with a filing that agrees. | 50% |
| `real_filing_error_term` | company-filings | 4,525 | later record | The one term for which a later filing by the same company reports a different value that makes the identity hold. | 23% |
| `real_cfr_amendment_error` | regulation | 380 | arithmetic | Errors found in the published Code of Federal Regulations, each paired with the corrected text. Code found them by applying the Federal Register instruction and comparing. The agency later corrected 74 of the 191; 114 were still in the published text when checked. Reviewed by AI systems and one sampled pass, not by lawyers. | 50% |

The cheap baseline is the best of: always the commonest answer, counting shared words, and a small classifier trained on the train split. Where it is near 100%, trained models can pass the family on surface patterns.

## The real errors

The `real_errors` config holds errors people or companies made in published records. It is for evaluation only.

- Balance sheets that do not balance and nonprofit returns that do not add up, exactly as filed. Each is paired with a filing that does.
- Filings with one wrong term, located by a later filing of the same company that reports a different value which makes the identity hold.
- Errors in the published Code of Federal Regulations, each paired with corrected text. Code found them by applying the Federal Register instruction.

**What "checked" means here.** The code checks cover every item. The regulation errors were also reviewed by AI systems, with one sampled manual pass. No panel of lawyers or accountants has read this set.

## Splits

A hash of the source document or entity decides the split, so no document sits in two splits. Generated items from documents in the real-error set are removed from train and validation. The build fails if a document is in two splits, if the same content and options appear in train and test, or if a label is not among the options.

## Next to earlier benchmarks

| Benchmark | Size | Domain |
|---|---|---|
| [TypedBench](https://arxiv.org/abs/2610.11392) | seven generators | templated tasks |
| [MMDM](https://arxiv.org/abs/2611.14309) | 5,448 items | general |
| [XDecideBench](https://arxiv.org/abs/2611.01370) | 153,875 questions | general, 122 languages |
| [OmniDecisionBench](https://arxiv.org/abs/2611.28924) | 192,975 items | general, multimodal |
| [FinDecisionMark](https://h2o.ai/blog/2026/findecisionmark), and its harder version | 2,605 and 7,228 items | finance; scores 27 models |
| [JevFinBench](https://arxiv.org/abs/2612.07148) | 47,264 test items | financial risk, 31 tasks |
| [EnvLoop Financial Decision Bench](https://huggingface.co/datasets/EnvLoop/financial-decision-bench) | 176,400 rows | finance, the same questions in three languages |
| InstinctBench | 1.4 million items | finance and regulated work, 92 kinds of decision, with the origin of every label |

"Largest" means the released benchmarks of this kind we could find and count in December 2026. JevFinBench also describes a larger training pool that is not part of its release.

Those benchmarks cover languages and media this one does not.

## Known limits

- Classes are balanced. Error rates and thresholds measured here do not carry over to a stream where one answer is rare. Check a threshold on your own data.
- A publisher's label is what the publisher filed. It is sometimes wrong or debatable: recall severity, audit findings and accident classes include cases where a careful reader would disagree.
- Some families can be solved exactly by a few lines of code. They are here to measure whether a model can, not to suggest it should.
- In the injected-error families changed numbers are drawn from the passage or nearby values. In `claim_vs_prospectus` a trained word model reaches 63%, because round legal numbers are more often the true ones.
- Public records may be in a model's training data. Company names are shown where the task needs them.
- About 40 items per family on the leaderboard gives an interval of roughly 15 points either way for one family. Use the wider test split to compare models on one family.
- Mostly US records, in English.

## People named in the records

Press releases, court complaints, sanctions entries and registers name people, as published by the authority. Some records keep a contact telephone number or email address that was printed in them. A person named in a charge or complaint is presumed innocent until proven guilty. Do not use this dataset to make decisions about any person.

## Sources and licences

The rows come from [naturalinc/open-financial-data](https://huggingface.co/datasets/naturalinc/open-financial-data) at one pinned revision. InstinctBench is free and open source: the code is Apache 2.0, and the questions, labels and model results are CC BY 4.0. The rights in each source record stay with its publisher. Values were changed only where `label_origin` is `injected_error`, and numbers may be reprinted in another format. One family, `pension_funding_status`, may be used for non-commercial purposes only, with credit to Public Plans Data: leave it out of any commercial use. Corrections to any licence are welcome: open a discussion on this dataset.

| Source | Publisher | Terms |
|---|---|---|
| `asic-short-position-reports` | Australian Securities and Investments Commission | [CC BY 4.0](https://www.asic.gov.au/about-asic/dealing-with-asic/copyright-and-linking-to-our-websites) |
| `census-trade-code-schedules` | US Census Bureau | [US government work](https://www.census.gov/about/policies/open-gov/open-data.html) |
| `cfpb-consumer-complaints` | Consumer Financial Protection Bureau | [CC0 1.0](https://www.consumerfinance.gov/data-research/consumer-complaints/) |
| `cftc-commitments-of-traders` | Commodity Futures Trading Commission | [US government work](https://www.cftc.gov/webpolicy/index.htm) |
| `cftc-fcm-financial-data` | Commodity Futures Trading Commission | [US government work](https://www.cftc.gov/webpolicy/index.htm) |
| `congress-gov-bills` | US Government Publishing Office, Library of Congress | [US government work](https://www.govinfo.gov/about/policies) |
| `connecticut-real-estate-sales` | Connecticut Office of Policy and Management | [State open data terms](https://data.ct.gov/stories/s/Terms-of-Use/6n5s-jxaf) |
| `cosmos-chain-governance-proposals` | Cosmos SDK chains, on-chain records | [Public chain data; proposal text belongs to its proposers](https://cosmos.directory/) |
| `doj-press-releases` | US Department of Justice | [US government work](https://www.justice.gov/legalpolicies) |
| `dol-form-5500-schedules` | US Department of Labor | [US government work](https://www.dol.gov/general/aboutdol/copyright) |
| `dol-oflc-prevailing-wage-data` | US Department of Labor | [US government work](https://www.dol.gov/general/aboutdol/copyright) |
| `ecfr` | Office of the Federal Register, GPO | [US government work](https://www.ecfr.gov/reader-aids/using-ecfr/ecfr-developer-resources) |
| `eu-ets-eutl` | European Commission, EU ETS Union Registry | [CC BY 4.0, changes made](https://commission.europa.eu/legal-notice_en) |
| `fdic-bankfind-financials` | Federal Deposit Insurance Corporation | [US government work](https://www.fdic.gov/about/website-policies) |
| `fdic-failed-banks` | Federal Deposit Insurance Corporation | [US government work](https://www.fdic.gov/about/website-policies) |
| `fed-board-feds-working-papers` | Federal Reserve Board | [US government work; views are the authors' own; a minority have outside co-authors](https://www.federalreserve.gov/disclaimer.htm) |
| `fed-board-press-releases` | Federal Reserve Board | [US government work](https://www.federalreserve.gov/disclaimer.htm) |
| `fed-crisis-facility-transactions` | Federal Reserve Board | [US government work](https://www.federalreserve.gov/disclaimer.htm) |
| `fed-mdrm-data-dictionary` | Federal Reserve Board | [US government work](https://www.federalreserve.gov/disclaimer.htm) |
| `federal-audit-clearinghouse` | US General Services Administration | [US government work](https://www.fac.gov/data/) |
| `federal-register` | US National Archives | [US government work](https://www.federalregister.gov/reader-aids/developer-resources) |
| `fhfa-conforming-loan-limits` | Federal Housing Finance Agency | [US government work](https://www.fhfa.gov/about/fhfa-policies) |
| `fomc-documents` | Federal Reserve Board | [US government work](https://www.federalreserve.gov/disclaimer.htm) |
| `gleif-lei` | Global Legal Entity Identifier Foundation | [CC0 1.0](https://www.gleif.org/en/meta/lei-data-terms-of-use) |
| `grants-gov-opportunities` | US Department of Health and Human Services, Grants.gov | [US government work](https://www.grants.gov/connect/terms-of-use) |
| `house-clerk-roll-call-votes` | Clerk of the US House of Representatives | [US government work, no licence stated](https://clerk.house.gov/Votes) |
| `irs-form-990` | US Internal Revenue Service | [US government work](https://www.irs.gov/charities-non-profits/form-990-series-downloads) |
| `msha-open-government-data` | US Mine Safety and Health Administration | [US government work](https://www.dol.gov/general/aboutdol/copyright) |
| `nhtsa-complaints-recalls` | US National Highway Traffic Safety Administration | [US government work](https://www.nhtsa.gov/about-nhtsa/privacy-policy) |
| `noaa-storm-events` | NOAA National Centers for Environmental Information | [US government work](https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/README) |
| `nsf-awards` | US National Science Foundation | [US government work](https://www.nsf.gov/policies/) |
| `nyc-comptroller-pension-holdings` | New York City Comptroller | [NYC Open Data terms](https://opendata.cityofnewyork.us/overview/) |
| `occ-enforcement-actions` | Office of the Comptroller of the Currency | [US government work](https://www.occ.gov/about/policies/web-privacy-policy.html) |
| `ofac-sdn` | US Treasury, Office of Foreign Assets Control | [US government work](https://ofac.treasury.gov/faqs/topic/1601) |
| `openfda-device-bulk` | US Food and Drug Administration | [CC0 1.0](https://open.fda.gov/license/) |
| `openfda-drug-bulk` | US Food and Drug Administration | [CC0 1.0](https://open.fda.gov/license/) |
| `openfema-public-assistance-projects` | FEMA, OpenFEMA | [OpenFEMA terms (notice below)](https://www.fema.gov/about/openfema/terms-conditions) |
| `public-plans-database` | Center for Retirement Research at Boston College, MissionSquare, NASRA, GFOA | [Non-commercial use only, with full credit](https://publicplansdata.org/terms-of-use) |
| `retraction-watch-database` | Crossref, Retraction Watch | [CC0 1.0](https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/) |
| `sba-7a-504-loans` | US Small Business Administration | [US government work](https://data.sba.gov/dataset/7a-504-foia) |
| `sbir-sttr-awards` | US Small Business Administration | [US government data](https://www.sbir.gov/data-resources) |
| `sec-bdc-data-sets` | US Securities and Exchange Commission | [US government work](https://www.sec.gov/about/privacy-information#dissemination) |
| `sec-fails-to-deliver` | US Securities and Exchange Commission | [US government work](https://www.sec.gov/about/privacy-information#dissemination) |
| `sec-financial-statement-data-sets` | US Securities and Exchange Commission | [SEC reuse policy, cite the SEC](https://www.sec.gov/about/privacy-information) |
| `sec-form-d-data-sets` | US Securities and Exchange Commission | [US government work](https://www.sec.gov/about/privacy-information#dissemination) |
| `sec-insider-transactions-data-sets` | US Securities and Exchange Commission | [SEC reuse policy, cite the SEC](https://www.sec.gov/about/privacy-information) |
| `sec-litigation-releases` | US Securities and Exchange Commission | [US government work](https://www.sec.gov/about/privacy-information#copyright) |
| `sec-mutual-fund-prospectus-data` | US Securities and Exchange Commission | [Public filings, SEC reuse policy](https://www.sec.gov/about/privacy-information#dissemination) |
| `sec-nmfp-data-sets` | US Securities and Exchange Commission | [US government work](https://www.sec.gov/about/privacy-information#dissemination) |
| `sec-nport-data-sets` | US Securities and Exchange Commission | [US government work](https://www.sec.gov/about/privacy-information#dissemination) |
| `treasury-fiscal-data` | US Treasury, Bureau of the Fiscal Service | [Fiscal Data open licence](https://fiscaldata.treasury.gov/about-us/) |
| `treasury-yield-curves` | US Treasury | [US government work](https://home.treasury.gov/) |
| `uk-charity-commission-register` | Charity Commission for England and Wales | [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/) |
| `uk-companies-house-bulk` | Companies House | [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/) |
| `uk-contracts-finder-find-a-tender` | UK Cabinet Office | [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/) |
| `uk-parliament-register-of-interests` | UK Parliament | [Open Parliament Licence v3.0](https://www.parliament.uk/site-information/copyright-parliament/open-parliament-licence/) |
| `usitc-hts-schedule` | US International Trade Commission | [US government work](https://www.usitc.gov/policies/) |
| `world-bank-wdi` | The World Bank | [CC BY 4.0, changes made](https://www.worldbank.org/en/about/legal/terms-of-use-for-datasets) |

- Contains public sector information licensed under the Open Government Licence v3.0, and Parliamentary information licensed under the Open Parliament Licence v3.0.
- This product uses the Federal Emergency Management Agency's OpenFEMA API, but is not endorsed by FEMA.
- Public Plans Data, non-commercial use only: © 2026 Trustees of Boston College, Center for Retirement Research; MissionSquare Research Institute, National Association of State Retirement Administrators, and the Government Finance Officers Association.
- No agency listed here endorses this dataset.
