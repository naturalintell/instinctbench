# Report card: grok-4.3 (no reasoning)

3663 test items, 92 task families. Accuracy **75.6%** (95% interval 74.2% to 77.0%). A call that failed counts as wrong (0).

| Measure | Value |
|---|---|
| Cost per 1,000 decisions | $0.659 |
| Response time, median / 95th percentile | 540 / 776 ms |
| Calibration error (0 is best) | 0.124 |
| Brier score (0 is best) | 0.402 |
| Share of decisions code can take at 5% error | 0.0% |

## Task families, weakest first

| Family | Needs | Accuracy | 95% interval | Acting at 5% error |
|---|---|---|---|---|
| real_filing_error_term | compute | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| sba_guarantee_within_cap | compute | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| filing_which_figure_is_wrong | compute | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| lei_checksum | compute | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| amendment_applied | verify | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| drug_recall_severity | classify | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| proxy_vote_cast | forecast | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| fund_fee_table_check | compute | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| audit_material_weakness | classify | 50.0% | 35.2% to 64.8% | 5.0% of answers can be acted on at probability 0.80 or more |
| fcm_net_capital_check | compute | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| prevailing_wage_level | compute | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| sanctions_alias_match | match | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| company_sector_from_name | classify | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 0.95 or more |
| fails_to_deliver_value | compute | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| nonprofit_return_check | compute | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| sba_loan_charged_off | forecast | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 0.80 or more |
| short_interest_percent_check | compute | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| chain_proposal_outcome | forecast | 57.5% | 42.2% to 71.5% | 10.0% of answers can be acted on at probability 0.95 or more |
| cot_open_interest_check | compute | 57.5% | 42.2% to 71.5% | 2.5% of answers can be acted on at probability 0.99 or more |
| mine_injury_severity | forecast | 57.5% | 42.2% to 71.5% | 15.0% of answers can be acted on at probability 0.90 or more |
| money_fund_holding_category | classify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| real_nonprofit_return_error | compute | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| country_income_group | classify | 62.5% | 47.0% to 75.8% | 40.0% of answers can be acted on at probability 0.90 or more |
| pension_plan_accounts_check | compute | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| form_d_amounts_check | compute | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| loan_within_conforming_limit | read | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| mp_interest_category | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| yield_curve_inverted | compute | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| entity_other_name_match | match | 67.5% | 52.0% to 79.9% | 7.5% of answers can be acted on at probability 0.95 or more |
| fund_holding_asset_class | classify | 67.5% | 52.0% to 79.9% | 12.5% of answers can be acted on at probability 0.95 or more |
| insider_transaction_code | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| mine_accident_class | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| line_item_statement | classify | 70.0% | 54.6% to 81.9% | 17.5% of answers can be acted on at probability 0.95 or more |
| research_award_directorate | classify | 70.0% | 54.6% to 81.9% | 5.0% of answers can be acted on at probability 0.95 or more |
| xbrl_debit_or_credit | classify | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| bank_highest_capital_ratio | compute | 72.5% | 57.2% to 83.9% | 32.5% of answers can be acted on at probability 0.95 or more |
| device_recall_severity | classify | 72.5% | 57.2% to 83.9% | 20.0% of answers can be acted on at probability 0.75 or more |
| discount_window_record_check | compute | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| fed_document_type | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| grant_activity_category | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| complaint_product | classify | 73.9% | 53.5% to 87.5% | 21.7% of answers can be acted on at probability 0.95 or more |
| assessment_ratio_check | compute | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| bill_policy_area | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| private_issuer_industry | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| tariff_heading | match | 75.0% | 59.8% to 85.8% | 7.5% of answers can be acted on at probability 0.95 or more |
| emissions_allowances_surrendered | read | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| bank_balance_sheet_check | compute | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| filing_totals_check | compute | 80.0% | 65.2% to 89.5% | 2.5% of answers can be acted on at probability 0.98 or more |
| real_cfr_amendment_error | verify | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| audit_finding_requirement | classify | 82.5% | 68.0% to 91.3% | 50.0% of answers can be acted on at probability 0.95 or more |
| bank_fails_within_two_years | forecast | 82.5% | 68.0% to 91.3% | 2.5% of answers can be acted on at probability 0.95 or more |
| disaster_damage_category | classify | 82.5% | 68.0% to 91.3% | 22.5% of answers can be acted on at probability 0.95 or more |
| vehicle_recall_component | classify | 82.5% | 68.0% to 91.3% | 82.5% of answers can be acted on at probability 0.90 or more |
| bank_item_for_definition | match | 85.0% | 70.9% to 92.9% | 67.5% of answers can be acted on at probability 0.90 or more |
| charity_purpose | classify | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| import_code_industry | classify | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| largest_change_in_series | compute | 85.0% | 70.9% to 92.9% | 7.5% of answers can be acted on at probability 1.00 or more |
| line_item_tag | match | 85.0% | 70.9% to 92.9% | 60.0% of answers can be acted on at probability 0.85 or more |
| vehicle_complaint_component | classify | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| xbrl_tag_for_definition | match | 85.0% | 70.9% to 92.9% | 67.5% of answers can be acted on at probability 0.80 or more |
| claim_vs_fed_paper | verify | 87.5% | 73.9% to 94.5% | no threshold reaches it |
| pension_funding_status | compute | 87.5% | 73.9% to 94.5% | no threshold reaches it |
| proxy_proposal_sponsor | classify | 87.5% | 73.9% to 94.5% | 75.0% of answers can be acted on at probability 0.80 or more |
| retracted_paper_field | classify | 87.5% | 73.9% to 94.5% | 7.5% of answers can be acted on at probability 0.95 or more |
| audit_questioned_costs | read | 90.0% | 76.9% to 96.0% | 52.5% of answers can be acted on at probability 0.95 or more |
| claim_vs_fed_document | verify | 90.0% | 76.9% to 96.0% | 87.5% of answers can be acted on at probability 0.90 or more |
| roll_call_result | compute | 90.0% | 76.9% to 96.0% | 20.0% of answers can be acted on at probability 1.00 or more |
| rule_action_type | classify | 90.0% | 76.9% to 96.0% | 47.5% of answers can be acted on at probability 0.95 or more |
| small_business_award_agency | classify | 90.0% | 76.9% to 96.0% | no threshold reaches it |
| chain_proposal_type | classify | 92.5% | 80.1% to 97.4% | 82.5% of answers can be acted on at probability 0.90 or more |
| claim_vs_doj_release | verify | 92.5% | 80.1% to 97.4% | 32.5% of answers can be acted on at probability 0.95 or more |
| storm_event_type | classify | 92.5% | 80.1% to 97.4% | 82.5% of answers can be acted on at probability 0.85 or more |
| bdc_loan_marked_below_90 | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.95 or more |
| contract_goods_works_services | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| doj_case_topic | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| fed_release_topic | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.75 or more |
| bank_enforcement_type | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.85 or more |
| chain_vote_tally | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.90 or more |
| claim_vs_prospectus | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| indicator_for_definition | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| real_balance_sheet_mismatch | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.90 or more |
| regulation_heading_match | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.75 or more |
| auction_bid_to_cover | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.65 or more |
| claim_vs_regulation | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| claim_vs_sec_complaint | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |
| cot_speculators_net_long | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| disaster_federal_share | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.75 or more |
| notice_issuing_agency | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.60 or more |
| occupation_for_duties | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| prospectus_section | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.75 or more |
| storm_casualties_reported | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.65 or more |
| treasury_security_type | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.75 or more |

## Wrong answers given with the most confidence

- `pension_funding_status-25a92517ab8d`: answered **1** at 1.00, right answer **2**. Label from: arithmetic. Evidence: `{"ratio": 0.8074}`
- `form_d_amounts_check-a92b51f44994`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "Total amount sold", "published": 10935.0, "shown": 10395, "kind": "swap"}`
- `emissions_allowances_surrendered-5399fd1af98d`: answered **yes** at 1.00, right answer **no**. Label from: arithmetic. Evidence: `{}`
- `loan_within_conforming_limit-246aa668f7df`: answered **no** at 1.00, right answer **yes**. Label from: arithmetic. Evidence: `{"limit": 1551250.0}`
- `pension_funding_status-f89be0a2bcdc`: answered **1** at 1.00, right answer **2**. Label from: arithmetic. Evidence: `{"ratio": 0.8432}`
- `short_interest_percent_check-d2f28b3c8b80`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "percentage", "published": 1.74136828, "shown": 17.41}`
- `loan_within_conforming_limit-c9c97416214d`: answered **yes** at 1.00, right answer **no**. Label from: arithmetic. Evidence: `{"limit": 981500.0}`
- `pension_funding_status-8ddaa4d9b8b0`: answered **1** at 1.00, right answer **2**. Label from: arithmetic. Evidence: `{"ratio": 0.8577}`
- `form_d_amounts_check-f3723b29526a`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "Total offering amount", "published": 5000000.0, "shown": 1825000.0, "kind": "other"}`
- `emissions_allowances_surrendered-956ac8423fbf`: answered **yes** at 1.00, right answer **no**. Label from: arithmetic. Evidence: `{}`
- `loan_within_conforming_limit-7404f3fb91be`: answered **no** at 1.00, right answer **yes**. Label from: arithmetic. Evidence: `{"limit": 1032650.0}`
- `form_d_amounts_check-0a76bd9d3728`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "Total amount sold", "published": 175000.0, "shown": 165000, "kind": "digit"}`
- `form_d_amounts_check-d172a30e6df1`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "Total amount sold", "published": 29200.0, "shown": 29900, "kind": "digit"}`
- `fails_to_deliver_value-50228637fadc`: answered **no** at 1.00, right answer **yes**. Label from: arithmetic. Evidence: `{"value": 334587}`
- `form_d_amounts_check-c09b7efdc331`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "Total amount sold", "published": 665000.0, "shown": 60000.0, "kind": "other"}`
