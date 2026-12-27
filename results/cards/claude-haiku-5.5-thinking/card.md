# Report card: claude-haiku-5.5 (thinking)

3663 test items, 92 task families. Accuracy **89.4%** (95% interval 88.3% to 90.3%). A call that failed counts as wrong (0).

| Measure | Value |
|---|---|
| Cost per 1,000 decisions | $0.162 |
| Response time, median / 95th percentile | 1193 / 2886 ms |
| Calibration error (0 is best) | 0.025 |
| Brier score (0 is best) | 0.160 |
| Share of decisions code can take at 5% error | 84.8% |

## Task families, weakest first

| Family | Needs | Accuracy | 95% interval | Acting at 5% error |
|---|---|---|---|---|
| proxy_vote_cast | forecast | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| drug_recall_severity | classify | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| sba_loan_charged_off | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| sanctions_alias_match | match | 57.5% | 42.2% to 71.5% | 15.0% of answers can be acted on at probability 0.92 or more |
| real_filing_error_term | compute | 62.5% | 47.0% to 75.8% | 27.5% of answers can be acted on at probability 0.82 or more |
| company_sector_from_name | classify | 65.0% | 49.5% to 77.9% | 20.0% of answers can be acted on at probability 0.85 or more |
| fund_holding_asset_class | classify | 65.0% | 49.5% to 77.9% | 62.5% of answers can be acted on at probability 0.80 or more |
| mine_accident_class | classify | 65.0% | 49.5% to 77.9% | 7.5% of answers can be acted on at probability 0.96 or more |
| country_income_group | classify | 67.5% | 52.0% to 79.9% | 62.5% of answers can be acted on at probability 0.75 or more |
| mine_injury_severity | forecast | 67.5% | 52.0% to 79.9% | 20.0% of answers can be acted on at probability 0.82 or more |
| xbrl_debit_or_credit | classify | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| device_recall_severity | classify | 72.5% | 57.2% to 83.9% | 12.5% of answers can be acted on at probability 0.76 or more |
| money_fund_holding_category | classify | 72.5% | 57.2% to 83.9% | 5.0% of answers can be acted on at probability 0.95 or more |
| complaint_product | classify | 73.9% | 53.5% to 87.5% | 52.2% of answers can be acted on at probability 0.82 or more |
| audit_material_weakness | classify | 75.0% | 59.8% to 85.8% | 10.0% of answers can be acted on at probability 0.75 or more |
| entity_other_name_match | match | 75.0% | 59.8% to 85.8% | 22.5% of answers can be acted on at probability 0.92 or more |
| grant_activity_category | classify | 75.0% | 59.8% to 85.8% | 32.5% of answers can be acted on at probability 0.85 or more |
| chain_proposal_outcome | forecast | 77.5% | 62.5% to 87.7% | 5.0% of answers can be acted on at probability 0.90 or more |
| charity_purpose | classify | 77.5% | 62.5% to 87.7% | 65.0% of answers can be acted on at probability 0.72 or more |
| fed_document_type | classify | 77.5% | 62.5% to 87.7% | 25.0% of answers can be acted on at probability 0.93 or more |
| tariff_heading | match | 77.5% | 62.5% to 87.7% | 67.5% of answers can be acted on at probability 0.85 or more |
| insider_transaction_code | classify | 80.0% | 65.2% to 89.5% | 55.0% of answers can be acted on at probability 0.82 or more |
| research_award_directorate | classify | 80.0% | 65.2% to 89.5% | 55.0% of answers can be acted on at probability 0.82 or more |
| private_issuer_industry | classify | 82.5% | 68.0% to 91.3% | 60.0% of answers can be acted on at probability 0.72 or more |
| bill_policy_area | classify | 85.0% | 70.9% to 92.9% | 45.0% of answers can be acted on at probability 0.86 or more |
| line_item_statement | classify | 85.0% | 70.9% to 92.9% | 60.0% of answers can be acted on at probability 0.88 or more |
| retracted_paper_field | classify | 85.0% | 70.9% to 92.9% | 72.5% of answers can be acted on at probability 0.70 or more |
| xbrl_tag_for_definition | match | 85.0% | 70.9% to 92.9% | 50.0% of answers can be acted on at probability 0.88 or more |
| audit_finding_requirement | classify | 87.5% | 73.9% to 94.5% | 82.5% of answers can be acted on at probability 0.90 or more |
| bank_fails_within_two_years | forecast | 87.5% | 73.9% to 94.5% | 77.5% of answers can be acted on at probability 0.82 or more |
| bank_item_for_definition | match | 87.5% | 73.9% to 94.5% | 85.0% of answers can be acted on at probability 0.60 or more |
| chain_proposal_type | classify | 87.5% | 73.9% to 94.5% | 75.0% of answers can be acted on at probability 0.80 or more |
| disaster_damage_category | classify | 87.5% | 73.9% to 94.5% | 62.5% of answers can be acted on at probability 0.82 or more |
| mp_interest_category | classify | 87.5% | 73.9% to 94.5% | 55.0% of answers can be acted on at probability 0.75 or more |
| small_business_award_agency | classify | 87.5% | 73.9% to 94.5% | 80.0% of answers can be acted on at probability 0.70 or more |
| vehicle_complaint_component | classify | 87.5% | 73.9% to 94.5% | 72.5% of answers can be acted on at probability 0.80 or more |
| lei_checksum | compute | 90.0% | 76.9% to 96.0% | no threshold reaches it |
| audit_questioned_costs | read | 92.5% | 80.1% to 97.4% | 72.5% of answers can be acted on at probability 0.72 or more |
| doj_case_topic | classify | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.72 or more |
| line_item_tag | match | 92.5% | 80.1% to 97.4% | 82.5% of answers can be acted on at probability 0.72 or more |
| proxy_proposal_sponsor | classify | 92.5% | 80.1% to 97.4% | 75.0% of answers can be acted on at probability 0.90 or more |
| storm_event_type | classify | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.60 or more |
| vehicle_recall_component | classify | 92.5% | 80.1% to 97.4% | 85.0% of answers can be acted on at probability 0.55 or more |
| bank_enforcement_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| contract_goods_works_services | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| fed_release_topic | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.50 or more |
| real_cfr_amendment_error | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| rule_action_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| amendment_applied | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| fcm_net_capital_check | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| filing_which_figure_is_wrong | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.70 or more |
| import_code_industry | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.40 or more |
| regulation_heading_match | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| storm_casualties_reported | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| assessment_ratio_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| auction_bid_to_cover | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| bank_balance_sheet_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| bank_highest_capital_ratio | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| bdc_loan_marked_below_90 | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| chain_vote_tally | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| claim_vs_doj_release | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| claim_vs_fed_document | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| claim_vs_fed_paper | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.72 or more |
| claim_vs_prospectus | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.88 or more |
| claim_vs_regulation | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.86 or more |
| claim_vs_sec_complaint | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.72 or more |
| cot_open_interest_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| cot_speculators_net_long | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| disaster_federal_share | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| discount_window_record_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| emissions_allowances_surrendered | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.96 or more |
| fails_to_deliver_value | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| filing_totals_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.60 or more |
| form_d_amounts_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| fund_fee_table_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.86 or more |
| indicator_for_definition | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.60 or more |
| largest_change_in_series | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.60 or more |
| loan_within_conforming_limit | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.96 or more |
| nonprofit_return_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| notice_issuing_agency | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.88 or more |
| occupation_for_duties | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.92 or more |
| pension_funding_status | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| pension_plan_accounts_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| prevailing_wage_level | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| prospectus_section | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |
| real_balance_sheet_mismatch | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| real_nonprofit_return_error | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| roll_call_result | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| sba_guarantee_within_cap | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| short_interest_percent_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| treasury_security_type | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| yield_curve_inverted | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |

## Wrong answers given with the most confidence

- `bank_fails_within_two_years-81734b96c1cf`: answered **no** at 0.97, right answer **yes**. Label from: later record. Evidence: `{"failed_on": "2000-01-14", "bank": "HARTFORD-CARLISLE SB"}`
- `xbrl_debit_or_credit-f8928b1c0670`: answered **credit** at 0.97, right answer **debit**. Label from: publisher field. Evidence: `{"tag": "IncreaseDecreaseInNotesPayableRelatedPartiesCurrent"}`
- `lei_checksum-674b18f26fc7`: answered **yes** at 0.97, right answer **no**. Label from: arithmetic. Evidence: `{"published": "7245007ZTB4ASUJ9T076"}`
- `xbrl_debit_or_credit-9809ea3f7714`: answered **debit** at 0.97, right answer **credit**. Label from: publisher field. Evidence: `{"tag": "PaymentsToAcquireOtherProductiveAssets"}`
- `audit_finding_requirement-4fe5702be4d5`: answered **allowable_costs** at 0.97, right answer **reporting**. Label from: publisher field. Evidence: `{"code": "L"}`
- `lei_checksum-a59a18e0f778`: answered **no** at 0.95, right answer **yes**. Label from: arithmetic. Evidence: `{}`
- `disaster_damage_category-fb4900b75d44`: answered **roads** at 0.93, right answer **parks**. Label from: publisher field. Evidence: `{}`
- `lei_checksum-16430748c660`: answered **no** at 0.93, right answer **yes**. Label from: arithmetic. Evidence: `{}`
- `bank_enforcement_type-fb0930e3694a`: answered **formal_agreement** at 0.93, right answer **cease_and_desist**. Label from: publisher field. Evidence: `{"action": "MUFG Bank, Ltd. Primary NY Branch: C&D"}`
- `line_item_statement-e57c60c2bff3`: answered **BS** at 0.93, right answer **CF**. Label from: publisher field. Evidence: `{"tag": "IncreaseDecreaseInDeferredRevenue"}`
- `mine_accident_class-b647aaae504a`: answered **roof_fall** at 0.93, right answer **machinery**. Label from: publisher field. Evidence: `{}`
- `xbrl_tag_for_definition-33dfb51de99c`: answered **C** at 0.93, right answer **B**. Label from: publisher field. Evidence: `{"version": "us-gaap/2025", "label": "Energy Related Inventory, Propane Gas"}`
- `xbrl_debit_or_credit-c2810aa2c4a5`: answered **debit** at 0.93, right answer **credit**. Label from: publisher field. Evidence: `{"tag": "PaymentsToAcquireLoansHeldForInvestment"}`
- `money_fund_holding_category-5cbf0db0afab`: answered **vrdn** at 0.93, right answer **tender_option_bond**. Label from: publisher field. Evidence: `{"category": "Tender Option Bond"}`
- `insider_transaction_code-3ca1066652ee`: answered **P** at 0.93, right answer **J**. Label from: publisher field. Evidence: `{"code": "J"}`
