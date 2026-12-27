# Report card: jev-1.14.0

3663 test items, 92 task families. Accuracy **80.7%** (95% interval 79.4% to 82.0%). A call that failed counts as wrong (0).

| Measure | Value |
|---|---|
| Cost per 1,000 decisions | $0.022 |
| Response time, median / 95th percentile | 70 / 107 ms |
| Calibration error (0 is best) | 0.034 |
| Brier score (0 is best) | 0.262 |
| Share of decisions code can take at 5% error | 59.5% |

## Task families, weakest first

| Family | Needs | Accuracy | 95% interval | Acting at 5% error |
|---|---|---|---|---|
| real_filing_error_term | compute | 37.5% | 24.2% to 53.0% | 2.5% of answers can be acted on at probability 0.89 or more |
| drug_recall_severity | classify | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| lei_checksum | compute | 40.0% | 26.3% to 55.4% | 2.5% of answers can be acted on at probability 0.57 or more |
| audit_material_weakness | classify | 47.5% | 32.9% to 62.5% | 10.0% of answers can be acted on at probability 0.86 or more |
| sba_guarantee_within_cap | compute | 47.5% | 32.9% to 62.5% | 5.0% of answers can be acted on at probability 0.90 or more |
| filing_which_figure_is_wrong | compute | 52.5% | 37.5% to 67.1% | 5.0% of answers can be acted on at probability 0.94 or more |
| money_fund_holding_category | classify | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| prevailing_wage_level | compute | 55.0% | 39.8% to 69.3% | 40.0% of answers can be acted on at probability 0.84 or more |
| proxy_vote_cast | forecast | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 0.89 or more |
| sba_loan_charged_off | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| mine_accident_class | classify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| country_income_group | classify | 60.0% | 44.6% to 73.7% | 62.5% of answers can be acted on at probability 0.80 or more |
| filing_totals_check | compute | 60.0% | 44.6% to 73.7% | 12.5% of answers can be acted on at probability 0.85 or more |
| mine_injury_severity | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| mp_interest_category | classify | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| real_nonprofit_return_error | compute | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| sanctions_alias_match | match | 60.0% | 44.6% to 73.7% | 2.5% of answers can be acted on at probability 0.92 or more |
| company_sector_from_name | classify | 62.5% | 47.0% to 75.8% | 35.0% of answers can be acted on at probability 0.93 or more |
| fund_holding_asset_class | classify | 65.0% | 49.5% to 77.9% | 55.0% of answers can be acted on at probability 0.85 or more |
| cot_open_interest_check | compute | 67.5% | 52.0% to 79.9% | 17.5% of answers can be acted on at probability 0.84 or more |
| bank_highest_capital_ratio | compute | 70.0% | 54.6% to 81.9% | 55.0% of answers can be acted on at probability 0.56 or more |
| device_recall_severity | classify | 70.0% | 54.6% to 81.9% | 10.0% of answers can be acted on at probability 0.84 or more |
| nonprofit_return_check | compute | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| pension_plan_accounts_check | compute | 70.0% | 54.6% to 81.9% | 55.0% of answers can be acted on at probability 0.95 or more |
| xbrl_debit_or_credit | classify | 70.0% | 54.6% to 81.9% | 50.0% of answers can be acted on at probability 0.89 or more |
| yield_curve_inverted | compute | 70.0% | 54.6% to 81.9% | 60.0% of answers can be acted on at probability 0.70 or more |
| fcm_net_capital_check | compute | 72.5% | 57.2% to 83.9% | 52.5% of answers can be acted on at probability 0.95 or more |
| fed_document_type | classify | 72.5% | 57.2% to 83.9% | 20.0% of answers can be acted on at probability 0.97 or more |
| insider_transaction_code | classify | 72.5% | 57.2% to 83.9% | 52.5% of answers can be acted on at probability 0.83 or more |
| complaint_product | classify | 73.9% | 53.5% to 87.5% | 43.5% of answers can be acted on at probability 1.00 or more |
| line_item_statement | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| tariff_heading | match | 75.0% | 59.8% to 85.8% | 62.5% of answers can be acted on at probability 0.90 or more |
| chain_proposal_outcome | forecast | 77.5% | 62.5% to 87.7% | 55.0% of answers can be acted on at probability 0.58 or more |
| entity_other_name_match | match | 77.5% | 62.5% to 87.7% | 55.0% of answers can be acted on at probability 0.69 or more |
| grant_activity_category | classify | 77.5% | 62.5% to 87.7% | 60.0% of answers can be acted on at probability 0.82 or more |
| loan_within_conforming_limit | read | 77.5% | 62.5% to 87.7% | 60.0% of answers can be acted on at probability 0.83 or more |
| research_award_directorate | classify | 77.5% | 62.5% to 87.7% | 50.0% of answers can be acted on at probability 0.90 or more |
| roll_call_result | compute | 77.5% | 62.5% to 87.7% | 52.5% of answers can be acted on at probability 0.83 or more |
| short_interest_percent_check | compute | 77.5% | 62.5% to 87.7% | 2.5% of answers can be acted on at probability 0.99 or more |
| storm_event_type | classify | 77.5% | 62.5% to 87.7% | 70.0% of answers can be acted on at probability 0.92 or more |
| proxy_proposal_sponsor | classify | 80.0% | 65.2% to 89.5% | 50.0% of answers can be acted on at probability 0.59 or more |
| bank_balance_sheet_check | compute | 82.5% | 68.0% to 91.3% | 77.5% of answers can be acted on at probability 0.81 or more |
| charity_purpose | classify | 82.5% | 68.0% to 91.3% | 70.0% of answers can be acted on at probability 0.81 or more |
| private_issuer_industry | classify | 82.5% | 68.0% to 91.3% | 62.5% of answers can be acted on at probability 0.75 or more |
| retracted_paper_field | classify | 82.5% | 68.0% to 91.3% | 60.0% of answers can be acted on at probability 0.93 or more |
| small_business_award_agency | classify | 82.5% | 68.0% to 91.3% | 70.0% of answers can be acted on at probability 0.60 or more |
| vehicle_recall_component | classify | 82.5% | 68.0% to 91.3% | 82.5% of answers can be acted on at probability 0.93 or more |
| amendment_applied | verify | 85.0% | 70.9% to 92.9% | 65.0% of answers can be acted on at probability 0.68 or more |
| audit_finding_requirement | classify | 85.0% | 70.9% to 92.9% | 70.0% of answers can be acted on at probability 0.98 or more |
| bill_policy_area | classify | 85.0% | 70.9% to 92.9% | 75.0% of answers can be acted on at probability 0.75 or more |
| disaster_damage_category | classify | 85.0% | 70.9% to 92.9% | 75.0% of answers can be acted on at probability 0.83 or more |
| vehicle_complaint_component | classify | 85.0% | 70.9% to 92.9% | 85.0% of answers can be acted on at probability 0.81 or more |
| bank_item_for_definition | match | 87.5% | 73.9% to 94.5% | 77.5% of answers can be acted on at probability 0.89 or more |
| real_cfr_amendment_error | verify | 87.5% | 73.9% to 94.5% | 67.5% of answers can be acted on at probability 0.79 or more |
| treasury_security_type | classify | 87.5% | 73.9% to 94.5% | 82.5% of answers can be acted on at probability 0.68 or more |
| audit_questioned_costs | read | 90.0% | 76.9% to 96.0% | 80.0% of answers can be acted on at probability 0.84 or more |
| bank_fails_within_two_years | forecast | 90.0% | 76.9% to 96.0% | 80.0% of answers can be acted on at probability 0.61 or more |
| import_code_industry | classify | 90.0% | 76.9% to 96.0% | 70.0% of answers can be acted on at probability 0.94 or more |
| xbrl_tag_for_definition | match | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.65 or more |
| assessment_ratio_check | compute | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.58 or more |
| chain_proposal_type | classify | 92.5% | 80.1% to 97.4% | 60.0% of answers can be acted on at probability 0.95 or more |
| form_d_amounts_check | compute | 92.5% | 80.1% to 97.4% | 82.5% of answers can be acted on at probability 0.87 or more |
| fund_fee_table_check | compute | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.66 or more |
| largest_change_in_series | compute | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.66 or more |
| line_item_tag | match | 92.5% | 80.1% to 97.4% | 90.0% of answers can be acted on at probability 0.73 or more |
| auction_bid_to_cover | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| contract_goods_works_services | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.51 or more |
| doj_case_topic | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| rule_action_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.49 or more |
| bank_enforcement_type | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.58 or more |
| discount_window_record_check | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.56 or more |
| fed_release_topic | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.49 or more |
| notice_issuing_agency | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.37 or more |
| regulation_heading_match | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| bdc_loan_marked_below_90 | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.89 or more |
| chain_vote_tally | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.81 or more |
| claim_vs_doj_release | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.73 or more |
| claim_vs_fed_document | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.69 or more |
| claim_vs_fed_paper | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.86 or more |
| claim_vs_prospectus | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.66 or more |
| claim_vs_regulation | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.53 or more |
| claim_vs_sec_complaint | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.73 or more |
| cot_speculators_net_long | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| disaster_federal_share | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| emissions_allowances_surrendered | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.92 or more |
| fails_to_deliver_value | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.65 or more |
| indicator_for_definition | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.51 or more |
| occupation_for_duties | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.48 or more |
| pension_funding_status | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.64 or more |
| prospectus_section | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.77 or more |
| real_balance_sheet_mismatch | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.96 or more |
| storm_casualties_reported | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.55 or more |

## Wrong answers given with the most confidence

- `vehicle_complaint_component-09957bc34a07`: answered **power_train** at 1.00, right answer **engine**. Label from: publisher field. Evidence: `{"component": "ENGINE"}`
- `mp_interest_category-f38306d06e83`: answered **land** at 1.00, right answer **misc**. Label from: publisher field. Evidence: `{"category": "Miscellaneous"}`
- `money_fund_holding_category-b1e9e478ac6c`: answered **other_municipal** at 1.00, right answer **vrdn**. Label from: publisher field. Evidence: `{"category": "Variable Rate Demand Note"}`
- `line_item_statement-e57c60c2bff3`: answered **BS** at 1.00, right answer **CF**. Label from: publisher field. Evidence: `{"tag": "IncreaseDecreaseInDeferredRevenue"}`
- `mine_injury_severity-facd416614ca`: answered **2** at 1.00, right answer **3**. Label from: later record. Evidence: `{"days_lost": 1}`
- `mine_accident_class-4ef45507e0cd`: answered **machinery** at 1.00, right answer **handling**. Label from: publisher field. Evidence: `{}`
- `mine_accident_class-b647aaae504a`: answered **roof_fall** at 1.00, right answer **machinery**. Label from: publisher field. Evidence: `{}`
- `disaster_damage_category-fb4900b75d44`: answered **roads** at 1.00, right answer **parks**. Label from: publisher field. Evidence: `{}`
- `line_item_statement-54913ae0d022`: answered **BS** at 1.00, right answer **CF**. Label from: publisher field. Evidence: `{"tag": "DebtIssuanceCostsIncurredDuringNoncashOrPartialNoncashTransaction"}`
- `money_fund_holding_category-7e053a4b101f`: answered **other_municipal** at 1.00, right answer **tender_option_bond**. Label from: publisher field. Evidence: `{"category": "Tender Option Bond"}`
- `private_issuer_industry-57573a86d344`: answered **health** at 0.99, right answer **energy**. Label from: publisher field. Evidence: `{"industry": "Other Energy"}`
- `audit_finding_requirement-4fe5702be4d5`: answered **allowable_costs** at 0.99, right answer **reporting**. Label from: publisher field. Evidence: `{"code": "L"}`
- `mine_accident_class-778bda982175`: answered **machinery** at 0.99, right answer **hand_tools**. Label from: publisher field. Evidence: `{}`
- `complaint_product-cdf2e9a0c123`: answered **personal_loan** at 0.99, right answer **student_loan**. Label from: publisher field. Evidence: `{"complaints_with_this_pair": 9}`
- `fed_release_topic-75db47daf6dd`: answered **banking-regulation** at 0.99, right answer **other**. Label from: publisher field. Evidence: `{"doc_type": "press-release/other"}`
