# Report card: gpt-6-luna (one step)

19783 test items, 495 task families. Accuracy **71.3%** (95% interval 70.7% to 71.9%). A call that failed counts as wrong (120).

| Measure | Value |
|---|---|
| Cost per 1,000 decisions | $0.035 |
| Response time, median / 95th percentile | 127 / 208 ms |
| Calibration error (0 is best) | 0.071 |
| Brier score (0 is best) | 0.379 |
| Share of decisions code can take at 5% error | 31.3% |

## Task families, weakest first

| Family | Needs | Accuracy | 95% interval | Acting at 5% error |
|---|---|---|---|---|
| civil_case_duration | forecast | 10.0% | 4.0% to 23.1% | no threshold reaches it |
| mine_penalty_after_contest | forecast | 10.0% | 4.0% to 23.1% | no threshold reaches it |
| access_request_outcome | forecast | 15.0% | 7.1% to 29.1% | 2.5% of answers can be acted on at probability 0.91 or more |
| issue_priority | classify | 15.0% | 7.1% to 29.1% | no threshold reaches it |
| issue_outcome | forecast | 20.0% | 10.5% to 34.8% | 2.5% of answers can be acted on at probability 0.99 or more |
| federal_withholding | compute | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| work_guarantee_owed | compute | 22.5% | 12.3% to 37.5% | 5.0% of answers can be acted on at probability 0.48 or more |
| aid_return_on_withdrawal | compute | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| broadband_funding_outcome | forecast | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| driver_hours_limit | compute | 25.0% | 14.2% to 40.2% | 7.5% of answers can be acted on at probability 0.66 or more |
| hospital_discharge_destination | forecast | 25.0% | 14.2% to 40.2% | 2.5% of answers can be acted on at probability 1.00 or more |
| per_diem_total | compute | 25.0% | 14.2% to 40.2% | 2.5% of answers can be acted on at probability 0.58 or more |
| premium_rebate_owed | compute | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| promotion_pay_rate | compute | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| sf_permit_expires | forecast | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| ambulance_call_outcome | forecast | 27.5% | 16.1% to 42.8% | 10.0% of answers can be acted on at probability 0.74 or more |
| comp_weekly_benefit | compute | 27.5% | 16.1% to 42.8% | 2.5% of answers can be acted on at probability 0.99 or more |
| generator_technology | classify | 27.5% | 16.1% to 42.8% | 7.5% of answers can be acted on at probability 0.89 or more |
| guideline_range | compute | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| retention_period | classify | 27.5% | 16.1% to 42.8% | 2.5% of answers can be acted on at probability 0.67 or more |
| trademark_maintenance_window | compute | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| cron_next_run | compute | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| fuel_stock_out_length | forecast | 30.0% | 18.1% to 45.4% | 2.5% of answers can be acted on at probability 0.83 or more |
| carrier_maintenance_measure | compute | 32.5% | 20.1% to 48.0% | 5.0% of answers can be acted on at probability 0.48 or more |
| mixture_skin_hazard | compute | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| planned_retirement_kept | forecast | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| transfer_stay_payment | compute | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| flight_arrives_late | forecast | 35.0% | 22.1% to 50.5% | 15.0% of answers can be acted on at probability 0.67 or more |
| mine_penalty_amount | compute | 35.0% | 22.1% to 50.5% | no threshold reaches it |
| real_filing_error_term | compute | 35.0% | 22.1% to 50.5% | 2.5% of answers can be acted on at probability 0.95 or more |
| appeal_deadline | compute | 37.5% | 24.2% to 53.0% | 5.0% of answers can be acted on at probability 0.84 or more |
| dam_hazard_class | classify | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| depreciation_deduction | compute | 37.5% | 24.2% to 53.0% | 2.5% of answers can be acted on at probability 0.72 or more |
| device_cleared_within_90_days | forecast | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| payroll_tax_check | compute | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| route_origin_validity | compute | 37.5% | 24.2% to 53.0% | 5.0% of answers can be acted on at probability 0.80 or more |
| type_a_program_count | compute | 37.5% | 24.2% to 53.0% | 7.5% of answers can be acted on at probability 0.59 or more |
| auction_bid_to_cover | compute | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| broadcast_complaint_upheld | forecast | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| electricity_bill_amount | compute | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| import_duty_due | compute | 40.0% | 26.3% to 55.4% | 22.5% of answers can be acted on at probability 0.86 or more |
| nyc_housing_violation_class | classify | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| order_line_later_credited | forecast | 40.0% | 26.3% to 55.4% | 7.5% of answers can be acted on at probability 0.96 or more |
| readmission_penalty_next_year | forecast | 40.0% | 26.3% to 55.4% | 2.5% of answers can be acted on at probability 0.92 or more |
| return_request_decision | compute | 40.0% | 26.3% to 55.4% | 2.5% of answers can be acted on at probability 0.89 or more |
| spreadsheet_formula_result | compute | 40.0% | 26.3% to 55.4% | 10.0% of answers can be acted on at probability 0.95 or more |
| uk_product_risk_level | classify | 40.0% | 26.3% to 55.4% | 2.5% of answers can be acted on at probability 1.00 or more |
| copyright_renewed | forecast | 42.5% | 28.5% to 57.8% | 2.5% of answers can be acted on at probability 0.51 or more |
| curriculum_aim_year | classify | 42.5% | 28.5% to 57.8% | 2.5% of answers can be acted on at probability 0.91 or more |
| household_premium | compute | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| income_tax_on_wages | compute | 42.5% | 28.5% to 57.8% | 12.5% of answers can be acted on at probability 0.58 or more |
| invoice_paid_late | forecast | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| nursing_hours_standard | compute | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| petition_support | forecast | 42.5% | 28.5% to 57.8% | 10.0% of answers can be acted on at probability 0.64 or more |
| planned_generator_outcome | forecast | 42.5% | 28.5% to 57.8% | 5.0% of answers can be acted on at probability 0.76 or more |
| real_ad_running_total | verify | 42.5% | 28.5% to 57.8% | 2.5% of answers can be acted on at probability 1.00 or more |
| real_specimen_coordinate_error | verify | 42.5% | 28.5% to 57.8% | 5.0% of answers can be acted on at probability 1.00 or more |
| rule_significance | classify | 42.5% | 28.5% to 57.8% | 5.0% of answers can be acted on at probability 0.94 or more |
| snap_benefit_amount | compute | 42.5% | 28.5% to 57.8% | 15.0% of answers can be acted on at probability 0.96 or more |
| vendor_fix_shipped | forecast | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| change_inside_window | compute | 45.0% | 30.7% to 60.2% | 2.5% of answers can be acted on at probability 0.91 or more |
| complaint_leads_to_notice | forecast | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| control_chart_signal | compute | 45.0% | 30.7% to 60.2% | 7.5% of answers can be acted on at probability 0.77 or more |
| meeting_local_time | compute | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| next_hop_for_address | compute | 45.0% | 30.7% to 60.2% | 5.0% of answers can be acted on at probability 1.00 or more |
| phone_number_type | classify | 45.0% | 30.7% to 60.2% | 32.5% of answers can be acted on at probability 0.81 or more |
| real_benefit_payment_error | compute | 45.0% | 30.7% to 60.2% | 15.0% of answers can be acted on at probability 0.78 or more |
| retailer_gone_in_three_years | forecast | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| access_request_institution | classify | 47.5% | 32.9% to 62.5% | 10.0% of answers can be acted on at probability 1.00 or more |
| cattle_average_price_check | compute | 47.5% | 32.9% to 62.5% | 2.5% of answers can be acted on at probability 1.00 or more |
| coursework_reaches_pass | compute | 47.5% | 32.9% to 62.5% | 5.0% of answers can be acted on at probability 0.64 or more |
| drug_protection_in_force | compute | 47.5% | 32.9% to 62.5% | 20.0% of answers can be acted on at probability 0.66 or more |
| england_next_inspection_grade | forecast | 47.5% | 32.9% to 62.5% | 7.5% of answers can be acted on at probability 0.83 or more |
| greenhouse_reporting_first_exit | compute | 47.5% | 32.9% to 62.5% | 12.5% of answers can be acted on at probability 0.91 or more |
| irish_planning_refused | forecast | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| learner_course_result | forecast | 47.5% | 32.9% to 62.5% | 2.5% of answers can be acted on at probability 0.79 or more |
| lei_checksum | compute | 47.5% | 32.9% to 62.5% | 2.5% of answers can be acted on at probability 0.86 or more |
| medicare_claim_improper | forecast | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| mot_worst_defect | classify | 47.5% | 32.9% to 62.5% | 20.0% of answers can be acted on at probability 0.74 or more |
| orphan_designation_dropped | forecast | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| real_retail_barcode_check_digit | compute | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| sentence_vs_guideline_range | forecast | 47.5% | 32.9% to 62.5% | 2.5% of answers can be acted on at probability 0.99 or more |
| aircraft_defect_comes_back | forecast | 50.0% | 35.2% to 64.8% | 2.5% of answers can be acted on at probability 1.00 or more |
| call_time_allowed | compute | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| card_merchant_category | classify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| civil_case_ending | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| complaint_raises_standard | classify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| drug_recall_severity | classify | 50.0% | 35.2% to 64.8% | 2.5% of answers can be acted on at probability 0.93 or more |
| eu_corrigendum_reading | verify | 50.0% | 35.2% to 64.8% | 5.0% of answers can be acted on at probability 0.96 or more |
| fix_belongs_on_stable | classify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| flaw_attack_automatable | classify | 50.0% | 35.2% to 64.8% | 2.5% of answers can be acted on at probability 0.96 or more |
| fridge_energy_limit_check | compute | 50.0% | 35.2% to 64.8% | 2.5% of answers can be acted on at probability 0.99 or more |
| nyc_construction_violation_class | classify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| protein_structure_class | classify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| proxy_vote_cast | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| real_college_figure_corrected | verify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| real_recall_device_identifier | compute | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| renewable_project_decision | forecast | 50.0% | 35.2% to 64.8% | 2.5% of answers can be acted on at probability 0.60 or more |
| sba_loan_charged_off | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| sql_query_result | compute | 50.0% | 35.2% to 64.8% | 20.0% of answers can be acted on at probability 0.95 or more |
| yield_curve_inverted | compute | 50.0% | 35.2% to 64.8% | 35.0% of answers can be acted on at probability 0.99 or more |
| aviation_accident_event | classify | 52.5% | 37.5% to 67.1% | 7.5% of answers can be acted on at probability 1.00 or more |
| care_grade_next_inspection | forecast | 52.5% | 37.5% to 67.1% | 17.5% of answers can be acted on at probability 0.97 or more |
| cheapest_shop_for_quantity | compute | 52.5% | 37.5% to 67.1% | 20.0% of answers can be acted on at probability 0.77 or more |
| cleared_device_later_recalled | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| commit_later_reverted | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| company_sector_from_name | classify | 52.5% | 37.5% to 67.1% | 2.5% of answers can be acted on at probability 1.00 or more |
| denied_claim_overturned | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| engine_audit_decision | compute | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| food_recall_severity | classify | 52.5% | 37.5% to 67.1% | 2.5% of answers can be acted on at probability 0.99 or more |
| kitchen_reinspection_grade | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| la_inspection_result | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| outbreak_cause | forecast | 52.5% | 37.5% to 67.1% | 20.0% of answers can be acted on at probability 0.81 or more |
| p_value_for_statistic | compute | 52.5% | 37.5% to 67.1% | 7.5% of answers can be acted on at probability 0.83 or more |
| paper_later_retracted | forecast | 52.5% | 37.5% to 67.1% | 2.5% of answers can be acted on at probability 0.98 or more |
| pesticide_signal_word | classify | 52.5% | 37.5% to 67.1% | 12.5% of answers can be acted on at probability 0.84 or more |
| petition_accepted | classify | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| pupil_mistake | compute | 52.5% | 37.5% to 67.1% | 12.5% of answers can be acted on at probability 0.82 or more |
| retail_barcode_check_digit | compute | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| rule_on_schedule | forecast | 52.5% | 37.5% to 67.1% | 5.0% of answers can be acted on at probability 0.97 or more |
| vacancy_cancelled | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| amendment_applied | verify | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| audit_finding_repeats | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| diagnosis_age_conflict | classify | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 0.99 or more |
| factory_output_next_month | forecast | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 0.69 or more |
| flaw_exploited_later | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| flight_times_wrong_entry | verify | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 0.61 or more |
| irish_planning_appeal | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| licences_fit_together | classify | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 0.98 or more |
| member_cost_share | compute | 55.0% | 39.8% to 69.3% | 25.0% of answers can be acted on at probability 0.55 or more |
| pull_request_merged | forecast | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 0.51 or more |
| spill_case_open_after_year | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| audit_finding_category | classify | 57.5% | 42.2% to 71.5% | 7.5% of answers can be acted on at probability 0.98 or more |
| calgary_discretionary_use | classify | 57.5% | 42.2% to 71.5% | 5.0% of answers can be acted on at probability 0.93 or more |
| civil_judgment_winner | forecast | 57.5% | 42.2% to 71.5% | 7.5% of answers can be acted on at probability 0.52 or more |
| cvss_score_matches_vector | compute | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| employment_claim_type | classify | 57.5% | 42.2% to 71.5% | 32.5% of answers can be acted on at probability 0.95 or more |
| faulty_file | match | 57.5% | 42.2% to 71.5% | 37.5% of answers can be acted on at probability 0.96 or more |
| kitchen_score_check | compute | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| log_level | classify | 57.5% | 42.2% to 71.5% | 5.0% of answers can be acted on at probability 0.97 or more |
| migration_before_or_after_deploy | classify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| money_fund_holding_category | classify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| outbreak_over_two_weeks | forecast | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| pack_total_active_ingredient | compute | 57.5% | 42.2% to 71.5% | 20.0% of answers can be acted on at probability 0.87 or more |
| pay_gap_report_late | forecast | 57.5% | 42.2% to 71.5% | 2.5% of answers can be acted on at probability 0.65 or more |
| sale_still_on_next_month | forecast | 57.5% | 42.2% to 71.5% | 2.5% of answers can be acted on at probability 0.71 or more |
| vendor_severity_rating | classify | 57.5% | 42.2% to 71.5% | 12.5% of answers can be acted on at probability 0.72 or more |
| was_price_allowed | compute | 57.5% | 42.2% to 71.5% | 7.5% of answers can be acted on at probability 0.97 or more |
| citation_reduced_on_appeal | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| cot_open_interest_check | compute | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| country_income_group | classify | 60.0% | 44.6% to 73.7% | 57.5% of answers can be acted on at probability 0.95 or more |
| customs_entry_missing_fact | read | 60.0% | 44.6% to 73.7% | 2.5% of answers can be acted on at probability 0.97 or more |
| exception_to_raise | classify | 60.0% | 44.6% to 73.7% | 17.5% of answers can be acted on at probability 1.00 or more |
| federal_job_grade | classify | 60.0% | 44.6% to 73.7% | 7.5% of answers can be acted on at probability 0.98 or more |
| flood_building_payment | compute | 60.0% | 44.6% to 73.7% | 7.5% of answers can be acted on at probability 1.00 or more |
| house_sale_price_band | forecast | 60.0% | 44.6% to 73.7% | 15.0% of answers can be acted on at probability 0.98 or more |
| insurance_complaint_moved_insurer | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| mine_injury_severity | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| prevailing_wage_level | compute | 60.0% | 44.6% to 73.7% | 50.0% of answers can be acted on at probability 0.49 or more |
| qualification_subject_area | classify | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| support_request_closed | forecast | 60.0% | 44.6% to 73.7% | 20.0% of answers can be acted on at probability 0.87 or more |
| audit_material_weakness | classify | 62.5% | 47.0% to 75.8% | 10.0% of answers can be acted on at probability 0.71 or more |
| commit_change_type | classify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| complaint_program | classify | 62.5% | 47.0% to 75.8% | 12.5% of answers can be acted on at probability 0.98 or more |
| flaw_severity | classify | 62.5% | 47.0% to 75.8% | 2.5% of answers can be acted on at probability 0.90 or more |
| licence_category | classify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| opinion_role | classify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| real_low_risk_claim | verify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| real_percent_error | compute | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| recall_refund_or_fix | forecast | 62.5% | 47.0% to 75.8% | 25.0% of answers can be acted on at probability 0.83 or more |
| record_disposal_due | compute | 62.5% | 47.0% to 75.8% | 10.0% of answers can be acted on at probability 0.95 or more |
| residue_presumptive_violation | classify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| sba_guarantee_within_cap | compute | 62.5% | 47.0% to 75.8% | 7.5% of answers can be acted on at probability 1.00 or more |
| story_filed_under_topic | classify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| unhealthy_air_next_day | forecast | 62.5% | 47.0% to 75.8% | 15.0% of answers can be acted on at probability 0.93 or more |
| water_limit_exceeded_again | forecast | 62.5% | 47.0% to 75.8% | 7.5% of answers can be acted on at probability 0.91 or more |
| citation_class | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| commit_that_caused_bug | match | 65.0% | 49.5% to 77.9% | 17.5% of answers can be acted on at probability 1.00 or more |
| crash_worst_injury | forecast | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| dangerous_goods_segregation | verify | 65.0% | 49.5% to 77.9% | 25.0% of answers can be acted on at probability 0.85 or more |
| federal_purchase_category | classify | 65.0% | 49.5% to 77.9% | 22.5% of answers can be acted on at probability 0.96 or more |
| fresh_item_runs_out_tomorrow | forecast | 65.0% | 49.5% to 77.9% | 5.0% of answers can be acted on at probability 0.85 or more |
| fund_holding_asset_class | classify | 65.0% | 49.5% to 77.9% | 55.0% of answers can be acted on at probability 0.70 or more |
| kitchen_next_inspection | forecast | 65.0% | 49.5% to 77.9% | 22.5% of answers can be acted on at probability 0.81 or more |
| mot_fails_next_year | forecast | 65.0% | 49.5% to 77.9% | 2.5% of answers can be acted on at probability 0.76 or more |
| organic_residue_limit | compute | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| paediatric_study_waived | forecast | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| pay_falls_below_minimum | compute | 65.0% | 49.5% to 77.9% | 15.0% of answers can be acted on at probability 0.49 or more |
| payment_application | compute | 65.0% | 49.5% to 77.9% | 57.5% of answers can be acted on at probability 0.70 or more |
| readmission_measures_counted | compute | 65.0% | 49.5% to 77.9% | 20.0% of answers can be acted on at probability 0.70 or more |
| sanctions_alias_match | match | 65.0% | 49.5% to 77.9% | 7.5% of answers can be acted on at probability 1.00 or more |
| school_admissions_decision | classify | 65.0% | 49.5% to 77.9% | 50.0% of answers can be acted on at probability 0.74 or more |
| split_purchase | compute | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| tariff_ruling_chapter | classify | 65.0% | 49.5% to 77.9% | 12.5% of answers can be acted on at probability 1.00 or more |
| truck_out_of_service | classify | 65.0% | 49.5% to 77.9% | 2.5% of answers can be acted on at probability 1.00 or more |
| veterans_appeal_granted | forecast | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| xbrl_debit_or_credit | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| aircraft_defect_system | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| caller_number_reported_again | forecast | 67.5% | 52.0% to 79.9% | 12.5% of answers can be acted on at probability 0.93 or more |
| citizen_request_type | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| college_closes_within_three_years | forecast | 67.5% | 52.0% to 79.9% | 32.5% of answers can be acted on at probability 0.91 or more |
| discharge_reportable_noncompliance | compute | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| fed_document_type | classify | 67.5% | 52.0% to 79.9% | 35.0% of answers can be acted on at probability 0.96 or more |
| filing_which_figure_is_wrong | compute | 67.5% | 52.0% to 79.9% | 2.5% of answers can be acted on at probability 0.85 or more |
| flood_claim_paid | forecast | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| function_was_altered | verify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| mine_accident_class | classify | 67.5% | 52.0% to 79.9% | 30.0% of answers can be acted on at probability 0.96 or more |
| preprint_subject | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| rule_dropped | forecast | 67.5% | 52.0% to 79.9% | 32.5% of answers can be acted on at probability 0.94 or more |
| snap_budget_correct | verify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| spec_division | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| air_quality_category | compute | 70.0% | 54.6% to 81.9% | 42.5% of answers can be acted on at probability 0.87 or more |
| bill_policy_area | classify | 70.0% | 54.6% to 81.9% | 65.0% of answers can be acted on at probability 0.98 or more |
| commit_introduced_bug | forecast | 70.0% | 54.6% to 81.9% | 2.5% of answers can be acted on at probability 0.84 or more |
| curriculum_aim_builds_on | match | 70.0% | 54.6% to 81.9% | 60.0% of answers can be acted on at probability 0.68 or more |
| device_incident_outcome | classify | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| device_recall_severity | classify | 70.0% | 54.6% to 81.9% | 15.0% of answers can be acted on at probability 0.97 or more |
| device_risk_class | classify | 70.0% | 54.6% to 81.9% | 15.0% of answers can be acted on at probability 0.88 or more |
| diagnosis_severity_level | classify | 70.0% | 54.6% to 81.9% | 57.5% of answers can be acted on at probability 0.57 or more |
| fuel_runs_out_next_week | forecast | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| invoice_line_check | compute | 70.0% | 54.6% to 81.9% | 15.0% of answers can be acted on at probability 1.00 or more |
| pesticide_product_type | classify | 70.0% | 54.6% to 81.9% | 32.5% of answers can be acted on at probability 1.00 or more |
| product_recalled_from_buyers | forecast | 70.0% | 54.6% to 81.9% | 42.5% of answers can be acted on at probability 0.82 or more |
| real_barcode_error | compute | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| real_bug_still_in_code | verify | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| real_corrected_wording | verify | 70.0% | 54.6% to 81.9% | 10.0% of answers can be acted on at probability 0.97 or more |
| study_type | classify | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| which_version_is_fixed | verify | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| charity_purpose | classify | 72.5% | 57.2% to 83.9% | 65.0% of answers can be acted on at probability 0.78 or more |
| course_funding_type | classify | 72.5% | 57.2% to 83.9% | 17.5% of answers can be acted on at probability 0.99 or more |
| document_kind | classify | 72.5% | 57.2% to 83.9% | 65.0% of answers can be acted on at probability 0.95 or more |
| federal_job_series | classify | 72.5% | 57.2% to 83.9% | 65.0% of answers can be acted on at probability 0.87 or more |
| firewall_lets_through | compute | 72.5% | 57.2% to 83.9% | 32.5% of answers can be acted on at probability 0.98 or more |
| france_recall_category | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| fund_fee_table_check | compute | 72.5% | 57.2% to 83.9% | 55.0% of answers can be acted on at probability 1.00 or more |
| grant_activity_category | classify | 72.5% | 57.2% to 83.9% | 67.5% of answers can be acted on at probability 0.78 or more |
| incident_report_on_time | compute | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| industry_of_product | classify | 72.5% | 57.2% to 83.9% | 20.0% of answers can be acted on at probability 0.94 or more |
| job_training_level | classify | 72.5% | 57.2% to 83.9% | 20.0% of answers can be acted on at probability 0.76 or more |
| line_item_statement | classify | 72.5% | 57.2% to 83.9% | 15.0% of answers can be acted on at probability 1.00 or more |
| museum_object_class | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| real_pay_gap_contradiction | verify | 72.5% | 57.2% to 83.9% | 2.5% of answers can be acted on at probability 1.00 or more |
| tariff_heading | match | 72.5% | 57.2% to 83.9% | 70.0% of answers can be acted on at probability 0.78 or more |
| violation_severity_class | classify | 72.5% | 57.2% to 83.9% | 5.0% of answers can be acted on at probability 0.92 or more |
| alternate_airport_needed | compute | 75.0% | 59.8% to 85.8% | 12.5% of answers can be acted on at probability 0.99 or more |
| audit_finding_part | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| brand_reported_again | forecast | 75.0% | 59.8% to 85.8% | 17.5% of answers can be acted on at probability 0.87 or more |
| chain_proposal_outcome | forecast | 75.0% | 59.8% to 85.8% | 10.0% of answers can be acted on at probability 0.83 or more |
| funding_request_adds_up | verify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| hazard_label_check | verify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| log_line_source | match | 75.0% | 59.8% to 85.8% | 37.5% of answers can be acted on at probability 0.84 or more |
| mp_interest_category | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| nserc_evaluation_group | classify | 75.0% | 59.8% to 85.8% | 30.0% of answers can be acted on at probability 0.93 or more |
| occupation_for_job_description | match | 75.0% | 59.8% to 85.8% | 62.5% of answers can be acted on at probability 0.94 or more |
| payment_account_code | match | 75.0% | 59.8% to 85.8% | 57.5% of answers can be acted on at probability 0.93 or more |
| pension_funding_status | compute | 75.0% | 59.8% to 85.8% | 22.5% of answers can be acted on at probability 0.98 or more |
| percent_total_missing | read | 75.0% | 59.8% to 85.8% | 20.0% of answers can be acted on at probability 0.85 or more |
| private_issuer_industry | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| referee_verdict | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| research_award_directorate | classify | 75.0% | 59.8% to 85.8% | 55.0% of answers can be acted on at probability 0.96 or more |
| us_school_closes_next_year | forecast | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| workflow_starts | compute | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| bank_highest_capital_ratio | compute | 77.5% | 62.5% to 87.7% | 70.0% of answers can be acted on at probability 0.62 or more |
| bridge_summary_checks | compute | 77.5% | 62.5% to 87.7% | 52.5% of answers can be acted on at probability 0.80 or more |
| change_is_on_branch | compute | 77.5% | 62.5% to 87.7% | 35.0% of answers can be acted on at probability 0.89 or more |
| cited_authority | match | 77.5% | 62.5% to 87.7% | 57.5% of answers can be acted on at probability 0.87 or more |
| energy_report_adds_up | compute | 77.5% | 62.5% to 87.7% | 65.0% of answers can be acted on at probability 0.94 or more |
| essential_skill | match | 77.5% | 62.5% to 87.7% | 35.0% of answers can be acted on at probability 0.99 or more |
| exempt_return_form | classify | 77.5% | 62.5% to 87.7% | 65.0% of answers can be acted on at probability 0.73 or more |
| flaw_access_needed | classify | 77.5% | 62.5% to 87.7% | 62.5% of answers can be acted on at probability 0.91 or more |
| injured_body_part | read | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| issue_team | classify | 77.5% | 62.5% to 87.7% | 42.5% of answers can be acted on at probability 0.99 or more |
| largest_change_in_series | compute | 77.5% | 62.5% to 87.7% | 65.0% of answers can be acted on at probability 0.77 or more |
| network_equipment_type | classify | 77.5% | 62.5% to 87.7% | 70.0% of answers can be acted on at probability 0.67 or more |
| patent_ipc_class | classify | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| principal_diagnosis_edit | classify | 77.5% | 62.5% to 87.7% | 5.0% of answers can be acted on at probability 0.91 or more |
| procedure_code_from_table | read | 77.5% | 62.5% to 87.7% | 57.5% of answers can be acted on at probability 0.93 or more |
| question_department | classify | 77.5% | 62.5% to 87.7% | 32.5% of answers can be acted on at probability 0.97 or more |
| spec_dual_units_check | compute | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| uk_occupation_code | match | 77.5% | 62.5% to 87.7% | 65.0% of answers can be acted on at probability 0.68 or more |
| complaint_product | classify | 78.3% | 58.1% to 90.3% | 60.9% of answers can be acted on at probability 0.85 or more |
| api_error_status | classify | 80.0% | 65.2% to 89.5% | 52.5% of answers can be acted on at probability 0.95 or more |
| arrival_weather_turns_low | forecast | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| audit_finding_requirement | classify | 80.0% | 65.2% to 89.5% | 72.5% of answers can be acted on at probability 1.00 or more |
| bank_item_for_definition | match | 80.0% | 65.2% to 89.5% | 77.5% of answers can be acted on at probability 0.80 or more |
| kitchen_closed_by_inspector | classify | 80.0% | 65.2% to 89.5% | 72.5% of answers can be acted on at probability 0.87 or more |
| kitchen_inspection_item | classify | 80.0% | 65.2% to 89.5% | 65.0% of answers can be acted on at probability 0.94 or more |
| rail_accident_cause | classify | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| real_qualification_credit_mismatch | compute | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| small_business_award_agency | classify | 80.0% | 65.2% to 89.5% | 10.0% of answers can be acted on at probability 1.00 or more |
| support_case_type | classify | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| test_file_for_change | match | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| work_injury_cause | classify | 80.0% | 65.2% to 89.5% | 60.0% of answers can be acted on at probability 0.85 or more |
| bridge_falls_to_poor | forecast | 82.5% | 68.0% to 91.3% | 52.5% of answers can be acted on at probability 0.76 or more |
| correction_by_publisher | classify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| defense_for_technique | match | 82.5% | 68.0% to 91.3% | 75.0% of answers can be acted on at probability 0.92 or more |
| device_review_panel | classify | 82.5% | 68.0% to 91.3% | 55.0% of answers can be acted on at probability 0.89 or more |
| disaster_damage_category | classify | 82.5% | 68.0% to 91.3% | 57.5% of answers can be acted on at probability 0.87 or more |
| entity_other_name_match | match | 82.5% | 68.0% to 91.3% | 55.0% of answers can be acted on at probability 0.91 or more |
| filing_totals_check | compute | 82.5% | 68.0% to 91.3% | 65.0% of answers can be acted on at probability 0.98 or more |
| flood_claim_dates_conflict | compute | 82.5% | 68.0% to 91.3% | 70.0% of answers can be acted on at probability 0.57 or more |
| insider_transaction_code | classify | 82.5% | 68.0% to 91.3% | 57.5% of answers can be acted on at probability 0.99 or more |
| issue_type | classify | 82.5% | 68.0% to 91.3% | 72.5% of answers can be acted on at probability 0.97 or more |
| journal_entry_account | match | 82.5% | 68.0% to 91.3% | 62.5% of answers can be acted on at probability 0.73 or more |
| merge_company_records | match | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| next_version_number | classify | 82.5% | 68.0% to 91.3% | 57.5% of answers can be acted on at probability 0.92 or more |
| nih_institute | classify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| political_ad_report_on_time | compute | 82.5% | 68.0% to 91.3% | 75.0% of answers can be acted on at probability 0.55 or more |
| proxy_proposal_sponsor | classify | 82.5% | 68.0% to 91.3% | 30.0% of answers can be acted on at probability 0.88 or more |
| real_cfr_amendment_error | verify | 82.5% | 68.0% to 91.3% | 57.5% of answers can be acted on at probability 0.97 or more |
| real_type_a_threshold | verify | 82.5% | 68.0% to 91.3% | 75.0% of answers can be acted on at probability 0.86 or more |
| retracted_paper_field | classify | 82.5% | 68.0% to 91.3% | 30.0% of answers can be acted on at probability 1.00 or more |
| spec_cited_standard_listed | verify | 82.5% | 68.0% to 91.3% | 40.0% of answers can be acted on at probability 0.98 or more |
| standard_for_title | match | 82.5% | 68.0% to 91.3% | 67.5% of answers can be acted on at probability 0.60 or more |
| work_injury_nature | classify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| advisory_is_duplicate | match | 85.0% | 70.9% to 92.9% | 77.5% of answers can be acted on at probability 0.96 or more |
| apprenticeship_for_duties | match | 85.0% | 70.9% to 92.9% | 75.0% of answers can be acted on at probability 0.89 or more |
| breach_data_location | classify | 85.0% | 70.9% to 92.9% | 72.5% of answers can be acted on at probability 0.88 or more |
| capital_or_operating | classify | 85.0% | 70.9% to 92.9% | 72.5% of answers can be acted on at probability 0.62 or more |
| chain_proposal_type | classify | 85.0% | 70.9% to 92.9% | 82.5% of answers can be acted on at probability 0.85 or more |
| crash_form_check | verify | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| diagnosis_payment_category | classify | 85.0% | 70.9% to 92.9% | 70.0% of answers can be acted on at probability 0.86 or more |
| effect_size_from_scores | compute | 85.0% | 70.9% to 92.9% | 80.0% of answers can be acted on at probability 0.56 or more |
| enrolment_table_adds_up | verify | 85.0% | 70.9% to 92.9% | 65.0% of answers can be acted on at probability 0.93 or more |
| flood_alert_escalates | forecast | 85.0% | 70.9% to 92.9% | 2.5% of answers can be acted on at probability 0.96 or more |
| la_permit_type | classify | 85.0% | 70.9% to 92.9% | 62.5% of answers can be acted on at probability 0.96 or more |
| nonprofit_return_check | compute | 85.0% | 70.9% to 92.9% | 85.0% of answers can be acted on at probability 0.99 or more |
| pesticide_restricted_use | classify | 85.0% | 70.9% to 92.9% | 82.5% of answers can be acted on at probability 0.60 or more |
| real_ballot_total_wrong | verify | 85.0% | 70.9% to 92.9% | 20.0% of answers can be acted on at probability 1.00 or more |
| real_hospital_report_error | verify | 85.0% | 70.9% to 92.9% | 75.0% of answers can be acted on at probability 0.81 or more |
| real_travel_claim_total | compute | 85.0% | 70.9% to 92.9% | 72.5% of answers can be acted on at probability 0.84 or more |
| rental_building_audit_tier | compute | 85.0% | 70.9% to 92.9% | 62.5% of answers can be acted on at probability 0.44 or more |
| support_next_step | compute | 85.0% | 70.9% to 92.9% | 55.0% of answers can be acted on at probability 0.78 or more |
| support_same_question | match | 85.0% | 70.9% to 92.9% | 75.0% of answers can be acted on at probability 0.70 or more |
| tariff_ruling_code | classify | 85.0% | 70.9% to 92.9% | 50.0% of answers can be acted on at probability 0.91 or more |
| tests_catch_the_bug | compute | 85.0% | 70.9% to 92.9% | 62.5% of answers can be acted on at probability 0.97 or more |
| trademark_class | classify | 85.0% | 70.9% to 92.9% | 70.0% of answers can be acted on at probability 0.99 or more |
| trademark_disclaimer | classify | 85.0% | 70.9% to 92.9% | 70.0% of answers can be acted on at probability 0.57 or more |
| uk_tax_topic | classify | 85.0% | 70.9% to 92.9% | 70.0% of answers can be acted on at probability 0.99 or more |
| unsafe_product_risk | classify | 85.0% | 70.9% to 92.9% | 85.0% of answers can be acted on at probability 0.99 or more |
| assessment_ratio_check | compute | 87.5% | 73.9% to 94.5% | 27.5% of answers can be acted on at probability 0.99 or more |
| audit_finding_fix | match | 87.5% | 73.9% to 94.5% | 77.5% of answers can be acted on at probability 0.92 or more |
| detection_rule_technique | classify | 87.5% | 73.9% to 94.5% | 80.0% of answers can be acted on at probability 0.90 or more |
| device_type_for_clearance | match | 87.5% | 73.9% to 94.5% | 77.5% of answers can be acted on at probability 0.84 or more |
| drug_label_section | classify | 87.5% | 73.9% to 94.5% | 65.0% of answers can be acted on at probability 0.97 or more |
| file_survives_commands | compute | 87.5% | 73.9% to 94.5% | 25.0% of answers can be acted on at probability 1.00 or more |
| function_description | match | 87.5% | 73.9% to 94.5% | 80.0% of answers can be acted on at probability 0.80 or more |
| grain_contract_spec | verify | 87.5% | 73.9% to 94.5% | 77.5% of answers can be acted on at probability 0.52 or more |
| grocery_shelf_category | classify | 87.5% | 73.9% to 94.5% | 77.5% of answers can be acted on at probability 0.96 or more |
| industry_for_job_description | classify | 87.5% | 73.9% to 94.5% | 85.0% of answers can be acted on at probability 0.85 or more |
| injury_event_code | classify | 87.5% | 73.9% to 94.5% | 85.0% of answers can be acted on at probability 0.84 or more |
| issue_component | match | 87.5% | 73.9% to 94.5% | 87.5% of answers can be acted on at probability 0.63 or more |
| licence_of_notice | match | 87.5% | 73.9% to 94.5% | 87.5% of answers can be acted on at probability 0.53 or more |
| line_item_tag | match | 87.5% | 73.9% to 94.5% | 80.0% of answers can be acted on at probability 0.78 or more |
| new_drug_application_type | classify | 87.5% | 73.9% to 94.5% | 32.5% of answers can be acted on at probability 0.89 or more |
| real_spec_unit_mismatch | compute | 87.5% | 73.9% to 94.5% | 60.0% of answers can be acted on at probability 0.97 or more |
| same_product_listing | match | 87.5% | 73.9% to 94.5% | 80.0% of answers can be acted on at probability 0.72 or more |
| short_interest_percent_check | compute | 87.5% | 73.9% to 94.5% | no threshold reaches it |
| study_evidence_tier | compute | 87.5% | 73.9% to 94.5% | 85.0% of answers can be acted on at probability 0.66 or more |
| support_request_moved | classify | 87.5% | 73.9% to 94.5% | 50.0% of answers can be acted on at probability 0.85 or more |
| task_from_another_job | verify | 87.5% | 73.9% to 94.5% | 80.0% of answers can be acted on at probability 0.64 or more |
| vehicle_complaint_component | classify | 87.5% | 73.9% to 94.5% | 65.0% of answers can be acted on at probability 0.99 or more |
| vehicle_recall_component | classify | 87.5% | 73.9% to 94.5% | 85.0% of answers can be acted on at probability 0.71 or more |
| audit_finding_recommendation | match | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.66 or more |
| bank_fails_within_two_years | forecast | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.86 or more |
| canada_drug_schedule | classify | 90.0% | 76.9% to 96.0% | 82.5% of answers can be acted on at probability 0.78 or more |
| command_does_what_is_asked | verify | 90.0% | 76.9% to 96.0% | no threshold reaches it |
| course_equivalent_at_other_college | match | 90.0% | 76.9% to 96.0% | 87.5% of answers can be acted on at probability 0.75 or more |
| denied_claim_treatment_type | classify | 90.0% | 76.9% to 96.0% | no threshold reaches it |
| device_recall_cause | classify | 90.0% | 76.9% to 96.0% | no threshold reaches it |
| disaster_federal_share | compute | 90.0% | 76.9% to 96.0% | 90.0% of answers can be acted on at probability 0.84 or more |
| fed_release_topic | classify | 90.0% | 76.9% to 96.0% | 75.0% of answers can be acted on at probability 0.74 or more |
| flaky_test_or_not | classify | 90.0% | 76.9% to 96.0% | 70.0% of answers can be acted on at probability 0.76 or more |
| food_product_industry_code | classify | 90.0% | 76.9% to 96.0% | 90.0% of answers can be acted on at probability 0.85 or more |
| loan_within_conforming_limit | read | 90.0% | 76.9% to 96.0% | no threshold reaches it |
| main_mesh_heading | match | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.87 or more |
| meeting_invite_check | verify | 90.0% | 76.9% to 96.0% | 80.0% of answers can be acted on at probability 0.67 or more |
| patent_claim_parent | match | 90.0% | 76.9% to 96.0% | 70.0% of answers can be acted on at probability 0.86 or more |
| program_output | compute | 90.0% | 76.9% to 96.0% | 65.0% of answers can be acted on at probability 0.69 or more |
| real_meeting_weekday | verify | 90.0% | 76.9% to 96.0% | 75.0% of answers can be acted on at probability 0.98 or more |
| rule_code_title | classify | 90.0% | 76.9% to 96.0% | 92.5% of answers can be acted on at probability 0.52 or more |
| shipping_paper_matches_table | verify | 90.0% | 76.9% to 96.0% | 75.0% of answers can be acted on at probability 1.00 or more |
| translation_matches | verify | 90.0% | 76.9% to 96.0% | no threshold reaches it |
| works_tender_trade | classify | 90.0% | 76.9% to 96.0% | no threshold reaches it |
| attack_technique_of_act | classify | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.69 or more |
| audit_questioned_costs | read | 92.5% | 80.1% to 97.4% | 77.5% of answers can be acted on at probability 0.99 or more |
| command_for_task | match | 92.5% | 80.1% to 97.4% | 85.0% of answers can be acted on at probability 0.84 or more |
| conclusion_agrees | verify | 92.5% | 80.1% to 97.4% | no threshold reaches it |
| contract_goods_works_services | classify | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.89 or more |
| diff_matches_message | verify | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.82 or more |
| doj_case_topic | classify | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.48 or more |
| flaw_weakness_type | classify | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.58 or more |
| flood_building_rating_era | compute | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.72 or more |
| import_code_industry | classify | 92.5% | 80.1% to 97.4% | 90.0% of answers can be acted on at probability 0.70 or more |
| patent_claim_reference | verify | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.76 or more |
| pension_plan_accounts_check | compute | 92.5% | 80.1% to 97.4% | no threshold reaches it |
| po_invoice_mismatch | verify | 92.5% | 80.1% to 97.4% | 85.0% of answers can be acted on at probability 0.86 or more |
| questioned_cost_amount | read | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.95 or more |
| real_impossible_caller_id | verify | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.58 or more |
| retraction_reason | classify | 92.5% | 80.1% to 97.4% | 80.0% of answers can be acted on at probability 0.91 or more |
| ruling_subject | match | 92.5% | 80.1% to 97.4% | no threshold reaches it |
| same_flaw_in_vendor_notice | match | 92.5% | 80.1% to 97.4% | 90.0% of answers can be acted on at probability 0.81 or more |
| sql_queries_agree | compute | 92.5% | 80.1% to 97.4% | 85.0% of answers can be acted on at probability 0.85 or more |
| statement_in_news_story | verify | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.80 or more |
| support_request_queue | classify | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.90 or more |
| version_installed | compute | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.52 or more |
| xbrl_tag_for_definition | match | 92.5% | 80.1% to 97.4% | 77.5% of answers can be acted on at probability 0.73 or more |
| appeal_reasoning_direction | read | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.50 or more |
| bank_enforcement_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.79 or more |
| capacity_use_check | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.62 or more |
| citation_statement_check | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.64 or more |
| claim_vs_sec_complaint | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.56 or more |
| contract_silent_change | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.70 or more |
| control_behind_test | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.40 or more |
| diagnosis_code_lookup | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.48 or more |
| discount_window_record_check | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.58 or more |
| electronics_shelf | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.85 or more |
| fails_to_deliver_value | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.70 or more |
| fcm_net_capital_check | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.52 or more |
| installed_version_affected | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.75 or more |
| real_typo_in_text | read | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| roll_call_result | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.52 or more |
| standard_drug_name_match | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.43 or more |
| storm_event_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.46 or more |
| team_that_must_review | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.46 or more |
| union_election_tally | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.40 or more |
| advisory_names_fixed_version | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.33 or more |
| aviation_probable_cause | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.44 or more |
| bank_balance_sheet_check | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.74 or more |
| billing_code_description | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.39 or more |
| breach_type | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.68 or more |
| chain_vote_tally | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| claim_vs_fed_document | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.74 or more |
| contract_clause_heading | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.54 or more |
| delivery_matches_order | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.53 or more |
| device_problem_code | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.51 or more |
| diagnosis_codes_together | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.51 or more |
| duplicate_payment | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.51 or more |
| grain_lot_grade | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.53 or more |
| immigration_petition_type | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.36 or more |
| industry_code_match | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.54 or more |
| inventory_entry_matches_flaw | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.51 or more |
| news_code_for_definition | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.36 or more |
| organisation_name_match | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.52 or more |
| plan_benefit_statement | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.85 or more |
| policy_wording_meaning | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.88 or more |
| program_code_for_description | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.50 or more |
| real_net_contents_mismatch | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| real_nonprofit_return_error | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.89 or more |
| real_p_value_too_small | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.59 or more |
| recall_unit_check | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.52 or more |
| rule_action_type | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.83 or more |
| storm_casualties_reported | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.50 or more |
| support_reply_match | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.00 or more |
| allergen_statement_names | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.87 or more |
| api_operation_for_task | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.82 or more |
| bdc_loan_marked_below_90 | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.60 or more |
| case_citation_check | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.94 or more |
| claim_presented_date | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| claim_vs_doj_release | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.96 or more |
| claim_vs_fed_paper | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| claim_vs_medicines_alert | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| claim_vs_prospectus | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| claim_vs_regulation | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.86 or more |
| contract_entry_matches_notice | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.87 or more |
| contract_term_date_or_unstated | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| cot_speculators_net_long | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| discharge_within_limit | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.94 or more |
| emissions_allowances_surrendered | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| form_d_amounts_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| indicator_for_definition | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.62 or more |
| job_ad_answer_check | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.72 or more |
| job_notice_matches_order | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.51 or more |
| listing_answers_question | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.54 or more |
| news_headline | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.69 or more |
| notice_issuing_agency | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.84 or more |
| notice_open_to_whom | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.88 or more |
| occupation_for_duties | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| plan_cost_lookup | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.88 or more |
| prospectus_section | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| real_balance_sheet_mismatch | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| real_water_violation_value | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.72 or more |
| recall_covers_vehicle | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.92 or more |
| recall_reached_state | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.94 or more |
| recall_record_answer | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.47 or more |
| recall_same_defect_two_countries | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.89 or more |
| recalled_lot_match | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| regulation_heading_match | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.39 or more |
| release_that_has_the_change | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.82 or more |
| setting_passes_audit | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.51 or more |
| system_past_support | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.38 or more |
| treasury_security_type | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.63 or more |
| typed_record_check | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| unsafe_product_category | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.79 or more |
| vehicle_movement_before_crash | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.61 or more |

## Wrong answers given with the most confidence

- `amendment_applied-36e69f6ed3a0`: answered **no** at 1.00, right answer **yes**. Label from: injected error. Evidence: `{}`
- `bank_balance_sheet_check-a96c1fe36f51`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "Total assets", "published": 78234.0, "shown": 79234, "kind": "digit"}`
- `pension_plan_accounts_check-ee0f078c10e1`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "Total income", "published": 11172272.0, "shown": 12172272, "kind": "digit"}`
- `cot_open_interest_check-50787c3d1562`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "Non-commercial long", "published": 2016.0, "shown": 2106, "kind": "swap"}`
- `roll_call_result-9f11a2be5e43`: answered **yes** at 1.00, right answer **no**. Label from: arithmetic. Evidence: `{"result": "Failed"}`
- `nonprofit_return_check-b3b8f1404453`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "Net assets, end of year", "published": 152928.0, "shown": 153928, "kind": "digit"}`
- `amendment_applied-b995cb858a73`: answered **no** at 1.00, right answer **yes**. Label from: injected error. Evidence: `{}`
- `bank_enforcement_type-a55ecfd29c34`: answered **cease_and_desist** at 1.00, right answer **civil_money_penalty**. Label from: publisher field. Evidence: `{"action": "Lasalle Bank MidWest National Association: CMP"}`
- `private_issuer_industry-57573a86d344`: answered **health** at 1.00, right answer **energy**. Label from: publisher field. Evidence: `{"industry": "Other Energy"}`
- `filing_totals_check-8bd98ed9fa94`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"changed": "Net cash from financing activities", "published": -2230000000.0, "shown": -2630000000, "kind": "digit"}`
- `bill_policy_area-414de4886ea4`: answered **labor_and_employment** at 1.00, right answer **government_operations_and_politics**. Label from: publisher field. Evidence: `{}`
- `amendment_applied-ae417c670335`: answered **no** at 1.00, right answer **yes**. Label from: injected error. Evidence: `{}`
- `loan_within_conforming_limit-6f4359ea4145`: answered **no** at 1.00, right answer **yes**. Label from: arithmetic. Evidence: `{"limit": 1957250.0}`
- `amendment_applied-4a03087e83d5`: answered **no** at 1.00, right answer **yes**. Label from: injected error. Evidence: `{}`
- `audit_finding_requirement-4fe5702be4d5`: answered **allowable_costs** at 1.00, right answer **reporting**. Label from: publisher field. Evidence: `{"code": "L"}`
