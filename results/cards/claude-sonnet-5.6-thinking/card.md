# Report card: claude-sonnet-5.6 (thinking)

3663 test items, 92 task families. Accuracy **92.7%** (95% interval 91.8% to 93.5%). A call that failed counts as wrong (0).

| Measure | Value |
|---|---|
| Cost per 1,000 decisions | $2.348 |
| Response time, median / 95th percentile | 1127 / 2404 ms |
| Calibration error (0 is best) | 0.018 |
| Brier score (0 is best) | 0.113 |
| Share of decisions code can take at 5% error | 95.1% |

## Task families, weakest first

| Family | Needs | Accuracy | 95% interval | Acting at 5% error |
|---|---|---|---|---|
| proxy_vote_cast | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| sba_loan_charged_off | forecast | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 0.97 or more |
| drug_recall_severity | classify | 62.5% | 47.0% to 75.8% | 2.5% of answers can be acted on at probability 0.98 or more |
| company_sector_from_name | classify | 67.5% | 52.0% to 79.9% | 30.0% of answers can be acted on at probability 0.92 or more |
| country_income_group | classify | 70.0% | 54.6% to 81.9% | 55.0% of answers can be acted on at probability 0.95 or more |
| fund_holding_asset_class | classify | 72.5% | 57.2% to 83.9% | 72.5% of answers can be acted on at probability 0.83 or more |
| mine_accident_class | classify | 72.5% | 57.2% to 83.9% | 35.0% of answers can be acted on at probability 0.97 or more |
| money_fund_holding_category | classify | 72.5% | 57.2% to 83.9% | 37.5% of answers can be acted on at probability 0.98 or more |
| device_recall_severity | classify | 75.0% | 59.8% to 85.8% | 57.5% of answers can be acted on at probability 0.93 or more |
| mine_injury_severity | forecast | 75.0% | 59.8% to 85.8% | 52.5% of answers can be acted on at probability 0.70 or more |
| real_filing_error_term | compute | 77.5% | 62.5% to 87.7% | 57.5% of answers can be acted on at probability 0.97 or more |
| charity_purpose | classify | 80.0% | 65.2% to 89.5% | 70.0% of answers can be acted on at probability 0.85 or more |
| sanctions_alias_match | match | 80.0% | 65.2% to 89.5% | 32.5% of answers can be acted on at probability 0.98 or more |
| audit_material_weakness | classify | 82.5% | 68.0% to 91.3% | 32.5% of answers can be acted on at probability 0.92 or more |
| entity_other_name_match | match | 82.5% | 68.0% to 91.3% | 50.0% of answers can be acted on at probability 0.92 or more |
| audit_finding_requirement | classify | 87.5% | 73.9% to 94.5% | 80.0% of answers can be acted on at probability 0.97 or more |
| grant_activity_category | classify | 87.5% | 73.9% to 94.5% | 82.5% of answers can be acted on at probability 0.73 or more |
| insider_transaction_code | classify | 87.5% | 73.9% to 94.5% | 85.0% of answers can be acted on at probability 0.83 or more |
| private_issuer_industry | classify | 87.5% | 73.9% to 94.5% | 80.0% of answers can be acted on at probability 0.73 or more |
| research_award_directorate | classify | 87.5% | 73.9% to 94.5% | 80.0% of answers can be acted on at probability 0.95 or more |
| small_business_award_agency | classify | 87.5% | 73.9% to 94.5% | 82.5% of answers can be acted on at probability 0.85 or more |
| vehicle_complaint_component | classify | 87.5% | 73.9% to 94.5% | 62.5% of answers can be acted on at probability 0.92 or more |
| bank_fails_within_two_years | forecast | 90.0% | 76.9% to 96.0% | 80.0% of answers can be acted on at probability 0.90 or more |
| chain_proposal_outcome | forecast | 90.0% | 76.9% to 96.0% | 77.5% of answers can be acted on at probability 0.91 or more |
| chain_proposal_type | classify | 90.0% | 76.9% to 96.0% | 82.5% of answers can be acted on at probability 0.86 or more |
| disaster_damage_category | classify | 90.0% | 76.9% to 96.0% | 80.0% of answers can be acted on at probability 0.89 or more |
| line_item_statement | classify | 90.0% | 76.9% to 96.0% | 80.0% of answers can be acted on at probability 0.89 or more |
| mp_interest_category | classify | 90.0% | 76.9% to 96.0% | 90.0% of answers can be acted on at probability 0.72 or more |
| retracted_paper_field | classify | 90.0% | 76.9% to 96.0% | 67.5% of answers can be acted on at probability 0.85 or more |
| audit_questioned_costs | read | 92.5% | 80.1% to 97.4% | 90.0% of answers can be acted on at probability 0.75 or more |
| bank_item_for_definition | match | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.40 or more |
| doj_case_topic | classify | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.92 or more |
| import_code_industry | classify | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.94 or more |
| proxy_proposal_sponsor | classify | 92.5% | 80.1% to 97.4% | 85.0% of answers can be acted on at probability 0.95 or more |
| vehicle_recall_component | classify | 92.5% | 80.1% to 97.4% | 90.0% of answers can be acted on at probability 0.72 or more |
| xbrl_debit_or_credit | classify | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.77 or more |
| bill_policy_area | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.53 or more |
| fed_document_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.85 or more |
| line_item_tag | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.73 or more |
| real_cfr_amendment_error | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.77 or more |
| tariff_heading | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.30 or more |
| xbrl_tag_for_definition | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.70 or more |
| contract_goods_works_services | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.52 or more |
| fcm_net_capital_check | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.97 or more |
| fed_release_topic | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| rule_action_type | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.70 or more |
| amendment_applied | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| assessment_ratio_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| auction_bid_to_cover | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| bank_balance_sheet_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| bank_enforcement_type | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| bank_highest_capital_ratio | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| bdc_loan_marked_below_90 | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| chain_vote_tally | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| claim_vs_doj_release | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| claim_vs_fed_document | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.94 or more |
| claim_vs_fed_paper | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.77 or more |
| claim_vs_prospectus | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| claim_vs_regulation | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.86 or more |
| claim_vs_sec_complaint | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.82 or more |
| complaint_product | classify | 100.0% | 85.7% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| cot_open_interest_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| cot_speculators_net_long | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| disaster_federal_share | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| discount_window_record_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| emissions_allowances_surrendered | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.83 or more |
| fails_to_deliver_value | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| filing_totals_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| filing_which_figure_is_wrong | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| form_d_amounts_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| fund_fee_table_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| indicator_for_definition | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.87 or more |
| largest_change_in_series | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| lei_checksum | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| loan_within_conforming_limit | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| nonprofit_return_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| notice_issuing_agency | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| occupation_for_duties | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| pension_funding_status | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| pension_plan_accounts_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| prevailing_wage_level | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| prospectus_section | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| real_balance_sheet_mismatch | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| real_nonprofit_return_error | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| regulation_heading_match | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| roll_call_result | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| sba_guarantee_within_cap | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| short_interest_percent_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| storm_casualties_reported | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.86 or more |
| storm_event_type | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.78 or more |
| treasury_security_type | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| yield_curve_inverted | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |

## Wrong answers given with the most confidence

- `bank_fails_within_two_years-81734b96c1cf`: answered **no** at 0.99, right answer **yes**. Label from: later record. Evidence: `{"failed_on": "2000-01-14", "bank": "HARTFORD-CARLISLE SB"}`
- `insider_transaction_code-3ca1066652ee`: answered **P** at 0.99, right answer **J**. Label from: publisher field. Evidence: `{"code": "J"}`
- `private_issuer_industry-57573a86d344`: answered **health** at 0.98, right answer **energy**. Label from: publisher field. Evidence: `{"industry": "Other Energy"}`
- `mp_interest_category-f38306d06e83`: answered **land** at 0.98, right answer **misc**. Label from: publisher field. Evidence: `{"category": "Miscellaneous"}`
- `proxy_vote_cast-57040b5474db`: answered **yes** at 0.98, right answer **no**. Label from: later record. Evidence: `{"vote": "Abstain"}`
- `audit_finding_requirement-4fe5702be4d5`: answered **allowable_costs** at 0.98, right answer **reporting**. Label from: publisher field. Evidence: `{"code": "L"}`
- `research_award_directorate-ce99f9b2aae2`: answered **GEO** at 0.97, right answer **BIO**. Label from: publisher field. Evidence: `{}`
- `proxy_vote_cast-816ddb281741`: answered **yes** at 0.97, right answer **no**. Label from: later record. Evidence: `{"vote": "Abstain"}`
- `xbrl_debit_or_credit-5c395934a284`: answered **credit** at 0.97, right answer **debit**. Label from: publisher field. Evidence: `{"tag": "OtherComprehensiveIncomeLossCashFlowHedgeGainLossAfterReclassificationBeforeTaxNoncontrollingInterest"}`
- `drug_recall_severity-6362a43e4003`: answered **1** at 0.97, right answer **0**. Label from: later record. Evidence: `{"recall_started": "2023-01-04", "classified_on": "2023-01-19"}`
- `proxy_vote_cast-ba95c82e05a1`: answered **yes** at 0.97, right answer **no**. Label from: later record. Evidence: `{"vote": "Abstain"}`
- `real_filing_error_term-87e2c3614abf`: answered **profit_loss** at 0.97, right answer **net_income_parent**. Label from: later record. Evidence: `{"cause": "drop_term", "wrong_tag": "NetIncomeLoss", "period": "2021-07-01..2021-09-30", "filed_value": -973317, "later_value": -908309, "later_filing": "0001213900-22-072294", "later_form": "10-Q", "later_filed": "2022-`
- `fcm_net_capital_check-3bd43f98208d`: answered **yes** at 0.97, right answer **no**. Label from: injected error. Evidence: `{"changed": "Net capital requirement", "published": 106107692.0, "shown": -106107692.0, "kind": "sign"}`
- `sanctions_alias_match-323e4c1aa047`: answered **yes** at 0.97, right answer **no**. Label from: publisher field. Evidence: `{"program": "SDGT"}`
- `money_fund_holding_category-4fc8c0faa625`: answered **other_municipal** at 0.97, right answer **nonfinancial_cp**. Label from: publisher field. Evidence: `{"category": "Non-Financial Company Commercial Paper"}`
