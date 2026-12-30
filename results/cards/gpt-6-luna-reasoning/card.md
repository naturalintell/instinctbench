# Report card: gpt-6-luna (reasoning)

19783 test items, 495 task families. Accuracy **84.8%** (95% interval 84.3% to 85.3%). A call that failed counts as wrong (0).

| Measure | Value |
|---|---|
| Cost per 1,000 decisions | $0.137 |
| Response time, median / 95th percentile | 1045 / 5637 ms |
| Calibration error (0 is best) | 0.073 |
| Brier score (0 is best) | 0.237 |
| Share of decisions code can take at 5% error | 70.0% |

## Task families, weakest first

| Family | Needs | Accuracy | 95% interval | Acting at 5% error |
|---|---|---|---|---|
| la_inspection_result | forecast | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| issue_outcome | forecast | 32.5% | 20.1% to 48.0% | 2.5% of answers can be acted on at probability 0.98 or more |
| sf_permit_expires | forecast | 35.0% | 22.1% to 50.5% | no threshold reaches it |
| civil_case_duration | forecast | 37.5% | 24.2% to 53.0% | 7.5% of answers can be acted on at probability 0.62 or more |
| learner_course_result | forecast | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| rule_on_schedule | forecast | 37.5% | 24.2% to 53.0% | 7.5% of answers can be acted on at probability 0.98 or more |
| ambulance_call_outcome | forecast | 40.0% | 26.3% to 55.4% | 5.0% of answers can be acted on at probability 0.85 or more |
| device_cleared_within_90_days | forecast | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| mine_penalty_after_contest | forecast | 40.0% | 26.3% to 55.4% | 2.5% of answers can be acted on at probability 0.68 or more |
| fuel_stock_out_length | forecast | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| hospital_discharge_destination | forecast | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| kitchen_reinspection_grade | forecast | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| petition_support | forecast | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| generator_technology | classify | 45.0% | 30.7% to 60.2% | 12.5% of answers can be acted on at probability 0.98 or more |
| nyc_construction_violation_class | classify | 45.0% | 30.7% to 60.2% | 2.5% of answers can be acted on at probability 0.98 or more |
| renewable_project_decision | forecast | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| retailer_gone_in_three_years | forecast | 45.0% | 30.7% to 60.2% | 15.0% of answers can be acted on at probability 0.82 or more |
| curriculum_aim_year | classify | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| insurance_complaint_moved_insurer | forecast | 47.5% | 32.9% to 62.5% | 5.0% of answers can be acted on at probability 0.67 or more |
| orphan_designation_dropped | forecast | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| rule_significance | classify | 47.5% | 32.9% to 62.5% | 2.5% of answers can be acted on at probability 0.99 or more |
| sentence_vs_guideline_range | forecast | 47.5% | 32.9% to 62.5% | 2.5% of answers can be acted on at probability 0.99 or more |
| vacancy_cancelled | forecast | 47.5% | 32.9% to 62.5% | 5.0% of answers can be acted on at probability 0.70 or more |
| water_limit_exceeded_again | forecast | 47.5% | 32.9% to 62.5% | 10.0% of answers can be acted on at probability 0.96 or more |
| audit_finding_repeats | forecast | 50.0% | 35.2% to 64.8% | 10.0% of answers can be acted on at probability 0.93 or more |
| outbreak_over_two_weeks | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| pay_gap_report_late | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| readmission_penalty_next_year | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| real_college_figure_corrected | verify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| citation_reduced_on_appeal | forecast | 52.5% | 37.5% to 67.1% | 5.0% of answers can be acted on at probability 0.73 or more |
| fix_belongs_on_stable | classify | 52.5% | 37.5% to 67.1% | 5.0% of answers can be acted on at probability 0.98 or more |
| irish_planning_refused | forecast | 52.5% | 37.5% to 67.1% | 2.5% of answers can be acted on at probability 0.78 or more |
| proxy_vote_cast | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| uk_product_risk_level | classify | 52.5% | 37.5% to 67.1% | 2.5% of answers can be acted on at probability 0.99 or more |
| vendor_severity_rating | classify | 52.5% | 37.5% to 67.1% | 7.5% of answers can be acted on at probability 0.94 or more |
| aircraft_defect_comes_back | forecast | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 0.96 or more |
| aviation_accident_event | classify | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| complaint_leads_to_notice | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| denied_claim_overturned | forecast | 55.0% | 39.8% to 69.3% | 10.0% of answers can be acted on at probability 0.82 or more |
| england_next_inspection_grade | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| flood_claim_paid | forecast | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 0.90 or more |
| invoice_paid_late | forecast | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 0.68 or more |
| nyc_housing_violation_class | classify | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 0.99 or more |
| order_line_later_credited | forecast | 55.0% | 39.8% to 69.3% | 7.5% of answers can be acted on at probability 0.97 or more |
| pull_request_merged | forecast | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 0.98 or more |
| qualification_subject_area | classify | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| retention_period | classify | 55.0% | 39.8% to 69.3% | 10.0% of answers can be acted on at probability 0.91 or more |
| sba_loan_charged_off | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| vendor_fix_shipped | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| care_grade_next_inspection | forecast | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| country_income_group | classify | 57.5% | 42.2% to 71.5% | 57.5% of answers can be acted on at probability 0.88 or more |
| dam_hazard_class | classify | 57.5% | 42.2% to 71.5% | 5.0% of answers can be acted on at probability 0.88 or more |
| drug_recall_severity | classify | 57.5% | 42.2% to 71.5% | 5.0% of answers can be acted on at probability 0.96 or more |
| access_request_outcome | forecast | 60.0% | 44.6% to 73.7% | 10.0% of answers can be acted on at probability 0.82 or more |
| audit_material_weakness | classify | 60.0% | 44.6% to 73.7% | 7.5% of answers can be acted on at probability 0.91 or more |
| broadband_funding_outcome | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| card_merchant_category | classify | 60.0% | 44.6% to 73.7% | 10.0% of answers can be acted on at probability 0.99 or more |
| college_closes_within_three_years | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| federal_purchase_category | classify | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| fresh_item_runs_out_tomorrow | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| mine_accident_class | classify | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| paper_later_retracted | forecast | 60.0% | 44.6% to 73.7% | 2.5% of answers can be acted on at probability 0.99 or more |
| sanctions_alias_match | match | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| spill_case_open_after_year | forecast | 60.0% | 44.6% to 73.7% | 2.5% of answers can be acted on at probability 0.91 or more |
| copyright_renewed | forecast | 62.5% | 47.0% to 75.8% | 10.0% of answers can be acted on at probability 0.84 or more |
| employment_claim_type | classify | 62.5% | 47.0% to 75.8% | 30.0% of answers can be acted on at probability 0.94 or more |
| eu_corrigendum_reading | verify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| log_level | classify | 62.5% | 47.0% to 75.8% | 5.0% of answers can be acted on at probability 0.99 or more |
| medicare_claim_improper | forecast | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| pesticide_signal_word | classify | 62.5% | 47.0% to 75.8% | 22.5% of answers can be acted on at probability 0.94 or more |
| phone_number_type | classify | 62.5% | 47.0% to 75.8% | 30.0% of answers can be acted on at probability 0.99 or more |
| sale_still_on_next_month | forecast | 62.5% | 47.0% to 75.8% | 2.5% of answers can be acted on at probability 0.90 or more |
| civil_case_ending | forecast | 65.0% | 49.5% to 77.9% | 12.5% of answers can be acted on at probability 0.68 or more |
| cleared_device_later_recalled | forecast | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| crash_worst_injury | forecast | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| diagnosis_severity_level | classify | 65.0% | 49.5% to 77.9% | 15.0% of answers can be acted on at probability 0.98 or more |
| flaw_severity | classify | 65.0% | 49.5% to 77.9% | 10.0% of answers can be acted on at probability 0.97 or more |
| irish_planning_appeal | forecast | 65.0% | 49.5% to 77.9% | 2.5% of answers can be acted on at probability 0.84 or more |
| mot_fails_next_year | forecast | 65.0% | 49.5% to 77.9% | 7.5% of answers can be acted on at probability 0.72 or more |
| outbreak_cause | forecast | 65.0% | 49.5% to 77.9% | 30.0% of answers can be acted on at probability 0.91 or more |
| planned_retirement_kept | forecast | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| protein_structure_class | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| school_admissions_decision | classify | 65.0% | 49.5% to 77.9% | 32.5% of answers can be acted on at probability 0.88 or more |
| support_request_closed | forecast | 65.0% | 49.5% to 77.9% | 5.0% of answers can be acted on at probability 0.97 or more |
| citation_class | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| commit_change_type | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| commit_that_caused_bug | match | 67.5% | 52.0% to 79.9% | 45.0% of answers can be acted on at probability 0.97 or more |
| company_sector_from_name | classify | 67.5% | 52.0% to 79.9% | 27.5% of answers can be acted on at probability 0.94 or more |
| complaint_program | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| factory_output_next_month | forecast | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| fund_holding_asset_class | classify | 67.5% | 52.0% to 79.9% | 65.0% of answers can be acted on at probability 0.88 or more |
| money_fund_holding_category | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| petition_accepted | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| story_filed_under_topic | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| unhealthy_air_next_day | forecast | 67.5% | 52.0% to 79.9% | 7.5% of answers can be acted on at probability 0.98 or more |
| violation_severity_class | classify | 67.5% | 52.0% to 79.9% | 2.5% of answers can be acted on at probability 0.96 or more |
| audit_finding_category | classify | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| audit_finding_part | classify | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| commit_introduced_bug | forecast | 70.0% | 54.6% to 81.9% | 10.0% of answers can be acted on at probability 0.90 or more |
| faulty_file | match | 70.0% | 54.6% to 81.9% | 27.5% of answers can be acted on at probability 0.97 or more |
| house_sale_price_band | forecast | 70.0% | 54.6% to 81.9% | 5.0% of answers can be acted on at probability 0.98 or more |
| issue_priority | classify | 70.0% | 54.6% to 81.9% | 2.5% of answers can be acted on at probability 0.88 or more |
| licence_category | classify | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| mine_injury_severity | forecast | 70.0% | 54.6% to 81.9% | 25.0% of answers can be acted on at probability 0.96 or more |
| planned_generator_outcome | forecast | 70.0% | 54.6% to 81.9% | 30.0% of answers can be acted on at probability 0.84 or more |
| real_filing_error_term | compute | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| spec_division | classify | 70.0% | 54.6% to 81.9% | 52.5% of answers can be acted on at probability 0.99 or more |
| which_version_is_fixed | verify | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| access_request_institution | classify | 72.5% | 57.2% to 83.9% | 55.0% of answers can be acted on at probability 0.90 or more |
| charity_purpose | classify | 72.5% | 57.2% to 83.9% | 62.5% of answers can be acted on at probability 0.93 or more |
| citizen_request_type | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| civil_judgment_winner | forecast | 72.5% | 57.2% to 83.9% | 32.5% of answers can be acted on at probability 0.76 or more |
| flaw_attack_automatable | classify | 72.5% | 57.2% to 83.9% | 17.5% of answers can be acted on at probability 0.97 or more |
| flood_alert_escalates | forecast | 72.5% | 57.2% to 83.9% | 25.0% of answers can be acted on at probability 0.82 or more |
| france_recall_category | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| journal_entry_account | match | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| kitchen_next_inspection | forecast | 72.5% | 57.2% to 83.9% | 10.0% of answers can be acted on at probability 0.72 or more |
| mot_worst_defect | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| museum_object_class | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| referee_verdict | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| study_type | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| truck_out_of_service | classify | 72.5% | 57.2% to 83.9% | 35.0% of answers can be acted on at probability 0.96 or more |
| xbrl_debit_or_credit | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| aircraft_defect_system | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| brand_reported_again | forecast | 75.0% | 59.8% to 85.8% | 22.5% of answers can be acted on at probability 0.80 or more |
| broadcast_complaint_upheld | forecast | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| calgary_discretionary_use | classify | 75.0% | 59.8% to 85.8% | 15.0% of answers can be acted on at probability 0.96 or more |
| caller_number_reported_again | forecast | 75.0% | 59.8% to 85.8% | 5.0% of answers can be acted on at probability 0.95 or more |
| correction_by_publisher | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| cvss_score_matches_vector | compute | 75.0% | 59.8% to 85.8% | 2.5% of answers can be acted on at probability 1.00 or more |
| device_incident_outcome | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| device_recall_severity | classify | 75.0% | 59.8% to 85.8% | 12.5% of answers can be acted on at probability 0.96 or more |
| device_risk_class | classify | 75.0% | 59.8% to 85.8% | 2.5% of answers can be acted on at probability 0.99 or more |
| flaw_exploited_later | forecast | 75.0% | 59.8% to 85.8% | 17.5% of answers can be acted on at probability 0.99 or more |
| food_recall_severity | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| fuel_runs_out_next_week | forecast | 75.0% | 59.8% to 85.8% | 10.0% of answers can be acted on at probability 0.89 or more |
| function_was_altered | verify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| next_version_number | classify | 75.0% | 59.8% to 85.8% | 50.0% of answers can be acted on at probability 0.97 or more |
| occupation_for_job_description | match | 75.0% | 59.8% to 85.8% | 40.0% of answers can be acted on at probability 0.98 or more |
| opinion_role | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| paediatric_study_waived | forecast | 75.0% | 59.8% to 85.8% | 15.0% of answers can be acted on at probability 0.96 or more |
| payment_account_code | match | 75.0% | 59.8% to 85.8% | 42.5% of answers can be acted on at probability 0.98 or more |
| rail_accident_cause | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| rule_dropped | forecast | 75.0% | 59.8% to 85.8% | 12.5% of answers can be acted on at probability 0.99 or more |
| us_school_closes_next_year | forecast | 75.0% | 59.8% to 85.8% | 22.5% of answers can be acted on at probability 0.96 or more |
| chain_proposal_outcome | forecast | 77.5% | 62.5% to 87.7% | 27.5% of answers can be acted on at probability 0.78 or more |
| commit_later_reverted | forecast | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| course_funding_type | classify | 77.5% | 62.5% to 87.7% | 60.0% of answers can be acted on at probability 0.84 or more |
| essential_skill | match | 77.5% | 62.5% to 87.7% | 57.5% of answers can be acted on at probability 0.95 or more |
| flaw_access_needed | classify | 77.5% | 62.5% to 87.7% | 65.0% of answers can be acted on at probability 0.93 or more |
| flight_arrives_late | forecast | 77.5% | 62.5% to 87.7% | 12.5% of answers can be acted on at probability 0.88 or more |
| migration_before_or_after_deploy | classify | 77.5% | 62.5% to 87.7% | 7.5% of answers can be acted on at probability 0.99 or more |
| private_issuer_industry | classify | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| real_bug_still_in_code | verify | 77.5% | 62.5% to 87.7% | 60.0% of answers can be acted on at probability 0.98 or more |
| residue_presumptive_violation | classify | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| veterans_appeal_granted | forecast | 77.5% | 62.5% to 87.7% | no threshold reaches it |
| bill_policy_area | classify | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| bridge_falls_to_poor | forecast | 80.0% | 65.2% to 89.5% | 10.0% of answers can be acted on at probability 0.78 or more |
| curriculum_aim_builds_on | match | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| device_review_panel | classify | 80.0% | 65.2% to 89.5% | 75.0% of answers can be acted on at probability 0.92 or more |
| diagnosis_payment_category | classify | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| document_kind | classify | 80.0% | 65.2% to 89.5% | 72.5% of answers can be acted on at probability 0.96 or more |
| exception_to_raise | classify | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| fed_document_type | classify | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| grant_activity_category | classify | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| injured_body_part | read | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| issue_team | classify | 80.0% | 65.2% to 89.5% | 50.0% of answers can be acted on at probability 0.96 or more |
| network_equipment_type | classify | 80.0% | 65.2% to 89.5% | 75.0% of answers can be acted on at probability 0.96 or more |
| pesticide_product_type | classify | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| preprint_subject | classify | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| real_retail_barcode_check_digit | compute | 80.0% | 65.2% to 89.5% | no threshold reaches it |
| research_award_directorate | classify | 80.0% | 65.2% to 89.5% | 67.5% of answers can be acted on at probability 0.94 or more |
| support_next_step | compute | 80.0% | 65.2% to 89.5% | 72.5% of answers can be acted on at probability 0.96 or more |
| arrival_weather_turns_low | forecast | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| entity_other_name_match | match | 82.5% | 68.0% to 91.3% | 60.0% of answers can be acted on at probability 0.94 or more |
| federal_job_grade | classify | 82.5% | 68.0% to 91.3% | 15.0% of answers can be acted on at probability 0.94 or more |
| kitchen_inspection_item | classify | 82.5% | 68.0% to 91.3% | 60.0% of answers can be acted on at probability 0.99 or more |
| lei_checksum | compute | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| nih_institute | classify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| product_recalled_from_buyers | forecast | 82.5% | 68.0% to 91.3% | 35.0% of answers can be acted on at probability 0.80 or more |
| question_department | classify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| real_corrected_wording | verify | 82.5% | 68.0% to 91.3% | 50.0% of answers can be acted on at probability 0.95 or more |
| retracted_paper_field | classify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| support_case_type | classify | 82.5% | 68.0% to 91.3% | 5.0% of answers can be acted on at probability 1.00 or more |
| support_same_question | match | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| tariff_heading | match | 82.5% | 68.0% to 91.3% | 75.0% of answers can be acted on at probability 0.96 or more |
| tariff_ruling_chapter | classify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| audit_finding_recommendation | match | 85.0% | 70.9% to 92.9% | 77.5% of answers can be acted on at probability 0.98 or more |
| audit_finding_requirement | classify | 85.0% | 70.9% to 92.9% | 5.0% of answers can be acted on at probability 1.00 or more |
| bank_fails_within_two_years | forecast | 85.0% | 70.9% to 92.9% | 7.5% of answers can be acted on at probability 0.99 or more |
| bank_item_for_definition | match | 85.0% | 70.9% to 92.9% | 85.0% of answers can be acted on at probability 0.88 or more |
| cited_authority | match | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| complaint_raises_standard | classify | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| defense_for_technique | match | 85.0% | 70.9% to 92.9% | 72.5% of answers can be acted on at probability 0.97 or more |
| device_recall_cause | classify | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| injury_event_code | classify | 85.0% | 70.9% to 92.9% | 82.5% of answers can be acted on at probability 0.93 or more |
| insider_transaction_code | classify | 85.0% | 70.9% to 92.9% | 55.0% of answers can be acted on at probability 0.98 or more |
| issue_type | classify | 85.0% | 70.9% to 92.9% | 57.5% of answers can be acted on at probability 0.99 or more |
| licence_of_notice | match | 85.0% | 70.9% to 92.9% | 82.5% of answers can be acted on at probability 0.93 or more |
| log_line_source | match | 85.0% | 70.9% to 92.9% | 32.5% of answers can be acted on at probability 0.97 or more |
| mp_interest_category | classify | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| nserc_evaluation_group | classify | 85.0% | 70.9% to 92.9% | 70.0% of answers can be acted on at probability 0.85 or more |
| patent_ipc_class | classify | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| principal_diagnosis_edit | classify | 85.0% | 70.9% to 92.9% | no threshold reaches it |
| test_file_for_change | match | 85.0% | 70.9% to 92.9% | 57.5% of answers can be acted on at probability 0.97 or more |
| trademark_disclaimer | classify | 85.0% | 70.9% to 92.9% | 82.5% of answers can be acted on at probability 0.86 or more |
| complaint_product | classify | 87.0% | 67.9% to 95.5% | 87.0% of answers can be acted on at probability 0.88 or more |
| api_error_status | classify | 87.5% | 73.9% to 94.5% | no threshold reaches it |
| apprenticeship_for_duties | match | 87.5% | 73.9% to 94.5% | 85.0% of answers can be acted on at probability 0.95 or more |
| audit_questioned_costs | read | 87.5% | 73.9% to 94.5% | 75.0% of answers can be acted on at probability 0.96 or more |
| course_equivalent_at_other_college | match | 87.5% | 73.9% to 94.5% | 82.5% of answers can be acted on at probability 0.98 or more |
| disaster_damage_category | classify | 87.5% | 73.9% to 94.5% | 75.0% of answers can be acted on at probability 0.97 or more |
| doj_case_topic | classify | 87.5% | 73.9% to 94.5% | 82.5% of answers can be acted on at probability 0.98 or more |
| federal_job_series | classify | 87.5% | 73.9% to 94.5% | 82.5% of answers can be acted on at probability 0.88 or more |
| food_product_industry_code | classify | 87.5% | 73.9% to 94.5% | 87.5% of answers can be acted on at probability 0.84 or more |
| kitchen_closed_by_inspector | classify | 87.5% | 73.9% to 94.5% | 82.5% of answers can be acted on at probability 0.76 or more |
| line_item_statement | classify | 87.5% | 73.9% to 94.5% | 57.5% of answers can be acted on at probability 0.96 or more |
| merge_company_records | match | 87.5% | 73.9% to 94.5% | no threshold reaches it |
| real_typo_in_text | read | 87.5% | 73.9% to 94.5% | 17.5% of answers can be acted on at probability 1.00 or more |
| retail_barcode_check_digit | compute | 87.5% | 73.9% to 94.5% | no threshold reaches it |
| small_business_award_agency | classify | 87.5% | 73.9% to 94.5% | 15.0% of answers can be acted on at probability 0.99 or more |
| vehicle_complaint_component | classify | 87.5% | 73.9% to 94.5% | 80.0% of answers can be acted on at probability 0.88 or more |
| vehicle_recall_component | classify | 87.5% | 73.9% to 94.5% | 90.0% of answers can be acted on at probability 0.94 or more |
| work_injury_nature | classify | 87.5% | 73.9% to 94.5% | 60.0% of answers can be acted on at probability 0.98 or more |
| works_tender_trade | classify | 87.5% | 73.9% to 94.5% | 85.0% of answers can be acted on at probability 0.94 or more |
| advisory_is_duplicate | match | 90.0% | 76.9% to 96.0% | no threshold reaches it |
| chain_proposal_type | classify | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.88 or more |
| detection_rule_technique | classify | 90.0% | 76.9% to 96.0% | 70.0% of answers can be acted on at probability 0.98 or more |
| engine_audit_decision | compute | 90.0% | 76.9% to 96.0% | no threshold reaches it |
| grocery_shelf_category | classify | 90.0% | 76.9% to 96.0% | 67.5% of answers can be acted on at probability 0.99 or more |
| industry_for_job_description | classify | 90.0% | 76.9% to 96.0% | 87.5% of answers can be acted on at probability 0.87 or more |
| invoice_line_check | compute | 90.0% | 76.9% to 96.0% | 12.5% of answers can be acted on at probability 1.00 or more |
| new_drug_application_type | classify | 90.0% | 76.9% to 96.0% | 72.5% of answers can be acted on at probability 0.98 or more |
| questioned_cost_amount | read | 90.0% | 76.9% to 96.0% | 90.0% of answers can be acted on at probability 0.99 or more |
| retraction_reason | classify | 90.0% | 76.9% to 96.0% | 92.5% of answers can be acted on at probability 0.92 or more |
| same_product_listing | match | 90.0% | 76.9% to 96.0% | 45.0% of answers can be acted on at probability 0.99 or more |
| standard_for_title | match | 90.0% | 76.9% to 96.0% | no threshold reaches it |
| support_request_moved | classify | 90.0% | 76.9% to 96.0% | no threshold reaches it |
| support_request_queue | classify | 90.0% | 76.9% to 96.0% | 80.0% of answers can be acted on at probability 0.93 or more |
| team_that_must_review | compute | 90.0% | 76.9% to 96.0% | 87.5% of answers can be acted on at probability 0.99 or more |
| work_injury_cause | classify | 90.0% | 76.9% to 96.0% | 82.5% of answers can be acted on at probability 0.84 or more |
| audit_finding_fix | match | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.88 or more |
| bank_enforcement_type | classify | 92.5% | 80.1% to 97.4% | no threshold reaches it |
| capital_or_operating | classify | 92.5% | 80.1% to 97.4% | 42.5% of answers can be acted on at probability 0.90 or more |
| command_does_what_is_asked | verify | 92.5% | 80.1% to 97.4% | 70.0% of answers can be acted on at probability 0.99 or more |
| conclusion_agrees | verify | 92.5% | 80.1% to 97.4% | 82.5% of answers can be acted on at probability 0.91 or more |
| contract_goods_works_services | classify | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.84 or more |
| denied_claim_treatment_type | classify | 92.5% | 80.1% to 97.4% | no threshold reaches it |
| device_type_for_clearance | match | 92.5% | 80.1% to 97.4% | 85.0% of answers can be acted on at probability 0.94 or more |
| diagnosis_code_lookup | match | 92.5% | 80.1% to 97.4% | 77.5% of answers can be acted on at probability 0.97 or more |
| drug_label_section | classify | 92.5% | 80.1% to 97.4% | 80.0% of answers can be acted on at probability 0.99 or more |
| flaky_test_or_not | classify | 92.5% | 80.1% to 97.4% | 57.5% of answers can be acted on at probability 0.96 or more |
| flaw_weakness_type | classify | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.82 or more |
| industry_code_match | match | 92.5% | 80.1% to 97.4% | 85.0% of answers can be acted on at probability 0.95 or more |
| issue_component | match | 92.5% | 80.1% to 97.4% | 82.5% of answers can be acted on at probability 0.94 or more |
| job_training_level | classify | 92.5% | 80.1% to 97.4% | 72.5% of answers can be acted on at probability 0.96 or more |
| la_permit_type | classify | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.86 or more |
| pesticide_restricted_use | classify | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.83 or more |
| recall_refund_or_fix | forecast | 92.5% | 80.1% to 97.4% | 70.0% of answers can be acted on at probability 0.92 or more |
| rental_building_audit_tier | compute | 92.5% | 80.1% to 97.4% | no threshold reaches it |
| ruling_subject | match | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.98 or more |
| same_flaw_in_vendor_notice | match | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.98 or more |
| translation_matches | verify | 92.5% | 80.1% to 97.4% | 90.0% of answers can be acted on at probability 0.98 or more |
| xbrl_tag_for_definition | match | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.87 or more |
| advisory_names_fixed_version | read | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.84 or more |
| attack_technique_of_act | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.56 or more |
| breach_data_location | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.56 or more |
| canada_drug_schedule | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.83 or more |
| control_chart_signal | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| crash_form_check | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.90 or more |
| dangerous_goods_segregation | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.84 or more |
| device_problem_code | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.62 or more |
| driver_hours_limit | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| electronics_shelf | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.68 or more |
| fed_release_topic | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.76 or more |
| immigration_petition_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.48 or more |
| industry_of_product | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.78 or more |
| licences_fit_together | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.78 or more |
| line_item_tag | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.56 or more |
| main_mesh_heading | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.61 or more |
| news_code_for_definition | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.84 or more |
| payroll_tax_check | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.98 or more |
| percent_total_missing | read | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.98 or more |
| procedure_code_from_table | read | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.82 or more |
| proxy_proposal_sponsor | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.62 or more |
| real_barcode_error | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| tariff_ruling_code | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.78 or more |
| trademark_class | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.84 or more |
| trademark_maintenance_window | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| uk_occupation_code | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.72 or more |
| uk_tax_topic | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.91 or more |
| breach_type | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.72 or more |
| chain_vote_tally | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| change_inside_window | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| cheapest_shop_for_quantity | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| contract_clause_heading | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.84 or more |
| control_behind_test | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.86 or more |
| customs_entry_missing_fact | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.88 or more |
| electricity_bill_amount | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| exempt_return_form | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| firewall_lets_through | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| flight_times_wrong_entry | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.94 or more |
| function_description | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.56 or more |
| import_code_industry | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.79 or more |
| import_duty_due | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| inventory_entry_matches_flaw | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.98 or more |
| kitchen_score_check | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| meeting_invite_check | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.87 or more |
| next_hop_for_address | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| patent_claim_parent | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.72 or more |
| patent_claim_reference | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.95 or more |
| pay_falls_below_minimum | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| plan_benefit_statement | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.86 or more |
| pupil_mistake | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| real_cfr_amendment_error | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.91 or more |
| real_low_risk_claim | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| real_p_value_too_small | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.98 or more |
| real_pay_gap_contradiction | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.99 or more |
| real_spec_unit_mismatch | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.96 or more |
| real_specimen_coordinate_error | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.91 or more |
| regulation_heading_match | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.93 or more |
| release_that_has_the_change | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.87 or more |
| return_request_decision | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.94 or more |
| rule_action_type | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.94 or more |
| rule_code_title | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.98 or more |
| statement_in_news_story | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.78 or more |
| support_reply_match | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.58 or more |
| task_from_another_job | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.79 or more |
| unsafe_product_category | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.68 or more |
| unsafe_product_risk | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.95 or more |
| aid_return_on_withdrawal | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| air_quality_category | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| allergen_statement_names | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.78 or more |
| alternate_airport_needed | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| amendment_applied | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| api_operation_for_task | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| appeal_deadline | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| appeal_reasoning_direction | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.78 or more |
| assessment_ratio_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| auction_bid_to_cover | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| aviation_probable_cause | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.88 or more |
| bank_balance_sheet_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| bank_highest_capital_ratio | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| bdc_loan_marked_below_90 | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| billing_code_description | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.84 or more |
| bridge_summary_checks | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| call_time_allowed | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| capacity_use_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| carrier_maintenance_measure | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| case_citation_check | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| cattle_average_price_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| change_is_on_branch | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| citation_statement_check | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| claim_presented_date | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| claim_vs_doj_release | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| claim_vs_fed_document | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| claim_vs_fed_paper | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| claim_vs_medicines_alert | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| claim_vs_prospectus | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| claim_vs_regulation | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| claim_vs_sec_complaint | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| command_for_task | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| comp_weekly_benefit | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| contract_entry_matches_notice | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| contract_silent_change | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.78 or more |
| contract_term_date_or_unstated | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| cot_open_interest_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| cot_speculators_net_long | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| coursework_reaches_pass | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| cron_next_run | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| delivery_matches_order | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.78 or more |
| depreciation_deduction | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| diagnosis_age_conflict | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.74 or more |
| diagnosis_codes_together | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| diff_matches_message | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.83 or more |
| disaster_federal_share | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| discharge_reportable_noncompliance | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| discharge_within_limit | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| discount_window_record_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| drug_protection_in_force | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| duplicate_payment | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| effect_size_from_scores | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| emissions_allowances_surrendered | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| energy_report_adds_up | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| enrolment_table_adds_up | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| fails_to_deliver_value | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| fcm_net_capital_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| federal_withholding | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| file_survives_commands | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.62 or more |
| filing_totals_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.78 or more |
| filing_which_figure_is_wrong | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| flood_building_payment | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| flood_building_rating_era | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| flood_claim_dates_conflict | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| form_d_amounts_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| fridge_energy_limit_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| fund_fee_table_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| funding_request_adds_up | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| grain_contract_spec | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.88 or more |
| grain_lot_grade | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| greenhouse_reporting_first_exit | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| guideline_range | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| hazard_label_check | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.94 or more |
| household_premium | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| incident_report_on_time | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| income_tax_on_wages | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.94 or more |
| indicator_for_definition | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| installed_version_affected | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| job_ad_answer_check | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| job_notice_matches_order | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| largest_change_in_series | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| listing_answers_question | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| loan_within_conforming_limit | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| meeting_local_time | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| member_cost_share | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| mine_penalty_amount | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| mixture_skin_hazard | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| news_headline | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| nonprofit_return_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| notice_issuing_agency | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| notice_open_to_whom | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.58 or more |
| nursing_hours_standard | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| occupation_for_duties | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| organic_residue_limit | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| organisation_name_match | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.82 or more |
| p_value_for_statistic | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| pack_total_active_ingredient | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| payment_application | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| pension_funding_status | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| pension_plan_accounts_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| per_diem_total | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| plan_cost_lookup | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| po_invoice_mismatch | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| policy_wording_meaning | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| political_ad_report_on_time | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| premium_rebate_owed | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| prevailing_wage_level | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| program_code_for_description | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| program_output | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| promotion_pay_rate | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| prospectus_section | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| readmission_measures_counted | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| real_ad_running_total | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| real_balance_sheet_mismatch | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 1.00 or more |
| real_ballot_total_wrong | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| real_benefit_payment_error | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| real_hospital_report_error | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| real_impossible_caller_id | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.98 or more |
| real_meeting_weekday | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| real_net_contents_mismatch | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| real_nonprofit_return_error | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| real_percent_error | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.96 or more |
| real_qualification_credit_mismatch | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| real_recall_device_identifier | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| real_travel_claim_total | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| real_type_a_threshold | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| real_water_violation_value | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| recall_covers_vehicle | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| recall_reached_state | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| recall_record_answer | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| recall_same_defect_two_countries | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.96 or more |
| recall_unit_check | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.96 or more |
| recalled_lot_match | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| record_disposal_due | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.96 or more |
| roll_call_result | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| route_origin_validity | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| sba_guarantee_within_cap | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| setting_passes_audit | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.72 or more |
| shipping_paper_matches_table | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| short_interest_percent_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| snap_benefit_amount | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| snap_budget_correct | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| spec_cited_standard_listed | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| spec_dual_units_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| split_purchase | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| spreadsheet_formula_result | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| sql_queries_agree | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| sql_query_result | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| standard_drug_name_match | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.88 or more |
| storm_casualties_reported | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.78 or more |
| storm_event_type | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.75 or more |
| study_evidence_tier | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| system_past_support | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| tests_catch_the_bug | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| transfer_stay_payment | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| treasury_security_type | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| type_a_program_count | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| typed_record_check | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| union_election_tally | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| vehicle_movement_before_crash | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.86 or more |
| version_installed | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| was_price_allowed | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| work_guarantee_owed | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| workflow_starts | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |
| yield_curve_inverted | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.99 or more |

## Wrong answers given with the most confidence

- `lei_checksum-65c03d216d9a`: answered **no** at 1.00, right answer **yes**. Label from: arithmetic. Evidence: `{}`
- `real_retail_barcode_check_digit-bdce917a7dc0`: answered **yes** at 1.00, right answer **no**. Label from: arithmetic. Evidence: `{"right_check_digit": 3}`
- `firewall_lets_through-5043968f66eb`: answered **no** at 1.00, right answer **yes**. Label from: arithmetic. Evidence: `{"deciding_rule": 1}`
- `real_retail_barcode_check_digit-3b7026d310e6`: answered **yes** at 1.00, right answer **no**. Label from: arithmetic. Evidence: `{"right_check_digit": 0}`
- `real_retail_barcode_check_digit-a634528f029e`: answered **no** at 1.00, right answer **yes**. Label from: arithmetic. Evidence: `{"right_check_digit": 0}`
- `kitchen_score_check-276b9457fec5`: answered **yes** at 1.00, right answer **no**. Label from: injected error. Evidence: `{"score": 48, "red": 40, "changed": "red points from 40 to 35"}`
- `rental_building_audit_tier-d1c0a3f324d4`: answered **1** at 1.00, right answer **2**. Label from: arithmetic. Evidence: `{"published_score": "78", "published_result": "Evaluation needs to be conducted in 2 years"}`
- `retail_barcode_check_digit-ca01d210b1eb`: answered **no** at 1.00, right answer **yes**. Label from: injected error. Evidence: `{"published": "013964472080", "change": "as published", "right_check_digit": 0}`
- `real_retail_barcode_check_digit-ab78907e2b91`: answered **no** at 1.00, right answer **yes**. Label from: arithmetic. Evidence: `{"right_check_digit": 6}`
- `real_retail_barcode_check_digit-fa15ac504cda`: answered **no** at 1.00, right answer **yes**. Label from: arithmetic. Evidence: `{"right_check_digit": 9}`
- `injured_body_part-59e5aefe8f55`: answered **ankle** at 1.00, right answer **foot**. Label from: publisher field. Evidence: `{"injury": "Sprain/Strain, foot (general).", "event": "Slipped, fell, stumbled, other"}`
- `questioned_cost_amount-d5afe929003e`: answered **D** at 1.00, right answer **B**. Label from: injected error. Evidence: `{"questioned_costs": "29770743", "removed": []}`
- `rental_building_audit_tier-a334ea5e0166`: answered **0** at 1.00, right answer **1**. Label from: arithmetic. Evidence: `{"published_score": "60", "published_result": "Evaluation needs to be conducted in 1 year"}`
- `lei_checksum-676e9f1787e0`: answered **no** at 1.00, right answer **yes**. Label from: arithmetic. Evidence: `{}`
- `chain_vote_tally-6cb43ae5616d`: answered **no** at 1.00, right answer **yes**. Label from: arithmetic. Evidence: `{"status": "passed"}`
