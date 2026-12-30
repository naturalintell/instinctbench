# Report card: gpt-6-luna (no reasoning)

19783 test items, 495 task families. Accuracy **73.5%** (95% interval 72.9% to 74.1%). A call that failed counts as wrong (0).

| Measure | Value |
|---|---|
| Cost per 1,000 decisions | $0.044 |
| Response time, median / 95th percentile | 573 / 960 ms |
| Calibration error (0 is best) | 0.184 |
| Brier score (0 is best) | 0.457 |
| Share of decisions code can take at 5% error | 0.0% |

## Task families, weakest first

| Family | Needs | Accuracy | 95% interval | Acting at 5% error |
|---|---|---|---|---|
| access_request_outcome | forecast | 17.5% | 8.7% to 32.0% | no threshold reaches it |
| mine_penalty_after_contest | forecast | 17.5% | 8.7% to 32.0% | no threshold reaches it |
| guideline_range | compute | 20.0% | 10.5% to 34.8% | no threshold reaches it |
| work_guarantee_owed | compute | 20.0% | 10.5% to 34.8% | 2.5% of answers can be acted on at probability 1.00 or more |
| federal_withholding | compute | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| fuel_stock_out_length | forecast | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| transfer_stay_payment | compute | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| civil_case_duration | forecast | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| curriculum_aim_year | classify | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| issue_outcome | forecast | 25.0% | 14.2% to 40.2% | 2.5% of answers can be acted on at probability 0.99 or more |
| aid_return_on_withdrawal | compute | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| broadband_funding_outcome | forecast | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| issue_priority | classify | 27.5% | 16.1% to 42.8% | 5.0% of answers can be acted on at probability 0.83 or more |
| premium_rebate_owed | compute | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| real_filing_error_term | compute | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| renewable_project_decision | forecast | 27.5% | 16.1% to 42.8% | 2.5% of answers can be acted on at probability 0.78 or more |
| retention_period | classify | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| device_cleared_within_90_days | forecast | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| driver_hours_limit | compute | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| la_inspection_result | forecast | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| readmission_penalty_next_year | forecast | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| carrier_maintenance_measure | compute | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| depreciation_deduction | compute | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| hospital_discharge_destination | forecast | 32.5% | 20.1% to 48.0% | 2.5% of answers can be acted on at probability 0.78 or more |
| eu_corrigendum_reading | verify | 35.0% | 22.1% to 50.5% | no threshold reaches it |
| meeting_local_time | compute | 35.0% | 22.1% to 50.5% | no threshold reaches it |
| real_recall_device_identifier | compute | 35.0% | 22.1% to 50.5% | no threshold reaches it |
| ambulance_call_outcome | forecast | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| auction_bid_to_cover | compute | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| electricity_bill_amount | compute | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| kitchen_reinspection_grade | forecast | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| promotion_pay_rate | compute | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| citation_reduced_on_appeal | forecast | 40.0% | 26.3% to 55.4% | 2.5% of answers can be acted on at probability 0.96 or more |
| civil_case_ending | forecast | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| generator_technology | classify | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| insurance_complaint_moved_insurer | forecast | 40.0% | 26.3% to 55.4% | 2.5% of answers can be acted on at probability 0.98 or more |
| mine_penalty_amount | compute | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| order_line_later_credited | forecast | 40.0% | 26.3% to 55.4% | 2.5% of answers can be acted on at probability 0.98 or more |
| per_diem_total | compute | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| planned_retirement_kept | forecast | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| snap_benefit_amount | compute | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| commit_introduced_bug | forecast | 42.5% | 28.5% to 57.8% | 7.5% of answers can be acted on at probability 0.83 or more |
| dam_hazard_class | classify | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| household_premium | compute | 42.5% | 28.5% to 57.8% | 2.5% of answers can be acted on at probability 1.00 or more |
| income_tax_on_wages | compute | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| irish_planning_appeal | forecast | 42.5% | 28.5% to 57.8% | 2.5% of answers can be acted on at probability 0.78 or more |
| orphan_designation_dropped | forecast | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| trademark_maintenance_window | compute | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| change_inside_window | compute | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| lei_checksum | compute | 45.0% | 30.7% to 60.2% | 2.5% of answers can be acted on at probability 1.00 or more |
| protein_structure_class | classify | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| cattle_average_price_check | compute | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| comp_weekly_benefit | compute | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| coursework_reaches_pass | compute | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| learner_course_result | forecast | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| nyc_housing_violation_class | classify | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| petition_support | forecast | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| retailer_gone_in_three_years | forecast | 47.5% | 32.9% to 62.5% | 7.5% of answers can be acted on at probability 0.85 or more |
| return_request_decision | compute | 47.5% | 32.9% to 62.5% | 2.5% of answers can be acted on at probability 1.00 or more |
| rule_on_schedule | forecast | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| sentence_vs_guideline_range | forecast | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| vacancy_cancelled | forecast | 47.5% | 32.9% to 62.5% | 12.5% of answers can be acted on at probability 0.74 or more |
| aircraft_defect_comes_back | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| appeal_deadline | compute | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| aviation_accident_event | classify | 50.0% | 35.2% to 64.8% | 32.5% of answers can be acted on at probability 0.98 or more |
| care_grade_next_inspection | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| chain_proposal_outcome | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| civil_judgment_winner | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| cleared_device_later_recalled | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| cron_next_run | compute | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| drug_recall_severity | classify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| engine_audit_decision | compute | 50.0% | 35.2% to 64.8% | 2.5% of answers can be acted on at probability 1.00 or more |
| factory_output_next_month | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| fix_belongs_on_stable | classify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| flight_times_wrong_entry | verify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| invoice_line_check | compute | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| nyc_construction_violation_class | classify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| real_retail_barcode_check_digit | compute | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| rule_significance | classify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| support_request_closed | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| vendor_severity_rating | classify | 50.0% | 35.2% to 64.8% | 2.5% of answers can be acted on at probability 0.97 or more |
| call_time_allowed | compute | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| import_duty_due | compute | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| irish_planning_refused | forecast | 52.5% | 37.5% to 67.1% | 2.5% of answers can be acted on at probability 0.97 or more |
| migration_before_or_after_deploy | classify | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| mixture_skin_hazard | compute | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| paediatric_study_waived | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| pesticide_signal_word | classify | 52.5% | 37.5% to 67.1% | 2.5% of answers can be acted on at probability 0.99 or more |
| real_college_figure_corrected | verify | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| retail_barcode_check_digit | compute | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| spill_case_open_after_year | forecast | 52.5% | 37.5% to 67.1% | 7.5% of answers can be acted on at probability 0.84 or more |
| uk_product_risk_level | classify | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| unhealthy_air_next_day | forecast | 52.5% | 37.5% to 67.1% | 7.5% of answers can be acted on at probability 0.95 or more |
| audit_material_weakness | classify | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| complaint_leads_to_notice | forecast | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 0.97 or more |
| copyright_renewed | forecast | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 0.99 or more |
| cvss_score_matches_vector | compute | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| device_risk_class | classify | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| fridge_energy_limit_check | compute | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| invoice_paid_late | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| nursing_hours_standard | compute | 55.0% | 39.8% to 69.3% | 7.5% of answers can be acted on at probability 1.00 or more |
| pay_gap_report_late | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| petition_accepted | classify | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| qualification_subject_area | classify | 55.0% | 39.8% to 69.3% | 12.5% of answers can be acted on at probability 0.99 or more |
| real_corrected_wording | verify | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| route_origin_validity | compute | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 1.00 or more |
| sba_loan_charged_off | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| spreadsheet_formula_result | compute | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| sql_query_result | compute | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| card_merchant_category | classify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| control_chart_signal | compute | 57.5% | 42.2% to 71.5% | 2.5% of answers can be acted on at probability 1.00 or more |
| denied_claim_overturned | forecast | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| employment_claim_type | classify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| england_next_inspection_grade | forecast | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| flaw_attack_automatable | classify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| kitchen_score_check | compute | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| money_fund_holding_category | classify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| outbreak_cause | forecast | 57.5% | 42.2% to 71.5% | 5.0% of answers can be acted on at probability 0.98 or more |
| p_value_for_statistic | compute | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| payroll_tax_check | compute | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| phone_number_type | classify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| proxy_vote_cast | forecast | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| pupil_mistake | compute | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| real_ad_running_total | verify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| residue_presumptive_violation | classify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| story_filed_under_topic | classify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| yield_curve_inverted | compute | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| access_request_institution | classify | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| cheapest_shop_for_quantity | compute | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| citation_class | classify | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| commit_that_caused_bug | match | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| faulty_file | match | 60.0% | 44.6% to 73.7% | 17.5% of answers can be acted on at probability 0.99 or more |
| federal_purchase_category | classify | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| flaw_exploited_later | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| flood_building_payment | compute | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| food_recall_severity | classify | 60.0% | 44.6% to 73.7% | 7.5% of answers can be acted on at probability 0.99 or more |
| fresh_item_runs_out_tomorrow | forecast | 60.0% | 44.6% to 73.7% | 2.5% of answers can be acted on at probability 0.86 or more |
| function_was_altered | verify | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| log_level | classify | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| mine_injury_severity | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| pack_total_active_ingredient | compute | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| prevailing_wage_level | compute | 60.0% | 44.6% to 73.7% | 20.0% of answers can be acted on at probability 1.00 or more |
| record_disposal_due | compute | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| rule_dropped | forecast | 60.0% | 44.6% to 73.7% | 10.0% of answers can be acted on at probability 0.99 or more |
| sale_still_on_next_month | forecast | 60.0% | 44.6% to 73.7% | 2.5% of answers can be acted on at probability 0.78 or more |
| type_a_program_count | compute | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| vendor_fix_shipped | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| veterans_appeal_granted | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| company_sector_from_name | classify | 62.5% | 47.0% to 75.8% | 5.0% of answers can be acted on at probability 0.98 or more |
| country_income_group | classify | 62.5% | 47.0% to 75.8% | 57.5% of answers can be acted on at probability 0.88 or more |
| house_sale_price_band | forecast | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| licences_fit_together | classify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| medicare_claim_improper | forecast | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| mine_accident_class | classify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| mp_interest_category | classify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| real_barcode_error | compute | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| sanctions_alias_match | match | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| snap_budget_correct | verify | 62.5% | 47.0% to 75.8% | 7.5% of answers can be acted on at probability 1.00 or more |
| split_purchase | compute | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| truck_out_of_service | classify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| audit_finding_repeats | forecast | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| complaint_raises_standard | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| course_funding_type | classify | 65.0% | 49.5% to 77.9% | 12.5% of answers can be acted on at probability 0.99 or more |
| crash_worst_injury | forecast | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| device_recall_severity | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| drug_protection_in_force | compute | 65.0% | 49.5% to 77.9% | 5.0% of answers can be acted on at probability 1.00 or more |
| flaw_severity | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| flood_claim_paid | forecast | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| opinion_role | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| outbreak_over_two_weeks | forecast | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| planned_generator_outcome | forecast | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| real_benefit_payment_error | compute | 65.0% | 49.5% to 77.9% | 5.0% of answers can be acted on at probability 1.00 or more |
| real_pay_gap_contradiction | verify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| recall_refund_or_fix | forecast | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| short_interest_percent_check | compute | 65.0% | 49.5% to 77.9% | 2.5% of answers can be acted on at probability 1.00 or more |
| was_price_allowed | compute | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| water_limit_exceeded_again | forecast | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| audit_finding_category | classify | 67.5% | 52.0% to 79.9% | 2.5% of answers can be acted on at probability 0.98 or more |
| commit_change_type | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| commit_later_reverted | forecast | 67.5% | 52.0% to 79.9% | 5.0% of answers can be acted on at probability 0.80 or more |
| complaint_program | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| correction_by_publisher | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| customs_entry_missing_fact | read | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| exception_to_raise | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| fund_holding_asset_class | classify | 67.5% | 52.0% to 79.9% | 62.5% of answers can be acted on at probability 0.89 or more |
| mot_fails_next_year | forecast | 67.5% | 52.0% to 79.9% | 5.0% of answers can be acted on at probability 0.69 or more |
| next_hop_for_address | compute | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| organic_residue_limit | compute | 67.5% | 52.0% to 79.9% | 5.0% of answers can be acted on at probability 1.00 or more |
| pesticide_product_type | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| school_admissions_decision | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| sf_permit_expires | forecast | 67.5% | 52.0% to 79.9% | 5.0% of answers can be acted on at probability 0.90 or more |
| spec_division | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| xbrl_debit_or_credit | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| complaint_product | classify | 69.6% | 49.1% to 84.4% | 52.2% of answers can be acted on at probability 0.99 or more |
| audit_finding_part | classify | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| caller_number_reported_again | forecast | 70.0% | 54.6% to 81.9% | 7.5% of answers can be acted on at probability 0.80 or more |
| citizen_request_type | classify | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| fed_document_type | classify | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| filing_which_figure_is_wrong | compute | 70.0% | 54.6% to 81.9% | 7.5% of answers can be acted on at probability 1.00 or more |
| flaky_test_or_not | classify | 70.0% | 54.6% to 81.9% | 17.5% of answers can be acted on at probability 0.99 or more |
| funding_request_adds_up | verify | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| greenhouse_reporting_first_exit | compute | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| licence_category | classify | 70.0% | 54.6% to 81.9% | 42.5% of answers can be acted on at probability 0.99 or more |
| museum_object_class | classify | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| payment_application | compute | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| pull_request_merged | forecast | 70.0% | 54.6% to 81.9% | 2.5% of answers can be acted on at probability 0.99 or more |
| violation_severity_class | classify | 70.0% | 54.6% to 81.9% | 7.5% of answers can be acted on at probability 0.91 or more |
| which_version_is_fixed | verify | 70.0% | 54.6% to 81.9% | 2.5% of answers can be acted on at probability 1.00 or more |
| brand_reported_again | forecast | 72.5% | 57.2% to 83.9% | 12.5% of answers can be acted on at probability 0.82 or more |
| broadcast_complaint_upheld | forecast | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| capital_or_operating | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| cot_open_interest_check | compute | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| device_incident_outcome | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| entity_other_name_match | match | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| incident_report_on_time | compute | 72.5% | 57.2% to 83.9% | 37.5% of answers can be acted on at probability 1.00 or more |
| job_training_level | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| kitchen_next_inspection | forecast | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| log_line_source | match | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| member_cost_share | compute | 72.5% | 57.2% to 83.9% | 2.5% of answers can be acted on at probability 1.00 or more |
| mot_worst_defect | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| preprint_subject | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| principal_diagnosis_edit | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| private_issuer_industry | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| real_bug_still_in_code | verify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| real_percent_error | compute | 72.5% | 57.2% to 83.9% | 2.5% of answers can be acted on at probability 1.00 or more |
| rental_building_audit_tier | compute | 72.5% | 57.2% to 83.9% | 2.5% of answers can be acted on at probability 1.00 or more |
| bill_policy_area | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| calgary_discretionary_use | classify | 75.0% | 59.8% to 85.8% | 5.0% of answers can be acted on at probability 0.99 or more |
| device_review_panel | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| document_kind | classify | 75.0% | 59.8% to 85.8% | 2.5% of answers can be acted on at probability 1.00 or more |
| essential_skill | match | 75.0% | 59.8% to 85.8% | 12.5% of answers can be acted on at probability 0.99 or more |
| federal_job_grade | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| filing_totals_check | compute | 75.0% | 59.8% to 85.8% | 25.0% of answers can be acted on at probability 1.00 or more |
| flaw_access_needed | classify | 75.0% | 59.8% to 85.8% | 70.0% of answers can be acted on at probability 0.84 or more |
| france_recall_category | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| grant_activity_category | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| occupation_for_job_description | match | 75.0% | 59.8% to 85.8% | 55.0% of answers can be acted on at probability 0.91 or more |
| payment_account_code | match | 75.0% | 59.8% to 85.8% | 52.5% of answers can be acted on at probability 0.87 or more |
| product_recalled_from_buyers | forecast | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| real_specimen_coordinate_error | verify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| research_award_directorate | classify | 75.0% | 59.8% to 85.8% | 40.0% of answers can be acted on at probability 0.99 or more |
| tariff_heading | match | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| workflow_starts | compute | 75.0% | 59.8% to 85.8% | 10.0% of answers can be acted on at probability 1.00 or more |
| aircraft_defect_system | classify | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| charity_purpose | classify | 77.5% | 62.5% to 87.7% | 70.0% of answers can be acted on at probability 0.96 or more |
| cited_authority | match | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| college_closes_within_three_years | forecast | 77.5% | 62.5% to 87.7% | 52.5% of answers can be acted on at probability 0.80 or more |
| curriculum_aim_builds_on | match | 77.5% | 62.5% to 87.7% | 17.5% of answers can be acted on at probability 0.99 or more |
| energy_report_adds_up | compute | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| file_survives_commands | compute | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| flight_arrives_late | forecast | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| fuel_runs_out_next_week | forecast | 77.5% | 62.5% to 87.7% | 32.5% of answers can be acted on at probability 0.74 or more |
| line_item_statement | classify | 77.5% | 62.5% to 87.7% | 52.5% of answers can be acted on at probability 0.94 or more |
| network_equipment_type | classify | 77.5% | 62.5% to 87.7% | 80.0% of answers can be acted on at probability 0.94 or more |
| paper_later_retracted | forecast | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| pension_funding_status | compute | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| procedure_code_from_table | read | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| referee_verdict | classify | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| support_case_type | classify | 77.5% | 62.5% to 87.7% | 5.0% of answers can be acted on at probability 1.00 or more |
| tariff_ruling_chapter | classify | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| us_school_closes_next_year | forecast | 77.5% | 62.5% to 87.7% | 7.5% of answers can be acted on at probability 0.94 or more |
| assessment_ratio_check | compute | 80.0% | 65.2% to 89.5% | 17.5% of answers can be acted on at probability 1.00 or more |
| bank_highest_capital_ratio | compute | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| bank_item_for_definition | match | 80.0% | 65.2% to 89.5% | 67.5% of answers can be acted on at probability 0.99 or more |
| journal_entry_account | match | 80.0% | 65.2% to 89.5% | 52.5% of answers can be acted on at probability 0.97 or more |
| kitchen_closed_by_inspector | classify | 80.0% | 65.2% to 89.5% | 70.0% of answers can be acted on at probability 0.93 or more |
| merge_company_records | match | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| rail_accident_cause | classify | 80.0% | 65.2% to 89.5% | 55.0% of answers can be acted on at probability 0.99 or more |
| real_qualification_credit_mismatch | compute | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| real_type_a_threshold | verify | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| study_type | classify | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| trademark_disclaimer | classify | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| air_quality_category | compute | 82.5% | 68.0% to 91.3% | 2.5% of answers can be acted on at probability 1.00 or more |
| alternate_airport_needed | compute | 82.5% | 68.0% to 91.3% | 5.0% of answers can be acted on at probability 1.00 or more |
| amendment_applied | verify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| arrival_weather_turns_low | forecast | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| audit_finding_requirement | classify | 82.5% | 68.0% to 91.3% | 15.0% of answers can be acted on at probability 1.00 or more |
| change_is_on_branch | compute | 82.5% | 68.0% to 91.3% | 5.0% of answers can be acted on at probability 1.00 or more |
| diagnosis_payment_category | classify | 82.5% | 68.0% to 91.3% | 55.0% of answers can be acted on at probability 0.99 or more |
| diagnosis_severity_level | classify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| discharge_reportable_noncompliance | compute | 82.5% | 68.0% to 91.3% | 5.0% of answers can be acted on at probability 1.00 or more |
| enrolment_table_adds_up | verify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| firewall_lets_through | compute | 82.5% | 68.0% to 91.3% | 17.5% of answers can be acted on at probability 1.00 or more |
| injured_body_part | read | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| licence_of_notice | match | 82.5% | 68.0% to 91.3% | 82.5% of answers can be acted on at probability 0.96 or more |
| meeting_invite_check | verify | 82.5% | 68.0% to 91.3% | 17.5% of answers can be acted on at probability 1.00 or more |
| percent_total_missing | read | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| question_department | classify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| real_ballot_total_wrong | verify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| real_cfr_amendment_error | verify | 82.5% | 68.0% to 91.3% | 17.5% of answers can be acted on at probability 1.00 or more |
| sba_guarantee_within_cap | compute | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| small_business_award_agency | classify | 82.5% | 68.0% to 91.3% | 20.0% of answers can be acted on at probability 0.99 or more |
| spec_dual_units_check | compute | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| standard_for_title | match | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| support_next_step | compute | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| test_file_for_change | match | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| vehicle_complaint_component | classify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| advisory_is_duplicate | match | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| api_error_status | classify | 85.0% | 70.9% to 92.9% | 60.0% of answers can be acted on at probability 0.98 or more |
| bank_fails_within_two_years | forecast | 85.0% | 70.9% to 92.9% | 25.0% of answers can be acted on at probability 0.98 or more |
| bridge_falls_to_poor | forecast | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| bridge_summary_checks | compute | 85.0% | 70.9% to 92.9% | 85.0% of answers can be acted on at probability 0.99 or more |
| conclusion_agrees | verify | 85.0% | 70.9% to 92.9% | 57.5% of answers can be acted on at probability 0.99 or more |
| dangerous_goods_segregation | verify | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| disaster_damage_category | classify | 85.0% | 70.9% to 92.9% | 65.0% of answers can be acted on at probability 0.94 or more |
| federal_job_series | classify | 85.0% | 70.9% to 92.9% | 50.0% of answers can be acted on at probability 0.96 or more |
| flood_alert_escalates | forecast | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| flood_claim_dates_conflict | compute | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| fund_fee_table_check | compute | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| industry_for_job_description | classify | 85.0% | 70.9% to 92.9% | 70.0% of answers can be acted on at probability 0.92 or more |
| insider_transaction_code | classify | 85.0% | 70.9% to 92.9% | 57.5% of answers can be acted on at probability 0.96 or more |
| issue_team | classify | 85.0% | 70.9% to 92.9% | 62.5% of answers can be acted on at probability 0.90 or more |
| kitchen_inspection_item | classify | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| largest_change_in_series | compute | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| nih_institute | classify | 85.0% | 70.9% to 92.9% | 55.0% of answers can be acted on at probability 0.88 or more |
| nonprofit_return_check | compute | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| nserc_evaluation_group | classify | 85.0% | 70.9% to 92.9% | 30.0% of answers can be acted on at probability 0.95 or more |
| patent_ipc_class | classify | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| political_ad_report_on_time | compute | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| real_travel_claim_total | compute | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| retracted_paper_field | classify | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| same_product_listing | match | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| support_same_question | match | 85.0% | 70.9% to 92.9% | 72.5% of answers can be acted on at probability 0.98 or more |
| work_injury_nature | classify | 85.0% | 70.9% to 92.9% | 62.5% of answers can be acted on at probability 0.94 or more |
| breach_data_location | classify | 87.5% | 73.9% to 94.5% | 82.5% of answers can be acted on at probability 0.38 or more |
| device_recall_cause | classify | 87.5% | 73.9% to 94.5% | no threshold reaches it |
| diagnosis_age_conflict | classify | 87.5% | 73.9% to 94.5% | no threshold reaches it |
| fcm_net_capital_check | compute | 87.5% | 73.9% to 94.5% | no threshold reaches it |
| fed_release_topic | classify | 87.5% | 73.9% to 94.5% | 55.0% of answers can be acted on at probability 0.99 or more |
| food_product_industry_code | classify | 87.5% | 73.9% to 94.5% | 80.0% of answers can be acted on at probability 0.93 or more |
| grocery_shelf_category | classify | 87.5% | 73.9% to 94.5% | 67.5% of answers can be acted on at probability 0.99 or more |
| industry_of_product | classify | 87.5% | 73.9% to 94.5% | 65.0% of answers can be acted on at probability 0.96 or more |
| injury_event_code | classify | 87.5% | 73.9% to 94.5% | 67.5% of answers can be acted on at probability 0.98 or more |
| issue_component | match | 87.5% | 73.9% to 94.5% | 82.5% of answers can be acted on at probability 0.91 or more |
| issue_type | classify | 87.5% | 73.9% to 94.5% | 52.5% of answers can be acted on at probability 0.99 or more |
| main_mesh_heading | match | 87.5% | 73.9% to 94.5% | 72.5% of answers can be acted on at probability 0.86 or more |
| next_version_number | classify | 87.5% | 73.9% to 94.5% | 60.0% of answers can be acted on at probability 0.86 or more |
| pay_falls_below_minimum | compute | 87.5% | 73.9% to 94.5% | no threshold reaches it |
| pesticide_restricted_use | classify | 87.5% | 73.9% to 94.5% | 57.5% of answers can be acted on at probability 0.83 or more |
| readmission_measures_counted | compute | 87.5% | 73.9% to 94.5% | 2.5% of answers can be acted on at probability 1.00 or more |
| real_low_risk_claim | verify | 87.5% | 73.9% to 94.5% | no threshold reaches it |
| real_spec_unit_mismatch | compute | 87.5% | 73.9% to 94.5% | no threshold reaches it |
| sql_queries_agree | compute | 87.5% | 73.9% to 94.5% | no threshold reaches it |
| tariff_ruling_code | classify | 87.5% | 73.9% to 94.5% | 55.0% of answers can be acted on at probability 0.94 or more |
| uk_occupation_code | match | 87.5% | 73.9% to 94.5% | 32.5% of answers can be acted on at probability 0.93 or more |
| vehicle_recall_component | classify | 87.5% | 73.9% to 94.5% | 72.5% of answers can be acted on at probability 0.99 or more |
| works_tender_trade | classify | 87.5% | 73.9% to 94.5% | 87.5% of answers can be acted on at probability 0.97 or more |
| audit_finding_fix | match | 90.0% | 76.9% to 96.0% | 92.5% of answers can be acted on at probability 0.94 or more |
| breach_type | classify | 90.0% | 76.9% to 96.0% | 82.5% of answers can be acted on at probability 0.97 or more |
| canada_drug_schedule | classify | 90.0% | 76.9% to 96.0% | 87.5% of answers can be acted on at probability 0.96 or more |
| course_equivalent_at_other_college | match | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.86 or more |
| crash_form_check | verify | 90.0% | 76.9% to 96.0% | no threshold reaches it |
| defense_for_technique | match | 90.0% | 76.9% to 96.0% | 77.5% of answers can be acted on at probability 0.97 or more |
| denied_claim_treatment_type | classify | 90.0% | 76.9% to 96.0% | no threshold reaches it |
| detection_rule_technique | classify | 90.0% | 76.9% to 96.0% | 57.5% of answers can be acted on at probability 0.99 or more |
| device_type_for_clearance | match | 90.0% | 76.9% to 96.0% | no threshold reaches it |
| doj_case_topic | classify | 90.0% | 76.9% to 96.0% | 90.0% of answers can be acted on at probability 0.98 or more |
| exempt_return_form | classify | 90.0% | 76.9% to 96.0% | no threshold reaches it |
| line_item_tag | match | 90.0% | 76.9% to 96.0% | 72.5% of answers can be acted on at probability 0.89 or more |
| new_drug_application_type | classify | 90.0% | 76.9% to 96.0% | no threshold reaches it |
| pension_plan_accounts_check | compute | 90.0% | 76.9% to 96.0% | no threshold reaches it |
| proxy_proposal_sponsor | classify | 90.0% | 76.9% to 96.0% | 80.0% of answers can be acted on at probability 0.78 or more |
| retraction_reason | classify | 90.0% | 76.9% to 96.0% | 72.5% of answers can be acted on at probability 0.99 or more |
| trademark_class | classify | 90.0% | 76.9% to 96.0% | 2.5% of answers can be acted on at probability 1.00 or more |
| union_election_tally | compute | 90.0% | 76.9% to 96.0% | 2.5% of answers can be acted on at probability 1.00 or more |
| apprenticeship_for_duties | match | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.83 or more |
| attack_technique_of_act | classify | 92.5% | 80.1% to 97.4% | 85.0% of answers can be acted on at probability 0.93 or more |
| audit_finding_recommendation | match | 92.5% | 80.1% to 97.4% | 72.5% of answers can be acted on at probability 0.98 or more |
| audit_questioned_costs | read | 92.5% | 80.1% to 97.4% | 80.0% of answers can be acted on at probability 0.94 or more |
| bank_enforcement_type | classify | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.99 or more |
| bdc_loan_marked_below_90 | compute | 92.5% | 80.1% to 97.4% | 55.0% of answers can be acted on at probability 1.00 or more |
| billing_code_description | match | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.98 or more |
| chain_proposal_type | classify | 92.5% | 80.1% to 97.4% | 67.5% of answers can be acted on at probability 0.99 or more |
| contract_clause_heading | match | 92.5% | 80.1% to 97.4% | 90.0% of answers can be acted on at probability 0.96 or more |
| control_behind_test | match | 92.5% | 80.1% to 97.4% | 90.0% of answers can be acted on at probability 0.98 or more |
| drug_label_section | classify | 92.5% | 80.1% to 97.4% | no threshold reaches it |
| flaw_weakness_type | classify | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.82 or more |
| industry_code_match | match | 92.5% | 80.1% to 97.4% | 90.0% of answers can be acted on at probability 0.91 or more |
| la_permit_type | classify | 92.5% | 80.1% to 97.4% | 90.0% of answers can be acted on at probability 0.84 or more |
| patent_claim_reference | verify | 92.5% | 80.1% to 97.4% | no threshold reaches it |
| real_hospital_report_error | verify | 92.5% | 80.1% to 97.4% | 52.5% of answers can be acted on at probability 1.00 or more |
| real_impossible_caller_id | verify | 92.5% | 80.1% to 97.4% | no threshold reaches it |
| real_net_contents_mismatch | compute | 92.5% | 80.1% to 97.4% | 7.5% of answers can be acted on at probability 1.00 or more |
| real_typo_in_text | read | 92.5% | 80.1% to 97.4% | 10.0% of answers can be acted on at probability 1.00 or more |
| rule_code_title | classify | 92.5% | 80.1% to 97.4% | no threshold reaches it |
| ruling_subject | match | 92.5% | 80.1% to 97.4% | no threshold reaches it |
| same_flaw_in_vendor_notice | match | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.96 or more |
| standard_drug_name_match | match | 92.5% | 80.1% to 97.4% | no threshold reaches it |
| support_request_queue | classify | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.94 or more |
| task_from_another_job | verify | 92.5% | 80.1% to 97.4% | 90.0% of answers can be acted on at probability 0.97 or more |
| tests_catch_the_bug | compute | 92.5% | 80.1% to 97.4% | no threshold reaches it |
| translation_matches | verify | 92.5% | 80.1% to 97.4% | 10.0% of answers can be acted on at probability 1.00 or more |
| uk_tax_topic | classify | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.97 or more |
| unsafe_product_risk | classify | 92.5% | 80.1% to 97.4% | 77.5% of answers can be acted on at probability 0.99 or more |
| work_injury_cause | classify | 92.5% | 80.1% to 97.4% | 80.0% of answers can be acted on at probability 0.86 or more |
| xbrl_tag_for_definition | match | 92.5% | 80.1% to 97.4% | 55.0% of answers can be acted on at probability 0.99 or more |
| bank_balance_sheet_check | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| chain_vote_tally | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| contract_goods_works_services | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.75 or more |
| device_problem_code | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.67 or more |
| diagnosis_code_lookup | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.78 or more |
| diff_matches_message | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.96 or more |
| electronics_shelf | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| flood_building_rating_era | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.98 or more |
| function_description | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.87 or more |
| hazard_label_check | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.91 or more |
| installed_version_affected | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| patent_claim_parent | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.97 or more |
| program_output | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| questioned_cost_amount | read | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.97 or more |
| real_meeting_weekday | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| real_p_value_too_small | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| real_water_violation_value | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| rule_action_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.97 or more |
| spec_cited_standard_listed | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| storm_event_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.72 or more |
| support_request_moved | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.84 or more |
| team_that_must_review | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.98 or more |
| version_installed | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.98 or more |
| advisory_names_fixed_version | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.84 or more |
| appeal_reasoning_direction | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.56 or more |
| capacity_use_check | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| citation_statement_check | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| claim_vs_doj_release | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| claim_vs_fed_document | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.98 or more |
| claim_vs_fed_paper | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| claim_vs_prospectus | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| claim_vs_regulation | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| claim_vs_sec_complaint | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.98 or more |
| command_does_what_is_asked | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.98 or more |
| command_for_task | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.72 or more |
| contract_silent_change | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.94 or more |
| delivery_matches_order | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| duplicate_payment | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.98 or more |
| effect_size_from_scores | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.95 or more |
| grain_contract_spec | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.93 or more |
| immigration_petition_type | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.24 or more |
| import_code_industry | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.76 or more |
| listing_answers_question | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| news_code_for_definition | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.54 or more |
| organisation_name_match | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| plan_benefit_statement | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| po_invoice_mismatch | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.67 or more |
| policy_wording_meaning | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| program_code_for_description | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.76 or more |
| real_nonprofit_return_error | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 1.00 or more |
| roll_call_result | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| setting_passes_audit | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.84 or more |
| shipping_paper_matches_table | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| statement_in_news_story | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.96 or more |
| support_reply_match | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.78 or more |
| unsafe_product_category | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.85 or more |
| vehicle_movement_before_crash | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.78 or more |
| allergen_statement_names | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.83 or more |
| api_operation_for_task | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| aviation_probable_cause | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.92 or more |
| case_citation_check | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| claim_presented_date | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| claim_vs_medicines_alert | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| contract_entry_matches_notice | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| contract_term_date_or_unstated | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| cot_speculators_net_long | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| diagnosis_codes_together | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| disaster_federal_share | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| discharge_within_limit | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| discount_window_record_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| emissions_allowances_surrendered | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| fails_to_deliver_value | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| form_d_amounts_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| grain_lot_grade | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| indicator_for_definition | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| inventory_entry_matches_flaw | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| job_ad_answer_check | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| job_notice_matches_order | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| loan_within_conforming_limit | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| news_headline | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.82 or more |
| notice_issuing_agency | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| notice_open_to_whom | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| occupation_for_duties | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| plan_cost_lookup | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| prospectus_section | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| real_balance_sheet_mismatch | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| recall_covers_vehicle | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| recall_reached_state | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| recall_record_answer | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| recall_same_defect_two_countries | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.88 or more |
| recall_unit_check | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| recalled_lot_match | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| regulation_heading_match | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| release_that_has_the_change | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| storm_casualties_reported | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.57 or more |
| study_evidence_tier | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| system_past_support | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| treasury_security_type | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| typed_record_check | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |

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
