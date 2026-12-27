# Report card: gemini-3.5-flash-lite (minimal)

3663 test items, 92 task families. Accuracy **81.0%** (95% interval 79.7% to 82.2%). A call that failed counts as wrong (0).

| Measure | Value |
|---|---|
| Cost per 1,000 decisions | $0.134 |
| Response time, median / 95th percentile | 499 / 605 ms |
| Calibration error (0 is best) | 0.137 |
| Brier score (0 is best) | 0.336 |
| Share of decisions code can take at 5% error | 0.0% |

## Task families, weakest first

| Family | Needs | Accuracy | 95% interval | Acting at 5% error |
|---|---|---|---|---|
| real_filing_error_term | compute | 20.0% | 10.5% to 34.8% | 2.5% of answers can be acted on at probability 1.00 or more |
| sba_guarantee_within_cap | compute | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| lei_checksum | compute | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| drug_recall_severity | classify | 47.5% | 32.9% to 62.5% | 2.5% of answers can be acted on at probability 0.95 or more |
| sba_loan_charged_off | forecast | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| audit_material_weakness | classify | 50.0% | 35.2% to 64.8% | 5.0% of answers can be acted on at probability 0.95 or more |
| fund_fee_table_check | compute | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| short_interest_percent_check | compute | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| proxy_vote_cast | forecast | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| money_fund_holding_category | classify | 60.0% | 44.6% to 73.7% | 5.0% of answers can be acted on at probability 1.00 or more |
| company_sector_from_name | classify | 62.5% | 47.0% to 75.8% | 10.0% of answers can be acted on at probability 0.99 or more |
| cot_open_interest_check | compute | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| device_recall_severity | classify | 62.5% | 47.0% to 75.8% | 5.0% of answers can be acted on at probability 0.98 or more |
| mine_accident_class | classify | 62.5% | 47.0% to 75.8% | 12.5% of answers can be acted on at probability 1.00 or more |
| mine_injury_severity | forecast | 62.5% | 47.0% to 75.8% | 5.0% of answers can be acted on at probability 0.99 or more |
| sanctions_alias_match | match | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| country_income_group | classify | 65.0% | 49.5% to 77.9% | 42.5% of answers can be acted on at probability 0.95 or more |
| fund_holding_asset_class | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| chain_proposal_outcome | forecast | 67.5% | 52.0% to 79.9% | 10.0% of answers can be acted on at probability 0.99 or more |
| prevailing_wage_level | compute | 67.5% | 52.0% to 79.9% | 17.5% of answers can be acted on at probability 1.00 or more |
| real_cfr_amendment_error | verify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| assessment_ratio_check | compute | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| grant_activity_category | classify | 70.0% | 54.6% to 81.9% | 40.0% of answers can be acted on at probability 0.99 or more |
| tariff_heading | match | 70.0% | 54.6% to 81.9% | 62.5% of answers can be acted on at probability 0.99 or more |
| entity_other_name_match | match | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| loan_within_conforming_limit | read | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| pension_funding_status | compute | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| yield_curve_inverted | compute | 72.5% | 57.2% to 83.9% | 32.5% of answers can be acted on at probability 1.00 or more |
| largest_change_in_series | compute | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| private_issuer_industry | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| research_award_directorate | classify | 75.0% | 59.8% to 85.8% | 30.0% of answers can be acted on at probability 0.99 or more |
| bill_policy_area | classify | 77.5% | 62.5% to 87.7% | 50.0% of answers can be acted on at probability 0.99 or more |
| charity_purpose | classify | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| fed_document_type | classify | 77.5% | 62.5% to 87.7% | 25.0% of answers can be acted on at probability 0.99 or more |
| filing_totals_check | compute | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| xbrl_debit_or_credit | classify | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| complaint_product | classify | 78.3% | 58.1% to 90.3% | 39.1% of answers can be acted on at probability 0.99 or more |
| insider_transaction_code | classify | 80.0% | 65.2% to 89.5% | 20.0% of answers can be acted on at probability 1.00 or more |
| real_nonprofit_return_error | compute | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| audit_finding_requirement | classify | 82.5% | 68.0% to 91.3% | 75.0% of answers can be acted on at probability 0.99 or more |
| bank_highest_capital_ratio | compute | 82.5% | 68.0% to 91.3% | 5.0% of answers can be acted on at probability 1.00 or more |
| bank_item_for_definition | match | 82.5% | 68.0% to 91.3% | 60.0% of answers can be acted on at probability 0.99 or more |
| fcm_net_capital_check | compute | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| filing_which_figure_is_wrong | compute | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| line_item_statement | classify | 82.5% | 68.0% to 91.3% | 42.5% of answers can be acted on at probability 0.99 or more |
| retracted_paper_field | classify | 82.5% | 68.0% to 91.3% | 32.5% of answers can be acted on at probability 0.99 or more |
| vehicle_recall_component | classify | 82.5% | 68.0% to 91.3% | 65.0% of answers can be acted on at probability 0.99 or more |
| disaster_damage_category | classify | 85.0% | 70.9% to 92.9% | 25.0% of answers can be acted on at probability 1.00 or more |
| discount_window_record_check | compute | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| amendment_applied | verify | 87.5% | 73.9% to 94.5% | no threshold reaches it |
| auction_bid_to_cover | compute | 87.5% | 73.9% to 94.5% | 5.0% of answers can be acted on at probability 1.00 or more |
| audit_questioned_costs | read | 90.0% | 76.9% to 96.0% | 67.5% of answers can be acted on at probability 0.99 or more |
| import_code_industry | classify | 90.0% | 76.9% to 96.0% | 30.0% of answers can be acted on at probability 0.99 or more |
| mp_interest_category | classify | 90.0% | 76.9% to 96.0% | no threshold reaches it |
| nonprofit_return_check | compute | 90.0% | 76.9% to 96.0% | no threshold reaches it |
| proxy_proposal_sponsor | classify | 90.0% | 76.9% to 96.0% | 32.5% of answers can be acted on at probability 0.99 or more |
| vehicle_complaint_component | classify | 90.0% | 76.9% to 96.0% | 7.5% of answers can be acted on at probability 1.00 or more |
| xbrl_tag_for_definition | match | 90.0% | 76.9% to 96.0% | 12.5% of answers can be acted on at probability 1.00 or more |
| bank_balance_sheet_check | compute | 92.5% | 80.1% to 97.4% | no threshold reaches it |
| chain_proposal_type | classify | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.95 or more |
| doj_case_topic | classify | 92.5% | 80.1% to 97.4% | 75.0% of answers can be acted on at probability 0.99 or more |
| fed_release_topic | classify | 92.5% | 80.1% to 97.4% | 80.0% of answers can be acted on at probability 0.90 or more |
| line_item_tag | match | 92.5% | 80.1% to 97.4% | 80.0% of answers can be acted on at probability 0.95 or more |
| pension_plan_accounts_check | compute | 92.5% | 80.1% to 97.4% | no threshold reaches it |
| small_business_award_agency | classify | 92.5% | 80.1% to 97.4% | 67.5% of answers can be acted on at probability 0.95 or more |
| bank_enforcement_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.85 or more |
| bank_fails_within_two_years | forecast | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| bdc_loan_marked_below_90 | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| form_d_amounts_check | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| rule_action_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.85 or more |
| storm_event_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.85 or more |
| chain_vote_tally | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| contract_goods_works_services | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.85 or more |
| emissions_allowances_surrendered | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 1.00 or more |
| fails_to_deliver_value | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| indicator_for_definition | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.35 or more |
| prospectus_section | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.90 or more |
| regulation_heading_match | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.85 or more |
| roll_call_result | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.54 or more |
| treasury_security_type | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.95 or more |
| claim_vs_doj_release | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| claim_vs_fed_document | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| claim_vs_fed_paper | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| claim_vs_prospectus | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| claim_vs_regulation | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| claim_vs_sec_complaint | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| cot_speculators_net_long | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| disaster_federal_share | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| notice_issuing_agency | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.35 or more |
| occupation_for_duties | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| real_balance_sheet_mismatch | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| storm_casualties_reported | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |

## Wrong answers given with the most confidence

- `sanctions_alias_match-e1247aaa12f1`: answered **yes** at 1.00, right answer **no**. Label from: publisher field. Evidence: `{"program": "SDGT"}`
- `fcm_net_capital_check-4fb01a353171`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "Net capital requirement", "published": 2137029576.0, "shown": 1237029576, "kind": "swap"}`
- `short_interest_percent_check-ac7fbd8000b0`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "percentage", "published": 1.02227931, "shown": 10.22}`
- `xbrl_debit_or_credit-e18cec3a50fb`: answered **credit** at 1.00, right answer **debit**. Label from: publisher field. Evidence: `{"tag": "IncreaseDecreaseInInterestPayableNet"}`
- `sba_guarantee_within_cap-a2ab96a72e7c`: answered **yes** at 1.00, right answer **no**. Label from: arithmetic. Evidence: `{"share": 0.7699, "published_guarantee": 299550.0}`
- `loan_within_conforming_limit-edb584e43078`: answered **no** at 1.00, right answer **yes**. Label from: arithmetic. Evidence: `{"limit": 533850.0}`
- `lei_checksum-674b18f26fc7`: answered **yes** at 1.00, right answer **no**. Label from: arithmetic. Evidence: `{"published": "7245007ZTB4ASUJ9T076"}`
- `form_d_amounts_check-7d4f8e76e61f`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "Total remaining to be sold", "published": 772902.0, "shown": 727902, "kind": "swap"}`
- `roll_call_result-1f83e607d901`: answered **no** at 1.00, right answer **yes**. Label from: arithmetic. Evidence: `{"result": "Passed"}`
- `short_interest_percent_check-e72ed1daff54`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "percentage", "published": 0.37526856, "shown": 0.71}`
- `cot_open_interest_check-631df00eef8f`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "Non-reportable long", "published": 171.0, "shown": 121, "kind": "digit"}`
- `sba_guarantee_within_cap-0c4fff89abfd`: answered **yes** at 1.00, right answer **no**. Label from: arithmetic. Evidence: `{"share": 0.79, "published_guarantee": 2184450.0}`
- `discount_window_record_check-9dccb3171da4`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "term", "published": ["2011-08-31", "2011-09-01", 1]}`
- `amendment_applied-8137a24ed6c2`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"error": "extra_change", "correct_text": "(a) General rule. Where a distribution made after the close of the taxable year is considered as paid during such taxable year, for purposes of applying section 562(a) the distr`
- `lei_checksum-68fb1d813c82`: answered **yes** at 1.00, right answer **no**. Label from: arithmetic. Evidence: `{"published": "984500B1T50DDE2F1244"}`
