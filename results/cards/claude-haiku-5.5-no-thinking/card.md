# Report card: claude-haiku-5.5 (no thinking)

3663 test items, 92 task families. Accuracy **79.2%** (95% interval 77.8% to 80.5%). A call that failed counts as wrong (0).

| Measure | Value |
|---|---|
| Cost per 1,000 decisions | $0.076 |
| Response time, median / 95th percentile | 605 / 1596 ms |
| Calibration error (0 is best) | 0.068 |
| Brier score (0 is best) | 0.327 |
| Share of decisions code can take at 5% error | 0.0% |

## Task families, weakest first

| Family | Needs | Accuracy | 95% interval | Acting at 5% error |
|---|---|---|---|---|
| real_filing_error_term | compute | 20.0% | 10.5% to 34.8% | no threshold reaches it |
| audit_material_weakness | classify | 42.5% | 28.5% to 57.8% | 2.5% of answers can be acted on at probability 0.85 or more |
| drug_recall_severity | classify | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| filing_which_figure_is_wrong | compute | 45.0% | 30.7% to 60.2% | 2.5% of answers can be acted on at probability 0.95 or more |
| proxy_vote_cast | forecast | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| fund_fee_table_check | compute | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| cot_open_interest_check | compute | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| sba_loan_charged_off | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| short_interest_percent_check | compute | 52.5% | 37.5% to 67.1% | 2.5% of answers can be acted on at probability 0.99 or more |
| amendment_applied | verify | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| assessment_ratio_check | compute | 57.5% | 42.2% to 71.5% | 7.5% of answers can be acted on at probability 1.00 or more |
| company_sector_from_name | classify | 57.5% | 42.2% to 71.5% | 15.0% of answers can be acted on at probability 0.90 or more |
| fails_to_deliver_value | compute | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| lei_checksum | compute | 57.5% | 42.2% to 71.5% | 2.5% of answers can be acted on at probability 0.95 or more |
| prevailing_wage_level | compute | 57.5% | 42.2% to 71.5% | 12.5% of answers can be acted on at probability 0.98 or more |
| chain_proposal_outcome | forecast | 60.0% | 44.6% to 73.7% | 12.5% of answers can be acted on at probability 0.95 or more |
| mine_accident_class | classify | 62.5% | 47.0% to 75.8% | 7.5% of answers can be acted on at probability 0.95 or more |
| mine_injury_severity | forecast | 62.5% | 47.0% to 75.8% | 15.0% of answers can be acted on at probability 0.85 or more |
| fed_document_type | classify | 65.0% | 49.5% to 77.9% | 20.0% of answers can be acted on at probability 0.90 or more |
| sanctions_alias_match | match | 65.0% | 49.5% to 77.9% | 10.0% of answers can be acted on at probability 0.90 or more |
| bank_highest_capital_ratio | compute | 67.5% | 52.0% to 79.9% | 2.5% of answers can be acted on at probability 1.00 or more |
| country_income_group | classify | 67.5% | 52.0% to 79.9% | 65.0% of answers can be acted on at probability 0.72 or more |
| entity_other_name_match | match | 67.5% | 52.0% to 79.9% | 27.5% of answers can be acted on at probability 0.90 or more |
| real_nonprofit_return_error | compute | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| bank_balance_sheet_check | compute | 70.0% | 54.6% to 81.9% | 15.0% of answers can be acted on at probability 0.98 or more |
| filing_totals_check | compute | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| fund_holding_asset_class | classify | 70.0% | 54.6% to 81.9% | 65.0% of answers can be acted on at probability 0.72 or more |
| grant_activity_category | classify | 70.0% | 54.6% to 81.9% | 30.0% of answers can be acted on at probability 0.85 or more |
| money_fund_holding_category | classify | 70.0% | 54.6% to 81.9% | 7.5% of answers can be acted on at probability 0.95 or more |
| pension_plan_accounts_check | compute | 70.0% | 54.6% to 81.9% | 5.0% of answers can be acted on at probability 0.99 or more |
| research_award_directorate | classify | 70.0% | 54.6% to 81.9% | 15.0% of answers can be acted on at probability 0.95 or more |
| bill_policy_area | classify | 72.5% | 57.2% to 83.9% | 37.5% of answers can be acted on at probability 0.90 or more |
| insider_transaction_code | classify | 72.5% | 57.2% to 83.9% | 52.5% of answers can be acted on at probability 0.85 or more |
| xbrl_debit_or_credit | classify | 72.5% | 57.2% to 83.9% | 27.5% of answers can be acted on at probability 0.95 or more |
| line_item_statement | classify | 75.0% | 59.8% to 85.8% | 45.0% of answers can be acted on at probability 0.90 or more |
| sba_guarantee_within_cap | compute | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| real_cfr_amendment_error | verify | 77.5% | 62.5% to 87.7% | 25.0% of answers can be acted on at probability 0.95 or more |
| tariff_heading | match | 77.5% | 62.5% to 87.7% | 50.0% of answers can be acted on at probability 0.85 or more |
| complaint_product | classify | 78.3% | 58.1% to 90.3% | 30.4% of answers can be acted on at probability 0.93 or more |
| device_recall_severity | classify | 80.0% | 65.2% to 89.5% | 7.5% of answers can be acted on at probability 0.85 or more |
| mp_interest_category | classify | 80.0% | 65.2% to 89.5% | 25.0% of answers can be acted on at probability 0.90 or more |
| audit_finding_requirement | classify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| charity_purpose | classify | 82.5% | 68.0% to 91.3% | 62.5% of answers can be acted on at probability 0.85 or more |
| disaster_damage_category | classify | 82.5% | 68.0% to 91.3% | 57.5% of answers can be acted on at probability 0.82 or more |
| form_d_amounts_check | compute | 82.5% | 68.0% to 91.3% | 2.5% of answers can be acted on at probability 1.00 or more |
| private_issuer_industry | classify | 82.5% | 68.0% to 91.3% | 50.0% of answers can be acted on at probability 0.85 or more |
| proxy_proposal_sponsor | classify | 82.5% | 68.0% to 91.3% | 70.0% of answers can be acted on at probability 0.85 or more |
| auction_bid_to_cover | compute | 85.0% | 70.9% to 92.9% | 2.5% of answers can be acted on at probability 1.00 or more |
| discount_window_record_check | compute | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| nonprofit_return_check | compute | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| small_business_award_agency | classify | 85.0% | 70.9% to 92.9% | 20.0% of answers can be acted on at probability 0.90 or more |
| vehicle_recall_component | classify | 85.0% | 70.9% to 92.9% | 72.5% of answers can be acted on at probability 0.85 or more |
| xbrl_tag_for_definition | match | 85.0% | 70.9% to 92.9% | 57.5% of answers can be acted on at probability 0.85 or more |
| audit_questioned_costs | read | 87.5% | 73.9% to 94.5% | 67.5% of answers can be acted on at probability 0.90 or more |
| bank_item_for_definition | match | 87.5% | 73.9% to 94.5% | 67.5% of answers can be acted on at probability 0.90 or more |
| chain_proposal_type | classify | 87.5% | 73.9% to 94.5% | 70.0% of answers can be acted on at probability 0.93 or more |
| retracted_paper_field | classify | 87.5% | 73.9% to 94.5% | 77.5% of answers can be acted on at probability 0.72 or more |
| roll_call_result | compute | 87.5% | 73.9% to 94.5% | 12.5% of answers can be acted on at probability 0.98 or more |
| vehicle_complaint_component | classify | 87.5% | 73.9% to 94.5% | 77.5% of answers can be acted on at probability 0.70 or more |
| bank_fails_within_two_years | forecast | 90.0% | 76.9% to 96.0% | 5.0% of answers can be acted on at probability 0.95 or more |
| line_item_tag | match | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.62 or more |
| yield_curve_inverted | compute | 90.0% | 76.9% to 96.0% | 55.0% of answers can be acted on at probability 0.95 or more |
| bank_enforcement_type | classify | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.93 or more |
| bdc_loan_marked_below_90 | compute | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.97 or more |
| doj_case_topic | classify | 92.5% | 80.1% to 97.4% | 85.0% of answers can be acted on at probability 0.85 or more |
| fcm_net_capital_check | compute | 92.5% | 80.1% to 97.4% | 7.5% of answers can be acted on at probability 0.98 or more |
| import_code_industry | classify | 92.5% | 80.1% to 97.4% | 65.0% of answers can be acted on at probability 0.85 or more |
| rule_action_type | classify | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.72 or more |
| storm_event_type | classify | 92.5% | 80.1% to 97.4% | 70.0% of answers can be acted on at probability 0.72 or more |
| claim_vs_fed_paper | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| claim_vs_prospectus | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.90 or more |
| contract_goods_works_services | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| fed_release_topic | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| largest_change_in_series | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| loan_within_conforming_limit | read | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.90 or more |
| pension_funding_status | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.93 or more |
| claim_vs_fed_document | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| claim_vs_sec_complaint | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.50 or more |
| indicator_for_definition | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.35 or more |
| notice_issuing_agency | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.30 or more |
| chain_vote_tally | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| claim_vs_doj_release | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| claim_vs_regulation | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |
| cot_speculators_net_long | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| disaster_federal_share | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| emissions_allowances_surrendered | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| occupation_for_duties | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |
| prospectus_section | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |
| real_balance_sheet_mismatch | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| regulation_heading_match | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.45 or more |
| storm_casualties_reported | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.55 or more |
| treasury_security_type | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |

## Wrong answers given with the most confidence

- `audit_finding_requirement-68d0f2bc4874`: answered **allowable_costs** at 1.00, right answer **reporting**. Label from: publisher field. Evidence: `{"code": "L"}`
- `nonprofit_return_check-39efc35f6b89`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "Total liabilities, end of year", "published": 1000.0, "shown": 100.0, "kind": "scale"}`
- `nonprofit_return_check-882384ced19f`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "Net assets, end of year", "published": -14906.0, "shown": 14906.0, "kind": "sign"}`
- `assessment_ratio_check-a5fb095e4a16`: answered **yes** at 0.99, right answer **no**. Label from: injected error. Evidence: `{"changed": "ratio", "published": 0.318, "shown": 0.279}`
- `real_nonprofit_return_error-12dab01160e2`: answered **yes** at 0.99, right answer **no**. Label from: arithmetic. Evidence: `{"revenue_gap": 0.0, "net_assets_gap": 5357.0}`
- `assessment_ratio_check-8af2a9f17a05`: answered **yes** at 0.99, right answer **no**. Label from: injected error. Evidence: `{"changed": "ratio", "published": 0.689, "shown": 0.771}`
- `fails_to_deliver_value-0adff96231ad`: answered **no** at 0.99, right answer **yes**. Label from: arithmetic. Evidence: `{"value": 493635}`
- `fails_to_deliver_value-1810492b5f9a`: answered **no** at 0.99, right answer **yes**. Label from: arithmetic. Evidence: `{"value": 105912}`
- `form_d_amounts_check-0a76bd9d3728`: answered **yes** at 0.99, right answer **no**. Label from: injected error. Evidence: `{"changed": "Total amount sold", "published": 175000.0, "shown": 165000, "kind": "digit"}`
- `fails_to_deliver_value-56c441d50cb4`: answered **no** at 0.99, right answer **yes**. Label from: arithmetic. Evidence: `{"value": 227992}`
- `fails_to_deliver_value-30d24fcfb54d`: answered **no** at 0.99, right answer **yes**. Label from: arithmetic. Evidence: `{"value": 174628}`
- `fails_to_deliver_value-4fe8d98dbaa7`: answered **no** at 0.99, right answer **yes**. Label from: arithmetic. Evidence: `{"value": 197660}`
- `assessment_ratio_check-3a3f1647c8ef`: answered **yes** at 0.99, right answer **no**. Label from: injected error. Evidence: `{"changed": "ratio", "published": 0.527, "shown": 0.422}`
- `form_d_amounts_check-7d4f8e76e61f`: answered **yes** at 0.98, right answer **no**. Label from: injected error. Evidence: `{"changed": "Total remaining to be sold", "published": 772902.0, "shown": 727902, "kind": "swap"}`
- `assessment_ratio_check-2bb2b9a28779`: answered **yes** at 0.98, right answer **no**. Label from: injected error. Evidence: `{"changed": "ratio", "published": 0.25, "shown": 0.2}`
