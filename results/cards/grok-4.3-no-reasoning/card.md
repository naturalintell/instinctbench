# Report card: grok-4.3 (no reasoning)

19783 test items, 495 task families. Accuracy **66.9%** (95% interval 66.2% to 67.5%). A call that failed counts as wrong (0).

| Measure | Value |
|---|---|
| Cost per 1,000 decisions | $0.700 |
| Response time, median / 95th percentile | 545 / 732 ms |
| Calibration error (0 is best) | 0.166 |
| Brier score (0 is best) | 0.520 |
| Share of decisions code can take at 5% error | 0.0% |

## Task families, weakest first

| Family | Needs | Accuracy | 95% interval | Acting at 5% error |
|---|---|---|---|---|
| mine_penalty_after_contest | forecast | 2.5% | 0.4% to 12.9% | no threshold reaches it |
| customs_entry_missing_fact | read | 7.5% | 2.6% to 19.9% | no threshold reaches it |
| access_request_outcome | forecast | 12.5% | 5.5% to 26.1% | no threshold reaches it |
| guideline_range | compute | 12.5% | 5.5% to 26.1% | no threshold reaches it |
| trademark_maintenance_window | compute | 12.5% | 5.5% to 26.1% | no threshold reaches it |
| flight_times_wrong_entry | verify | 15.0% | 7.1% to 29.1% | no threshold reaches it |
| transfer_stay_payment | compute | 15.0% | 7.1% to 29.1% | no threshold reaches it |
| income_tax_on_wages | compute | 17.5% | 8.7% to 32.0% | no threshold reaches it |
| pay_falls_below_minimum | compute | 17.5% | 8.7% to 32.0% | no threshold reaches it |
| promotion_pay_rate | compute | 17.5% | 8.7% to 32.0% | no threshold reaches it |
| pupil_mistake | compute | 17.5% | 8.7% to 32.0% | no threshold reaches it |
| federal_withholding | compute | 20.0% | 10.5% to 34.8% | no threshold reaches it |
| aid_return_on_withdrawal | compute | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| hospital_discharge_destination | forecast | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| mine_penalty_amount | compute | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| mixture_skin_hazard | compute | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| real_filing_error_term | compute | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| retention_period | classify | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| work_guarantee_owed | compute | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| carrier_maintenance_measure | compute | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| civil_case_duration | forecast | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| driver_hours_limit | compute | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| import_duty_due | compute | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| issue_outcome | forecast | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| member_cost_share | compute | 25.0% | 14.2% to 40.2% | 5.0% of answers can be acted on at probability 0.95 or more |
| next_hop_for_address | compute | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| percent_total_missing | read | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| per_diem_total | compute | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| sba_guarantee_within_cap | compute | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| filing_which_figure_is_wrong | compute | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| fuel_stock_out_length | forecast | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| la_inspection_result | forecast | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| planned_generator_outcome | forecast | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| political_ad_report_on_time | compute | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| premium_rebate_owed | compute | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| readmission_penalty_next_year | forecast | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| rule_significance | classify | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| snap_benefit_amount | compute | 30.0% | 18.1% to 45.4% | 5.0% of answers can be acted on at probability 0.95 or more |
| type_a_program_count | compute | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| generator_technology | classify | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| greenhouse_reporting_first_exit | compute | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| issue_priority | classify | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| planned_retirement_kept | forecast | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| tests_catch_the_bug | compute | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| control_chart_signal | compute | 35.0% | 22.1% to 50.5% | no threshold reaches it |
| household_premium | compute | 35.0% | 22.1% to 50.5% | no threshold reaches it |
| outbreak_over_two_weeks | forecast | 35.0% | 22.1% to 50.5% | 2.5% of answers can be acted on at probability 0.85 or more |
| readmission_measures_counted | compute | 35.0% | 22.1% to 50.5% | 2.5% of answers can be acted on at probability 0.95 or more |
| appeal_deadline | compute | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| civil_case_ending | forecast | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| device_cleared_within_90_days | forecast | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| drug_protection_in_force | compute | 37.5% | 24.2% to 53.0% | 7.5% of answers can be acted on at probability 0.95 or more |
| engine_audit_decision | compute | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| kitchen_reinspection_grade | forecast | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| learner_course_result | forecast | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| renewable_project_decision | forecast | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| vendor_severity_rating | classify | 37.5% | 24.2% to 53.0% | 2.5% of answers can be acted on at probability 0.90 or more |
| ambulance_call_outcome | forecast | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| citation_reduced_on_appeal | forecast | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| cleared_device_later_recalled | forecast | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| electricity_bill_amount | compute | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| insurance_complaint_moved_insurer | forecast | 40.0% | 26.3% to 55.4% | 2.5% of answers can be acted on at probability 0.90 or more |
| lei_checksum | compute | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| order_line_later_credited | forecast | 40.0% | 26.3% to 55.4% | 5.0% of answers can be acted on at probability 0.85 or more |
| spreadsheet_formula_result | compute | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| care_grade_next_inspection | forecast | 42.5% | 28.5% to 57.8% | 12.5% of answers can be acted on at probability 0.95 or more |
| commit_introduced_bug | forecast | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| england_next_inspection_grade | forecast | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| irish_planning_appeal | forecast | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| nyc_housing_violation_class | classify | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| petition_support | forecast | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| real_ad_running_total | verify | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| real_barcode_error | compute | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| record_disposal_due | compute | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| school_admissions_decision | classify | 42.5% | 28.5% to 57.8% | 10.0% of answers can be acted on at probability 0.85 or more |
| amendment_applied | verify | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| cheapest_shop_for_quantity | compute | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| comp_weekly_benefit | compute | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| drug_recall_severity | classify | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| kitchen_score_check | compute | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| proxy_vote_cast | forecast | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| real_pay_gap_contradiction | verify | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| real_retail_barcode_check_digit | compute | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| recall_refund_or_fix | forecast | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| retailer_gone_in_three_years | forecast | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| route_origin_validity | compute | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| rule_on_schedule | forecast | 45.0% | 30.7% to 60.2% | 2.5% of answers can be acted on at probability 0.95 or more |
| uk_product_risk_level | classify | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| vacancy_cancelled | forecast | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| card_merchant_category | classify | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| complaint_raises_standard | classify | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| curriculum_aim_year | classify | 47.5% | 32.9% to 62.5% | 2.5% of answers can be acted on at probability 0.75 or more |
| cvss_score_matches_vector | compute | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| dam_hazard_class | classify | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| factory_output_next_month | forecast | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| flaw_attack_automatable | classify | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| flaw_severity | classify | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| fund_fee_table_check | compute | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| funding_request_adds_up | verify | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| pay_gap_report_late | forecast | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| phone_number_type | classify | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| retail_barcode_check_digit | compute | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| sentence_vs_guideline_range | forecast | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| audit_material_weakness | classify | 50.0% | 35.2% to 64.8% | 5.0% of answers can be acted on at probability 0.80 or more |
| broadband_funding_outcome | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| change_inside_window | compute | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| civil_judgment_winner | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| energy_report_adds_up | compute | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| eu_corrigendum_reading | verify | 50.0% | 35.2% to 64.8% | 5.0% of answers can be acted on at probability 0.90 or more |
| fcm_net_capital_check | compute | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| fix_belongs_on_stable | classify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| invoice_line_check | compute | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| nursing_hours_standard | compute | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| paper_later_retracted | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| prevailing_wage_level | compute | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| real_college_figure_corrected | verify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| real_percent_error | compute | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| real_specimen_coordinate_error | verify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| return_request_decision | compute | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| snap_budget_correct | verify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| vendor_fix_shipped | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| violation_severity_class | classify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| aircraft_defect_comes_back | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| coursework_reaches_pass | compute | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| crash_worst_injury | forecast | 52.5% | 37.5% to 67.1% | 17.5% of answers can be acted on at probability 0.90 or more |
| exempt_return_form | classify | 52.5% | 37.5% to 67.1% | 5.0% of answers can be acted on at probability 0.95 or more |
| fridge_energy_limit_check | compute | 52.5% | 37.5% to 67.1% | 2.5% of answers can be acted on at probability 0.98 or more |
| irish_planning_refused | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| medicare_claim_improper | forecast | 52.5% | 37.5% to 67.1% | 2.5% of answers can be acted on at probability 0.80 or more |
| pull_request_merged | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| real_corrected_wording | verify | 52.5% | 37.5% to 67.1% | 10.0% of answers can be acted on at probability 0.85 or more |
| sanctions_alias_match | match | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| split_purchase | compute | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| sql_query_result | compute | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| study_evidence_tier | compute | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| alternate_airport_needed | compute | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| audit_finding_repeats | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| cattle_average_price_check | compute | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| company_sector_from_name | classify | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 0.95 or more |
| cron_next_run | compute | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| denied_claim_overturned | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| fails_to_deliver_value | compute | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| invoice_paid_late | forecast | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 0.95 or more |
| meeting_local_time | compute | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| mot_worst_defect | classify | 55.0% | 39.8% to 69.3% | 10.0% of answers can be acted on at probability 0.90 or more |
| nonprofit_return_check | compute | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| nyc_construction_violation_class | classify | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| payroll_tax_check | compute | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| protein_structure_class | classify | 55.0% | 39.8% to 69.3% | 7.5% of answers can be acted on at probability 0.95 or more |
| qualification_subject_area | classify | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| real_bug_still_in_code | verify | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 0.95 or more |
| real_travel_claim_total | compute | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| rental_building_audit_tier | compute | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| residue_presumptive_violation | classify | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| sba_loan_charged_off | forecast | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 0.80 or more |
| short_interest_percent_check | compute | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| spill_case_open_after_year | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| support_request_closed | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| unhealthy_air_next_day | forecast | 55.0% | 39.8% to 69.3% | 15.0% of answers can be acted on at probability 0.95 or more |
| air_quality_category | compute | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| aviation_accident_event | classify | 57.5% | 42.2% to 71.5% | 2.5% of answers can be acted on at probability 0.95 or more |
| broadcast_complaint_upheld | forecast | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| chain_proposal_outcome | forecast | 57.5% | 42.2% to 71.5% | 10.0% of answers can be acted on at probability 0.95 or more |
| complaint_program | classify | 57.5% | 42.2% to 71.5% | 5.0% of answers can be acted on at probability 0.95 or more |
| copyright_renewed | forecast | 57.5% | 42.2% to 71.5% | 2.5% of answers can be acted on at probability 0.90 or more |
| cot_open_interest_check | compute | 57.5% | 42.2% to 71.5% | 2.5% of answers can be acted on at probability 0.99 or more |
| dangerous_goods_segregation | verify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| file_survives_commands | compute | 57.5% | 42.2% to 71.5% | 2.5% of answers can be acted on at probability 1.00 or more |
| flaw_exploited_later | forecast | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| hazard_label_check | verify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| incident_report_on_time | compute | 57.5% | 42.2% to 71.5% | 2.5% of answers can be acted on at probability 1.00 or more |
| licence_category | classify | 57.5% | 42.2% to 71.5% | 5.0% of answers can be acted on at probability 0.95 or more |
| log_level | classify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| migration_before_or_after_deploy | classify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| mine_injury_severity | forecast | 57.5% | 42.2% to 71.5% | 15.0% of answers can be acted on at probability 0.90 or more |
| money_fund_holding_category | classify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| opinion_role | classify | 57.5% | 42.2% to 71.5% | 2.5% of answers can be acted on at probability 0.90 or more |
| outbreak_cause | forecast | 57.5% | 42.2% to 71.5% | 5.0% of answers can be acted on at probability 0.90 or more |
| petition_accepted | classify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| real_meeting_weekday | verify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| real_nonprofit_return_error | compute | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| truck_out_of_service | classify | 57.5% | 42.2% to 71.5% | 12.5% of answers can be acted on at probability 0.90 or more |
| was_price_allowed | compute | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| audit_finding_part | classify | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| call_time_allowed | compute | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| change_is_on_branch | compute | 60.0% | 44.6% to 73.7% | 2.5% of answers can be acted on at probability 0.95 or more |
| commit_change_type | classify | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| complaint_leads_to_notice | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| depreciation_deduction | compute | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| diagnosis_codes_together | read | 60.0% | 44.6% to 73.7% | 12.5% of answers can be acted on at probability 0.95 or more |
| federal_purchase_category | classify | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| food_recall_severity | classify | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| france_recall_category | classify | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| fuel_runs_out_next_week | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| house_sale_price_band | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| orphan_designation_dropped | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| principal_diagnosis_edit | classify | 60.0% | 44.6% to 73.7% | 20.0% of answers can be acted on at probability 0.85 or more |
| real_benefit_payment_error | compute | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| real_recall_device_identifier | compute | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| spec_division | classify | 60.0% | 44.6% to 73.7% | 7.5% of answers can be acted on at probability 0.95 or more |
| sql_queries_agree | compute | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| country_income_group | classify | 62.5% | 47.0% to 75.8% | 40.0% of answers can be acted on at probability 0.90 or more |
| enrolment_table_adds_up | verify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| flood_building_payment | compute | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| flood_claim_paid | forecast | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| job_training_level | classify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| meeting_invite_check | verify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| pension_plan_accounts_check | compute | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| spec_dual_units_check | compute | 62.5% | 47.0% to 75.8% | 2.5% of answers can be acted on at probability 0.98 or more |
| bridge_summary_checks | compute | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| calgary_discretionary_use | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| citation_class | classify | 65.0% | 49.5% to 77.9% | 2.5% of answers can be acted on at probability 0.95 or more |
| device_risk_class | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| diagnosis_severity_level | classify | 65.0% | 49.5% to 77.9% | 2.5% of answers can be acted on at probability 0.90 or more |
| discharge_reportable_noncompliance | compute | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| employment_claim_type | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| exception_to_raise | classify | 65.0% | 49.5% to 77.9% | 7.5% of answers can be acted on at probability 0.95 or more |
| form_d_amounts_check | compute | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| fresh_item_runs_out_tomorrow | forecast | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| loan_within_conforming_limit | read | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| mp_interest_category | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| organic_residue_limit | compute | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| real_spec_unit_mismatch | compute | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| referee_verdict | classify | 65.0% | 49.5% to 77.9% | 5.0% of answers can be acted on at probability 0.95 or more |
| rule_dropped | forecast | 65.0% | 49.5% to 77.9% | 2.5% of answers can be acted on at probability 0.95 or more |
| story_filed_under_topic | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| trademark_disclaimer | classify | 65.0% | 49.5% to 77.9% | 2.5% of answers can be acted on at probability 0.85 or more |
| translation_matches | verify | 65.0% | 49.5% to 77.9% | 10.0% of answers can be acted on at probability 0.95 or more |
| yield_curve_inverted | compute | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| access_request_institution | classify | 67.5% | 52.0% to 79.9% | 2.5% of answers can be acted on at probability 0.95 or more |
| audit_finding_category | classify | 67.5% | 52.0% to 79.9% | 2.5% of answers can be acted on at probability 0.85 or more |
| caller_number_reported_again | forecast | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| capacity_use_check | compute | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| citizen_request_type | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| commit_later_reverted | forecast | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| commit_that_caused_bug | match | 67.5% | 52.0% to 79.9% | 32.5% of answers can be acted on at probability 0.75 or more |
| curriculum_aim_builds_on | match | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| entity_other_name_match | match | 67.5% | 52.0% to 79.9% | 7.5% of answers can be acted on at probability 0.95 or more |
| federal_job_grade | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| fund_holding_asset_class | classify | 67.5% | 52.0% to 79.9% | 12.5% of answers can be acted on at probability 0.95 or more |
| insider_transaction_code | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| mine_accident_class | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| mot_fails_next_year | forecast | 67.5% | 52.0% to 79.9% | 5.0% of answers can be acted on at probability 0.85 or more |
| nserc_evaluation_group | classify | 67.5% | 52.0% to 79.9% | 25.0% of answers can be acted on at probability 0.85 or more |
| pack_total_active_ingredient | compute | 67.5% | 52.0% to 79.9% | 5.0% of answers can be acted on at probability 0.95 or more |
| paediatric_study_waived | forecast | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| real_type_a_threshold | verify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| sale_still_on_next_month | forecast | 67.5% | 52.0% to 79.9% | 10.0% of answers can be acted on at probability 0.80 or more |
| system_past_support | compute | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| tariff_ruling_chapter | classify | 67.5% | 52.0% to 79.9% | 10.0% of answers can be acted on at probability 0.95 or more |
| veterans_appeal_granted | forecast | 67.5% | 52.0% to 79.9% | 2.5% of answers can be acted on at probability 0.95 or more |
| water_limit_exceeded_again | forecast | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| workflow_starts | compute | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| brand_reported_again | forecast | 70.0% | 54.6% to 81.9% | 5.0% of answers can be acted on at probability 0.80 or more |
| correction_by_publisher | classify | 70.0% | 54.6% to 81.9% | 5.0% of answers can be acted on at probability 0.95 or more |
| course_funding_type | classify | 70.0% | 54.6% to 81.9% | 5.0% of answers can be acted on at probability 0.95 or more |
| device_incident_outcome | classify | 70.0% | 54.6% to 81.9% | 10.0% of answers can be acted on at probability 0.95 or more |
| document_kind | classify | 70.0% | 54.6% to 81.9% | 27.5% of answers can be acted on at probability 0.95 or more |
| faulty_file | match | 70.0% | 54.6% to 81.9% | 20.0% of answers can be acted on at probability 0.80 or more |
| flood_claim_dates_conflict | compute | 70.0% | 54.6% to 81.9% | 7.5% of answers can be acted on at probability 1.00 or more |
| grain_contract_spec | verify | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| kitchen_next_inspection | forecast | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| licences_fit_together | classify | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| line_item_statement | classify | 70.0% | 54.6% to 81.9% | 17.5% of answers can be acted on at probability 0.95 or more |
| payment_application | compute | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| pesticide_signal_word | classify | 70.0% | 54.6% to 81.9% | 5.0% of answers can be acted on at probability 0.85 or more |
| question_department | classify | 70.0% | 54.6% to 81.9% | 7.5% of answers can be acted on at probability 0.95 or more |
| research_award_directorate | classify | 70.0% | 54.6% to 81.9% | 5.0% of answers can be acted on at probability 0.95 or more |
| typed_record_check | verify | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| xbrl_debit_or_credit | classify | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| bank_highest_capital_ratio | compute | 72.5% | 57.2% to 83.9% | 32.5% of answers can be acted on at probability 0.95 or more |
| device_recall_severity | classify | 72.5% | 57.2% to 83.9% | 20.0% of answers can be acted on at probability 0.75 or more |
| diagnosis_age_conflict | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| discount_window_record_check | compute | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| duplicate_payment | verify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| fed_document_type | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| flight_arrives_late | forecast | 72.5% | 57.2% to 83.9% | 10.0% of answers can be acted on at probability 0.95 or more |
| function_was_altered | verify | 72.5% | 57.2% to 83.9% | 5.0% of answers can be acted on at probability 0.95 or more |
| grant_activity_category | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| log_line_source | match | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| museum_object_class | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| procedure_code_from_table | read | 72.5% | 57.2% to 83.9% | 17.5% of answers can be acted on at probability 0.95 or more |
| real_ballot_total_wrong | verify | 72.5% | 57.2% to 83.9% | 5.0% of answers can be acted on at probability 1.00 or more |
| real_net_contents_mismatch | compute | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| which_version_is_fixed | verify | 72.5% | 57.2% to 83.9% | 2.5% of answers can be acted on at probability 0.90 or more |
| complaint_product | classify | 73.9% | 53.5% to 87.5% | 21.7% of answers can be acted on at probability 0.95 or more |
| aircraft_defect_system | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| arrival_weather_turns_low | forecast | 75.0% | 59.8% to 85.8% | 20.0% of answers can be acted on at probability 0.95 or more |
| assessment_ratio_check | compute | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| bill_policy_area | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| capital_or_operating | classify | 75.0% | 59.8% to 85.8% | 52.5% of answers can be acted on at probability 0.80 or more |
| college_closes_within_three_years | forecast | 75.0% | 59.8% to 85.8% | 5.0% of answers can be acted on at probability 0.80 or more |
| essential_skill | match | 75.0% | 59.8% to 85.8% | 5.0% of answers can be acted on at probability 0.95 or more |
| firewall_lets_through | compute | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| flood_building_rating_era | compute | 75.0% | 59.8% to 85.8% | 7.5% of answers can be acted on at probability 0.98 or more |
| issue_team | classify | 75.0% | 59.8% to 85.8% | 5.0% of answers can be acted on at probability 0.95 or more |
| new_drug_application_type | classify | 75.0% | 59.8% to 85.8% | 5.0% of answers can be acted on at probability 0.95 or more |
| occupation_for_job_description | match | 75.0% | 59.8% to 85.8% | 25.0% of answers can be acted on at probability 0.95 or more |
| payment_account_code | match | 75.0% | 59.8% to 85.8% | 17.5% of answers can be acted on at probability 0.95 or more |
| po_invoice_mismatch | verify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| private_issuer_industry | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| rail_accident_cause | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| sf_permit_expires | forecast | 75.0% | 59.8% to 85.8% | 5.0% of answers can be acted on at probability 0.95 or more |
| study_type | classify | 75.0% | 59.8% to 85.8% | 17.5% of answers can be acted on at probability 0.95 or more |
| support_case_type | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| support_request_moved | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| tariff_heading | match | 75.0% | 59.8% to 85.8% | 7.5% of answers can be acted on at probability 0.95 or more |
| breach_data_location | classify | 77.5% | 62.5% to 87.7% | 52.5% of answers can be acted on at probability 0.85 or more |
| cited_authority | match | 77.5% | 62.5% to 87.7% | 15.0% of answers can be acted on at probability 0.85 or more |
| delivery_matches_order | verify | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| emissions_allowances_surrendered | read | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| federal_job_series | classify | 77.5% | 62.5% to 87.7% | 17.5% of answers can be acted on at probability 0.95 or more |
| grain_lot_grade | compute | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| injured_body_part | read | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| issue_type | classify | 77.5% | 62.5% to 87.7% | 2.5% of answers can be acted on at probability 0.95 or more |
| kitchen_closed_by_inspector | classify | 77.5% | 62.5% to 87.7% | 52.5% of answers can be acted on at probability 0.80 or more |
| nih_institute | classify | 77.5% | 62.5% to 87.7% | 10.0% of answers can be acted on at probability 0.90 or more |
| pesticide_product_type | classify | 77.5% | 62.5% to 87.7% | 25.0% of answers can be acted on at probability 0.95 or more |
| preprint_subject | classify | 77.5% | 62.5% to 87.7% | 10.0% of answers can be acted on at probability 0.95 or more |
| program_output | compute | 77.5% | 62.5% to 87.7% | 2.5% of answers can be acted on at probability 0.95 or more |
| real_qualification_credit_mismatch | compute | 77.5% | 62.5% to 87.7% | 2.5% of answers can be acted on at probability 1.00 or more |
| us_school_closes_next_year | forecast | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| api_error_status | classify | 80.0% | 65.2% to 89.5% | 20.0% of answers can be acted on at probability 0.95 or more |
| apprenticeship_for_duties | match | 80.0% | 65.2% to 89.5% | 70.0% of answers can be acted on at probability 0.85 or more |
| bank_balance_sheet_check | compute | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| filing_totals_check | compute | 80.0% | 65.2% to 89.5% | 2.5% of answers can be acted on at probability 0.98 or more |
| flaw_access_needed | classify | 80.0% | 65.2% to 89.5% | 32.5% of answers can be acted on at probability 0.90 or more |
| industry_of_product | classify | 80.0% | 65.2% to 89.5% | 62.5% of answers can be acted on at probability 0.90 or more |
| merge_company_records | match | 80.0% | 65.2% to 89.5% | 25.0% of answers can be acted on at probability 0.90 or more |
| real_cfr_amendment_error | verify | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| real_p_value_too_small | compute | 80.0% | 65.2% to 89.5% | 15.0% of answers can be acted on at probability 0.90 or more |
| support_next_step | compute | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| version_installed | compute | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| work_injury_cause | classify | 80.0% | 65.2% to 89.5% | 67.5% of answers can be acted on at probability 0.85 or more |
| audit_finding_requirement | classify | 82.5% | 68.0% to 91.3% | 50.0% of answers can be acted on at probability 0.95 or more |
| bank_fails_within_two_years | forecast | 82.5% | 68.0% to 91.3% | 2.5% of answers can be acted on at probability 0.95 or more |
| detection_rule_technique | classify | 82.5% | 68.0% to 91.3% | 75.0% of answers can be acted on at probability 0.80 or more |
| disaster_damage_category | classify | 82.5% | 68.0% to 91.3% | 22.5% of answers can be acted on at probability 0.95 or more |
| food_product_industry_code | classify | 82.5% | 68.0% to 91.3% | 37.5% of answers can be acted on at probability 0.95 or more |
| grocery_shelf_category | classify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| industry_for_job_description | classify | 82.5% | 68.0% to 91.3% | 57.5% of answers can be acted on at probability 0.95 or more |
| injury_event_code | classify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| kitchen_inspection_item | classify | 82.5% | 68.0% to 91.3% | 37.5% of answers can be acted on at probability 0.95 or more |
| la_permit_type | classify | 82.5% | 68.0% to 91.3% | 70.0% of answers can be acted on at probability 0.90 or more |
| network_equipment_type | classify | 82.5% | 68.0% to 91.3% | 22.5% of answers can be acted on at probability 0.95 or more |
| next_version_number | classify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| patent_claim_parent | match | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| pesticide_restricted_use | classify | 82.5% | 68.0% to 91.3% | 2.5% of answers can be acted on at probability 0.85 or more |
| product_recalled_from_buyers | forecast | 82.5% | 68.0% to 91.3% | 17.5% of answers can be acted on at probability 0.90 or more |
| real_impossible_caller_id | verify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| support_same_question | match | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| tariff_ruling_code | classify | 82.5% | 68.0% to 91.3% | 7.5% of answers can be acted on at probability 0.90 or more |
| test_file_for_change | match | 82.5% | 68.0% to 91.3% | 60.0% of answers can be acted on at probability 0.80 or more |
| uk_tax_topic | classify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| vehicle_recall_component | classify | 82.5% | 68.0% to 91.3% | 82.5% of answers can be acted on at probability 0.90 or more |
| work_injury_nature | classify | 82.5% | 68.0% to 91.3% | 62.5% of answers can be acted on at probability 0.90 or more |
| advisory_is_duplicate | match | 85.0% | 70.9% to 92.9% | 7.5% of answers can be acted on at probability 0.95 or more |
| audit_finding_recommendation | match | 85.0% | 70.9% to 92.9% | 55.0% of answers can be acted on at probability 0.85 or more |
| bank_item_for_definition | match | 85.0% | 70.9% to 92.9% | 67.5% of answers can be acted on at probability 0.90 or more |
| bridge_falls_to_poor | forecast | 85.0% | 70.9% to 92.9% | 5.0% of answers can be acted on at probability 0.85 or more |
| charity_purpose | classify | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| citation_statement_check | verify | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| denied_claim_treatment_type | classify | 85.0% | 70.9% to 92.9% | 45.0% of answers can be acted on at probability 0.95 or more |
| device_recall_cause | classify | 85.0% | 70.9% to 92.9% | 60.0% of answers can be acted on at probability 0.90 or more |
| device_review_panel | classify | 85.0% | 70.9% to 92.9% | 20.0% of answers can be acted on at probability 0.95 or more |
| diff_matches_message | verify | 85.0% | 70.9% to 92.9% | 15.0% of answers can be acted on at probability 0.95 or more |
| drug_label_section | classify | 85.0% | 70.9% to 92.9% | 70.0% of answers can be acted on at probability 0.90 or more |
| import_code_industry | classify | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| journal_entry_account | match | 85.0% | 70.9% to 92.9% | 52.5% of answers can be acted on at probability 0.80 or more |
| largest_change_in_series | compute | 85.0% | 70.9% to 92.9% | 7.5% of answers can be acted on at probability 1.00 or more |
| line_item_tag | match | 85.0% | 70.9% to 92.9% | 60.0% of answers can be acted on at probability 0.85 or more |
| patent_ipc_class | classify | 85.0% | 70.9% to 92.9% | 2.5% of answers can be acted on at probability 0.95 or more |
| real_hospital_report_error | verify | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| real_typo_in_text | read | 85.0% | 70.9% to 92.9% | 82.5% of answers can be acted on at probability 0.85 or more |
| uk_occupation_code | match | 85.0% | 70.9% to 92.9% | 17.5% of answers can be acted on at probability 0.90 or more |
| union_election_tally | compute | 85.0% | 70.9% to 92.9% | 35.0% of answers can be acted on at probability 0.92 or more |
| vehicle_complaint_component | classify | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| xbrl_tag_for_definition | match | 85.0% | 70.9% to 92.9% | 67.5% of answers can be acted on at probability 0.80 or more |
| claim_vs_fed_paper | verify | 87.5% | 73.9% to 94.5% | no threshold reaches it |
| crash_form_check | verify | 87.5% | 73.9% to 94.5% | 2.5% of answers can be acted on at probability 0.95 or more |
| device_type_for_clearance | match | 87.5% | 73.9% to 94.5% | 60.0% of answers can be acted on at probability 0.85 or more |
| diagnosis_payment_category | classify | 87.5% | 73.9% to 94.5% | no threshold reaches it |
| flaky_test_or_not | classify | 87.5% | 73.9% to 94.5% | 7.5% of answers can be acted on at probability 0.85 or more |
| flood_alert_escalates | forecast | 87.5% | 73.9% to 94.5% | 5.0% of answers can be acted on at probability 0.80 or more |
| installed_version_affected | compute | 87.5% | 73.9% to 94.5% | 37.5% of answers can be acted on at probability 0.95 or more |
| inventory_entry_matches_flaw | verify | 87.5% | 73.9% to 94.5% | no threshold reaches it |
| issue_component | match | 87.5% | 73.9% to 94.5% | 80.0% of answers can be acted on at probability 0.70 or more |
| listing_answers_question | read | 87.5% | 73.9% to 94.5% | 10.0% of answers can be acted on at probability 1.00 or more |
| pension_funding_status | compute | 87.5% | 73.9% to 94.5% | no threshold reaches it |
| proxy_proposal_sponsor | classify | 87.5% | 73.9% to 94.5% | 75.0% of answers can be acted on at probability 0.80 or more |
| retracted_paper_field | classify | 87.5% | 73.9% to 94.5% | 7.5% of answers can be acted on at probability 0.95 or more |
| ruling_subject | match | 87.5% | 73.9% to 94.5% | 67.5% of answers can be acted on at probability 0.90 or more |
| same_product_listing | match | 87.5% | 73.9% to 94.5% | 15.0% of answers can be acted on at probability 0.95 or more |
| shipping_paper_matches_table | verify | 87.5% | 73.9% to 94.5% | no threshold reaches it |
| spec_cited_standard_listed | verify | 87.5% | 73.9% to 94.5% | no threshold reaches it |
| standard_for_title | match | 87.5% | 73.9% to 94.5% | 10.0% of answers can be acted on at probability 0.95 or more |
| support_request_queue | classify | 87.5% | 73.9% to 94.5% | 35.0% of answers can be acted on at probability 0.95 or more |
| trademark_class | classify | 87.5% | 73.9% to 94.5% | no threshold reaches it |
| attack_technique_of_act | classify | 90.0% | 76.9% to 96.0% | 60.0% of answers can be acted on at probability 0.90 or more |
| audit_finding_fix | match | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.80 or more |
| audit_questioned_costs | read | 90.0% | 76.9% to 96.0% | 52.5% of answers can be acted on at probability 0.95 or more |
| billing_code_description | match | 90.0% | 76.9% to 96.0% | 75.0% of answers can be acted on at probability 0.90 or more |
| breach_type | classify | 90.0% | 76.9% to 96.0% | 57.5% of answers can be acted on at probability 0.90 or more |
| claim_vs_fed_document | verify | 90.0% | 76.9% to 96.0% | 87.5% of answers can be acted on at probability 0.90 or more |
| claim_vs_sec_complaint | verify | 90.0% | 76.9% to 96.0% | 35.0% of answers can be acted on at probability 0.95 or more |
| command_does_what_is_asked | verify | 90.0% | 76.9% to 96.0% | 80.0% of answers can be acted on at probability 0.90 or more |
| conclusion_agrees | verify | 90.0% | 76.9% to 96.0% | 80.0% of answers can be acted on at probability 0.85 or more |
| diagnosis_code_lookup | match | 90.0% | 76.9% to 96.0% | 2.5% of answers can be acted on at probability 0.95 or more |
| function_description | match | 90.0% | 76.9% to 96.0% | 70.0% of answers can be acted on at probability 0.80 or more |
| immigration_petition_type | classify | 90.0% | 76.9% to 96.0% | 90.0% of answers can be acted on at probability 0.75 or more |
| licence_of_notice | match | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.80 or more |
| real_low_risk_claim | verify | 90.0% | 76.9% to 96.0% | no threshold reaches it |
| real_water_violation_value | verify | 90.0% | 76.9% to 96.0% | 52.5% of answers can be acted on at probability 0.95 or more |
| roll_call_result | compute | 90.0% | 76.9% to 96.0% | 20.0% of answers can be acted on at probability 1.00 or more |
| rule_action_type | classify | 90.0% | 76.9% to 96.0% | 47.5% of answers can be acted on at probability 0.95 or more |
| same_flaw_in_vendor_notice | match | 90.0% | 76.9% to 96.0% | 37.5% of answers can be acted on at probability 0.95 or more |
| small_business_award_agency | classify | 90.0% | 76.9% to 96.0% | no threshold reaches it |
| unsafe_product_risk | classify | 90.0% | 76.9% to 96.0% | 57.5% of answers can be acted on at probability 0.90 or more |
| works_tender_trade | classify | 90.0% | 76.9% to 96.0% | no threshold reaches it |
| allergen_statement_names | classify | 92.5% | 80.1% to 97.4% | 27.5% of answers can be acted on at probability 0.95 or more |
| appeal_reasoning_direction | read | 92.5% | 80.1% to 97.4% | 77.5% of answers can be acted on at probability 0.85 or more |
| canada_drug_schedule | classify | 92.5% | 80.1% to 97.4% | 2.5% of answers can be acted on at probability 0.95 or more |
| chain_proposal_type | classify | 92.5% | 80.1% to 97.4% | 82.5% of answers can be acted on at probability 0.90 or more |
| contract_clause_heading | match | 92.5% | 80.1% to 97.4% | 77.5% of answers can be acted on at probability 0.85 or more |
| control_behind_test | match | 92.5% | 80.1% to 97.4% | 75.0% of answers can be acted on at probability 0.80 or more |
| course_equivalent_at_other_college | match | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.70 or more |
| industry_code_match | match | 92.5% | 80.1% to 97.4% | 62.5% of answers can be acted on at probability 0.80 or more |
| p_value_for_statistic | compute | 92.5% | 80.1% to 97.4% | 65.0% of answers can be acted on at probability 0.75 or more |
| patent_claim_reference | verify | 92.5% | 80.1% to 97.4% | 75.0% of answers can be acted on at probability 0.85 or more |
| standard_drug_name_match | match | 92.5% | 80.1% to 97.4% | 47.5% of answers can be acted on at probability 0.95 or more |
| storm_event_type | classify | 92.5% | 80.1% to 97.4% | 82.5% of answers can be acted on at probability 0.85 or more |
| support_reply_match | match | 92.5% | 80.1% to 97.4% | no threshold reaches it |
| bdc_loan_marked_below_90 | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.95 or more |
| case_citation_check | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| contract_goods_works_services | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| defense_for_technique | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.70 or more |
| device_problem_code | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.65 or more |
| doj_case_topic | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.90 or more |
| electronics_shelf | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| fed_release_topic | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.75 or more |
| flaw_weakness_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| job_notice_matches_order | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| main_mesh_heading | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.20 or more |
| news_code_for_definition | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.75 or more |
| questioned_cost_amount | read | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.75 or more |
| recall_covers_vehicle | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.85 or more |
| recall_unit_check | read | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| retraction_reason | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.85 or more |
| rule_code_title | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.65 or more |
| statement_in_news_story | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.75 or more |
| task_from_another_job | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.75 or more |
| team_that_must_review | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.70 or more |
| unsafe_product_category | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.85 or more |
| advisory_names_fixed_version | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.70 or more |
| api_operation_for_task | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| bank_enforcement_type | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.85 or more |
| chain_vote_tally | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.90 or more |
| claim_vs_doj_release | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| claim_vs_prospectus | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| command_for_task | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.65 or more |
| contract_entry_matches_notice | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| contract_term_date_or_unstated | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.90 or more |
| discharge_within_limit | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.90 or more |
| effect_size_from_scores | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.65 or more |
| indicator_for_definition | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| plan_benefit_statement | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.90 or more |
| policy_wording_meaning | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| program_code_for_description | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| real_balance_sheet_mismatch | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.90 or more |
| regulation_heading_match | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.75 or more |
| release_that_has_the_change | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| setting_passes_audit | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.90 or more |
| vehicle_movement_before_crash | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| auction_bid_to_cover | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.65 or more |
| aviation_probable_cause | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.60 or more |
| claim_presented_date | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| claim_vs_medicines_alert | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| claim_vs_regulation | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| contract_silent_change | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.75 or more |
| cot_speculators_net_long | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| disaster_federal_share | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.75 or more |
| job_ad_answer_check | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| news_headline | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.75 or more |
| notice_issuing_agency | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.60 or more |
| notice_open_to_whom | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.75 or more |
| occupation_for_duties | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| organisation_name_match | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.25 or more |
| plan_cost_lookup | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| prospectus_section | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.75 or more |
| recall_reached_state | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |
| recall_record_answer | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| recall_same_defect_two_countries | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.65 or more |
| recalled_lot_match | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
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
