# Every kind of decision

[← Back to the dataset card](https://huggingface.co/datasets/naturalinc/instinctbench)

The 495 kinds, by area. The same table is in [`index/families.jsonl`](https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/index/families.jsonl), with more columns.

The simple baseline is the best of three: always giving the commonest answer, counting shared words, and a small classifier trained on the train split. Where it is near 100%, a trained model can pass on surface patterns.

## Finance: Banking

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `bank_item_for_definition` | Map a bank's data field to the regulatory report item | 23,993 | The item name the Federal Reserve's data dictionary (MDRM) gives for the definition. Wrong options are items of the same report form. | 91% | 93% | 72% |
| `bank_balance_sheet_check` | Accept or reject an extracted balance sheet | 24,000 | FDIC BankFind year-end figures. Half are shown as published; in the other half code changed one figure. Only reports whose published figures balance are used. | 82% | 100% | 76% |
| `bank_fails_within_two_years` | Flag counterparties for credit review | 3,440 | The FDIC list of failed banks, joined by certificate number. The bank's name is withheld so the answer cannot be recalled. | 87% | 89% | 92% |
| `bank_highest_capital_ratio` | Rank institutions on a ratio not in the data | 16,000 | Equity divided by assets, computed from the FDIC figures shown. | 78% | 100% | 27% |

## Finance: Central banks & monetary policy

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `fed_document_type` | Route an archive page to the right collection | 24,000 | The document series under which the Board of Governors published the file. | 67% | 75% | 93% |
| `fed_release_topic` | Route a regulator's release to a desk | 4,332 | The press release category on federalreserve.gov. | 94% | 95% | 98% |
| `discount_window_record_check` | Validate a loan tape | 24,000 | Federal Reserve discount window loan records. In half of them code moved one date or changed the term. | 90% | 100% | 87% |
| `claim_vs_fed_document` | Check a generated sentence against its source before it is used | 15,103 | Federal Open Market Committee documents. Half of the statements are a sentence of the passage; in the other half code replaced one number, often with another number from the same passage. In both halves code may print numbers and dates in another form ($2 million for $2,000,000). | 96% | 100% | 52% |

## Finance: Company filings & registries

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `xbrl_tag_for_definition` | Tag a reported figure | 4,584 | The element whose documentation text this is in the FASB US GAAP taxonomy. Wrong options are elements with overlapping names. | 91% | 91% | 50% |
| `xbrl_debit_or_credit` | Set the sign of an extracted figure | 4,188 | The balance attribute in the FASB US GAAP taxonomy. | 74% | 77% | 85% |
| `line_item_statement` | Place an extracted line item | 19,667 | The statement code of the line in the company's own XBRL presentation. Labels that companies place on more than one statement are left out. | 78% | 85% | 81% |
| `line_item_tag` | Tag a reported figure | 23,700 | The company's own XBRL tag for the line. Wrong options are other tags on the same statement of the same filing. | 90% | 92% | 66% |
| `filing_totals_check` | Accept or reject figures extracted from a filing | 23,685 | Figures the company tagged in XBRL. Only sets whose published figures satisfy the relations are used; in half of them code changed one figure. | 68% | 100% | 57% |
| `filing_which_figure_is_wrong` | Send the right cell back for re-keying | 15,952 | Figures the company tagged in XBRL, one of them changed by code. Only the changes that the two relations pin to one figure or one pair are used; options are figures the relations can separate. | 58% | 99% | 53% |
| `insider_transaction_code` | Separate signal trades from tax withholding | 23,994 | The transaction code box of the filed form. | 70% | 75% | 81% |
| `real_balance_sheet_mismatch` | Accept or reject a filed statement | 306 | Values exactly as the company tagged them in XBRL. The mismatches are the companies' own errors; each is paired with a filing that agrees. | 100% | 100% | 50% |
| `real_filing_error_term` | Pick the figure to check against the filing | 4,525 | The one term for which a later filing by the same company reports a different value that makes the identity hold. This shows which term the company changed, not why it changed it. | 27% | 67% | 23% |

## Finance: Credit & lending

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `complaint_product` | Route a complaint | 193 | The product the consumer selected on the CFPB complaint form. Only issue and sub-issue pairs that occur under one product are used. | 78% | 76% | 91% |
| `sba_loan_charged_off` | Triage applications for manual underwriting | 14,120 | The final loan status in the SBA's 7(a) file, recorded years after approval. Borrower and lender names are withheld. The loan term is left out because the SBA file rewrites it after a default, which would give the answer away. | 56% | 55% | 57% |
| `sba_guarantee_within_cap` | Apply a policy limit | 21,089 | Guaranteed amount divided by approved amount, computed from the SBA record and compared with the limit in the question. | 81% | 100% | 94% |

## Finance: Crypto & digital assets

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `chain_proposal_type` | Decide which proposals need a security review | 5,697 | The message type inside the proposal transaction. Proposals with several kinds of message are left out. | 84% | 86% | 93% |
| `chain_vote_tally` | Compute an outcome from a tally | 3,726 | Computed from the on-chain tally under the rule in the question. Only proposals where the rule gives the outcome the chain recorded are used. | 99% | 100% | 99% |
| `chain_proposal_outcome` | Anticipate a governance outcome | 2,850 | The final status recorded on chain after voting closed. | 53% | 76% | 82% |

## Finance: Derivatives, commodities & energy

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `cot_open_interest_check` | Validate a market data load | 24,000 | CFTC Commitments of Traders figures; in half of them code changed one figure. | 58% | 100% | 61% |
| `cot_speculators_net_long` | Read a position off a table | 24,000 | Comparison of two figures in the CFTC Commitments of Traders record shown. | 100% | 100% | 97% |
| `fcm_net_capital_check` | Validate a regulatory return | 10,318 | Monthly CFTC reports of futures commission merchants; in half of them code changed one figure. | 81% | 99% | 68% |

## Finance: Enforcement, sanctions & courts

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `claim_vs_sec_complaint` | Check a generated sentence against its source before it is used | 11,835 | SEC complaints, orders and judgments. Half of the statements are a sentence of the passage; in the other half code replaced one number, often with another number from the same passage. In both halves code may print numbers and dates in another form ($2 million for $2,000,000). | 96% | 99% | 51% |
| `claim_vs_doj_release` | Check a generated sentence against its source before it is used | 24,000 | US Department of Justice press releases. Half of the statements are a sentence of the passage; in the other half code replaced one number, often with another number from the same passage. In both halves code may print numbers and dates in another form ($2 million for $2,000,000). | 99% | 100% | 52% |
| `bank_enforcement_type` | Classify a regulator's document | 2,432 | The action type in the Comptroller of the Currency's enforcement search. | 92% | 92% | 98% |
| `doj_case_topic` | Classify adverse news | 15,790 | The topic tag on justice.gov. | 85% | 86% | 92% |
| `sanctions_alias_match` | Clear or escalate a screening hit | 22,573 | The alias table of the OFAC sanctions list. Negatives pair a party with the alias of another listed party that shares a word or a spelling with it. | 63% | 59% | 60% |

## Finance: Entities, ownership & governance

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `lei_checksum` | Validate an identifier | 12,000 | ISO 7064 mod 97-10, computed. Half are identifiers from the GLEIF file; in the other half code changed one or two characters. | 53% | 90% | 53% |
| `entity_other_name_match` | Resolve two records to one entity | 21,407 | The other-name fields of the GLEIF record. Negatives take the other name of a different entity in the same country that shares a word with it. | 67% | 78% | 60% |
| `company_sector_from_name` | Enrich a customer record | 24,000 | The company's own SIC 2007 code at Companies House, grouped into sections. Many names say little, so this family has a low ceiling. | 53% | 59% | 41% |

## Finance: ESG, climate & environment

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `mine_accident_class` | Code a safety incident | 20,000 | The accident classification on the MSHA report. | 71% | 74% | 79% |
| `mine_injury_severity` | Set a reserve from a first report | 20,000 | The degree of injury on the MSHA record, settled once lost days were known. | 63% | 67% | 62% |
| `vehicle_complaint_component` | Route a product complaint | 5,387 | The component field of the NHTSA complaint. Complaints filed under more than one component are left out. | 88% | 92% | 85% |
| `vehicle_recall_component` | Match a defect to a supplier | 15,375 | The component name on the NHTSA recall campaign. | 90% | 92% | 90% |
| `emissions_allowances_surrendered` | Check a compliance obligation | 8,444 | Comparison of two figures in the EU emissions trading log. All shortfalls are as published. | 100% | 100% | 73% |

## Finance: Fixed income & securitization

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `auction_bid_to_cover` | Compute a figure the record leaves out | 11,143 | Division of two figures in the Treasury auction record. | 56% | 100% | 26% |
| `treasury_security_type` | Classify a holding | 11,154 | The security type in the Treasury's auction record. The original term is left out, so a reopened bond has to be recognised from its dates and coupon. | 99% | 100% | 100% |
| `yield_curve_inverted` | Trigger a market rule | 1,998 | Comparison of the yields in the Treasury's daily par yield curve. | 67% | 100% | 90% |

## Finance: Funds & asset management

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `claim_vs_prospectus` | Check a generated sentence against its source before it is used | 14,252 | Mutual fund prospectus text filed with the SEC. Half of the statements are a sentence of the passage; in the other half code replaced one number, often with another number from the same passage. In both halves code may print numbers and dates in another form ($2 million for $2,000,000). | 99% | 100% | 60% |
| `fund_holding_asset_class` | Classify a holding from its name | 4,831 | The asset category on the fund's Form N-PORT. | 66% | 68% | 44% |
| `money_fund_holding_category` | Classify a holding from its name | 16,297 | The investment category on Form N-MFP. | 67% | 73% | 86% |
| `prospectus_section` | Segment a long document | 15,847 | The XBRL block the fund filed the text under. | 99% | 100% | 99% |
| `fund_fee_table_check` | Check a fee table before publication | 18,977 | Fee tables tagged in XBRL by the fund; in half of them code changed one line. | 65% | 100% | 61% |

## Finance: Households, labor & consumers

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `occupation_for_duties` | Assign an occupation code | 5,118 | The title of the occupation in the Department of Labor's wage file. Wrong options are occupations of the same major group. | 99% | 99% | 64% |
| `prevailing_wage_level` | Check an offer against a wage floor | 16,000 | Comparison with the four published wage levels. The levels come from the Department of Labor; the offer is drawn by code, sometimes as an annual salary for 2,080 hours. | 63% | 100% | 91% |

## Finance: Insurance

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `storm_event_type` | Assign a cause of loss | 24,000 | The event type in the NOAA Storm Events Database. | 86% | 87% | 86% |
| `storm_casualties_reported` | Flag a claim for special handling | 6,498 | The death and injury counts in the NOAA Storm Events Database. | 97% | 97% | 93% |
| `disaster_damage_category` | Assign a claim category | 24,000 | The damage category code on the FEMA project record. | 81% | 87% | 82% |
| `disaster_federal_share` | Recover a rate from two amounts | 16,000 | Federal share obligated divided by project amount on the FEMA record. | 100% | 100% | 98% |

## Finance: Macro & national statistics

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `indicator_for_definition` | Find the right series | 3,744 | The indicator name in World Development Indicators metadata. Wrong options come from the same topic. | 97% | 98% | 76% |
| `largest_change_in_series` | Find an event in a series | 20,000 | Largest year-on-year difference in the World Development Indicators values shown. | 83% | 100% | 9% |
| `country_income_group` | Band a country | 1,677 | The income group in the World Bank country file. The country's name is withheld. | 67% | 65% | 76% |

## Finance: Pensions & retirement

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `pension_plan_accounts_check` | Validate a filing before it goes in | 24,000 | Schedule H of Form 5500 as filed with the Department of Labor; in half of them code changed one amount. | 86% | 100% | 65% |
| `pension_funding_status` | Band plans by funding | 5,989 | Assets divided by liabilities, checked against the ratio the plan reported. | 80% | 100% | 86% |
| `proxy_proposal_sponsor` | Route a ballot item | 2,120 | The proponent field in the New York City Comptroller's proxy voting record. | 76% | 81% | 80% |
| `proxy_vote_cast` | Predict a policy decision | 24,000 | The vote instruction in the Comptroller's record, cast after the proposal was published. | 48% | 51% | 73% |

## Finance: Politics, lobbying & public opinion

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `bill_policy_area` | Route a bill to a policy desk | 23,999 | The policy area that Congressional Research Service legislative analysts assigned on congress.gov. | 78% | 81% | 79% |
| `roll_call_result` | Compute an outcome from a tally | 17,480 | Computed from the party tallies and required to agree with the result the House Clerk recorded. The totals are left out. | 91% | 100% | 99% |
| `mp_interest_category` | Classify a conflict-of-interest disclosure | 6,621 | The register category. | 71% | 85% | 80% |

## Finance: Private markets

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `form_d_amounts_check` | Validate a filing before it goes in | 22,929 | Form D notices filed with the SEC; in half of them code changed one amount. | 90% | 100% | 69% |
| `private_issuer_industry` | Classify a private company from its name | 22,847 | The industry group ticked on Form D. Related boxes are merged; 'other' boxes are left out. | 75% | 77% | 71% |
| `bdc_loan_marked_below_90` | Build a watch list | 5,923 | Fair value divided by cost, from the lender's own XBRL schedule of investments. | 91% | 100% | 76% |

## Finance: Public finance, tax & spending

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `audit_finding_requirement` | Route an audit finding | 23,993 | The compliance requirement code the auditor entered on the federal audit form. | 88% | 91% | 91% |
| `audit_material_weakness` | Grade the severity of a finding | 23,996 | The auditor's check boxes on the federal audit form. The two terms are masked in the text. | 53% | 66% | 71% |
| `audit_questioned_costs` | Find money at risk | 23,991 | The questioned costs box on the federal audit form. | 86% | 88% | 85% |
| `grant_activity_category` | Match an opportunity to a programme | 23,982 | The category code on grants.gov. Opportunities with more than one code are left out. | 66% | 69% | 87% |
| `contract_goods_works_services` | Apply the right procurement threshold | 24,000 | The main procurement category on the UK government notice. | 91% | 92% | 84% |
| `charity_purpose` | Classify a donee | 23,958 | The 'what the charity does' classification in the Charity Commission register. Charities with more than one purpose are left out. | 87% | 83% | 86% |
| `nonprofit_return_check` | Accept or reject an extracted return | 23,939 | IRS Form 990 figures as filed; in half of them code changed one figure. | 87% | 100% | 62% |
| `real_nonprofit_return_error` | Accept or reject a filed return | 366 | IRS Form 990 figures exactly as filed. The returns that do not add up are the filers' own errors; each is paired with a return that does. | 85% | 100% | 50% |

## Finance: Public markets & trading

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `short_interest_percent_check` | Check a derived figure | 23,995 | ASIC daily short position reports; in half of them code changed the percentage or one count. | 58% | 99% | 74% |
| `fails_to_deliver_value` | Apply a value threshold | 23,164 | Product of the two figures in the SEC's fails-to-deliver file. | 80% | 100% | 99% |

## Finance: Real estate & housing

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `loan_within_conforming_limit` | Apply an eligibility rule from a table | 22,515 | Comparison with the FHFA limit for the county and number of units. The limits are published; the loan amount is drawn by code. | 97% | 100% | 99% |
| `assessment_ratio_check` | Check a derived figure | 23,999 | Connecticut property sale records; in half of them code changed the ratio or one amount. | 71% | 100% | 73% |

## Finance: Laws, rules & rulemaking

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `claim_vs_regulation` | Check a generated sentence against its source before it is used | 15,857 | Sections of the Code of Federal Regulations. Half of the statements are a sentence of the passage; in the other half code replaced one number, often with another number from the same passage. In both halves code may print numbers and dates in another form ($2 million for $2,000,000). | 98% | 100% | 51% |
| `rule_action_type` | Decide whether a rule already binds | 5,073 | The ACTION line of the Federal Register document, which is removed from the text shown. | 94% | 96% | 93% |
| `notice_issuing_agency` | Route a notice to an owner | 23,828 | The agency on the Federal Register record. Agency names and acronyms are removed from the text shown. | 99% | 99% | 66% |
| `regulation_heading_match` | Find the governing section | 15,307 | The section heading in the eCFR. Wrong options are headings from the same CFR part or the nearest parts. | 96% | 96% | 64% |
| `amendment_applied` | Check a consolidated legal text | 13,456 | The instruction is written by code from a paragraph of the CFR and applied by code. In half of the items code then puts in one error: the change is not made, made in the wrong place, made with a wrong word or number, or a second change is added. | 66% | 99% | 51% |
| `real_cfr_amendment_error` | Check a consolidated legal text | 380 | Errors found in the published Code of Federal Regulations, each paired with the corrected text. Code found them by applying the Federal Register instruction and comparing. Of the 190 cases, the agency later corrected 74, and 113 were still in the published text when checked. Reviewed by AI systems, including the agent that built the set, not by lawyers. | 83% | 95% | 50% |

## Finance: Research, news & financial text

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `claim_vs_fed_paper` | Check a generated sentence against its source before it is used | 6,066 | Federal Reserve Board working papers. Half of the statements are a sentence of the passage; in the other half code replaced one number, often with another number from the same passage. In both halves code may print numbers and dates in another form ($2 million for $2,000,000). | 97% | 99% | 50% |
| `retracted_paper_field` | Route a document by subject | 24,000 | The subject code in the Retraction Watch database. Papers coded in more than one field are left out. | 77% | 76% | 87% |

## Finance: Trade & supply chains

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `tariff_heading` | Classify goods for customs | 18,806 | The position of the line in the US Harmonized Tariff Schedule. Wrong options are headings of the same chapter. | 78% | 84% | 50% |
| `import_code_industry` | Map trade lines to industries | 16,661 | The NAICS code the Census Bureau assigns to the import code. | 92% | 95% | 91% |

## Finance: Venture, startups & innovation

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `research_award_directorate` | Classify funded research | 23,962 | The directorate on the NSF award record. | 79% | 84% | 85% |
| `small_business_award_agency` | Match a technology to a buyer | 19,306 | The agency on the SBIR/STTR award record. Agency names and acronyms are masked. | 75% | 81% | 77% |
| `device_recall_severity` | Triage a product event before the regulator rules | 4,278 | The FDA's classification, made after the firm started the recall. | 65% | 70% | 70% |
| `drug_recall_severity` | Triage a product event before the regulator rules | 4,519 | The FDA's classification, made after the firm started the recall. | 52% | 59% | 73% |

## Accounting, audit & tax: Audit & assurance

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `audit_finding_part` | Draft and check audit findings in the standard five parts | 16,706 | The heading under which the auditors put the passage in the published single audit. The heading itself is removed. | 72% | 71% | 85% |
| `audit_finding_recommendation` | Match a recommendation to the finding it answers | 16,729 | The recommendation in the same published finding. The wrong options were made for other auditees of the same kind, on the same compliance requirement. Names of auditees are replaced. | 88% | 90% | 80% |
| `questioned_cost_amount` | Read the amount to recover from an audit finding, or ask for it because it is not stated | 1,351 | The one amount that the auditors call questioned costs in the published finding, on which the federal form also marks questioned costs. In about a quarter of the findings code removed every sentence with that amount, and the right answer is that the record does not say; the evidence holds the removed sentences. The wrong amounts all stand in the text shown. | 95% | 95% | 34% |
| `audit_finding_repeats` | Judge whether a corrective action will hold | 16,714 | The next year's single audit of the same auditee, which lists the earlier findings that each of its findings repeats. Findings are left out where that audit marks a repeat without saying which one. | 58% | 58% | 57% |

## Accounting, audit & tax: Bookkeeping & ledgers

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `payment_account_code` | Code a supplier invoice to the right expense account | 19,754 | The object account in the city's own ledger. The wrong options are other accounts of the same ledger, leaving out accounts that overlap with the right one. | 81% | 83% | 40% |
| `capital_or_operating` | Decide whether a purchase is capitalised or expensed | 5,364 | The object account in the city's own ledger: accounts 652000 to 654999 are capital outlay; the operating accounts used here are supplies, repairs, rentals and contracted services (631000 to 632999, 634000, 641000 to 643999, 646000 and 647000). Low-value equipment that the city only tracks (636000) is left out. The name of the fund is left out, because it often says capital projects. | 75% | 87% | 87% |
| `journal_entry_account` | Post a transaction to the right general ledger account | 3,379 | The account in the US Standard General Ledger's published entry for the transaction. The wrong options are accounts that the same guide uses on the same side of other entries. | 81% | 84% | 58% |

## Accounting, audit & tax: Government & nonprofit accounting

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `type_a_program_count` | Pick the programs that a single audit must test | 11,879 | Computed by code from the total and the spending of each program, as filed, under 2 CFR 200.518(b)(1) in the version for the fiscal year, printed in the content. A cluster counts as one program. Audits with loan programs are left out, because the rule treats them differently. | 44% | 99% | 81% |
| `real_type_a_threshold` | Check the program threshold in a single audit before it is filed | 5,000 | Forms as filed. The answer is no where the stated threshold differs from 2 CFR 200.518(b)(1), in the version for the fiscal year, by 1% or more. Smaller differences are left out, and so are thresholds between the rule's lowest figure and its figure for the auditee, because large loan programs can lower them. | 81% | 100% | 50% |
| `real_low_risk_claim` | Check a grantee's claim to low-risk status | 5,000 | Forms as filed, all with the low-risk box answered yes. The answer is no where an earlier audit on record has a material weakness in financial reporting, an opinion that is not unmodified, or a doubt about going concern. Late submission alone is not used, because extensions are not on record. | 91% | 100% | 50% |

## Accounting, audit & tax: Payables & receivables

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `po_invoice_mismatch` | Match an invoice to its purchase order before paying it | 13,704 | The orders are real. Code wrote the invoice from the order and, in four of five cases, changed one thing; the evidence records which. | 94% | 100% | 27% |
| `duplicate_payment` | Stop a duplicate supplier payment | 12,855 | Real payments to one supplier, with no invoice number that repeats. Code added one row to every list: either a second payment of an invoice in the list, its number written a little differently, or a further invoice for the same amount with its own number and date. The evidence records which. | 99% | 99% | 54% |
| `split_purchase` | Review purchasing card activity for split purchases | 15,357 | Computed by code from the rows shown, under the rule in the question. The purchases are real; the limit is set by code for each list and is not the state's own. | 60% | 97% | 61% |
| `card_merchant_category` | Categorise a card transaction for the expense ledger | 15,631 | The merchant category description in the state's card data, which comes from the card network. Categories that describe the same trade are joined, and vague ones ('not elsewhere classified' goods and services, direct marketing) are left out, as are purchases on Amazon and through a web shop service. | 57% | 65% | 36% |
| `payment_application` | Apply a payment to the invoices it covers | 14,611 | The vouchers that the city's record lists under the payment number; they add up to the payment to the cent. The other vouchers were settled by other payments to the same supplier. Every wrong option adds up to a different amount. | 61% | 100% | 21% |
| `invoice_line_check` | Check the arithmetic of a supplier invoice | 19,996 | Invoice lines whose published figures agree to the cent. In half of them code changed one figure; the evidence records which. | 56% | 95% | 55% |
| `invoice_paid_late` | Flag invoices that are likely to be paid late | 10,837 | The payment date in the city's own checkbook, dated after the invoice. The date itself is not shown. | 54% | 54% | 70% |

## Accounting, audit & tax: Payroll

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `federal_withholding` | Compute the tax withheld in a payroll run | 605 | Computed by code with Worksheet 1A of IRS Publication 15-T for 2027 (Form W-4 of 2020 or later, box in Step 2 not checked), whose steps and schedule are printed in the content. The code agrees with the publication's wage bracket tables. Pay is a yearly amount on a public payroll divided by the number of pay periods; the filing status is set by code. | 26% | 99% | 23% |
| `payroll_tax_check` | Check employee payroll taxes before a pay run | 12,000 | The right amounts are computed by code under the rates and the wage base of the year (IRS Publication 15), printed in the content. In half of the paychecks code put in one payroll mistake; the evidence records which. Pay is based on yearly amounts on a public payroll, some of them scaled up to reach the wage base. | 54% | 99% | 61% |

## Accounting, audit & tax: Tax

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `exempt_return_form` | Decide which return a client must file | 15,886 | Computed by code from the fields shown, under the IRS rule on which Form 990 to file: private foundations file 990-PF; others file 990-N up to $50,000 of gross receipts, 990-EZ below $200,000 of gross receipts and $500,000 of assets, and otherwise 990. Churches, supporting organizations and group returns, which have rules of their own, are left out. | 82% | 98% | 89% |
| `uk_tax_topic` | Route a tax question to the right team | 16,621 | The HMRC manual in which the section stands. The names of the taxes and their Acts are blanked, and so are section numbers. | 85% | 87% | 87% |
| `income_tax_on_wages` | Check the tax line of a simple return | 6,951 | Computed by code from the standard deduction and the rate schedule of Internal Revenue Code section 1(j) for the year, both printed in the content. The code gives the same tax as every cell of the IRS 2026 Tax Table. Wages are yearly pay on a public payroll, without the person; the filing status is set by code. The wrong options come from usual mistakes. | 38% | 100% | 23% |
| `depreciation_deduction` | Compute yearly tax depreciation for the asset register | 1,396 | Computed by code: cost times the percentage in IRS Publication 946, Table A-1 (half-year convention), whose columns are printed in the content. The cost comes from a real order line for goods; the property class and the years are set by code. The code gives the figures of the publication's own example. | 35% | 100% | 22% |
| `ruling_subject` | Find the tax issue in a client's question and file it under the right Code section | 2,325 | The subject is one that the IRS gave the document in its own index of written determinations. The wrong subjects belong to other rulings, under Code sections that neither this document's index entries nor the text shown mention. | 93% | 92% | 59% |

## Agriculture, food & restaurants: Food recalls & product safety

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `food_recall_severity` | Rank an incoming food recall by urgency before the regulator has classified it | 13,743 | The class the FDA gave the recall after the firm had started it (classification field and classification date of the enforcement report). | 64% | 64% | 69% |
| `recalled_lot_match` | Check stock on the shelf against a recall notice | 2,089 | The code on the package is either taken from the recall's own code list or changed by code in one or two characters so that it is not on the list. The change is recorded. | 100% | 100% | 54% |
| `france_recall_category` | File a French recall notice under the right product category | 6,234 | The product subcategory field of the recall notice on the French government's RappelConso site. | 72% | 75% | 85% |
| `recall_reached_state` | Tell a store chain whether a recall touches its states | 3,826 | Code looked up the state, by its name or postal code, in the distribution note of the FDA's enforcement report. Notes that speak of the whole country, of regions or of unnamed places are left out. | 100% | 100% | 66% |
| `food_product_industry_code` | Code a product by its name when an incident report comes in | 23,980 | The industry code that FDA staff gave the product in an adverse event report. Only products whose reports all carry the same code are used. | 81% | 82% | 74% |

## Agriculture, food & restaurants: Grain grading & livestock markets

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `grain_lot_grade` | Grade a lot of grain from its inspection factors | 1,573 | Computed by code from the lot's inspection factors and the grade limits in 7 CFR part 810. Lots whose printed grade disagrees with the factors are left out. | 90% | 100% | 69% |
| `grain_contract_spec` | Accept, reject or query a grain shipment against the contract | 15,000 | The inspection values are the USDA's; code wrote the contract limits near them and compared the two. Code removed one line from every record; in about a third of the items the contract needs it and nothing else fails. The removed line is recorded. | 79% | 100% | 40% |
| `cattle_average_price_check` | Check the average price in a cattle market report before a formula contract settles on it | 12,446 | USDA cattle price reports, where the total line equals the head-weighted average. In about half of them code changed the average price by at least $0.30; the change is recorded. | 54% | 100% | 52% |

## Agriculture, food & restaurants: Restaurant & kitchen inspections

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `kitchen_inspection_item` | Code an inspector's note to the right item of the food service form | 24,000 | The item number the Fulton County inspector filed the observation under. Section numbers are removed from the text. | 75% | 81% | 89% |
| `kitchen_score_check` | Check the score on an inspection sheet before it is published | 4,668 | King County's inspection sheets, where the listed points add up to the printed score. In about half of them code changed one of the two totals by 5 points; the change is recorded. | 55% | 99% | 63% |
| `kitchen_next_inspection` | Choose which kitchens to inspect first | 16,188 | The result King County recorded at the next routine inspection of the same kitchen. That inspection is not shown. | 67% | 68% | 73% |
| `kitchen_closed_by_inspector` | Tell which inspection findings mean an immediate closure | 5,360 | The action field of New York City's inspection record. | 77% | 84% | 91% |
| `kitchen_reinspection_grade` | Forecast which restaurants will not recover before the re-inspection | 11,587 | The grade New York City recorded at the re-inspection that followed. Re-inspections with a grade still pending are left out. | 35% | 42% | 66% |

## Agriculture, food & restaurants: Pesticides & residues

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `pesticide_signal_word` | Set storage and protective equipment for a pesticide before the label is at hand | 20,000 | The signal word code in the EPA's Pesticide Product Information System. | 57% | 66% | 69% |
| `pesticide_restricted_use` | Decide whether a farm supply counter may sell a product to a buyer without a licence | 3,652 | The restricted use flag in the EPA's Pesticide Product Information System, for products whose registration is active. | 83% | 86% | 86% |
| `pesticide_product_type` | File a pesticide by its ingredients in a farm's chemical register | 8,713 | The product type codes in the EPA's Pesticide Product Information System, for products whose codes all fall in one kind. | 80% | 84% | 70% |
| `residue_presumptive_violation` | Pick out laboratory results that need a call to the regulator | 13,172 | The annotation the USDA Pesticide Data Program gave the result (V: no tolerance, X: above the tolerance). The tolerance is not shown. | 58% | 75% | 84% |
| `organic_residue_limit` | Hold or release a lot offered as organic after a residue test | 24,000 | Computed by code from the residues the USDA Pesticide Data Program measured in the sample and the EPA tolerances in its reference tables (rule: 7 CFR 205.671). Some values are shown in parts per billion. | 60% | 100% | 89% |

## Construction, engineering & real estate: Bridges & dams

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `bridge_summary_checks` | Check the summary of a bridge inspection before it is filed, and notice when the record is incomplete | 24,000 | The federal rule applied to the ratings in the inventory; without changes it gives the published class for every bridge in the file. In half of the items code put another class in the summary. From some code took out one rating, and then worked out which classes the ratings that are left allow. | 88% | 100% | 48% |
| `bridge_falls_to_poor` | Choose which fair bridges to repair before they become poor | 15,804 | The condition of the same bridge in the federal inventory of 2025. Bridges that were replaced, or are no longer in the file, are left out. | 79% | 80% | 76% |
| `dam_hazard_class` | Screen dams for the class that sets design, inspection and emergency plan duties | 24,000 | The hazard potential classification in the National Inventory of Dams. Fields that follow from it are left out: the emergency plan, the inspection interval, the condition assessment and who regulates the dam. | 44% | 57% | 73% |

## Construction, engineering & real estate: Building energy

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `energy_report_adds_up` | Accept or send back a building's yearly energy report | 24,000 | Annual energy reports of buildings whose published fuels, total, floor area and intensity agree within 1%. In half of them code changed one figure, by 6% to 70%. | 63% | 100% | 55% |

## Construction, engineering & real estate: Building permits & inspections

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `la_permit_type` | Send an application to the right counter and fee schedule | 23,995 | The permit type on the record. The use, the sub-type and the permit number, whose digits show the type, are left out. | 89% | 93% | 94% |
| `sf_permit_expires` | Pick the open permits to follow up before they lapse | 9,628 | The later status of the permit. Permits still open, withdrawn or cancelled are left out. | 73% | 54% | 77% |
| `la_inspection_result` | Plan the next trade, or a check of the site before the inspector comes | 18,178 | The result the inspector then recorded. Inspections that ended in partial or conditional approval, or did not take place, are not asked about. Other inspections of the same day are not shown. | 32% | 41% | 67% |

## Construction, engineering & real estate: Building specifications

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `spec_division` | File a clause, a submittal or a question under the right part of the specifications | 11,368 | The division number of the section of the Unified Facilities Guide Specifications the text was taken from. The section's number and title are left out, and references to other sections are masked. | 73% | 77% | 65% |
| `spec_dual_units_check` | Check a specification before it is issued: a wrong conversion ends up in the building | 3,328 | Paragraphs of the Unified Facilities Guide Specifications whose published pairs all agree within 6%. In half of them code replaced one of the two values of one pair by another value printed with that unit elsewhere in the specifications. | 75% | 99% | 54% |
| `real_spec_unit_mismatch` | Find conversion errors in a published specification | 152 | Paragraphs exactly as published in the Unified Facilities Guide Specifications. Code found the pairs that differ by more than 35%; each such paragraph is set beside one whose pairs all agree within 6%. | 75% | 99% | 50% |
| `spec_cited_standard_listed` | Check the references of a specification before it is issued | 4,183 | Paragraphs of the Unified Facilities Guide Specifications and the whole reference list of their section; the publisher marks each citation, and as published each cited standard is listed. In half of the items code took one cited standard out of the list or put a similar designation in its place. In the other half it did the same to a standard the text does not cite. | 92% | 99% | 54% |
| `standard_for_title` | Cite the right standard in a specification, or check that a cited one fits | 4,077 | The designation printed beside the title in the reference list of the Unified Facilities Guide Specifications. Wrong options are standards of the same organisation with the most similar titles. | 73% | 92% | 19% |

## Construction, engineering & real estate: Building & housing violations

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `nyc_construction_violation_class` | Set the order of follow-up inspections and the penalty range | 24,000 | The severity class on the summons. The infraction code, whose first digit is the class, is left out, words that name a class are masked, and each section is shown with its commonest title. The register cuts the note at about 210 characters. All lesser violations and one in nine of the others were used. | 50% | 50% | 76% |
| `nyc_housing_violation_class` | Set the deadline for a repair: 90 days, 30 days or 24 hours | 24,000 | The class on the notice of violation. The order number, which goes with the class, and the place in the building are left out. All notices written under one order number stay in one split. | 54% | 60% | 79% |

## Construction, engineering & real estate: Planning permission & zoning

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `irish_planning_refused` | Judge the chance of refusal before an application is lodged or a site is bought | 24,000 | The council's later decision in the national register of planning applications. Applications that were invalid, withdrawn or partly granted are left out. The source query took every refusal and one grant in six. | 50% | 52% | 62% |
| `irish_planning_appeal` | Advise whether an appeal is worth its cost and delay | 11,456 | The board's later decision in the national register of planning applications. Appeals that were withdrawn, dismissed or partly granted are left out. | 41% | 72% | 66% |
| `calgary_discretionary_use` | Route an application at intake: discretionary ones need review and notice to neighbours | 18,290 | The permitted or discretionary field of the city's register of development permits. The permit category is not shown. Applications that needed a relaxation of the rules, or mention one, are left out, since only the plans show that. | 60% | 69% | 88% |

## Construction, engineering & real estate: Rental buildings & property values

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `rental_building_audit_tier` | Schedule the next inspection of an apartment building | 731 | Worked out from the area scores under the rule in the question. The score equals the one the city published for every evaluation used. All evaluations within four points of a limit were used, and one in three of the others. | 74% | 98% | 94% |
| `house_sale_price_band` | Check an appraisal or an asking price against comparable sales | 2,951 | The price the property was then sold for, in the city's record of sales. The five bands are equally wide in proportion, and code drew at random which of them holds the price. Sales at less than 40% or more than 250% of the usual price per square foot of the area and year are left out, since many are not sales on the open market. | 58% | 60% | 21% |

## Construction, engineering & real estate: Construction tenders & bids

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `works_tender_trade` | Pick out the tenders a contractor should bid for | 15,442 | The procurement classification codes (CPV) the buyer gave the notice. Only notices whose construction codes all fall in one of these trades are used. Notices coded as construction in general or by the kind of building (a school, a hospital), and those about fire doors, are left out, since the codes overlap there. | 87% | 87% | 80% |

## Cybersecurity: Breach reports

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `breach_type` | Classify an incident for a breach notice | 2,356 | The breach type on the record of the US Department of Health and Human Services. The text is the department's own summary, without the organization's name. | 92% | 95% | 94% |
| `breach_data_location` | Record where exposed data was kept | 2,082 | The location field on the record of the US Department of Health and Human Services. Records with more than one location are left out. | 87% | 90% | 84% |

## Cybersecurity: Hardening & control audits

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `audit_finding_category` | Order audit findings by severity | 6,296 | The severity that the US Defense Information Systems Agency set for the requirement in its Security Technical Implementation Guide. | 60% | 61% | 71% |
| `audit_finding_fix` | Attach the right remediation to an audit finding | 19,410 | The fix text that the Defense Information Systems Agency gives for the requirement. The other options are fixes for other requirements in the same guide. | 93% | 96% | 75% |
| `setting_passes_audit` | Mark a configuration check as passed or failed | 1,786 | Code compared the observed value with the limit in the Defense Information Systems Agency's check text. The observed value was drawn by code. | 98% | 100% | 74% |
| `control_behind_test` | File audit evidence under the right control | 2,912 | The control under which NIST SP 800-53A lists this assessment objective. The other options are controls of the same family. | 93% | 97% | 52% |

## Cybersecurity: Dependency & vendor advisories

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `vendor_severity_rating` | Plan updates by the vendor's own rating | 23,520 | The impact rating that Red Hat Product Security gave the CVE. It can differ from the CVSS severity. | 45% | 60% | 58% |
| `vendor_fix_shipped` | Decide whether to wait for a vendor update or to work around a flaw now | 14,135 | Whether Red Hat's security data lists a security advisory (RHSA) for the CVE on 30 December 2026. Only flaws made public between 2014 and June 2025 are used. | 68% | 64% | 71% |
| `same_flaw_in_vendor_notice` | Match a scanner finding to the vendor's notice | 23,617 | The CVE number that Red Hat's notice and the CVE description share. It is withheld. The other notices are about the same component. | 88% | 90% | 75% |
| `installed_version_affected` | Decide whether a dependency has to be updated | 22,049 | Code compared the installed version with the ranges in the GitHub advisory, number by number (2.10 is newer than 2.9). The installed version was drawn by code near the ends of the ranges. | 98% | 100% | 75% |
| `advisory_names_fixed_version` | Read the version to update to out of a security notice | 2,612 | The first fixed version in the advisory's structured record, which its text also names. In part of the items, code removed every sentence that names it or gives another version limit. The right answer is then that the advisory does not say. The removed sentences are kept as evidence. | 97% | 95% | 24% |
| `advisory_is_duplicate` | Merge duplicate security reports | 2,057 | GitHub later withdrew one advisory of the 'yes' pairs and named the other as the original. The 'no' pairs are two advisories for the same package that both still stand, with the closest titles. The titles are withheld, because duplicates often share them. At most 60 pairs per package. | 85% | 86% | 77% |
| `inventory_entry_matches_flaw` | Check a vulnerability tracker entry against the original notice | 3,758 | Product, weakness type, version limit and login need from the National Vulnerability Database's record, left as they are or changed by code in one recorded line. Only records whose text itself names the version limit and the weakness are used. | 96% | 97% | 52% |

## Cybersecurity: Threat detection & attack mapping

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `attack_technique_of_act` | Tag observed attacker behavior with its technique | 16,031 | The ATT&CK technique under which MITRE files this example. The other options serve the same tactic. Texts that contain the technique's name are left out. | 92% | 94% | 45% |
| `detection_rule_technique` | Tag a detection rule with the technique it covers | 1,880 | The first ATT&CK technique that Splunk's threat research team tagged on its rule. The other options serve the same tactic and are not tagged on the rule. | 86% | 89% | 50% |
| `defense_for_technique` | Assign a hardening task to the right security program | 1,752 | The ATT&CK mitigation under which MITRE gives this advice for the technique. The other options are measures that MITRE does not list for that technique. | 88% | 91% | 53% |

## Cybersecurity: Vulnerability triage

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `flaw_severity` | Set the priority of a newly published flaw | 23,733 | The base severity that the National Vulnerability Database's own analysts recorded for the CVE. Scores by vendors are not used. The score and its parts are withheld. | 57% | 64% | 64% |
| `flaw_weakness_type` | Tag a flaw with its weakness type | 23,769 | The one weakness (CWE) that the National Vulnerability Database's own analysts recorded for the CVE. Only 40 types that do not contain each other are used, and texts that quote the type's official name or number are left out. | 89% | 92% | 85% |
| `flaw_access_needed` | Judge who could use a flaw before deciding how fast to patch | 23,734 | The 'privileges required' part of the CVSS 3 vector that the National Vulnerability Database's own analysts recorded. | 74% | 79% | 76% |
| `flaw_attack_automatable` | Decide which flaws to patch out of the normal cycle | 23,710 | The 'automatable' decision point that CISA recorded for the CVE in its SSVC triage. Read from the copy in the National Vulnerability Database. | 61% | 70% | 74% |
| `flaw_exploited_later` | Predict which published flaws attackers will use | 2,476 | Presence in CISA's Known Exploited Vulnerabilities catalog of 29 December 2026, with a listing date after the CVE was published. The other flaws come from the same vendors and years and are at least a year old. Texts that already speak of exploitation are left out. | 68% | 76% | 74% |
| `cvss_score_matches_vector` | Check a severity score before it drives a deadline | 3,734 | The base score printed with the vector in the National Vulnerability Database, left as it is or replaced by code with the score of a vector that differs in one or two parts. The rule was checked against every printed score. | 51% | 91% | 50% |

## Education: College finance, student aid & evidence

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `college_closes_within_three_years` | Pick the colleges whose finances and teach-out plans a regulator reviews first | 11,441 | Later yearly files of the federal college survey: whether the college is listed as closed or out of business in one of the next three. Colleges merged into another one are left out. | 80% | 75% | 81% |
| `enrolment_table_adds_up` | Accept or return an enrolment return before it is filed | 17,935 | Fall enrolment tables as US colleges reported them, checked by code. In half of them code changed one figure. | 73% | 100% | 55% |
| `real_college_figure_corrected` | Send a finance return back with a question before it is published | 2,716 | The first and the revised release of the federal finance survey for the same year, compared by code. The content shows the first release. A corrected figure differs by more than 5% and by more than $50,000 in the revised release. | 52% | 55% | 50% |
| `aid_return_on_withdrawal` | Work out the refund of federal aid when a student leaves mid-term | 699 | Computed by code from a generated case under a short form of 34 CFR 668.22, printed in the content. Wrong options follow usual slips: using all the aid, counting the break, mixing up earned and unearned, or missing the 60% line. | 28% | 100% | 23% |
| `study_evidence_tier` | Decide whether a programme qualifies for money reserved for proven programmes | 4,504 | Computed by code from fields the What Works Clearinghouse published for the finding, under the rule in the question, a short form of the evidence tiers in federal education law. Where the Clearinghouse printed a tier itself and it differs, the finding is left out. | 80% | 79% | 92% |
| `effect_size_from_scores` | Read how large a tested programme's effect was before buying it | 6,038 | Hedges' g, computed by code from the published means, standard deviations and group sizes. Only findings where the What Works Clearinghouse printed the same effect size (within 0.01) are used. Wrong options follow usual slips. | 88% | 100% | 21% |

## Education: Courses & qualifications

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `qualification_subject_area` | File a new unit or qualification under the right subject area for funding and reporting | 23,313 | The sector subject area (tier 2) that England's Learning Aims Reference Service holds for the unit or qualification. Titles registered under two areas are left out. | 59% | 67% | 65% |
| `real_qualification_credit_mismatch` | Query a register entry before a course is funded on it | 2,624 | Computed by code from two fields of England's Learning Aims Reference Service. The answer is no where the published credit is more than one away from the hours divided by ten. The entries are as published. Whether the hours or the credit is wrong is not known. | 77% | 100% | 75% |
| `program_code_for_description` | Code a new program or course for state and federal reporting | 2,825 | The title printed with the description in the Classification of Instructional Programs 2020 or the School Courses for the Exchange of Data, both from the US National Center for Education Statistics. The title is blanked out of the description. Wrong options are titles from the same field. | 97% | 97% | 61% |
| `course_equivalent_at_other_college` | Give transfer credit for a course taken at another college | 4,654 | Both colleges list the course under the same number in the state's list, and the two titles share most of their words. Oregon encourages its colleges to use one number for one course. Titles and numbers are withheld. Wrong options are other courses of the second college in the same subject. | 93% | 93% | 75% |
| `course_funding_type` | Assign the course type that sets state approval and funding | 14,491 | The activity code the state's course list holds. The list gives numbers only. Their meaning follows Oregon Administrative Rule 589-006-0050 and the groups Portland Community College publishes; the state's own table of codes could not be opened. Codes for courses without state funding and for upper division courses are left out. | 70% | 78% | 84% |

## Education: Curriculum & assessment

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `curriculum_aim_year` | Place a learning aim or a teaching resource in the right school year | 3,295 | The set of aims the Norwegian curriculum register files the aim under. Only subjects whose plan covers more than one stage are used, and aims filed under two stages are left out. | 37% | 47% | 32% |
| `curriculum_aim_builds_on` | Check what pupils must already know before a topic is taught | 9,042 | The link 'builds on' that the Norwegian Directorate for Education and Training records between two aims in its curriculum register. Wrong options come from the same earlier set of aims and are not linked to the first aim. | 71% | 80% | 49% |
| `pupil_mistake` | Find the misunderstanding behind a pupil's wrong answers before teaching it again | 11,344 | The pupil is code: it works out the answers with one wrong method, or correctly. Every other option gives another answer to at least one of the three questions. | 44% | 98% | 22% |
| `coursework_reaches_pass` | Decide who has passed the coursework, and whose record is incomplete | 12,000 | Computed by code from the weights and scores in the Open University's records. Code set the pass mark near the average, so it is not the university's own. In most items code also took out one score. The third answer is for records where that score decides. The work is listed in mixed order. | 50% | 100% | 54% |
| `learner_course_result` | Decide which adult learners a tutor calls first | 23,866 | The final result in the Open University's records. The content holds only what was on record on day 56, and learners who had already left are not included. The publisher de-identified the records. Age, gender, region, deprivation and disability are neither shown nor kept. | 46% | 41% | 58% |

## Education: School inspection & planning

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `england_next_inspection_grade` | Choose which schools to visit or support before their next inspection | 23,856 | The overall effectiveness grade in Ofsted's published record of the school's next graded inspection. The content holds only what was published before that inspection began. | 43% | 49% | 52% |
| `us_school_closes_next_year` | Warn families and staff early, and plan places when schools close | 12,272 | The next yearly directory of US public schools: whether it lists the school as closed or as open. A school that a district merges or replaces also counts as closed there. | 74% | 74% | 79% |
| `school_admissions_decision` | Judge before a dispute over school places whether an objection or a change is likely to succeed | 1,839 | The outcome printed on the decision's page on GOV.UK. The content comes from the parts of the same decision that set out the case. Code left out the ruling, the summary and every sentence in which the adjudicator speaks in the first person, but the adjudicator wrote the rest too. | 66% | 71% | 75% |

## Energy, utilities, mining & environment: Air quality & greenhouse gases

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `greenhouse_reporting_first_exit` | Tell a facility from when it no longer has to file a greenhouse gas report | 2,379 | Computed by code from the yearly totals in EPA's Greenhouse Gas Reporting Program, under the rule of 40 CFR 98.2(i)(1) and (2) that is shown. The wrong years come from common misreadings of the rule. | 51% | 100% | 28% |
| `air_quality_category` | Turn monitor readings into the public air quality category | 9,591 | Computed by code from the readings and EPA's breakpoints; the category EPA published for the same county and day is the same. | 76% | 100% | 89% |
| `unhealthy_air_next_day` | Decide today whether to warn people about tomorrow's air | 18,430 | The index EPA published for the same county one day later. Days after a week of clean air are thinned out, so that the hard cases are not lost among them. | 61% | 65% | 74% |

## Energy, utilities, mining & environment: Floods & project approval

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `renewable_project_decision` | Judge how likely a wind, solar or battery project is to get permission | 8,890 | The first dated outcome after the submission date in the UK Renewable Energy Planning Database, third quarter of 2026. Appeals are left out of account. | 48% | 60% | 71% |
| `flood_alert_escalates` | Decide when to call in staff after a flood alert | 16,981 | Later entries for the same area in the Environment Agency's file of flood alerts and warnings. | 76% | 74% | 75% |

## Energy, utilities, mining & environment: Mine violations & penalties

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `mine_penalty_amount` | Check a proposed mine safety penalty before paying or contesting it | 1,764 | Computed by code from the published penalty points under 30 CFR 100.3; the penalty the Mine Safety and Health Administration proposed is the same to the dollar. The wrong amounts are common slips. | 27% | 99% | 27% |
| `mine_penalty_after_contest` | Decide whether a mine safety penalty is worth contesting | 24,000 | The penalty after the decision, divided by the proposed penalty, in the contested violations file of the Mine Safety and Health Administration. | 11% | 40% | 50% |

## Energy, utilities, mining & environment: Power plants, tariffs & outages

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `planned_generator_outcome` | Judge which planned plants will be there in time | 15,491 | The operating status of the same generator in the EIA-860 report of two years later; for 2026 in the monthly report of October 2026, and the record says so. | 74% | 82% | 81% |
| `planned_retirement_kept` | Decide whether to count on a plant that is planned to close | 2,939 | The retirement date in later EIA-860 reports, up to the final report for 2025. | 36% | 71% | 70% |
| `electricity_bill_amount` | Check a customer's electricity bill | 9,927 | Computed by code from the tariff in the OpenEI rate database and a month's use drawn at random. The three wrong amounts are common mistakes on the same tariff. | 32% | 98% | 26% |
| `generator_technology` | Fill in or check the technology field of a generator record | 11,493 | The technology description in the EIA-860 report of the same generator. | 41% | 52% | 75% |

## Energy, utilities, mining & environment: Spills, complaints & violations

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `complaint_program` | Route a complaint from the public to the right team | 20,748 | The program field of the complaint record of the Texas Commission on Environmental Quality. | 72% | 75% | 74% |
| `complaint_leads_to_notice` | Decide which complaints to inspect first | 24,000 | The notice type on the approved investigations of the complaint. Texts that already tell what an investigator found are left out. | 53% | 58% | 58% |
| `violation_severity_class` | Rank violations before deciding on enforcement | 24,000 | The class field of the violation in the notices of violation of the Texas Commission on Environmental Quality. The options sum up the definitions in 30 Texas Administrative Code 60.2(d). Codes that give the class are taken out of the text, and texts where one may be left are dropped. | 58% | 61% | 67% |
| `spill_case_open_after_year` | Plan staff for spill cases that will take long | 24,000 | The closing date in the spill file of the New York State Department of Environmental Conservation, copy of December 2026. | 51% | 55% | 61% |

## Energy, utilities, mining & environment: Discharges & drinking water

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `water_limit_exceeded_again` | Decide which water systems need a closer look after a first exceedance | 15,298 | Later violation records of the same system and substance in EPA's drinking water system, edition of the third quarter of 2026. | 55% | 57% | 70% |
| `real_water_violation_value` | Send a violation record back to the state before it is published | 1,420 | Arithmetic on the record as EPA published it: value times unit against the federal limit. Records with a stricter state limit are left out. Nothing was changed by us. | 96% | 100% | 75% |
| `discharge_within_limit` | Screen discharge reports for exceedances before a person reads them | 29,950 | Within or over: the reported value against the permit limit, and EPA's own exceedance code for the same line agrees. Not stated: code took the line asked about out of the report. | 94% | 94% | 56% |
| `discharge_reportable_noncompliance` | Decide which permit holders go on the quarterly noncompliance report | 1,519 | Computed by code from the reported monthly averages under Appendix A to 40 CFR 123.45. A reported value above the limit always carries EPA's exceedance code. Series with a single exceedance, the easy ones, are thinned out. | 78% | 100% | 89% |

## Healthcare: Emergency & hospital care

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `ambulance_call_outcome` | Estimate how many calls will need a hospital bed | 24,000 | The disposition code the Fire Department recorded when the call was closed. The final call type, the final priority and all later times are not shown. | 33% | 33% | 31% |
| `hospital_discharge_destination` | Plan beds and services after a hospital stay | 17,235 | The patient disposition in New York State's de-identified discharge file. The other fields of the same record are shown, except the disposition. | 32% | 35% | 33% |

## Healthcare: Care homes & inspections

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `citation_class` | Rank an inspection finding by how serious it is | 2,406 | The class the California Department of Public Health first gave the citation. The first 2,600 characters of the inspector's findings are shown, without the rule quoted before them. Every sentence that uses the legal words for a class is cut by code. | 55% | 67% | 77% |
| `citation_statement_check` | Check a sentence of an inspection report against the findings | 6,356 | Half of the statements are a sentence of the state inspector's narrative; in the other half code replaced one number, often with another number from the same text. In both halves code may print numbers and dates in another form. Numbers that stand for a resident, a staff member or a rule are not changed. | 97% | 99% | 56% |
| `citation_reduced_on_appeal` | Decide whether an appeal of a penalty is worth it | 4,568 | The final amount due in the state's enforcement file, for closed cases. Why the amount changed is not in the file. | 50% | 53% | 65% |
| `care_grade_next_inspection` | Choose which care services to inspect first | 13,416 | The lowest grade in the first later yearly file of the Care Inspectorate that has a newer grading date. An inspection does not always grade the same themes. | 51% | 47% | 59% |
| `nursing_hours_standard` | Flag a nursing home that is short of staff | 24,000 | Computed by code from the residents and paid hours the home reported to Medicare, under the rule in the question. Days within 0.01 hours of a limit are left out. | 51% | 100% | 87% |

## Healthcare: Hospital payment & reports

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `transfer_stay_payment` | Price a hospital stay that ended in a transfer | 7,517 | Computed by code under the rule in the question, which is the transfer rule of 42 CFR 412.4(f). Groups, weights, mean stays and marks are from Table 5 of the yearly payment rule; code chose the base rate, the days and the destination. Wrong options are the amounts that result from a wrong branch of the rule, the other mean stay, or a first day that is not doubled. | 25% | 100% | 22% |
| `readmission_measures_counted` | Check a hospital's readmission penalty | 19,704 | Counted by code under the rule in the question, and equal to the number of penalty flags Medicare published for the hospital. The flags are not shown. The few hospitals where the two differ are left out. | 80% | 100% | 85% |
| `readmission_penalty_next_year` | Plan a hospital's revenue for next year | 1,558 | The payment adjustment factor in Medicare's file for the next fiscal year. Cuts for 2023 and 2024 are not asked for, because Medicare left pneumonia out of the program for 2023 only. | 42% | 54% | 57% |
| `real_hospital_report_error` | Accept or reject a filed cost report | 1,110 | Figures exactly as the hospital filed them in its yearly cost report. The contradictions are in the published file; code found them with the three checks in the question. Reports that break two checks are left out, and a sample of the reports that break none is added. | 92% | 98% | 42% |

## Healthcare: Medical coding

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `diagnosis_code_lookup` | Turn a documented diagnosis into a code | 24,000 | The code printed next to the entry in the index. Wrong options are codes of the same category or codes with similar names. Codes that contain the right code, or are contained in it, are never offered. | 91% | 95% | 40% |
| `diagnosis_severity_level` | Decide whether a second diagnosis raises the payment | 15,218 | The level in appendix C of the MS-DRG definitions, version 44. The level is not shown. Codes whose level depends on whether the patient died are left out. | 68% | 68% | 73% |
| `diagnosis_payment_category` | Sort a hospital stay into its payment category | 11,950 | The category in appendix B of the MS-DRG definitions, version 44. The code is not shown. The categories for multiple serious injuries and for HIV, which need more than one diagnosis, are not used, and codes with two other categories are left out. | 83% | 83% | 71% |
| `principal_diagnosis_edit` | Catch a claim that will be returned for its first diagnosis | 6,054 | The lists in the Definitions of Medicare Code Edits, version 44: manifestation codes, unacceptable principal diagnoses, and the external cause codes (V, W, X, Y). A code on none of the lists is accepted. Symptoms, statuses and other codes that are easy to mistake are taken more often than others. The code is not shown. | 68% | 83% | 91% |
| `diagnosis_age_conflict` | Catch a wrong age or a wrong diagnosis on a claim | 5,040 | The age lists in the Definitions of Medicare Code Edits, version 44. The diagnoses and the lists are Medicare's; code chose the ages, and gave diagnoses on no list an age at which they are seen. The list a diagnosis is on is not shown. | 90% | 96% | 90% |
| `diagnosis_codes_together` | Check two codes against the notes before a claim goes out | 7,546 | The notes of the fiscal year 2027 tabular list, as printed at the first code and at the codes above it. For 'do not cover', code removed the one line that covers the second code; in the other items code removed one line that has nothing to do with it. | 94% | 99% | 46% |
| `procedure_code_from_table` | Build a procedure code from the operation performed | 24,000 | The code whose official title is the procedure named. The wrong options are other valid codes from the same row of the table, which differ in one or two characters. Code shows one row of the table. | 88% | 98% | 22% |

## Healthcare: Outbreaks & public health

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `outbreak_cause` | Choose what to test for first in an outbreak | 4,840 | The etiology that state health departments reported to the National Outbreak Reporting System, where it is marked as confirmed and is the only one. Only outbreaks with a known food, water or animal are used. The etiology and the subtype are not shown. | 51% | 60% | 62% |
| `outbreak_over_two_weeks` | Plan staff and visits while a home has an outbreak | 6,834 | The date on which Toronto Public Health declared the outbreak over, minus the date it began. Outbreaks that began after September 2026 are left out, because the long ones among them are not over yet. | 61% | 57% | 69% |

## Hiring, workplace & labor: Jobs, skills & occupation codes

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `uk_occupation_code` | Code job titles for a pay survey or a statistical return | 24,000 | The unit group that the Office for National Statistics gives this title in its coding index. Wrong options are the closest unit groups in the same branch of the classification. Titles that the index sends to more than one group without saying when are left out. | 84% | 89% | 32% |
| `job_training_level` | Check whether a job is at the skill level that a work permit or pay band asks for | 6,937 | The second digit of the job's NOC 2021 code, which Statistics Canada defines as the training, education, experience and responsibility (TEER) category. The option texts shorten its definitions. | 66% | 85% | 57% |
| `task_from_another_job` | Check a draft job description before it is posted | 7,352 | Five tasks are those the O*NET database lists for the occupation. Code adds one task that O*NET lists for an occupation in another branch of the same job family. | 86% | 90% | 19% |
| `essential_skill` | Write the requirements of a vacancy | 23,224 | The 'essential' links between occupations and skills in ESCO, the European Commission's classification. The wrong options are essential for occupations in other groups of the same broad field, and ESCO links them to this occupation neither as essential nor as optional. No option shares a word with the name of the occupation. | 79% | 79% | 36% |
| `apprenticeship_for_duties` | Choose the apprenticeship that fits a job | 6,724 | The duties that Skills England publishes for each apprenticeship standard. Wrong options are standards of the same route, the nearest levels first. | 85% | 87% | 35% |

## Hiring, workplace & labor: Unions & labour disputes

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `union_election_tally` | Read an election tally and see whether a hearing on challenges is needed | 7,734 | Computed by code from the numbers on the tally that the US National Labor Relations Board publishes. Only ballots with one union on them. Tallies are left out where the Board's own mark for decisive challenges disagrees with the sum. | 91% | 100% | 94% |
| `real_ballot_total_wrong` | Check a tally of ballots before it is certified | 498 | Computed by code from the numbers that the US National Labor Relations Board published. The mistakes stood in the Board's own list; we did not change a number. Only ballots with one union on them, where every number is filled in. | 76% | 100% | 50% |

## Hiring, workplace & labor: Pay, hours & leave

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `promotion_pay_rate` | Set pay on a promotion | 9,993 | Computed by code from the pay tables of the US Office of Personnel Management under the rule in the question, which is a short form of 5 CFR 531.214. The employee is made up; the tables are real. Rates held down by the statutory cap are left out. Wrong options are the steps next to the right one and the results of moving up one or three steps. | 35% | 99% | 23% |
| `pay_falls_below_minimum` | Plan pay rises around the minimum wage | 12,818 | Computed by code from the posting on Canada's Job Bank and the federal government's table of minimum wages. The wrong options are other dates in the table shown. That table skips some rises before October 2024 (Ontario, October 2023, for one), so only later postings are used, and the rates before them are not shown. | 53% | 93% | 33% |
| `work_guarantee_owed` | Settle a seasonal worker's contract at its end | 10,000 | Computed by code. The wage, the weekly hours and the dates are those of a job order filed with the US Department of Labor; the hours offered are made up. The rule is a short form of 20 CFR 655.122(i): it counts full weeks and leaves out holidays. | 29% | 100% | 19% |
| `pay_gap_report_late` | Decide whom to remind before a reporting deadline | 5,355 | The 'submitted after the deadline' field of the employer's next report on the UK government's gender pay gap service. Employers that sent no report at all are not in the data. | 49% | 55% | 58% |
| `real_pay_gap_contradiction` | Check a pay gap report before it is published | 1,632 | Computed by code from figures that the employer itself reported. If the table puts the median woman in a higher quarter than the median man, her pay cannot be lower, and the other way round. Only reports are used where the table settles the two quarters clearly and the stated gap is at least 2%. | 59% | 98% | 50% |

## Hiring, workplace & labor: Vacancies & job adverts

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `federal_job_series` | Classify a new position | 19,994 | The occupational series on the USAJOBS announcement. The names are those of the US Office of Personnel Management's handbook. The job title, the series name, the code and the names of all these jobs are cut from the text shown. Catch-all series (such as 0301, miscellaneous administration) and announcements under several series are left out. | 77% | 85% | 84% |
| `federal_job_grade` | Set the grade of a position | 20,000 | The grade on the USAJOBS announcement. Only jobs advertised at one grade are used, and neighbouring grades are joined, because the text alone does not separate them. Grades named in the text are cut out, and pay is not shown. | 64% | 79% | 72% |
| `vacancy_cancelled` | Plan for vacancies that will not be filled | 19,998 | The status that USAJOBS recorded later. Announcements that were still under review, or closed without either result, are left out, so the rate is among settled ones. | 56% | 57% | 61% |
| `job_ad_answer_check` | Check an answer to an applicant before it is sent | 15,080 | Compared by code with the fields of the USAJOBS announcement. In a third of the items the draft answer is a wrong value put in by code. In another third code removes the line that settles the question. Announcements whose free text touches the subject anywhere are not used for that question. | 100% | 100% | 41% |
| `job_notice_matches_order` | Check a job notice against the approved job order | 13,992 | The job order is a record of the US Department of Labor. The notice is written by code from the same record, and in about half of the items code changes one term. | 99% | 99% | 39% |

## Hiring, workplace & labor: Safety at work

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `injury_event_code` | Code an incident report for the safety log | 6,696 | The event code that the railroad entered on the Federal Railroad Administration's injury form (55a). Codes that mean the same kind of event are joined. Vague codes ('other') and codes that a reader would take for a neighbour, such as a missed step, are left out, and so are reports that name no event. | 80% | 81% | 78% |
| `injured_body_part` | Fill in the injury log from an incident report | 9,338 | The body part that the railroad entered on the Federal Railroad Administration's injury form (55a). A list of body words, the same for every report, picks the reports that name a single part. Injuries to several parts are left out. We did not compare the report with the form, so a slip by the railroad stays in. | 85% | 84% | 85% |

## Insurance: Health claims & medical necessity

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `denied_claim_overturned` | Decide which denied claims to look at again before an appeal | 24,000 | The determination the California Department of Managed Health Care adopted after an independent physician reviewed the case. The reviewer's reasoning and conclusion are withheld. Split decisions are left out. | 51% | 53% | 62% |
| `denied_claim_treatment_type` | Route an appealed claim to the right clinical reviewer | 15,315 | The treatment category field of the California Department of Managed Health Care's review record. Categories that overlap (cancer care, pain management, autism) are left out, and so are requests that use the words of a second category. | 96% | 96% | 93% |
| `appeal_reasoning_direction` | Check that a decision letter's reasons support the recorded result | 20,096 | The determination field of the review record. Code removed every sentence that states a conclusion. Split decisions are left out. | 98% | 99% | 88% |
| `medicare_claim_improper` | Choose which claims to pull for a medical record review | 24,000 | The review decision in the Comprehensive Error Rate Testing file, reached after the claim was paid. Claims with a finding that was overturned on appeal are left out. | 56% | 58% | 62% |
| `billing_code_description` | Match a billed item to the right procedure code | 8,041 | The short and the full description that the Centers for Medicare & Medicaid Services give the same code. The wrong options are the closest full descriptions of neighbouring codes. | 94% | 99% | 72% |

## Insurance: Health plans & cost sharing

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `member_cost_share` | Tell a member, or a claims system, what the member owes | 21,012 | Computed by code from the plan's published deductible, coinsurance and out-of-pocket maximum, under the rule in the question. The plans are real; the bill and the payments so far are made up by code. | 57% | 99% | 21% |
| `plan_benefit_statement` | Check what a member is told about cover before it is sent | 17,558 | The statement was built by code from the published plan record. For half of the items code then replaced the cost of one service by that of another service in the same plan. | 98% | 99% | 62% |
| `plan_cost_lookup` | Answer a member's question from the plan summary, or say that the summary is silent | 14,228 | The member's share of the cost in the published plan record. In about four of ten items code removed the asked cost from the summary: the whole line, or only its in-network or out-of-network half. The right answer is then that the summary does not say. What was removed is kept as evidence. The wrong options are other costs that stand in the same summary. | 100% | 100% | 22% |

## Insurance: Complaints & market conduct

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `insurance_complaint_moved_insurer` | Decide which complaints to look at again before the regulator does | 24,000 | The disposition the Connecticut Insurance Department recorded when it closed the complaint. | 51% | 57% | 63% |
| `premium_rebate_owed` | Check a premium rebate filing | 4,895 | Computed by code from the insurer's own filing under the rule in the question (45 CFR part 158). Only filings are kept where the insurer reported the same rebate. | 29% | 100% | 46% |

## Insurance: Motor claims

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `vehicle_movement_before_crash` | Record what each driver was doing when liability is assessed | 14,937 | The pre-event movement field for that vehicle, coded by the crash investigators. Items are left out where the description never tells the recorded movement of that vehicle, or tells another one. | 93% | 96% | 77% |
| `crash_form_check` | Check a claim form against the driver's or the police description | 3,880 | The form shows the investigators' own entries for the same crash. For half of the items code replaced one entry by the entry of another crash with the same number of vehicles. | 92% | 95% | 53% |
| `crash_worst_injury` | Set a first injury reserve and choose who handles the claim | 11,579 | The highest score on the Abbreviated Injury Scale, coded later from medical records and interviews. Treatment and hospital stays are withheld. The police officer's first impression is shown. Crashes in which the police recorded a death, or with an occupant under 18, are left out. The natural shares use the survey's case weights. | 67% | 67% | 51% |

## Insurance: Policy wording

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `policy_wording_meaning` | Check a summary of cover against the policy wording | 6,038 | The statement is a sentence of the published wording, with numbers and dates printed another way. For half of the items code swapped one deciding word or phrase, such as will / will not, before / after, we / you, more than / less than. | 97% | 100% | 55% |

## Insurance: Property & flood claims

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `flood_claim_paid` | Sort new flood claims for a field inspection or a quick close | 23,841 | The net payments and the reason for non-payment in the National Flood Insurance Program's claim file. Damage amounts are withheld. FEMA notes that some water depths were entered in feet. Claims closed as duplicates or entered by mistake are left out. | 58% | 53% | 72% |
| `flood_building_payment` | Work out or check the payment on an adjusted claim | 23,844 | Computed by code under the rule in the question. Only claims are kept where the net building payment that FEMA published is the same amount to within two dollars. | 65% | 100% | 21% |
| `flood_claim_dates_conflict` | Stop a claim record with impossible dates before it is paid | 3,000 | Dates exactly as published in the National Flood Insurance Program's claim file. The contradictions are in the published record, not made by us; code found them by comparing the dates. Why a record is wrong is not known. | 85% | 100% | 50% |

## Insurance: Underwriting & pricing

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `household_premium` | Quote a family health premium | 15,965 | Computed by code from the insurer's published rate table under the rule in the question, which is the family rule of 45 CFR 147.102(c). The rate tables are real; the households are made up by code. | 40% | 100% | 22% |
| `flood_building_rating_era` | Put a building into the right rating group | 24,000 | Computed by code from the construction date in the policy file and the community's first map date in the Community Status Book, under the rule in the question. Only policies are kept where FEMA's own indicator says the same. | 90% | 100% | 88% |

## Insurance: Workers' compensation

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `work_injury_nature` | Code a first report of injury | 22,544 | The nature of injury field of the accident report that the mine operator files with the US Mine Safety and Health Administration. Reports that name no injury are left out, and so are eye injuries by hot or chemical matter, which are filed under two headings. Reports that may name a person are left out. | 86% | 87% | 86% |
| `work_injury_cause` | Code the cause on a first report of injury | 19,680 | The accident type field of the accident report that the mine operator files with the US Mine Safety and Health Administration. The 'not elsewhere classified' codes are left out, and codes that differ only in detail are joined. Reports that use the words of a second cause are left out. Reports that name no injury are left out, and so is dust or debris in an eye, which is filed under three codes. Reports that may name a person are left out. | 86% | 87% | 78% |
| `comp_weekly_benefit` | Set or check the weekly payment on a lost-time claim | 24,000 | Computed by code under the rule in the question. Wage and accident date are from a real claim, the maximums from the schedule of the New York State Workers' Compensation Board; the percentage of disability is set by code. | 44% | 100% | 20% |

## Legal services & courts: Contracts

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `contract_clause_heading` | Find and label clauses in contract review | 5,371 | The heading printed in front of the clause in the signed contract, taken out by code. The other options are headings of other clauses in the same contract. The labels of the CUAD annotators are not used. | 97% | 97% | 65% |
| `contract_silent_change` | Compare a returned draft with the agreed text | 4,843 | Code tidied the wording and the form of numbers in every returned clause. In half of them it also made one change of substance, in a place that is recorded. The clauses come from signed contracts; the CUAD annotations are not used. | 94% | 100% | 61% |

## Legal services & courts: Courts & litigation

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `civil_case_ending` | Set the litigation budget and strategy when a case is opened | 22,000 | The disposition code the clerk's office reported when the case closed, in the Federal Judicial Center's Integrated Database. The codes are grouped into five endings; 'other' dismissals and judgments and statistical closings are left out. | 37% | 47% | 50% |
| `civil_judgment_winner` | Value a claim before trial | 16,000 | The 'judgment for' code the clerk's office reported when the case closed, in the Federal Judicial Center's Integrated Database. Judgments for both sides, unknown, by consent and by default are left out. | 50% | 63% | 78% |
| `civil_case_duration` | Tell a client how long the case will take | 20,000 | The filing and closing dates the clerk's office reported, in the Federal Judicial Center's Integrated Database. Cases sent to another court are left out. | 17% | 24% | 30% |
| `appeal_deadline` | Docket the deadline for an appeal | 14,000 | Counted by code under the rule in the question, a short form of Federal Rules of Appellate Procedure 4(a)(1) and 26(a). The closing date in the Federal Judicial Center's file stands for the day judgment was entered. Dates near a holiday that falls on a weekend are left out. | 37% | 100% | 18% |
| `opinion_role` | Check that a quotation comes from the binding opinion | 6,006 | The type that COLD Cases (CourtListener) records for the opinion: lead, concurrence or dissent. Only cases with opinions of more than one type. Passages that name their own role (dissent, concur, majority, colleagues, join) are left out. | 63% | 64% | 68% |
| `cited_authority` | Find the authority for a point of law | 3,381 | The citation printed in the opinion at that place, taken out by code. The other options are Supreme Court cases the same opinion cites elsewhere, or that other opinions cite together with the right one. A case that any opinion in the sample cites within 400 characters of the right one is not offered. A wrong option may still bear on the point; the answer is the case the court printed. | 78% | 82% | 26% |
| `case_citation_check` | Cite-check a brief | 2,443 | Code wrote each citation from the entry in COLD Cases (CourtListener) and, in half of the items, changed one recorded part of it. Only cases in which every party is an organization or a government. | 97% | 100% | 58% |

## Legal services & courts: Employment law

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `employment_claim_type` | Spot the claims in a client's account | 4,308 | The jurisdiction codes the tribunal service put on the decision when it published it. Sentences with the usual words of any claim offered are cut from the text shown, and a claim is offered as a wrong option only if its usual words appear nowhere in the decision. | 71% | 72% | 23% |
| `claim_presented_date` | Check whether a claim was brought in time | 1,778 | The date in the tribunal's own sentence on when the claim was presented, found by a fixed pattern; decisions that give more than one such day are left out. From a third of the texts code removed that sentence, and there the right answer is that the text does not say. In every text, all other sentences on the claim and its timing are cut, so that nothing else gives the day away. The other options are other dates in the same text. | 99% | 99% | 28% |

## Legal services & courts: Patents & trademarks

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `trademark_class` | Classify the goods and services in a trademark application | 18,000 | The international class of the statement of goods and services in the USPTO case file. Only applications in one class. The class names are short descriptions written for this benchmark. | 93% | 95% | 87% |
| `trademark_disclaimer` | Spot descriptive words in a proposed mark | 7,246 | The disclaimer statement in the USPTO case file. The other options are other words of the same mark. | 85% | 88% | 28% |
| `trademark_maintenance_window` | Docket the upkeep of a registration | 14,000 | Counted by code under the rule in the question, a short form of sections 8 and 9 of the Trademark Act, from real registration dates. The date of the check and the filings since registration are assumptions made by code, and the content says so for the filings. Dates within three days of a boundary are left out. | 36% | 93% | 77% |
| `patent_claim_parent` | Proofread claim dependencies before filing | 14,000 | The claim number printed in the patent. An item is kept only when code finds a part that the dependent claim calls 'the ...' and that is introduced with 'a' or 'an' in the claim it refers to, and in none of the claims offered as wrong options or in the claims those refer to. | 94% | 96% | 22% |

## Legal services & courts: Legislation

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `eu_corrigendum_reading` | Catch an error in a published legal text | 1,837 | The corrigendum in the Official Journal of the European Union, which prints the wrong words after 'for:' and the right words after 'read:'. Code put the two in random order. Corrections of persons' names, of acts about persons, and of punctuation or spacing alone are left out. | 55% | 59% | 50% |

## Legal services & courts: Criminal sentencing

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `guideline_range` | Check the range in a presentence report | 2,153 | Computed by code from the levels and points shown. Only cases where the result equals the final offense level, category and range that the Sentencing Commission published are kept, so career offenders, several count groups and other overrides are left out. | 25% | 100% | 21% |
| `sentence_vs_guideline_range` | Advise on the likely sentence | 20,000 | The field 'sentence relative to the guideline range' that the Sentencing Commission coded from the court's statement of reasons. The guideline facts come from the same record; the sentence itself is withheld. | 35% | 33% | 46% |

## Legal services & courts: Administrative appeals & immigration

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `veterans_appeal_granted` | Advise a veteran on an appeal | 2,442 | The words of the Board's own order ('is granted', 'is denied'), read by a fixed pattern. Only decisions of one to four issues that all ended the same way; a rating raised in part counts as granted. The issues are given in one neutral wording, because the wording of an order depends on its outcome. Issues that were sent back for more evidence are not named, and the part about them is cut. The order, the findings and every sentence in which the Board weighs the evidence are cut from the text shown. | 53% | 71% | 75% |
| `immigration_petition_type` | Sort an immigration case by the kind of petition | 2,281 | The folder in which the Administrative Appeals Office publishes the decision. Sentences with the usual words of any kind offered, sentences on procedure, form numbers and sections of law are cut from the text shown, and a kind is offered as a wrong option only if its usual words appear nowhere in the decision. | 92% | 95% | 31% |

## Manufacturing & product safety: Aircraft part defects

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `aircraft_defect_system` | Code a defect report so that failures can be counted by system | 17,006 | The first two digits of the system code (JASC) that the operator put on the service difficulty report. References to manuals, which repeat the code, are masked in the text. Systems with few reports are left out, and so is chapter 79, engine oil, which overlaps with code 7261 in the engine chapter. | 77% | 82% | 87% |
| `aircraft_defect_comes_back` | Pick the repairs that need a second look | 3,475 | The later service difficulty reports of the same aircraft with the same four-digit system code (JASC). Only systems are used, not structure, and only reports from July 2025 to 1 October 2026, so that late reports had time to arrive. The earlier reports and the share on other aircraft come from the same data and were settled before the date of the report. | 55% | 56% | 61% |

## Manufacturing & product safety: Chemical hazard classes

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `hazard_label_check` | Check a chemical label against the classification before printing | 3,536 | Classes and label elements of the harmonised list in Annex VI of the CLP regulation. Only entries whose label also follows from the rules of the regulation are used. In half of them code changed the signal word, one pictogram or one hazard statement. | 81% | 99% | 60% |
| `mixture_skin_hazard` | Classify a chemical product from its recipe sheet | 12,000 | Computed under the rule in the question. The ingredients and their classes are entries of Annex VI of the CLP regulation without special concentration limits; the percentages are drawn by code. In part of the items the classification of one ingredient is missing, and the answer is 'cannot be told' only if the classes it could have give different results. | 51% | 97% | 61% |

## Manufacturing & product safety: Product rules & labels

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `real_barcode_error` | Find wrong barcodes in a published register | 1,112 | Barcodes exactly as printed in EU Safety Gate alerts, US recalls and the US ENERGY STAR list. The wrong ones are errors in the published record; each is paired with a right one from the same register. The check digit is computed. | 62% | 95% | 50% |
| `fridge_energy_limit_check` | Check the figures on an energy label before release | 5,208 | The ENERGY STAR product list gives class, adjusted volume and federal maximum; the equations stand in 10 CFR 430.32(a)(1). Only records whose published maximum follows from the equation are used. In half of them code put in the published maximum of another product of the same class. | 49% | 100% | 55% |

## Manufacturing & product safety: Production & industry codes

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `industry_of_product` | Sort a supplier or a plant into its industry | 8,877 | The first three digits of the industry code that the Census Bureau's index of the 2022 North American Industry Classification System gives to this entry. Food, drinks, medicines and medical devices are left out. | 87% | 94% | 86% |
| `industry_code_match` | Give a plant its industry code | 8,877 | The six-digit code that the Census Bureau's index of the 2022 North American Industry Classification System gives to this entry. The wrong answers are other titles of the same industry group or subsector. | 89% | 91% | 38% |
| `factory_output_next_month` | Plan staff and materials for the next month | 20,000 | The next month's value in the same series of the Federal Reserve's index of industrial production, not adjusted for the season. Changes under 0.5% are left out. The values are the revised ones of the December 2026 release, not those known at the time. | 51% | 73% | 64% |
| `capacity_use_check` | Check the ratios in a production report | 4,760 | Output, capacity and capacity use as the Federal Reserve publishes them in its G.17 release. Only months whose three figures agree are used. In half of the tables code changed one rate by one point or more. | 88% | 100% | 59% |

## Manufacturing & product safety: Quality control & testing

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `control_chart_signal` | Stop a line when a process goes out of control | 10,647 | The Western Electric rules, applied by code to real sensor readings of a semiconductor line. Centre line and sigma are the mean and standard deviation of the 100 readings before. Windows in which two rules signal at the same reading, in which a reading lies on a line, or in which the answer depends on how the first readings are counted, are left out. | 58% | 98% | 47% |
| `engine_audit_decision` | Apply a sequential sampling plan during a production audit | 2,558 | Computed with the sampling plans for selective enforcement audits in 40 CFR part 1068, appendix A to subpart E. The tables are the published ones; the test results are drawn by code. | 37% | 97% | 51% |

## Manufacturing & product safety: Unsafe products & recalls

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `unsafe_product_risk` | Name the hazard of a product defect in a risk assessment | 6,765 | The risk type field of the alert in the EU's Safety Gate. Alerts with more than one type, and types that overlap (cuts, entrapment, suffocation, asphyxiation, other), are left out. Sentences that name the effect are removed from the text. | 86% | 91% | 96% |
| `unsafe_product_category` | File a reported product in the category list of a market surveillance office | 13,513 | The category field of the alert in the EU's Safety Gate. Left out: small categories with mixed content (gadgets, stationery, communication equipment, boats and others), and product names that the publisher files under more than one category. | 90% | 90% | 95% |
| `product_recalled_from_buyers` | Decide whether a dangerous product must be recalled from buyers or only taken off the shelves | 11,224 | The measures field of the alert in the EU's Safety Gate: yes if it lists 'Recall of the product from end users'. Left out: motor vehicles, goods stopped at the border, and alerts without a measure. The country's last 20 alerts are counted from the same data. | 67% | 76% | 80% |
| `brand_reported_again` | Decide which brands go on the watch list of a market surveillance office | 5,395 | Later alerts in the EU's Safety Gate with the same brand name, compared without case and punctuation. One item for each brand and month. Motor vehicles are left out. Only alerts with a full year of later reports are used. | 75% | 74% | 76% |
| `uk_product_risk_level` | Set the risk level of an unsafe product | 3,291 | The risk level field of the report on GOV.UK. Words that name the level, and what was done about the product, are removed from the text. | 55% | 60% | 69% |
| `recall_refund_or_fix` | Choose the remedy of a recall | 4,316 | The remedy field of the US Consumer Product Safety Commission's recall record. Recalls that offered both a refund and something else are left out, as are sentences that mention a remedy. | 57% | 82% | 87% |
| `recall_unit_check` | Tell a customer whether their unit can belong to a recall | 15,107 | Recall records of the US Consumer Product Safety Commission. The notice gives sale period, price and country of manufacture; code removes one of the three from every notice, and asks about one of the three. The fact about the unit is drawn by code. | 99% | 100% | 41% |

## Media, advertising & telecom: Adverts & marketing calls

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `call_time_allowed` | Hold or place a sales call. | 24,000 | Computed by code from the time zones of both places, with daylight saving time (47 CFR 64.1200(c)(1)). The places and their time zones come from Google's libphonenumber data; code picks the pair and the time, at least ten minutes from a limit. | 58% | 97% | 62% |
| `caller_number_reported_again` | Choose which reported numbers to block or trace first. | 18,979 | Whether the regulator's public complaint data holds a later complaint with the same caller number, received 1 to 30 days afterwards. Placeholder numbers such as 000-000-0000 are left out. | 74% | 77% | 80% |
| `real_impossible_caller_id` | Block calls that show a number nobody can own. | 934 | Computed by code with the rules in the question. The numbers are real caller numbers from complaints to the US telecom regulator; those that break a rule were made up by the caller or mistyped by the consumer. | 83% | 100% | 75% |
| `political_ad_report_on_time` | Check the deadline before an advert goes out, or after it did. | 10,789 | Computed by code from the dates and amounts in the spender's filing, with the rule in the question (11 CFR 104.4). It is not a finding by the election commission: some filings repeat an advert that an earlier report had already shown. | 63% | 100% | 92% |
| `real_ad_running_total` | Check a spending report before it is accepted. | 547 | Computed by code with the test in the question, with a tolerance of $1. The figures are the spender's own, from filings with the US Federal Election Commission. | 50% | 100% | 73% |

## Media, advertising & telecom: Books, rights & museum collections

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `copyright_renewed` | Choose which old books to check first before a library puts them online. | 24,000 | Whether the New York Public Library's file of US renewal records holds a renewal with the same registration number and date. Books whose number or title turns up in a renewal under another date are left out. A renewal that the file misses would count as no. | 57% | 58% | 80% |
| `museum_object_class` | Catalogue a new object from its label text. | 14,214 | The Classification field of the Museum of Modern Art's own collection data. | 78% | 81% | 86% |

## Media, advertising & telecom: Broadcast standards

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `broadcast_complaint_upheld` | Settle a complaint with the viewer, or defend the broadcast. | 1,572 | Whether the decision is in the Authority's own list of upheld decisions. Code also reads the outcome line or the closing sentence of the decision, and leaves the case out when the two do not agree. Only the part before the Authority's reasoning is shown. Code hides the names of people it can find. | 70% | 77% | 75% |
| `complaint_raises_standard` | Send a complaint to the right part of the code. | 6,150 | The list of standards that the Broadcasting Standards Authority shows beside the decision. A case is used only if its text has a word that points to every standard on the list. | 53% | 75% | 55% |

## Media, advertising & telecom: Network operations

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `route_origin_validity` | Accept, drop or down-rank a route by its RPKI state. | 24,000 | Computed by code with the rule of RFC 6811. The address block and its origin AS are real, from a daily list of announced blocks; the authorisations are written by code for this exercise and are not real registry entries. | 48% | 99% | 50% |
| `next_hop_for_address` | Trace where traffic for an address goes before changing a route. | 24,000 | Computed by code: longest prefix match. One prefix is a block that a network really announces; the other rows and the port names are written by code around it. | 57% | 99% | 18% |

## Media, advertising & telecom: News & publishing

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `news_code_for_definition` | Map the topic codes of two news systems onto each other. | 5,923 | The definition and the names belong to the same entry of the IPTC Media Topics list. The wrong names are the topic's closest neighbours in the same list, shown in the same language. | 96% | 95% | 19% |
| `news_headline` | Attach the right headline to a story in a content system. | 9,996 | The headline of the same Wikinews article. The wrong headlines are real ones: three that share the most words with this story, and one from an article close to it in time. A headline from the same weeks that shares a word with the right one, or many with the story, is left out: it may be about the same event. | 100% | 100% | 67% |
| `statement_in_news_story` | Check a claim in a summary against the story before it runs. | 7,266 | A sentence of a Wikinews story with its numbers and dates written another way. Code leaves it true, changes one number, or takes the sentence out of the story shown. | 93% | 97% | 42% |
| `story_filed_under_topic` | Tag a story for topic pages and alerts. | 21,095 | The topics that Global Voices editors gave the story. Code hides the names of people it can find. A no means that they did not choose the topic; it does not prove that the topic would be wrong. | 65% | 69% | 54% |

## Media, advertising & telecom: Telecom services & numbering

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `phone_number_type` | Rate, route or block a call by the kind of number. | 8,370 | The number range's type in Google's libphonenumber metadata, which is kept from national numbering plans. Code draws a number from the range, hides the last digits, and keeps it only if 80 random completions all fall in the same single type. | 55% | 64% | 43% |
| `broadband_funding_outcome` | Check which funding requests need more evidence before they are filed. | 23,942 | The final status and commitment of the same request in the administrator's data, set months after the application; the application is shown in its original version. A difference of up to $1 counts as all. | 51% | 64% | 66% |
| `funding_request_adds_up` | Check a funding request before it is filed. | 21,632 | Real E-Rate requests whose figures agree. In half of them code changes one figure by 0.5% to 10%. | 75% | 100% | 55% |
| `network_equipment_type` | Sort purchase lines by type before an eligibility check. | 5,510 | The product type that schools and libraries chose for the line on their E-Rate application. A model is used only if applications from at least two states name it and all of them chose the same type. Code joins two types that applicants use for the same products: licences, and operating system software. | 76% | 81% | 65% |

## Customer service & office support: Help desk & customer service

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `support_next_step` | Take the next step under a written policy, or hand the case over | 18,345 | The next button in the log of the chat tool. The chats are role plays: paid workers played the customer and the agent of a made-up shop, and the agents followed the procedure shown. The log after this point is withheld. Chats in which most buttons are not in the procedure of the case are left out. | 78% | 85% | 80% |
| `support_case_type` | Recognise what a customer wants | 8,717 | The case the customer's player was given before the chat (the scenario field). The chats are role plays: paid workers played the customer and the agent of a made-up shop. The agent's buttons are withheld. Chats in which most buttons are not in the procedure of the case are left out, because the players then played another case. | 80% | 86% | 96% |
| `support_request_queue` | Route a request to the right queue | 24,000 | The Stack Exchange site on which the request stands open with an accepted answer. The dump is under CC BY-SA 4.0; no open set of real help requests with recorded outcomes was found under a freer licence. | 88% | 93% | 78% |
| `support_request_moved` | Send a misrouted request to the right queue | 6,121 | The Stack Exchange site to which users with moderation rights moved the question, from the later migration record. Queue names are ours, one per site. The dump is under CC BY-SA 4.0; no open set of real help requests with recorded outcomes was found under a freer licence. | 81% | 91% | 85% |
| `support_request_closed` | Answer a request as it stands, or send it back | 24,000 | The later closing record of the question on Stack Exchange, with its reason, or an accepted answer on a question that stayed open. The people who closed a question voted on it, so a different group could have decided otherwise. The text is the question as it stands in the dump, after any edits. The dump is under CC BY-SA 4.0; no open set of real help requests with recorded outcomes was found under a freer licence. | 48% | 53% | 56% |
| `support_same_question` | Find the earlier request that a new one repeats | 15,318 | The later duplicate mark on Stack Exchange. The wrong options are earlier requests of the same queue to which other requests were closed as duplicates, chosen for the words they share with the new one. Requests linked to each other in any way are never offered together. The dump is under CC BY-SA 4.0; no open set of real help requests with recorded outcomes was found under a freer licence. | 86% | 89% | 26% |
| `support_reply_match` | Pick the stored reply that answers a request | 24,000 | The answer that the person who asked marked as accepted. The wrong options are accepted answers to other requests on the same topic, chosen for the words they share with this one. The dump is under CC BY-SA 4.0; no open set of real help requests with recorded outcomes was found under a freer licence. | 92% | 94% | 30% |

## Customer service & office support: Records, documents & forms

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `document_kind` | File an incoming document under the right type | 24,000 | The content type under which the department filed the document on GOV.UK. Types that a reader cannot tell apart are merged (press release and news story; written and oral statement; medical safety alert and drug safety update) and six vague or self-evident types are left out. | 80% | 82% | 90% |
| `retention_period` | Set how long a kind of record is kept | 4,837 | The retention period in the published schedule of the state archives, sorted into bands by code. The period counts from the event in the schedule, such as the end of the year or the closing of the case. Series with two periods, with no fixed period or with a period tied to a person's age are left out. | 21% | 47% | 49% |
| `record_disposal_due` | Destroy, transfer or keep a file | 6,898 | Worked out by code from a rule in the published schedules of the Washington State Archives. The dates of the file are made by code. | 65% | 100% | 68% |
| `translation_matches` | Check a translation before it is sent out | 6,584 | English and French descriptions that Canadian federal departments published side by side. In half of the items code changed the French text: one sentence dropped, one sentence replaced by one from another description of the same department, or one number changed. Pairs whose sentence counts or numbers differ as published are left out; small differences in wording between the published texts remain. | 88% | 94% | 52% |
| `spreadsheet_formula_result` | Check a formula in a sheet | 11,990 | The formula and its result are worked out by code over real rows of the travel expenses that Canadian federal bodies publish. Wrong options are typical slips: a row too few or too many, the condition left out, or the wrong column. | 46% | 100% | 22% |

## Customer service & office support: Registers, matching & data entry

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `merge_company_records` | Merge two records in a customer or supplier file, or keep them apart | 4,174 | Yes: the issuer of legal entity identifiers later marked one of the two records as a duplicate and named the other as the one to keep. No: a record with a close name, nearly always in the same country, that has its own valid identifier and its own register number. Register numbers are withheld. Pairs whose names share no word are left out, because a change of name cannot be seen from the record. Records of family trusts and sole proprietors are left out, and most pairs with the same name on both sides are left out to keep the question open. | 83% | 84% | 66% |
| `typed_record_check` | Check a typed record against its source | 9,134 | A record of the legal entity identifier register. The database entry is made by code from the same record, with other field names, order, capitals and date style. In half of the items code then puts one typing slip into one field: two neighbours swapped, a wrong key, a character lost or doubled, or a date moved by a day, ten days or a month. | 99% | 100% | 53% |

## Customer service & office support: Scheduling & travel

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `meeting_invite_check` | Check a calendar entry against the notice | 19,701 | Meeting notices of US federal agencies with one date and one start time, with or without an end time. Code wrote each invitation from the notice, in one of several layouts, and in most items changed one fact. Where the notice gives no end, code made one up in part of the items. | 87% | 99% | 37% |
| `meeting_local_time` | Put a meeting into a calendar in another time zone | 8,922 | The date, start time and time zone in the notice of a US federal agency, converted by code with the time zone rules of the IANA database (Python zoneinfo). Wrong options are typical slips: one hour off, the wrong direction, the wrong day, or the end time. Notices that name standard time in summer, or daylight time in winter, are left out. | 48% | 99% | 22% |
| `real_meeting_weekday` | Catch a wrong date before people travel | 780 | Meeting notices as US federal agencies published them. Code compared each weekday with the calendar. The wrong pairs are the agencies' own slips, in the weekday, the day, the month or the year; each is paired with a notice that is right. | 76% | 100% | 50% |
| `real_travel_claim_total` | Accept or return an expense claim | 1,812 | Travel expenses exactly as Canadian federal bodies published them. Code added the parts. The claims that are off by five dollars or more are the publishers' own errors; each is paired with a claim that adds up. Smaller gaps are left out, because many bodies round each part to whole dollars. | 77% | 100% | 50% |
| `per_diem_total` | Check a travel claim against the per diem rates | 5,422 | Worked out by code from the published rates of the US General Services Administration for the place and fiscal year, with 75 percent of the meals rate on the first and the last day. The trips are made by code. Wrong options are typical slips: full meals on travel days, one night too many or too few, or one season's rate for all nights. | 38% | 100% | 21% |

## Medicines & medical devices: Device classification & clearance

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `device_risk_class` | Set the risk class of a device before choosing the route to market | 6,541 | The device class in the FDA's product classification database. Sentences that name a class or a premarket route are removed from the description. | 60% | 72% | 64% |
| `device_review_panel` | Send a device file to the right review panel | 6,154 | The medical specialty field of the FDA's product classification database. | 79% | 82% | 62% |
| `device_type_for_clearance` | Choose the product code for a new device | 24,000 | The product code the FDA assigned to the 510(k) clearance, by its name in the classification database. Wrong options are types from the same medical specialty, under other regulations, that share words with the product's name or with the right type. Types with nearly the same name as the right one are left out, and so are products whose name shares no word with their type. | 90% | 89% | 48% |
| `device_cleared_within_90_days` | Plan a launch date around a premarket review | 16,000 | The decision date in the FDA's 510(k) database, compared with the date received. Only submissions that were cleared are in the database. The decision date is withheld. | 50% | 58% | 66% |
| `cleared_device_later_recalled` | Decide which newly cleared devices to watch more closely | 9,674 | The FDA's device recall database, joined by the 510(k) number that the recall names. A device without a match had no recall on record that names its clearance; a recall that names no clearance number would be missed. | 52% | 56% | 65% |

## Medicines & medical devices: Device recalls & incident reports

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `device_recall_cause` | Send a recall to the team that has to fix the cause | 6,571 | The root cause that the FDA recorded for the recall, in 28 of its categories put into five groups. Recalls coded 'other', 'unknown', 'employee error' or 'under investigation' are left out, and so are events with more than one group and reasons that also use words of another group. | 90% | 89% | 81% |
| `recall_record_answer` | Answer a question about a recall from its record, or say that the record is silent | 12,548 | A field of the FDA's recall record: units covered, day the recall began, day it ended, or premarket number. In about four of ten items code removed the line that holds the field, and then the right answer is that the record does not say. Records that repeat the value elsewhere are left out, and so are questions about the first day when the text gives other dates. Sentences with contact details are removed. Wrong options are other values from the record or changed values. | 99% | 100% | 29% |
| `device_incident_outcome` | Decide what kind of report an incident needs, and how fast | 15,996 | The event type box of the FDA's incident report form, filled in by the reporter. The FDA removed names from the narrative. | 85% | 85% | 88% |
| `device_problem_code` | Code an incident so that trends can be counted | 19,998 | The device problem term on the FDA incident report. Only reports with exactly one term are used. Terms that mean nearly the same never stand together among the options. Wrong options are terms from other groups, first those used for the same type of device. | 90% | 90% | 34% |
| `incident_report_on_time` | Check that an incident report met its deadline | 6,444 | Day count between two dates of the FDA incident report as filed. Reports near the limit are taken more often than others. | 76% | 100% | 83% |
| `real_recall_device_identifier` | Accept or query a device identifier in a recall notice | 94 | Device identifiers exactly as printed in FDA recall records, after the marker (01) or 'UDI'. The wrong ones are errors in the published record, each with a valid identifier from another recall for company. The GS1 rule is computed by code. | 53% | 99% | 50% |

## Medicines & medical devices: Medicine approval & development plans

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `new_drug_application_type` | Predict the review class of a planned application | 2,783 | The submission class code on the original application in Drugs@FDA. The earlier approvals shown were found by code: new drug applications in the same file that share the first ingredient word and were approved before. Applications whose class does not fit this list are left out, such as a new dosage form when the same form was approved before. | 80% | 91% | 67% |
| `drug_protection_in_force` | Check when a generic medicine could be launched | 4,997 | Count by code over the expiry dates that the FDA's Orange Book lists for the product. The date asked about is chosen by code. | 57% | 100% | 24% |
| `paediatric_study_waived` | Decide whether to ask for a waiver or to plan paediatric studies | 1,965 | The decision type in the EMA's table of paediatric investigation plans. Modifications and refusals are left out. | 58% | 73% | 78% |
| `orphan_designation_dropped` | Judge whether a rare-disease programme will be kept going | 2,529 | The status in the EMA's table of orphan designations on the day of the download, for designations made before 2022. Refused designations are left out. | 52% | 55% | 59% |

## Medicines & medical devices: Medicine labels, packs & alerts

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `drug_label_section` | Put a statement in the right section of a label | 19,999 | The section of the FDA structured product label that holds the passage. Headings, section numbers and cross-references are removed, and the passage is taken from inside the section. | 91% | 92% | 92% |
| `claim_vs_medicines_alert` | Check a safety message to customers against the regulator's alert | 4,070 | Alerts, recalls and Drug Safety Update articles of the UK medicines regulator. Half of the statements are a sentence of the passage; in the other half code replaced one number, often with another number from the same passage. In both halves code may print numbers and dates in another form. | 99% | 100% | 56% |
| `pack_total_active_ingredient` | Work out the quantity of a controlled or costly substance in a shipment | 12,274 | Product by code of the pack description and the strength in the FDA's National Drug Code directory. Wrong options leave out a level of the pack, misread the strength or slip a digit. | 62% | 99% | 22% |
| `standard_drug_name_match` | Map a product to the standard drug list before ordering or billing | 11,754 | The RxNorm concept that openFDA links to the product's label. Only labels with one product and one clinical drug concept are used, and only if the strengths of the listing agree with the concept to within 2%. Wrong options are current RxNorm drugs with the same ingredient in another strength, volume or form. | 92% | 99% | 42% |
| `canada_drug_schedule` | Decide how a medicine may be sold | 5,931 | The schedule field of Health Canada's Drug Product Database. Products with two schedules are left out, except biological products that are also on prescription. The three groups of controlled drugs are merged. | 87% | 89% | 83% |

## Government & public services: Benefits casework

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `snap_benefit_amount` | Work out a household's food benefit from verified income and costs | 1,709 | The federal benefit formula stated in the content, worked out by code from the household's figures. Only households are used where the result equals the benefit in the Department of Agriculture's quality control file. The other options are results of common slips. | 37% | 100% | 21% |
| `snap_budget_correct` | Check a caseworker's budget before the benefit is issued | 1,924 | The steps of the federal benefit formula, worked out by code from a household's figures in the Department of Agriculture's quality control file. In about half of the items code put one slip into one step and carried it through to the benefit; the slip is recorded. | 63% | 100% | 61% |
| `real_benefit_payment_error` | Find benefit payments that were wrong | 6,000 | The finding of the federal quality control review of the payment (amount correct, overissuance, underissuance). The household's figures are those the reviewer established. Kept only where the paid amount, the error the reviewer recorded and the benefit from the established figures fit together, and where the error is more than $10. | 43% | 99% | 63% |

## Government & public services: Planning & review of federal rules

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `rule_significance` | Decide which draft rules go to the White House for review and need an economic analysis | 12,522 | The priority the agency gave the rule in the US Unified Agenda, in the newest entry. 'Info./Admin./Other' and 'Routine and Frequent' are one answer, and so are 'Economically Significant' and its 2023 to 2025 name 'Section 3(f)(1) Significant'. Entries whose text says how significant the rule is are left out. | 42% | 50% | 63% |
| `rule_code_title` | Place a new rule in the right title of the code | 15,681 | The Code of Federal Regulations citation the agency entered in the US Unified Agenda. Rules that touch more than one title are left out; the agency is withheld and citations are cut from the text. | 93% | 97% | 92% |
| `rule_dropped` | Judge which announced rules are likely to happen before preparing for them | 12,220 | The action that closed the rule in a later edition of the US Unified Agenda. The rule is shown as the agency first announced it, before any final rule. Rules still open, or closed in another way, are left out. | 72% | 77% | 76% |
| `rule_on_schedule` | Plan around the date an agency gives for a rule | 16,143 | The date of the same step in later editions of the US Unified Agenda, against the month planned in the edition shown. A step counts as more than a year late or never taken when an edition over a year after the planned month still gives no date for it, or when the rule was withdrawn. Where the record does not settle it, the rule is left out. One edition per rule, chosen by a hash. | 40% | 50% | 54% |

## Government & public services: Public buying

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `federal_purchase_category` | File a purchase under the right product or service group so that suppliers find it | 20,805 | The product and service code of the notice on SAM.gov: the first two digits for goods, the first letter for services. The codes, the stock numbers that contain them and contacts are cut from the text. Small groups and 'miscellaneous' are left out. | 57% | 64% | 63% |
| `notice_open_to_whom` | Check whether a firm may bid before work on an offer starts | 1,878 | The set-aside field of the notice on SAM.gov. Kept only where a sentence of the notice says the same, found by code. Notices for a single supplier are left out. | 100% | 100% | 82% |
| `contract_entry_matches_notice` | Check a contract entry against the published notice before it is registered | 3,250 | The amount, the term and the contract number of a hearing notice in The City Record, copied by code into a short entry. In about half of the items code changed one of them, and the change is recorded. | 98% | 100% | 53% |
| `contract_term_date_or_unstated` | Take the term of a contract from a notice, and see when it is not there | 3,449 | The first and the last day of the contract term, read by code from the hearing notice in The City Record. In part of the items code removed every sentence about the term, and then the right answer is 'The notice does not say'. The wrong dates come from the same notice where it has others, and else lie a year or a month away. | 99% | 99% | 19% |

## Government & public services: Requests, petitions & questions to government

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `citizen_request_type` | Log a call to the city under the right request type, which decides the crew that gets it | 24,000 | The request type under which the 311 service of Baton Rouge logged the call. The type is withheld and house numbers are removed. Calls that seem to name a person or give a contact are left out. Types that overlap with another one (such as the status of a same-day collection) are left out. | 73% | 77% | 76% |
| `petition_accepted` | Check a petition against the rules before it is published | 5,519 | The petition's state and the rejection code on the petitions site of the UK Parliament. Petitions rejected as duplicates, as already happening or for their wording are left out, because the text alone does not show that. Only petitions of the Parliament elected in July 2024, because the code for local matters is new and older local petitions were filed as outside the Government's responsibility. Names of persons are removed, and petitions about what happened to a private person are left out. | 46% | 52% | 72% |
| `petition_support` | Plan which petitions will need a Government response | 14,889 | The number of signatures on the UK Parliament's petitions site after the petition closed. The petition is shown as it opened. | 24% | 28% | 44% |
| `question_department` | Route a parliamentary question to the department that has to answer it | 19,388 | The answering department in the UK Parliament's record of written questions. The words that name the minister are removed, and questions that name the department elsewhere are left out. Up to June 2026, when three departments were merged. | 76% | 83% | 70% |

## Government & public services: Access to government records

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `access_request_institution` | Send a request for records to the institution that holds them | 24,000 | The institution that completed the request, from the Government of Canada's list of completed access-to-information requests. Left out are requests that name the institution or its initials, that say 'your department', that any institution could get (staffing, pay, travel, lists of briefing notes), or that say little beyond a file number, and requests that may name a person or give a street address. A subject can touch more than one institution; the answer is the one that had the request. | 55% | 68% | 59% |
| `access_request_outcome` | Tell a requester what to expect, and plan the review of a request | 24,000 | The disposition the institution recorded when it completed the request. The number of pages released is withheld. Requests that may name a person or give a street address are left out. 'All exempted' and 'all excluded' are one answer. | 39% | 57% | 50% |

## Government & public services: Official statistics & coding

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `occupation_for_job_description` | Code a survey answer to an occupation | 18,020 | The occupation code that the US Census Bureau's coding staff gave to this answer in the American Community Survey. The wrong options are codes that the Bureau gave to other people with the same or a similar job title, and neighbours in the code list. Residual codes ('other ...') are left out. | 72% | 74% | 27% |
| `industry_for_job_description` | Code a survey answer to an industry | 22,022 | The industry code that the US Census Bureau's coding staff gave to this answer in the American Community Survey, taken up to its sector by the ranges of the Bureau's code list. Answers whose words for the employer the Bureau spread over many sectors ('service', 'sales') are left out: the coders also saw the employer's name, which is not published. | 82% | 85% | 74% |

## Retail, wholesale & e-commerce: Customers, credit & returns

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `order_line_later_credited` | Pick the order lines to check before they leave the warehouse | 14,000 | The credit notes in the wholesaler's own ledger: one for the same customer and product within 60 days after the order. The customer is a number in the source. | 41% | 46% | 70% |
| `return_request_decision` | Accept, cut or refuse a return | 9,880 | Invoices from a real wholesaler's ledger. Code writes the policy, earlier returns and the request, and computes the answer from them. | 54% | 100% | 29% |
| `retailer_gone_in_three_years` | Judge how long a small shop is likely to last before giving it credit | 20,000 | The end date in the retailer file of the US Food and Nutrition Service. The history at the address was built by code from the same file, with nothing later than the date shown. | 48% | 54% | 67% |

## Retail, wholesale & e-commerce: Deliveries & stock

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `delivery_matches_order` | Book in a delivery, or stop it at the goods-in desk | 9,931 | Real orders from a wholesaler's ledger. Code writes the delivery note from the order in another sequence and layout. In half of the items it then changes one quantity, puts in another product that the wholesaler sells, or drops one line. | 98% | 100% | 49% |
| `fresh_item_runs_out_tomorrow` | Order more of a fresh product for tomorrow, or not | 19,447 | The hourly stock record of the next day, from the files of Dingdong, a grocery chain in China. Shops and products are numbers in the source, and sales are scaled by a factor that is not given. | 60% | 62% | 59% |
| `fuel_runs_out_next_week` | Send the tanker earlier to a station that is likely to run dry | 20,000 | The stock-outs that French filling stations must report to the government's fuel price site, with the time each one starts. Only stations that ran out at least once in the last 60 days are asked about. | 69% | 74% | 73% |
| `fuel_stock_out_length` | Tell customers when a sold-out product will be back | 20,000 | The time between start and end of the stock-out, as the station reported them to the French government's fuel price site. | 43% | 45% | 38% |

## Retail, wholesale & e-commerce: Packs, barcodes & labels

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `retail_barcode_check_digit` | Reject a mistyped barcode before it enters the product file | 10,384 | Barcodes of real products in USDA's branded foods file and Best Buy's data set whose check digit is right. In half of them code changed one digit or swapped two neighbouring digits, and the rule in the question, computed by code, then fails. | 52% | 92% | 52% |
| `real_retail_barcode_check_digit` | Reject a mistyped barcode before it enters the product file | 1,582 | Barcodes exactly as they stand in USDA's branded foods file. The wrong ones were published like that; each is paired with a right one of the same length. The label is the rule in the question, computed by code. | 41% | 93% | 50% |
| `real_net_contents_mismatch` | Check the net quantity on a label before it goes to print | 2,370 | Net contents exactly as they stand in USDA's branded foods file. The mismatches were published like that; whether the label or the record is wrong is not known. Each is paired with a pack whose figures agree. Mismatches by a whole factor, such as one bar against a box of six, and pounds followed by extra ounces are left out. | 76% | 100% | 50% |
| `allergen_statement_names` | Check the allergen statement of a food label against its ingredients | 5,882 | The 'Contains:' statement that the maker printed after the ingredients, as recorded in USDA's branded foods file. The statement is cut from the text shown. Statements with anything but plain allergen names are left out. At most 40 products of one brand are used, and nobody is asked about tree nuts where coconut is an ingredient. For each allergen, half of the items are 'yes'. | 98% | 98% | 59% |

## Retail, wholesale & e-commerce: Prices & offers

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `cheapest_shop_for_quantity` | Choose where to buy a given quantity when shops run multi-buy offers | 8,139 | Computed by code from the prices and offers that the Hong Kong Consumer Council collected that day. The shops are shown as numbers and the offers in one wording, because some chains are nearly always the cheapest. Items with an offer that code cannot read, or with two shops within 1 percent of the lowest cost, are left out. | 56% | 98% | 33% |
| `was_price_allowed` | Clear a price reduction claim before it is advertised | 4,209 | The prices are what Malaysian price inspectors recorded in one shop, from the government's PriceCatcher data. Code picked the date of a real price cut and a 'was' price from the record, and computed the answer. The rule is that of the European Union's price indication directive, applied here as an exercise. | 61% | 100% | 56% |
| `sale_still_on_next_month` | Buy now or wait: judge how long a competitor's promotion will run | 14,496 | The flag and the price that collectors for the UK's consumer price index recorded for the same item in the same shop one month later. Items that were then missing, replaced or out of stock are left out. | 64% | 64% | 55% |

## Retail, wholesale & e-commerce: Product listings & catalogues

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `listing_answers_question` | Answer a customer's question from the listing, or say that it is not stated | 20,834 | Amazon's own listings with their specification fields. The reply is the value of a field, or code puts in the value of another product of the same type, or code removes the line that would settle the question. A line is only removed where the rest of the listing has no word or number of that kind, and sizes and weights are only asked about where the text above gives none. In all items code also leaves out other lines at random, so a missing line tells nothing. | 93% | 98% | 53% |
| `grocery_shelf_category` | Put a new grocery line on the right shelf | 10,814 | The category field of the product's record in USDA's branded foods file, which brand owners and a label data company fill in. Categories named 'other' and those that overlap others by their names are left out. | 84% | 86% | 86% |
| `same_product_listing` | Merge or keep apart two supplier records of a product | 11,034 | The barcode of the two records in USDA's branded foods file, which is withheld. A 'yes' pairs the oldest and the newest record of one barcode, whose descriptions differ. A 'no' pairs records of two barcodes of one company with similar descriptions, and only where the pack size or the ingredients differ. Pairs are matched so that descriptions are equally alike in both groups. | 78% | 81% | 62% |
| `electronics_shelf` | Choose the shelf of a new product | 24,000 | The lowest category of the product in Best Buy's open data set. Wrong options are neighbouring categories under the same parent, or under the parent above it. | 92% | 92% | 43% |

## Science & research: Patent filings

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `patent_ipc_class` | Route a patent application to the right examining unit | 23,998 | The classification symbols on the Canadian Patent Database record, given by patent offices. Only applications whose symbols all lie in one class are used. Class names are shortened from the official ones. | 88% | 93% | 69% |
| `patent_claim_reference` | Check the formalities of a claim set before filing | 4,996 | Claim sets of Canadian patent applications as laid open or granted, cut to the start of each claim. Code checked that the original references all follow the rule. Sets with a use claim are left out, because a use claim is a kind of its own. Code then pointed one dependent claim at a different earlier claim: in half of the items at one about another kind of thing, in the other half at one about the same kind. Both halves therefore have a reference rewritten, and no rule about claim numbers alone can tell them apart. | 71% | 95% | 54% |

## Science & research: Research funding

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `nih_institute` | Refer a grant application to the right institute | 23,999 | The administering institute on the NIH RePORTER record. Names and acronyms of the institutes are masked. Many projects would fit two institutes. | 74% | 76% | 70% |
| `nserc_evaluation_group` | Route a proposal to a review committee | 24,000 | The committee code on the council's award record. The applicant proposes the group and the council decides. | 79% | 82% | 79% |

## Science & research: Literature indexing

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `preprint_subject` | File a new manuscript under the right subject | 17,613 | The primary category on the arXiv record: chosen by the authors and checked by arXiv's moderators, who may change it. Categories that overlap strongly with a listed one are left out. | 80% | 80% | 68% |
| `study_type` | Screen abstracts for an evidence review | 24,000 | The publication type on the PubMed record. Titles are withheld, sentences that name one of the types are cut, and articles with more than one of these types are left out. Until 2018 people at the library assigned these fields with the help of a program's suggestions; for some journals they only reviewed the program's choice, and the record does not say which. | 83% | 82% | 84% |
| `main_mesh_heading` | Index an article with the right subject heading | 14,051 | A Medical Subject Heading marked as a major topic on the PubMed record. Wrong options stand next to it in the same branch of the heading tree and were not assigned to the article; headings above or below an assigned one are left out. Until 2018 people at the library assigned these fields with the help of a program's suggestions; for some journals they only reviewed the program's choice, and the record does not say which. | 91% | 95% | 52% |
| `conclusion_agrees` | Check that a summary of a study states the direction of its result correctly | 4,812 | Structured CC BY abstracts, shown without their conclusions section. The statement is a sentence of that section. In half of the items code replaced one word by its opposite, such as higher by lower, at a place where the word states the finding. | 85% | 91% | 58% |

## Science & research: Retractions & reported statistics

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `paper_later_retracted` | Choose which papers to check again before relying on them | 17,440 | PubMed's Retracted Publication mark, set after the notice appeared. Each retracted paper is matched by code with a paper of the same journal and year that carries no such mark, so journal and year say nothing. Authors are withheld. A retraction may be for an honest error. | 58% | 55% | 66% |
| `p_value_for_statistic` | Check a reported p-value against its test statistic | 19,859 | Computed by code from the test statistic and the degrees of freedom shown, which were printed in a published article. The wrong options are other p-values, among them the one-sided value. | 69% | 100% | 26% |
| `real_p_value_too_small` | Find p-values in a manuscript that do not fit the statistics | 834 | Computed by code from the numbers exactly as printed in published articles. An error is counted only when the printed value is below 40% of the value that fits, so one-sided tests and rounding do not count; larger values, which a correction for many tests can explain, are left out. The error may lie in any of the numbers. | 78% | 98% | 50% |
| `percent_total_missing` | Check the figures of a paper before it is printed | 1,489 | Sentences of the results of CC BY articles, and of their abstracts, in which all such figures agree as published. In a third of the items code changed one count or one percentage by at least three points; in another third it removed the total of one pair, so that percentage can no longer be checked and the figure removed is nowhere else in the sentence. | 68% | 97% | 45% |
| `real_percent_error` | Check the figures of a paper before it is printed | 236 | Computed by code from sentences of the results and abstracts of articles exactly as published. The mismatches are the published papers' own; each is paired with sentences that agree. Code leaves out a pair that can be read in another way: a year or a length of time as the total, a rounded or weighted figure, the share of the rest, or a second percentage beside it that does fit. | 62% | 98% | 50% |
| `retraction_reason` | Record why a paper was withdrawn | 1,560 | The reason codes that Retraction Watch staff entered for the retraction, grouped by a fixed list of codes. Image problems are the commonest reason on this record and stay the commonest here. A notice is used only when every code of the record either falls in one group or names no cause at all, so that no second cause is on the record, and only when the notice itself writes about the matter the codes name. The names of the article's authors are masked, sentences on who agreed or responded are cut, and notices whose record reports a finding of misconduct against a person are left out. | 94% | 94% | 94% |

## Science & research: Peer review & corrections

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `referee_verdict` | Turn a referee report into an editorial decision | 16,274 | The recommendation field that the reviewer set on an F1000-type open review platform. Sentences of the report that name a verdict are cut, and the reviewer's name is withheld. | 60% | 60% | 74% |
| `correction_by_publisher` | Decide who is responsible for an error before a correction is published | 3,909 | The type in the title of the notice, set by the journal. The title is withheld and the two terms are masked. | 67% | 71% | 68% |
| `real_corrected_wording` | Spot which of two versions of a sentence is wrong | 2,580 | The correction notice that the journal published later, which quotes the old and the new wording. Both wordings are shown exactly as quoted, in random order. The errors are the published papers' own. | 63% | 70% | 50% |

## Science & research: Specimens, structures & registers

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `real_specimen_coordinate_error` | Repair specimen coordinates before a map or a model uses them | 2,022 | An automatic check of the Global Biodiversity Information Facility, kept only where the facility's own gazetteer agrees with it: the published point does not fall in the country on the label, and the repaired point does. Records whose points fall in no country at all, at sea for instance, are left out, because the check cannot be confirmed for them. The coordinates are shown as the museum published them. The errors are the museums' own. | 78% | 100% | 28% |
| `protein_structure_class` | File a new structure under the right class | 24,000 | The classification in the entry's header, proposed by the depositors and set by the archive's staff. Titles that contain the class name are left out, and each title is used once. | 63% | 69% | 54% |
| `organisation_name_match` | Link an affiliation to an organisation identifier | 24,000 | The other names on the organisation's record in the Research Organization Registry, kept by the registry's curators. Wrong options are the registered organisations in the same country whose names look most alike. Names that several organisations share are left out. | 92% | 96% | 31% |

## Software engineering: Bugs & issue triage

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `commit_that_caused_bug` | Find the change that broke something | 15,860 | The commit that the fix names in its `Fixes:` trailer, which is removed from the text shown. All options are earlier commits that touched the same files. | 68% | 71% | 40% |
| `issue_type` | Sort new issues | 10,134 | The label that the project's maintainers gave the issue. Issues with labels of two kinds are left out, and so are the headings of the project's issue form. | 77% | 77% | 83% |
| `issue_team` | Route an issue to the team that owns it | 5,356 | The one `sig/` label on the closed issue in Kubernetes' tracker, set by the reporter, by a maintainer or on their command. Issues with two groups are left out. Commands and mentions that name a group are removed from the text. The wording of the options is ours, after the project's own list of groups. | 80% | 82% | 70% |
| `issue_component` | File an issue under the right part of the product | 17,242 | The area label on the issue. An option is left out if the issue also carries it, and so are labels that are not about a part of the product. Wrong options are other area labels of the same project. | 92% | 94% | 50% |
| `issue_priority` | Decide what to work on first | 2,456 | The priority label that the Flutter team's triage gave the issue. The meaning of the levels follows the team's published issue guide. | 30% | 47% | 50% |
| `issue_outcome` | Decide which reports to look into first | 9,276 | The closing reason and closing label on the tracker, set after the report was written. Issues whose reason and label disagree are left out. | 31% | 47% | 62% |
| `faulty_file` | Find where a reported bug sits | 3,518 | The commit that closes the issue, as its message says, and that changes one source file besides tests. Wrong options are files of the same project that lie nearest and that no commit changed for this issue. | 71% | 78% | 33% |

## Software engineering: Code behaviour

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `function_description` | Find the function that does what is needed | 16,000 | The first paragraph of the function's own docstring, which is cut out. The function's name is replaced by f. Wrong options are docstrings from the same file or folder. | 93% | 94% | 53% |
| `function_was_altered` | Review a generated or edited function | 16,000 | Functions as published, with their own docstring. In half of the items code changes one operator, constant, condition or loop statement to its opposite. The unchanged ones were not tested for bugs of their own. | 73% | 91% | 51% |
| `exception_to_raise` | Choose the error a caller can handle | 4,338 | The exception class in the published code. It is cut out at the marked place, and code that raises or names the same class elsewhere in the text shown is left out. | 69% | 82% | 68% |
| `log_level` | Choose what wakes somebody up | 16,000 | The method that the published code calls (trace, debug, info, warn or error). It is cut out at the marked place. Code before the call is shown. | 61% | 64% | 55% |
| `program_output` | Predict what a piece of code does before running it | 9,000 | The program was run. Wrong options are what the program prints after one operator, constant or condition is changed. | 90% | 99% | 20% |

## Software engineering: Code review & change risk

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `commit_later_reverted` | Decide which changes need a second look before they are merged | 15,665 | Links in the project's own history: a later commit says that it reverts this one, by commit id, pull request number or quoted title, within a year. Commits without such a link count as kept. Both answers are equally common within each project and year. Pull request numbers, links and names are withheld. | 50% | 54% | 62% |
| `commit_introduced_bug` | Decide how much testing a change needs | 15,888 | `Fixes:` trailers of later commits. DPDK, Mesa, Open vSwitch and OVN ask authors to name the commit that introduced the bug they repair. Both answers are equally common within each project and year. A bug that nobody has found or named counts as no. | 53% | 57% | 66% |
| `commit_change_type` | Sort changes for the changelog and the next version number | 15,383 | The type prefix of the commit's subject under the Conventional Commits rule (feat, fix, docs, refactor, test, build or ci, perf). The prefix is removed from the text shown. | 68% | 68% | 72% |
| `fix_belongs_on_stable` | Pick the fixes that go into a maintenance release | 15,889 | The author's own trailer: `Cc: stable@dpdk.org` in DPDK, `Cc: mesa-stable` or a release number in Mesa, `MFC after:` in FreeBSD. All trailers are removed from the text shown. Both answers are equally common within each project and year. | 47% | 52% | 75% |
| `diff_matches_message` | Check a commit before approving it | 11,452 | Real commits. In half of the items code replaces the message by that of another commit to the same file or folder, or turns the diff around so that it undoes the change. | 91% | 94% | 51% |
| `which_version_is_fixed` | Choose between two candidate patches | 650 | The order of the two versions in the project's history: the commit is described by its author as a fix and changes at most three lines. The description is withheld. The longer version is the right one in half of the items where the lengths differ. | 68% | 73% | 54% |
| `real_bug_still_in_code` | Tell whether a fix is in the version a customer runs | 4,000 | Code exactly as the project published it, either before or after the commit that carries the note. The versions with the problem are bugs that stood in the published code. The bug was found by the project, not by us. | 71% | 81% | 51% |
| `pull_request_merged` | Decide which pull requests to review first | 8,558 | The merge mark that GitHub set on the pull request later. As many merged as other requests are taken from each project and month; in the projects themselves most are merged. Drafts, requests written by bots, reverts, copies to release branches and requests marked as not for merging are left out. Labels, names and links are withheld. | 60% | 63% | 60% |
| `team_that_must_review` | Ask the right people for a review | 3,892 | Computed by code from the rules shown. Rules and file names are those of the project's own CODEOWNERS file; each item shows a part of the rules, in their order. Rules that name persons are left out. | 93% | 97% | 23% |
| `real_typo_in_text` | Proofread documentation and messages | 550 | Lines of comments, messages and documentation exactly as the project published them, before or after a commit that its author calls a typo fix. Code keeps only fixes of a word that fewer than three of the projects use into one that three or more use, with at most two letters different, so that a change of wording does not count as an error. The errors stood in the published text. The version after the fix could still hold another error that nobody noticed. | 95% | 94% | 50% |

## Software engineering: Configuration & operations

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `log_line_source` | Find the component behind a line in the log | 16,000 | The class whose published source holds the log call. Placeholders for values are shown as <value>. Wrong options are classes of the same project that also write log messages, nearest folder first. | 72% | 79% | 39% |
| `file_survives_commands` | Decide whether a command is safe to run | 8,000 | Computed by code that follows the commands on the files shown. The same code was compared with a real shell on 230 scripts and never differed. | 83% | 100% | 54% |
| `change_is_on_branch` | Tell whether a fix is in the release branch | 8,000 | Computed by code that follows the commands. Merges are three-way merges. The same code was compared with git on 72 histories and never differed. | 78% | 100% | 67% |
| `command_for_task` | Pick the command to run | 20,000 | The command that the tldr-pages project gives for the task. Wrong options are the other commands on the same page. | 94% | 97% | 45% |
| `command_does_what_is_asked` | Approve or stop a command that an agent wants to run | 16,000 | Pairs of a task and a command from the tldr-pages project. In half of the items code replaces the command by the most similar one from the same page. | 91% | 92% | 50% |
| `api_operation_for_task` | Pick the tool or call that does the job | 10,765 | The name of the operation in Amazon's own service description. The name is removed from the text. Wrong options are operations of the same service with the closest names. | 99% | 100% | 45% |
| `api_error_status` | Return the right status, and decide whether to try again | 2,636 | The status code in Amazon's own service description. The name of the error is withheld, and so are descriptions that give a code. | 81% | 91% | 88% |
| `cron_next_run` | Check a schedule before it goes live | 6,000 | Computed by code from the expression and the time shown, under the POSIX rule that the question states. Wrong options are the next runs under usual misreadings. | 49% | 100% | 19% |
| `change_inside_window` | Approve the time of a change | 6,000 | Computed by code with the IANA time zone database. The windows and the changes are made up. | 46% | 97% | 59% |
| `firewall_lets_through` | Find out why a connection fails | 6,000 | Computed by code from the rules shown. Names and ports of the services are those in the IANA registry; the rules and addresses are made up. | 75% | 99% | 61% |

## Software engineering: Data & SQL

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `sql_query_result` | Check a query before trusting its number | 9,000 | The query was run with SQLite on the rows shown. The rows are real product releases; the team table is made up. Wrong options are the results of similar queries, such as one that forgets NULL. | 51% | 100% | 20% |
| `sql_queries_agree` | Accept a rewritten query | 8,000 | Both queries were run with SQLite on the rows shown. The rows are real product releases; the team table is made up. | 84% | 100% | 78% |
| `migration_before_or_after_deploy` | Order the steps of a deploy | 11,714 | The folder in which GitLab keeps the migration: db/migrate runs before the new code, db/post_migrate after it. | 69% | 84% | 91% |

## Software engineering: Packages, licences & releases

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `licence_of_notice` | Record the licence of a file in a dependency | 4,867 | The licence that ScanCode's reviewers recorded for the notice, collected from real source files. Wrong options are the licences with the closest names, such as another version of the same licence. | 86% | 87% | 36% |
| `licence_category` | Decide whether a dependency may be used in a product | 2,542 | The category that ScanCode's reviewers gave the licence. Texts filed only under a collective name are left out. A long text is shortened by code to its beginning and to the passages with most words on what may and must be done. The wording of the options is ours, after ScanCode's definitions. | 69% | 72% | 74% |
| `licences_fit_together` | Decide whether a dependency may be added | 6,492 | The compatibility matrix of the Open Source Automation Development Lab (OSADL), answers yes and no. OSADL calls the matrix work in progress and not legal advice. Pairs marked unknown or dependent on the case are left out. | 67% | 75% | 90% |
| `next_version_number` | Choose the version number of a release | 15,043 | The version number of the release in the project's changelog. Version numbers, section headings and words such as "breaking" or "minor" are removed. Projects do not always follow the rule strictly. | 76% | 84% | 87% |
| `release_that_has_the_change` | Tell a user which version they need | 5,007 | The release under which the project's own changelog lists the change. In about two of ten items code takes that line out of the text shown, and the right answer is that the changelog does not say. No other line shown is close to the change in its wording. | 100% | 99% | 21% |
| `version_installed` | Predict what a dependency update pulls in | 8,000 | Computed by code from the list shown. The versions are real releases from the projects' changelogs; the requirement is written by code. | 88% | 100% | 23% |
| `system_past_support` | Find the systems that no longer get security updates | 8,000 | Computed by code from the support dates shown, which are those that endoflife.date lists for the real products. The inventory is made up. | 97% | 100% | 20% |

## Software engineering: Tests & continuous integration

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `test_file_for_change` | Pick the tests to run or extend for a change | 13,807 | The commit itself: it changes exactly one source file and one test file. The test file is left out of the text shown. Wrong options are test files of the same project with the most similar paths. | 76% | 80% | 45% |
| `flaky_test_or_not` | Tell a flaky test from a broken one | 2,824 | The author's commit message, which is withheld: it calls the test flaky, intermittent, unstable or racy, or it says that the test is fixed, corrected or updated without any such word. Only commits that touch nothing but tests are used. | 65% | 74% | 73% |
| `workflow_starts` | Predict which checks a push will start | 7,590 | Computed by code from the filter and the file list shown, under the rule that GitHub documents for push filters. The file lists are those of real commits; the filters are written by code from folders of the same project. | 79% | 100% | 62% |
| `tests_catch_the_bug` | Tell whether the tests are good enough to rely on | 6,149 | The tests were run against the changed version. They all pass on the original. | 83% | 100% | 74% |

## Transport, customs & logistics: Aviation safety & flight operations

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `aviation_accident_event` | Code an occurrence report in a safety management system | 7,488 | The event marked as defining in the US National Transportation Safety Board's accident file, with event codes that overlap put into one group by a fixed table. The findings, the analysis and the probable cause are withheld. Unknown and catch-all events are left out, and so are reports too long to show in full. | 61% | 62% | 59% |
| `aviation_probable_cause` | Draw the cause of an occurrence from the facts on file | 7,519 | The probable cause published by the US National Transportation Safety Board. The other options are its published causes of other accidents with the same defining event and the same kind of aircraft, unless they say nearly the same. | 95% | 96% | 78% |
| `flight_arrives_late` | Warn a connecting passenger or a waiting truck before departure | 23,745 | The arrival time later reported to the US Bureau of Transportation Statistics. The content shows only the schedule and how the same aircraft's previous flight ended. Cancelled and diverted flights are left out. | 70% | 78% | 67% |
| `flight_times_wrong_entry` | Clear a flight record before crew pay and delay codes are settled | 20,000 | The record as the airline reported it to the US Bureau of Transportation Statistics, in which every entry agrees. In four out of five items code changed one entry by 2 to 9 minutes. | 32% | 97% | 31% |
| `alternate_airport_needed` | File an instrument flight plan | 16,000 | The rule in the question, which follows 14 CFR 91.169 with temporary and probable conditions counted, applied by code to the cloud and visibility values of a published US National Weather Service airport forecast. The arrival time is drawn by code. | 76% | 99% | 65% |
| `arrival_weather_turns_low` | Hold a departure or plan extra fuel before the weather is known | 12,900 | The airport's own weather observation nearest to that time, at most 30 minutes away, made hours after the forecast in the content was issued. | 77% | 84% | 80% |

## Transport, customs & logistics: Customs classification & duty

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `import_duty_due` | Check a customs entry before it is filed | 15,499 | Computed from the duty rates in the UK Department for Business and Trade's published tariff. The value, the weight, the origin and the proof are drawn by code. Wrong options skip a step or use another line of the list. | 52% | 99% | 22% |
| `customs_entry_missing_fact` | Send an incomplete customs entry back, or charge it | 11,903 | The duty is computed from the rates in the UK Department for Business and Trade's published tariff; code draws the value, the weight, the origin and the proof. From about six in ten entries code then removes one fact. Where the calculation needs that fact, the right answer is that the record does not say. Where it does not, the amount stands. | 52% | 98% | 29% |
| `tariff_ruling_chapter` | Route goods to the right part of the tariff before entry | 4,585 | The commodity code in the binding ruling of HM Revenue and Customs. Descriptions that quote a tariff heading or the code are left out. Chapter titles are shortened; chapters with very few rulings are left out. | 70% | 81% | 75% |
| `tariff_ruling_code` | Pick the commodity code for a customs entry | 5,841 | The commodity code in the binding ruling of HM Revenue and Customs. The other options are the nearest codes of the same heading in the UK tariff, with their full wording; code numbers are not shown. | 84% | 92% | 48% |

## Transport, customs & logistics: Dangerous goods

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `shipping_paper_matches_table` | Accept or refuse a dangerous goods consignment at the counter | 9,422 | The table in 49 CFR 172.101. Half of the shipping entries follow the row; in the others code changed the number, class, packing group or labels to those of another row, or put the quantity above the limit. | 98% | 100% | 53% |
| `dangerous_goods_segregation` | Load a truck with mixed dangerous goods | 11,849 | The segregation table in 49 CFR 177.848, applied by code to classes and labels from the hazardous materials table in 49 CFR 172.101. Goods of the same class, goods whose zone or physical state the table does not settle, and cyanides with acids are left out. | 63% | 95% | 74% |

## Transport, customs & logistics: Rail accidents

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `rail_accident_cause` | Code the cause of an accident for the regulator and for repairs | 24,000 | The primary cause code on the railroad's report to the US Federal Railroad Administration, by the agency's own groups of codes. Code numbers are cut from the narrative; words that name the cause stay. Catch-all codes, catch-all groups and very small groups are left out, and so are narratives without any word that points to a cause, and those that speak of a child or a suicide. | 77% | 80% | 72% |

## Transport, customs & logistics: Road freight & driver rules

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `truck_out_of_service` | Decide whether a truck can leave the yard with these defects | 24,000 | The out-of-service count on the US Federal Motor Carrier Safety Administration's inspection record. Violations whose wording mentions an out-of-service order are left out with the whole inspection. | 69% | 76% | 92% |
| `carrier_maintenance_measure` | Check a carrier's safety score before giving it freight | 5,359 | Computed from the violations, severity weights and time weights in the US Federal Motor Carrier Safety Administration's safety measurement data. Wrong options leave out one step of the rule. | 31% | 100% | 22% |
| `driver_hours_limit` | Check a driver's log before the next dispatch | 9,000 | Computed by code from the log under the rule in the question, which is that of 49 CFR 395.3 for property-carrying trucks. The logs are written by code, not taken from drivers. | 35% | 97% | 54% |

## Transport, customs & logistics: Vehicle recalls & roadworthiness

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `recall_same_defect_two_countries` | Match a foreign recall notice to a campaign already on file | 2,662 | The manufacturer's own campaign number, which both the US and the Canadian regulator record. It is withheld, as is the US campaign number. In the other pairs the Canadian notice belongs to a different campaign of the same make, close in date or on the same system. | 99% | 98% | 67% |
| `recall_covers_vehicle` | Decide whether to stop the sale of a vehicle on the lot | 14,303 | The rule in the question, applied to the makes, models, model years and build dates the manufacturer filed with the US regulator. The vehicle is drawn by code: half are inside the recall, the others miss it by build date, model year or model. | 98% | 100% | 55% |
| `mot_worst_defect` | Decide whether a vehicle may leave the workshop | 6,538 | The category the UK Driver and Vehicle Standards Agency gives each reason for rejection in its inspection list. Categories and the test result are withheld. Tests in which the inspector's own mark disagrees with the list are left out. | 65% | 74% | 77% |
| `mot_fails_next_year` | Decide which vehicles of a fleet to repair ahead of the inspection | 22,467 | The result of the test of the same vehicle in December 2024, in the UK Driver and Vehicle Standards Agency's records. The content shows the test of January 2024. | 60% | 61% | 61% |
