# Report card: jev-1.16.0

3663 test items, 92 task families. Accuracy **85.5%** (95% interval 84.3% to 86.6%). A call that failed counts as wrong (0).

| Measure | Value |
|---|---|
| Cost per 1,000 decisions | $0.011 |
| Response time, median / 95th percentile | 71 / 110 ms |
| Calibration error (0 is best) | 0.042 |
| Brier score (0 is best) | 0.200 |
| Share of decisions code can take at 5% error | 77.5% |

## Task families, weakest first

| Family | Needs | Accuracy | 95% interval | Acting at 5% error |
|---|---|---|---|---|
| real_filing_error_term | compute | 22.5% | 12.3% to 37.5% | 2.5% of answers can be acted on at probability 0.88 or more |
| drug_recall_severity | classify | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| audit_material_weakness | classify | 50.0% | 35.2% to 64.8% | 5.0% of answers can be acted on at probability 0.91 or more |
| money_fund_holding_category | classify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| proxy_vote_cast | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| sba_loan_charged_off | forecast | 55.0% | 39.8% to 69.3% | 7.5% of answers can be acted on at probability 0.79 or more |
| filing_which_figure_is_wrong | compute | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| company_sector_from_name | classify | 60.0% | 44.6% to 73.7% | 32.5% of answers can be acted on at probability 1.00 or more |
| lei_checksum | compute | 60.0% | 44.6% to 73.7% | 2.5% of answers can be acted on at probability 0.84 or more |
| fund_holding_asset_class | classify | 62.5% | 47.0% to 75.8% | 62.5% of answers can be acted on at probability 0.76 or more |
| mine_accident_class | classify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| country_income_group | classify | 65.0% | 49.5% to 77.9% | 60.0% of answers can be acted on at probability 0.84 or more |
| device_recall_severity | classify | 65.0% | 49.5% to 77.9% | 7.5% of answers can be acted on at probability 0.98 or more |
| mine_injury_severity | forecast | 65.0% | 49.5% to 77.9% | 20.0% of answers can be acted on at probability 1.00 or more |
| sanctions_alias_match | match | 65.0% | 49.5% to 77.9% | 17.5% of answers can be acted on at probability 0.93 or more |
| xbrl_debit_or_credit | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| fed_document_type | classify | 67.5% | 52.0% to 79.9% | 17.5% of answers can be acted on at probability 0.98 or more |
| small_business_award_agency | classify | 70.0% | 54.6% to 81.9% | 52.5% of answers can be acted on at probability 0.83 or more |
| tariff_heading | match | 72.5% | 57.2% to 83.9% | 67.5% of answers can be acted on at probability 0.94 or more |
| complaint_product | classify | 73.9% | 53.5% to 87.5% | 60.9% of answers can be acted on at probability 0.99 or more |
| charity_purpose | classify | 75.0% | 59.8% to 85.8% | 57.5% of answers can be acted on at probability 0.98 or more |
| line_item_statement | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| private_issuer_industry | classify | 75.0% | 59.8% to 85.8% | 60.0% of answers can be acted on at probability 0.89 or more |
| yield_curve_inverted | compute | 77.5% | 62.5% to 87.7% | 65.0% of answers can be acted on at probability 0.68 or more |
| bill_policy_area | classify | 80.0% | 65.2% to 89.5% | 60.0% of answers can be acted on at probability 0.97 or more |
| research_award_directorate | classify | 80.0% | 65.2% to 89.5% | 65.0% of answers can be acted on at probability 0.87 or more |
| retracted_paper_field | classify | 80.0% | 65.2% to 89.5% | 60.0% of answers can be acted on at probability 0.96 or more |
| chain_proposal_outcome | forecast | 82.5% | 68.0% to 91.3% | 62.5% of answers can be acted on at probability 0.60 or more |
| grant_activity_category | classify | 82.5% | 68.0% to 91.3% | 57.5% of answers can be acted on at probability 0.89 or more |
| mp_interest_category | classify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| audit_finding_requirement | classify | 85.0% | 70.9% to 92.9% | 80.0% of answers can be acted on at probability 0.99 or more |
| bank_item_for_definition | match | 85.0% | 70.9% to 92.9% | 75.0% of answers can be acted on at probability 0.85 or more |
| chain_proposal_type | classify | 85.0% | 70.9% to 92.9% | 87.5% of answers can be acted on at probability 0.76 or more |
| disaster_damage_category | classify | 85.0% | 70.9% to 92.9% | 70.0% of answers can be acted on at probability 0.96 or more |
| insider_transaction_code | classify | 85.0% | 70.9% to 92.9% | 50.0% of answers can be acted on at probability 0.98 or more |
| vehicle_complaint_component | classify | 85.0% | 70.9% to 92.9% | 85.0% of answers can be acted on at probability 0.88 or more |
| audit_questioned_costs | read | 87.5% | 73.9% to 94.5% | 82.5% of answers can be acted on at probability 0.83 or more |
| cot_open_interest_check | compute | 87.5% | 73.9% to 94.5% | 72.5% of answers can be acted on at probability 0.89 or more |
| entity_other_name_match | match | 87.5% | 73.9% to 94.5% | 57.5% of answers can be acted on at probability 0.75 or more |
| import_code_industry | classify | 87.5% | 73.9% to 94.5% | 82.5% of answers can be acted on at probability 0.89 or more |
| vehicle_recall_component | classify | 87.5% | 73.9% to 94.5% | 87.5% of answers can be acted on at probability 0.80 or more |
| amendment_applied | verify | 90.0% | 76.9% to 96.0% | 72.5% of answers can be acted on at probability 0.92 or more |
| bank_fails_within_two_years | forecast | 90.0% | 76.9% to 96.0% | 67.5% of answers can be acted on at probability 0.74 or more |
| doj_case_topic | classify | 90.0% | 76.9% to 96.0% | 92.5% of answers can be acted on at probability 0.73 or more |
| prevailing_wage_level | compute | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.67 or more |
| proxy_proposal_sponsor | classify | 90.0% | 76.9% to 96.0% | 75.0% of answers can be acted on at probability 0.75 or more |
| storm_event_type | classify | 90.0% | 76.9% to 96.0% | 80.0% of answers can be acted on at probability 0.79 or more |
| fcm_net_capital_check | compute | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.91 or more |
| real_nonprofit_return_error | compute | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.87 or more |
| short_interest_percent_check | compute | 92.5% | 80.1% to 97.4% | 90.0% of answers can be acted on at probability 0.70 or more |
| treasury_security_type | classify | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.81 or more |
| xbrl_tag_for_definition | match | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.65 or more |
| contract_goods_works_services | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| filing_totals_check | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.61 or more |
| form_d_amounts_check | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.59 or more |
| line_item_tag | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.53 or more |
| nonprofit_return_check | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.54 or more |
| roll_call_result | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| rule_action_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.42 or more |
| bank_enforcement_type | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.59 or more |
| chain_vote_tally | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.66 or more |
| claim_vs_sec_complaint | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.59 or more |
| fed_release_topic | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.53 or more |
| fund_fee_table_check | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.81 or more |
| notice_issuing_agency | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.36 or more |
| prospectus_section | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.58 or more |
| real_cfr_amendment_error | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.65 or more |
| assessment_ratio_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.91 or more |
| auction_bid_to_cover | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| bank_balance_sheet_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.91 or more |
| bank_highest_capital_ratio | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| bdc_loan_marked_below_90 | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.96 or more |
| claim_vs_doj_release | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |
| claim_vs_fed_document | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.67 or more |
| claim_vs_fed_paper | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.72 or more |
| claim_vs_prospectus | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.70 or more |
| claim_vs_regulation | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.77 or more |
| cot_speculators_net_long | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| disaster_federal_share | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| discount_window_record_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.56 or more |
| emissions_allowances_surrendered | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.94 or more |
| fails_to_deliver_value | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| indicator_for_definition | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.87 or more |
| largest_change_in_series | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.88 or more |
| loan_within_conforming_limit | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| occupation_for_duties | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| pension_funding_status | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| pension_plan_accounts_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.51 or more |
| real_balance_sheet_mismatch | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| regulation_heading_match | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.62 or more |
| sba_guarantee_within_cap | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.92 or more |
| storm_casualties_reported | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.54 or more |

## Wrong answers given with the most confidence

- `mine_accident_class-619dc3e82cd5`: answered **handling** at 1.00, right answer **machinery**. Label from: publisher field. Evidence: `{}`
- `vehicle_complaint_component-09957bc34a07`: answered **power_train** at 1.00, right answer **engine**. Label from: publisher field. Evidence: `{"component": "ENGINE"}`
- `mp_interest_category-f38306d06e83`: answered **land** at 1.00, right answer **misc**. Label from: publisher field. Evidence: `{"category": "Miscellaneous"}`
- `money_fund_holding_category-b1e9e478ac6c`: answered **other_municipal** at 1.00, right answer **vrdn**. Label from: publisher field. Evidence: `{"category": "Variable Rate Demand Note"}`
- `line_item_statement-e57c60c2bff3`: answered **BS** at 1.00, right answer **CF**. Label from: publisher field. Evidence: `{"tag": "IncreaseDecreaseInDeferredRevenue"}`
- `disaster_damage_category-fb4900b75d44`: answered **roads** at 1.00, right answer **parks**. Label from: publisher field. Evidence: `{}`
- `audit_finding_requirement-4fe5702be4d5`: answered **allowable_costs** at 1.00, right answer **reporting**. Label from: publisher field. Evidence: `{"code": "L"}`
- `xbrl_debit_or_credit-f8928b1c0670`: answered **credit** at 1.00, right answer **debit**. Label from: publisher field. Evidence: `{"tag": "IncreaseDecreaseInNotesPayableRelatedPartiesCurrent"}`
- `line_item_statement-54913ae0d022`: answered **BS** at 1.00, right answer **CF**. Label from: publisher field. Evidence: `{"tag": "DebtIssuanceCostsIncurredDuringNoncashOrPartialNoncashTransaction"}`
- `insider_transaction_code-3ca1066652ee`: answered **P** at 1.00, right answer **J**. Label from: publisher field. Evidence: `{"code": "J"}`
- `xbrl_debit_or_credit-e18cec3a50fb`: answered **credit** at 0.99, right answer **debit**. Label from: publisher field. Evidence: `{"tag": "IncreaseDecreaseInInterestPayableNet"}`
- `nonprofit_return_check-39efc35f6b89`: answered **yes** at 0.99, right answer **no**. Label from: injected error. Evidence: `{"changed": "Total liabilities, end of year", "published": 1000.0, "shown": 100.0, "kind": "scale"}`
- `bank_enforcement_type-a55ecfd29c34`: answered **cease_and_desist** at 0.99, right answer **civil_money_penalty**. Label from: publisher field. Evidence: `{"action": "Lasalle Bank MidWest National Association: CMP"}`
- `money_fund_holding_category-5cbf0db0afab`: answered **vrdn** at 0.99, right answer **tender_option_bond**. Label from: publisher field. Evidence: `{"category": "Tender Option Bond"}`
- `company_sector_from_name-a1835274b8f1`: answered **manufacturing** at 0.99, right answer **trade**. Label from: publisher field. Evidence: `{"sic": "46760 - Wholesale of other intermediate products"}`
