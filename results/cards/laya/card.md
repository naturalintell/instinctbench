# Report card: laya

19783 test items, 495 task families. Accuracy **43.4%** (95% interval 42.7% to 44.1%). A call that failed counts as wrong (1).

| Measure | Value |
|---|---|
| Cost per 1,000 decisions | not known |
| Response time, median / 95th percentile | - / - ms |
| Calibration error (0 is best) | 0.201 |
| Brier score (0 is best) | 0.735 |
| Share of decisions code can take at 5% error | 0.0% |

## Task families, weakest first

| Family | Needs | Accuracy | 95% interval | Acting at 5% error |
|---|---|---|---|---|
| federal_job_series | classify | 0.0% | 0.0% to 8.8% | no threshold reaches it |
| patent_ipc_class | classify | 0.0% | 0.0% to 8.8% | no threshold reaches it |
| phone_number_type | classify | 0.0% | 0.0% to 8.8% | no threshold reaches it |
| ambulance_call_outcome | forecast | 2.5% | 0.4% to 12.9% | no threshold reaches it |
| comp_weekly_benefit | compute | 2.5% | 0.4% to 12.9% | no threshold reaches it |
| hospital_discharge_destination | forecast | 2.5% | 0.4% to 12.9% | no threshold reaches it |
| preprint_subject | classify | 2.5% | 0.4% to 12.9% | no threshold reaches it |
| treasury_security_type | classify | 2.5% | 0.4% to 12.9% | no threshold reaches it |
| access_request_institution | classify | 5.0% | 1.4% to 16.5% | no threshold reaches it |
| access_request_outcome | forecast | 5.0% | 1.4% to 16.5% | no threshold reaches it |
| flood_building_payment | compute | 5.0% | 1.4% to 16.5% | no threshold reaches it |
| france_recall_category | classify | 5.0% | 1.4% to 16.5% | no threshold reaches it |
| generator_technology | classify | 5.0% | 1.4% to 16.5% | no threshold reaches it |
| task_from_another_job | verify | 5.0% | 1.4% to 16.5% | no threshold reaches it |
| country_income_group | classify | 7.5% | 2.6% to 19.9% | no threshold reaches it |
| flaw_weakness_type | classify | 7.5% | 2.6% to 19.9% | no threshold reaches it |
| flood_claim_dates_conflict | compute | 7.5% | 2.6% to 19.9% | no threshold reaches it |
| outbreak_cause | forecast | 7.5% | 2.6% to 19.9% | no threshold reaches it |
| protein_structure_class | classify | 7.5% | 2.6% to 19.9% | no threshold reaches it |
| real_filing_error_term | compute | 7.5% | 2.6% to 19.9% | no threshold reaches it |
| card_merchant_category | classify | 10.0% | 4.0% to 23.1% | no threshold reaches it |
| cited_authority | match | 10.0% | 4.0% to 23.1% | no threshold reaches it |
| civil_case_ending | forecast | 10.0% | 4.0% to 23.1% | no threshold reaches it |
| curriculum_aim_year | classify | 10.0% | 4.0% to 23.1% | no threshold reaches it |
| depreciation_deduction | compute | 10.0% | 4.0% to 23.1% | no threshold reaches it |
| pesticide_product_type | classify | 10.0% | 4.0% to 23.1% | no threshold reaches it |
| rail_accident_cause | classify | 10.0% | 4.0% to 23.1% | no threshold reaches it |
| aircraft_defect_system | classify | 12.5% | 5.5% to 26.1% | no threshold reaches it |
| carrier_maintenance_measure | compute | 12.5% | 5.5% to 26.1% | no threshold reaches it |
| citizen_request_type | classify | 12.5% | 5.5% to 26.1% | no threshold reaches it |
| contract_term_date_or_unstated | read | 12.5% | 5.5% to 26.1% | no threshold reaches it |
| electricity_bill_amount | compute | 12.5% | 5.5% to 26.1% | no threshold reaches it |
| greenhouse_reporting_first_exit | compute | 12.5% | 5.5% to 26.1% | no threshold reaches it |
| job_notice_matches_order | verify | 12.5% | 5.5% to 26.1% | no threshold reaches it |
| kitchen_inspection_item | classify | 12.5% | 5.5% to 26.1% | no threshold reaches it |
| program_output | compute | 12.5% | 5.5% to 26.1% | no threshold reaches it |
| real_benefit_payment_error | compute | 12.5% | 5.5% to 26.1% | no threshold reaches it |
| real_hospital_report_error | verify | 12.5% | 5.5% to 26.1% | 2.5% of answers can be acted on at probability 0.51 or more |
| rule_code_title | classify | 12.5% | 5.5% to 26.1% | no threshold reaches it |
| sql_query_result | compute | 12.5% | 5.5% to 26.1% | no threshold reaches it |
| civil_case_duration | forecast | 15.0% | 7.1% to 29.1% | no threshold reaches it |
| drug_protection_in_force | compute | 15.0% | 7.1% to 29.1% | 5.0% of answers can be acted on at probability 0.54 or more |
| spreadsheet_formula_result | compute | 15.0% | 7.1% to 29.1% | no threshold reaches it |
| trademark_class | classify | 15.0% | 7.1% to 29.1% | no threshold reaches it |
| canada_drug_schedule | classify | 17.5% | 8.7% to 32.0% | 2.5% of answers can be acted on at probability 0.79 or more |
| cron_next_run | compute | 17.5% | 8.7% to 32.0% | no threshold reaches it |
| delivery_matches_order | verify | 17.5% | 8.7% to 32.0% | no threshold reaches it |
| federal_purchase_category | classify | 17.5% | 8.7% to 32.0% | no threshold reaches it |
| grocery_shelf_category | classify | 17.5% | 8.7% to 32.0% | no threshold reaches it |
| injury_event_code | classify | 17.5% | 8.7% to 32.0% | no threshold reaches it |
| money_fund_holding_category | classify | 17.5% | 8.7% to 32.0% | no threshold reaches it |
| p_value_for_statistic | compute | 17.5% | 8.7% to 32.0% | 2.5% of answers can be acted on at probability 0.53 or more |
| readmission_measures_counted | compute | 17.5% | 8.7% to 32.0% | no threshold reaches it |
| work_guarantee_owed | compute | 17.5% | 8.7% to 32.0% | no threshold reaches it |
| air_quality_category | compute | 20.0% | 10.5% to 34.8% | 2.5% of answers can be acted on at probability 0.45 or more |
| course_funding_type | classify | 20.0% | 10.5% to 34.8% | 2.5% of answers can be acted on at probability 0.94 or more |
| customs_entry_missing_fact | read | 20.0% | 10.5% to 34.8% | no threshold reaches it |
| disaster_federal_share | compute | 20.0% | 10.5% to 34.8% | no threshold reaches it |
| driver_hours_limit | compute | 20.0% | 10.5% to 34.8% | no threshold reaches it |
| guideline_range | compute | 20.0% | 10.5% to 34.8% | no threshold reaches it |
| house_sale_price_band | forecast | 20.0% | 10.5% to 34.8% | no threshold reaches it |
| import_duty_due | compute | 20.0% | 10.5% to 34.8% | no threshold reaches it |
| network_equipment_type | classify | 20.0% | 10.5% to 34.8% | no threshold reaches it |
| next_version_number | classify | 20.0% | 10.5% to 34.8% | no threshold reaches it |
| nursing_hours_standard | compute | 20.0% | 10.5% to 34.8% | no threshold reaches it |
| pay_falls_below_minimum | compute | 20.0% | 10.5% to 34.8% | no threshold reaches it |
| payment_application | compute | 20.0% | 10.5% to 34.8% | 2.5% of answers can be acted on at probability 0.51 or more |
| pension_funding_status | compute | 20.0% | 10.5% to 34.8% | no threshold reaches it |
| per_diem_total | compute | 20.0% | 10.5% to 34.8% | no threshold reaches it |
| promotion_pay_rate | compute | 20.0% | 10.5% to 34.8% | no threshold reaches it |
| qualification_subject_area | classify | 20.0% | 10.5% to 34.8% | no threshold reaches it |
| release_that_has_the_change | read | 20.0% | 10.5% to 34.8% | no threshold reaches it |
| rule_on_schedule | forecast | 20.0% | 10.5% to 34.8% | 2.5% of answers can be acted on at probability 0.55 or more |
| study_evidence_tier | compute | 20.0% | 10.5% to 34.8% | 5.0% of answers can be acted on at probability 0.60 or more |
| tariff_ruling_chapter | classify | 20.0% | 10.5% to 34.8% | no threshold reaches it |
| trademark_maintenance_window | compute | 20.0% | 10.5% to 34.8% | 2.5% of answers can be acted on at probability 0.97 or more |
| type_a_program_count | compute | 20.0% | 10.5% to 34.8% | no threshold reaches it |
| company_sector_from_name | classify | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| federal_job_grade | classify | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| food_product_industry_code | classify | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| household_premium | compute | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| job_training_level | classify | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| kitchen_closed_by_inspector | classify | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| meeting_local_time | compute | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| mine_penalty_amount | compute | 22.5% | 12.3% to 37.5% | 2.5% of answers can be acted on at probability 0.37 or more |
| pesticide_signal_word | classify | 22.5% | 12.3% to 37.5% | 2.5% of answers can be acted on at probability 0.75 or more |
| po_invoice_mismatch | verify | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| pupil_mistake | compute | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| renewable_project_decision | forecast | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| retention_period | classify | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| standard_for_title | match | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| support_next_step | compute | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| system_past_support | compute | 22.5% | 12.3% to 37.5% | no threshold reaches it |
| aid_return_on_withdrawal | compute | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| aviation_accident_event | classify | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| college_closes_within_three_years | forecast | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| flight_times_wrong_entry | verify | 25.0% | 14.2% to 40.2% | 5.0% of answers can be acted on at probability 0.45 or more |
| fuel_stock_out_length | forecast | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| grain_contract_spec | verify | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| income_tax_on_wages | compute | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| issue_team | classify | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| largest_change_in_series | compute | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| line_item_statement | classify | 25.0% | 14.2% to 40.2% | 7.5% of answers can be acted on at probability 0.66 or more |
| mot_worst_defect | classify | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| plan_cost_lookup | read | 25.0% | 14.2% to 40.2% | 2.5% of answers can be acted on at probability 0.43 or more |
| prevailing_wage_level | compute | 25.0% | 14.2% to 40.2% | 2.5% of answers can be acted on at probability 0.79 or more |
| real_qualification_credit_mismatch | compute | 25.0% | 14.2% to 40.2% | 5.0% of answers can be acted on at probability 0.95 or more |
| sf_permit_expires | forecast | 25.0% | 14.2% to 40.2% | 2.5% of answers can be acted on at probability 0.91 or more |
| yield_curve_inverted | compute | 25.0% | 14.2% to 40.2% | no threshold reaches it |
| appeal_deadline | compute | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| broadband_funding_outcome | forecast | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| cheapest_shop_for_quantity | compute | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| device_review_panel | classify | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| discharge_within_limit | read | 27.5% | 16.1% to 42.8% | 7.5% of answers can be acted on at probability 0.63 or more |
| filing_totals_check | compute | 27.5% | 16.1% to 42.8% | 2.5% of answers can be acted on at probability 0.89 or more |
| fund_holding_asset_class | classify | 27.5% | 16.1% to 42.8% | 5.0% of answers can be acted on at probability 0.99 or more |
| licences_fit_together | classify | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| opinion_role | classify | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| petition_support | forecast | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| procedure_code_from_table | read | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| rental_building_audit_tier | compute | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| research_award_directorate | classify | 27.5% | 16.1% to 42.8% | 2.5% of answers can be acted on at probability 0.93 or more |
| return_request_decision | compute | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| spec_division | classify | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| support_case_type | classify | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| support_request_closed | forecast | 27.5% | 16.1% to 42.8% | 2.5% of answers can be acted on at probability 0.57 or more |
| uk_product_risk_level | classify | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| uk_tax_topic | classify | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| work_injury_cause | classify | 27.5% | 16.1% to 42.8% | no threshold reaches it |
| auction_bid_to_cover | compute | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| brand_reported_again | forecast | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| control_chart_signal | compute | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| crash_worst_injury | forecast | 30.0% | 18.1% to 45.4% | 2.5% of answers can be acted on at probability 0.77 or more |
| dangerous_goods_segregation | verify | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| diagnosis_severity_level | classify | 30.0% | 18.1% to 45.4% | 2.5% of answers can be acted on at probability 0.97 or more |
| exception_to_raise | classify | 30.0% | 18.1% to 45.4% | 2.5% of answers can be acted on at probability 0.61 or more |
| next_hop_for_address | compute | 30.0% | 18.1% to 45.4% | 2.5% of answers can be acted on at probability 0.66 or more |
| nih_institute | classify | 30.0% | 18.1% to 45.4% | 2.5% of answers can be acted on at probability 1.00 or more |
| patent_claim_parent | match | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| principal_diagnosis_edit | classify | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| rule_significance | classify | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| sentence_vs_guideline_range | forecast | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| snap_benefit_amount | compute | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| tariff_heading | match | 30.0% | 18.1% to 45.4% | 15.0% of answers can be acted on at probability 0.56 or more |
| tariff_ruling_code | classify | 30.0% | 18.1% to 45.4% | no threshold reaches it |
| bank_highest_capital_ratio | compute | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| bridge_summary_checks | compute | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| chain_vote_tally | compute | 32.5% | 20.1% to 48.0% | 10.0% of answers can be acted on at probability 0.89 or more |
| dam_hazard_class | classify | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| document_kind | classify | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| effect_size_from_scores | compute | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| england_next_inspection_grade | forecast | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| flaw_severity | classify | 32.5% | 20.1% to 48.0% | 5.0% of answers can be acted on at probability 0.89 or more |
| industry_of_product | classify | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| meeting_invite_check | verify | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| mine_accident_class | classify | 32.5% | 20.1% to 48.0% | 12.5% of answers can be acted on at probability 1.00 or more |
| mine_injury_severity | forecast | 32.5% | 20.1% to 48.0% | 2.5% of answers can be acted on at probability 0.92 or more |
| mine_penalty_after_contest | forecast | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| pack_total_active_ingredient | compute | 32.5% | 20.1% to 48.0% | 12.5% of answers can be acted on at probability 0.63 or more |
| planned_retirement_kept | forecast | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| proxy_proposal_sponsor | classify | 32.5% | 20.1% to 48.0% | 2.5% of answers can be acted on at probability 0.81 or more |
| real_specimen_coordinate_error | verify | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| tests_catch_the_bug | compute | 32.5% | 20.1% to 48.0% | no threshold reaches it |
| transfer_stay_payment | compute | 32.5% | 20.1% to 48.0% | 2.5% of answers can be acted on at probability 0.47 or more |
| version_installed | compute | 32.5% | 20.1% to 48.0% | 5.0% of answers can be acted on at probability 0.75 or more |
| citation_reduced_on_appeal | forecast | 35.0% | 22.1% to 50.5% | 2.5% of answers can be acted on at probability 0.68 or more |
| diagnosis_codes_together | read | 35.0% | 22.1% to 50.5% | no threshold reaches it |
| employment_claim_type | classify | 35.0% | 22.1% to 50.5% | 12.5% of answers can be acted on at probability 0.61 or more |
| federal_withholding | compute | 35.0% | 22.1% to 50.5% | 2.5% of answers can be acted on at probability 0.43 or more |
| nyc_construction_violation_class | classify | 35.0% | 22.1% to 50.5% | 2.5% of answers can be acted on at probability 0.81 or more |
| percent_total_missing | read | 35.0% | 22.1% to 50.5% | 5.0% of answers can be acted on at probability 0.78 or more |
| planned_generator_outcome | forecast | 35.0% | 22.1% to 50.5% | no threshold reaches it |
| setting_passes_audit | verify | 35.0% | 22.1% to 50.5% | no threshold reaches it |
| advisory_names_fixed_version | read | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| citation_class | classify | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| commit_that_caused_bug | match | 37.5% | 24.2% to 53.0% | 7.5% of answers can be acted on at probability 0.89 or more |
| correction_by_publisher | classify | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| faulty_file | match | 37.5% | 24.2% to 53.0% | 2.5% of answers can be acted on at probability 1.00 or more |
| issue_outcome | forecast | 37.5% | 24.2% to 53.0% | 2.5% of answers can be acted on at probability 0.63 or more |
| kitchen_next_inspection | forecast | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| log_level | classify | 37.5% | 24.2% to 53.0% | 2.5% of answers can be acted on at probability 0.89 or more |
| mixture_skin_hazard | compute | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| organic_residue_limit | compute | 37.5% | 24.2% to 53.0% | no threshold reaches it |
| payment_account_code | match | 37.5% | 24.2% to 53.0% | 12.5% of answers can be acted on at probability 0.73 or more |
| small_business_award_agency | classify | 37.5% | 24.2% to 53.0% | 2.5% of answers can be acted on at probability 0.93 or more |
| amendment_applied | verify | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| caller_number_reported_again | forecast | 40.0% | 26.3% to 55.4% | 2.5% of answers can be acted on at probability 0.86 or more |
| commit_introduced_bug | forecast | 40.0% | 26.3% to 55.4% | 2.5% of answers can be acted on at probability 0.93 or more |
| denied_claim_overturned | forecast | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| device_type_for_clearance | match | 40.0% | 26.3% to 55.4% | 15.0% of answers can be acted on at probability 0.84 or more |
| discharge_reportable_noncompliance | compute | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| engine_audit_decision | compute | 40.0% | 26.3% to 55.4% | 2.5% of answers can be acted on at probability 0.41 or more |
| fed_document_type | classify | 40.0% | 26.3% to 55.4% | 5.0% of answers can be acted on at probability 0.81 or more |
| import_code_industry | classify | 40.0% | 26.3% to 55.4% | 2.5% of answers can be acted on at probability 0.76 or more |
| insurance_complaint_moved_insurer | forecast | 40.0% | 26.3% to 55.4% | 2.5% of answers can be acted on at probability 0.89 or more |
| lei_checksum | compute | 40.0% | 26.3% to 55.4% | 2.5% of answers can be acted on at probability 0.91 or more |
| new_drug_application_type | classify | 40.0% | 26.3% to 55.4% | 5.0% of answers can be acted on at probability 0.57 or more |
| outbreak_over_two_weeks | forecast | 40.0% | 26.3% to 55.4% | 5.0% of answers can be acted on at probability 0.94 or more |
| real_corrected_wording | verify | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| retraction_reason | classify | 40.0% | 26.3% to 55.4% | 17.5% of answers can be acted on at probability 0.91 or more |
| route_origin_validity | compute | 40.0% | 26.3% to 55.4% | no threshold reaches it |
| bill_policy_area | classify | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| claim_vs_regulation | verify | 42.5% | 28.5% to 57.8% | 2.5% of answers can be acted on at probability 0.91 or more |
| coursework_reaches_pass | compute | 42.5% | 28.5% to 57.8% | 2.5% of answers can be acted on at probability 0.60 or more |
| crash_form_check | verify | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| discount_window_record_check | compute | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| flaw_exploited_later | forecast | 42.5% | 28.5% to 57.8% | 2.5% of answers can be acted on at probability 0.88 or more |
| flood_claim_paid | forecast | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| fresh_item_runs_out_tomorrow | forecast | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| funding_request_adds_up | verify | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| injured_body_part | read | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| invoice_line_check | compute | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| learner_course_result | forecast | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| member_cost_share | compute | 42.5% | 28.5% to 57.8% | 2.5% of answers can be acted on at probability 0.77 or more |
| museum_object_class | classify | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| news_code_for_definition | match | 42.5% | 28.5% to 57.8% | 15.0% of answers can be acted on at probability 0.95 or more |
| notice_open_to_whom | read | 42.5% | 28.5% to 57.8% | 25.0% of answers can be acted on at probability 0.46 or more |
| premium_rebate_owed | compute | 42.5% | 28.5% to 57.8% | 2.5% of answers can be acted on at probability 0.54 or more |
| readmission_penalty_next_year | forecast | 42.5% | 28.5% to 57.8% | 5.0% of answers can be acted on at probability 0.65 or more |
| real_cfr_amendment_error | verify | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| record_disposal_due | compute | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| retail_barcode_check_digit | compute | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| support_reply_match | match | 42.5% | 28.5% to 57.8% | 2.5% of answers can be acted on at probability 0.59 or more |
| team_that_must_review | compute | 42.5% | 28.5% to 57.8% | 2.5% of answers can be acted on at probability 0.67 or more |
| typed_record_check | verify | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| water_limit_exceeded_again | forecast | 42.5% | 28.5% to 57.8% | no threshold reaches it |
| xbrl_tag_for_definition | match | 42.5% | 28.5% to 57.8% | 27.5% of answers can be acted on at probability 0.88 or more |
| advisory_is_duplicate | match | 45.0% | 30.7% to 60.2% | 2.5% of answers can be acted on at probability 0.93 or more |
| audit_material_weakness | classify | 45.0% | 30.7% to 60.2% | 2.5% of answers can be acted on at probability 0.85 or more |
| breach_data_location | classify | 45.0% | 30.7% to 60.2% | 22.5% of answers can be acted on at probability 1.00 or more |
| cattle_average_price_check | compute | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| cleared_device_later_recalled | forecast | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| energy_report_adds_up | compute | 45.0% | 30.7% to 60.2% | 5.0% of answers can be acted on at probability 0.87 or more |
| enrolment_table_adds_up | verify | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| file_survives_commands | compute | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| filing_which_figure_is_wrong | compute | 45.0% | 30.7% to 60.2% | 10.0% of answers can be acted on at probability 0.55 or more |
| flaky_test_or_not | classify | 45.0% | 30.7% to 60.2% | 5.0% of answers can be acted on at probability 0.73 or more |
| flight_arrives_late | forecast | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| fridge_energy_limit_check | compute | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| fund_fee_table_check | compute | 45.0% | 30.7% to 60.2% | 2.5% of answers can be acted on at probability 0.80 or more |
| industry_for_job_description | classify | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| insider_transaction_code | classify | 45.0% | 30.7% to 60.2% | 17.5% of answers can be acted on at probability 0.93 or more |
| licence_category | classify | 45.0% | 30.7% to 60.2% | 22.5% of answers can be acted on at probability 0.63 or more |
| nonprofit_return_check | compute | 45.0% | 30.7% to 60.2% | 2.5% of answers can be acted on at probability 0.90 or more |
| nserc_evaluation_group | classify | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| product_recalled_from_buyers | forecast | 45.0% | 30.7% to 60.2% | 7.5% of answers can be acted on at probability 0.92 or more |
| question_department | classify | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| real_net_contents_mismatch | compute | 45.0% | 30.7% to 60.2% | 2.5% of answers can be acted on at probability 0.94 or more |
| real_p_value_too_small | compute | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| shipping_paper_matches_table | verify | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| short_interest_percent_check | compute | 45.0% | 30.7% to 60.2% | 2.5% of answers can be acted on at probability 0.83 or more |
| spill_case_open_after_year | forecast | 45.0% | 30.7% to 60.2% | 5.0% of answers can be acted on at probability 0.79 or more |
| support_request_queue | classify | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| trademark_disclaimer | classify | 45.0% | 30.7% to 60.2% | 10.0% of answers can be acted on at probability 0.76 or more |
| vendor_fix_shipped | forecast | 45.0% | 30.7% to 60.2% | no threshold reaches it |
| vendor_severity_rating | classify | 45.0% | 30.7% to 60.2% | 5.0% of answers can be acted on at probability 0.64 or more |
| care_grade_next_inspection | forecast | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| claim_presented_date | read | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| claim_vs_fed_paper | verify | 47.5% | 32.9% to 62.5% | 2.5% of answers can be acted on at probability 0.95 or more |
| complaint_program | classify | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| cot_open_interest_check | compute | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| cot_speculators_net_long | read | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| course_equivalent_at_other_college | match | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| fix_belongs_on_stable | classify | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| flaw_attack_automatable | classify | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| kitchen_reinspection_grade | forecast | 47.5% | 32.9% to 62.5% | 5.0% of answers can be acted on at probability 0.75 or more |
| la_permit_type | classify | 47.5% | 32.9% to 62.5% | 7.5% of answers can be acted on at probability 0.97 or more |
| proxy_vote_cast | forecast | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| pull_request_merged | forecast | 47.5% | 32.9% to 62.5% | 7.5% of answers can be acted on at probability 0.88 or more |
| real_barcode_error | compute | 47.5% | 32.9% to 62.5% | 7.5% of answers can be acted on at probability 0.68 or more |
| real_nonprofit_return_error | compute | 47.5% | 32.9% to 62.5% | 2.5% of answers can be acted on at probability 0.85 or more |
| real_percent_error | compute | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| real_typo_in_text | read | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| retailer_gone_in_three_years | forecast | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| school_admissions_decision | classify | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| snap_budget_correct | verify | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| spec_dual_units_check | compute | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| xbrl_debit_or_credit | classify | 47.5% | 32.9% to 62.5% | no threshold reaches it |
| aircraft_defect_comes_back | forecast | 50.0% | 35.2% to 64.8% | 7.5% of answers can be acted on at probability 0.89 or more |
| allergen_statement_names | classify | 50.0% | 35.2% to 64.8% | 12.5% of answers can be acted on at probability 0.86 or more |
| assessment_ratio_check | compute | 50.0% | 35.2% to 64.8% | 17.5% of answers can be acted on at probability 0.72 or more |
| bdc_loan_marked_below_90 | compute | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| call_time_allowed | compute | 50.0% | 35.2% to 64.8% | 2.5% of answers can be acted on at probability 0.94 or more |
| chain_proposal_type | classify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| civil_judgment_winner | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| claim_vs_prospectus | verify | 50.0% | 35.2% to 64.8% | 10.0% of answers can be acted on at probability 0.95 or more |
| conclusion_agrees | verify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| cvss_score_matches_vector | compute | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| device_cleared_within_90_days | forecast | 50.0% | 35.2% to 64.8% | 12.5% of answers can be acted on at probability 0.79 or more |
| fcm_net_capital_check | compute | 50.0% | 35.2% to 64.8% | 2.5% of answers can be acted on at probability 0.86 or more |
| fuel_runs_out_next_week | forecast | 50.0% | 35.2% to 64.8% | 2.5% of answers can be acted on at probability 0.92 or more |
| grain_lot_grade | compute | 50.0% | 35.2% to 64.8% | 10.0% of answers can be acted on at probability 0.50 or more |
| installed_version_affected | compute | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| la_inspection_result | forecast | 50.0% | 35.2% to 64.8% | 7.5% of answers can be acted on at probability 0.76 or more |
| medicare_claim_improper | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| pay_gap_report_late | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| pension_plan_accounts_check | compute | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| private_issuer_industry | classify | 50.0% | 35.2% to 64.8% | 15.0% of answers can be acted on at probability 0.98 or more |
| real_ad_running_total | verify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| real_spec_unit_mismatch | compute | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| recall_record_answer | read | 50.0% | 35.2% to 64.8% | 20.0% of answers can be acted on at probability 0.72 or more |
| recall_same_defect_two_countries | match | 50.0% | 35.2% to 64.8% | 2.5% of answers can be acted on at probability 0.99 or more |
| ruling_subject | match | 50.0% | 35.2% to 64.8% | 12.5% of answers can be acted on at probability 0.84 or more |
| sale_still_on_next_month | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| sba_loan_charged_off | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| support_request_moved | classify | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| support_same_question | match | 50.0% | 35.2% to 64.8% | 5.0% of answers can be acted on at probability 0.52 or more |
| truck_out_of_service | classify | 50.0% | 35.2% to 64.8% | 25.0% of answers can be acted on at probability 0.74 or more |
| union_election_tally | compute | 50.0% | 35.2% to 64.8% | 17.5% of answers can be acted on at probability 0.72 or more |
| veterans_appeal_granted | forecast | 50.0% | 35.2% to 64.8% | no threshold reaches it |
| audit_questioned_costs | read | 52.5% | 37.5% to 67.1% | 12.5% of answers can be acted on at probability 0.82 or more |
| bank_balance_sheet_check | compute | 52.5% | 37.5% to 67.1% | 5.0% of answers can be acted on at probability 0.89 or more |
| case_citation_check | verify | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| chain_proposal_outcome | forecast | 52.5% | 37.5% to 67.1% | 7.5% of answers can be acted on at probability 0.87 or more |
| change_inside_window | compute | 52.5% | 37.5% to 67.1% | 2.5% of answers can be acted on at probability 0.96 or more |
| claim_vs_medicines_alert | verify | 52.5% | 37.5% to 67.1% | 7.5% of answers can be acted on at probability 0.89 or more |
| claim_vs_sec_complaint | verify | 52.5% | 37.5% to 67.1% | 5.0% of answers can be acted on at probability 0.87 or more |
| complaint_raises_standard | classify | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| curriculum_aim_builds_on | match | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| diagnosis_payment_category | classify | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| essential_skill | match | 52.5% | 37.5% to 67.1% | 22.5% of answers can be acted on at probability 0.92 or more |
| flood_building_rating_era | compute | 52.5% | 37.5% to 67.1% | 2.5% of answers can be acted on at probability 0.97 or more |
| function_was_altered | verify | 52.5% | 37.5% to 67.1% | 2.5% of answers can be acted on at probability 0.90 or more |
| grant_activity_category | classify | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| irish_planning_refused | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| migration_before_or_after_deploy | classify | 52.5% | 37.5% to 67.1% | 2.5% of answers can be acted on at probability 0.95 or more |
| paper_later_retracted | forecast | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| pesticide_restricted_use | classify | 52.5% | 37.5% to 67.1% | 2.5% of answers can be acted on at probability 0.98 or more |
| petition_accepted | classify | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| real_college_figure_corrected | verify | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| recalled_lot_match | match | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| residue_presumptive_violation | classify | 52.5% | 37.5% to 67.1% | 5.0% of answers can be acted on at probability 0.71 or more |
| sql_queries_agree | compute | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| test_file_for_change | match | 52.5% | 37.5% to 67.1% | 22.5% of answers can be acted on at probability 0.87 or more |
| unsafe_product_risk | classify | 52.5% | 37.5% to 67.1% | no threshold reaches it |
| which_version_is_fixed | verify | 52.5% | 37.5% to 67.1% | 2.5% of answers can be acted on at probability 0.82 or more |
| arrival_weather_turns_low | forecast | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 0.83 or more |
| audit_finding_recommendation | match | 55.0% | 39.8% to 69.3% | 12.5% of answers can be acted on at probability 0.54 or more |
| capacity_use_check | compute | 55.0% | 39.8% to 69.3% | 7.5% of answers can be acted on at probability 0.68 or more |
| claim_vs_fed_document | verify | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| command_for_task | match | 55.0% | 39.8% to 69.3% | 10.0% of answers can be acted on at probability 0.94 or more |
| copyright_renewed | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| denied_claim_treatment_type | classify | 55.0% | 39.8% to 69.3% | 25.0% of answers can be acted on at probability 0.90 or more |
| diff_matches_message | verify | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 0.90 or more |
| drug_recall_severity | classify | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 0.82 or more |
| eu_corrigendum_reading | verify | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| exempt_return_form | classify | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 0.66 or more |
| fails_to_deliver_value | compute | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| flaw_access_needed | classify | 55.0% | 39.8% to 69.3% | 17.5% of answers can be acted on at probability 0.79 or more |
| food_recall_severity | classify | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 0.95 or more |
| function_description | match | 55.0% | 39.8% to 69.3% | 22.5% of answers can be acted on at probability 0.88 or more |
| immigration_petition_type | classify | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 0.75 or more |
| inventory_entry_matches_flaw | verify | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 0.92 or more |
| invoice_paid_late | forecast | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| kitchen_score_check | compute | 55.0% | 39.8% to 69.3% | 17.5% of answers can be acted on at probability 0.69 or more |
| loan_within_conforming_limit | read | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 0.84 or more |
| log_line_source | match | 55.0% | 39.8% to 69.3% | 5.0% of answers can be acted on at probability 0.99 or more |
| payroll_tax_check | compute | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| real_meeting_weekday | verify | 55.0% | 39.8% to 69.3% | 7.5% of answers can be acted on at probability 0.98 or more |
| real_retail_barcode_check_digit | compute | 55.0% | 39.8% to 69.3% | no threshold reaches it |
| recall_refund_or_fix | forecast | 55.0% | 39.8% to 69.3% | 10.0% of answers can be acted on at probability 0.81 or more |
| sanctions_alias_match | match | 55.0% | 39.8% to 69.3% | 12.5% of answers can be acted on at probability 0.93 or more |
| unhealthy_air_next_day | forecast | 55.0% | 39.8% to 69.3% | 2.5% of answers can be acted on at probability 0.81 or more |
| was_price_allowed | compute | 55.0% | 39.8% to 69.3% | 7.5% of answers can be acted on at probability 0.96 or more |
| complaint_product | classify | 56.5% | 36.8% to 74.4% | 30.4% of answers can be acted on at probability 0.99 or more |
| alternate_airport_needed | compute | 57.5% | 42.2% to 71.5% | 7.5% of answers can be acted on at probability 0.70 or more |
| audit_finding_requirement | classify | 57.5% | 42.2% to 71.5% | 5.0% of answers can be acted on at probability 1.00 or more |
| aviation_probable_cause | match | 57.5% | 42.2% to 71.5% | 15.0% of answers can be acted on at probability 0.56 or more |
| broadcast_complaint_upheld | forecast | 57.5% | 42.2% to 71.5% | 10.0% of answers can be acted on at probability 0.78 or more |
| calgary_discretionary_use | classify | 57.5% | 42.2% to 71.5% | 10.0% of answers can be acted on at probability 0.94 or more |
| change_is_on_branch | compute | 57.5% | 42.2% to 71.5% | 10.0% of answers can be acted on at probability 0.93 or more |
| charity_purpose | classify | 57.5% | 42.2% to 71.5% | 30.0% of answers can be acted on at probability 0.98 or more |
| commit_change_type | classify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| diagnosis_code_lookup | match | 57.5% | 42.2% to 71.5% | 25.0% of answers can be acted on at probability 0.55 or more |
| emissions_allowances_surrendered | read | 57.5% | 42.2% to 71.5% | 5.0% of answers can be acted on at probability 0.77 or more |
| factory_output_next_month | forecast | 57.5% | 42.2% to 71.5% | 2.5% of answers can be acted on at probability 0.84 or more |
| firewall_lets_through | compute | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| issue_component | match | 57.5% | 42.2% to 71.5% | 7.5% of answers can be acted on at probability 0.98 or more |
| line_item_tag | match | 57.5% | 42.2% to 71.5% | 35.0% of answers can be acted on at probability 0.92 or more |
| listing_answers_question | read | 57.5% | 42.2% to 71.5% | 20.0% of answers can be acted on at probability 0.89 or more |
| nyc_housing_violation_class | classify | 57.5% | 42.2% to 71.5% | 7.5% of answers can be acted on at probability 0.73 or more |
| real_bug_still_in_code | verify | 57.5% | 42.2% to 71.5% | 2.5% of answers can be acted on at probability 0.94 or more |
| real_pay_gap_contradiction | verify | 57.5% | 42.2% to 71.5% | 2.5% of answers can be acted on at probability 0.90 or more |
| real_type_a_threshold | verify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| recall_covers_vehicle | verify | 57.5% | 42.2% to 71.5% | 12.5% of answers can be acted on at probability 0.90 or more |
| standard_drug_name_match | match | 57.5% | 42.2% to 71.5% | 35.0% of answers can be acted on at probability 0.89 or more |
| study_type | classify | 57.5% | 42.2% to 71.5% | 10.0% of answers can be acted on at probability 0.96 or more |
| works_tender_trade | classify | 57.5% | 42.2% to 71.5% | no threshold reaches it |
| audit_finding_fix | match | 60.0% | 44.6% to 73.7% | 30.0% of answers can be acted on at probability 0.48 or more |
| audit_finding_part | classify | 60.0% | 44.6% to 73.7% | 12.5% of answers can be acted on at probability 0.88 or more |
| audit_finding_repeats | forecast | 60.0% | 44.6% to 73.7% | 12.5% of answers can be acted on at probability 0.90 or more |
| bank_fails_within_two_years | forecast | 60.0% | 44.6% to 73.7% | 2.5% of answers can be acted on at probability 0.78 or more |
| capital_or_operating | classify | 60.0% | 44.6% to 73.7% | 10.0% of answers can be acted on at probability 0.94 or more |
| claim_vs_doj_release | verify | 60.0% | 44.6% to 73.7% | 12.5% of answers can be acted on at probability 0.90 or more |
| commit_later_reverted | forecast | 60.0% | 44.6% to 73.7% | 5.0% of answers can be acted on at probability 0.93 or more |
| complaint_leads_to_notice | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| contract_silent_change | verify | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| detection_rule_technique | classify | 60.0% | 44.6% to 73.7% | 5.0% of answers can be acted on at probability 0.81 or more |
| diagnosis_age_conflict | classify | 60.0% | 44.6% to 73.7% | 5.0% of answers can be acted on at probability 0.78 or more |
| drug_label_section | classify | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| incident_report_on_time | compute | 60.0% | 44.6% to 73.7% | 10.0% of answers can be acted on at probability 0.74 or more |
| irish_planning_appeal | forecast | 60.0% | 44.6% to 73.7% | 2.5% of answers can be acted on at probability 0.82 or more |
| merge_company_records | match | 60.0% | 44.6% to 73.7% | 5.0% of answers can be acted on at probability 0.97 or more |
| mp_interest_category | classify | 60.0% | 44.6% to 73.7% | 17.5% of answers can be acted on at probability 0.99 or more |
| orphan_designation_dropped | forecast | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| political_ad_report_on_time | compute | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| real_ballot_total_wrong | verify | 60.0% | 44.6% to 73.7% | 2.5% of answers can be acted on at probability 0.86 or more |
| real_low_risk_claim | verify | 60.0% | 44.6% to 73.7% | no threshold reaches it |
| referee_verdict | classify | 60.0% | 44.6% to 73.7% | 12.5% of answers can be acted on at probability 0.54 or more |
| same_product_listing | match | 60.0% | 44.6% to 73.7% | 5.0% of answers can be acted on at probability 0.98 or more |
| split_purchase | compute | 60.0% | 44.6% to 73.7% | 10.0% of answers can be acted on at probability 0.87 or more |
| apprenticeship_for_duties | match | 62.5% | 47.0% to 75.8% | 22.5% of answers can be acted on at probability 0.89 or more |
| audit_finding_category | classify | 62.5% | 47.0% to 75.8% | 5.0% of answers can be acted on at probability 0.92 or more |
| issue_priority | classify | 62.5% | 47.0% to 75.8% | 5.0% of answers can be acted on at probability 0.74 or more |
| mot_fails_next_year | forecast | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| occupation_for_job_description | match | 62.5% | 47.0% to 75.8% | 25.0% of answers can be acted on at probability 0.76 or more |
| questioned_cost_amount | read | 62.5% | 47.0% to 75.8% | 10.0% of answers can be acted on at probability 0.64 or more |
| real_recall_device_identifier | compute | 62.5% | 47.0% to 75.8% | 2.5% of answers can be acted on at probability 0.83 or more |
| recall_reached_state | read | 62.5% | 47.0% to 75.8% | 2.5% of answers can be acted on at probability 0.98 or more |
| rule_dropped | forecast | 62.5% | 47.0% to 75.8% | 5.0% of answers can be acted on at probability 0.83 or more |
| spec_cited_standard_listed | verify | 62.5% | 47.0% to 75.8% | 15.0% of answers can be acted on at probability 0.91 or more |
| story_filed_under_topic | classify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| vehicle_movement_before_crash | read | 62.5% | 47.0% to 75.8% | 15.0% of answers can be acted on at probability 0.86 or more |
| vehicle_recall_component | classify | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| workflow_starts | compute | 62.5% | 47.0% to 75.8% | no threshold reaches it |
| api_error_status | classify | 65.0% | 49.5% to 77.9% | 12.5% of answers can be acted on at probability 0.79 or more |
| attack_technique_of_act | classify | 65.0% | 49.5% to 77.9% | 42.5% of answers can be acted on at probability 0.64 or more |
| bank_item_for_definition | match | 65.0% | 49.5% to 77.9% | 30.0% of answers can be acted on at probability 0.73 or more |
| breach_type | classify | 65.0% | 49.5% to 77.9% | 50.0% of answers can be acted on at probability 0.70 or more |
| command_does_what_is_asked | verify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| device_problem_code | match | 65.0% | 49.5% to 77.9% | 25.0% of answers can be acted on at probability 0.80 or more |
| duplicate_payment | verify | 65.0% | 49.5% to 77.9% | 2.5% of answers can be acted on at probability 1.00 or more |
| hazard_label_check | verify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| industry_code_match | match | 65.0% | 49.5% to 77.9% | 17.5% of answers can be acted on at probability 0.72 or more |
| issue_type | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| order_line_later_credited | forecast | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| patent_claim_reference | verify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| real_travel_claim_total | compute | 65.0% | 49.5% to 77.9% | 15.0% of answers can be acted on at probability 0.94 or more |
| retracted_paper_field | classify | 65.0% | 49.5% to 77.9% | 22.5% of answers can be acted on at probability 0.94 or more |
| sba_guarantee_within_cap | compute | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| storm_event_type | classify | 65.0% | 49.5% to 77.9% | no threshold reaches it |
| vacancy_cancelled | forecast | 65.0% | 49.5% to 77.9% | 15.0% of answers can be acted on at probability 0.75 or more |
| citation_statement_check | verify | 67.5% | 52.0% to 79.9% | 12.5% of answers can be acted on at probability 0.94 or more |
| device_incident_outcome | classify | 67.5% | 52.0% to 79.9% | 10.0% of answers can be acted on at probability 0.95 or more |
| device_recall_cause | classify | 67.5% | 52.0% to 79.9% | 17.5% of answers can be acted on at probability 0.66 or more |
| device_recall_severity | classify | 67.5% | 52.0% to 79.9% | 2.5% of answers can be acted on at probability 0.86 or more |
| electronics_shelf | match | 67.5% | 52.0% to 79.9% | 62.5% of answers can be acted on at probability 0.76 or more |
| entity_other_name_match | match | 67.5% | 52.0% to 79.9% | 12.5% of answers can be acted on at probability 0.95 or more |
| form_d_amounts_check | compute | 67.5% | 52.0% to 79.9% | no threshold reaches it |
| job_ad_answer_check | read | 67.5% | 52.0% to 79.9% | 15.0% of answers can be acted on at probability 0.92 or more |
| licence_of_notice | match | 67.5% | 52.0% to 79.9% | 37.5% of answers can be acted on at probability 0.83 or more |
| main_mesh_heading | match | 67.5% | 52.0% to 79.9% | 15.0% of answers can be acted on at probability 0.81 or more |
| organisation_name_match | match | 67.5% | 52.0% to 79.9% | 25.0% of answers can be acted on at probability 0.93 or more |
| plan_benefit_statement | verify | 67.5% | 52.0% to 79.9% | 5.0% of answers can be acted on at probability 0.92 or more |
| roll_call_result | compute | 67.5% | 52.0% to 79.9% | 52.5% of answers can be acted on at probability 0.61 or more |
| vehicle_complaint_component | classify | 67.5% | 52.0% to 79.9% | 50.0% of answers can be acted on at probability 0.85 or more |
| appeal_reasoning_direction | read | 70.0% | 54.6% to 81.9% | 7.5% of answers can be acted on at probability 0.86 or more |
| disaster_damage_category | classify | 70.0% | 54.6% to 81.9% | 35.0% of answers can be acted on at probability 0.97 or more |
| flood_alert_escalates | forecast | 70.0% | 54.6% to 81.9% | 12.5% of answers can be acted on at probability 0.74 or more |
| journal_entry_account | match | 70.0% | 54.6% to 81.9% | 5.0% of answers can be acted on at probability 0.62 or more |
| paediatric_study_waived | forecast | 70.0% | 54.6% to 81.9% | 2.5% of answers can be acted on at probability 0.84 or more |
| real_impossible_caller_id | verify | 70.0% | 54.6% to 81.9% | no threshold reaches it |
| translation_matches | verify | 70.0% | 54.6% to 81.9% | 15.0% of answers can be acted on at probability 0.91 or more |
| defense_for_technique | match | 72.5% | 57.2% to 83.9% | 40.0% of answers can be acted on at probability 0.56 or more |
| notice_issuing_agency | classify | 72.5% | 57.2% to 83.9% | 57.5% of answers can be acted on at probability 0.69 or more |
| recall_unit_check | read | 72.5% | 57.2% to 83.9% | 15.0% of answers can be acted on at probability 0.80 or more |
| storm_casualties_reported | read | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| uk_occupation_code | match | 72.5% | 57.2% to 83.9% | 12.5% of answers can be acted on at probability 0.88 or more |
| us_school_closes_next_year | forecast | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| work_injury_nature | classify | 72.5% | 57.2% to 83.9% | no threshold reaches it |
| device_risk_class | classify | 75.0% | 59.8% to 85.8% | 5.0% of answers can be acted on at probability 0.93 or more |
| same_flaw_in_vendor_notice | match | 75.0% | 59.8% to 85.8% | 35.0% of answers can be acted on at probability 0.52 or more |
| violation_severity_class | classify | 75.0% | 59.8% to 85.8% | no threshold reaches it |
| indicator_for_definition | match | 77.5% | 62.5% to 87.7% | 60.0% of answers can be acted on at probability 0.82 or more |
| policy_wording_meaning | verify | 77.5% | 62.5% to 87.7% | 37.5% of answers can be acted on at probability 0.88 or more |
| real_balance_sheet_mismatch | read | 77.5% | 62.5% to 87.7% | 52.5% of answers can be acted on at probability 0.85 or more |
| regulation_heading_match | match | 77.5% | 62.5% to 87.7% | 60.0% of answers can be acted on at probability 0.72 or more |
| rule_action_type | classify | 77.5% | 62.5% to 87.7% | 60.0% of answers can be acted on at probability 0.69 or more |
| billing_code_description | match | 80.0% | 65.2% to 89.5% | 55.0% of answers can be acted on at probability 0.59 or more |
| contract_entry_matches_notice | verify | 80.0% | 65.2% to 89.5% | 30.0% of answers can be acted on at probability 0.89 or more |
| doj_case_topic | classify | 80.0% | 65.2% to 89.5% | 52.5% of answers can be acted on at probability 0.93 or more |
| fed_release_topic | classify | 80.0% | 65.2% to 89.5% | 70.0% of answers can be acted on at probability 0.52 or more |
| occupation_for_duties | match | 80.0% | 65.2% to 89.5% | 77.5% of answers can be acted on at probability 0.65 or more |
| statement_in_news_story | verify | 80.0% | 65.2% to 89.5% | 65.0% of answers can be acted on at probability 0.66 or more |
| bank_enforcement_type | classify | 82.5% | 68.0% to 91.3% | 77.5% of answers can be acted on at probability 0.76 or more |
| control_behind_test | match | 82.5% | 68.0% to 91.3% | 55.0% of answers can be acted on at probability 0.58 or more |
| program_code_for_description | match | 82.5% | 68.0% to 91.3% | 62.5% of answers can be acted on at probability 0.80 or more |
| unsafe_product_category | classify | 82.5% | 68.0% to 91.3% | no threshold reaches it |
| api_operation_for_task | match | 85.0% | 70.9% to 92.9% | 77.5% of answers can be acted on at probability 0.78 or more |
| bridge_falls_to_poor | forecast | 85.0% | 70.9% to 92.9% | 50.0% of answers can be acted on at probability 0.89 or more |
| prospectus_section | classify | 85.0% | 70.9% to 92.9% | 65.0% of answers can be acted on at probability 0.47 or more |
| real_water_violation_value | verify | 85.0% | 70.9% to 92.9% | 60.0% of answers can be acted on at probability 0.62 or more |
| contract_clause_heading | match | 87.5% | 73.9% to 94.5% | 72.5% of answers can be acted on at probability 0.72 or more |
| contract_goods_works_services | classify | 92.5% | 80.1% to 97.4% | 95.0% of answers can be acted on at probability 0.46 or more |
| news_headline | match | 92.5% | 80.1% to 97.4% | 82.5% of answers can be acted on at probability 0.72 or more |

## Wrong answers given with the most confidence

- `bill_policy_area-414de4886ea4`: answered **labor_and_employment** at 1.00, right answer **government_operations_and_politics**. Label from: publisher field. Evidence: `{}`
- `money_fund_holding_category-d13a462665a8`: answered **vrdn** at 1.00, right answer **nonfinancial_cp**. Label from: publisher field. Evidence: `{"category": "Non-Financial Company Commercial Paper"}`
- `money_fund_holding_category-a8ce87aa3244`: answered **nonfinancial_cp** at 1.00, right answer **financial_cp**. Label from: publisher field. Evidence: `{"category": "Financial Company Commercial Paper"}`
- `money_fund_holding_category-92391a2ee5bf`: answered **financial_cp** at 1.00, right answer **tender_option_bond**. Label from: publisher field. Evidence: `{"category": "Tender Option Bond"}`
- `storm_event_type-7c04cd0e08d7`: answered **flood** at 1.00, right answer **flash_flood**. Label from: publisher field. Evidence: `{}`
- `money_fund_holding_category-d16a38ea5d60`: answered **financial_cp** at 1.00, right answer **treasury_repo**. Label from: publisher field. Evidence: `{"category": "U.S. Treasury Repurchase Agreement, if collateralized only by U.S. Treasuries (including Strips) and cash"}`
- `bill_policy_area-a2570934fef9`: answered **education** at 1.00, right answer **armed_forces_and_national_security**. Label from: publisher field. Evidence: `{}`
- `grant_activity_category-0ce3def0269e`: answered **science** at 1.00, right answer **health**. Label from: publisher field. Evidence: `{}`
- `bill_policy_area-9e3b29ae63ae`: answered **finance_and_financial_sector** at 1.00, right answer **international_affairs**. Label from: publisher field. Evidence: `{}`
- `money_fund_holding_category-c700fc724e27`: answered **financial_cp** at 1.00, right answer **vrdn**. Label from: publisher field. Evidence: `{"category": "Variable Rate Demand Note"}`
- `grant_activity_category-7dfc7fd1e507`: answered **education** at 1.00, right answer **social_services**. Label from: publisher field. Evidence: `{}`
- `money_fund_holding_category-423de1acde08`: answered **financial_cp** at 1.00, right answer **agency_debt**. Label from: publisher field. Evidence: `{"category": "U.S. Government Agency Debt"}`
- `vehicle_recall_component-56ea6cefb34a`: answered **power_train** at 1.00, right answer **electrical**. Label from: publisher field. Evidence: `{}`
- `bill_policy_area-46c1f540ba6f`: answered **finance_and_financial_sector** at 1.00, right answer **education**. Label from: publisher field. Evidence: `{}`
- `storm_event_type-9ae20e5b4787`: answered **flood** at 1.00, right answer **flash_flood**. Label from: publisher field. Evidence: `{}`
