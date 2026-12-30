# Report card: jev-1.16.0

19783 test items, 495 task families. Accuracy **78.2%** (95% interval 77.6% to 78.8%). A call that failed counts as wrong (0).

| Measure | Value |
|---|---|
| Cost per 1,000 decisions | $0.012 |
| Response time, median / 95th percentile | 73 / 207 ms |
| Calibration error (0 is best) | 0.053 |
| Brier score (0 is best) | 0.295 |
| Share of decisions code can take at 5% error | 55.8% |

## Task families, weakest first

| Family | Needs | Accuracy | 95% interval | Acting at 5% error |
|---|---|---|---|---|
| civil_case_duration | forecast | 20.0% | 10.5% to 34.8% | 7.5% of answers can be acted on at probability 0.56 or more |
| federal_withholding | compute | 20.0% | 10.5% to 34.8% | no threshold reaches it |
| real_filing_error_term | compute | 22.5% | 12.3% to 37.5% | 2.5% of answers can be acted on at probability 0.88 or more |
| guideline_range | compute | 25.0% | 14.2% to 40.2% | 5.0% of answers can be acted on at probability 0.86 or more |
| hospital_discharge_destination | forecast | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| work_guarantee_owed | compute | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| civil_case_ending | forecast | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| citation_reduced_on_appeal | forecast | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| fuel_stock_out_length | forecast | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| generator_technology | classify | 30.0% | 18.1% to 45.4% | 2.5% of answers can be acted on at probability 0.91 or more |
| driver_hours_limit | compute | 32.5% | 20.1% to 48.0% | 12.5% of answers can be acted on at probability 0.74 or more |
| mine_penalty_after_contest | forecast | 32.5% | 20.1% to 48.0% | 2.5% of answers can be acted on at probability 0.54 or more |
| retention_period | classify | 32.5% | 20.1% to 48.0% | 7.5% of answers can be acted on at probability 0.74 or more |
| issue_outcome | forecast | 35.0% | 22.1% to 50.5% | 7.5% of answers can be acted on at probability 0.94 or more |
| per_diem_total | compute | 35.0% | 22.1% to 50.5% | no threshold reaches it |
| real_retail_barcode_check_digit | compute | 35.0% | 22.1% to 50.5% | no threshold reaches it |
| device_cleared_within_90_days | forecast | 37.5% | 24.2% to 53.0% | 2.5% of answers can be acted on at probability 0.93 or more |
| drug_recall_severity | classify | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| kitchen_reinspection_grade | forecast | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| ambulance_call_outcome | forecast | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| insurance_complaint_moved_insurer | forecast | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| la_inspection_result | forecast | 40.0% | 26.3% to 55.4% | 2.5% of answers can be acted on at probability 0.86 or more |
| mine_penalty_amount | compute | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| orphan_designation_dropped | forecast | 40.0% | 26.3% to 55.4% | 2.5% of answers can be acted on at probability 0.92 or more |
| transfer_stay_payment | compute | 40.0% | 26.3% to 55.4% | 20.0% of answers can be acted on at probability 0.91 or more |
| card_merchant_category | classify | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| commit_introduced_bug | forecast | 42.5% | 28.5% to 57.8% | 2.5% of answers can be acted on at probability 0.95 or more |
| outbreak_over_two_weeks | forecast | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| retailer_gone_in_three_years | forecast | 42.5% | 28.5% to 57.8% | 2.5% of answers can be acted on at probability 0.91 or more |
| vendor_fix_shipped | forecast | 42.5% | 28.5% to 57.8% | 2.5% of answers can be acted on at probability 0.91 or more |
| carrier_maintenance_measure | compute | 45.0% | 30.7% to 60.2% | 15.0% of answers can be acted on at probability 0.67 or more |
| change_inside_window | compute | 45.0% | 30.7% to 60.2% | 2.5% of answers can be acted on at probability 0.96 or more |
| income_tax_on_wages | compute | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| pesticide_signal_word | classify | 45.0% | 30.7% to 60.2% | 2.5% of answers can be acted on at probability 0.98 or more |
| readmission_penalty_next_year | forecast | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| snap_benefit_amount | compute | 45.0% | 30.7% to 60.2% | 22.5% of answers can be acted on at probability 0.97 or more |
| access_request_outcome | forecast | 47.5% | 32.9% to 62.5% | 22.5% of answers can be acted on at probability 0.55 or more |
| care_grade_next_inspection | forecast | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| dam_hazard_class | classify | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| england_next_inspection_grade | forecast | 47.5% | 32.9% to 62.5% | 5.0% of answers can be acted on at probability 0.76 or more |
| issue_priority | classify | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| nyc_housing_violation_class | classify | 47.5% | 32.9% to 62.5% | 10.0% of answers can be acted on at probability 0.77 or more |
| outbreak_cause | forecast | 47.5% | 32.9% to 62.5% | 17.5% of answers can be acted on at probability 0.75 or more |
| petition_support | forecast | 47.5% | 32.9% to 62.5% | 2.5% of answers can be acted on at probability 0.72 or more |
| real_college_figure_corrected | verify | 47.5% | 32.9% to 62.5% | 2.5% of answers can be acted on at probability 0.89 or more |
| sentence_vs_guideline_range | forecast | 47.5% | 32.9% to 62.5% | 5.0% of answers can be acted on at probability 0.99 or more |
| support_request_closed | forecast | 47.5% | 32.9% to 62.5% | 7.5% of answers can be acted on at probability 0.93 or more |
| vacancy_cancelled | forecast | 47.5% | 32.9% to 62.5% | 5.0% of answers can be acted on at probability 0.76 or more |
| aircraft_defect_comes_back | forecast | 50.0% | 35.2% to 64.8% | 20.0% of answers can be acted on at probability 0.85 or more |
| audit_material_weakness | classify | 50.0% | 35.2% to 64.8% | 5.0% of answers can be acted on at probability 0.91 or more |
| curriculum_aim_year | classify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| fix_belongs_on_stable | classify | 50.0% | 35.2% to 64.8% | 5.0% of answers can be acted on at probability 0.85 or more |
| money_fund_holding_category | classify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| nyc_construction_violation_class | classify | 50.0% | 35.2% to 64.8% | 2.5% of answers can be acted on at probability 1.00 or more |
| order_line_later_credited | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| paper_later_retracted | forecast | 50.0% | 35.2% to 64.8% | 20.0% of answers can be acted on at probability 0.87 or more |
| proxy_vote_cast | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| pupil_mistake | compute | 50.0% | 35.2% to 64.8% | 17.5% of answers can be acted on at probability 0.94 or more |
| rule_significance | classify | 50.0% | 35.2% to 64.8% | 2.5% of answers can be acted on at probability 1.00 or more |
| type_a_program_count | compute | 50.0% | 35.2% to 64.8% | 7.5% of answers can be acted on at probability 0.84 or more |
| aviation_accident_event | classify | 52.5% | 37.5% to 67.1% | 17.5% of answers can be acted on at probability 0.97 or more |
| citation_class | classify | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| cleared_device_later_recalled | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| household_premium | compute | 52.5% | 37.5% to 67.1% | 30.0% of answers can be acted on at probability 0.88 or more |
| irish_planning_refused | forecast | 52.5% | 37.5% to 67.1% | 2.5% of answers can be acted on at probability 0.83 or more |
| learner_course_result | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| phone_number_type | classify | 52.5% | 37.5% to 67.1% | 2.5% of answers can be acted on at probability 1.00 or more |
| real_recall_device_identifier | compute | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| residue_presumptive_violation | classify | 52.5% | 37.5% to 67.1% | 5.0% of answers can be acted on at probability 0.78 or more |
| trademark_maintenance_window | compute | 52.5% | 37.5% to 67.1% | 17.5% of answers can be acted on at probability 0.79 or more |
| vendor_severity_rating | classify | 52.5% | 37.5% to 67.1% | 15.0% of answers can be acted on at probability 0.80 or more |
| audit_finding_repeats | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| denied_claim_overturned | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| food_recall_severity | classify | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| invoice_paid_late | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| medicare_claim_improper | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| pull_request_merged | forecast | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 0.82 or more |
| retail_barcode_check_digit | compute | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| rule_on_schedule | forecast | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 0.79 or more |
| sba_loan_charged_off | forecast | 55.0% | 39.8% to 69.3% | 7.5% of answers can be acted on at probability 0.79 or more |
| spill_case_open_after_year | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| uk_product_risk_level | classify | 55.0% | 39.8% to 69.3% | 10.0% of answers can be acted on at probability 0.92 or more |
| unhealthy_air_next_day | forecast | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 0.93 or more |
| complaint_leads_to_notice | forecast | 57.5% | 42.2% to 71.5% | 2.5% of answers can be acted on at probability 0.79 or more |
| crash_worst_injury | forecast | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| faulty_file | match | 57.5% | 42.2% to 71.5% | 17.5% of answers can be acted on at probability 0.99 or more |
| filing_which_figure_is_wrong | compute | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| job_training_level | classify | 57.5% | 42.2% to 71.5% | 22.5% of answers can be acted on at probability 0.86 or more |
| log_level | classify | 57.5% | 42.2% to 71.5% | 12.5% of answers can be acted on at probability 0.96 or more |
| mot_worst_defect | classify | 57.5% | 42.2% to 71.5% | 32.5% of answers can be acted on at probability 0.73 or more |
| pay_gap_report_late | forecast | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| percent_total_missing | read | 57.5% | 42.2% to 71.5% | 25.0% of answers can be acted on at probability 0.99 or more |
| qualification_subject_area | classify | 57.5% | 42.2% to 71.5% | 37.5% of answers can be acted on at probability 0.97 or more |
| real_barcode_error | compute | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| broadband_funding_outcome | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| cattle_average_price_check | compute | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| civil_judgment_winner | forecast | 60.0% | 44.6% to 73.7% | 5.0% of answers can be acted on at probability 0.84 or more |
| company_sector_from_name | classify | 60.0% | 44.6% to 73.7% | 32.5% of answers can be acted on at probability 1.00 or more |
| coursework_reaches_pass | compute | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| flood_claim_paid | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| lei_checksum | compute | 60.0% | 44.6% to 73.7% | 2.5% of answers can be acted on at probability 0.84 or more |
| opinion_role | classify | 60.0% | 44.6% to 73.7% | 25.0% of answers can be acted on at probability 0.97 or more |
| petition_accepted | classify | 60.0% | 44.6% to 73.7% | 12.5% of answers can be acted on at probability 1.00 or more |
| real_benefit_payment_error | compute | 60.0% | 44.6% to 73.7% | 17.5% of answers can be acted on at probability 0.77 or more |
| renewable_project_decision | forecast | 60.0% | 44.6% to 73.7% | 10.0% of answers can be acted on at probability 0.72 or more |
| school_admissions_decision | classify | 60.0% | 44.6% to 73.7% | 10.0% of answers can be acted on at probability 0.82 or more |
| standard_for_title | match | 60.0% | 44.6% to 73.7% | 32.5% of answers can be acted on at probability 0.89 or more |
| access_request_institution | classify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| audit_finding_category | classify | 62.5% | 47.0% to 75.8% | 17.5% of answers can be acted on at probability 0.89 or more |
| complaint_program | classify | 62.5% | 47.0% to 75.8% | 25.0% of answers can be acted on at probability 1.00 or more |
| employment_claim_type | classify | 62.5% | 47.0% to 75.8% | 27.5% of answers can be acted on at probability 0.94 or more |
| eu_corrigendum_reading | verify | 62.5% | 47.0% to 75.8% | 7.5% of answers can be acted on at probability 0.90 or more |
| flaw_attack_automatable | classify | 62.5% | 47.0% to 75.8% | 7.5% of answers can be acted on at probability 0.86 or more |
| flaw_exploited_later | forecast | 62.5% | 47.0% to 75.8% | 2.5% of answers can be acted on at probability 0.92 or more |
| fund_holding_asset_class | classify | 62.5% | 47.0% to 75.8% | 62.5% of answers can be acted on at probability 0.76 or more |
| mine_accident_class | classify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| paediatric_study_waived | forecast | 62.5% | 47.0% to 75.8% | 2.5% of answers can be acted on at probability 0.89 or more |
| promotion_pay_rate | compute | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| real_corrected_wording | verify | 62.5% | 47.0% to 75.8% | 20.0% of answers can be acted on at probability 0.97 or more |
| real_percent_error | compute | 62.5% | 47.0% to 75.8% | 32.5% of answers can be acted on at probability 0.99 or more |
| sale_still_on_next_month | forecast | 62.5% | 47.0% to 75.8% | 10.0% of answers can be acted on at probability 0.79 or more |
| violation_severity_class | classify | 62.5% | 47.0% to 75.8% | 5.0% of answers can be acted on at probability 0.98 or more |
| country_income_group | classify | 65.0% | 49.5% to 77.9% | 60.0% of answers can be acted on at probability 0.84 or more |
| device_recall_severity | classify | 65.0% | 49.5% to 77.9% | 7.5% of answers can be acted on at probability 0.98 or more |
| exception_to_raise | classify | 65.0% | 49.5% to 77.9% | 22.5% of answers can be acted on at probability 1.00 or more |
| federal_purchase_category | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| flaw_severity | classify | 65.0% | 49.5% to 77.9% | 32.5% of answers can be acted on at probability 0.80 or more |
| house_sale_price_band | forecast | 65.0% | 49.5% to 77.9% | 2.5% of answers can be acted on at probability 1.00 or more |
| mine_injury_severity | forecast | 65.0% | 49.5% to 77.9% | 20.0% of answers can be acted on at probability 1.00 or more |
| premium_rebate_owed | compute | 65.0% | 49.5% to 77.9% | 57.5% of answers can be acted on at probability 0.65 or more |
| protein_structure_class | classify | 65.0% | 49.5% to 77.9% | 25.0% of answers can be acted on at probability 0.98 or more |
| rule_dropped | forecast | 65.0% | 49.5% to 77.9% | 10.0% of answers can be acted on at probability 0.89 or more |
| sanctions_alias_match | match | 65.0% | 49.5% to 77.9% | 17.5% of answers can be acted on at probability 0.93 or more |
| xbrl_debit_or_credit | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| appeal_deadline | compute | 67.5% | 52.0% to 79.9% | 17.5% of answers can be acted on at probability 0.99 or more |
| cron_next_run | compute | 67.5% | 52.0% to 79.9% | 35.0% of answers can be acted on at probability 0.78 or more |
| cvss_score_matches_vector | compute | 67.5% | 52.0% to 79.9% | 22.5% of answers can be acted on at probability 0.68 or more |
| fed_document_type | classify | 67.5% | 52.0% to 79.9% | 17.5% of answers can be acted on at probability 0.98 or more |
| federal_job_grade | classify | 67.5% | 52.0% to 79.9% | 5.0% of answers can be acted on at probability 0.91 or more |
| irish_planning_appeal | forecast | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| licence_category | classify | 67.5% | 52.0% to 79.9% | 50.0% of answers can be acted on at probability 0.93 or more |
| mot_fails_next_year | forecast | 67.5% | 52.0% to 79.9% | 12.5% of answers can be acted on at probability 0.92 or more |
| museum_object_class | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| pesticide_product_type | classify | 67.5% | 52.0% to 79.9% | 50.0% of answers can be acted on at probability 0.95 or more |
| planned_retirement_kept | forecast | 67.5% | 52.0% to 79.9% | 22.5% of answers can be acted on at probability 0.83 or more |
| principal_diagnosis_edit | classify | 67.5% | 52.0% to 79.9% | 60.0% of answers can be acted on at probability 0.84 or more |
| question_department | classify | 67.5% | 52.0% to 79.9% | 50.0% of answers can be acted on at probability 0.90 or more |
| veterans_appeal_granted | forecast | 67.5% | 52.0% to 79.9% | 15.0% of answers can be acted on at probability 0.92 or more |
| college_closes_within_three_years | forecast | 70.0% | 54.6% to 81.9% | 30.0% of answers can be acted on at probability 0.85 or more |
| commit_later_reverted | forecast | 70.0% | 54.6% to 81.9% | 2.5% of answers can be acted on at probability 0.94 or more |
| copyright_renewed | forecast | 70.0% | 54.6% to 81.9% | 17.5% of answers can be acted on at probability 0.65 or more |
| depreciation_deduction | compute | 70.0% | 54.6% to 81.9% | 25.0% of answers can be acted on at probability 1.00 or more |
| device_risk_class | classify | 70.0% | 54.6% to 81.9% | 5.0% of answers can be acted on at probability 0.97 or more |
| france_recall_category | classify | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| log_line_source | match | 70.0% | 54.6% to 81.9% | 7.5% of answers can be acted on at probability 0.96 or more |
| small_business_award_agency | classify | 70.0% | 54.6% to 81.9% | 52.5% of answers can be acted on at probability 0.83 or more |
| spec_division | classify | 70.0% | 54.6% to 81.9% | 57.5% of answers can be acted on at probability 0.94 or more |
| water_limit_exceeded_again | forecast | 70.0% | 54.6% to 81.9% | 5.0% of answers can be acted on at probability 0.90 or more |
| brand_reported_again | forecast | 72.5% | 57.2% to 83.9% | 2.5% of answers can be acted on at probability 0.83 or more |
| broadcast_complaint_upheld | forecast | 72.5% | 57.2% to 83.9% | 17.5% of answers can be acted on at probability 0.83 or more |
| caller_number_reported_again | forecast | 72.5% | 57.2% to 83.9% | 10.0% of answers can be acted on at probability 0.90 or more |
| commit_change_type | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| correction_by_publisher | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| drug_label_section | classify | 72.5% | 57.2% to 83.9% | 32.5% of answers can be acted on at probability 1.00 or more |
| flight_arrives_late | forecast | 72.5% | 57.2% to 83.9% | 15.0% of answers can be acted on at probability 0.91 or more |
| fresh_item_runs_out_tomorrow | forecast | 72.5% | 57.2% to 83.9% | 7.5% of answers can be acted on at probability 0.85 or more |
| kitchen_next_inspection | forecast | 72.5% | 57.2% to 83.9% | 25.0% of answers can be acted on at probability 0.87 or more |
| spec_dual_units_check | compute | 72.5% | 57.2% to 83.9% | 45.0% of answers can be acted on at probability 0.96 or more |
| tariff_heading | match | 72.5% | 57.2% to 83.9% | 67.5% of answers can be acted on at probability 0.94 or more |
| which_version_is_fixed | verify | 72.5% | 57.2% to 83.9% | 12.5% of answers can be acted on at probability 0.99 or more |
| complaint_product | classify | 73.9% | 53.5% to 87.5% | 60.9% of answers can be acted on at probability 0.99 or more |
| aid_return_on_withdrawal | compute | 75.0% | 59.8% to 85.8% | 25.0% of answers can be acted on at probability 0.78 or more |
| aircraft_defect_system | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| calgary_discretionary_use | classify | 75.0% | 59.8% to 85.8% | 12.5% of answers can be acted on at probability 0.78 or more |
| charity_purpose | classify | 75.0% | 59.8% to 85.8% | 57.5% of answers can be acted on at probability 0.98 or more |
| citizen_request_type | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| commit_that_caused_bug | match | 75.0% | 59.8% to 85.8% | 32.5% of answers can be acted on at probability 0.97 or more |
| device_incident_outcome | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| diagnosis_payment_category | classify | 75.0% | 59.8% to 85.8% | 55.0% of answers can be acted on at probability 0.94 or more |
| diagnosis_severity_level | classify | 75.0% | 59.8% to 85.8% | 60.0% of answers can be acted on at probability 0.74 or more |
| factory_output_next_month | forecast | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| function_was_altered | verify | 75.0% | 59.8% to 85.8% | 2.5% of answers can be acted on at probability 0.96 or more |
| injured_body_part | read | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| line_item_statement | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| migration_before_or_after_deploy | classify | 75.0% | 59.8% to 85.8% | 57.5% of answers can be acted on at probability 0.79 or more |
| next_hop_for_address | compute | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| next_version_number | classify | 75.0% | 59.8% to 85.8% | 5.0% of answers can be acted on at probability 1.00 or more |
| occupation_for_job_description | match | 75.0% | 59.8% to 85.8% | 60.0% of answers can be acted on at probability 0.96 or more |
| private_issuer_industry | classify | 75.0% | 59.8% to 85.8% | 60.0% of answers can be acted on at probability 0.89 or more |
| route_origin_validity | compute | 75.0% | 59.8% to 85.8% | 10.0% of answers can be acted on at probability 0.99 or more |
| sf_permit_expires | forecast | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| tariff_ruling_chapter | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| truck_out_of_service | classify | 75.0% | 59.8% to 85.8% | 25.0% of answers can be acted on at probability 0.83 or more |
| us_school_closes_next_year | forecast | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| api_error_status | classify | 77.5% | 62.5% to 87.7% | 55.0% of answers can be acted on at probability 0.98 or more |
| arrival_weather_turns_low | forecast | 77.5% | 62.5% to 87.7% | 5.0% of answers can be acted on at probability 0.99 or more |
| cited_authority | match | 77.5% | 62.5% to 87.7% | 62.5% of answers can be acted on at probability 0.61 or more |
| course_funding_type | classify | 77.5% | 62.5% to 87.7% | 50.0% of answers can be acted on at probability 0.87 or more |
| device_review_panel | classify | 77.5% | 62.5% to 87.7% | 30.0% of answers can be acted on at probability 0.94 or more |
| document_kind | classify | 77.5% | 62.5% to 87.7% | 57.5% of answers can be acted on at probability 0.97 or more |
| electricity_bill_amount | compute | 77.5% | 62.5% to 87.7% | 37.5% of answers can be acted on at probability 1.00 or more |
| fuel_runs_out_next_week | forecast | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| hazard_label_check | verify | 77.5% | 62.5% to 87.7% | 32.5% of answers can be acted on at probability 0.86 or more |
| industry_of_product | classify | 77.5% | 62.5% to 87.7% | 60.0% of answers can be acted on at probability 0.88 or more |
| issue_team | classify | 77.5% | 62.5% to 87.7% | 52.5% of answers can be acted on at probability 0.91 or more |
| kitchen_closed_by_inspector | classify | 77.5% | 62.5% to 87.7% | 70.0% of answers can be acted on at probability 0.81 or more |
| kitchen_inspection_item | classify | 77.5% | 62.5% to 87.7% | 50.0% of answers can be acted on at probability 0.97 or more |
| payment_account_code | match | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| preprint_subject | classify | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| real_pay_gap_contradiction | verify | 77.5% | 62.5% to 87.7% | 17.5% of answers can be acted on at probability 0.94 or more |
| study_type | classify | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| yield_curve_inverted | compute | 77.5% | 62.5% to 87.7% | 65.0% of answers can be acted on at probability 0.68 or more |
| audit_finding_part | classify | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| bill_policy_area | classify | 80.0% | 65.2% to 89.5% | 60.0% of answers can be acted on at probability 0.97 or more |
| enrolment_table_adds_up | verify | 80.0% | 65.2% to 89.5% | 42.5% of answers can be acted on at probability 0.93 or more |
| federal_job_series | classify | 80.0% | 65.2% to 89.5% | 62.5% of answers can be acted on at probability 0.71 or more |
| journal_entry_account | match | 80.0% | 65.2% to 89.5% | 67.5% of answers can be acted on at probability 0.78 or more |
| licences_fit_together | classify | 80.0% | 65.2% to 89.5% | 32.5% of answers can be acted on at probability 0.73 or more |
| member_cost_share | compute | 80.0% | 65.2% to 89.5% | 55.0% of answers can be acted on at probability 0.84 or more |
| merge_company_records | match | 80.0% | 65.2% to 89.5% | 22.5% of answers can be acted on at probability 0.98 or more |
| mixture_skin_hazard | compute | 80.0% | 65.2% to 89.5% | 55.0% of answers can be acted on at probability 0.87 or more |
| network_equipment_type | classify | 80.0% | 65.2% to 89.5% | 70.0% of answers can be acted on at probability 0.83 or more |
| nserc_evaluation_group | classify | 80.0% | 65.2% to 89.5% | 57.5% of answers can be acted on at probability 0.89 or more |
| rail_accident_cause | classify | 80.0% | 65.2% to 89.5% | 40.0% of answers can be acted on at probability 1.00 or more |
| real_spec_unit_mismatch | compute | 80.0% | 65.2% to 89.5% | 2.5% of answers can be acted on at probability 0.99 or more |
| referee_verdict | classify | 80.0% | 65.2% to 89.5% | 12.5% of answers can be acted on at probability 1.00 or more |
| research_award_directorate | classify | 80.0% | 65.2% to 89.5% | 65.0% of answers can be acted on at probability 0.87 or more |
| retracted_paper_field | classify | 80.0% | 65.2% to 89.5% | 60.0% of answers can be acted on at probability 0.96 or more |
| story_filed_under_topic | classify | 80.0% | 65.2% to 89.5% | 27.5% of answers can be acted on at probability 0.91 or more |
| audit_finding_recommendation | match | 82.5% | 68.0% to 91.3% | 70.0% of answers can be acted on at probability 0.95 or more |
| call_time_allowed | compute | 82.5% | 68.0% to 91.3% | 20.0% of answers can be acted on at probability 0.95 or more |
| capacity_use_check | compute | 82.5% | 68.0% to 91.3% | 57.5% of answers can be acted on at probability 0.94 or more |
| chain_proposal_outcome | forecast | 82.5% | 68.0% to 91.3% | 62.5% of answers can be acted on at probability 0.60 or more |
| cheapest_shop_for_quantity | compute | 82.5% | 68.0% to 91.3% | 67.5% of answers can be acted on at probability 0.72 or more |
| dangerous_goods_segregation | verify | 82.5% | 68.0% to 91.3% | 82.5% of answers can be acted on at probability 0.81 or more |
| essential_skill | match | 82.5% | 68.0% to 91.3% | 67.5% of answers can be acted on at probability 0.92 or more |
| flaw_access_needed | classify | 82.5% | 68.0% to 91.3% | 72.5% of answers can be acted on at probability 0.90 or more |
| flood_alert_escalates | forecast | 82.5% | 68.0% to 91.3% | 22.5% of answers can be acted on at probability 0.77 or more |
| fridge_energy_limit_check | compute | 82.5% | 68.0% to 91.3% | 55.0% of answers can be acted on at probability 0.93 or more |
| grant_activity_category | classify | 82.5% | 68.0% to 91.3% | 57.5% of answers can be acted on at probability 0.89 or more |
| issue_type | classify | 82.5% | 68.0% to 91.3% | 65.0% of answers can be acted on at probability 0.98 or more |
| la_permit_type | classify | 82.5% | 68.0% to 91.3% | 75.0% of answers can be acted on at probability 0.89 or more |
| mp_interest_category | classify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| nih_institute | classify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| patent_ipc_class | classify | 82.5% | 68.0% to 91.3% | 75.0% of answers can be acted on at probability 0.85 or more |
| pay_falls_below_minimum | compute | 82.5% | 68.0% to 91.3% | 27.5% of answers can be acted on at probability 0.82 or more |
| planned_generator_outcome | forecast | 82.5% | 68.0% to 91.3% | 52.5% of answers can be acted on at probability 0.52 or more |
| real_bug_still_in_code | verify | 82.5% | 68.0% to 91.3% | 10.0% of answers can be acted on at probability 0.94 or more |
| record_disposal_due | compute | 82.5% | 68.0% to 91.3% | 72.5% of answers can be acted on at probability 0.83 or more |
| rental_building_audit_tier | compute | 82.5% | 68.0% to 91.3% | 65.0% of answers can be acted on at probability 0.74 or more |
| support_case_type | classify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| support_same_question | match | 82.5% | 68.0% to 91.3% | 77.5% of answers can be acted on at probability 0.90 or more |
| task_from_another_job | verify | 82.5% | 68.0% to 91.3% | 72.5% of answers can be acted on at probability 0.91 or more |
| was_price_allowed | compute | 82.5% | 68.0% to 91.3% | 57.5% of answers can be acted on at probability 0.98 or more |
| work_injury_nature | classify | 82.5% | 68.0% to 91.3% | 70.0% of answers can be acted on at probability 0.99 or more |
| alternate_airport_needed | compute | 85.0% | 70.9% to 92.9% | 27.5% of answers can be acted on at probability 0.98 or more |
| apprenticeship_for_duties | match | 85.0% | 70.9% to 92.9% | 57.5% of answers can be acted on at probability 0.89 or more |
| audit_finding_requirement | classify | 85.0% | 70.9% to 92.9% | 80.0% of answers can be acted on at probability 0.99 or more |
| bank_item_for_definition | match | 85.0% | 70.9% to 92.9% | 75.0% of answers can be acted on at probability 0.85 or more |
| chain_proposal_type | classify | 85.0% | 70.9% to 92.9% | 87.5% of answers can be acted on at probability 0.76 or more |
| control_chart_signal | compute | 85.0% | 70.9% to 92.9% | 75.0% of answers can be acted on at probability 0.62 or more |
| curriculum_aim_builds_on | match | 85.0% | 70.9% to 92.9% | 55.0% of answers can be acted on at probability 0.78 or more |
| device_recall_cause | classify | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| device_type_for_clearance | match | 85.0% | 70.9% to 92.9% | 47.5% of answers can be acted on at probability 1.00 or more |
| disaster_damage_category | classify | 85.0% | 70.9% to 92.9% | 70.0% of answers can be acted on at probability 0.96 or more |
| energy_report_adds_up | compute | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| exempt_return_form | classify | 85.0% | 70.9% to 92.9% | 57.5% of answers can be acted on at probability 0.82 or more |
| flight_times_wrong_entry | verify | 85.0% | 70.9% to 92.9% | 67.5% of answers can be acted on at probability 0.58 or more |
| injury_event_code | classify | 85.0% | 70.9% to 92.9% | 62.5% of answers can be acted on at probability 0.99 or more |
| insider_transaction_code | classify | 85.0% | 70.9% to 92.9% | 50.0% of answers can be acted on at probability 0.98 or more |
| kitchen_score_check | compute | 85.0% | 70.9% to 92.9% | 82.5% of answers can be acted on at probability 0.69 or more |
| licence_of_notice | match | 85.0% | 70.9% to 92.9% | 82.5% of answers can be acted on at probability 0.68 or more |
| real_qualification_credit_mismatch | compute | 85.0% | 70.9% to 92.9% | 77.5% of answers can be acted on at probability 0.95 or more |
| real_typo_in_text | read | 85.0% | 70.9% to 92.9% | 82.5% of answers can be acted on at probability 0.66 or more |
| recall_refund_or_fix | forecast | 85.0% | 70.9% to 92.9% | 80.0% of answers can be acted on at probability 0.66 or more |
| sql_queries_agree | compute | 85.0% | 70.9% to 92.9% | 52.5% of answers can be acted on at probability 0.91 or more |
| test_file_for_change | match | 85.0% | 70.9% to 92.9% | 70.0% of answers can be acted on at probability 0.81 or more |
| uk_tax_topic | classify | 85.0% | 70.9% to 92.9% | 52.5% of answers can be acted on at probability 0.98 or more |
| vehicle_complaint_component | classify | 85.0% | 70.9% to 92.9% | 85.0% of answers can be acted on at probability 0.88 or more |
| audit_questioned_costs | read | 87.5% | 73.9% to 94.5% | 82.5% of answers can be acted on at probability 0.83 or more |
| bridge_falls_to_poor | forecast | 87.5% | 73.9% to 94.5% | 65.0% of answers can be acted on at probability 0.70 or more |
| canada_drug_schedule | classify | 87.5% | 73.9% to 94.5% | 77.5% of answers can be acted on at probability 0.85 or more |
| command_does_what_is_asked | verify | 87.5% | 73.9% to 94.5% | 77.5% of answers can be acted on at probability 0.72 or more |
| complaint_raises_standard | classify | 87.5% | 73.9% to 94.5% | 70.0% of answers can be acted on at probability 0.83 or more |
| cot_open_interest_check | compute | 87.5% | 73.9% to 94.5% | 72.5% of answers can be acted on at probability 0.89 or more |
| defense_for_technique | match | 87.5% | 73.9% to 94.5% | 80.0% of answers can be acted on at probability 0.87 or more |
| entity_other_name_match | match | 87.5% | 73.9% to 94.5% | 57.5% of answers can be acted on at probability 0.75 or more |
| flaky_test_or_not | classify | 87.5% | 73.9% to 94.5% | 77.5% of answers can be acted on at probability 0.73 or more |
| flood_building_rating_era | compute | 87.5% | 73.9% to 94.5% | 85.0% of answers can be acted on at probability 0.79 or more |
| funding_request_adds_up | verify | 87.5% | 73.9% to 94.5% | 45.0% of answers can be acted on at probability 0.98 or more |
| grocery_shelf_category | classify | 87.5% | 73.9% to 94.5% | 87.5% of answers can be acted on at probability 0.95 or more |
| import_code_industry | classify | 87.5% | 73.9% to 94.5% | 82.5% of answers can be acted on at probability 0.89 or more |
| new_drug_application_type | classify | 87.5% | 73.9% to 94.5% | 22.5% of answers can be acted on at probability 0.99 or more |
| payroll_tax_check | compute | 87.5% | 73.9% to 94.5% | 70.0% of answers can be acted on at probability 0.81 or more |
| pesticide_restricted_use | classify | 87.5% | 73.9% to 94.5% | 22.5% of answers can be acted on at probability 0.79 or more |
| real_impossible_caller_id | verify | 87.5% | 73.9% to 94.5% | 87.5% of answers can be acted on at probability 0.67 or more |
| real_net_contents_mismatch | compute | 87.5% | 73.9% to 94.5% | 75.0% of answers can be acted on at probability 0.95 or more |
| rule_code_title | classify | 87.5% | 73.9% to 94.5% | 85.0% of answers can be acted on at probability 0.82 or more |
| ruling_subject | match | 87.5% | 73.9% to 94.5% | no threshold reaches it |
| same_product_listing | match | 87.5% | 73.9% to 94.5% | 72.5% of answers can be acted on at probability 0.82 or more |
| snap_budget_correct | verify | 87.5% | 73.9% to 94.5% | 85.0% of answers can be acted on at probability 0.63 or more |
| sql_query_result | compute | 87.5% | 73.9% to 94.5% | 77.5% of answers can be acted on at probability 0.90 or more |
| tariff_ruling_code | classify | 87.5% | 73.9% to 94.5% | 80.0% of answers can be acted on at probability 0.80 or more |
| unsafe_product_risk | classify | 87.5% | 73.9% to 94.5% | 87.5% of answers can be acted on at probability 0.94 or more |
| vehicle_recall_component | classify | 87.5% | 73.9% to 94.5% | 87.5% of answers can be acted on at probability 0.80 or more |
| workflow_starts | compute | 87.5% | 73.9% to 94.5% | 82.5% of answers can be acted on at probability 0.84 or more |
| advisory_is_duplicate | match | 90.0% | 76.9% to 96.0% | 62.5% of answers can be acted on at probability 0.94 or more |
| amendment_applied | verify | 90.0% | 76.9% to 96.0% | 72.5% of answers can be acted on at probability 0.92 or more |
| bank_fails_within_two_years | forecast | 90.0% | 76.9% to 96.0% | 67.5% of answers can be acted on at probability 0.74 or more |
| capital_or_operating | classify | 90.0% | 76.9% to 96.0% | 35.0% of answers can be acted on at probability 0.89 or more |
| denied_claim_treatment_type | classify | 90.0% | 76.9% to 96.0% | 62.5% of answers can be acted on at probability 1.00 or more |
| detection_rule_technique | classify | 90.0% | 76.9% to 96.0% | 75.0% of answers can be acted on at probability 0.98 or more |
| diagnosis_code_lookup | match | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.76 or more |
| engine_audit_decision | compute | 90.0% | 76.9% to 96.0% | 10.0% of answers can be acted on at probability 0.91 or more |
| flaw_weakness_type | classify | 90.0% | 76.9% to 96.0% | 87.5% of answers can be acted on at probability 0.79 or more |
| food_product_industry_code | classify | 90.0% | 76.9% to 96.0% | 70.0% of answers can be acted on at probability 0.96 or more |
| industry_for_job_description | classify | 90.0% | 76.9% to 96.0% | 90.0% of answers can be acted on at probability 0.79 or more |
| nursing_hours_standard | compute | 90.0% | 76.9% to 96.0% | 80.0% of answers can be acted on at probability 0.66 or more |
| pack_total_active_ingredient | compute | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.94 or more |
| prevailing_wage_level | compute | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.67 or more |
| proxy_proposal_sponsor | classify | 90.0% | 76.9% to 96.0% | 75.0% of answers can be acted on at probability 0.75 or more |
| real_specimen_coordinate_error | verify | 90.0% | 76.9% to 96.0% | 92.5% of answers can be acted on at probability 0.87 or more |
| same_flaw_in_vendor_notice | match | 90.0% | 76.9% to 96.0% | 87.5% of answers can be acted on at probability 0.74 or more |
| storm_event_type | classify | 90.0% | 76.9% to 96.0% | 80.0% of answers can be acted on at probability 0.79 or more |
| support_next_step | compute | 90.0% | 76.9% to 96.0% | 90.0% of answers can be acted on at probability 0.64 or more |
| support_request_queue | classify | 90.0% | 76.9% to 96.0% | 87.5% of answers can be acted on at probability 0.89 or more |
| trademark_class | classify | 90.0% | 76.9% to 96.0% | 87.5% of answers can be acted on at probability 0.93 or more |
| trademark_disclaimer | classify | 90.0% | 76.9% to 96.0% | 77.5% of answers can be acted on at probability 0.69 or more |
| works_tender_trade | classify | 90.0% | 76.9% to 96.0% | 87.5% of answers can be acted on at probability 0.96 or more |
| attack_technique_of_act | classify | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.78 or more |
| audit_finding_fix | match | 92.5% | 80.1% to 97.4% | 90.0% of answers can be acted on at probability 0.75 or more |
| conclusion_agrees | verify | 92.5% | 80.1% to 97.4% | 77.5% of answers can be acted on at probability 0.85 or more |
| course_equivalent_at_other_college | match | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.67 or more |
| customs_entry_missing_fact | read | 92.5% | 80.1% to 97.4% | 70.0% of answers can be acted on at probability 0.74 or more |
| device_problem_code | match | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.89 or more |
| fcm_net_capital_check | compute | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.91 or more |
| function_description | match | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.57 or more |
| grain_contract_spec | verify | 92.5% | 80.1% to 97.4% | 90.0% of answers can be acted on at probability 0.75 or more |
| import_duty_due | compute | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.95 or more |
| invoice_line_check | compute | 92.5% | 80.1% to 97.4% | 90.0% of answers can be acted on at probability 0.76 or more |
| main_mesh_heading | match | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.70 or more |
| product_recalled_from_buyers | forecast | 92.5% | 80.1% to 97.4% | 82.5% of answers can be acted on at probability 0.60 or more |
| program_output | compute | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.76 or more |
| questioned_cost_amount | read | 92.5% | 80.1% to 97.4% | 90.0% of answers can be acted on at probability 0.99 or more |
| real_ad_running_total | verify | 92.5% | 80.1% to 97.4% | 67.5% of answers can be acted on at probability 0.77 or more |
| real_meeting_weekday | verify | 92.5% | 80.1% to 97.4% | 57.5% of answers can be acted on at probability 0.89 or more |
| real_nonprofit_return_error | compute | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.87 or more |
| short_interest_percent_check | compute | 92.5% | 80.1% to 97.4% | 90.0% of answers can be acted on at probability 0.70 or more |
| split_purchase | compute | 92.5% | 80.1% to 97.4% | 90.0% of answers can be acted on at probability 0.74 or more |
| support_request_moved | classify | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.69 or more |
| treasury_security_type | classify | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.81 or more |
| uk_occupation_code | match | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.70 or more |
| work_injury_cause | classify | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.57 or more |
| xbrl_tag_for_definition | match | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.65 or more |
| breach_data_location | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.53 or more |
| bridge_summary_checks | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.56 or more |
| claim_vs_sec_complaint | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.51 or more |
| comp_weekly_benefit | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.66 or more |
| contract_goods_works_services | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| control_behind_test | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.46 or more |
| crash_form_check | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.52 or more |
| doj_case_topic | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.53 or more |
| electronics_shelf | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.93 or more |
| filing_totals_check | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.61 or more |
| form_d_amounts_check | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.59 or more |
| greenhouse_reporting_first_exit | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.56 or more |
| immigration_petition_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.33 or more |
| issue_component | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.38 or more |
| line_item_tag | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.53 or more |
| nonprofit_return_check | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.54 or more |
| organic_residue_limit | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.52 or more |
| patent_claim_reference | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.58 or more |
| payment_application | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.29 or more |
| political_ad_report_on_time | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.38 or more |
| procedure_code_from_table | read | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.72 or more |
| retraction_reason | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.39 or more |
| roll_call_result | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| rule_action_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.42 or more |
| spreadsheet_formula_result | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.54 or more |
| tests_catch_the_bug | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.50 or more |
| air_quality_category | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.72 or more |
| appeal_reasoning_direction | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.54 or more |
| bank_enforcement_type | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.59 or more |
| breach_type | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.49 or more |
| chain_vote_tally | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.66 or more |
| change_is_on_branch | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.70 or more |
| discharge_within_limit | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.81 or more |
| drug_protection_in_force | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.64 or more |
| fed_release_topic | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.53 or more |
| file_survives_commands | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.51 or more |
| fund_fee_table_check | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.81 or more |
| industry_code_match | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.63 or more |
| meeting_invite_check | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| meeting_local_time | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.48 or more |
| news_code_for_definition | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.51 or more |
| notice_issuing_agency | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.36 or more |
| organisation_name_match | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.49 or more |
| p_value_for_statistic | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.48 or more |
| patent_claim_parent | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| plan_benefit_statement | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.61 or more |
| po_invoice_mismatch | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.85 or more |
| program_code_for_description | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.42 or more |
| prospectus_section | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.58 or more |
| real_cfr_amendment_error | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.65 or more |
| real_p_value_too_small | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.52 or more |
| setting_passes_audit | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.68 or more |
| statement_in_news_story | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.50 or more |
| support_reply_match | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.37 or more |
| translation_matches | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.63 or more |
| typed_record_check | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.51 or more |
| unsafe_product_category | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.58 or more |
| version_installed | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.58 or more |
| advisory_names_fixed_version | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.83 or more |
| allergen_statement_names | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.83 or more |
| api_operation_for_task | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.92 or more |
| assessment_ratio_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.91 or more |
| auction_bid_to_cover | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| aviation_probable_cause | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.76 or more |
| bank_balance_sheet_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.91 or more |
| bank_highest_capital_ratio | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| bdc_loan_marked_below_90 | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.96 or more |
| billing_code_description | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.65 or more |
| case_citation_check | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.52 or more |
| citation_statement_check | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.94 or more |
| claim_presented_date | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.88 or more |
| claim_vs_doj_release | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.81 or more |
| claim_vs_fed_document | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.67 or more |
| claim_vs_fed_paper | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.72 or more |
| claim_vs_medicines_alert | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.88 or more |
| claim_vs_prospectus | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.70 or more |
| claim_vs_regulation | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.77 or more |
| command_for_task | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.74 or more |
| contract_clause_heading | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.68 or more |
| contract_entry_matches_notice | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| contract_silent_change | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.78 or more |
| contract_term_date_or_unstated | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.94 or more |
| cot_speculators_net_long | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| delivery_matches_order | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.51 or more |
| diagnosis_age_conflict | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.56 or more |
| diagnosis_codes_together | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| diff_matches_message | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.54 or more |
| disaster_federal_share | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| discharge_reportable_noncompliance | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.59 or more |
| discount_window_record_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.56 or more |
| duplicate_payment | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.59 or more |
| effect_size_from_scores | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.72 or more |
| emissions_allowances_surrendered | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.94 or more |
| fails_to_deliver_value | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| firewall_lets_through | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.69 or more |
| flood_building_payment | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| flood_claim_dates_conflict | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| grain_lot_grade | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| incident_report_on_time | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.62 or more |
| indicator_for_definition | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.87 or more |
| installed_version_affected | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.88 or more |
| inventory_entry_matches_flaw | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.51 or more |
| job_ad_answer_check | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.94 or more |
| job_notice_matches_order | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.94 or more |
| largest_change_in_series | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.88 or more |
| listing_answers_question | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| loan_within_conforming_limit | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| news_headline | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.92 or more |
| notice_open_to_whom | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.96 or more |
| occupation_for_duties | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| pension_funding_status | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| pension_plan_accounts_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.51 or more |
| plan_cost_lookup | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| policy_wording_meaning | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.92 or more |
| readmission_measures_counted | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| real_balance_sheet_mismatch | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| real_ballot_total_wrong | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.60 or more |
| real_hospital_report_error | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| real_low_risk_claim | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.88 or more |
| real_travel_claim_total | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.89 or more |
| real_type_a_threshold | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.77 or more |
| real_water_violation_value | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| recall_covers_vehicle | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.87 or more |
| recall_reached_state | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.92 or more |
| recall_record_answer | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.71 or more |
| recall_same_defect_two_countries | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.78 or more |
| recall_unit_check | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.72 or more |
| recalled_lot_match | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.92 or more |
| regulation_heading_match | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.62 or more |
| release_that_has_the_change | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.72 or more |
| return_request_decision | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.74 or more |
| sba_guarantee_within_cap | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.92 or more |
| shipping_paper_matches_table | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.96 or more |
| spec_cited_standard_listed | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.68 or more |
| standard_drug_name_match | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.54 or more |
| storm_casualties_reported | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.54 or more |
| study_evidence_tier | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.55 or more |
| system_past_support | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| team_that_must_review | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.58 or more |
| union_election_tally | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.54 or more |
| vehicle_movement_before_crash | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.63 or more |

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
- `nih_institute-584b02f18eff`: answered **NINDS** at 1.00, right answer **NIA**. Label from: publisher field. Evidence: `{"administering_ic": "National Institute on Aging", "project": "R01AG038648"}`
- `injured_body_part-a4d393d1dd84`: answered **shoulder** at 1.00, right answer **wrist**. Label from: publisher field. Evidence: `{"injury": "Sprain/Strain, wrist.", "event": "Lost balance"}`
- `study_type-caef7bdc48e6`: answered **observational** at 1.00, right answer **rct**. Label from: publisher field. Evidence: `{"publication_types": ["research-article", "Randomized Controlled Trial", "Journal Article"]}`
- `trademark_class-0509baa87022`: answered **37** at 1.00, right answer **40**. Label from: publisher field. Evidence: `{"class": "040"}`
- `injured_body_part-986e9b6a92b1`: answered **back_lower** at 1.00, right answer **back_upper**. Label from: publisher field. Evidence: `{"injury": "Sprain/Strain, upper back.", "event": "Other (describe in narrative)"}`
