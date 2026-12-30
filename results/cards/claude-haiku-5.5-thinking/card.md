# Report card: claude-haiku-5.5 (thinking)

19783 test items, 495 task families. Accuracy **84.6%** (95% interval 84.1% to 85.1%). A call that failed counts as wrong (0).

| Measure | Value |
|---|---|
| Cost per 1,000 decisions | $0.192 |
| Response time, median / 95th percentile | 1334 / 3144 ms |
| Calibration error (0 is best) | 0.018 |
| Brier score (0 is best) | 0.224 |
| Share of decisions code can take at 5% error | 70.6% |

## Task families, weakest first

| Family | Needs | Accuracy | 95% interval | Acting at 5% error |
|---|---|---|---|---|
| petition_support | forecast | 7.5% | 2.6% to 19.9% | 2.5% of answers can be acted on at probability 0.98 or more |
| civil_case_duration | forecast | 30.0% | 18.1% to 45.4% | 2.5% of answers can be acted on at probability 0.65 or more |
| hospital_discharge_destination | forecast | 35.0% | 22.1% to 50.5% | 2.5% of answers can be acted on at probability 0.80 or more |
| learner_course_result | forecast | 35.0% | 22.1% to 50.5% | no threshold reaches it |
| ambulance_call_outcome | forecast | 40.0% | 26.3% to 55.4% | 5.0% of answers can be acted on at probability 0.85 or more |
| fuel_stock_out_length | forecast | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| issue_outcome | forecast | 40.0% | 26.3% to 55.4% | 7.5% of answers can be acted on at probability 0.80 or more |
| kitchen_reinspection_grade | forecast | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| mine_penalty_after_contest | forecast | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| order_line_later_credited | forecast | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| retailer_gone_in_three_years | forecast | 40.0% | 26.3% to 55.4% | 12.5% of answers can be acted on at probability 0.85 or more |
| commit_introduced_bug | forecast | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| curriculum_aim_year | classify | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| device_cleared_within_90_days | forecast | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| outbreak_over_two_weeks | forecast | 42.5% | 28.5% to 57.8% | 7.5% of answers can be acted on at probability 0.93 or more |
| denied_claim_overturned | forecast | 45.0% | 30.7% to 60.2% | 5.0% of answers can be acted on at probability 0.62 or more |
| proxy_vote_cast | forecast | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| flood_claim_paid | forecast | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| insurance_complaint_moved_insurer | forecast | 47.5% | 32.9% to 62.5% | 7.5% of answers can be acted on at probability 0.70 or more |
| nyc_housing_violation_class | classify | 47.5% | 32.9% to 62.5% | 10.0% of answers can be acted on at probability 0.82 or more |
| real_college_figure_corrected | verify | 47.5% | 32.9% to 62.5% | 2.5% of answers can be acted on at probability 0.85 or more |
| sentence_vs_guideline_range | forecast | 47.5% | 32.9% to 62.5% | 2.5% of answers can be acted on at probability 0.72 or more |
| support_request_closed | forecast | 47.5% | 32.9% to 62.5% | 10.0% of answers can be acted on at probability 0.75 or more |
| vacancy_cancelled | forecast | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| aircraft_defect_comes_back | forecast | 50.0% | 35.2% to 64.8% | 7.5% of answers can be acted on at probability 0.93 or more |
| care_grade_next_inspection | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| fix_belongs_on_stable | classify | 50.0% | 35.2% to 64.8% | 5.0% of answers can be acted on at probability 0.95 or more |
| generator_technology | classify | 50.0% | 35.2% to 64.8% | 25.0% of answers can be acted on at probability 0.68 or more |
| readmission_penalty_next_year | forecast | 50.0% | 35.2% to 64.8% | 5.0% of answers can be acted on at probability 0.85 or more |
| retention_period | classify | 50.0% | 35.2% to 64.8% | 7.5% of answers can be acted on at probability 0.60 or more |
| cleared_device_later_recalled | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| irish_planning_refused | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| la_inspection_result | forecast | 52.5% | 37.5% to 67.1% | 2.5% of answers can be acted on at probability 0.80 or more |
| pay_gap_report_late | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| pesticide_signal_word | classify | 52.5% | 37.5% to 67.1% | 7.5% of answers can be acted on at probability 0.82 or more |
| phone_number_type | classify | 52.5% | 37.5% to 67.1% | 10.0% of answers can be acted on at probability 0.96 or more |
| pull_request_merged | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| rule_on_schedule | forecast | 52.5% | 37.5% to 67.1% | 7.5% of answers can be acted on at probability 0.87 or more |
| study_evidence_tier | compute | 52.5% | 37.5% to 67.1% | 25.0% of answers can be acted on at probability 0.95 or more |
| access_request_outcome | forecast | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 0.75 or more |
| audit_finding_repeats | forecast | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 0.80 or more |
| civil_case_ending | forecast | 55.0% | 39.8% to 69.3% | 7.5% of answers can be acted on at probability 0.55 or more |
| dam_hazard_class | classify | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 0.75 or more |
| drug_recall_severity | classify | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| invoice_paid_late | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| mot_fails_next_year | forecast | 55.0% | 39.8% to 69.3% | 15.0% of answers can be acted on at probability 0.78 or more |
| orphan_designation_dropped | forecast | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 0.72 or more |
| sba_loan_charged_off | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| uk_product_risk_level | classify | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| water_limit_exceeded_again | forecast | 55.0% | 39.8% to 69.3% | 7.5% of answers can be acted on at probability 0.93 or more |
| house_sale_price_band | forecast | 57.5% | 42.2% to 71.5% | 20.0% of answers can be acted on at probability 0.65 or more |
| nyc_construction_violation_class | classify | 57.5% | 42.2% to 71.5% | 7.5% of answers can be acted on at probability 0.80 or more |
| sanctions_alias_match | match | 57.5% | 42.2% to 71.5% | 15.0% of answers can be acted on at probability 0.92 or more |
| spill_case_open_after_year | forecast | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| aviation_accident_event | classify | 60.0% | 44.6% to 73.7% | 17.5% of answers can be acted on at probability 0.72 or more |
| broadband_funding_outcome | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| card_merchant_category | classify | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| citation_reduced_on_appeal | forecast | 60.0% | 44.6% to 73.7% | 2.5% of answers can be acted on at probability 0.70 or more |
| complaint_leads_to_notice | forecast | 60.0% | 44.6% to 73.7% | 2.5% of answers can be acted on at probability 0.70 or more |
| copyright_renewed | forecast | 60.0% | 44.6% to 73.7% | 15.0% of answers can be acted on at probability 0.85 or more |
| opinion_role | classify | 60.0% | 44.6% to 73.7% | 7.5% of answers can be acted on at probability 0.93 or more |
| vendor_fix_shipped | forecast | 60.0% | 44.6% to 73.7% | 20.0% of answers can be acted on at probability 0.86 or more |
| employment_claim_type | classify | 62.5% | 47.0% to 75.8% | 25.0% of answers can be acted on at probability 0.90 or more |
| england_next_inspection_grade | forecast | 62.5% | 47.0% to 75.8% | 7.5% of answers can be acted on at probability 0.65 or more |
| eu_corrigendum_reading | verify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| issue_priority | classify | 62.5% | 47.0% to 75.8% | 2.5% of answers can be acted on at probability 0.50 or more |
| medicare_claim_improper | forecast | 62.5% | 47.0% to 75.8% | 7.5% of answers can be acted on at probability 0.80 or more |
| protein_structure_class | classify | 62.5% | 47.0% to 75.8% | 10.0% of answers can be acted on at probability 0.94 or more |
| qualification_subject_area | classify | 62.5% | 47.0% to 75.8% | 2.5% of answers can be acted on at probability 0.93 or more |
| real_filing_error_term | compute | 62.5% | 47.0% to 75.8% | 27.5% of answers can be acted on at probability 0.82 or more |
| renewable_project_decision | forecast | 62.5% | 47.0% to 75.8% | 10.0% of answers can be acted on at probability 0.82 or more |
| unhealthy_air_next_day | forecast | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| commit_later_reverted | forecast | 65.0% | 49.5% to 77.9% | 5.0% of answers can be acted on at probability 0.92 or more |
| company_sector_from_name | classify | 65.0% | 49.5% to 77.9% | 20.0% of answers can be acted on at probability 0.85 or more |
| crash_worst_injury | forecast | 65.0% | 49.5% to 77.9% | 2.5% of answers can be acted on at probability 0.96 or more |
| federal_purchase_category | classify | 65.0% | 49.5% to 77.9% | 32.5% of answers can be acted on at probability 0.88 or more |
| fund_holding_asset_class | classify | 65.0% | 49.5% to 77.9% | 62.5% of answers can be acted on at probability 0.80 or more |
| log_level | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| mine_accident_class | classify | 65.0% | 49.5% to 77.9% | 7.5% of answers can be acted on at probability 0.96 or more |
| paper_later_retracted | forecast | 65.0% | 49.5% to 77.9% | 5.0% of answers can be acted on at probability 0.93 or more |
| petition_accepted | classify | 65.0% | 49.5% to 77.9% | 17.5% of answers can be acted on at probability 0.92 or more |
| rule_significance | classify | 65.0% | 49.5% to 77.9% | 7.5% of answers can be acted on at probability 0.72 or more |
| vendor_severity_rating | classify | 65.0% | 49.5% to 77.9% | 7.5% of answers can be acted on at probability 0.70 or more |
| audit_finding_category | classify | 67.5% | 52.0% to 79.9% | 2.5% of answers can be acted on at probability 0.86 or more |
| brand_reported_again | forecast | 67.5% | 52.0% to 79.9% | 10.0% of answers can be acted on at probability 0.80 or more |
| citation_class | classify | 67.5% | 52.0% to 79.9% | 2.5% of answers can be acted on at probability 0.95 or more |
| civil_judgment_winner | forecast | 67.5% | 52.0% to 79.9% | 15.0% of answers can be acted on at probability 0.85 or more |
| country_income_group | classify | 67.5% | 52.0% to 79.9% | 62.5% of answers can be acted on at probability 0.75 or more |
| flaw_severity | classify | 67.5% | 52.0% to 79.9% | 15.0% of answers can be acted on at probability 0.82 or more |
| food_recall_severity | classify | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| fresh_item_runs_out_tomorrow | forecast | 67.5% | 52.0% to 79.9% | 2.5% of answers can be acted on at probability 0.95 or more |
| mine_injury_severity | forecast | 67.5% | 52.0% to 79.9% | 20.0% of answers can be acted on at probability 0.82 or more |
| mot_worst_defect | classify | 67.5% | 52.0% to 79.9% | 10.0% of answers can be acted on at probability 0.86 or more |
| outbreak_cause | forecast | 67.5% | 52.0% to 79.9% | 20.0% of answers can be acted on at probability 0.82 or more |
| paediatric_study_waived | forecast | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| planned_retirement_kept | forecast | 67.5% | 52.0% to 79.9% | 25.0% of answers can be acted on at probability 0.75 or more |
| real_corrected_wording | verify | 67.5% | 52.0% to 79.9% | 37.5% of answers can be acted on at probability 0.65 or more |
| referee_verdict | classify | 67.5% | 52.0% to 79.9% | 7.5% of answers can be acted on at probability 0.87 or more |
| rule_dropped | forecast | 67.5% | 52.0% to 79.9% | 20.0% of answers can be acted on at probability 0.87 or more |
| sale_still_on_next_month | forecast | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| spec_division | classify | 67.5% | 52.0% to 79.9% | 52.5% of answers can be acted on at probability 0.87 or more |
| caller_number_reported_again | forecast | 70.0% | 54.6% to 81.9% | 25.0% of answers can be acted on at probability 0.75 or more |
| diagnosis_severity_level | classify | 70.0% | 54.6% to 81.9% | 30.0% of answers can be acted on at probability 0.82 or more |
| factory_output_next_month | forecast | 70.0% | 54.6% to 81.9% | 30.0% of answers can be acted on at probability 0.75 or more |
| flaw_attack_automatable | classify | 70.0% | 54.6% to 81.9% | 15.0% of answers can be acted on at probability 0.80 or more |
| flaw_exploited_later | forecast | 70.0% | 54.6% to 81.9% | 17.5% of answers can be acted on at probability 0.93 or more |
| france_recall_category | classify | 70.0% | 54.6% to 81.9% | 32.5% of answers can be acted on at probability 0.85 or more |
| irish_planning_appeal | forecast | 70.0% | 54.6% to 81.9% | 5.0% of answers can be acted on at probability 0.68 or more |
| licence_category | classify | 70.0% | 54.6% to 81.9% | 35.0% of answers can be acted on at probability 0.87 or more |
| same_product_listing | match | 70.0% | 54.6% to 81.9% | 32.5% of answers can be acted on at probability 0.95 or more |
| school_admissions_decision | classify | 70.0% | 54.6% to 81.9% | 5.0% of answers can be acted on at probability 0.85 or more |
| xbrl_debit_or_credit | classify | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| aircraft_defect_system | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| audit_finding_part | classify | 72.5% | 57.2% to 83.9% | 40.0% of answers can be acted on at probability 0.90 or more |
| commit_change_type | classify | 72.5% | 57.2% to 83.9% | 10.0% of answers can be acted on at probability 0.96 or more |
| commit_that_caused_bug | match | 72.5% | 57.2% to 83.9% | 30.0% of answers can be acted on at probability 0.62 or more |
| complaint_program | classify | 72.5% | 57.2% to 83.9% | 2.5% of answers can be acted on at probability 0.95 or more |
| device_recall_severity | classify | 72.5% | 57.2% to 83.9% | 12.5% of answers can be acted on at probability 0.76 or more |
| device_risk_class | classify | 72.5% | 57.2% to 83.9% | 55.0% of answers can be acted on at probability 0.75 or more |
| faulty_file | match | 72.5% | 57.2% to 83.9% | 32.5% of answers can be acted on at probability 0.70 or more |
| federal_job_grade | classify | 72.5% | 57.2% to 83.9% | 5.0% of answers can be acted on at probability 0.70 or more |
| flight_arrives_late | forecast | 72.5% | 57.2% to 83.9% | 12.5% of answers can be acted on at probability 0.84 or more |
| money_fund_holding_category | classify | 72.5% | 57.2% to 83.9% | 5.0% of answers can be acted on at probability 0.95 or more |
| museum_object_class | classify | 72.5% | 57.2% to 83.9% | 2.5% of answers can be acted on at probability 0.95 or more |
| payment_account_code | match | 72.5% | 57.2% to 83.9% | 55.0% of answers can be acted on at probability 0.65 or more |
| preprint_subject | classify | 72.5% | 57.2% to 83.9% | 12.5% of answers can be acted on at probability 0.95 or more |
| principal_diagnosis_edit | classify | 72.5% | 57.2% to 83.9% | 50.0% of answers can be acted on at probability 0.82 or more |
| sf_permit_expires | forecast | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| truck_out_of_service | classify | 72.5% | 57.2% to 83.9% | 15.0% of answers can be acted on at probability 0.85 or more |
| violation_severity_class | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| which_version_is_fixed | verify | 72.5% | 57.2% to 83.9% | 12.5% of answers can be acted on at probability 0.90 or more |
| complaint_product | classify | 73.9% | 53.5% to 87.5% | 52.2% of answers can be acted on at probability 0.82 or more |
| audit_material_weakness | classify | 75.0% | 59.8% to 85.8% | 10.0% of answers can be acted on at probability 0.75 or more |
| cited_authority | match | 75.0% | 59.8% to 85.8% | 57.5% of answers can be acted on at probability 0.82 or more |
| citizen_request_type | classify | 75.0% | 59.8% to 85.8% | 12.5% of answers can be acted on at probability 0.97 or more |
| college_closes_within_three_years | forecast | 75.0% | 59.8% to 85.8% | 50.0% of answers can be acted on at probability 0.85 or more |
| correction_by_publisher | classify | 75.0% | 59.8% to 85.8% | 10.0% of answers can be acted on at probability 0.93 or more |
| course_funding_type | classify | 75.0% | 59.8% to 85.8% | 37.5% of answers can be acted on at probability 0.75 or more |
| device_incident_outcome | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| entity_other_name_match | match | 75.0% | 59.8% to 85.8% | 22.5% of answers can be acted on at probability 0.92 or more |
| essential_skill | match | 75.0% | 59.8% to 85.8% | 57.5% of answers can be acted on at probability 0.72 or more |
| fuel_runs_out_next_week | forecast | 75.0% | 59.8% to 85.8% | 15.0% of answers can be acted on at probability 0.90 or more |
| grant_activity_category | classify | 75.0% | 59.8% to 85.8% | 32.5% of answers can be acted on at probability 0.85 or more |
| injured_body_part | read | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| kitchen_next_inspection | forecast | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| log_line_source | match | 75.0% | 59.8% to 85.8% | 20.0% of answers can be acted on at probability 0.82 or more |
| pesticide_product_type | classify | 75.0% | 59.8% to 85.8% | 2.5% of answers can be acted on at probability 0.98 or more |
| us_school_closes_next_year | forecast | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| veterans_appeal_granted | forecast | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| access_request_institution | classify | 77.5% | 62.5% to 87.7% | 12.5% of answers can be acted on at probability 0.88 or more |
| apprenticeship_for_duties | match | 77.5% | 62.5% to 87.7% | 60.0% of answers can be acted on at probability 0.82 or more |
| chain_proposal_outcome | forecast | 77.5% | 62.5% to 87.7% | 5.0% of answers can be acted on at probability 0.90 or more |
| charity_purpose | classify | 77.5% | 62.5% to 87.7% | 65.0% of answers can be acted on at probability 0.72 or more |
| diagnosis_payment_category | classify | 77.5% | 62.5% to 87.7% | 5.0% of answers can be acted on at probability 0.97 or more |
| fed_document_type | classify | 77.5% | 62.5% to 87.7% | 25.0% of answers can be acted on at probability 0.93 or more |
| flaw_access_needed | classify | 77.5% | 62.5% to 87.7% | 67.5% of answers can be acted on at probability 0.82 or more |
| kitchen_closed_by_inspector | classify | 77.5% | 62.5% to 87.7% | 65.0% of answers can be acted on at probability 0.72 or more |
| kitchen_inspection_item | classify | 77.5% | 62.5% to 87.7% | 22.5% of answers can be acted on at probability 0.95 or more |
| merge_company_records | match | 77.5% | 62.5% to 87.7% | 2.5% of answers can be acted on at probability 0.99 or more |
| story_filed_under_topic | classify | 77.5% | 62.5% to 87.7% | 50.0% of answers can be acted on at probability 0.92 or more |
| study_type | classify | 77.5% | 62.5% to 87.7% | 22.5% of answers can be acted on at probability 0.96 or more |
| tariff_heading | match | 77.5% | 62.5% to 87.7% | 67.5% of answers can be acted on at probability 0.85 or more |
| exception_to_raise | classify | 80.0% | 65.2% to 89.5% | 20.0% of answers can be acted on at probability 0.96 or more |
| flaky_test_or_not | classify | 80.0% | 65.2% to 89.5% | 37.5% of answers can be acted on at probability 0.95 or more |
| flood_alert_escalates | forecast | 80.0% | 65.2% to 89.5% | 5.0% of answers can be acted on at probability 0.87 or more |
| insider_transaction_code | classify | 80.0% | 65.2% to 89.5% | 55.0% of answers can be acted on at probability 0.82 or more |
| job_training_level | classify | 80.0% | 65.2% to 89.5% | 52.5% of answers can be acted on at probability 0.60 or more |
| journal_entry_account | match | 80.0% | 65.2% to 89.5% | 45.0% of answers can be acted on at probability 0.80 or more |
| migration_before_or_after_deploy | classify | 80.0% | 65.2% to 89.5% | 20.0% of answers can be acted on at probability 0.92 or more |
| rail_accident_cause | classify | 80.0% | 65.2% to 89.5% | 52.5% of answers can be acted on at probability 0.85 or more |
| real_bug_still_in_code | verify | 80.0% | 65.2% to 89.5% | 52.5% of answers can be acted on at probability 0.82 or more |
| research_award_directorate | classify | 80.0% | 65.2% to 89.5% | 55.0% of answers can be acted on at probability 0.82 or more |
| residue_presumptive_violation | classify | 80.0% | 65.2% to 89.5% | 2.5% of answers can be acted on at probability 0.93 or more |
| tariff_ruling_chapter | classify | 80.0% | 65.2% to 89.5% | 20.0% of answers can be acted on at probability 0.95 or more |
| arrival_weather_turns_low | forecast | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| complaint_raises_standard | classify | 82.5% | 68.0% to 91.3% | 5.0% of answers can be acted on at probability 0.96 or more |
| curriculum_aim_builds_on | match | 82.5% | 68.0% to 91.3% | 75.0% of answers can be acted on at probability 0.55 or more |
| issue_type | classify | 82.5% | 68.0% to 91.3% | 52.5% of answers can be acted on at probability 0.85 or more |
| licences_fit_together | classify | 82.5% | 68.0% to 91.3% | 57.5% of answers can be acted on at probability 0.78 or more |
| network_equipment_type | classify | 82.5% | 68.0% to 91.3% | 82.5% of answers can be acted on at probability 0.60 or more |
| nih_institute | classify | 82.5% | 68.0% to 91.3% | 60.0% of answers can be acted on at probability 0.70 or more |
| nserc_evaluation_group | classify | 82.5% | 68.0% to 91.3% | 57.5% of answers can be acted on at probability 0.55 or more |
| occupation_for_job_description | match | 82.5% | 68.0% to 91.3% | 62.5% of answers can be acted on at probability 0.62 or more |
| pesticide_restricted_use | classify | 82.5% | 68.0% to 91.3% | 25.0% of answers can be acted on at probability 0.82 or more |
| private_issuer_industry | classify | 82.5% | 68.0% to 91.3% | 60.0% of answers can be acted on at probability 0.72 or more |
| support_case_type | classify | 82.5% | 68.0% to 91.3% | 7.5% of answers can be acted on at probability 0.95 or more |
| support_next_step | compute | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| support_same_question | match | 82.5% | 68.0% to 91.3% | 57.5% of answers can be acted on at probability 0.82 or more |
| trademark_disclaimer | classify | 82.5% | 68.0% to 91.3% | 47.5% of answers can be acted on at probability 0.65 or more |
| trademark_maintenance_window | compute | 82.5% | 68.0% to 91.3% | 82.5% of answers can be acted on at probability 0.90 or more |
| audit_finding_recommendation | match | 85.0% | 70.9% to 92.9% | 70.0% of answers can be acted on at probability 0.75 or more |
| bill_policy_area | classify | 85.0% | 70.9% to 92.9% | 45.0% of answers can be acted on at probability 0.86 or more |
| broadcast_complaint_upheld | forecast | 85.0% | 70.9% to 92.9% | 30.0% of answers can be acted on at probability 0.72 or more |
| calgary_discretionary_use | classify | 85.0% | 70.9% to 92.9% | 5.0% of answers can be acted on at probability 0.90 or more |
| device_recall_cause | classify | 85.0% | 70.9% to 92.9% | 5.0% of answers can be acted on at probability 0.95 or more |
| device_review_panel | classify | 85.0% | 70.9% to 92.9% | 77.5% of answers can be acted on at probability 0.70 or more |
| document_kind | classify | 85.0% | 70.9% to 92.9% | 67.5% of answers can be acted on at probability 0.72 or more |
| federal_job_series | classify | 85.0% | 70.9% to 92.9% | 75.0% of answers can be acted on at probability 0.60 or more |
| food_product_industry_code | classify | 85.0% | 70.9% to 92.9% | 72.5% of answers can be acted on at probability 0.62 or more |
| injury_event_code | classify | 85.0% | 70.9% to 92.9% | 60.0% of answers can be acted on at probability 0.70 or more |
| line_item_statement | classify | 85.0% | 70.9% to 92.9% | 60.0% of answers can be acted on at probability 0.88 or more |
| recall_refund_or_fix | forecast | 85.0% | 70.9% to 92.9% | 7.5% of answers can be acted on at probability 0.87 or more |
| retracted_paper_field | classify | 85.0% | 70.9% to 92.9% | 72.5% of answers can be acted on at probability 0.70 or more |
| ruling_subject | match | 85.0% | 70.9% to 92.9% | 82.5% of answers can be acted on at probability 0.65 or more |
| unsafe_product_risk | classify | 85.0% | 70.9% to 92.9% | 57.5% of answers can be acted on at probability 0.88 or more |
| work_injury_nature | classify | 85.0% | 70.9% to 92.9% | 65.0% of answers can be acted on at probability 0.65 or more |
| xbrl_tag_for_definition | match | 85.0% | 70.9% to 92.9% | 50.0% of answers can be acted on at probability 0.88 or more |
| audit_finding_fix | match | 87.5% | 73.9% to 94.5% | 75.0% of answers can be acted on at probability 0.85 or more |
| audit_finding_requirement | classify | 87.5% | 73.9% to 94.5% | 82.5% of answers can be acted on at probability 0.90 or more |
| bank_fails_within_two_years | forecast | 87.5% | 73.9% to 94.5% | 77.5% of answers can be acted on at probability 0.82 or more |
| bank_item_for_definition | match | 87.5% | 73.9% to 94.5% | 85.0% of answers can be acted on at probability 0.60 or more |
| bridge_falls_to_poor | forecast | 87.5% | 73.9% to 94.5% | 17.5% of answers can be acted on at probability 0.85 or more |
| chain_proposal_type | classify | 87.5% | 73.9% to 94.5% | 75.0% of answers can be acted on at probability 0.80 or more |
| device_type_for_clearance | match | 87.5% | 73.9% to 94.5% | 75.0% of answers can be acted on at probability 0.72 or more |
| disaster_damage_category | classify | 87.5% | 73.9% to 94.5% | 62.5% of answers can be acted on at probability 0.82 or more |
| drug_label_section | classify | 87.5% | 73.9% to 94.5% | 80.0% of answers can be acted on at probability 0.90 or more |
| issue_team | classify | 87.5% | 73.9% to 94.5% | 62.5% of answers can be acted on at probability 0.75 or more |
| mp_interest_category | classify | 87.5% | 73.9% to 94.5% | 55.0% of answers can be acted on at probability 0.75 or more |
| new_drug_application_type | classify | 87.5% | 73.9% to 94.5% | 75.0% of answers can be acted on at probability 0.62 or more |
| next_version_number | classify | 87.5% | 73.9% to 94.5% | 5.0% of answers can be acted on at probability 0.95 or more |
| pay_falls_below_minimum | compute | 87.5% | 73.9% to 94.5% | 85.0% of answers can be acted on at probability 0.72 or more |
| planned_generator_outcome | forecast | 87.5% | 73.9% to 94.5% | 62.5% of answers can be acted on at probability 0.55 or more |
| question_department | classify | 87.5% | 73.9% to 94.5% | 52.5% of answers can be acted on at probability 0.90 or more |
| small_business_award_agency | classify | 87.5% | 73.9% to 94.5% | 80.0% of answers can be acted on at probability 0.70 or more |
| standard_for_title | match | 87.5% | 73.9% to 94.5% | 82.5% of answers can be acted on at probability 0.85 or more |
| test_file_for_change | match | 87.5% | 73.9% to 94.5% | 67.5% of answers can be acted on at probability 0.70 or more |
| uk_tax_topic | classify | 87.5% | 73.9% to 94.5% | 2.5% of answers can be acted on at probability 0.98 or more |
| vehicle_complaint_component | classify | 87.5% | 73.9% to 94.5% | 72.5% of answers can be acted on at probability 0.80 or more |
| capital_or_operating | classify | 90.0% | 76.9% to 96.0% | 57.5% of answers can be acted on at probability 0.80 or more |
| denied_claim_treatment_type | classify | 90.0% | 76.9% to 96.0% | 75.0% of answers can be acted on at probability 0.85 or more |
| grocery_shelf_category | classify | 90.0% | 76.9% to 96.0% | 72.5% of answers can be acted on at probability 0.72 or more |
| industry_of_product | classify | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.80 or more |
| la_permit_type | classify | 90.0% | 76.9% to 96.0% | 87.5% of answers can be acted on at probability 0.60 or more |
| lei_checksum | compute | 90.0% | 76.9% to 96.0% | no threshold reaches it |
| licence_of_notice | match | 90.0% | 76.9% to 96.0% | 80.0% of answers can be acted on at probability 0.62 or more |
| mixture_skin_hazard | compute | 90.0% | 76.9% to 96.0% | 85.0% of answers can be acted on at probability 0.70 or more |
| product_recalled_from_buyers | forecast | 90.0% | 76.9% to 96.0% | 57.5% of answers can be acted on at probability 0.66 or more |
| support_request_moved | classify | 90.0% | 76.9% to 96.0% | no threshold reaches it |
| tariff_ruling_code | classify | 90.0% | 76.9% to 96.0% | 70.0% of answers can be acted on at probability 0.62 or more |
| work_injury_cause | classify | 90.0% | 76.9% to 96.0% | 65.0% of answers can be acted on at probability 0.70 or more |
| works_tender_trade | classify | 90.0% | 76.9% to 96.0% | 82.5% of answers can be acted on at probability 0.80 or more |
| advisory_is_duplicate | match | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.80 or more |
| audit_questioned_costs | read | 92.5% | 80.1% to 97.4% | 72.5% of answers can be acted on at probability 0.72 or more |
| canada_drug_schedule | classify | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.60 or more |
| contract_clause_heading | match | 92.5% | 80.1% to 97.4% | 80.0% of answers can be acted on at probability 0.80 or more |
| course_equivalent_at_other_college | match | 92.5% | 80.1% to 97.4% | 85.0% of answers can be acted on at probability 0.72 or more |
| detection_rule_technique | classify | 92.5% | 80.1% to 97.4% | 60.0% of answers can be acted on at probability 0.85 or more |
| doj_case_topic | classify | 92.5% | 80.1% to 97.4% | 92.5% of answers can be acted on at probability 0.68 or more |
| flaw_weakness_type | classify | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.35 or more |
| function_was_altered | verify | 92.5% | 80.1% to 97.4% | 50.0% of answers can be acted on at probability 0.86 or more |
| industry_code_match | match | 92.5% | 80.1% to 97.4% | 75.0% of answers can be acted on at probability 0.85 or more |
| industry_for_job_description | classify | 92.5% | 80.1% to 97.4% | 90.0% of answers can be acted on at probability 0.60 or more |
| issue_component | match | 92.5% | 80.1% to 97.4% | 90.0% of answers can be acted on at probability 0.50 or more |
| line_item_tag | match | 92.5% | 80.1% to 97.4% | 82.5% of answers can be acted on at probability 0.72 or more |
| main_mesh_heading | match | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.45 or more |
| organisation_name_match | match | 92.5% | 80.1% to 97.4% | 85.0% of answers can be acted on at probability 0.72 or more |
| patent_ipc_class | classify | 92.5% | 80.1% to 97.4% | 85.0% of answers can be acted on at probability 0.80 or more |
| proxy_proposal_sponsor | classify | 92.5% | 80.1% to 97.4% | 75.0% of answers can be acted on at probability 0.90 or more |
| questioned_cost_amount | read | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.85 or more |
| storm_event_type | classify | 92.5% | 80.1% to 97.4% | 87.5% of answers can be acted on at probability 0.60 or more |
| support_reply_match | match | 92.5% | 80.1% to 97.4% | 77.5% of answers can be acted on at probability 0.80 or more |
| trademark_class | classify | 92.5% | 80.1% to 97.4% | 75.0% of answers can be acted on at probability 0.95 or more |
| uk_occupation_code | match | 92.5% | 80.1% to 97.4% | 70.0% of answers can be acted on at probability 0.60 or more |
| vehicle_recall_component | classify | 92.5% | 80.1% to 97.4% | 85.0% of answers can be acted on at probability 0.55 or more |
| api_error_status | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| attack_technique_of_act | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.40 or more |
| bank_enforcement_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| breach_data_location | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.20 or more |
| breach_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.45 or more |
| command_does_what_is_asked | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| conclusion_agrees | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| contract_goods_works_services | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| crash_form_check | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.62 or more |
| customs_entry_missing_fact | read | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| dangerous_goods_segregation | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.62 or more |
| defense_for_technique | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| device_problem_code | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.50 or more |
| electronics_shelf | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.35 or more |
| engine_audit_decision | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.85 or more |
| fed_release_topic | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.50 or more |
| function_description | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.45 or more |
| immigration_petition_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.40 or more |
| percent_total_missing | read | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| program_code_for_description | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| real_cfr_amendment_error | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| real_p_value_too_small | compute | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.70 or more |
| real_typo_in_text | read | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.70 or more |
| retraction_reason | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.40 or more |
| rule_action_type | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| rule_code_title | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.05 or more |
| same_flaw_in_vendor_notice | match | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.40 or more |
| spec_cited_standard_listed | verify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.70 or more |
| support_request_queue | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.40 or more |
| unsafe_product_category | classify | 95.0% | 83.5% to 98.6% | 100.0% of answers can be acted on at probability 0.50 or more |
| alternate_airport_needed | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.90 or more |
| amendment_applied | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| command_for_task | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| diagnosis_age_conflict | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.70 or more |
| diagnosis_code_lookup | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.20 or more |
| discharge_within_limit | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| driver_hours_limit | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.74 or more |
| electricity_bill_amount | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.35 or more |
| fcm_net_capital_check | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| filing_which_figure_is_wrong | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.70 or more |
| import_code_industry | classify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.40 or more |
| inventory_entry_matches_flaw | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.72 or more |
| mine_penalty_amount | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.72 or more |
| news_code_for_definition | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.50 or more |
| patent_claim_parent | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.40 or more |
| patent_claim_reference | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| procedure_code_from_table | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.93 or more |
| pupil_mistake | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.90 or more |
| real_hospital_report_error | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.92 or more |
| real_net_contents_mismatch | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.70 or more |
| real_percent_error | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.82 or more |
| real_retail_barcode_check_digit | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.95 or more |
| real_spec_unit_mismatch | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| real_water_violation_value | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| record_disposal_due | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.80 or more |
| regulation_heading_match | match | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| split_purchase | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.85 or more |
| statement_in_news_story | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.72 or more |
| storm_casualties_reported | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| task_from_another_job | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.55 or more |
| translation_matches | verify | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.60 or more |
| type_a_program_count | compute | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.50 or more |
| vehicle_movement_before_crash | read | 97.5% | 87.1% to 99.6% | 100.0% of answers can be acted on at probability 0.50 or more |
| advisory_names_fixed_version | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.60 or more |
| aid_return_on_withdrawal | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.72 or more |
| air_quality_category | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.92 or more |
| allergen_statement_names | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.88 or more |
| api_operation_for_task | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.77 or more |
| appeal_deadline | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| appeal_reasoning_direction | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.60 or more |
| assessment_ratio_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| auction_bid_to_cover | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| aviation_probable_cause | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.60 or more |
| bank_balance_sheet_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| bank_highest_capital_ratio | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| bdc_loan_marked_below_90 | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| billing_code_description | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.60 or more |
| bridge_summary_checks | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |
| call_time_allowed | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.94 or more |
| capacity_use_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| carrier_maintenance_measure | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| case_citation_check | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |
| cattle_average_price_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| chain_vote_tally | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| change_inside_window | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| change_is_on_branch | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |
| cheapest_shop_for_quantity | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.45 or more |
| citation_statement_check | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| claim_presented_date | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| claim_vs_doj_release | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.88 or more |
| claim_vs_fed_document | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| claim_vs_fed_paper | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.72 or more |
| claim_vs_medicines_alert | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| claim_vs_prospectus | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.88 or more |
| claim_vs_regulation | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.86 or more |
| claim_vs_sec_complaint | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.72 or more |
| comp_weekly_benefit | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| contract_entry_matches_notice | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |
| contract_silent_change | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.72 or more |
| contract_term_date_or_unstated | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| control_behind_test | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.60 or more |
| control_chart_signal | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| cot_open_interest_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| cot_speculators_net_long | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| coursework_reaches_pass | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| cron_next_run | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| cvss_score_matches_vector | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| delivery_matches_order | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.60 or more |
| depreciation_deduction | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| diagnosis_codes_together | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| diff_matches_message | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.60 or more |
| disaster_federal_share | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| discharge_reportable_noncompliance | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| discount_window_record_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| drug_protection_in_force | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| duplicate_payment | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.68 or more |
| effect_size_from_scores | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |
| emissions_allowances_surrendered | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.96 or more |
| energy_report_adds_up | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.96 or more |
| enrolment_table_adds_up | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| exempt_return_form | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.60 or more |
| fails_to_deliver_value | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| federal_withholding | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| file_survives_commands | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.78 or more |
| filing_totals_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.60 or more |
| firewall_lets_through | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.92 or more |
| flight_times_wrong_entry | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.40 or more |
| flood_building_payment | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.96 or more |
| flood_building_rating_era | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| flood_claim_dates_conflict | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| form_d_amounts_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| fridge_energy_limit_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| fund_fee_table_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.86 or more |
| funding_request_adds_up | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| grain_contract_spec | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.72 or more |
| grain_lot_grade | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| greenhouse_reporting_first_exit | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.82 or more |
| guideline_range | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.96 or more |
| hazard_label_check | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |
| household_premium | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| import_duty_due | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| incident_report_on_time | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| income_tax_on_wages | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| indicator_for_definition | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.60 or more |
| installed_version_affected | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.96 or more |
| invoice_line_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| job_ad_answer_check | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.70 or more |
| job_notice_matches_order | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| kitchen_score_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.60 or more |
| largest_change_in_series | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.60 or more |
| listing_answers_question | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| loan_within_conforming_limit | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.96 or more |
| meeting_invite_check | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.50 or more |
| meeting_local_time | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |
| member_cost_share | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.92 or more |
| news_headline | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.82 or more |
| next_hop_for_address | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| nonprofit_return_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| notice_issuing_agency | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.88 or more |
| notice_open_to_whom | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.60 or more |
| nursing_hours_standard | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| occupation_for_duties | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.92 or more |
| organic_residue_limit | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| p_value_for_statistic | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |
| pack_total_active_ingredient | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |
| payment_application | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| payroll_tax_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.60 or more |
| pension_funding_status | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| pension_plan_accounts_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| per_diem_total | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| plan_benefit_statement | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.70 or more |
| plan_cost_lookup | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.92 or more |
| po_invoice_mismatch | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.50 or more |
| policy_wording_meaning | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.72 or more |
| political_ad_report_on_time | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.70 or more |
| premium_rebate_owed | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| prevailing_wage_level | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| program_output | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| promotion_pay_rate | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| prospectus_section | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |
| readmission_measures_counted | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.96 or more |
| real_ad_running_total | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| real_balance_sheet_mismatch | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| real_ballot_total_wrong | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.60 or more |
| real_barcode_error | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| real_benefit_payment_error | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| real_impossible_caller_id | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| real_low_risk_claim | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.86 or more |
| real_meeting_weekday | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.72 or more |
| real_nonprofit_return_error | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| real_pay_gap_contradiction | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.72 or more |
| real_qualification_credit_mismatch | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.92 or more |
| real_recall_device_identifier | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| real_specimen_coordinate_error | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| real_travel_claim_total | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| real_type_a_threshold | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| recall_covers_vehicle | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.96 or more |
| recall_reached_state | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| recall_record_answer | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.72 or more |
| recall_same_defect_two_countries | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.60 or more |
| recall_unit_check | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| recalled_lot_match | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.88 or more |
| release_that_has_the_change | read | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.80 or more |
| rental_building_audit_tier | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| retail_barcode_check_digit | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| return_request_decision | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.92 or more |
| roll_call_result | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| route_origin_validity | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| sba_guarantee_within_cap | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.95 or more |
| setting_passes_audit | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.72 or more |
| shipping_paper_matches_table | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| short_interest_percent_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| snap_benefit_amount | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| snap_budget_correct | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| spec_dual_units_check | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.72 or more |
| spreadsheet_formula_result | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.96 or more |
| sql_queries_agree | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.82 or more |
| sql_query_result | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| standard_drug_name_match | match | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.82 or more |
| system_past_support | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| team_that_must_review | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.72 or more |
| tests_catch_the_bug | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.97 or more |
| transfer_stay_payment | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| treasury_security_type | classify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |
| typed_record_check | verify | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.93 or more |
| union_election_tally | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.92 or more |
| version_installed | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.96 or more |
| was_price_allowed | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.90 or more |
| work_guarantee_owed | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.88 or more |
| workflow_starts | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.92 or more |
| yield_curve_inverted | compute | 100.0% | 91.2% to 100.0% | 100.0% of answers can be acted on at probability 0.85 or more |

## Wrong answers given with the most confidence

- `merge_company_records-a5f5cfaec45a`: answered **no** at 0.98, right answer **yes**. Label from: later record. Evidence: `{"record": "549300Z4MAZ5HQ216M11", "status": "DUPLICATE", "kept_record": "259400B0G3LJVFVZS942", "register_numbers": ["", "0000028131"]}`
- `questioned_cost_amount-d5afe929003e`: answered **D** at 0.98, right answer **B**. Label from: injected error. Evidence: `{"questioned_costs": "29770743", "removed": []}`
- `bank_fails_within_two_years-81734b96c1cf`: answered **no** at 0.97, right answer **yes**. Label from: later record. Evidence: `{"failed_on": "2000-01-14", "bank": "HARTFORD-CARLISLE SB"}`
- `xbrl_debit_or_credit-f8928b1c0670`: answered **credit** at 0.97, right answer **debit**. Label from: publisher field. Evidence: `{"tag": "IncreaseDecreaseInNotesPayableRelatedPartiesCurrent"}`
- `lei_checksum-674b18f26fc7`: answered **yes** at 0.97, right answer **no**. Label from: arithmetic. Evidence: `{"published": "7245007ZTB4ASUJ9T076"}`
- `xbrl_debit_or_credit-9809ea3f7714`: answered **debit** at 0.97, right answer **credit**. Label from: publisher field. Evidence: `{"tag": "PaymentsToAcquireOtherProductiveAssets"}`
- `audit_finding_requirement-4fe5702be4d5`: answered **allowable_costs** at 0.97, right answer **reporting**. Label from: publisher field. Evidence: `{"code": "L"}`
- `device_incident_outcome-90551d4f7423`: answered **Malfunction** at 0.97, right answer **Injury**. Label from: publisher field. Evidence: `{"event_type": "Injury", "patient_problems": "No Clinical Signs, Symptoms or Conditions|No Clinical Signs, Symptoms or Conditions"}`
- `arrival_weather_turns_low-9318e5e92652`: answered **yes** at 0.97, right answer **no**. Label from: later record. Evidence: `{"observation": "KCLE 062051Z 16019G31KT 3SM -RA BR SCT016 BKN035 OVC060 14/13 A2952 RMK AO2 PK WND 15032/2036 RAB1956 PRESFR SLP011 P0001 60005 T01440128 58063 $", "ceiling_feet": 3500, "visibility_miles": 3.0}`
- `care_grade_next_inspection-6df71fc774b4`: answered **same** at 0.97, right answer **higher**. Label from: later record. Evidence: `{"next_lowest": 4, "next_graded": "2022-10-07"}`
- `injured_body_part-59e5aefe8f55`: answered **ankle** at 0.97, right answer **foot**. Label from: publisher field. Evidence: `{"injury": "Sprain/Strain, foot (general).", "event": "Slipped, fell, stumbled, other"}`
- `unhealthy_air_next_day-1b64d14a2fe2`: answered **no** at 0.97, right answer **yes**. Label from: later record. Evidence: `{"next_day_index": 109}`
- `uk_tax_topic-d623af47a91e`: answered **iht** at 0.97, right answer **cgt**. Label from: publisher field. Evidence: `{"manual": "capital-gains-manual", "title": "CG36550 - 2006 IHT changes: IHT and CGT treatment from 22 March 2006:  settlements and death of person with actual or deemed interest in  possession"}`
- `card_merchant_category-c19b2c6219ff`: answered **lodging** at 0.97, right answer **travel**. Label from: publisher field. Evidence: `{"cat_descr": "Travel", "purchases_like_this": 1}`
- `pesticide_product_type-28a90575a068`: answered **insecticide** at 0.97, right answer **repellent**. Label from: publisher field. Evidence: `{"types": ["REPELLENT OR FEEDING DEPRESSANT"], "registration": "43917-1", "product": "SPIRA AIR-O-MAT"}`
