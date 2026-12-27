# Report card: gpt-6-luna (no reasoning)

3663 test items, 92 task families. Accuracy **81.5%** (95% interval 80.2% to 82.7%). A call that failed counts as wrong (0).

| Measure | Value |
|---|---|
| Cost per 1,000 decisions | $0.040 |
| Response time, median / 95th percentile | 550 / 891 ms |
| Calibration error (0 is best) | 0.130 |
| Brier score (0 is best) | 0.324 |
| Share of decisions code can take at 5% error | 19.0% |

## Task families, weakest first

| Family | Needs | Accuracy | 95% interval | Acting at 5% error |
|---|---|---|---|---|
| real_filing_error_term | compute | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| auction_bid_to_cover | compute | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| lei_checksum | compute | 45.0% | 30.7% to 60.2% | 2.5% of answers can be acted on at probability 1.00 or more |
| chain_proposal_outcome | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| drug_recall_severity | classify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| audit_material_weakness | classify | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| sba_loan_charged_off | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| money_fund_holding_category | classify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| proxy_vote_cast | forecast | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| yield_curve_inverted | compute | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| mine_injury_severity | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| prevailing_wage_level | compute | 60.0% | 44.6% to 73.7% | 20.0% of answers can be acted on at probability 1.00 or more |
| company_sector_from_name | classify | 62.5% | 47.0% to 75.8% | 5.0% of answers can be acted on at probability 0.98 or more |
| country_income_group | classify | 62.5% | 47.0% to 75.8% | 57.5% of answers can be acted on at probability 0.88 or more |
| mine_accident_class | classify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| mp_interest_category | classify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| sanctions_alias_match | match | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| device_recall_severity | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| short_interest_percent_check | compute | 65.0% | 49.5% to 77.9% | 2.5% of answers can be acted on at probability 1.00 or more |
| fund_holding_asset_class | classify | 67.5% | 52.0% to 79.9% | 62.5% of answers can be acted on at probability 0.89 or more |
| xbrl_debit_or_credit | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| complaint_product | classify | 69.6% | 49.1% to 84.4% | 52.2% of answers can be acted on at probability 0.99 or more |
| fed_document_type | classify | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| filing_which_figure_is_wrong | compute | 70.0% | 54.6% to 81.9% | 7.5% of answers can be acted on at probability 1.00 or more |
| cot_open_interest_check | compute | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| entity_other_name_match | match | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| private_issuer_industry | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| bill_policy_area | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| filing_totals_check | compute | 75.0% | 59.8% to 85.8% | 25.0% of answers can be acted on at probability 1.00 or more |
| grant_activity_category | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| research_award_directorate | classify | 75.0% | 59.8% to 85.8% | 40.0% of answers can be acted on at probability 0.99 or more |
| tariff_heading | match | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| charity_purpose | classify | 77.5% | 62.5% to 87.7% | 70.0% of answers can be acted on at probability 0.96 or more |
| line_item_statement | classify | 77.5% | 62.5% to 87.7% | 52.5% of answers can be acted on at probability 0.94 or more |
| pension_funding_status | compute | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| assessment_ratio_check | compute | 80.0% | 65.2% to 89.5% | 17.5% of answers can be acted on at probability 1.00 or more |
| bank_highest_capital_ratio | compute | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| bank_item_for_definition | match | 80.0% | 65.2% to 89.5% | 67.5% of answers can be acted on at probability 0.99 or more |
| amendment_applied | verify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| audit_finding_requirement | classify | 82.5% | 68.0% to 91.3% | 15.0% of answers can be acted on at probability 1.00 or more |
| real_cfr_amendment_error | verify | 82.5% | 68.0% to 91.3% | 17.5% of answers can be acted on at probability 1.00 or more |
| sba_guarantee_within_cap | compute | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| small_business_award_agency | classify | 82.5% | 68.0% to 91.3% | 20.0% of answers can be acted on at probability 0.99 or more |
| vehicle_complaint_component | classify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| bank_fails_within_two_years | forecast | 85.0% | 70.9% to 92.9% | 25.0% of answers can be acted on at probability 0.98 or more |
| disaster_damage_category | classify | 85.0% | 70.9% to 92.9% | 65.0% of answers can be acted on at probability 0.94 or more |
| fund_fee_table_check | compute | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| insider_transaction_code | classify | 85.0% | 70.9% to 92.9% | 57.5% of answers can be acted on at probability 0.96 or more |
| largest_change_in_series | compute | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| nonprofit_return_check | compute | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| retracted_paper_field | classify | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| fcm_net_capital_check | compute | 87.5% | 73.9% to 94.5% | no threshold reaches it |
| fed_release_topic | classify | 87.5% | 73.9% to 94.5% | 55.0% of answers can be acted on at probability 0.99 or more |
| vehicle_recall_component | classify | 87.5% | 73.9% to 94.5% | 72.5% of answers can be acted on at probability 0.99 or more |
| doj_case_topic | classify | 90.0% | 76.9% to 96.0% | 90.0% of answers can be acted on at probability 0.98 or more |
| line_item_tag | match | 90.0% | 76.9% to 96.0% | 72.5% of answers can be acted on at probability 0.89 or more |
| pension_plan_accounts_check | compute | 90.0% | 76.9% to 96.0% | no threshold reaches it |
| proxy_proposal_sponsor | classify | 90.0% | 76.9% to 96.0% | 80.0% of answers can be acted on at probability 0.78 or more |
| audit_questioned_costs | read | 92.5% | 80.1% to 97.4% | 80.0% of answers can be acted on at probability 0.94 or more |
| bank_enforcement_type | classify | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.99 or more |
| bdc_loan_marked_below_90 | compute | 92.5% | 80.1% to 97.4% | 55.0% of answers can be acted on at probability 1.00 or more |
| chain_proposal_type | classify | 92.5% | 80.1% to 97.4% | 67.5% of answers can be acted on at probability 0.99 or more |
| xbrl_tag_for_definition | match | 92.5% | 80.1% to 97.4% | 55.0% of answers can be acted on at probability 0.99 or more |
| bank_balance_sheet_check | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| chain_vote_tally | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| claim_vs_doj_release | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| contract_goods_works_services | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.75 or more |
| rule_action_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.97 or more |
| storm_event_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.72 or more |
| claim_vs_fed_document | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.98 or more |
| claim_vs_fed_paper | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| claim_vs_prospectus | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| claim_vs_regulation | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| claim_vs_sec_complaint | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| import_code_industry | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.76 or more |
| real_nonprofit_return_error | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 1.00 or more |
| roll_call_result | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| cot_speculators_net_long | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| disaster_federal_share | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| discount_window_record_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| emissions_allowances_surrendered | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| fails_to_deliver_value | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| form_d_amounts_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| indicator_for_definition | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| loan_within_conforming_limit | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| notice_issuing_agency | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| occupation_for_duties | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| prospectus_section | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| real_balance_sheet_mismatch | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| regulation_heading_match | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| storm_casualties_reported | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.57 or more |
| treasury_security_type | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |

## Wrong answers given with the most confidence

- `cot_open_interest_check-1047d9b67573`: answered **no** at 1.00, right answer **yes**. Label from: injected error. Evidence: `{}`
- `amendment_applied-ae417c670335`: answered **no** at 1.00, right answer **yes**. Label from: injected error. Evidence: `{}`
- `fcm_net_capital_check-3bd43f98208d`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "Net capital requirement", "published": 106107692.0, "shown": -106107692.0, "kind": "sign"}`
- `yield_curve_inverted-42e9700e9a9d`: answered **none** at 1.00, right answer **short**. Label from: arithmetic. Evidence: `{}`
- `amendment_applied-2dd3940c7489`: answered **no** at 1.00, right answer **yes**. Label from: injected error. Evidence: `{}`
- `nonprofit_return_check-b3b8f1404453`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "Net assets, end of year", "published": 152928.0, "shown": 153928, "kind": "digit"}`
- `bank_balance_sheet_check-1c25b04c6eb8`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "Total equity capital", "published": 1337.0, "shown": -1337.0, "kind": "sign"}`
- `fund_fee_table_check-25dd43cb6139`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "Acquired fund fees and expenses", "published_bp": 31, "shown_bp": 49}`
- `nonprofit_return_check-39efc35f6b89`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "Total liabilities, end of year", "published": 1000.0, "shown": 100.0, "kind": "scale"}`
- `nonprofit_return_check-93d366c7b6f8`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "Net assets, end of year", "published": 374746.0, "shown": -374746.0, "kind": "sign"}`
- `amendment_applied-c0fe02a626ad`: answered **no** at 1.00, right answer **yes**. Label from: injected error. Evidence: `{}`
- `fcm_net_capital_check-387c46e59164`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "Customer assets in segregation", "published": 167712838.0, "shown": 161712838, "kind": "digit"}`
- `real_nonprofit_return_error-6db4f29d8e00`: answered **yes** at 1.00, right answer **no**. Label from: arithmetic. Evidence: `{"revenue_gap": 0.0, "net_assets_gap": -551.0}`
- `fund_fee_table_check-ec9f10d52d6d`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "Management fees", "published_bp": 5, "shown_bp": 8}`
- `pension_plan_accounts_check-a84ff75f0866`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "Total liabilities, end of year", "published": 89640.0, "shown": 59640, "kind": "digit"}`
