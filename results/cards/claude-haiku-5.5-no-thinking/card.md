# Report card: claude-haiku-5.5 (no thinking)

19783 test items, 495 task families. Accuracy **70.1%** (95% interval 69.5% to 70.8%). A call that failed counts as wrong (0).

| Measure | Value |
|---|---|
| Cost per 1,000 decisions | $0.080 |
| Response time, median / 95th percentile | 592 / 1410 ms |
| Calibration error (0 is best) | 0.113 |
| Brier score (0 is best) | 0.456 |
| Share of decisions code can take at 5% error | 0.0% |

## Task families, weakest first

| Family | Needs | Accuracy | 95% interval | Acting at 5% error |
|---|---|---|---|---|
| mine_penalty_after_contest | forecast | 10.0% | 4.0% to 23.1% | no threshold reaches it |
| petition_support | forecast | 12.5% | 5.5% to 26.1% | no threshold reaches it |
| engine_audit_decision | compute | 15.0% | 7.1% to 29.1% | no threshold reaches it |
| transfer_stay_payment | compute | 15.0% | 7.1% to 29.1% | no threshold reaches it |
| appeal_deadline | compute | 17.5% | 8.7% to 32.0% | no threshold reaches it |
| flight_times_wrong_entry | verify | 17.5% | 8.7% to 32.0% | no threshold reaches it |
| aid_return_on_withdrawal | compute | 20.0% | 10.5% to 34.8% | 2.5% of answers can be acted on at probability 0.93 or more |
| real_filing_error_term | compute | 20.0% | 10.5% to 34.8% | no threshold reaches it |
| retention_period | classify | 20.0% | 10.5% to 34.8% | no threshold reaches it |
| electricity_bill_amount | compute | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| federal_withholding | compute | 22.5% | 12.3% to 37.5% | 2.5% of answers can be acted on at probability 0.95 or more |
| civil_case_duration | forecast | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| hospital_discharge_destination | forecast | 25.0% | 14.2% to 40.2% | 2.5% of answers can be acted on at probability 0.80 or more |
| mine_penalty_amount | compute | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| political_ad_report_on_time | compute | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| promotion_pay_rate | compute | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| work_guarantee_owed | compute | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| carrier_maintenance_measure | compute | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| depreciation_deduction | compute | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| fuel_stock_out_length | forecast | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| income_tax_on_wages | compute | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| la_inspection_result | forecast | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| mixture_skin_hazard | compute | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| comp_weekly_benefit | compute | 32.5% | 20.1% to 48.0% | 2.5% of answers can be acted on at probability 0.98 or more |
| driver_hours_limit | compute | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| issue_outcome | forecast | 32.5% | 20.1% to 48.0% | 2.5% of answers can be acted on at probability 0.85 or more |
| issue_priority | classify | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| pupil_mistake | compute | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| real_benefit_payment_error | compute | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| real_retail_barcode_check_digit | compute | 32.5% | 20.1% to 48.0% | 2.5% of answers can be acted on at probability 0.97 or more |
| trademark_maintenance_window | compute | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| cron_next_run | compute | 35.0% | 22.1% to 50.5% | no threshold reaches it |
| device_cleared_within_90_days | forecast | 35.0% | 22.1% to 50.5% | no threshold reaches it |
| generator_technology | classify | 35.0% | 22.1% to 50.5% | no threshold reaches it |
| planned_retirement_kept | forecast | 35.0% | 22.1% to 50.5% | 7.5% of answers can be acted on at probability 0.93 or more |
| readmission_penalty_next_year | forecast | 35.0% | 22.1% to 50.5% | no threshold reaches it |
| rule_on_schedule | forecast | 35.0% | 22.1% to 50.5% | no threshold reaches it |
| snap_benefit_amount | compute | 35.0% | 22.1% to 50.5% | no threshold reaches it |
| guideline_range | compute | 37.5% | 24.2% to 53.0% | 5.0% of answers can be acted on at probability 0.95 or more |
| kitchen_reinspection_grade | forecast | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| pay_falls_below_minimum | compute | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| rule_significance | classify | 37.5% | 24.2% to 53.0% | 2.5% of answers can be acted on at probability 0.90 or more |
| ambulance_call_outcome | forecast | 40.0% | 26.3% to 55.4% | 5.0% of answers can be acted on at probability 0.85 or more |
| customs_entry_missing_fact | read | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| fridge_energy_limit_check | compute | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| insurance_complaint_moved_insurer | forecast | 40.0% | 26.3% to 55.4% | 2.5% of answers can be acted on at probability 0.70 or more |
| irish_planning_appeal | forecast | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| member_cost_share | compute | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| order_line_later_credited | forecast | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| premium_rebate_owed | compute | 40.0% | 26.3% to 55.4% | 2.5% of answers can be acted on at probability 1.00 or more |
| type_a_program_count | compute | 40.0% | 26.3% to 55.4% | 2.5% of answers can be acted on at probability 0.90 or more |
| audit_material_weakness | classify | 42.5% | 28.5% to 57.8% | 2.5% of answers can be acted on at probability 0.85 or more |
| commit_introduced_bug | forecast | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| cvss_score_matches_vector | compute | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| factory_output_next_month | forecast | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| household_premium | compute | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| learner_course_result | forecast | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| nyc_construction_violation_class | classify | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| paediatric_study_waived | forecast | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| phone_number_type | classify | 42.5% | 28.5% to 57.8% | 5.0% of answers can be acted on at probability 0.97 or more |
| real_ad_running_total | verify | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| support_request_closed | forecast | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| access_request_institution | classify | 45.0% | 30.7% to 60.2% | 2.5% of answers can be acted on at probability 0.95 or more |
| card_merchant_category | classify | 45.0% | 30.7% to 60.2% | 2.5% of answers can be acted on at probability 0.97 or more |
| drug_recall_severity | classify | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| filing_which_figure_is_wrong | compute | 45.0% | 30.7% to 60.2% | 2.5% of answers can be acted on at probability 0.95 or more |
| flaw_severity | classify | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| meeting_local_time | compute | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| outbreak_over_two_weeks | forecast | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| pay_gap_report_late | forecast | 45.0% | 30.7% to 60.2% | 2.5% of answers can be acted on at probability 0.97 or more |
| pesticide_signal_word | classify | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| proxy_vote_cast | forecast | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| recall_refund_or_fix | forecast | 45.0% | 30.7% to 60.2% | 5.0% of answers can be acted on at probability 0.93 or more |
| retailer_gone_in_three_years | forecast | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| route_origin_validity | compute | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| spreadsheet_formula_result | compute | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| call_time_allowed | compute | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| dam_hazard_class | classify | 47.5% | 32.9% to 62.5% | 7.5% of answers can be acted on at probability 0.70 or more |
| fund_fee_table_check | compute | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| greenhouse_reporting_first_exit | compute | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| import_duty_due | compute | 47.5% | 32.9% to 62.5% | 30.0% of answers can be acted on at probability 0.93 or more |
| next_hop_for_address | compute | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| orphan_designation_dropped | forecast | 47.5% | 32.9% to 62.5% | 7.5% of answers can be acted on at probability 0.70 or more |
| residue_presumptive_violation | classify | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| retail_barcode_check_digit | compute | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| sentence_vs_guideline_range | forecast | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| sql_query_result | compute | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| vacancy_cancelled | forecast | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| aircraft_defect_comes_back | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| cheapest_shop_for_quantity | compute | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| civil_case_ending | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| england_next_inspection_grade | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| fix_belongs_on_stable | classify | 50.0% | 35.2% to 64.8% | 2.5% of answers can be acted on at probability 0.93 or more |
| qualification_subject_area | classify | 50.0% | 35.2% to 64.8% | 5.0% of answers can be acted on at probability 0.93 or more |
| real_college_figure_corrected | verify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| spill_case_open_after_year | forecast | 50.0% | 35.2% to 64.8% | 2.5% of answers can be acted on at probability 0.70 or more |
| vendor_severity_rating | classify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| access_request_outcome | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| civil_judgment_winner | forecast | 52.5% | 37.5% to 67.1% | 7.5% of answers can be acted on at probability 0.90 or more |
| cleared_device_later_recalled | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| cot_open_interest_check | compute | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| curriculum_aim_year | classify | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| dangerous_goods_segregation | verify | 52.5% | 37.5% to 67.1% | 7.5% of answers can be acted on at probability 0.93 or more |
| federal_job_grade | classify | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| irish_planning_refused | forecast | 52.5% | 37.5% to 67.1% | 7.5% of answers can be acted on at probability 0.80 or more |
| kitchen_score_check | compute | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| percent_total_missing | read | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| pull_request_merged | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| sba_loan_charged_off | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| short_interest_percent_check | compute | 52.5% | 37.5% to 67.1% | 2.5% of answers can be acted on at probability 0.99 or more |
| spec_dual_units_check | compute | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| amendment_applied | verify | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| aviation_accident_event | classify | 55.0% | 39.8% to 69.3% | 20.0% of answers can be acted on at probability 0.80 or more |
| care_grade_next_inspection | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| complaint_leads_to_notice | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| correction_by_publisher | classify | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 0.95 or more |
| coursework_reaches_pass | compute | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 1.00 or more |
| denied_claim_overturned | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| energy_report_adds_up | compute | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 0.95 or more |
| flood_claim_paid | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| invoice_paid_late | forecast | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 0.85 or more |
| nursing_hours_standard | compute | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| per_diem_total | compute | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 0.90 or more |
| petition_accepted | classify | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| real_pay_gap_contradiction | verify | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| split_purchase | compute | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| veterans_appeal_granted | forecast | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 0.95 or more |
| assessment_ratio_check | compute | 57.5% | 42.2% to 71.5% | 7.5% of answers can be acted on at probability 1.00 or more |
| audit_finding_repeats | forecast | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| cattle_average_price_check | compute | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| company_sector_from_name | classify | 57.5% | 42.2% to 71.5% | 15.0% of answers can be acted on at probability 0.90 or more |
| fails_to_deliver_value | compute | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| flaky_test_or_not | classify | 57.5% | 42.2% to 71.5% | 40.0% of answers can be acted on at probability 0.90 or more |
| flaw_attack_automatable | classify | 57.5% | 42.2% to 71.5% | 5.0% of answers can be acted on at probability 0.80 or more |
| house_sale_price_band | forecast | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| lei_checksum | compute | 57.5% | 42.2% to 71.5% | 2.5% of answers can be acted on at probability 0.95 or more |
| mot_worst_defect | classify | 57.5% | 42.2% to 71.5% | 2.5% of answers can be acted on at probability 0.85 or more |
| new_drug_application_type | classify | 57.5% | 42.2% to 71.5% | 35.0% of answers can be acted on at probability 0.85 or more |
| opinion_role | classify | 57.5% | 42.2% to 71.5% | 12.5% of answers can be acted on at probability 0.90 or more |
| prevailing_wage_level | compute | 57.5% | 42.2% to 71.5% | 12.5% of answers can be acted on at probability 0.98 or more |
| real_recall_device_identifier | compute | 57.5% | 42.2% to 71.5% | 5.0% of answers can be acted on at probability 0.95 or more |
| snap_budget_correct | verify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| uk_product_risk_level | classify | 57.5% | 42.2% to 71.5% | 5.0% of answers can be acted on at probability 0.80 or more |
| water_limit_exceeded_again | forecast | 57.5% | 42.2% to 71.5% | 7.5% of answers can be acted on at probability 0.90 or more |
| calgary_discretionary_use | classify | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| chain_proposal_outcome | forecast | 60.0% | 44.6% to 73.7% | 12.5% of answers can be acted on at probability 0.95 or more |
| change_inside_window | compute | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| citation_class | classify | 60.0% | 44.6% to 73.7% | 2.5% of answers can be acted on at probability 0.93 or more |
| commit_that_caused_bug | match | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| copyright_renewed | forecast | 60.0% | 44.6% to 73.7% | 2.5% of answers can be acted on at probability 0.85 or more |
| device_risk_class | classify | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| eu_corrigendum_reading | verify | 60.0% | 44.6% to 73.7% | 2.5% of answers can be acted on at probability 0.85 or more |
| federal_purchase_category | classify | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| function_was_altered | verify | 60.0% | 44.6% to 73.7% | 12.5% of answers can be acted on at probability 0.93 or more |
| organic_residue_limit | compute | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| outbreak_cause | forecast | 60.0% | 44.6% to 73.7% | 10.0% of answers can be acted on at probability 0.90 or more |
| payroll_tax_check | compute | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| protein_structure_class | classify | 60.0% | 44.6% to 73.7% | 5.0% of answers can be acted on at probability 0.95 or more |
| real_percent_error | compute | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| study_evidence_tier | compute | 60.0% | 44.6% to 73.7% | 7.5% of answers can be acted on at probability 0.95 or more |
| unhealthy_air_next_day | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| arrival_weather_turns_low | forecast | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| broadband_funding_outcome | forecast | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| citation_reduced_on_appeal | forecast | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| france_recall_category | classify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| log_level | classify | 62.5% | 47.0% to 75.8% | 12.5% of answers can be acted on at probability 0.85 or more |
| medicare_claim_improper | forecast | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| mine_accident_class | classify | 62.5% | 47.0% to 75.8% | 7.5% of answers can be acted on at probability 0.95 or more |
| mine_injury_severity | forecast | 62.5% | 47.0% to 75.8% | 15.0% of answers can be acted on at probability 0.85 or more |
| mot_fails_next_year | forecast | 62.5% | 47.0% to 75.8% | 5.0% of answers can be acted on at probability 0.80 or more |
| p_value_for_statistic | compute | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| readmission_measures_counted | compute | 62.5% | 47.0% to 75.8% | 12.5% of answers can be acted on at probability 0.97 or more |
| real_barcode_error | compute | 62.5% | 47.0% to 75.8% | 10.0% of answers can be acted on at probability 0.97 or more |
| real_corrected_wording | verify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| renewable_project_decision | forecast | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| return_request_decision | compute | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| spec_division | classify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| standard_for_title | match | 62.5% | 47.0% to 75.8% | 15.0% of answers can be acted on at probability 0.95 or more |
| support_request_moved | classify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| citizen_request_type | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| commit_later_reverted | forecast | 65.0% | 49.5% to 77.9% | 15.0% of answers can be acted on at probability 0.80 or more |
| complaint_program | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| complaint_raises_standard | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| crash_worst_injury | forecast | 65.0% | 49.5% to 77.9% | 5.0% of answers can be acted on at probability 0.90 or more |
| employment_claim_type | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| enrolment_table_adds_up | verify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| fed_document_type | classify | 65.0% | 49.5% to 77.9% | 20.0% of answers can be acted on at probability 0.90 or more |
| flaw_exploited_later | forecast | 65.0% | 49.5% to 77.9% | 17.5% of answers can be acted on at probability 0.85 or more |
| job_training_level | classify | 65.0% | 49.5% to 77.9% | 2.5% of answers can be acted on at probability 0.90 or more |
| nyc_housing_violation_class | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| pack_total_active_ingredient | compute | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| paper_later_retracted | forecast | 65.0% | 49.5% to 77.9% | 12.5% of answers can be acted on at probability 0.85 or more |
| payment_application | compute | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| principal_diagnosis_edit | classify | 65.0% | 49.5% to 77.9% | 12.5% of answers can be acted on at probability 0.90 or more |
| product_recalled_from_buyers | forecast | 65.0% | 49.5% to 77.9% | 17.5% of answers can be acted on at probability 0.72 or more |
| real_meeting_weekday | verify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| referee_verdict | classify | 65.0% | 49.5% to 77.9% | 2.5% of answers can be acted on at probability 0.90 or more |
| sanctions_alias_match | match | 65.0% | 49.5% to 77.9% | 10.0% of answers can be acted on at probability 0.90 or more |
| truck_out_of_service | classify | 65.0% | 49.5% to 77.9% | 7.5% of answers can be acted on at probability 0.90 or more |
| vendor_fix_shipped | forecast | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| violation_severity_class | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| air_quality_category | compute | 67.5% | 52.0% to 79.9% | 7.5% of answers can be acted on at probability 0.95 or more |
| aircraft_defect_system | classify | 67.5% | 52.0% to 79.9% | 37.5% of answers can be acted on at probability 0.90 or more |
| alternate_airport_needed | compute | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| bank_highest_capital_ratio | compute | 67.5% | 52.0% to 79.9% | 2.5% of answers can be acted on at probability 1.00 or more |
| control_chart_signal | compute | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| country_income_group | classify | 67.5% | 52.0% to 79.9% | 65.0% of answers can be acted on at probability 0.72 or more |
| curriculum_aim_builds_on | match | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| diagnosis_severity_level | classify | 67.5% | 52.0% to 79.9% | 35.0% of answers can be acted on at probability 0.70 or more |
| entity_other_name_match | match | 67.5% | 52.0% to 79.9% | 27.5% of answers can be acted on at probability 0.90 or more |
| flight_arrives_late | forecast | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| flood_building_payment | compute | 67.5% | 52.0% to 79.9% | 2.5% of answers can be acted on at probability 0.98 or more |
| fresh_item_runs_out_tomorrow | forecast | 67.5% | 52.0% to 79.9% | 2.5% of answers can be acted on at probability 0.95 or more |
| invoice_line_check | compute | 67.5% | 52.0% to 79.9% | 7.5% of answers can be acted on at probability 0.98 or more |
| licence_category | classify | 67.5% | 52.0% to 79.9% | 30.0% of answers can be acted on at probability 0.90 or more |
| licences_fit_together | classify | 67.5% | 52.0% to 79.9% | 5.0% of answers can be acted on at probability 0.85 or more |
| patent_claim_reference | verify | 67.5% | 52.0% to 79.9% | 20.0% of answers can be acted on at probability 0.82 or more |
| real_nonprofit_return_error | compute | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| record_disposal_due | compute | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| same_product_listing | match | 67.5% | 52.0% to 79.9% | 22.5% of answers can be acted on at probability 0.95 or more |
| bank_balance_sheet_check | compute | 70.0% | 54.6% to 81.9% | 15.0% of answers can be acted on at probability 0.98 or more |
| broadcast_complaint_upheld | forecast | 70.0% | 54.6% to 81.9% | 2.5% of answers can be acted on at probability 0.90 or more |
| caller_number_reported_again | forecast | 70.0% | 54.6% to 81.9% | 10.0% of answers can be acted on at probability 0.80 or more |
| change_is_on_branch | compute | 70.0% | 54.6% to 81.9% | 15.0% of answers can be acted on at probability 0.95 or more |
| exception_to_raise | classify | 70.0% | 54.6% to 81.9% | 15.0% of answers can be acted on at probability 0.95 or more |
| faulty_file | match | 70.0% | 54.6% to 81.9% | 5.0% of answers can be acted on at probability 0.92 or more |
| filing_totals_check | compute | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| firewall_lets_through | compute | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| food_recall_severity | classify | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| fuel_runs_out_next_week | forecast | 70.0% | 54.6% to 81.9% | 5.0% of answers can be acted on at probability 0.90 or more |
| fund_holding_asset_class | classify | 70.0% | 54.6% to 81.9% | 65.0% of answers can be acted on at probability 0.72 or more |
| grant_activity_category | classify | 70.0% | 54.6% to 81.9% | 30.0% of answers can be acted on at probability 0.85 or more |
| hazard_label_check | verify | 70.0% | 54.6% to 81.9% | 10.0% of answers can be acted on at probability 0.93 or more |
| kitchen_inspection_item | classify | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| money_fund_holding_category | classify | 70.0% | 54.6% to 81.9% | 7.5% of answers can be acted on at probability 0.95 or more |
| museum_object_class | classify | 70.0% | 54.6% to 81.9% | 17.5% of answers can be acted on at probability 0.93 or more |
| next_version_number | classify | 70.0% | 54.6% to 81.9% | 15.0% of answers can be acted on at probability 0.90 or more |
| payment_account_code | match | 70.0% | 54.6% to 81.9% | 50.0% of answers can be acted on at probability 0.80 or more |
| pension_plan_accounts_check | compute | 70.0% | 54.6% to 81.9% | 5.0% of answers can be acted on at probability 0.99 or more |
| real_ballot_total_wrong | verify | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| real_bug_still_in_code | verify | 70.0% | 54.6% to 81.9% | 15.0% of answers can be acted on at probability 0.85 or more |
| real_p_value_too_small | compute | 70.0% | 54.6% to 81.9% | 50.0% of answers can be acted on at probability 0.93 or more |
| rental_building_audit_tier | compute | 70.0% | 54.6% to 81.9% | 2.5% of answers can be acted on at probability 0.97 or more |
| research_award_directorate | classify | 70.0% | 54.6% to 81.9% | 15.0% of answers can be acted on at probability 0.95 or more |
| rule_dropped | forecast | 70.0% | 54.6% to 81.9% | 7.5% of answers can be acted on at probability 0.90 or more |
| tariff_ruling_chapter | classify | 70.0% | 54.6% to 81.9% | 2.5% of answers can be acted on at probability 0.97 or more |
| version_installed | compute | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| audit_finding_category | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| bill_policy_area | classify | 72.5% | 57.2% to 83.9% | 37.5% of answers can be acted on at probability 0.90 or more |
| brand_reported_again | forecast | 72.5% | 57.2% to 83.9% | 15.0% of answers can be acted on at probability 0.70 or more |
| discharge_reportable_noncompliance | compute | 72.5% | 57.2% to 83.9% | 5.0% of answers can be acted on at probability 0.97 or more |
| drug_protection_in_force | compute | 72.5% | 57.2% to 83.9% | 25.0% of answers can be acted on at probability 0.95 or more |
| federal_job_series | classify | 72.5% | 57.2% to 83.9% | 12.5% of answers can be acted on at probability 0.95 or more |
| funding_request_adds_up | verify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| insider_transaction_code | classify | 72.5% | 57.2% to 83.9% | 52.5% of answers can be acted on at probability 0.85 or more |
| rail_accident_cause | classify | 72.5% | 57.2% to 83.9% | 15.0% of answers can be acted on at probability 0.95 or more |
| real_spec_unit_mismatch | compute | 72.5% | 57.2% to 83.9% | 17.5% of answers can be acted on at probability 0.95 or more |
| real_travel_claim_total | compute | 72.5% | 57.2% to 83.9% | 12.5% of answers can be acted on at probability 0.99 or more |
| school_admissions_decision | classify | 72.5% | 57.2% to 83.9% | 5.0% of answers can be acted on at probability 0.90 or more |
| sf_permit_expires | forecast | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| support_case_type | classify | 72.5% | 57.2% to 83.9% | 5.0% of answers can be acted on at probability 0.97 or more |
| support_next_step | compute | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| which_version_is_fixed | verify | 72.5% | 57.2% to 83.9% | 10.0% of answers can be acted on at probability 0.85 or more |
| xbrl_debit_or_credit | classify | 72.5% | 57.2% to 83.9% | 27.5% of answers can be acted on at probability 0.95 or more |
| audit_finding_part | classify | 75.0% | 59.8% to 85.8% | 27.5% of answers can be acted on at probability 0.93 or more |
| course_funding_type | classify | 75.0% | 59.8% to 85.8% | 17.5% of answers can be acted on at probability 0.85 or more |
| flaw_access_needed | classify | 75.0% | 59.8% to 85.8% | 50.0% of answers can be acted on at probability 0.85 or more |
| food_product_industry_code | classify | 75.0% | 59.8% to 85.8% | 65.0% of answers can be acted on at probability 0.85 or more |
| grain_contract_spec | verify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| injury_event_code | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| kitchen_next_inspection | forecast | 75.0% | 59.8% to 85.8% | 12.5% of answers can be acted on at probability 0.93 or more |
| line_item_statement | classify | 75.0% | 59.8% to 85.8% | 45.0% of answers can be acted on at probability 0.90 or more |
| occupation_for_job_description | match | 75.0% | 59.8% to 85.8% | 32.5% of answers can be acted on at probability 0.85 or more |
| pesticide_product_type | classify | 75.0% | 59.8% to 85.8% | 5.0% of answers can be acted on at probability 0.98 or more |
| planned_generator_outcome | forecast | 75.0% | 59.8% to 85.8% | 7.5% of answers can be acted on at probability 0.72 or more |
| question_department | classify | 75.0% | 59.8% to 85.8% | 7.5% of answers can be acted on at probability 0.95 or more |
| real_impossible_caller_id | verify | 75.0% | 59.8% to 85.8% | 52.5% of answers can be acted on at probability 0.95 or more |
| real_net_contents_mismatch | compute | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| sale_still_on_next_month | forecast | 75.0% | 59.8% to 85.8% | 5.0% of answers can be acted on at probability 0.80 or more |
| sba_guarantee_within_cap | compute | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| study_type | classify | 75.0% | 59.8% to 85.8% | 50.0% of answers can be acted on at probability 0.90 or more |
| support_same_question | match | 75.0% | 59.8% to 85.8% | 12.5% of answers can be acted on at probability 0.93 or more |
| us_school_closes_next_year | forecast | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| was_price_allowed | compute | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| capital_or_operating | classify | 77.5% | 62.5% to 87.7% | 47.5% of answers can be acted on at probability 0.80 or more |
| cited_authority | match | 77.5% | 62.5% to 87.7% | 35.0% of answers can be acted on at probability 0.85 or more |
| college_closes_within_three_years | forecast | 77.5% | 62.5% to 87.7% | 30.0% of answers can be acted on at probability 0.90 or more |
| drug_label_section | classify | 77.5% | 62.5% to 87.7% | 37.5% of answers can be acted on at probability 0.95 or more |
| flood_alert_escalates | forecast | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| grain_lot_grade | compute | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| incident_report_on_time | compute | 77.5% | 62.5% to 87.7% | 5.0% of answers can be acted on at probability 0.98 or more |
| injured_body_part | read | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| journal_entry_account | match | 77.5% | 62.5% to 87.7% | 62.5% of answers can be acted on at probability 0.60 or more |
| kitchen_closed_by_inspector | classify | 77.5% | 62.5% to 87.7% | 52.5% of answers can be acted on at probability 0.85 or more |
| network_equipment_type | classify | 77.5% | 62.5% to 87.7% | 57.5% of answers can be acted on at probability 0.93 or more |
| real_cfr_amendment_error | verify | 77.5% | 62.5% to 87.7% | 25.0% of answers can be acted on at probability 0.95 or more |
| real_qualification_credit_mismatch | compute | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| tariff_heading | match | 77.5% | 62.5% to 87.7% | 50.0% of answers can be acted on at probability 0.85 or more |
| trademark_disclaimer | classify | 77.5% | 62.5% to 87.7% | 55.0% of answers can be acted on at probability 0.70 or more |
| complaint_product | classify | 78.3% | 58.1% to 90.3% | 30.4% of answers can be acted on at probability 0.93 or more |
| api_error_status | classify | 80.0% | 65.2% to 89.5% | 57.5% of answers can be acted on at probability 0.90 or more |
| apprenticeship_for_duties | match | 80.0% | 65.2% to 89.5% | 27.5% of answers can be acted on at probability 0.90 or more |
| command_does_what_is_asked | verify | 80.0% | 65.2% to 89.5% | 32.5% of answers can be acted on at probability 0.97 or more |
| device_incident_outcome | classify | 80.0% | 65.2% to 89.5% | 10.0% of answers can be acted on at probability 0.97 or more |
| device_recall_severity | classify | 80.0% | 65.2% to 89.5% | 7.5% of answers can be acted on at probability 0.85 or more |
| file_survives_commands | compute | 80.0% | 65.2% to 89.5% | 47.5% of answers can be acted on at probability 0.95 or more |
| grocery_shelf_category | classify | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| mp_interest_category | classify | 80.0% | 65.2% to 89.5% | 25.0% of answers can be acted on at probability 0.90 or more |
| nih_institute | classify | 80.0% | 65.2% to 89.5% | 2.5% of answers can be acted on at probability 0.96 or more |
| nserc_evaluation_group | classify | 80.0% | 65.2% to 89.5% | 40.0% of answers can be acted on at probability 0.70 or more |
| preprint_subject | classify | 80.0% | 65.2% to 89.5% | 17.5% of answers can be acted on at probability 0.95 or more |
| real_type_a_threshold | verify | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| support_request_queue | classify | 80.0% | 65.2% to 89.5% | 37.5% of answers can be acted on at probability 0.93 or more |
| tests_catch_the_bug | compute | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| audit_finding_recommendation | match | 82.5% | 68.0% to 91.3% | 32.5% of answers can be acted on at probability 0.90 or more |
| audit_finding_requirement | classify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| charity_purpose | classify | 82.5% | 68.0% to 91.3% | 62.5% of answers can be acted on at probability 0.85 or more |
| commit_change_type | classify | 82.5% | 68.0% to 91.3% | 5.0% of answers can be acted on at probability 0.97 or more |
| diagnosis_payment_category | classify | 82.5% | 68.0% to 91.3% | 10.0% of answers can be acted on at probability 0.95 or more |
| disaster_damage_category | classify | 82.5% | 68.0% to 91.3% | 57.5% of answers can be acted on at probability 0.82 or more |
| document_kind | classify | 82.5% | 68.0% to 91.3% | 37.5% of answers can be acted on at probability 0.93 or more |
| essential_skill | match | 82.5% | 68.0% to 91.3% | 20.0% of answers can be acted on at probability 0.85 or more |
| flood_building_rating_era | compute | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| form_d_amounts_check | compute | 82.5% | 68.0% to 91.3% | 2.5% of answers can be acted on at probability 1.00 or more |
| issue_team | classify | 82.5% | 68.0% to 91.3% | 30.0% of answers can be acted on at probability 0.85 or more |
| issue_type | classify | 82.5% | 68.0% to 91.3% | 35.0% of answers can be acted on at probability 0.90 or more |
| log_line_source | match | 82.5% | 68.0% to 91.3% | 27.5% of answers can be acted on at probability 0.70 or more |
| meeting_invite_check | verify | 82.5% | 68.0% to 91.3% | 27.5% of answers can be acted on at probability 0.97 or more |
| merge_company_records | match | 82.5% | 68.0% to 91.3% | 5.0% of answers can be acted on at probability 0.98 or more |
| private_issuer_industry | classify | 82.5% | 68.0% to 91.3% | 50.0% of answers can be acted on at probability 0.85 or more |
| program_output | compute | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| proxy_proposal_sponsor | classify | 82.5% | 68.0% to 91.3% | 70.0% of answers can be acted on at probability 0.85 or more |
| real_specimen_coordinate_error | verify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| story_filed_under_topic | classify | 82.5% | 68.0% to 91.3% | 50.0% of answers can be acted on at probability 0.90 or more |
| uk_occupation_code | match | 82.5% | 68.0% to 91.3% | 5.0% of answers can be acted on at probability 0.90 or more |
| unsafe_product_risk | classify | 82.5% | 68.0% to 91.3% | 50.0% of answers can be acted on at probability 0.92 or more |
| work_injury_cause | classify | 82.5% | 68.0% to 91.3% | 37.5% of answers can be acted on at probability 0.85 or more |
| auction_bid_to_cover | compute | 85.0% | 70.9% to 92.9% | 2.5% of answers can be acted on at probability 1.00 or more |
| audit_finding_fix | match | 85.0% | 70.9% to 92.9% | 65.0% of answers can be acted on at probability 0.85 or more |
| bridge_falls_to_poor | forecast | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| capacity_use_check | compute | 85.0% | 70.9% to 92.9% | 60.0% of answers can be acted on at probability 0.85 or more |
| detection_rule_technique | classify | 85.0% | 70.9% to 92.9% | 52.5% of answers can be acted on at probability 0.85 or more |
| device_review_panel | classify | 85.0% | 70.9% to 92.9% | 57.5% of answers can be acted on at probability 0.85 or more |
| device_type_for_clearance | match | 85.0% | 70.9% to 92.9% | 67.5% of answers can be acted on at probability 0.75 or more |
| diagnosis_code_lookup | match | 85.0% | 70.9% to 92.9% | 20.0% of answers can be acted on at probability 0.93 or more |
| discount_window_record_check | compute | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| effect_size_from_scores | compute | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| exempt_return_form | classify | 85.0% | 70.9% to 92.9% | 47.5% of answers can be acted on at probability 0.93 or more |
| la_permit_type | classify | 85.0% | 70.9% to 92.9% | 60.0% of answers can be acted on at probability 0.85 or more |
| nonprofit_return_check | compute | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| procedure_code_from_table | read | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| small_business_award_agency | classify | 85.0% | 70.9% to 92.9% | 20.0% of answers can be acted on at probability 0.90 or more |
| tariff_ruling_code | classify | 85.0% | 70.9% to 92.9% | 55.0% of answers can be acted on at probability 0.70 or more |
| translation_matches | verify | 85.0% | 70.9% to 92.9% | 62.5% of answers can be acted on at probability 0.85 or more |
| uk_tax_topic | classify | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| union_election_tally | compute | 85.0% | 70.9% to 92.9% | 65.0% of answers can be acted on at probability 0.97 or more |
| vehicle_recall_component | classify | 85.0% | 70.9% to 92.9% | 72.5% of answers can be acted on at probability 0.85 or more |
| xbrl_tag_for_definition | match | 85.0% | 70.9% to 92.9% | 57.5% of answers can be acted on at probability 0.85 or more |
| advisory_is_duplicate | match | 87.5% | 73.9% to 94.5% | 22.5% of answers can be acted on at probability 0.95 or more |
| audit_questioned_costs | read | 87.5% | 73.9% to 94.5% | 67.5% of answers can be acted on at probability 0.90 or more |
| bank_item_for_definition | match | 87.5% | 73.9% to 94.5% | 67.5% of answers can be acted on at probability 0.90 or more |
| breach_data_location | classify | 87.5% | 73.9% to 94.5% | 10.0% of answers can be acted on at probability 0.93 or more |
| bridge_summary_checks | compute | 87.5% | 73.9% to 94.5% | 65.0% of answers can be acted on at probability 0.93 or more |
| chain_proposal_type | classify | 87.5% | 73.9% to 94.5% | 70.0% of answers can be acted on at probability 0.93 or more |
| conclusion_agrees | verify | 87.5% | 73.9% to 94.5% | 57.5% of answers can be acted on at probability 0.85 or more |
| listing_answers_question | read | 87.5% | 73.9% to 94.5% | 67.5% of answers can be acted on at probability 0.95 or more |
| retracted_paper_field | classify | 87.5% | 73.9% to 94.5% | 77.5% of answers can be acted on at probability 0.72 or more |
| roll_call_result | compute | 87.5% | 73.9% to 94.5% | 12.5% of answers can be acted on at probability 0.98 or more |
| ruling_subject | match | 87.5% | 73.9% to 94.5% | 77.5% of answers can be acted on at probability 0.85 or more |
| same_flaw_in_vendor_notice | match | 87.5% | 73.9% to 94.5% | 90.0% of answers can be acted on at probability 0.60 or more |
| spec_cited_standard_listed | verify | 87.5% | 73.9% to 94.5% | 52.5% of answers can be acted on at probability 0.92 or more |
| sql_queries_agree | compute | 87.5% | 73.9% to 94.5% | no threshold reaches it |
| system_past_support | compute | 87.5% | 73.9% to 94.5% | no threshold reaches it |
| vehicle_complaint_component | classify | 87.5% | 73.9% to 94.5% | 77.5% of answers can be acted on at probability 0.70 or more |
| work_injury_nature | classify | 87.5% | 73.9% to 94.5% | 72.5% of answers can be acted on at probability 0.70 or more |
| workflow_starts | compute | 87.5% | 73.9% to 94.5% | 20.0% of answers can be acted on at probability 0.97 or more |
| attack_technique_of_act | classify | 90.0% | 76.9% to 96.0% | 87.5% of answers can be acted on at probability 0.55 or more |
| bank_fails_within_two_years | forecast | 90.0% | 76.9% to 96.0% | 5.0% of answers can be acted on at probability 0.95 or more |
| control_behind_test | match | 90.0% | 76.9% to 96.0% | 90.0% of answers can be acted on at probability 0.80 or more |
| denied_claim_treatment_type | classify | 90.0% | 76.9% to 96.0% | 80.0% of answers can be acted on at probability 0.85 or more |
| device_recall_cause | classify | 90.0% | 76.9% to 96.0% | 10.0% of answers can be acted on at probability 0.95 or more |
| diagnosis_age_conflict | classify | 90.0% | 76.9% to 96.0% | 7.5% of answers can be acted on at probability 0.93 or more |
| industry_for_job_description | classify | 90.0% | 76.9% to 96.0% | 82.5% of answers can be acted on at probability 0.70 or more |
| issue_component | match | 90.0% | 76.9% to 96.0% | 90.0% of answers can be acted on at probability 0.55 or more |
| licence_of_notice | match | 90.0% | 76.9% to 96.0% | 87.5% of answers can be acted on at probability 0.60 or more |
| line_item_tag | match | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.62 or more |
| migration_before_or_after_deploy | classify | 90.0% | 76.9% to 96.0% | 52.5% of answers can be acted on at probability 0.80 or more |
| patent_ipc_class | classify | 90.0% | 76.9% to 96.0% | 67.5% of answers can be acted on at probability 0.90 or more |
| pesticide_restricted_use | classify | 90.0% | 76.9% to 96.0% | 15.0% of answers can be acted on at probability 0.85 or more |
| statement_in_news_story | verify | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.93 or more |
| task_from_another_job | verify | 90.0% | 76.9% to 96.0% | 60.0% of answers can be acted on at probability 0.85 or more |
| test_file_for_change | match | 90.0% | 76.9% to 96.0% | 55.0% of answers can be acted on at probability 0.60 or more |
| trademark_class | classify | 90.0% | 76.9% to 96.0% | 65.0% of answers can be acted on at probability 0.97 or more |
| works_tender_trade | classify | 90.0% | 76.9% to 96.0% | 80.0% of answers can be acted on at probability 0.85 or more |
| yield_curve_inverted | compute | 90.0% | 76.9% to 96.0% | 55.0% of answers can be acted on at probability 0.95 or more |
| bank_enforcement_type | classify | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.93 or more |
| bdc_loan_marked_below_90 | compute | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.97 or more |
| billing_code_description | match | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.72 or more |
| canada_drug_schedule | classify | 92.5% | 80.1% to 97.4% | 85.0% of answers can be acted on at probability 0.80 or more |
| claim_vs_sec_complaint | verify | 92.5% | 80.1% to 97.4% | 45.0% of answers can be acted on at probability 0.95 or more |
| crash_form_check | verify | 92.5% | 80.1% to 97.4% | 62.5% of answers can be acted on at probability 0.90 or more |
| defense_for_technique | match | 92.5% | 80.1% to 97.4% | 57.5% of answers can be acted on at probability 0.85 or more |
| diagnosis_codes_together | read | 92.5% | 80.1% to 97.4% | 77.5% of answers can be acted on at probability 0.85 or more |
| doj_case_topic | classify | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.80 or more |
| fcm_net_capital_check | compute | 92.5% | 80.1% to 97.4% | 7.5% of answers can be acted on at probability 0.98 or more |
| flood_claim_dates_conflict | compute | 92.5% | 80.1% to 97.4% | 5.0% of answers can be acted on at probability 0.99 or more |
| import_code_industry | classify | 92.5% | 80.1% to 97.4% | 65.0% of answers can be acted on at probability 0.85 or more |
| industry_of_product | classify | 92.5% | 80.1% to 97.4% | 50.0% of answers can be acted on at probability 0.85 or more |
| main_mesh_heading | match | 92.5% | 80.1% to 97.4% | no threshold reaches it |
| organisation_name_match | match | 92.5% | 80.1% to 97.4% | 75.0% of answers can be acted on at probability 0.80 or more |
| po_invoice_mismatch | verify | 92.5% | 80.1% to 97.4% | 77.5% of answers can be acted on at probability 0.93 or more |
| questioned_cost_amount | read | 92.5% | 80.1% to 97.4% | 85.0% of answers can be acted on at probability 0.90 or more |
| real_hospital_report_error | verify | 92.5% | 80.1% to 97.4% | no threshold reaches it |
| real_water_violation_value | verify | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.90 or more |
| rule_action_type | classify | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.72 or more |
| setting_passes_audit | verify | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.93 or more |
| standard_drug_name_match | match | 92.5% | 80.1% to 97.4% | 57.5% of answers can be acted on at probability 0.97 or more |
| storm_event_type | classify | 92.5% | 80.1% to 97.4% | 70.0% of answers can be acted on at probability 0.72 or more |
| support_reply_match | match | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.72 or more |
| team_that_must_review | compute | 92.5% | 80.1% to 97.4% | 80.0% of answers can be acted on at probability 0.93 or more |
| breach_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| claim_vs_fed_paper | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| claim_vs_prospectus | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.90 or more |
| contract_goods_works_services | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| course_equivalent_at_other_college | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.30 or more |
| discharge_within_limit | read | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| electronics_shelf | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.30 or more |
| fed_release_topic | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| flaw_weakness_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.35 or more |
| function_description | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.20 or more |
| immigration_petition_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| industry_code_match | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| largest_change_in_series | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| loan_within_conforming_limit | read | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.90 or more |
| news_code_for_definition | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| pension_funding_status | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.93 or more |
| policy_wording_meaning | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.70 or more |
| program_code_for_description | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| real_low_risk_claim | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| real_typo_in_text | read | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| retraction_reason | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.30 or more |
| rule_code_title | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| shipping_paper_matches_table | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.93 or more |
| appeal_reasoning_direction | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.50 or more |
| case_citation_check | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| claim_vs_fed_document | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| command_for_task | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.45 or more |
| contract_clause_heading | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.45 or more |
| contract_entry_matches_notice | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| contract_silent_change | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.70 or more |
| delivery_matches_order | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.85 or more |
| device_problem_code | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| diff_matches_message | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.72 or more |
| indicator_for_definition | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.35 or more |
| installed_version_affected | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.93 or more |
| inventory_entry_matches_flaw | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| notice_issuing_agency | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.30 or more |
| patent_claim_parent | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| plan_benefit_statement | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.93 or more |
| recall_record_answer | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.20 or more |
| recall_unit_check | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| advisory_names_fixed_version | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.60 or more |
| allergen_statement_names | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |
| api_operation_for_task | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.72 or more |
| aviation_probable_cause | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.20 or more |
| chain_vote_tally | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| citation_statement_check | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |
| claim_presented_date | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |
| claim_vs_doj_release | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| claim_vs_medicines_alert | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |
| claim_vs_regulation | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |
| contract_term_date_or_unstated | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| cot_speculators_net_long | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| disaster_federal_share | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| duplicate_payment | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |
| emissions_allowances_surrendered | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| job_ad_answer_check | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| job_notice_matches_order | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| news_headline | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.72 or more |
| notice_open_to_whom | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |
| occupation_for_duties | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |
| plan_cost_lookup | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| prospectus_section | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |
| real_balance_sheet_mismatch | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| recall_covers_vehicle | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| recall_reached_state | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| recall_same_defect_two_countries | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.62 or more |
| recalled_lot_match | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| regulation_heading_match | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.45 or more |
| release_that_has_the_change | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| storm_casualties_reported | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.55 or more |
| treasury_security_type | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| typed_record_check | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| unsafe_product_category | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.60 or more |
| vehicle_movement_before_crash | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.60 or more |

## Wrong answers given with the most confidence

- `audit_finding_requirement-68d0f2bc4874`: answered **allowable_costs** at 1.00, right answer **reporting**. Label from: publisher field. Evidence: `{"code": "L"}`
- `nonprofit_return_check-39efc35f6b89`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "Total liabilities, end of year", "published": 1000.0, "shown": 100.0, "kind": "scale"}`
- `nonprofit_return_check-882384ced19f`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "Net assets, end of year", "published": -14906.0, "shown": 14906.0, "kind": "sign"}`
- `call_time_allowed-7a70cf92d94b`: answered **yes** at 1.00, right answer **no**. Label from: arithmetic. Evidence: `{"local_time_at_place_called": "23:35", "zone_called": "America/New_York", "zone_caller": "America/Chicago"}`
- `support_request_moved-d74b5cb07245`: answered **workplace** at 1.00, right answer **writers**. Label from: later record. Evidence: `{"moved_from": "english.stackexchange.com", "moved_to": "writers", "moved_on": "2012-01-09"}`
- `spreadsheet_formula_result-d51f7b4ce9d2`: answered **C** at 1.00, right answer **A**. Label from: arithmetic. Evidence: `{"result": "6314.13"}`
- `house_sale_price_band-801ed3341035`: answered **A** at 1.00, right answer **D**. Label from: later record. Evidence: `{"sale_price": 1175000, "sale_date": "2025-03-12"}`
- `france_recall_category-4eb48d5d9ce5`: answered **cereales_et_produits_de_boulangerie** at 1.00, right answer **plats_prepares_et_snacks**. Label from: publisher field. Evidence: `{"sous_categorie_produit": "plats préparés et snacks"}`
- `grocery_shelf_category-31ffc6b92f51`: answered **soda** at 1.00, right answer **canned_soup**. Label from: publisher field. Evidence: `{"category": "Canned Soup", "barcode": "020601415164"}`
- `support_request_moved-1a4b53571f8e`: answered **softwarerecs** at 1.00, right answer **hardwarerecs**. Label from: later record. Evidence: `{"moved_from": "superuser.com", "moved_to": "hardwarerecs", "moved_on": "2016-06-26"}`
- `cheapest_shop_for_quantity-ad44a957516d`: answered **A** at 1.00, right answer **B**. Label from: arithmetic. Evidence: `{"cost": {"ParknShop": 154.0, "Jasons": 158.0, "DCH Food Mart": 193.5, "Aeon": 216.0}, "shops": {"Shop 1": "ParknShop", "Shop 2": "Jasons", "Shop 3": "DCH Food Mart", "Shop 4": "Aeon"}, "lowest_single_price_wins": false}`
- `sentence_vs_guideline_range-c9ca4c28af41`: answered **government** at 1.00, right answer **within**. Label from: publisher field. Evidence: `{"SENTRNGE": "0", "sentence in months": "18"}`
- `spec_division-75513f21f06a`: answered **12** at 1.00, right answer **09**. Label from: publisher field. Evidence: `{"section": "UFGS 09 97 13.15 20", "title": "LOW VOC FLEXIBLE INTERIOR COATING OF STEEL FUEL TANKS"}`
- `spreadsheet_formula_result-f5c4ae859c18`: answered **B** at 1.00, right answer **A**. Label from: arithmetic. Evidence: `{"result": "21105.63"}`
- `electricity_bill_amount-cebee79d36f8`: answered **A** at 1.00, right answer **B**. Label from: arithmetic. Evidence: `{"amount": 327.95, "price_periods": [0]}`
