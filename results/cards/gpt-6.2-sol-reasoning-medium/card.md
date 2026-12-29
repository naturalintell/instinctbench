# Report card: gpt-6.2-sol (reasoning, medium)

3663 test items, 92 task families. Accuracy **92.2%** (95% interval 91.3% to 93.0%). A call that failed counts as wrong (0).

| Measure | Value |
|---|---|
| Cost per 1,000 decisions | $0.924 |
| Response time, median / 95th percentile | 782 / 1991 ms |
| Calibration error (0 is best) | 0.048 |
| Brier score (0 is best) | 0.131 |
| Share of decisions code can take at 5% error | 93.3% |

## Task families, weakest first

| Family | Needs | Accuracy | 95% interval | Acting at 5% error |
|---|---|---|---|---|
| proxy_vote_cast | forecast | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| drug_recall_severity | classify | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 0.99 or more |
| sba_loan_charged_off | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| company_sector_from_name | classify | 67.5% | 52.0% to 79.9% | 32.5% of answers can be acted on at probability 0.96 or more |
| fund_holding_asset_class | classify | 67.5% | 52.0% to 79.9% | 67.5% of answers can be acted on at probability 0.97 or more |
| real_filing_error_term | compute | 67.5% | 52.0% to 79.9% | 30.0% of answers can be acted on at probability 1.00 or more |
| audit_material_weakness | classify | 70.0% | 54.6% to 81.9% | 15.0% of answers can be acted on at probability 0.98 or more |
| country_income_group | classify | 70.0% | 54.6% to 81.9% | 67.5% of answers can be acted on at probability 0.93 or more |
| mine_accident_class | classify | 72.5% | 57.2% to 83.9% | 20.0% of answers can be acted on at probability 1.00 or more |
| charity_purpose | classify | 77.5% | 62.5% to 87.7% | 77.5% of answers can be acted on at probability 0.94 or more |
| mine_injury_severity | forecast | 77.5% | 62.5% to 87.7% | 37.5% of answers can be acted on at probability 0.97 or more |
| money_fund_holding_category | classify | 77.5% | 62.5% to 87.7% | 40.0% of answers can be acted on at probability 1.00 or more |
| sanctions_alias_match | match | 77.5% | 62.5% to 87.7% | 17.5% of answers can be acted on at probability 0.99 or more |
| device_recall_severity | classify | 80.0% | 65.2% to 89.5% | 62.5% of answers can be acted on at probability 0.92 or more |
| xbrl_debit_or_credit | classify | 82.5% | 68.0% to 91.3% | 42.5% of answers can be acted on at probability 1.00 or more |
| entity_other_name_match | match | 85.0% | 70.9% to 92.9% | 60.0% of answers can be acted on at probability 0.96 or more |
| grant_activity_category | classify | 85.0% | 70.9% to 92.9% | 72.5% of answers can be acted on at probability 0.96 or more |
| insider_transaction_code | classify | 85.0% | 70.9% to 92.9% | 62.5% of answers can be acted on at probability 1.00 or more |
| private_issuer_industry | classify | 85.0% | 70.9% to 92.9% | 75.0% of answers can be acted on at probability 0.91 or more |
| vehicle_complaint_component | classify | 85.0% | 70.9% to 92.9% | 75.0% of answers can be acted on at probability 0.98 or more |
| audit_finding_requirement | classify | 87.5% | 73.9% to 94.5% | 82.5% of answers can be acted on at probability 0.99 or more |
| bill_policy_area | classify | 87.5% | 73.9% to 94.5% | 87.5% of answers can be acted on at probability 0.95 or more |
| research_award_directorate | classify | 87.5% | 73.9% to 94.5% | 72.5% of answers can be acted on at probability 0.96 or more |
| retracted_paper_field | classify | 87.5% | 73.9% to 94.5% | 70.0% of answers can be acted on at probability 0.97 or more |
| bank_fails_within_two_years | forecast | 90.0% | 76.9% to 96.0% | 57.5% of answers can be acted on at probability 0.98 or more |
| chain_proposal_outcome | forecast | 90.0% | 76.9% to 96.0% | 70.0% of answers can be acted on at probability 0.83 or more |
| chain_proposal_type | classify | 90.0% | 76.9% to 96.0% | 82.5% of answers can be acted on at probability 0.97 or more |
| small_business_award_agency | classify | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.95 or more |
| complaint_product | classify | 91.3% | 73.2% to 97.6% | 95.7% of answers can be acted on at probability 0.98 or more |
| audit_questioned_costs | read | 92.5% | 80.1% to 97.4% | 67.5% of answers can be acted on at probability 0.99 or more |
| bank_item_for_definition | match | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.64 or more |
| disaster_damage_category | classify | 92.5% | 80.1% to 97.4% | 85.0% of answers can be acted on at probability 0.96 or more |
| doj_case_topic | classify | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.89 or more |
| line_item_statement | classify | 92.5% | 80.1% to 97.4% | 70.0% of answers can be acted on at probability 0.99 or more |
| proxy_proposal_sponsor | classify | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.98 or more |
| vehicle_recall_component | classify | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.97 or more |
| contract_goods_works_services | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| fed_document_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.93 or more |
| import_code_industry | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.72 or more |
| mp_interest_category | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.73 or more |
| xbrl_tag_for_definition | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.75 or more |
| fed_release_topic | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.97 or more |
| line_item_tag | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.83 or more |
| real_cfr_amendment_error | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.94 or more |
| rule_action_type | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.98 or more |
| tariff_heading | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.39 or more |
| amendment_applied | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| assessment_ratio_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| auction_bid_to_cover | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| bank_balance_sheet_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| bank_enforcement_type | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.94 or more |
| bank_highest_capital_ratio | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| bdc_loan_marked_below_90 | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| chain_vote_tally | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| claim_vs_doj_release | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| claim_vs_fed_document | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| claim_vs_fed_paper | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| claim_vs_prospectus | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| claim_vs_regulation | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| claim_vs_sec_complaint | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| cot_open_interest_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| cot_speculators_net_long | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| disaster_federal_share | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| discount_window_record_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| emissions_allowances_surrendered | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| fails_to_deliver_value | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| fcm_net_capital_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| filing_totals_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| filing_which_figure_is_wrong | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| form_d_amounts_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| fund_fee_table_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| indicator_for_definition | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| largest_change_in_series | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| lei_checksum | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| loan_within_conforming_limit | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| nonprofit_return_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| notice_issuing_agency | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| occupation_for_duties | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| pension_funding_status | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| pension_plan_accounts_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| prevailing_wage_level | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| prospectus_section | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| real_balance_sheet_mismatch | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| real_nonprofit_return_error | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| regulation_heading_match | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| roll_call_result | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| sba_guarantee_within_cap | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| short_interest_percent_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| storm_casualties_reported | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.94 or more |
| storm_event_type | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.78 or more |
| treasury_security_type | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| yield_curve_inverted | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |

## Wrong answers given with the most confidence

- `vehicle_complaint_component-09957bc34a07`: answered **power_train** at 1.00, right answer **engine**. Label from: publisher field. Evidence: `{"component": "ENGINE"}`
- `audit_finding_requirement-4fe5702be4d5`: answered **allowable_costs** at 1.00, right answer **reporting**. Label from: publisher field. Evidence: `{"code": "L"}`
- `insider_transaction_code-3ca1066652ee`: answered **P** at 1.00, right answer **J**. Label from: publisher field. Evidence: `{"code": "J"}`
- `mine_accident_class-619dc3e82cd5`: answered **handling** at 0.99, right answer **machinery**. Label from: publisher field. Evidence: `{}`
- `money_fund_holding_category-d13a462665a8`: answered **other_municipal** at 0.99, right answer **nonfinancial_cp**. Label from: publisher field. Evidence: `{"category": "Non-Financial Company Commercial Paper"}`
- `xbrl_debit_or_credit-e18cec3a50fb`: answered **credit** at 0.99, right answer **debit**. Label from: publisher field. Evidence: `{"tag": "IncreaseDecreaseInInterestPayableNet"}`
- `sanctions_alias_match-ce4ba5c8daea`: answered **no** at 0.99, right answer **yes**. Label from: publisher field. Evidence: `{"program": "RUSSIA-EO14024"}`
- `sanctions_alias_match-2ce1403e4d1e`: answered **yes** at 0.99, right answer **no**. Label from: publisher field. Evidence: `{"program": "GLOMAG"}`
- `private_issuer_industry-57573a86d344`: answered **health** at 0.99, right answer **energy**. Label from: publisher field. Evidence: `{"industry": "Other Energy"}`
- `audit_finding_requirement-5162fa30f683`: answered **procurement** at 0.99, right answer **subrecipient**. Label from: publisher field. Evidence: `{"code": "M"}`
- `bill_policy_area-9e3b29ae63ae`: answered **foreign_trade_and_international_finance** at 0.99, right answer **international_affairs**. Label from: publisher field. Evidence: `{}`
- `tariff_heading-bdc9b63ea90a`: answered **F** at 0.99, right answer **A**. Label from: publisher field. Evidence: `{}`
- `mp_interest_category-f38306d06e83`: answered **land** at 0.99, right answer **misc**. Label from: publisher field. Evidence: `{"category": "Miscellaneous"}`
- `line_item_statement-e57c60c2bff3`: answered **BS** at 0.99, right answer **CF**. Label from: publisher field. Evidence: `{"tag": "IncreaseDecreaseInDeferredRevenue"}`
- `real_filing_error_term-63dce4192fe2`: answered **fx** at 0.99, right answer **cash_end**. Label from: later record. Evidence: `{"cause": "sign_flip", "wrong_tag": "CashAndCashEquivalentsAtCarryingValue", "period": "2019-06-30", "filed_value": 33769, "later_value": 33923, "later_filing": "0001213900-21-039956", "later_form": "10-Q/A", "later_file`
