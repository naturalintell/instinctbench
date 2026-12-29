# Every kind of decision

[← Back to the dataset card](https://huggingface.co/datasets/naturalinc/instinctbench)

The 92 kinds, by area. The same table is in [`index/families.jsonl`](https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/index/families.jsonl), with more columns.

The simple baseline is the best of three: always giving the commonest answer, counting shared words, and a small classifier trained on the train split. Where it is near 100%, a trained model can pass on surface patterns.

## banking

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `bank_item_for_definition` | Map a bank's data field to the regulatory report item | 23,993 | The item name the Federal Reserve's data dictionary (MDRM) gives for the definition. Wrong options are items of the same report form. | 91% | 93% | 72% |
| `bank_balance_sheet_check` | Accept or reject an extracted balance sheet | 24,000 | FDIC BankFind year-end figures. Half are shown as published; in the other half code changed one figure. Only reports whose published figures balance are used. | 82% | 100% | 76% |
| `bank_fails_within_two_years` | Flag counterparties for credit review | 3,440 | The FDIC list of failed banks, joined by certificate number. The bank's name is withheld so the answer cannot be recalled. | 87% | 89% | 92% |
| `bank_highest_capital_ratio` | Rank institutions on a ratio not in the data | 16,000 | Equity divided by assets, computed from the FDIC figures shown. | 78% | 100% | 27% |

## central-banks

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `fed_document_type` | Route an archive page to the right collection | 24,000 | The document series under which the Board of Governors published the file. | 67% | 75% | 93% |
| `fed_release_topic` | Route a regulator's release to a desk | 4,332 | The press release category on federalreserve.gov. | 94% | 95% | 98% |
| `discount_window_record_check` | Validate a loan tape | 24,000 | Federal Reserve discount window loan records. In half of them code moved one date or changed the term. | 90% | 100% | 87% |
| `claim_vs_fed_document` | Check a generated sentence against its source before it is used | 15,103 | Federal Open Market Committee documents. Half of the statements are a sentence of the passage; in the other half code replaced one number, often with another number from the same passage. In both halves code may print numbers and dates in another form ($2 million for $2,000,000). | 96% | 100% | 52% |

## company-filings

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

## credit

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `complaint_product` | Route a complaint | 193 | The product the consumer selected on the CFPB complaint form. Only issue and sub-issue pairs that occur under one product are used. | 78% | 76% | 91% |
| `sba_loan_charged_off` | Triage applications for manual underwriting | 14,120 | The final loan status in the SBA's 7(a) file, recorded years after approval. Borrower and lender names are withheld. The loan term is left out because the SBA file rewrites it after a default, which would give the answer away. | 56% | 55% | 57% |
| `sba_guarantee_within_cap` | Apply a policy limit | 21,089 | Guaranteed amount divided by approved amount, computed from the SBA record and compared with the limit in the question. | 81% | 100% | 94% |

## crypto

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `chain_proposal_type` | Decide which proposals need a security review | 5,697 | The message type inside the proposal transaction. Proposals with several kinds of message are left out. | 84% | 86% | 93% |
| `chain_vote_tally` | Compute an outcome from a tally | 3,726 | Computed from the on-chain tally under the rule in the question. Only proposals where the rule gives the outcome the chain recorded are used. | 99% | 100% | 99% |
| `chain_proposal_outcome` | Anticipate a governance outcome | 2,850 | The final status recorded on chain after voting closed. | 53% | 76% | 82% |

## derivatives-commodities

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `cot_open_interest_check` | Validate a market data load | 24,000 | CFTC Commitments of Traders figures; in half of them code changed one figure. | 58% | 100% | 61% |
| `cot_speculators_net_long` | Read a position off a table | 24,000 | Comparison of two figures in the CFTC Commitments of Traders record shown. | 100% | 100% | 97% |
| `fcm_net_capital_check` | Validate a regulatory return | 10,318 | Monthly CFTC reports of futures commission merchants; in half of them code changed one figure. | 81% | 99% | 68% |

## enforcement-legal

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `claim_vs_sec_complaint` | Check a generated sentence against its source before it is used | 11,836 | SEC complaints, orders and judgments. Half of the statements are a sentence of the passage; in the other half code replaced one number, often with another number from the same passage. In both halves code may print numbers and dates in another form ($2 million for $2,000,000). | 97% | 98% | 51% |
| `claim_vs_doj_release` | Check a generated sentence against its source before it is used | 24,000 | US Department of Justice press releases. Half of the statements are a sentence of the passage; in the other half code replaced one number, often with another number from the same passage. In both halves code may print numbers and dates in another form ($2 million for $2,000,000). | 100% | 100% | 52% |
| `bank_enforcement_type` | Classify a regulator's document | 2,432 | The action type in the Comptroller of the Currency's enforcement search. | 92% | 92% | 98% |
| `doj_case_topic` | Classify adverse news | 15,791 | The topic tag on justice.gov. | 86% | 87% | 92% |
| `sanctions_alias_match` | Clear or escalate a screening hit | 22,573 | The alias table of the OFAC sanctions list. Negatives pair a party with the alias of another listed party that shares a word or a spelling with it. | 63% | 59% | 60% |

## entities-ownership

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `lei_checksum` | Validate an identifier | 12,000 | ISO 7064 mod 97-10, computed. Half are identifiers from the GLEIF file; in the other half code changed one or two characters. | 53% | 90% | 53% |
| `entity_other_name_match` | Resolve two records to one entity | 21,407 | The other-name fields of the GLEIF record. Negatives take the other name of a different entity in the same country that shares a word with it. | 67% | 78% | 60% |
| `company_sector_from_name` | Enrich a customer record | 24,000 | The company's own SIC 2007 code at Companies House, grouped into sections. Many names say little, so this family has a low ceiling. | 53% | 59% | 41% |

## esg-climate

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `mine_accident_class` | Code a safety incident | 20,000 | The accident classification on the MSHA report. | 71% | 74% | 79% |
| `mine_injury_severity` | Set a reserve from a first report | 20,000 | The degree of injury on the MSHA record, settled once lost days were known. | 63% | 67% | 62% |
| `vehicle_complaint_component` | Route a product complaint | 5,387 | The component field of the NHTSA complaint. Complaints filed under more than one component are left out. | 88% | 92% | 85% |
| `vehicle_recall_component` | Match a defect to a supplier | 15,375 | The component name on the NHTSA recall campaign. | 90% | 92% | 90% |
| `emissions_allowances_surrendered` | Check a compliance obligation | 8,444 | Comparison of two figures in the EU emissions trading log. All shortfalls are as published. | 100% | 100% | 73% |

## fixed-income

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `auction_bid_to_cover` | Compute a figure the record leaves out | 11,143 | Division of two figures in the Treasury auction record. | 56% | 100% | 26% |
| `treasury_security_type` | Classify a holding | 11,154 | The security type in the Treasury's auction record. The original term is left out, so a reopened bond has to be recognised from its dates and coupon. | 99% | 100% | 100% |
| `yield_curve_inverted` | Trigger a market rule | 1,998 | Comparison of the yields in the Treasury's daily par yield curve. | 67% | 100% | 90% |

## funds

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `claim_vs_prospectus` | Check a generated sentence against its source before it is used | 14,252 | Mutual fund prospectus text filed with the SEC. Half of the statements are a sentence of the passage; in the other half code replaced one number, often with another number from the same passage. In both halves code may print numbers and dates in another form ($2 million for $2,000,000). | 99% | 100% | 60% |
| `fund_holding_asset_class` | Classify a holding from its name | 4,831 | The asset category on the fund's Form N-PORT. | 66% | 68% | 44% |
| `money_fund_holding_category` | Classify a holding from its name | 16,297 | The investment category on Form N-MFP. | 67% | 73% | 86% |
| `prospectus_section` | Segment a long document | 15,847 | The XBRL block the fund filed the text under. | 99% | 100% | 99% |
| `fund_fee_table_check` | Check a fee table before publication | 18,977 | Fee tables tagged in XBRL by the fund; in half of them code changed one line. | 65% | 100% | 61% |

## households-labor

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `occupation_for_duties` | Assign an occupation code | 5,118 | The title of the occupation in the Department of Labor's wage file. Wrong options are occupations of the same major group. | 99% | 99% | 64% |
| `prevailing_wage_level` | Check an offer against a wage floor | 16,000 | Comparison with the four published wage levels. The levels come from the Department of Labor; the offer is drawn by code, sometimes as an annual salary for 2,080 hours. | 63% | 100% | 91% |

## insurance

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `storm_event_type` | Assign a cause of loss | 24,000 | The event type in the NOAA Storm Events Database. | 86% | 87% | 86% |
| `storm_casualties_reported` | Flag a claim for special handling | 6,498 | The death and injury counts in the NOAA Storm Events Database. | 97% | 97% | 93% |
| `disaster_damage_category` | Assign a claim category | 24,000 | The damage category code on the FEMA project record. | 81% | 87% | 82% |
| `disaster_federal_share` | Recover a rate from two amounts | 16,000 | Federal share obligated divided by project amount on the FEMA record. | 100% | 100% | 98% |

## macro

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `indicator_for_definition` | Find the right series | 3,744 | The indicator name in World Development Indicators metadata. Wrong options come from the same topic. | 97% | 98% | 76% |
| `largest_change_in_series` | Find an event in a series | 20,000 | Largest year-on-year difference in the World Development Indicators values shown. | 83% | 100% | 9% |
| `country_income_group` | Band a country | 1,677 | The income group in the World Bank country file. The country's name is withheld. | 67% | 65% | 76% |

## pensions

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `pension_plan_accounts_check` | Validate a filing before it goes in | 24,000 | Schedule H of Form 5500 as filed with the Department of Labor; in half of them code changed one amount. | 86% | 100% | 65% |
| `pension_funding_status` | Band plans by funding | 5,989 | Assets divided by liabilities, checked against the ratio the plan reported. | 80% | 100% | 86% |
| `proxy_proposal_sponsor` | Route a ballot item | 2,120 | The proponent field in the New York City Comptroller's proxy voting record. | 76% | 81% | 80% |
| `proxy_vote_cast` | Predict a policy decision | 24,000 | The vote instruction in the Comptroller's record, cast after the proposal was published. | 48% | 51% | 73% |

## politics-influence

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `bill_policy_area` | Route a bill to a policy desk | 23,999 | The policy area that Congressional Research Service legislative analysts assigned on congress.gov. | 78% | 81% | 79% |
| `roll_call_result` | Compute an outcome from a tally | 17,480 | Computed from the party tallies and required to agree with the result the House Clerk recorded. The totals are left out. | 91% | 100% | 99% |
| `mp_interest_category` | Classify a conflict-of-interest disclosure | 6,621 | The register category. | 71% | 85% | 80% |

## private-markets

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `form_d_amounts_check` | Validate a filing before it goes in | 22,929 | Form D notices filed with the SEC; in half of them code changed one amount. | 90% | 100% | 69% |
| `private_issuer_industry` | Classify a private company from its name | 22,847 | The industry group ticked on Form D. Related boxes are merged; 'other' boxes are left out. | 75% | 77% | 71% |
| `bdc_loan_marked_below_90` | Build a watch list | 5,923 | Fair value divided by cost, from the lender's own XBRL schedule of investments. | 91% | 100% | 76% |

## public-finance

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `audit_finding_requirement` | Route an audit finding | 23,994 | The compliance requirement code the auditor entered on the federal audit form. | 88% | 91% | 91% |
| `audit_material_weakness` | Grade the severity of a finding | 23,998 | The auditor's check boxes on the federal audit form. The two terms are masked in the text. | 53% | 66% | 71% |
| `audit_questioned_costs` | Find money at risk | 23,994 | The questioned costs box on the federal audit form. | 86% | 88% | 85% |
| `grant_activity_category` | Match an opportunity to a programme | 23,982 | The category code on grants.gov. Opportunities with more than one code are left out. | 66% | 69% | 87% |
| `contract_goods_works_services` | Apply the right procurement threshold | 24,000 | The main procurement category on the UK government notice. | 91% | 92% | 84% |
| `charity_purpose` | Classify a donee | 23,958 | The 'what the charity does' classification in the Charity Commission register. Charities with more than one purpose are left out. | 87% | 83% | 86% |
| `nonprofit_return_check` | Accept or reject an extracted return | 23,939 | IRS Form 990 figures as filed; in half of them code changed one figure. | 87% | 100% | 62% |
| `real_nonprofit_return_error` | Accept or reject a filed return | 366 | IRS Form 990 figures exactly as filed. The returns that do not add up are the filers' own errors; each is paired with a return that does. | 85% | 100% | 50% |

## public-markets

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `short_interest_percent_check` | Check a derived figure | 23,995 | ASIC daily short position reports; in half of them code changed the percentage or one count. | 58% | 99% | 74% |
| `fails_to_deliver_value` | Apply a value threshold | 23,164 | Product of the two figures in the SEC's fails-to-deliver file. | 80% | 100% | 99% |

## real-estate

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `loan_within_conforming_limit` | Apply an eligibility rule from a table | 22,515 | Comparison with the FHFA limit for the county and number of units. The limits are published; the loan amount is drawn by code. | 97% | 100% | 99% |
| `assessment_ratio_check` | Check a derived figure | 23,999 | Connecticut property sale records; in half of them code changed the ratio or one amount. | 71% | 100% | 73% |

## regulation

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `claim_vs_regulation` | Check a generated sentence against its source before it is used | 15,857 | Sections of the Code of Federal Regulations. Half of the statements are a sentence of the passage; in the other half code replaced one number, often with another number from the same passage. In both halves code may print numbers and dates in another form ($2 million for $2,000,000). | 98% | 100% | 51% |
| `rule_action_type` | Decide whether a rule already binds | 5,073 | The ACTION line of the Federal Register document, which is removed from the text shown. | 94% | 96% | 93% |
| `notice_issuing_agency` | Route a notice to an owner | 23,988 | The agency on the Federal Register record. Agency names and acronyms are removed from the text shown. | 99% | 99% | 66% |
| `regulation_heading_match` | Find the governing section | 15,307 | The section heading in the eCFR. Wrong options are headings from the same CFR part or the nearest parts. | 96% | 96% | 64% |
| `amendment_applied` | Check a consolidated legal text | 13,456 | The instruction is written by code from a paragraph of the CFR and applied by code. In half of the items code then puts in one error: the change is not made, made in the wrong place, made with a wrong word or number, or a second change is added. | 66% | 99% | 51% |
| `real_cfr_amendment_error` | Check a consolidated legal text | 380 | Errors found in the published Code of Federal Regulations, each paired with the corrected text. Code found them by applying the Federal Register instruction and comparing. Of the 190 cases, the agency later corrected 74, and 113 were still in the published text when checked. Reviewed by AI systems, including the agent that built the set, not by lawyers. | 83% | 95% | 50% |

## research-text

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `claim_vs_fed_paper` | Check a generated sentence against its source before it is used | 6,066 | Federal Reserve Board working papers. Half of the statements are a sentence of the passage; in the other half code replaced one number, often with another number from the same passage. In both halves code may print numbers and dates in another form ($2 million for $2,000,000). | 97% | 99% | 50% |
| `retracted_paper_field` | Route a document by subject | 24,000 | The subject code in the Retraction Watch database. Papers coded in more than one field are left out. | 77% | 76% | 87% |

## trade-supply-chain

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `tariff_heading` | Classify goods for customs | 18,806 | The position of the line in the US Harmonized Tariff Schedule. Wrong options are headings of the same chapter. | 78% | 84% | 50% |
| `import_code_industry` | Map trade lines to industries | 16,661 | The NAICS code the Census Bureau assigns to the import code. | 92% | 95% | 91% |

## venture-innovation

| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |
|---|---|---|---|---|---|---|
| `research_award_directorate` | Classify funded research | 23,962 | The directorate on the NSF award record. | 79% | 84% | 85% |
| `small_business_award_agency` | Match a technology to a buyer | 19,306 | The agency on the SBIR/STTR award record. Agency names and acronyms are masked. | 75% | 81% | 77% |
| `device_recall_severity` | Triage a product event before the regulator rules | 4,278 | The FDA's classification, made after the firm started the recall. | 65% | 70% | 70% |
| `drug_recall_severity` | Triage a product event before the regulator rules | 4,519 | The FDA's classification, made after the firm started the recall. | 52% | 59% | 73% |
