# Report card: jev-1.13.0

3663 test items, 92 task families. Accuracy **78.8%** (95% interval 77.4% to 80.1%). A call that failed counts as wrong (0).

| Measure | Value |
|---|---|
| Cost per 1,000 decisions | $0.022 |
| Response time, median / 95th percentile | 68 / 104 ms |
| Calibration error (0 is best) | 0.058 |
| Brier score (0 is best) | 0.286 |
| Share of decisions code can take at 5% error | 54.8% |

## Task families, weakest first

| Family | Needs | Accuracy | 95% interval | Acting at 5% error |
|---|---|---|---|---|
| real_filing_error_term | compute | 32.5% | 20.1% to 48.0% | 2.5% of answers can be acted on at probability 0.95 or more |
| drug_recall_severity | classify | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| filing_which_figure_is_wrong | compute | 42.5% | 28.5% to 57.8% | 12.5% of answers can be acted on at probability 0.90 or more |
| lei_checksum | compute | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| audit_material_weakness | classify | 45.0% | 30.7% to 60.2% | 5.0% of answers can be acted on at probability 0.89 or more |
| filing_totals_check | compute | 50.0% | 35.2% to 64.8% | 7.5% of answers can be acted on at probability 0.88 or more |
| sba_guarantee_within_cap | compute | 50.0% | 35.2% to 64.8% | 5.0% of answers can be acted on at probability 0.93 or more |
| money_fund_holding_category | classify | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| nonprofit_return_check | compute | 52.5% | 37.5% to 67.1% | 5.0% of answers can be acted on at probability 0.99 or more |
| mp_interest_category | classify | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| prevailing_wage_level | compute | 55.0% | 39.8% to 69.3% | 40.0% of answers can be acted on at probability 0.92 or more |
| real_nonprofit_return_error | compute | 55.0% | 39.8% to 69.3% | 50.0% of answers can be acted on at probability 0.98 or more |
| sba_loan_charged_off | forecast | 55.0% | 39.8% to 69.3% | 7.5% of answers can be acted on at probability 0.72 or more |
| bank_highest_capital_ratio | compute | 57.5% | 42.2% to 71.5% | 20.0% of answers can be acted on at probability 0.88 or more |
| mine_accident_class | classify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| country_income_group | classify | 60.0% | 44.6% to 73.7% | 62.5% of answers can be acted on at probability 0.73 or more |
| fcm_net_capital_check | compute | 60.0% | 44.6% to 73.7% | 50.0% of answers can be acted on at probability 0.98 or more |
| mine_injury_severity | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| proxy_vote_cast | forecast | 60.0% | 44.6% to 73.7% | 2.5% of answers can be acted on at probability 0.95 or more |
| sanctions_alias_match | match | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| company_sector_from_name | classify | 62.5% | 47.0% to 75.8% | 32.5% of answers can be acted on at probability 0.99 or more |
| cot_open_interest_check | compute | 62.5% | 47.0% to 75.8% | 30.0% of answers can be acted on at probability 0.82 or more |
| fund_fee_table_check | compute | 62.5% | 47.0% to 75.8% | 50.0% of answers can be acted on at probability 0.90 or more |
| fund_holding_asset_class | classify | 62.5% | 47.0% to 75.8% | 55.0% of answers can be acted on at probability 0.88 or more |
| device_recall_severity | classify | 65.0% | 49.5% to 77.9% | 10.0% of answers can be acted on at probability 0.80 or more |
| pension_plan_accounts_check | compute | 67.5% | 52.0% to 79.9% | 45.0% of answers can be acted on at probability 0.98 or more |
| research_award_directorate | classify | 70.0% | 54.6% to 81.9% | 52.5% of answers can be acted on at probability 0.91 or more |
| short_interest_percent_check | compute | 70.0% | 54.6% to 81.9% | 17.5% of answers can be acted on at probability 0.90 or more |
| xbrl_debit_or_credit | classify | 70.0% | 54.6% to 81.9% | 50.0% of answers can be acted on at probability 0.95 or more |
| yield_curve_inverted | compute | 70.0% | 54.6% to 81.9% | 67.5% of answers can be acted on at probability 0.70 or more |
| storm_event_type | classify | 72.5% | 57.2% to 83.9% | 67.5% of answers can be acted on at probability 0.97 or more |
| entity_other_name_match | match | 75.0% | 59.8% to 85.8% | 57.5% of answers can be acted on at probability 0.72 or more |
| line_item_statement | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| proxy_proposal_sponsor | classify | 75.0% | 59.8% to 85.8% | 57.5% of answers can be acted on at probability 0.59 or more |
| chain_proposal_outcome | forecast | 77.5% | 62.5% to 87.7% | 12.5% of answers can be acted on at probability 0.77 or more |
| grant_activity_category | classify | 77.5% | 62.5% to 87.7% | 52.5% of answers can be acted on at probability 0.94 or more |
| complaint_product | classify | 78.3% | 58.1% to 90.3% | no threshold reaches it |
| assessment_ratio_check | compute | 80.0% | 65.2% to 89.5% | 52.5% of answers can be acted on at probability 0.71 or more |
| bill_policy_area | classify | 80.0% | 65.2% to 89.5% | 70.0% of answers can be acted on at probability 0.87 or more |
| fed_document_type | classify | 80.0% | 65.2% to 89.5% | 25.0% of answers can be acted on at probability 0.96 or more |
| insider_transaction_code | classify | 80.0% | 65.2% to 89.5% | 65.0% of answers can be acted on at probability 0.64 or more |
| loan_within_conforming_limit | read | 80.0% | 65.2% to 89.5% | 75.0% of answers can be acted on at probability 0.74 or more |
| private_issuer_industry | classify | 80.0% | 65.2% to 89.5% | 62.5% of answers can be acted on at probability 0.90 or more |
| tariff_heading | match | 80.0% | 65.2% to 89.5% | 62.5% of answers can be acted on at probability 0.95 or more |
| charity_purpose | classify | 82.5% | 68.0% to 91.3% | 67.5% of answers can be acted on at probability 0.82 or more |
| disaster_damage_category | classify | 82.5% | 68.0% to 91.3% | 77.5% of answers can be acted on at probability 0.77 or more |
| form_d_amounts_check | compute | 82.5% | 68.0% to 91.3% | 82.5% of answers can be acted on at probability 0.74 or more |
| largest_change_in_series | compute | 82.5% | 68.0% to 91.3% | 75.0% of answers can be acted on at probability 0.81 or more |
| real_cfr_amendment_error | verify | 82.5% | 68.0% to 91.3% | 55.0% of answers can be acted on at probability 0.85 or more |
| retracted_paper_field | classify | 82.5% | 68.0% to 91.3% | 70.0% of answers can be acted on at probability 0.92 or more |
| roll_call_result | compute | 82.5% | 68.0% to 91.3% | 57.5% of answers can be acted on at probability 0.80 or more |
| small_business_award_agency | classify | 82.5% | 68.0% to 91.3% | 55.0% of answers can be acted on at probability 0.75 or more |
| vehicle_recall_component | classify | 82.5% | 68.0% to 91.3% | 77.5% of answers can be acted on at probability 0.96 or more |
| amendment_applied | verify | 85.0% | 70.9% to 92.9% | 60.0% of answers can be acted on at probability 0.72 or more |
| audit_finding_requirement | classify | 85.0% | 70.9% to 92.9% | 65.0% of answers can be acted on at probability 0.99 or more |
| bank_item_for_definition | match | 85.0% | 70.9% to 92.9% | 77.5% of answers can be acted on at probability 0.87 or more |
| bank_balance_sheet_check | compute | 87.5% | 73.9% to 94.5% | 52.5% of answers can be acted on at probability 0.96 or more |
| bank_fails_within_two_years | forecast | 87.5% | 73.9% to 94.5% | 77.5% of answers can be acted on at probability 0.62 or more |
| vehicle_complaint_component | classify | 87.5% | 73.9% to 94.5% | 67.5% of answers can be acted on at probability 0.95 or more |
| audit_questioned_costs | read | 90.0% | 76.9% to 96.0% | 87.5% of answers can be acted on at probability 0.82 or more |
| import_code_industry | classify | 90.0% | 76.9% to 96.0% | 62.5% of answers can be acted on at probability 0.97 or more |
| treasury_security_type | classify | 90.0% | 76.9% to 96.0% | 67.5% of answers can be acted on at probability 0.68 or more |
| xbrl_tag_for_definition | match | 90.0% | 76.9% to 96.0% | 87.5% of answers can be acted on at probability 0.57 or more |
| chain_proposal_type | classify | 92.5% | 80.1% to 97.4% | 65.0% of answers can be acted on at probability 0.96 or more |
| discount_window_record_check | compute | 92.5% | 80.1% to 97.4% | 80.0% of answers can be acted on at probability 0.69 or more |
| doj_case_topic | classify | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.78 or more |
| line_item_tag | match | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.65 or more |
| rule_action_type | classify | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.70 or more |
| auction_bid_to_cover | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.56 or more |
| bank_enforcement_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.50 or more |
| contract_goods_works_services | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.64 or more |
| fed_release_topic | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.62 or more |
| indicator_for_definition | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.53 or more |
| pension_funding_status | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.62 or more |
| regulation_heading_match | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.51 or more |
| storm_casualties_reported | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.54 or more |
| bdc_loan_marked_below_90 | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| chain_vote_tally | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.89 or more |
| claim_vs_doj_release | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.62 or more |
| claim_vs_fed_document | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.62 or more |
| claim_vs_fed_paper | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.68 or more |
| claim_vs_prospectus | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.64 or more |
| claim_vs_regulation | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.73 or more |
| claim_vs_sec_complaint | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.70 or more |
| cot_speculators_net_long | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.96 or more |
| disaster_federal_share | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| emissions_allowances_surrendered | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.89 or more |
| fails_to_deliver_value | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.64 or more |
| notice_issuing_agency | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.42 or more |
| occupation_for_duties | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.70 or more |
| prospectus_section | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.86 or more |
| real_balance_sheet_mismatch | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |

## Wrong answers given with the most confidence

- `vehicle_complaint_component-09957bc34a07`: answered **power_train** at 1.00, right answer **engine**. Label from: publisher field. Evidence: `{"component": "ENGINE"}`
- `mp_interest_category-f38306d06e83`: answered **land** at 1.00, right answer **misc**. Label from: publisher field. Evidence: `{"category": "Miscellaneous"}`
- `money_fund_holding_category-b1e9e478ac6c`: answered **other_municipal** at 1.00, right answer **vrdn**. Label from: publisher field. Evidence: `{"category": "Variable Rate Demand Note"}`
- `line_item_statement-e57c60c2bff3`: answered **BS** at 1.00, right answer **CF**. Label from: publisher field. Evidence: `{"tag": "IncreaseDecreaseInDeferredRevenue"}`
- `grant_activity_category-eaeaba8e3f20`: answered **law** at 1.00, right answer **science**. Label from: publisher field. Evidence: `{}`
- `mine_injury_severity-facd416614ca`: answered **2** at 1.00, right answer **3**. Label from: later record. Evidence: `{"days_lost": 1}`
- `mine_accident_class-4ef45507e0cd`: answered **machinery** at 1.00, right answer **handling**. Label from: publisher field. Evidence: `{}`
- `money_fund_holding_category-6c8156f06176`: answered **other_municipal** at 1.00, right answer **tender_option_bond**. Label from: publisher field. Evidence: `{"category": "Tender Option Bond"}`
- `mine_accident_class-b647aaae504a`: answered **roof_fall** at 1.00, right answer **machinery**. Label from: publisher field. Evidence: `{}`
- `disaster_damage_category-fb4900b75d44`: answered **roads** at 1.00, right answer **parks**. Label from: publisher field. Evidence: `{}`
- `line_item_statement-54913ae0d022`: answered **BS** at 1.00, right answer **CF**. Label from: publisher field. Evidence: `{"tag": "DebtIssuanceCostsIncurredDuringNoncashOrPartialNoncashTransaction"}`
- `complaint_product-cdf2e9a0c123`: answered **personal_loan** at 1.00, right answer **student_loan**. Label from: publisher field. Evidence: `{"complaints_with_this_pair": 9}`
- `money_fund_holding_category-7e053a4b101f`: answered **other_municipal** at 1.00, right answer **tender_option_bond**. Label from: publisher field. Evidence: `{"category": "Tender Option Bond"}`
- `complaint_product-a0772bdd26cb`: answered **credit_card** at 1.00, right answer **prepaid_card**. Label from: publisher field. Evidence: `{"complaints_with_this_pair": 45}`
- `insider_transaction_code-3ca1066652ee`: answered **P** at 1.00, right answer **J**. Label from: publisher field. Evidence: `{"code": "J"}`
