# Report card: jev-1.14.0

19783 test items, 495 task families. Accuracy **72.6%** (95% interval 72.0% to 73.2%). A call that failed counts as wrong (0).

| Measure | Value |
|---|---|
| Cost per 1,000 decisions | $0.024 |
| Response time, median / 95th percentile | 71 / 151 ms |
| Calibration error (0 is best) | 0.049 |
| Brier score (0 is best) | 0.356 |
| Share of decisions code can take at 5% error | 39.2% |

## Task families, weakest first

| Family | Needs | Accuracy | 95% interval | Acting at 5% error |
|---|---|---|---|---|
| aid_return_on_withdrawal | compute | 15.0% | 7.1% to 29.1% | no threshold reaches it |
| work_guarantee_owed | compute | 15.0% | 7.1% to 29.1% | no threshold reaches it |
| access_request_outcome | forecast | 17.5% | 8.7% to 32.0% | no threshold reaches it |
| civil_case_duration | forecast | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| civil_case_ending | forecast | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| mine_penalty_after_contest | forecast | 22.5% | 12.3% to 37.5% | 2.5% of answers can be acted on at probability 0.46 or more |
| per_diem_total | compute | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| hospital_discharge_destination | forecast | 25.0% | 14.2% to 40.2% | 2.5% of answers can be acted on at probability 0.99 or more |
| mine_penalty_amount | compute | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| citation_reduced_on_appeal | forecast | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| driver_hours_limit | compute | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| federal_withholding | compute | 30.0% | 18.1% to 45.4% | 2.5% of answers can be acted on at probability 0.39 or more |
| flight_times_wrong_entry | verify | 30.0% | 18.1% to 45.4% | 5.0% of answers can be acted on at probability 0.61 or more |
| fuel_stock_out_length | forecast | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| issue_outcome | forecast | 30.0% | 18.1% to 45.4% | 10.0% of answers can be acted on at probability 0.93 or more |
| appeal_deadline | compute | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| income_tax_on_wages | compute | 32.5% | 20.1% to 48.0% | 2.5% of answers can be acted on at probability 0.78 or more |
| nyc_housing_violation_class | classify | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| transfer_stay_payment | compute | 32.5% | 20.1% to 48.0% | 10.0% of answers can be acted on at probability 0.86 or more |
| household_premium | compute | 35.0% | 22.1% to 50.5% | 7.5% of answers can be acted on at probability 0.89 or more |
| mot_worst_defect | classify | 35.0% | 22.1% to 50.5% | 25.0% of answers can be acted on at probability 0.75 or more |
| promotion_pay_rate | compute | 35.0% | 22.1% to 50.5% | no threshold reaches it |
| kitchen_reinspection_grade | forecast | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| outbreak_over_two_weeks | forecast | 37.5% | 24.2% to 53.0% | 7.5% of answers can be acted on at probability 0.81 or more |
| pesticide_signal_word | classify | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| petition_support | forecast | 37.5% | 24.2% to 53.0% | 5.0% of answers can be acted on at probability 0.78 or more |
| real_filing_error_term | compute | 37.5% | 24.2% to 53.0% | 2.5% of answers can be acted on at probability 0.89 or more |
| retention_period | classify | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| ambulance_call_outcome | forecast | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| carrier_maintenance_measure | compute | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| drug_recall_severity | classify | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| electricity_bill_amount | compute | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| engine_audit_decision | compute | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| generator_technology | classify | 40.0% | 26.3% to 55.4% | 5.0% of answers can be acted on at probability 0.62 or more |
| insurance_complaint_moved_insurer | forecast | 40.0% | 26.3% to 55.4% | 2.5% of answers can be acted on at probability 0.67 or more |
| la_inspection_result | forecast | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| lei_checksum | compute | 40.0% | 26.3% to 55.4% | 2.5% of answers can be acted on at probability 0.57 or more |
| medicare_claim_improper | forecast | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| real_ad_running_total | verify | 40.0% | 26.3% to 55.4% | 15.0% of answers can be acted on at probability 0.89 or more |
| commit_introduced_bug | forecast | 42.5% | 28.5% to 57.8% | 2.5% of answers can be acted on at probability 0.87 or more |
| device_cleared_within_90_days | forecast | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| england_next_inspection_grade | forecast | 42.5% | 28.5% to 57.8% | 5.0% of answers can be acted on at probability 0.81 or more |
| flaw_severity | classify | 42.5% | 28.5% to 57.8% | 2.5% of answers can be acted on at probability 0.89 or more |
| guideline_range | compute | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| phone_number_type | classify | 42.5% | 28.5% to 57.8% | 5.0% of answers can be acted on at probability 0.99 or more |
| planned_generator_outcome | forecast | 42.5% | 28.5% to 57.8% | 25.0% of answers can be acted on at probability 0.85 or more |
| care_grade_next_inspection | forecast | 45.0% | 30.7% to 60.2% | 7.5% of answers can be acted on at probability 0.99 or more |
| curriculum_aim_year | classify | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| dam_hazard_class | classify | 45.0% | 30.7% to 60.2% | 2.5% of answers can be acted on at probability 0.81 or more |
| next_hop_for_address | compute | 45.0% | 30.7% to 60.2% | 2.5% of answers can be acted on at probability 0.99 or more |
| orphan_designation_dropped | forecast | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| percent_total_missing | read | 45.0% | 30.7% to 60.2% | 2.5% of answers can be acted on at probability 0.90 or more |
| real_benefit_payment_error | compute | 45.0% | 30.7% to 60.2% | 2.5% of answers can be acted on at probability 0.65 or more |
| real_recall_device_identifier | compute | 45.0% | 30.7% to 60.2% | 2.5% of answers can be acted on at probability 0.71 or more |
| retailer_gone_in_three_years | forecast | 45.0% | 30.7% to 60.2% | 10.0% of answers can be acted on at probability 0.72 or more |
| route_origin_validity | compute | 45.0% | 30.7% to 60.2% | 2.5% of answers can be acted on at probability 0.99 or more |
| rule_significance | classify | 45.0% | 30.7% to 60.2% | 2.5% of answers can be acted on at probability 1.00 or more |
| standard_for_title | match | 45.0% | 30.7% to 60.2% | 17.5% of answers can be acted on at probability 0.91 or more |
| type_a_program_count | compute | 45.0% | 30.7% to 60.2% | 2.5% of answers can be acted on at probability 0.87 or more |
| vendor_fix_shipped | forecast | 45.0% | 30.7% to 60.2% | 10.0% of answers can be acted on at probability 0.81 or more |
| vendor_severity_rating | classify | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| audit_material_weakness | classify | 47.5% | 32.9% to 62.5% | 10.0% of answers can be acted on at probability 0.86 or more |
| cheapest_shop_for_quantity | compute | 47.5% | 32.9% to 62.5% | 12.5% of answers can be acted on at probability 0.91 or more |
| federal_job_grade | classify | 47.5% | 32.9% to 62.5% | 5.0% of answers can be acted on at probability 0.72 or more |
| readmission_penalty_next_year | forecast | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| rule_on_schedule | forecast | 47.5% | 32.9% to 62.5% | 12.5% of answers can be acted on at probability 0.68 or more |
| sba_guarantee_within_cap | compute | 47.5% | 32.9% to 62.5% | 5.0% of answers can be acted on at probability 0.90 or more |
| school_admissions_decision | classify | 47.5% | 32.9% to 62.5% | 2.5% of answers can be acted on at probability 0.86 or more |
| sentence_vs_guideline_range | forecast | 47.5% | 32.9% to 62.5% | 7.5% of answers can be acted on at probability 0.99 or more |
| support_request_closed | forecast | 47.5% | 32.9% to 62.5% | 20.0% of answers can be acted on at probability 0.75 or more |
| vacancy_cancelled | forecast | 47.5% | 32.9% to 62.5% | 5.0% of answers can be acted on at probability 0.70 or more |
| aircraft_defect_comes_back | forecast | 50.0% | 35.2% to 64.8% | 7.5% of answers can be acted on at probability 0.82 or more |
| change_inside_window | compute | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| eu_corrigendum_reading | verify | 50.0% | 35.2% to 64.8% | 2.5% of answers can be acted on at probability 0.96 or more |
| faulty_file | match | 50.0% | 35.2% to 64.8% | 25.0% of answers can be acted on at probability 0.84 or more |
| fix_belongs_on_stable | classify | 50.0% | 35.2% to 64.8% | 15.0% of answers can be acted on at probability 0.80 or more |
| nursing_hours_standard | compute | 50.0% | 35.2% to 64.8% | 20.0% of answers can be acted on at probability 0.67 or more |
| outbreak_cause | forecast | 50.0% | 35.2% to 64.8% | 17.5% of answers can be acted on at probability 0.81 or more |
| pay_gap_report_late | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| real_barcode_error | compute | 50.0% | 35.2% to 64.8% | 10.0% of answers can be acted on at probability 0.69 or more |
| real_college_figure_corrected | verify | 50.0% | 35.2% to 64.8% | 5.0% of answers can be acted on at probability 0.80 or more |
| real_retail_barcode_check_digit | compute | 50.0% | 35.2% to 64.8% | 2.5% of answers can be acted on at probability 0.70 or more |
| split_purchase | compute | 50.0% | 35.2% to 64.8% | 7.5% of answers can be acted on at probability 0.98 or more |
| uk_product_risk_level | classify | 50.0% | 35.2% to 64.8% | 10.0% of answers can be acted on at probability 0.95 or more |
| card_merchant_category | classify | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| cleared_device_later_recalled | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| cvss_score_matches_vector | compute | 52.5% | 37.5% to 67.1% | 2.5% of answers can be acted on at probability 0.68 or more |
| energy_report_adds_up | compute | 52.5% | 37.5% to 67.1% | 50.0% of answers can be acted on at probability 0.88 or more |
| filing_which_figure_is_wrong | compute | 52.5% | 37.5% to 67.1% | 5.0% of answers can be acted on at probability 0.94 or more |
| irish_planning_refused | forecast | 52.5% | 37.5% to 67.1% | 5.0% of answers can be acted on at probability 0.74 or more |
| issue_priority | classify | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| learner_course_result | forecast | 52.5% | 37.5% to 67.1% | 17.5% of answers can be acted on at probability 0.67 or more |
| mixture_skin_hazard | compute | 52.5% | 37.5% to 67.1% | 5.0% of answers can be acted on at probability 0.99 or more |
| nyc_construction_violation_class | classify | 52.5% | 37.5% to 67.1% | 2.5% of answers can be acted on at probability 0.99 or more |
| paediatric_study_waived | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| premium_rebate_owed | compute | 52.5% | 37.5% to 67.1% | 20.0% of answers can be acted on at probability 0.64 or more |
| protein_structure_class | classify | 52.5% | 37.5% to 67.1% | 35.0% of answers can be acted on at probability 0.89 or more |
| pull_request_merged | forecast | 52.5% | 37.5% to 67.1% | 7.5% of answers can be acted on at probability 0.71 or more |
| retail_barcode_check_digit | compute | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| trademark_maintenance_window | compute | 52.5% | 37.5% to 67.1% | 5.0% of answers can be acted on at probability 0.54 or more |
| veterans_appeal_granted | forecast | 52.5% | 37.5% to 67.1% | 12.5% of answers can be acted on at probability 0.88 or more |
| audit_finding_repeats | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| cattle_average_price_check | compute | 55.0% | 39.8% to 69.3% | 25.0% of answers can be acted on at probability 0.89 or more |
| complaint_leads_to_notice | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| coursework_reaches_pass | compute | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 0.89 or more |
| denied_claim_overturned | forecast | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 0.71 or more |
| invoice_paid_late | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| log_level | classify | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 0.96 or more |
| money_fund_holding_category | classify | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| paper_later_retracted | forecast | 55.0% | 39.8% to 69.3% | 25.0% of answers can be acted on at probability 0.80 or more |
| pay_falls_below_minimum | compute | 55.0% | 39.8% to 69.3% | 20.0% of answers can be acted on at probability 0.84 or more |
| prevailing_wage_level | compute | 55.0% | 39.8% to 69.3% | 40.0% of answers can be acted on at probability 0.84 or more |
| proxy_vote_cast | forecast | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 0.89 or more |
| pupil_mistake | compute | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 1.00 or more |
| qualification_subject_area | classify | 55.0% | 39.8% to 69.3% | 35.0% of answers can be acted on at probability 0.92 or more |
| sba_loan_charged_off | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| snap_budget_correct | verify | 55.0% | 39.8% to 69.3% | 12.5% of answers can be acted on at probability 0.77 or more |
| access_request_institution | classify | 57.5% | 42.2% to 71.5% | 5.0% of answers can be acted on at probability 1.00 or more |
| aviation_accident_event | classify | 57.5% | 42.2% to 71.5% | 27.5% of answers can be acted on at probability 0.91 or more |
| broadband_funding_outcome | forecast | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| capacity_use_check | compute | 57.5% | 42.2% to 71.5% | 52.5% of answers can be acted on at probability 0.81 or more |
| complaint_program | classify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| flaw_attack_automatable | classify | 57.5% | 42.2% to 71.5% | 5.0% of answers can be acted on at probability 0.81 or more |
| food_recall_severity | classify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| mine_accident_class | classify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| mot_fails_next_year | forecast | 57.5% | 42.2% to 71.5% | 12.5% of answers can be acted on at probability 0.71 or more |
| opinion_role | classify | 57.5% | 42.2% to 71.5% | 2.5% of answers can be acted on at probability 0.99 or more |
| real_corrected_wording | verify | 57.5% | 42.2% to 71.5% | 20.0% of answers can be acted on at probability 0.89 or more |
| residue_presumptive_violation | classify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| spill_case_open_after_year | forecast | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| water_limit_exceeded_again | forecast | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| call_time_allowed | compute | 60.0% | 44.6% to 73.7% | 10.0% of answers can be acted on at probability 0.81 or more |
| country_income_group | classify | 60.0% | 44.6% to 73.7% | 62.5% of answers can be acted on at probability 0.80 or more |
| course_funding_type | classify | 60.0% | 44.6% to 73.7% | 27.5% of answers can be acted on at probability 0.94 or more |
| crash_worst_injury | forecast | 60.0% | 44.6% to 73.7% | 5.0% of answers can be acted on at probability 1.00 or more |
| customs_entry_missing_fact | read | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| employment_claim_type | classify | 60.0% | 44.6% to 73.7% | 15.0% of answers can be acted on at probability 0.99 or more |
| exempt_return_form | classify | 60.0% | 44.6% to 73.7% | 15.0% of answers can be acted on at probability 0.84 or more |
| factory_output_next_month | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| federal_purchase_category | classify | 60.0% | 44.6% to 73.7% | 12.5% of answers can be acted on at probability 1.00 or more |
| filing_totals_check | compute | 60.0% | 44.6% to 73.7% | 12.5% of answers can be acted on at probability 0.85 or more |
| flaw_exploited_later | forecast | 60.0% | 44.6% to 73.7% | 2.5% of answers can be acted on at probability 0.79 or more |
| flood_claim_paid | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| fridge_energy_limit_check | compute | 60.0% | 44.6% to 73.7% | 30.0% of answers can be acted on at probability 0.62 or more |
| job_training_level | classify | 60.0% | 44.6% to 73.7% | 22.5% of answers can be acted on at probability 0.69 or more |
| member_cost_share | compute | 60.0% | 44.6% to 73.7% | 27.5% of answers can be acted on at probability 0.74 or more |
| mine_injury_severity | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| mp_interest_category | classify | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| order_line_later_credited | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| real_bug_still_in_code | verify | 60.0% | 44.6% to 73.7% | 5.0% of answers can be acted on at probability 0.93 or more |
| real_nonprofit_return_error | compute | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| renewable_project_decision | forecast | 60.0% | 44.6% to 73.7% | 20.0% of answers can be acted on at probability 0.72 or more |
| sanctions_alias_match | match | 60.0% | 44.6% to 73.7% | 2.5% of answers can be acted on at probability 0.92 or more |
| snap_benefit_amount | compute | 60.0% | 44.6% to 73.7% | 17.5% of answers can be acted on at probability 0.57 or more |
| unhealthy_air_next_day | forecast | 60.0% | 44.6% to 73.7% | 7.5% of answers can be acted on at probability 0.90 or more |
| citation_class | classify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| company_sector_from_name | classify | 62.5% | 47.0% to 75.8% | 35.0% of answers can be acted on at probability 0.93 or more |
| correction_by_publisher | classify | 62.5% | 47.0% to 75.8% | 7.5% of answers can be acted on at probability 0.93 or more |
| irish_planning_appeal | forecast | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| pesticide_product_type | classify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| petition_accepted | classify | 62.5% | 47.0% to 75.8% | 25.0% of answers can be acted on at probability 0.96 or more |
| real_percent_error | compute | 62.5% | 47.0% to 75.8% | 32.5% of answers can be acted on at probability 0.81 or more |
| sale_still_on_next_month | forecast | 62.5% | 47.0% to 75.8% | 2.5% of answers can be acted on at probability 0.77 or more |
| spec_dual_units_check | compute | 62.5% | 47.0% to 75.8% | 7.5% of answers can be acted on at probability 0.95 or more |
| audit_finding_category | classify | 65.0% | 49.5% to 77.9% | 2.5% of answers can be acted on at probability 0.95 or more |
| broadcast_complaint_upheld | forecast | 65.0% | 49.5% to 77.9% | 5.0% of answers can be acted on at probability 0.85 or more |
| civil_judgment_winner | forecast | 65.0% | 49.5% to 77.9% | 25.0% of answers can be acted on at probability 0.65 or more |
| complaint_raises_standard | classify | 65.0% | 49.5% to 77.9% | 10.0% of answers can be acted on at probability 0.84 or more |
| dangerous_goods_segregation | verify | 65.0% | 49.5% to 77.9% | 32.5% of answers can be acted on at probability 0.88 or more |
| enrolment_table_adds_up | verify | 65.0% | 49.5% to 77.9% | 57.5% of answers can be acted on at probability 0.87 or more |
| france_recall_category | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| fresh_item_runs_out_tomorrow | forecast | 65.0% | 49.5% to 77.9% | 2.5% of answers can be acted on at probability 0.84 or more |
| function_was_altered | verify | 65.0% | 49.5% to 77.9% | 22.5% of answers can be acted on at probability 0.80 or more |
| fund_holding_asset_class | classify | 65.0% | 49.5% to 77.9% | 55.0% of answers can be acted on at probability 0.85 or more |
| funding_request_adds_up | verify | 65.0% | 49.5% to 77.9% | 20.0% of answers can be acted on at probability 0.97 or more |
| invoice_line_check | compute | 65.0% | 49.5% to 77.9% | 12.5% of answers can be acted on at probability 0.95 or more |
| kitchen_score_check | compute | 65.0% | 49.5% to 77.9% | 2.5% of answers can be acted on at probability 0.97 or more |
| migration_before_or_after_deploy | classify | 65.0% | 49.5% to 77.9% | 10.0% of answers can be acted on at probability 0.67 or more |
| museum_object_class | classify | 65.0% | 49.5% to 77.9% | 60.0% of answers can be acted on at probability 0.90 or more |
| payroll_tax_check | compute | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| record_disposal_due | compute | 65.0% | 49.5% to 77.9% | 5.0% of answers can be acted on at probability 0.97 or more |
| spec_division | classify | 65.0% | 49.5% to 77.9% | 52.5% of answers can be acted on at probability 0.84 or more |
| study_evidence_tier | compute | 65.0% | 49.5% to 77.9% | 52.5% of answers can be acted on at probability 0.98 or more |
| aircraft_defect_system | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| commit_later_reverted | forecast | 67.5% | 52.0% to 79.9% | 2.5% of answers can be acted on at probability 0.85 or more |
| commit_that_caused_bug | match | 67.5% | 52.0% to 79.9% | 22.5% of answers can be acted on at probability 0.93 or more |
| cot_open_interest_check | compute | 67.5% | 52.0% to 79.9% | 17.5% of answers can be acted on at probability 0.84 or more |
| hazard_label_check | verify | 67.5% | 52.0% to 79.9% | 15.0% of answers can be acted on at probability 0.82 or more |
| house_sale_price_band | forecast | 67.5% | 52.0% to 79.9% | 27.5% of answers can be acted on at probability 0.91 or more |
| industry_of_product | classify | 67.5% | 52.0% to 79.9% | 62.5% of answers can be acted on at probability 0.67 or more |
| licence_category | classify | 67.5% | 52.0% to 79.9% | 20.0% of answers can be acted on at probability 1.00 or more |
| log_line_source | match | 67.5% | 52.0% to 79.9% | 15.0% of answers can be acted on at probability 0.87 or more |
| payment_account_code | match | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| principal_diagnosis_edit | classify | 67.5% | 52.0% to 79.9% | 7.5% of answers can be acted on at probability 0.98 or more |
| real_specimen_coordinate_error | verify | 67.5% | 52.0% to 79.9% | 50.0% of answers can be acted on at probability 0.87 or more |
| sql_queries_agree | compute | 67.5% | 52.0% to 79.9% | 40.0% of answers can be acted on at probability 0.79 or more |
| sql_query_result | compute | 67.5% | 52.0% to 79.9% | 42.5% of answers can be acted on at probability 0.87 or more |
| story_filed_under_topic | classify | 67.5% | 52.0% to 79.9% | 20.0% of answers can be acted on at probability 0.89 or more |
| truck_out_of_service | classify | 67.5% | 52.0% to 79.9% | 10.0% of answers can be acted on at probability 0.89 or more |
| violation_severity_class | classify | 67.5% | 52.0% to 79.9% | 17.5% of answers can be acted on at probability 0.92 or more |
| bank_highest_capital_ratio | compute | 70.0% | 54.6% to 81.9% | 55.0% of answers can be acted on at probability 0.56 or more |
| commit_change_type | classify | 70.0% | 54.6% to 81.9% | 55.0% of answers can be acted on at probability 0.91 or more |
| depreciation_deduction | compute | 70.0% | 54.6% to 81.9% | 32.5% of answers can be acted on at probability 0.90 or more |
| device_recall_severity | classify | 70.0% | 54.6% to 81.9% | 10.0% of answers can be acted on at probability 0.84 or more |
| drug_protection_in_force | compute | 70.0% | 54.6% to 81.9% | 60.0% of answers can be acted on at probability 0.53 or more |
| flight_arrives_late | forecast | 70.0% | 54.6% to 81.9% | 5.0% of answers can be acted on at probability 0.91 or more |
| greenhouse_reporting_first_exit | compute | 70.0% | 54.6% to 81.9% | 7.5% of answers can be acted on at probability 0.93 or more |
| nonprofit_return_check | compute | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| pension_plan_accounts_check | compute | 70.0% | 54.6% to 81.9% | 55.0% of answers can be acted on at probability 0.95 or more |
| question_department | classify | 70.0% | 54.6% to 81.9% | 60.0% of answers can be acted on at probability 0.72 or more |
| real_meeting_weekday | verify | 70.0% | 54.6% to 81.9% | 20.0% of answers can be acted on at probability 0.79 or more |
| real_spec_unit_mismatch | compute | 70.0% | 54.6% to 81.9% | 35.0% of answers can be acted on at probability 0.90 or more |
| tests_catch_the_bug | compute | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| xbrl_debit_or_credit | classify | 70.0% | 54.6% to 81.9% | 50.0% of answers can be acted on at probability 0.89 or more |
| yield_curve_inverted | compute | 70.0% | 54.6% to 81.9% | 60.0% of answers can be acted on at probability 0.70 or more |
| apprenticeship_for_duties | match | 72.5% | 57.2% to 83.9% | 57.5% of answers can be acted on at probability 0.83 or more |
| arrival_weather_turns_low | forecast | 72.5% | 57.2% to 83.9% | 20.0% of answers can be acted on at probability 0.89 or more |
| audit_finding_part | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| brand_reported_again | forecast | 72.5% | 57.2% to 83.9% | 7.5% of answers can be acted on at probability 0.61 or more |
| caller_number_reported_again | forecast | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| cited_authority | match | 72.5% | 57.2% to 83.9% | 42.5% of answers can be acted on at probability 0.91 or more |
| comp_weekly_benefit | compute | 72.5% | 57.2% to 83.9% | 57.5% of answers can be acted on at probability 0.65 or more |
| device_incident_outcome | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| device_risk_class | classify | 72.5% | 57.2% to 83.9% | 7.5% of answers can be acted on at probability 0.89 or more |
| exception_to_raise | classify | 72.5% | 57.2% to 83.9% | 30.0% of answers can be acted on at probability 0.97 or more |
| fcm_net_capital_check | compute | 72.5% | 57.2% to 83.9% | 52.5% of answers can be acted on at probability 0.95 or more |
| fed_document_type | classify | 72.5% | 57.2% to 83.9% | 20.0% of answers can be acted on at probability 0.97 or more |
| federal_job_series | classify | 72.5% | 57.2% to 83.9% | 67.5% of answers can be acted on at probability 0.72 or more |
| insider_transaction_code | classify | 72.5% | 57.2% to 83.9% | 52.5% of answers can be acted on at probability 0.83 or more |
| kitchen_inspection_item | classify | 72.5% | 57.2% to 83.9% | 52.5% of answers can be acted on at probability 0.86 or more |
| preprint_subject | classify | 72.5% | 57.2% to 83.9% | 32.5% of answers can be acted on at probability 0.96 or more |
| real_typo_in_text | read | 72.5% | 57.2% to 83.9% | 27.5% of answers can be acted on at probability 0.84 or more |
| rental_building_audit_tier | compute | 72.5% | 57.2% to 83.9% | 15.0% of answers can be acted on at probability 0.84 or more |
| rule_dropped | forecast | 72.5% | 57.2% to 83.9% | 17.5% of answers can be acted on at probability 0.81 or more |
| tariff_ruling_chapter | classify | 72.5% | 57.2% to 83.9% | 17.5% of answers can be acted on at probability 0.95 or more |
| us_school_closes_next_year | forecast | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| which_version_is_fixed | verify | 72.5% | 57.2% to 83.9% | 15.0% of answers can be acted on at probability 0.96 or more |
| complaint_product | classify | 73.9% | 53.5% to 87.5% | 43.5% of answers can be acted on at probability 1.00 or more |
| api_error_status | classify | 75.0% | 59.8% to 85.8% | 65.0% of answers can be acted on at probability 0.91 or more |
| citizen_request_type | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| college_closes_within_three_years | forecast | 75.0% | 59.8% to 85.8% | 32.5% of answers can be acted on at probability 0.79 or more |
| curriculum_aim_builds_on | match | 75.0% | 59.8% to 85.8% | 62.5% of answers can be acted on at probability 0.79 or more |
| flood_alert_escalates | forecast | 75.0% | 59.8% to 85.8% | 5.0% of answers can be acted on at probability 0.86 or more |
| grain_contract_spec | verify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| issue_team | classify | 75.0% | 59.8% to 85.8% | 57.5% of answers can be acted on at probability 0.91 or more |
| kitchen_next_inspection | forecast | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| line_item_statement | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| meeting_local_time | compute | 75.0% | 59.8% to 85.8% | 50.0% of answers can be acted on at probability 0.63 or more |
| merge_company_records | match | 75.0% | 59.8% to 85.8% | 10.0% of answers can be acted on at probability 0.97 or more |
| network_equipment_type | classify | 75.0% | 59.8% to 85.8% | 57.5% of answers can be acted on at probability 0.88 or more |
| next_version_number | classify | 75.0% | 59.8% to 85.8% | 7.5% of answers can be acted on at probability 0.99 or more |
| nserc_evaluation_group | classify | 75.0% | 59.8% to 85.8% | 57.5% of answers can be acted on at probability 0.74 or more |
| payment_application | compute | 75.0% | 59.8% to 85.8% | 72.5% of answers can be acted on at probability 0.45 or more |
| planned_retirement_kept | forecast | 75.0% | 59.8% to 85.8% | 40.0% of answers can be acted on at probability 0.81 or more |
| real_ballot_total_wrong | verify | 75.0% | 59.8% to 85.8% | 62.5% of answers can be acted on at probability 0.65 or more |
| real_impossible_caller_id | verify | 75.0% | 59.8% to 85.8% | 65.0% of answers can be acted on at probability 0.71 or more |
| real_net_contents_mismatch | compute | 75.0% | 59.8% to 85.8% | 2.5% of answers can be acted on at probability 0.97 or more |
| real_pay_gap_contradiction | verify | 75.0% | 59.8% to 85.8% | 2.5% of answers can be acted on at probability 0.83 or more |
| referee_verdict | classify | 75.0% | 59.8% to 85.8% | 2.5% of answers can be acted on at probability 1.00 or more |
| sf_permit_expires | forecast | 75.0% | 59.8% to 85.8% | 10.0% of answers can be acted on at probability 0.70 or more |
| tariff_heading | match | 75.0% | 59.8% to 85.8% | 62.5% of answers can be acted on at probability 0.90 or more |
| test_file_for_change | match | 75.0% | 59.8% to 85.8% | 52.5% of answers can be acted on at probability 0.84 or more |
| alternate_airport_needed | compute | 77.5% | 62.5% to 87.7% | 52.5% of answers can be acted on at probability 0.78 or more |
| chain_proposal_outcome | forecast | 77.5% | 62.5% to 87.7% | 55.0% of answers can be acted on at probability 0.58 or more |
| control_chart_signal | compute | 77.5% | 62.5% to 87.7% | 12.5% of answers can be acted on at probability 0.90 or more |
| copyright_renewed | forecast | 77.5% | 62.5% to 87.7% | 17.5% of answers can be acted on at probability 0.63 or more |
| cron_next_run | compute | 77.5% | 62.5% to 87.7% | 50.0% of answers can be acted on at probability 0.52 or more |
| device_review_panel | classify | 77.5% | 62.5% to 87.7% | 22.5% of answers can be acted on at probability 0.97 or more |
| document_kind | classify | 77.5% | 62.5% to 87.7% | 62.5% of answers can be acted on at probability 0.94 or more |
| drug_label_section | classify | 77.5% | 62.5% to 87.7% | 70.0% of answers can be acted on at probability 0.87 or more |
| entity_other_name_match | match | 77.5% | 62.5% to 87.7% | 55.0% of answers can be acted on at probability 0.69 or more |
| firewall_lets_through | compute | 77.5% | 62.5% to 87.7% | 55.0% of answers can be acted on at probability 0.74 or more |
| fuel_runs_out_next_week | forecast | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| grant_activity_category | classify | 77.5% | 62.5% to 87.7% | 60.0% of answers can be acted on at probability 0.82 or more |
| injured_body_part | read | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| loan_within_conforming_limit | read | 77.5% | 62.5% to 87.7% | 60.0% of answers can be acted on at probability 0.83 or more |
| real_qualification_credit_mismatch | compute | 77.5% | 62.5% to 87.7% | 52.5% of answers can be acted on at probability 0.92 or more |
| recall_refund_or_fix | forecast | 77.5% | 62.5% to 87.7% | 27.5% of answers can be acted on at probability 0.73 or more |
| research_award_directorate | classify | 77.5% | 62.5% to 87.7% | 50.0% of answers can be acted on at probability 0.90 or more |
| roll_call_result | compute | 77.5% | 62.5% to 87.7% | 52.5% of answers can be acted on at probability 0.83 or more |
| short_interest_percent_check | compute | 77.5% | 62.5% to 87.7% | 2.5% of answers can be acted on at probability 0.99 or more |
| storm_event_type | classify | 77.5% | 62.5% to 87.7% | 70.0% of answers can be acted on at probability 0.92 or more |
| trademark_disclaimer | classify | 77.5% | 62.5% to 87.7% | 12.5% of answers can be acted on at probability 0.87 or more |
| audit_finding_recommendation | match | 80.0% | 65.2% to 89.5% | 55.0% of answers can be acted on at probability 0.96 or more |
| device_type_for_clearance | match | 80.0% | 65.2% to 89.5% | 57.5% of answers can be acted on at probability 0.98 or more |
| diagnosis_payment_category | classify | 80.0% | 65.2% to 89.5% | 60.0% of answers can be acted on at probability 0.85 or more |
| discharge_reportable_noncompliance | compute | 80.0% | 65.2% to 89.5% | 65.0% of answers can be acted on at probability 0.69 or more |
| essential_skill | match | 80.0% | 65.2% to 89.5% | 60.0% of answers can be acted on at probability 0.90 or more |
| flaw_access_needed | classify | 80.0% | 65.2% to 89.5% | 70.0% of answers can be acted on at probability 0.85 or more |
| issue_type | classify | 80.0% | 65.2% to 89.5% | 75.0% of answers can be acted on at probability 0.88 or more |
| licences_fit_together | classify | 80.0% | 65.2% to 89.5% | 17.5% of answers can be acted on at probability 0.67 or more |
| occupation_for_job_description | match | 80.0% | 65.2% to 89.5% | 62.5% of answers can be acted on at probability 0.90 or more |
| organic_residue_limit | compute | 80.0% | 65.2% to 89.5% | 60.0% of answers can be acted on at probability 0.71 or more |
| patent_ipc_class | classify | 80.0% | 65.2% to 89.5% | 50.0% of answers can be acted on at probability 0.87 or more |
| proxy_proposal_sponsor | classify | 80.0% | 65.2% to 89.5% | 50.0% of answers can be acted on at probability 0.59 or more |
| spreadsheet_formula_result | compute | 80.0% | 65.2% to 89.5% | 60.0% of answers can be acted on at probability 0.56 or more |
| support_same_question | match | 80.0% | 65.2% to 89.5% | 75.0% of answers can be acted on at probability 0.92 or more |
| bank_balance_sheet_check | compute | 82.5% | 68.0% to 91.3% | 77.5% of answers can be acted on at probability 0.81 or more |
| change_is_on_branch | compute | 82.5% | 68.0% to 91.3% | 72.5% of answers can be acted on at probability 0.61 or more |
| charity_purpose | classify | 82.5% | 68.0% to 91.3% | 70.0% of answers can be acted on at probability 0.81 or more |
| diagnosis_severity_level | classify | 82.5% | 68.0% to 91.3% | 67.5% of answers can be acted on at probability 0.53 or more |
| flood_building_rating_era | compute | 82.5% | 68.0% to 91.3% | 82.5% of answers can be acted on at probability 0.83 or more |
| journal_entry_account | match | 82.5% | 68.0% to 91.3% | 67.5% of answers can be acted on at probability 0.60 or more |
| private_issuer_industry | classify | 82.5% | 68.0% to 91.3% | 62.5% of answers can be acted on at probability 0.75 or more |
| rail_accident_cause | classify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| retracted_paper_field | classify | 82.5% | 68.0% to 91.3% | 60.0% of answers can be acted on at probability 0.93 or more |
| return_request_decision | compute | 82.5% | 68.0% to 91.3% | 25.0% of answers can be acted on at probability 0.91 or more |
| small_business_award_agency | classify | 82.5% | 68.0% to 91.3% | 70.0% of answers can be acted on at probability 0.60 or more |
| study_type | classify | 82.5% | 68.0% to 91.3% | 57.5% of answers can be acted on at probability 0.99 or more |
| support_case_type | classify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| vehicle_recall_component | classify | 82.5% | 68.0% to 91.3% | 82.5% of answers can be acted on at probability 0.93 or more |
| was_price_allowed | compute | 82.5% | 68.0% to 91.3% | 60.0% of answers can be acted on at probability 0.78 or more |
| work_injury_nature | classify | 82.5% | 68.0% to 91.3% | 70.0% of answers can be acted on at probability 0.98 or more |
| amendment_applied | verify | 85.0% | 70.9% to 92.9% | 65.0% of answers can be acted on at probability 0.68 or more |
| audit_finding_requirement | classify | 85.0% | 70.9% to 92.9% | 70.0% of answers can be acted on at probability 0.98 or more |
| bill_policy_area | classify | 85.0% | 70.9% to 92.9% | 75.0% of answers can be acted on at probability 0.75 or more |
| bridge_falls_to_poor | forecast | 85.0% | 70.9% to 92.9% | 62.5% of answers can be acted on at probability 0.70 or more |
| detection_rule_technique | classify | 85.0% | 70.9% to 92.9% | 77.5% of answers can be acted on at probability 0.95 or more |
| device_recall_cause | classify | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| disaster_damage_category | classify | 85.0% | 70.9% to 92.9% | 75.0% of answers can be acted on at probability 0.83 or more |
| flood_building_payment | compute | 85.0% | 70.9% to 92.9% | 75.0% of answers can be acted on at probability 0.96 or more |
| food_product_industry_code | classify | 85.0% | 70.9% to 92.9% | 80.0% of answers can be acted on at probability 0.79 or more |
| grocery_shelf_category | classify | 85.0% | 70.9% to 92.9% | 80.0% of answers can be acted on at probability 0.95 or more |
| la_permit_type | classify | 85.0% | 70.9% to 92.9% | 72.5% of answers can be acted on at probability 0.87 or more |
| nih_institute | classify | 85.0% | 70.9% to 92.9% | 10.0% of answers can be acted on at probability 1.00 or more |
| pesticide_restricted_use | classify | 85.0% | 70.9% to 92.9% | 17.5% of answers can be acted on at probability 0.80 or more |
| po_invoice_mismatch | verify | 85.0% | 70.9% to 92.9% | 80.0% of answers can be acted on at probability 0.94 or more |
| ruling_subject | match | 85.0% | 70.9% to 92.9% | 82.5% of answers can be acted on at probability 0.92 or more |
| same_flaw_in_vendor_notice | match | 85.0% | 70.9% to 92.9% | 80.0% of answers can be acted on at probability 0.84 or more |
| support_next_step | compute | 85.0% | 70.9% to 92.9% | 72.5% of answers can be acted on at probability 0.73 or more |
| tariff_ruling_code | classify | 85.0% | 70.9% to 92.9% | 60.0% of answers can be acted on at probability 0.76 or more |
| task_from_another_job | verify | 85.0% | 70.9% to 92.9% | 75.0% of answers can be acted on at probability 0.79 or more |
| uk_tax_topic | classify | 85.0% | 70.9% to 92.9% | 42.5% of answers can be acted on at probability 1.00 or more |
| vehicle_complaint_component | classify | 85.0% | 70.9% to 92.9% | 85.0% of answers can be acted on at probability 0.81 or more |
| work_injury_cause | classify | 85.0% | 70.9% to 92.9% | 85.0% of answers can be acted on at probability 0.65 or more |
| bank_item_for_definition | match | 87.5% | 73.9% to 94.5% | 77.5% of answers can be acted on at probability 0.89 or more |
| calgary_discretionary_use | classify | 87.5% | 73.9% to 94.5% | 15.0% of answers can be acted on at probability 0.67 or more |
| capital_or_operating | classify | 87.5% | 73.9% to 94.5% | 77.5% of answers can be acted on at probability 0.59 or more |
| conclusion_agrees | verify | 87.5% | 73.9% to 94.5% | 75.0% of answers can be acted on at probability 0.78 or more |
| crash_form_check | verify | 87.5% | 73.9% to 94.5% | 25.0% of answers can be acted on at probability 0.91 or more |
| defense_for_technique | match | 87.5% | 73.9% to 94.5% | 77.5% of answers can be acted on at probability 0.88 or more |
| function_description | match | 87.5% | 73.9% to 94.5% | 82.5% of answers can be acted on at probability 0.62 or more |
| injury_event_code | classify | 87.5% | 73.9% to 94.5% | 85.0% of answers can be acted on at probability 0.80 or more |
| kitchen_closed_by_inspector | classify | 87.5% | 73.9% to 94.5% | 55.0% of answers can be acted on at probability 0.63 or more |
| licence_of_notice | match | 87.5% | 73.9% to 94.5% | 87.5% of answers can be acted on at probability 0.57 or more |
| new_drug_application_type | classify | 87.5% | 73.9% to 94.5% | 82.5% of answers can be acted on at probability 0.63 or more |
| p_value_for_statistic | compute | 87.5% | 73.9% to 94.5% | 90.0% of answers can be acted on at probability 0.44 or more |
| real_cfr_amendment_error | verify | 87.5% | 73.9% to 94.5% | 67.5% of answers can be acted on at probability 0.79 or more |
| rule_code_title | classify | 87.5% | 73.9% to 94.5% | 62.5% of answers can be acted on at probability 0.86 or more |
| same_product_listing | match | 87.5% | 73.9% to 94.5% | 67.5% of answers can be acted on at probability 0.75 or more |
| treasury_security_type | classify | 87.5% | 73.9% to 94.5% | 82.5% of answers can be acted on at probability 0.68 or more |
| version_installed | compute | 87.5% | 73.9% to 94.5% | 82.5% of answers can be acted on at probability 0.60 or more |
| works_tender_trade | classify | 87.5% | 73.9% to 94.5% | 85.0% of answers can be acted on at probability 0.99 or more |
| advisory_is_duplicate | match | 90.0% | 76.9% to 96.0% | 72.5% of answers can be acted on at probability 0.83 or more |
| attack_technique_of_act | classify | 90.0% | 76.9% to 96.0% | 77.5% of answers can be acted on at probability 0.89 or more |
| audit_questioned_costs | read | 90.0% | 76.9% to 96.0% | 80.0% of answers can be acted on at probability 0.84 or more |
| bank_fails_within_two_years | forecast | 90.0% | 76.9% to 96.0% | 80.0% of answers can be acted on at probability 0.61 or more |
| breach_data_location | classify | 90.0% | 76.9% to 96.0% | 67.5% of answers can be acted on at probability 0.72 or more |
| breach_type | classify | 90.0% | 76.9% to 96.0% | 82.5% of answers can be acted on at probability 0.79 or more |
| bridge_summary_checks | compute | 90.0% | 76.9% to 96.0% | 77.5% of answers can be acted on at probability 0.87 or more |
| control_behind_test | match | 90.0% | 76.9% to 96.0% | 77.5% of answers can be acted on at probability 0.87 or more |
| denied_claim_treatment_type | classify | 90.0% | 76.9% to 96.0% | 77.5% of answers can be acted on at probability 0.99 or more |
| diagnosis_code_lookup | match | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.75 or more |
| file_survives_commands | compute | 90.0% | 76.9% to 96.0% | 75.0% of answers can be acted on at probability 0.75 or more |
| flaw_weakness_type | classify | 90.0% | 76.9% to 96.0% | 90.0% of answers can be acted on at probability 0.50 or more |
| import_code_industry | classify | 90.0% | 76.9% to 96.0% | 70.0% of answers can be acted on at probability 0.94 or more |
| industry_for_job_description | classify | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.78 or more |
| issue_component | match | 90.0% | 76.9% to 96.0% | 82.5% of answers can be acted on at probability 0.75 or more |
| meeting_invite_check | verify | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.68 or more |
| political_ad_report_on_time | compute | 90.0% | 76.9% to 96.0% | 50.0% of answers can be acted on at probability 0.58 or more |
| product_recalled_from_buyers | forecast | 90.0% | 76.9% to 96.0% | 77.5% of answers can be acted on at probability 0.59 or more |
| readmission_measures_counted | compute | 90.0% | 76.9% to 96.0% | 70.0% of answers can be acted on at probability 0.82 or more |
| real_p_value_too_small | compute | 90.0% | 76.9% to 96.0% | 82.5% of answers can be acted on at probability 0.65 or more |
| support_request_moved | classify | 90.0% | 76.9% to 96.0% | 87.5% of answers can be acted on at probability 0.68 or more |
| support_request_queue | classify | 90.0% | 76.9% to 96.0% | 82.5% of answers can be acted on at probability 0.81 or more |
| trademark_class | classify | 90.0% | 76.9% to 96.0% | 82.5% of answers can be acted on at probability 0.87 or more |
| uk_occupation_code | match | 90.0% | 76.9% to 96.0% | 87.5% of answers can be acted on at probability 0.65 or more |
| union_election_tally | compute | 90.0% | 76.9% to 96.0% | 92.5% of answers can be acted on at probability 0.56 or more |
| unsafe_product_risk | classify | 90.0% | 76.9% to 96.0% | 87.5% of answers can be acted on at probability 0.93 or more |
| xbrl_tag_for_definition | match | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.65 or more |
| assessment_ratio_check | compute | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.58 or more |
| audit_finding_fix | match | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.67 or more |
| canada_drug_schedule | classify | 92.5% | 80.1% to 97.4% | 80.0% of answers can be acted on at probability 0.83 or more |
| chain_proposal_type | classify | 92.5% | 80.1% to 97.4% | 60.0% of answers can be acted on at probability 0.95 or more |
| command_does_what_is_asked | verify | 92.5% | 80.1% to 97.4% | 80.0% of answers can be acted on at probability 0.64 or more |
| course_equivalent_at_other_college | match | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.70 or more |
| diff_matches_message | verify | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.73 or more |
| duplicate_payment | verify | 92.5% | 80.1% to 97.4% | 72.5% of answers can be acted on at probability 0.68 or more |
| flaky_test_or_not | classify | 92.5% | 80.1% to 97.4% | 82.5% of answers can be acted on at probability 0.69 or more |
| form_d_amounts_check | compute | 92.5% | 80.1% to 97.4% | 82.5% of answers can be acted on at probability 0.87 or more |
| fund_fee_table_check | compute | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.66 or more |
| import_duty_due | compute | 92.5% | 80.1% to 97.4% | 80.0% of answers can be acted on at probability 0.77 or more |
| inventory_entry_matches_flaw | verify | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.61 or more |
| largest_change_in_series | compute | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.66 or more |
| line_item_tag | match | 92.5% | 80.1% to 97.4% | 90.0% of answers can be acted on at probability 0.73 or more |
| main_mesh_heading | match | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.65 or more |
| organisation_name_match | match | 92.5% | 80.1% to 97.4% | 90.0% of answers can be acted on at probability 0.65 or more |
| patent_claim_reference | verify | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.53 or more |
| program_code_for_description | match | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.61 or more |
| questioned_cost_amount | read | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.98 or more |
| recall_reached_state | read | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.66 or more |
| workflow_starts | compute | 92.5% | 80.1% to 97.4% | 65.0% of answers can be acted on at probability 0.76 or more |
| air_quality_category | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.53 or more |
| auction_bid_to_cover | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| contract_goods_works_services | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.51 or more |
| contract_silent_change | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.56 or more |
| device_problem_code | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.58 or more |
| doj_case_topic | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.59 or more |
| electronics_shelf | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.93 or more |
| grain_lot_grade | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.63 or more |
| industry_code_match | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.65 or more |
| news_code_for_definition | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.50 or more |
| pack_total_active_ingredient | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.54 or more |
| patent_claim_parent | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.42 or more |
| real_travel_claim_total | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.56 or more |
| real_type_a_threshold | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.53 or more |
| recall_unit_check | read | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.51 or more |
| retraction_reason | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.43 or more |
| rule_action_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.49 or more |
| typed_record_check | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.50 or more |
| vehicle_movement_before_crash | read | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.53 or more |
| appeal_reasoning_direction | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.59 or more |
| bank_enforcement_type | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.58 or more |
| billing_code_description | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.45 or more |
| claim_presented_date | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.70 or more |
| command_for_task | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.64 or more |
| contract_clause_heading | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.68 or more |
| contract_entry_matches_notice | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| diagnosis_age_conflict | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.52 or more |
| discharge_within_limit | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.86 or more |
| discount_window_record_check | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.56 or more |
| fed_release_topic | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.49 or more |
| immigration_petition_type | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.41 or more |
| incident_report_on_time | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.53 or more |
| installed_version_affected | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.54 or more |
| listing_answers_question | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.53 or more |
| notice_issuing_agency | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.37 or more |
| plan_benefit_statement | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.88 or more |
| policy_wording_meaning | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.72 or more |
| procedure_code_from_table | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.51 or more |
| program_output | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.56 or more |
| real_hospital_report_error | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.73 or more |
| recall_record_answer | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.73 or more |
| recalled_lot_match | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.69 or more |
| regulation_heading_match | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| release_that_has_the_change | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.52 or more |
| shipping_paper_matches_table | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.76 or more |
| spec_cited_standard_listed | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.52 or more |
| statement_in_news_story | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.74 or more |
| support_reply_match | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.30 or more |
| team_that_must_review | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.58 or more |
| translation_matches | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.56 or more |
| unsafe_product_category | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| advisory_names_fixed_version | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.70 or more |
| allergen_statement_names | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.57 or more |
| api_operation_for_task | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.83 or more |
| aviation_probable_cause | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.53 or more |
| bdc_loan_marked_below_90 | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.89 or more |
| case_citation_check | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.72 or more |
| chain_vote_tally | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.81 or more |
| citation_statement_check | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.84 or more |
| claim_vs_doj_release | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.75 or more |
| claim_vs_fed_document | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.69 or more |
| claim_vs_fed_paper | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.86 or more |
| claim_vs_medicines_alert | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.86 or more |
| claim_vs_prospectus | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.66 or more |
| claim_vs_regulation | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.53 or more |
| claim_vs_sec_complaint | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.77 or more |
| contract_term_date_or_unstated | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.96 or more |
| cot_speculators_net_long | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| delivery_matches_order | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.48 or more |
| diagnosis_codes_together | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.59 or more |
| disaster_federal_share | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| effect_size_from_scores | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.79 or more |
| emissions_allowances_surrendered | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.92 or more |
| fails_to_deliver_value | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.65 or more |
| flood_claim_dates_conflict | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.68 or more |
| indicator_for_definition | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.51 or more |
| job_ad_answer_check | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.88 or more |
| job_notice_matches_order | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| news_headline | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.79 or more |
| notice_open_to_whom | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.84 or more |
| occupation_for_duties | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.48 or more |
| pension_funding_status | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.64 or more |
| plan_cost_lookup | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| prospectus_section | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.77 or more |
| real_balance_sheet_mismatch | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.96 or more |
| real_low_risk_claim | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.82 or more |
| real_water_violation_value | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.57 or more |
| recall_covers_vehicle | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.73 or more |
| recall_same_defect_two_countries | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.70 or more |
| setting_passes_audit | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.51 or more |
| standard_drug_name_match | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.51 or more |
| storm_casualties_reported | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.55 or more |
| system_past_support | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |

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
- `injured_body_part-a4d393d1dd84`: answered **shoulder** at 1.00, right answer **wrist**. Label from: publisher field. Evidence: `{"injury": "Sprain/Strain, wrist.", "event": "Lost balance"}`
- `trademark_class-0509baa87022`: answered **37** at 1.00, right answer **40**. Label from: publisher field. Evidence: `{"class": "040"}`
- `injured_body_part-986e9b6a92b1`: answered **back_lower** at 1.00, right answer **back_upper**. Label from: publisher field. Evidence: `{"injury": "Sprain/Strain, upper back.", "event": "Other (describe in narrative)"}`
- `audit_finding_part-29dfc4d89651`: answered **condition** at 1.00, right answer **cause**. Label from: publisher field. Evidence: `{"heading": "cause", "finding": "2025-003"}`
- `study_type-ed3e05d7afb4`: answered **observational** at 1.00, right answer **validation**. Label from: publisher field. Evidence: `{"publication_types": ["Research Support, Non-U.S. Gov't", "research-article", "Validation Study", "Journal Article"]}`
