# Report card: nemotron-3.5-decision-8b

19783 test items, 495 task families. Accuracy **75.1%** (95% interval 74.5% to 75.7%). A call that failed counts as wrong (0).

| Measure | Value |
|---|---|
| Cost per 1,000 decisions | not known |
| Response time, median / 95th percentile | - / - ms |
| Calibration error (0 is best) | 0.121 |
| Brier score (0 is best) | 0.361 |
| Share of decisions code can take at 5% error | 48.4% |

## Task families, weakest first

| Family | Needs | Accuracy | 95% interval | Acting at 5% error |
|---|---|---|---|---|
| pay_falls_below_minimum | compute | 5.0% | 1.4% to 16.5% | 2.5% of answers can be acted on at probability 1.00 or more |
| federal_withholding | compute | 10.0% | 4.0% to 23.1% | 2.5% of answers can be acted on at probability 0.99 or more |
| petition_support | forecast | 10.0% | 4.0% to 23.1% | no threshold reaches it |
| hospital_discharge_destination | forecast | 12.5% | 5.5% to 26.1% | 2.5% of answers can be acted on at probability 0.89 or more |
| civil_case_duration | forecast | 20.0% | 10.5% to 34.8% | 2.5% of answers can be acted on at probability 0.51 or more |
| fuel_stock_out_length | forecast | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| real_filing_error_term | compute | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| curriculum_aim_year | classify | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| generator_technology | classify | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| phone_number_type | classify | 30.0% | 18.1% to 45.4% | 2.5% of answers can be acted on at probability 1.00 or more |
| retention_period | classify | 30.0% | 18.1% to 45.4% | 7.5% of answers can be acted on at probability 0.96 or more |
| rule_significance | classify | 30.0% | 18.1% to 45.4% | 2.5% of answers can be acted on at probability 1.00 or more |
| work_guarantee_owed | compute | 30.0% | 18.1% to 45.4% | 5.0% of answers can be acted on at probability 0.98 or more |
| civil_case_ending | forecast | 32.5% | 20.1% to 48.0% | 5.0% of answers can be acted on at probability 0.78 or more |
| driver_hours_limit | compute | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| eu_corrigendum_reading | verify | 32.5% | 20.1% to 48.0% | 2.5% of answers can be acted on at probability 1.00 or more |
| issue_outcome | forecast | 32.5% | 20.1% to 48.0% | 2.5% of answers can be acted on at probability 0.96 or more |
| mine_penalty_after_contest | forecast | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| planned_retirement_kept | forecast | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| vacancy_cancelled | forecast | 32.5% | 20.1% to 48.0% | 2.5% of answers can be acted on at probability 0.72 or more |
| carrier_maintenance_measure | compute | 35.0% | 22.1% to 50.5% | 7.5% of answers can be acted on at probability 0.98 or more |
| drug_recall_severity | classify | 35.0% | 22.1% to 50.5% | no threshold reaches it |
| learner_course_result | forecast | 35.0% | 22.1% to 50.5% | no threshold reaches it |
| mine_penalty_amount | compute | 35.0% | 22.1% to 50.5% | no threshold reaches it |
| kitchen_reinspection_grade | forecast | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| appeal_deadline | compute | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| device_cleared_within_90_days | forecast | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| mot_fails_next_year | forecast | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| nyc_construction_violation_class | classify | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| nyc_housing_violation_class | classify | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| outbreak_cause | forecast | 40.0% | 26.3% to 55.4% | 10.0% of answers can be acted on at probability 0.95 or more |
| pesticide_signal_word | classify | 40.0% | 26.3% to 55.4% | 12.5% of answers can be acted on at probability 0.67 or more |
| pupil_mistake | compute | 40.0% | 26.3% to 55.4% | 2.5% of answers can be acted on at probability 1.00 or more |
| vendor_severity_rating | classify | 40.0% | 26.3% to 55.4% | 5.0% of answers can be acted on at probability 0.94 or more |
| ambulance_call_outcome | forecast | 42.5% | 28.5% to 57.8% | 2.5% of answers can be acted on at probability 0.97 or more |
| care_grade_next_inspection | forecast | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| commit_introduced_bug | forecast | 42.5% | 28.5% to 57.8% | 7.5% of answers can be acted on at probability 0.96 or more |
| cvss_score_matches_vector | compute | 42.5% | 28.5% to 57.8% | 10.0% of answers can be acted on at probability 0.98 or more |
| depreciation_deduction | compute | 42.5% | 28.5% to 57.8% | 7.5% of answers can be acted on at probability 1.00 or more |
| lei_checksum | compute | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| medicare_claim_improper | forecast | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| order_line_later_credited | forecast | 42.5% | 28.5% to 57.8% | 2.5% of answers can be acted on at probability 0.98 or more |
| school_admissions_decision | classify | 42.5% | 28.5% to 57.8% | 7.5% of answers can be acted on at probability 0.93 or more |
| snap_benefit_amount | compute | 42.5% | 28.5% to 57.8% | 22.5% of answers can be acted on at probability 1.00 or more |
| standard_for_title | match | 42.5% | 28.5% to 57.8% | 17.5% of answers can be acted on at probability 0.99 or more |
| type_a_program_count | compute | 42.5% | 28.5% to 57.8% | 5.0% of answers can be acted on at probability 0.84 or more |
| kitchen_closed_by_inspector | classify | 45.0% | 30.7% to 60.2% | 27.5% of answers can be acted on at probability 0.95 or more |
| real_pay_gap_contradiction | verify | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| cited_authority | match | 47.5% | 32.9% to 62.5% | 10.0% of answers can be acted on at probability 1.00 or more |
| dam_hazard_class | classify | 47.5% | 32.9% to 62.5% | 20.0% of answers can be acted on at probability 0.94 or more |
| federal_job_grade | classify | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| income_tax_on_wages | compute | 47.5% | 32.9% to 62.5% | 5.0% of answers can be acted on at probability 0.94 or more |
| issue_priority | classify | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| rental_building_audit_tier | compute | 47.5% | 32.9% to 62.5% | 2.5% of answers can be acted on at probability 1.00 or more |
| sentence_vs_guideline_range | forecast | 47.5% | 32.9% to 62.5% | 2.5% of answers can be acted on at probability 0.99 or more |
| trademark_maintenance_window | compute | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| transfer_stay_payment | compute | 47.5% | 32.9% to 62.5% | 15.0% of answers can be acted on at probability 1.00 or more |
| aircraft_defect_comes_back | forecast | 50.0% | 35.2% to 64.8% | 7.5% of answers can be acted on at probability 0.94 or more |
| aviation_accident_event | classify | 50.0% | 35.2% to 64.8% | 12.5% of answers can be acted on at probability 1.00 or more |
| calgary_discretionary_use | classify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| card_merchant_category | classify | 50.0% | 35.2% to 64.8% | 10.0% of answers can be acted on at probability 1.00 or more |
| fix_belongs_on_stable | classify | 50.0% | 35.2% to 64.8% | 10.0% of answers can be acted on at probability 0.81 or more |
| irish_planning_refused | forecast | 50.0% | 35.2% to 64.8% | 5.0% of answers can be acted on at probability 0.97 or more |
| job_training_level | classify | 50.0% | 35.2% to 64.8% | 10.0% of answers can be acted on at probability 0.89 or more |
| paper_later_retracted | forecast | 50.0% | 35.2% to 64.8% | 5.0% of answers can be acted on at probability 0.96 or more |
| premium_rebate_owed | compute | 50.0% | 35.2% to 64.8% | 15.0% of answers can be acted on at probability 0.93 or more |
| pull_request_merged | forecast | 50.0% | 35.2% to 64.8% | 5.0% of answers can be acted on at probability 0.86 or more |
| readmission_penalty_next_year | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| real_retail_barcode_check_digit | compute | 50.0% | 35.2% to 64.8% | 5.0% of answers can be acted on at probability 0.93 or more |
| sba_loan_charged_off | forecast | 50.0% | 35.2% to 64.8% | 5.0% of answers can be acted on at probability 0.90 or more |
| uk_product_risk_level | classify | 50.0% | 35.2% to 64.8% | 7.5% of answers can be acted on at probability 0.89 or more |
| vendor_fix_shipped | forecast | 50.0% | 35.2% to 64.8% | 5.0% of answers can be acted on at probability 0.94 or more |
| audit_material_weakness | classify | 52.5% | 37.5% to 67.1% | 12.5% of answers can be acted on at probability 0.99 or more |
| call_time_allowed | compute | 52.5% | 37.5% to 67.1% | 5.0% of answers can be acted on at probability 0.97 or more |
| correction_by_publisher | classify | 52.5% | 37.5% to 67.1% | 10.0% of answers can be acted on at probability 1.00 or more |
| flaw_attack_automatable | classify | 52.5% | 37.5% to 67.1% | 2.5% of answers can be acted on at probability 0.91 or more |
| insurance_complaint_moved_insurer | forecast | 52.5% | 37.5% to 67.1% | 12.5% of answers can be acted on at probability 0.69 or more |
| licences_fit_together | classify | 52.5% | 37.5% to 67.1% | 5.0% of answers can be acted on at probability 0.99 or more |
| log_level | classify | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| mot_worst_defect | classify | 52.5% | 37.5% to 67.1% | 2.5% of answers can be acted on at probability 0.99 or more |
| proxy_vote_cast | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| retail_barcode_check_digit | compute | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| spill_case_open_after_year | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| audit_finding_repeats | forecast | 55.0% | 39.8% to 69.3% | 7.5% of answers can be acted on at probability 0.99 or more |
| change_inside_window | compute | 55.0% | 39.8% to 69.3% | 7.5% of answers can be acted on at probability 0.91 or more |
| civil_judgment_winner | forecast | 55.0% | 39.8% to 69.3% | 17.5% of answers can be acted on at probability 0.79 or more |
| cleared_device_later_recalled | forecast | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 0.91 or more |
| control_chart_signal | compute | 55.0% | 39.8% to 69.3% | 15.0% of answers can be acted on at probability 0.99 or more |
| crash_worst_injury | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| denied_claim_overturned | forecast | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 0.90 or more |
| flaw_exploited_later | forecast | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 0.86 or more |
| guideline_range | compute | 55.0% | 39.8% to 69.3% | 20.0% of answers can be acted on at probability 0.72 or more |
| invoice_paid_late | forecast | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 0.98 or more |
| pay_gap_report_late | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| qualification_subject_area | classify | 55.0% | 39.8% to 69.3% | 22.5% of answers can be acted on at probability 1.00 or more |
| real_barcode_error | compute | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| real_college_figure_corrected | verify | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 1.00 or more |
| real_corrected_wording | verify | 55.0% | 39.8% to 69.3% | 27.5% of answers can be acted on at probability 1.00 or more |
| retailer_gone_in_three_years | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| rule_on_schedule | forecast | 55.0% | 39.8% to 69.3% | 7.5% of answers can be acted on at probability 0.99 or more |
| truck_out_of_service | classify | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 1.00 or more |
| unhealthy_air_next_day | forecast | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 1.00 or more |
| violation_severity_class | classify | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 0.98 or more |
| broadband_funding_outcome | forecast | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| citation_reduced_on_appeal | forecast | 57.5% | 42.2% to 71.5% | 10.0% of answers can be acted on at probability 0.68 or more |
| factory_output_next_month | forecast | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| household_premium | compute | 57.5% | 42.2% to 71.5% | 20.0% of answers can be acted on at probability 1.00 or more |
| irish_planning_appeal | forecast | 57.5% | 42.2% to 71.5% | 7.5% of answers can be acted on at probability 0.88 or more |
| migration_before_or_after_deploy | classify | 57.5% | 42.2% to 71.5% | 2.5% of answers can be acted on at probability 0.93 or more |
| mine_accident_class | classify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| next_hop_for_address | compute | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| per_diem_total | compute | 57.5% | 42.2% to 71.5% | 17.5% of answers can be acted on at probability 0.96 or more |
| petition_accepted | classify | 57.5% | 42.2% to 71.5% | 2.5% of answers can be acted on at probability 1.00 or more |
| real_meeting_weekday | verify | 57.5% | 42.2% to 71.5% | 7.5% of answers can be acted on at probability 1.00 or more |
| real_recall_device_identifier | compute | 57.5% | 42.2% to 71.5% | 7.5% of answers can be acted on at probability 0.71 or more |
| access_request_institution | classify | 60.0% | 44.6% to 73.7% | 30.0% of answers can be acted on at probability 1.00 or more |
| access_request_outcome | forecast | 60.0% | 44.6% to 73.7% | 12.5% of answers can be acted on at probability 0.87 or more |
| alternate_airport_needed | compute | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| country_income_group | classify | 60.0% | 44.6% to 73.7% | 55.0% of answers can be acted on at probability 0.89 or more |
| device_recall_severity | classify | 60.0% | 44.6% to 73.7% | 7.5% of answers can be acted on at probability 0.97 or more |
| device_risk_class | classify | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| food_recall_severity | classify | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| fund_holding_asset_class | classify | 60.0% | 44.6% to 73.7% | 57.5% of answers can be acted on at probability 0.96 or more |
| house_sale_price_band | forecast | 60.0% | 44.6% to 73.7% | 17.5% of answers can be acted on at probability 0.98 or more |
| licence_category | classify | 60.0% | 44.6% to 73.7% | 27.5% of answers can be acted on at probability 0.99 or more |
| money_fund_holding_category | classify | 60.0% | 44.6% to 73.7% | 17.5% of answers can be acted on at probability 1.00 or more |
| opinion_role | classify | 60.0% | 44.6% to 73.7% | 27.5% of answers can be acted on at probability 0.94 or more |
| outbreak_over_two_weeks | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| payroll_tax_check | compute | 60.0% | 44.6% to 73.7% | 12.5% of answers can be acted on at probability 1.00 or more |
| question_department | classify | 60.0% | 44.6% to 73.7% | 27.5% of answers can be acted on at probability 1.00 or more |
| route_origin_validity | compute | 60.0% | 44.6% to 73.7% | 25.0% of answers can be acted on at probability 0.99 or more |
| trademark_disclaimer | classify | 60.0% | 44.6% to 73.7% | 25.0% of answers can be acted on at probability 0.97 or more |
| audit_finding_category | classify | 62.5% | 47.0% to 75.8% | 10.0% of answers can be acted on at probability 0.91 or more |
| bridge_falls_to_poor | forecast | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| company_sector_from_name | classify | 62.5% | 47.0% to 75.8% | 37.5% of answers can be acted on at probability 0.95 or more |
| complaint_leads_to_notice | forecast | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| england_next_inspection_grade | forecast | 62.5% | 47.0% to 75.8% | 12.5% of answers can be acted on at probability 0.91 or more |
| federal_purchase_category | classify | 62.5% | 47.0% to 75.8% | 20.0% of answers can be acted on at probability 1.00 or more |
| flaw_severity | classify | 62.5% | 47.0% to 75.8% | 2.5% of answers can be acted on at probability 0.89 or more |
| insider_transaction_code | classify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| log_line_source | match | 62.5% | 47.0% to 75.8% | 10.0% of answers can be acted on at probability 0.99 or more |
| mine_injury_severity | forecast | 62.5% | 47.0% to 75.8% | 20.0% of answers can be acted on at probability 1.00 or more |
| orphan_designation_dropped | forecast | 62.5% | 47.0% to 75.8% | 20.0% of answers can be acted on at probability 0.82 or more |
| pesticide_product_type | classify | 62.5% | 47.0% to 75.8% | 25.0% of answers can be acted on at probability 0.99 or more |
| promotion_pay_rate | compute | 62.5% | 47.0% to 75.8% | 7.5% of answers can be acted on at probability 0.95 or more |
| protein_structure_class | classify | 62.5% | 47.0% to 75.8% | 20.0% of answers can be acted on at probability 0.99 or more |
| renewable_project_decision | forecast | 62.5% | 47.0% to 75.8% | 20.0% of answers can be acted on at probability 0.95 or more |
| sanctions_alias_match | match | 62.5% | 47.0% to 75.8% | 22.5% of answers can be acted on at probability 1.00 or more |
| sql_queries_agree | compute | 62.5% | 47.0% to 75.8% | 37.5% of answers can be acted on at probability 0.99 or more |
| xbrl_debit_or_credit | classify | 62.5% | 47.0% to 75.8% | 40.0% of answers can be acted on at probability 0.99 or more |
| aircraft_defect_system | classify | 65.0% | 49.5% to 77.9% | 10.0% of answers can be acted on at probability 1.00 or more |
| chain_proposal_outcome | forecast | 65.0% | 49.5% to 77.9% | 5.0% of answers can be acted on at probability 0.97 or more |
| commit_that_caused_bug | match | 65.0% | 49.5% to 77.9% | 30.0% of answers can be acted on at probability 0.99 or more |
| employment_claim_type | classify | 65.0% | 49.5% to 77.9% | 7.5% of answers can be acted on at probability 1.00 or more |
| faulty_file | match | 65.0% | 49.5% to 77.9% | 20.0% of answers can be acted on at probability 0.99 or more |
| flood_claim_paid | forecast | 65.0% | 49.5% to 77.9% | 2.5% of answers can be acted on at probability 0.95 or more |
| france_recall_category | classify | 65.0% | 49.5% to 77.9% | 17.5% of answers can be acted on at probability 1.00 or more |
| member_cost_share | compute | 65.0% | 49.5% to 77.9% | 32.5% of answers can be acted on at probability 0.99 or more |
| paediatric_study_waived | forecast | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| real_benefit_payment_error | compute | 65.0% | 49.5% to 77.9% | 7.5% of answers can be acted on at probability 1.00 or more |
| record_disposal_due | compute | 65.0% | 49.5% to 77.9% | 22.5% of answers can be acted on at probability 1.00 or more |
| residue_presumptive_violation | classify | 65.0% | 49.5% to 77.9% | 7.5% of answers can be acted on at probability 0.94 or more |
| spec_division | classify | 65.0% | 49.5% to 77.9% | 55.0% of answers can be acted on at probability 0.99 or more |
| support_request_closed | forecast | 65.0% | 49.5% to 77.9% | 25.0% of answers can be acted on at probability 1.00 or more |
| tariff_ruling_chapter | classify | 65.0% | 49.5% to 77.9% | 5.0% of answers can be acted on at probability 1.00 or more |
| water_limit_exceeded_again | forecast | 65.0% | 49.5% to 77.9% | 7.5% of answers can be acted on at probability 0.96 or more |
| citation_class | classify | 67.5% | 52.0% to 79.9% | 2.5% of answers can be acted on at probability 1.00 or more |
| commit_later_reverted | forecast | 67.5% | 52.0% to 79.9% | 17.5% of answers can be acted on at probability 0.92 or more |
| complaint_program | classify | 67.5% | 52.0% to 79.9% | 2.5% of answers can be acted on at probability 1.00 or more |
| copyright_renewed | forecast | 67.5% | 52.0% to 79.9% | 5.0% of answers can be acted on at probability 0.76 or more |
| flight_arrives_late | forecast | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| flood_alert_escalates | forecast | 67.5% | 52.0% to 79.9% | 12.5% of answers can be acted on at probability 0.87 or more |
| fresh_item_runs_out_tomorrow | forecast | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| function_was_altered | verify | 67.5% | 52.0% to 79.9% | 7.5% of answers can be acted on at probability 1.00 or more |
| kitchen_score_check | compute | 67.5% | 52.0% to 79.9% | 12.5% of answers can be acted on at probability 1.00 or more |
| museum_object_class | classify | 67.5% | 52.0% to 79.9% | 20.0% of answers can be acted on at probability 1.00 or more |
| nursing_hours_standard | compute | 67.5% | 52.0% to 79.9% | 52.5% of answers can be acted on at probability 0.98 or more |
| pesticide_restricted_use | classify | 67.5% | 52.0% to 79.9% | 25.0% of answers can be acted on at probability 0.85 or more |
| preprint_subject | classify | 67.5% | 52.0% to 79.9% | 30.0% of answers can be acted on at probability 1.00 or more |
| rule_dropped | forecast | 67.5% | 52.0% to 79.9% | 7.5% of answers can be acted on at probability 0.97 or more |
| spec_dual_units_check | compute | 67.5% | 52.0% to 79.9% | 20.0% of answers can be acted on at probability 1.00 or more |
| uk_tax_topic | classify | 67.5% | 52.0% to 79.9% | 55.0% of answers can be acted on at probability 0.97 or more |
| cheapest_shop_for_quantity | compute | 70.0% | 54.6% to 81.9% | 17.5% of answers can be acted on at probability 1.00 or more |
| citizen_request_type | classify | 70.0% | 54.6% to 81.9% | 2.5% of answers can be acted on at probability 1.00 or more |
| comp_weekly_benefit | compute | 70.0% | 54.6% to 81.9% | 52.5% of answers can be acted on at probability 1.00 or more |
| coursework_reaches_pass | compute | 70.0% | 54.6% to 81.9% | 5.0% of answers can be acted on at probability 1.00 or more |
| device_incident_outcome | classify | 70.0% | 54.6% to 81.9% | 2.5% of answers can be acted on at probability 1.00 or more |
| engine_audit_decision | compute | 70.0% | 54.6% to 81.9% | 32.5% of answers can be acted on at probability 0.82 or more |
| fed_document_type | classify | 70.0% | 54.6% to 81.9% | 27.5% of answers can be acted on at probability 0.99 or more |
| federal_job_series | classify | 70.0% | 54.6% to 81.9% | 40.0% of answers can be acted on at probability 0.98 or more |
| principal_diagnosis_edit | classify | 70.0% | 54.6% to 81.9% | 5.0% of answers can be acted on at probability 0.99 or more |
| real_cfr_amendment_error | verify | 70.0% | 54.6% to 81.9% | 50.0% of answers can be acted on at probability 1.00 or more |
| sale_still_on_next_month | forecast | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| tariff_heading | match | 70.0% | 54.6% to 81.9% | 62.5% of answers can be acted on at probability 0.96 or more |
| aid_return_on_withdrawal | compute | 72.5% | 57.2% to 83.9% | 35.0% of answers can be acted on at probability 0.85 or more |
| brand_reported_again | forecast | 72.5% | 57.2% to 83.9% | 15.0% of answers can be acted on at probability 0.85 or more |
| college_closes_within_three_years | forecast | 72.5% | 57.2% to 83.9% | 27.5% of answers can be acted on at probability 0.99 or more |
| course_funding_type | classify | 72.5% | 57.2% to 83.9% | 17.5% of answers can be acted on at probability 1.00 or more |
| device_review_panel | classify | 72.5% | 57.2% to 83.9% | 32.5% of answers can be acted on at probability 0.99 or more |
| exception_to_raise | classify | 72.5% | 57.2% to 83.9% | 20.0% of answers can be acted on at probability 1.00 or more |
| hazard_label_check | verify | 72.5% | 57.2% to 83.9% | 30.0% of answers can be acted on at probability 0.98 or more |
| mp_interest_category | classify | 72.5% | 57.2% to 83.9% | 7.5% of answers can be acted on at probability 1.00 or more |
| network_equipment_type | classify | 72.5% | 57.2% to 83.9% | 52.5% of answers can be acted on at probability 0.99 or more |
| nserc_evaluation_group | classify | 72.5% | 57.2% to 83.9% | 65.0% of answers can be acted on at probability 0.82 or more |
| real_bug_still_in_code | verify | 72.5% | 57.2% to 83.9% | 5.0% of answers can be acted on at probability 1.00 or more |
| real_spec_unit_mismatch | compute | 72.5% | 57.2% to 83.9% | 60.0% of answers can be acted on at probability 0.99 or more |
| research_award_directorate | classify | 72.5% | 57.2% to 83.9% | 42.5% of answers can be acted on at probability 0.98 or more |
| sql_query_result | compute | 72.5% | 57.2% to 83.9% | 25.0% of answers can be acted on at probability 1.00 or more |
| us_school_closes_next_year | forecast | 72.5% | 57.2% to 83.9% | 12.5% of answers can be acted on at probability 0.99 or more |
| api_error_status | classify | 75.0% | 59.8% to 85.8% | 52.5% of answers can be acted on at probability 1.00 or more |
| broadcast_complaint_upheld | forecast | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| caller_number_reported_again | forecast | 75.0% | 59.8% to 85.8% | 20.0% of answers can be acted on at probability 0.96 or more |
| diagnosis_severity_level | classify | 75.0% | 59.8% to 85.8% | 62.5% of answers can be acted on at probability 0.71 or more |
| electricity_bill_amount | compute | 75.0% | 59.8% to 85.8% | 50.0% of answers can be acted on at probability 0.97 or more |
| flaw_access_needed | classify | 75.0% | 59.8% to 85.8% | 60.0% of answers can be acted on at probability 0.93 or more |
| fuel_runs_out_next_week | forecast | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| grant_activity_category | classify | 75.0% | 59.8% to 85.8% | 60.0% of answers can be acted on at probability 0.90 or more |
| industry_of_product | classify | 75.0% | 59.8% to 85.8% | 32.5% of answers can be acted on at probability 1.00 or more |
| issue_team | classify | 75.0% | 59.8% to 85.8% | 57.5% of answers can be acted on at probability 0.94 or more |
| la_inspection_result | forecast | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| line_item_statement | classify | 75.0% | 59.8% to 85.8% | 5.0% of answers can be acted on at probability 1.00 or more |
| occupation_for_job_description | match | 75.0% | 59.8% to 85.8% | 52.5% of answers can be acted on at probability 0.99 or more |
| patent_ipc_class | classify | 75.0% | 59.8% to 85.8% | 20.0% of answers can be acted on at probability 1.00 or more |
| private_issuer_industry | classify | 75.0% | 59.8% to 85.8% | 55.0% of answers can be acted on at probability 0.95 or more |
| rail_accident_cause | classify | 75.0% | 59.8% to 85.8% | 57.5% of answers can be acted on at probability 1.00 or more |
| referee_verdict | classify | 75.0% | 59.8% to 85.8% | 10.0% of answers can be acted on at probability 1.00 or more |
| test_file_for_change | match | 75.0% | 59.8% to 85.8% | 27.5% of answers can be acted on at probability 1.00 or more |
| which_version_is_fixed | verify | 75.0% | 59.8% to 85.8% | 15.0% of answers can be acted on at probability 0.99 or more |
| arrival_weather_turns_low | forecast | 77.5% | 62.5% to 87.7% | 7.5% of answers can be acted on at probability 0.99 or more |
| charity_purpose | classify | 77.5% | 62.5% to 87.7% | 17.5% of answers can be acted on at probability 1.00 or more |
| curriculum_aim_builds_on | match | 77.5% | 62.5% to 87.7% | 32.5% of answers can be acted on at probability 0.99 or more |
| dangerous_goods_segregation | verify | 77.5% | 62.5% to 87.7% | 22.5% of answers can be acted on at probability 1.00 or more |
| document_kind | classify | 77.5% | 62.5% to 87.7% | 57.5% of answers can be acted on at probability 1.00 or more |
| filing_which_figure_is_wrong | compute | 77.5% | 62.5% to 87.7% | 12.5% of answers can be acted on at probability 0.99 or more |
| flaky_test_or_not | classify | 77.5% | 62.5% to 87.7% | 70.0% of answers can be acted on at probability 0.68 or more |
| injured_body_part | read | 77.5% | 62.5% to 87.7% | 20.0% of answers can be acted on at probability 1.00 or more |
| journal_entry_account | match | 77.5% | 62.5% to 87.7% | 72.5% of answers can be acted on at probability 0.92 or more |
| payment_account_code | match | 77.5% | 62.5% to 87.7% | 2.5% of answers can be acted on at probability 1.00 or more |
| percent_total_missing | read | 77.5% | 62.5% to 87.7% | 60.0% of answers can be acted on at probability 0.96 or more |
| real_specimen_coordinate_error | verify | 77.5% | 62.5% to 87.7% | 52.5% of answers can be acted on at probability 0.94 or more |
| real_typo_in_text | read | 77.5% | 62.5% to 87.7% | 22.5% of answers can be acted on at probability 0.97 or more |
| sf_permit_expires | forecast | 77.5% | 62.5% to 87.7% | 7.5% of answers can be acted on at probability 0.89 or more |
| story_filed_under_topic | classify | 77.5% | 62.5% to 87.7% | 35.0% of answers can be acted on at probability 0.99 or more |
| work_injury_cause | classify | 77.5% | 62.5% to 87.7% | 60.0% of answers can be acted on at probability 0.99 or more |
| yield_curve_inverted | compute | 77.5% | 62.5% to 87.7% | 50.0% of answers can be acted on at probability 0.77 or more |
| complaint_product | classify | 78.3% | 58.1% to 90.3% | 52.2% of answers can be acted on at probability 0.99 or more |
| apprenticeship_for_duties | match | 80.0% | 65.2% to 89.5% | 70.0% of answers can be acted on at probability 0.94 or more |
| audit_finding_part | classify | 80.0% | 65.2% to 89.5% | 55.0% of answers can be acted on at probability 0.99 or more |
| bank_highest_capital_ratio | compute | 80.0% | 65.2% to 89.5% | 52.5% of answers can be acted on at probability 0.92 or more |
| chain_proposal_type | classify | 80.0% | 65.2% to 89.5% | 62.5% of answers can be acted on at probability 0.99 or more |
| device_type_for_clearance | match | 80.0% | 65.2% to 89.5% | 72.5% of answers can be acted on at probability 0.97 or more |
| drug_label_section | classify | 80.0% | 65.2% to 89.5% | 40.0% of answers can be acted on at probability 1.00 or more |
| food_product_industry_code | classify | 80.0% | 65.2% to 89.5% | 70.0% of answers can be acted on at probability 0.96 or more |
| fridge_energy_limit_check | compute | 80.0% | 65.2% to 89.5% | 45.0% of answers can be acted on at probability 0.95 or more |
| kitchen_inspection_item | classify | 80.0% | 65.2% to 89.5% | 57.5% of answers can be acted on at probability 1.00 or more |
| kitchen_next_inspection | forecast | 80.0% | 65.2% to 89.5% | 17.5% of answers can be acted on at probability 0.99 or more |
| licence_of_notice | match | 80.0% | 65.2% to 89.5% | 77.5% of answers can be acted on at probability 0.85 or more |
| merge_company_records | match | 80.0% | 65.2% to 89.5% | 57.5% of answers can be acted on at probability 0.96 or more |
| planned_generator_outcome | forecast | 80.0% | 65.2% to 89.5% | 62.5% of answers can be acted on at probability 0.64 or more |
| political_ad_report_on_time | compute | 80.0% | 65.2% to 89.5% | 42.5% of answers can be acted on at probability 0.91 or more |
| real_hospital_report_error | verify | 80.0% | 65.2% to 89.5% | 2.5% of answers can be acted on at probability 1.00 or more |
| same_product_listing | match | 80.0% | 65.2% to 89.5% | 35.0% of answers can be acted on at probability 1.00 or more |
| study_type | classify | 80.0% | 65.2% to 89.5% | 60.0% of answers can be acted on at probability 1.00 or more |
| support_same_question | match | 80.0% | 65.2% to 89.5% | 60.0% of answers can be acted on at probability 0.99 or more |
| veterans_appeal_granted | forecast | 80.0% | 65.2% to 89.5% | 12.5% of answers can be acted on at probability 0.99 or more |
| complaint_raises_standard | classify | 82.5% | 68.0% to 91.3% | 30.0% of answers can be acted on at probability 0.99 or more |
| device_recall_cause | classify | 82.5% | 68.0% to 91.3% | 10.0% of answers can be acted on at probability 1.00 or more |
| diagnosis_payment_category | classify | 82.5% | 68.0% to 91.3% | 67.5% of answers can be acted on at probability 0.98 or more |
| entity_other_name_match | match | 82.5% | 68.0% to 91.3% | 60.0% of answers can be acted on at probability 0.87 or more |
| essential_skill | match | 82.5% | 68.0% to 91.3% | 72.5% of answers can be acted on at probability 0.91 or more |
| exempt_return_form | classify | 82.5% | 68.0% to 91.3% | 70.0% of answers can be acted on at probability 0.92 or more |
| firewall_lets_through | compute | 82.5% | 68.0% to 91.3% | 62.5% of answers can be acted on at probability 0.99 or more |
| flood_building_rating_era | compute | 82.5% | 68.0% to 91.3% | 80.0% of answers can be acted on at probability 1.00 or more |
| grocery_shelf_category | classify | 82.5% | 68.0% to 91.3% | 70.0% of answers can be acted on at probability 1.00 or more |
| issue_type | classify | 82.5% | 68.0% to 91.3% | 70.0% of answers can be acted on at probability 0.98 or more |
| la_permit_type | classify | 82.5% | 68.0% to 91.3% | 70.0% of answers can be acted on at probability 0.98 or more |
| mixture_skin_hazard | compute | 82.5% | 68.0% to 91.3% | 55.0% of answers can be acted on at probability 0.92 or more |
| next_version_number | classify | 82.5% | 68.0% to 91.3% | 52.5% of answers can be acted on at probability 0.97 or more |
| nih_institute | classify | 82.5% | 68.0% to 91.3% | 52.5% of answers can be acted on at probability 0.96 or more |
| organic_residue_limit | compute | 82.5% | 68.0% to 91.3% | 55.0% of answers can be acted on at probability 0.97 or more |
| payment_application | compute | 82.5% | 68.0% to 91.3% | 77.5% of answers can be acted on at probability 0.93 or more |
| real_type_a_threshold | verify | 82.5% | 68.0% to 91.3% | 62.5% of answers can be acted on at probability 0.97 or more |
| vehicle_movement_before_crash | read | 82.5% | 68.0% to 91.3% | 67.5% of answers can be acted on at probability 0.83 or more |
| work_injury_nature | classify | 82.5% | 68.0% to 91.3% | 72.5% of answers can be acted on at probability 0.99 or more |
| audit_finding_recommendation | match | 85.0% | 70.9% to 92.9% | 80.0% of answers can be acted on at probability 0.96 or more |
| audit_finding_requirement | classify | 85.0% | 70.9% to 92.9% | 80.0% of answers can be acted on at probability 0.99 or more |
| audit_questioned_costs | read | 85.0% | 70.9% to 92.9% | 82.5% of answers can be acted on at probability 0.79 or more |
| bank_fails_within_two_years | forecast | 85.0% | 70.9% to 92.9% | 62.5% of answers can be acted on at probability 0.78 or more |
| bill_policy_area | classify | 85.0% | 70.9% to 92.9% | 67.5% of answers can be acted on at probability 0.96 or more |
| capital_or_operating | classify | 85.0% | 70.9% to 92.9% | 55.0% of answers can be acted on at probability 0.95 or more |
| commit_change_type | classify | 85.0% | 70.9% to 92.9% | 62.5% of answers can be acted on at probability 0.93 or more |
| cron_next_run | compute | 85.0% | 70.9% to 92.9% | 32.5% of answers can be acted on at probability 1.00 or more |
| defense_for_technique | match | 85.0% | 70.9% to 92.9% | 80.0% of answers can be acted on at probability 0.93 or more |
| diagnosis_code_lookup | match | 85.0% | 70.9% to 92.9% | 77.5% of answers can be acted on at probability 0.92 or more |
| disaster_damage_category | classify | 85.0% | 70.9% to 92.9% | 67.5% of answers can be acted on at probability 1.00 or more |
| greenhouse_reporting_first_exit | compute | 85.0% | 70.9% to 92.9% | 65.0% of answers can be acted on at probability 0.98 or more |
| import_code_industry | classify | 85.0% | 70.9% to 92.9% | 85.0% of answers can be acted on at probability 0.91 or more |
| injury_event_code | classify | 85.0% | 70.9% to 92.9% | 57.5% of answers can be acted on at probability 1.00 or more |
| issue_component | match | 85.0% | 70.9% to 92.9% | 77.5% of answers can be acted on at probability 0.79 or more |
| real_ad_running_total | verify | 85.0% | 70.9% to 92.9% | 85.0% of answers can be acted on at probability 0.95 or more |
| recall_refund_or_fix | forecast | 85.0% | 70.9% to 92.9% | 37.5% of answers can be acted on at probability 0.94 or more |
| rule_code_title | classify | 85.0% | 70.9% to 92.9% | 50.0% of answers can be acted on at probability 0.99 or more |
| ruling_subject | match | 85.0% | 70.9% to 92.9% | 65.0% of answers can be acted on at probability 1.00 or more |
| short_interest_percent_check | compute | 85.0% | 70.9% to 92.9% | 60.0% of answers can be acted on at probability 1.00 or more |
| spreadsheet_formula_result | compute | 85.0% | 70.9% to 92.9% | 50.0% of answers can be acted on at probability 1.00 or more |
| support_case_type | classify | 85.0% | 70.9% to 92.9% | 55.0% of answers can be acted on at probability 1.00 or more |
| support_next_step | compute | 85.0% | 70.9% to 92.9% | 62.5% of answers can be acted on at probability 0.99 or more |
| tariff_ruling_code | classify | 85.0% | 70.9% to 92.9% | 70.0% of answers can be acted on at probability 0.89 or more |
| task_from_another_job | verify | 85.0% | 70.9% to 92.9% | 82.5% of answers can be acted on at probability 0.83 or more |
| vehicle_complaint_component | classify | 85.0% | 70.9% to 92.9% | 67.5% of answers can be acted on at probability 0.97 or more |
| bank_item_for_definition | match | 87.5% | 73.9% to 94.5% | 80.0% of answers can be acted on at probability 0.98 or more |
| change_is_on_branch | compute | 87.5% | 73.9% to 94.5% | 62.5% of answers can be acted on at probability 0.98 or more |
| flight_times_wrong_entry | verify | 87.5% | 73.9% to 94.5% | 67.5% of answers can be acted on at probability 0.88 or more |
| grain_contract_spec | verify | 87.5% | 73.9% to 94.5% | 72.5% of answers can be acted on at probability 0.99 or more |
| new_drug_application_type | classify | 87.5% | 73.9% to 94.5% | 57.5% of answers can be acted on at probability 0.99 or more |
| patent_claim_reference | verify | 87.5% | 73.9% to 94.5% | 75.0% of answers can be acted on at probability 0.78 or more |
| prevailing_wage_level | compute | 87.5% | 73.9% to 94.5% | 70.0% of answers can be acted on at probability 0.97 or more |
| retracted_paper_field | classify | 87.5% | 73.9% to 94.5% | 82.5% of answers can be acted on at probability 0.81 or more |
| same_flaw_in_vendor_notice | match | 87.5% | 73.9% to 94.5% | 87.5% of answers can be acted on at probability 0.94 or more |
| small_business_award_agency | classify | 87.5% | 73.9% to 94.5% | 52.5% of answers can be acted on at probability 0.95 or more |
| snap_budget_correct | verify | 87.5% | 73.9% to 94.5% | 12.5% of answers can be acted on at probability 1.00 or more |
| storm_event_type | classify | 87.5% | 73.9% to 94.5% | 77.5% of answers can be acted on at probability 0.84 or more |
| trademark_class | classify | 87.5% | 73.9% to 94.5% | 80.0% of answers can be acted on at probability 0.99 or more |
| treasury_security_type | classify | 87.5% | 73.9% to 94.5% | 87.5% of answers can be acted on at probability 0.68 or more |
| unsafe_product_risk | classify | 87.5% | 73.9% to 94.5% | 82.5% of answers can be acted on at probability 0.96 or more |
| workflow_starts | compute | 87.5% | 73.9% to 94.5% | 82.5% of answers can be acted on at probability 1.00 or more |
| advisory_is_duplicate | match | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.96 or more |
| cattle_average_price_check | compute | 90.0% | 76.9% to 96.0% | 82.5% of answers can be acted on at probability 0.82 or more |
| crash_form_check | verify | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.98 or more |
| denied_claim_treatment_type | classify | 90.0% | 76.9% to 96.0% | 80.0% of answers can be acted on at probability 1.00 or more |
| detection_rule_technique | classify | 90.0% | 76.9% to 96.0% | 65.0% of answers can be acted on at probability 0.99 or more |
| diagnosis_age_conflict | classify | 90.0% | 76.9% to 96.0% | 82.5% of answers can be acted on at probability 0.94 or more |
| discharge_reportable_noncompliance | compute | 90.0% | 76.9% to 96.0% | 87.5% of answers can be acted on at probability 0.94 or more |
| duplicate_payment | verify | 90.0% | 76.9% to 96.0% | 77.5% of answers can be acted on at probability 0.96 or more |
| file_survives_commands | compute | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.91 or more |
| industry_for_job_description | classify | 90.0% | 76.9% to 96.0% | 90.0% of answers can be acted on at probability 0.81 or more |
| product_recalled_from_buyers | forecast | 90.0% | 76.9% to 96.0% | 67.5% of answers can be acted on at probability 0.72 or more |
| proxy_proposal_sponsor | classify | 90.0% | 76.9% to 96.0% | 72.5% of answers can be acted on at probability 0.71 or more |
| real_low_risk_claim | verify | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.94 or more |
| real_percent_error | compute | 90.0% | 76.9% to 96.0% | 72.5% of answers can be acted on at probability 0.98 or more |
| recall_record_answer | read | 90.0% | 76.9% to 96.0% | 90.0% of answers can be acted on at probability 0.89 or more |
| retraction_reason | classify | 90.0% | 76.9% to 96.0% | 70.0% of answers can be acted on at probability 0.98 or more |
| rule_action_type | classify | 90.0% | 76.9% to 96.0% | 92.5% of answers can be acted on at probability 0.97 or more |
| support_reply_match | match | 90.0% | 76.9% to 96.0% | 92.5% of answers can be acted on at probability 0.84 or more |
| tests_catch_the_bug | compute | 90.0% | 76.9% to 96.0% | 80.0% of answers can be acted on at probability 0.84 or more |
| typed_record_check | verify | 90.0% | 76.9% to 96.0% | 77.5% of answers can be acted on at probability 1.00 or more |
| vehicle_recall_component | classify | 90.0% | 76.9% to 96.0% | 92.5% of answers can be acted on at probability 0.87 or more |
| version_installed | compute | 90.0% | 76.9% to 96.0% | 90.0% of answers can be acted on at probability 0.75 or more |
| was_price_allowed | compute | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.88 or more |
| audit_finding_fix | match | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.84 or more |
| canada_drug_schedule | classify | 92.5% | 80.1% to 97.4% | 90.0% of answers can be acted on at probability 0.67 or more |
| command_does_what_is_asked | verify | 92.5% | 80.1% to 97.4% | 85.0% of answers can be acted on at probability 0.89 or more |
| conclusion_agrees | verify | 92.5% | 80.1% to 97.4% | 82.5% of answers can be acted on at probability 0.93 or more |
| contract_goods_works_services | classify | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.96 or more |
| control_behind_test | match | 92.5% | 80.1% to 97.4% | 90.0% of answers can be acted on at probability 0.93 or more |
| course_equivalent_at_other_college | match | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.79 or more |
| customs_entry_missing_fact | read | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.66 or more |
| enrolment_table_adds_up | verify | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.82 or more |
| fed_release_topic | classify | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.80 or more |
| flaw_weakness_type | classify | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.82 or more |
| funding_request_adds_up | verify | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.98 or more |
| immigration_petition_type | classify | 92.5% | 80.1% to 97.4% | 82.5% of answers can be acted on at probability 0.92 or more |
| largest_change_in_series | compute | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.74 or more |
| main_mesh_heading | match | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.87 or more |
| meeting_local_time | compute | 92.5% | 80.1% to 97.4% | 85.0% of answers can be acted on at probability 0.84 or more |
| questioned_cost_amount | read | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.98 or more |
| real_ballot_total_wrong | verify | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.79 or more |
| real_impossible_caller_id | verify | 92.5% | 80.1% to 97.4% | 90.0% of answers can be acted on at probability 0.68 or more |
| split_purchase | compute | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.73 or more |
| support_request_moved | classify | 92.5% | 80.1% to 97.4% | 85.0% of answers can be acted on at probability 0.95 or more |
| support_request_queue | classify | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.61 or more |
| uk_occupation_code | match | 92.5% | 80.1% to 97.4% | 90.0% of answers can be acted on at probability 0.75 or more |
| works_tender_trade | classify | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.98 or more |
| xbrl_tag_for_definition | match | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.83 or more |
| advisory_names_fixed_version | read | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.77 or more |
| air_quality_category | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.51 or more |
| amendment_applied | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| bank_enforcement_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.53 or more |
| breach_data_location | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.52 or more |
| bridge_summary_checks | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.67 or more |
| capacity_use_check | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.74 or more |
| command_for_task | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.64 or more |
| contract_silent_change | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.69 or more |
| device_problem_code | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.77 or more |
| diff_matches_message | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.54 or more |
| doj_case_topic | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.41 or more |
| electronics_shelf | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.68 or more |
| filing_totals_check | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.57 or more |
| industry_code_match | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| invoice_line_check | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.50 or more |
| line_item_tag | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.48 or more |
| notice_issuing_agency | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.69 or more |
| po_invoice_mismatch | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.54 or more |
| program_output | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.70 or more |
| spec_cited_standard_listed | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.52 or more |
| union_election_tally | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.56 or more |
| appeal_reasoning_direction | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.54 or more |
| assessment_ratio_check | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.68 or more |
| attack_technique_of_act | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.78 or more |
| billing_code_description | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.50 or more |
| breach_type | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.64 or more |
| case_citation_check | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.95 or more |
| cot_open_interest_check | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.61 or more |
| drug_protection_in_force | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.47 or more |
| fails_to_deliver_value | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.51 or more |
| fcm_net_capital_check | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.52 or more |
| function_description | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.63 or more |
| import_duty_due | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.64 or more |
| incident_report_on_time | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.96 or more |
| listing_answers_question | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.90 or more |
| news_code_for_definition | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.72 or more |
| organisation_name_match | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.38 or more |
| p_value_for_statistic | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.72 or more |
| pension_funding_status | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.78 or more |
| pension_plan_accounts_check | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.64 or more |
| plan_benefit_statement | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.85 or more |
| program_code_for_description | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.64 or more |
| real_p_value_too_small | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.59 or more |
| real_travel_claim_total | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.78 or more |
| recall_same_defect_two_countries | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.82 or more |
| regulation_heading_match | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.54 or more |
| roll_call_result | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.87 or more |
| standard_drug_name_match | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.50 or more |
| statement_in_news_story | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.76 or more |
| storm_casualties_reported | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.56 or more |
| unsafe_product_category | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.73 or more |
| allergen_statement_names | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.72 or more |
| api_operation_for_task | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| auction_bid_to_cover | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| aviation_probable_cause | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.51 or more |
| bank_balance_sheet_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| bdc_loan_marked_below_90 | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| chain_vote_tally | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.92 or more |
| citation_statement_check | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| claim_presented_date | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.77 or more |
| claim_vs_doj_release | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| claim_vs_fed_document | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.71 or more |
| claim_vs_fed_paper | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| claim_vs_medicines_alert | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| claim_vs_prospectus | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| claim_vs_regulation | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| claim_vs_sec_complaint | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| contract_clause_heading | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.62 or more |
| contract_entry_matches_notice | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| contract_term_date_or_unstated | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.72 or more |
| cot_speculators_net_long | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| delivery_matches_order | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| diagnosis_codes_together | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.55 or more |
| disaster_federal_share | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| discharge_within_limit | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| discount_window_record_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| effect_size_from_scores | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.96 or more |
| emissions_allowances_surrendered | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.69 or more |
| energy_report_adds_up | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.64 or more |
| flood_building_payment | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| flood_claim_dates_conflict | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| form_d_amounts_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| fund_fee_table_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| grain_lot_grade | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| indicator_for_definition | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| installed_version_affected | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.91 or more |
| inventory_entry_matches_flaw | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| job_ad_answer_check | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| job_notice_matches_order | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| loan_within_conforming_limit | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| meeting_invite_check | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.70 or more |
| news_headline | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.54 or more |
| nonprofit_return_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| notice_open_to_whom | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.70 or more |
| occupation_for_duties | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| pack_total_active_ingredient | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.58 or more |
| patent_claim_parent | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.55 or more |
| plan_cost_lookup | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| policy_wording_meaning | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.94 or more |
| procedure_code_from_table | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| prospectus_section | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.69 or more |
| readmission_measures_counted | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.51 or more |
| real_balance_sheet_mismatch | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| real_net_contents_mismatch | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.59 or more |
| real_nonprofit_return_error | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.73 or more |
| real_qualification_credit_mismatch | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.58 or more |
| real_water_violation_value | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.53 or more |
| recall_covers_vehicle | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| recall_reached_state | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| recall_unit_check | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.91 or more |
| recalled_lot_match | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| release_that_has_the_change | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| return_request_decision | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| sba_guarantee_within_cap | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.92 or more |
| setting_passes_audit | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.92 or more |
| shipping_paper_matches_table | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| study_evidence_tier | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| system_past_support | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| team_that_must_review | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| translation_matches | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.76 or more |

## Wrong answers given with the most confidence

- `trademark_class-0509baa87022`: answered **37** at 1.00, right answer **40**. Label from: publisher field. Evidence: `{"class": "040"}`
- `citizen_request_type-90d33da6bf42`: answered **MISSED WOODY WASTE SERVICE** at 1.00, right answer **MISSED HANDPILE SERVICE**. Label from: publisher field. Evidence: `{"type": "MISSED HANDPILE SERVICE", "parent_type": "GARBAGE", "department": "ENVIRONMENTAL SERVICES"}`
- `grocery_shelf_category-473a4317c9e7`: answered **chips_pretzels_snacks** at 1.00, right answer **frozen_appetizers_hors_d_oeuvres**. Label from: publisher field. Evidence: `{"category": "Frozen Appetizers & Hors D'oeuvres", "barcode": "085239607190"}`
- `citizen_request_type-9174a348d96a`: answered **MISSED WOODY WASTE SERVICE** at 1.00, right answer **MISSED HANDPILE SERVICE**. Label from: publisher field. Evidence: `{"type": "MISSED HANDPILE SERVICE", "parent_type": "GARBAGE", "department": "ENVIRONMENTAL SERVICES"}`
- `citizen_request_type-d4727578b7dc`: answered **DAMAGED GARBAGE CART** at 1.00, right answer **REQUEST PICK-UP OF UNWANTED GARBAGE CART**. Label from: publisher field. Evidence: `{"type": "REQUEST PICK-UP OF UNWANTED GARBAGE CART", "parent_type": "GARBAGE", "department": "ENVIRONMENTAL SERVICES"}`
- `tariff_ruling_chapter-a2f4253289fa`: answered **85** at 1.00, right answer **84**. Label from: publisher field. Evidence: `{"ruling": "600013804", "code": "8471709800", "justification": "is product by the terms of heading 8471 - Automatic data-processing machines and units thereof; magnetic or optical readers, machines for transcribing data `
- `kitchen_inspection_item-91537383a9f3`: answered **4-2A** at 1.00, right answer **12A**. Label from: publisher field. Evidence: `{"item_number": "12A", "inspection": "16396"}`
- `support_case_type-9de8204855a1`: answered **manage_pay_bill** at 1.00, right answer **status_due_amount**. Label from: publisher field. Evidence: `{"flow": "subscription_inquiry", "subflow": "status_due_amount"}`
- `support_case_type-9ceb6571cdee`: answered **refund_status** at 1.00, right answer **refund_update**. Label from: publisher field. Evidence: `{"flow": "product_defect", "subflow": "refund_update"}`
- `household_premium-b7aed5765df0`: answered **D** at 1.00, right answer **E**. Label from: arithmetic. Evidence: `{"answer": 1752.53, "children": 4, "tobacco": 0}`
- `card_merchant_category-c19b2c6219ff`: answered **lodging** at 1.00, right answer **travel**. Label from: publisher field. Evidence: `{"cat_descr": "Travel", "purchases_like_this": 1}`
- `tariff_ruling_chapter-15916be47f22`: answered **20** at 1.00, right answer **19**. Label from: publisher field. Evidence: `{"ruling": "600016008", "code": "1905908000", "justification": "(GIR)s\nGIR 1 has been used to classify this product by the terms of heading 1905 - Bread, pastry, cakes, biscuits and other bakers' wares, whether or not c`
- `real_pay_gap_contradiction-f9d266a74925`: answered **no** at 1.00, right answer **yes**. Label from: arithmetic. Evidence: `{"median_man_quarter": 3, "median_woman_quarter": 2, "stated_gap": 9.8, "year": 2023}`
- `real_hospital_report_error-63770afae15d`: answered **none** at 1.00, right answer **assets**. Label from: arithmetic. Evidence: `{"broken": ["assets"], "gap": 7006.0}`
- `injury_event_code-26e0fa2e4f70`: answered **debris** at 1.00, right answer **struck**. Label from: publisher field. Evidence: `{"event": "Struck by object", "injury": "Bruise/contusion, eye."}`
