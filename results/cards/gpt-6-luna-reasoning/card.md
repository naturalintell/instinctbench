# Report card: gpt-6-luna (reasoning)

3663 test items, 92 task families. Accuracy **89.5%** (95% interval 88.5% to 90.5%). A call that failed counts as wrong (0).

| Measure | Value |
|---|---|
| Cost per 1,000 decisions | $0.102 |
| Response time, median / 95th percentile | 839 / 3999 ms |
| Calibration error (0 is best) | 0.055 |
| Brier score (0 is best) | 0.171 |
| Share of decisions code can take at 5% error | 85.0% |

## Task families, weakest first

| Family | Needs | Accuracy | 95% interval | Acting at 5% error |
|---|---|---|---|---|
| proxy_vote_cast | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| sba_loan_charged_off | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| country_income_group | classify | 57.5% | 42.2% to 71.5% | 57.5% of answers can be acted on at probability 0.88 or more |
| drug_recall_severity | classify | 57.5% | 42.2% to 71.5% | 5.0% of answers can be acted on at probability 0.96 or more |
| audit_material_weakness | classify | 60.0% | 44.6% to 73.7% | 7.5% of answers can be acted on at probability 0.91 or more |
| mine_accident_class | classify | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| sanctions_alias_match | match | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| company_sector_from_name | classify | 67.5% | 52.0% to 79.9% | 27.5% of answers can be acted on at probability 0.94 or more |
| fund_holding_asset_class | classify | 67.5% | 52.0% to 79.9% | 65.0% of answers can be acted on at probability 0.88 or more |
| money_fund_holding_category | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| mine_injury_severity | forecast | 70.0% | 54.6% to 81.9% | 25.0% of answers can be acted on at probability 0.96 or more |
| real_filing_error_term | compute | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| charity_purpose | classify | 72.5% | 57.2% to 83.9% | 62.5% of answers can be acted on at probability 0.93 or more |
| xbrl_debit_or_credit | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| device_recall_severity | classify | 75.0% | 59.8% to 85.8% | 12.5% of answers can be acted on at probability 0.96 or more |
| chain_proposal_outcome | forecast | 77.5% | 62.5% to 87.7% | 27.5% of answers can be acted on at probability 0.78 or more |
| private_issuer_industry | classify | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| bill_policy_area | classify | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| fed_document_type | classify | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| grant_activity_category | classify | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| research_award_directorate | classify | 80.0% | 65.2% to 89.5% | 67.5% of answers can be acted on at probability 0.94 or more |
| entity_other_name_match | match | 82.5% | 68.0% to 91.3% | 60.0% of answers can be acted on at probability 0.94 or more |
| lei_checksum | compute | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| retracted_paper_field | classify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| tariff_heading | match | 82.5% | 68.0% to 91.3% | 75.0% of answers can be acted on at probability 0.96 or more |
| audit_finding_requirement | classify | 85.0% | 70.9% to 92.9% | 5.0% of answers can be acted on at probability 1.00 or more |
| bank_fails_within_two_years | forecast | 85.0% | 70.9% to 92.9% | 7.5% of answers can be acted on at probability 0.99 or more |
| bank_item_for_definition | match | 85.0% | 70.9% to 92.9% | 85.0% of answers can be acted on at probability 0.88 or more |
| insider_transaction_code | classify | 85.0% | 70.9% to 92.9% | 55.0% of answers can be acted on at probability 0.98 or more |
| mp_interest_category | classify | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| complaint_product | classify | 87.0% | 67.9% to 95.5% | 87.0% of answers can be acted on at probability 0.88 or more |
| audit_questioned_costs | read | 87.5% | 73.9% to 94.5% | 75.0% of answers can be acted on at probability 0.96 or more |
| disaster_damage_category | classify | 87.5% | 73.9% to 94.5% | 75.0% of answers can be acted on at probability 0.97 or more |
| line_item_statement | classify | 87.5% | 73.9% to 94.5% | 57.5% of answers can be acted on at probability 0.96 or more |
| small_business_award_agency | classify | 87.5% | 73.9% to 94.5% | 15.0% of answers can be acted on at probability 0.99 or more |
| vehicle_complaint_component | classify | 87.5% | 73.9% to 94.5% | 80.0% of answers can be acted on at probability 0.88 or more |
| vehicle_recall_component | classify | 87.5% | 73.9% to 94.5% | 90.0% of answers can be acted on at probability 0.94 or more |
| chain_proposal_type | classify | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.88 or more |
| bank_enforcement_type | classify | 92.5% | 80.1% to 97.4% | no threshold reaches it |
| contract_goods_works_services | classify | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.84 or more |
| doj_case_topic | classify | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.86 or more |
| xbrl_tag_for_definition | match | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.87 or more |
| fed_release_topic | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.76 or more |
| line_item_tag | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.56 or more |
| proxy_proposal_sponsor | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.62 or more |
| chain_vote_tally | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| claim_vs_sec_complaint | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.98 or more |
| import_code_industry | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.79 or more |
| real_cfr_amendment_error | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.91 or more |
| regulation_heading_match | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.93 or more |
| rule_action_type | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.94 or more |
| amendment_applied | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| assessment_ratio_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| auction_bid_to_cover | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| bank_balance_sheet_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| bank_highest_capital_ratio | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| bdc_loan_marked_below_90 | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| claim_vs_doj_release | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| claim_vs_fed_document | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| claim_vs_fed_paper | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| claim_vs_prospectus | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| claim_vs_regulation | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| cot_open_interest_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| cot_speculators_net_long | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| disaster_federal_share | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| discount_window_record_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| emissions_allowances_surrendered | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| fails_to_deliver_value | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| fcm_net_capital_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| filing_totals_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.78 or more |
| filing_which_figure_is_wrong | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| form_d_amounts_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| fund_fee_table_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| indicator_for_definition | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| largest_change_in_series | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| loan_within_conforming_limit | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| nonprofit_return_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| notice_issuing_agency | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| occupation_for_duties | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| pension_funding_status | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| pension_plan_accounts_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| prevailing_wage_level | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| prospectus_section | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| real_balance_sheet_mismatch | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| real_nonprofit_return_error | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| roll_call_result | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| sba_guarantee_within_cap | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| short_interest_percent_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| storm_casualties_reported | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.78 or more |
| storm_event_type | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.75 or more |
| treasury_security_type | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| yield_curve_inverted | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |

## Wrong answers given with the most confidence

- `lei_checksum-65c03d216d9a`: answered **no** at 1.00, right answer **yes**. Label from: arithmetic. Evidence: `{}`
- `lei_checksum-676e9f1787e0`: answered **no** at 1.00, right answer **yes**. Label from: arithmetic. Evidence: `{}`
- `chain_vote_tally-6cb43ae5616d`: answered **no** at 1.00, right answer **yes**. Label from: arithmetic. Evidence: `{"status": "passed"}`
- `sanctions_alias_match-e1247aaa12f1`: answered **yes** at 0.99, right answer **no**. Label from: publisher field. Evidence: `{"program": "SDGT"}`
- `sanctions_alias_match-c1a551339673`: answered **yes** at 0.99, right answer **no**. Label from: publisher field. Evidence: `{"program": "SDGT"}`
- `sanctions_alias_match-ae1543affd35`: answered **yes** at 0.99, right answer **no**. Label from: publisher field. Evidence: `{"program": "SDNTK"}`
- `mine_accident_class-619dc3e82cd5`: answered **handling** at 0.99, right answer **machinery**. Label from: publisher field. Evidence: `{}`
- `mp_interest_category-e68a3f48090e`: answered **shareholding** at 0.99, right answer **misc**. Label from: publisher field. Evidence: `{"category": "Miscellaneous"}`
- `lei_checksum-0ac96573f019`: answered **no** at 0.99, right answer **yes**. Label from: arithmetic. Evidence: `{}`
- `audit_finding_requirement-81cc1b1117a5`: answered **cash_management** at 0.99, right answer **special_tests**. Label from: publisher field. Evidence: `{"code": "N"}`
- `sanctions_alias_match-2ce1403e4d1e`: answered **yes** at 0.99, right answer **no**. Label from: publisher field. Evidence: `{"program": "GLOMAG"}`
- `private_issuer_industry-57573a86d344`: answered **health** at 0.99, right answer **energy**. Label from: publisher field. Evidence: `{"industry": "Other Energy"}`
- `lei_checksum-8b729bcce435`: answered **no** at 0.99, right answer **yes**. Label from: arithmetic. Evidence: `{}`
- `vehicle_complaint_component-09957bc34a07`: answered **power_train** at 0.99, right answer **engine**. Label from: publisher field. Evidence: `{"component": "ENGINE"}`
- `audit_finding_requirement-032d6a08a5f7`: answered **reporting** at 0.99, right answer **special_tests**. Label from: publisher field. Evidence: `{"code": "N"}`
