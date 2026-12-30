# Healthcare: research note

Sector `healthcare`, NAICS 621, 622 and 623. Written on 30 December 2026. The search, the choice of sources, the rules and the reading were done by an AI system (Claude). No model wrote, chose or corrected a label.

**This sector tests records and rules, not care.** No family asks what to do for a patient. A high score here says nothing about whether a model may advise a patient or a doctor.

**20 families in 5 areas, 240,787 items, 17 sources, 7 publishers.**

| Area | Family | Origin of the answer | Demand | Items | Test items | Cheap method | Commonest |
|---|---|---|---|---:|---:|---:|---:|
| Medical coding | `diagnosis_code_lookup` | publisher field | match | 24,000 | 3,450 | 40% | 21% |
| Medical coding | `diagnosis_severity_level` | publisher field | classify | 15,218 | 1,575 | 73% | 65% |
| Medical coding | `diagnosis_payment_category` | publisher field | classify | 11,950 | 1,193 | 71% | 13% |
| Medical coding | `principal_diagnosis_edit` | publisher field | classify | 6,054 | 580 | 91% | 41% |
| Medical coding | `diagnosis_age_conflict` | publisher field | classify | 5,040 | 477 | 90% | 70% |
| Medical coding | `diagnosis_codes_together` | injected error | read | 7,546 | 959 | 46% | 46% |
| Medical coding | `procedure_code_from_table` | publisher field | read | 24,000 | 2,777 | 22% | 22% |
| Hospital payment | `transfer_stay_payment` | arithmetic | compute | 7,517 | 530 | 22% | 22% |
| Hospital payment | `readmission_measures_counted` | arithmetic | compute | 22,942 | 2,180 | 85% | 23% |
| Hospital payment | `readmission_penalty_next_year` | later record | forecast | 11,755 | 1,127 | 57% | 46% |
| Hospital payment | `real_hospital_report_error` | arithmetic (real errors) | verify | 1,110 | 105 | 42% | 42% |
| Care inspections | `citation_class` | publisher field | classify | 2,406 | 231 | 77% | 72% |
| Care inspections | `citation_statement_check` | injected error | verify | 6,356 | 623 | 56% | 52% |
| Care inspections | `citation_reduced_on_appeal` | later record | forecast | 4,568 | 442 | 65% | 57% |
| Care inspections | `care_grade_next_inspection` | later record | forecast | 13,416 | 1,392 | 59% | 56% |
| Care inspections | `nursing_hours_standard` | arithmetic | compute | 24,000 | 2,427 | 87% | 48% |
| Acute care | `ambulance_call_outcome` | later record | forecast | 24,000 | 2,401 | 31% | 29% |
| Acute care | `hospital_discharge_destination` | publisher field | forecast | 17,235 | 1,651 | 33% | 21% |
| Public health | `outbreak_cause` | publisher field | forecast | 4,840 | 461 | 62% | 11% |
| Public health | `outbreak_over_two_weeks` | later record | forecast | 6,834 | 544 | 69% | 60% |

"Cheap method" is the best simple baseline in `healthcare.baselines.json` (words, numbers or word overlap), or the commonest answer if that is better. "Commonest" is the share of the commonest answer in the same test items. The baselines use at most 1,500 test items, and all items of the real-error family.

# 1. Existing benchmarks

**How to read this.** ABSTRACT = I read the abstract through the arXiv interface, not the paper. SAW = only a search result. I read none of these papers in full, so sizes and label origins are what the abstracts say. "Not found" means that my searches did not show one, not that none exists.

| Name | Link | Size | What it asks | Who made the labels | Licence of the paper | Weakness for one-step decisions | Status |
|---|---|---|---|---|---|---|---|
| MedHELM | [2505.23802](https://arxiv.org/abs/2505.23802) | 35 benchmarks, 121 tasks | Clinical decisions, notes, patient messages, research, administration and workflow | Mixed; 29 clinicians made the list of tasks | CC BY 4.0 | 14 data sets are not public; open answers are scored by a jury of models. Administration and workflow scored lowest (0.53 to 0.63) | ABSTRACT |
| System-One decisions in medicine (the repo's survey calls it SystemOne-MedBench) | [2610.18529](https://arxiv.org/abs/2610.18529) | 8,742 cases, 15 data sets | Medical questions put to fast decision models | Existing sets | arXiv only | **Direct prior art.** Fast models did well on text, and badly on numbers and on abstaining. No billing, payment or inspection records in the abstract | ABSTRACT |
| The Value of System 1 Models in Medicine | [2610.31315](https://arxiv.org/abs/2610.31315) | 86 tasks, 179,111 cases | Medical decisions with fast models, triage among them | Existing sets | CC BY 4.0 | **Direct prior art.** Same gap | ABSTRACT |
| MedJev | [2610.36006](https://arxiv.org/abs/2610.36006) | Ten benchmarks | Medical questions, with MIMIC-IV | Existing sets | CC BY 4.0 | Partly behind a data agreement | ABSTRACT |
| MedDM-Bench | [2612.05872](https://arxiv.org/abs/2612.05872) | 7,515 encounters, 14 tasks | Decisions from records and x-rays | Not checked | arXiv only | Patient-level data | ABSTRACT |
| MedCalc-Bench | [2406.12036](https://arxiv.org/abs/2406.12036) | 1,000+ cases, 55 calculators | Work out a clinical score | Formula | CC BY-SA 4.0 | Clinical scores only | ABSTRACT |
| HealthAdminBench | [2604.09937](https://arxiv.org/abs/2604.09937) | 135 tasks, 1,698 subtasks | Office work on a computer screen | Experts | CC BY 4.0 | Long agent tasks; best result 36.3% | ABSTRACT |
| CHI-Bench | [2605.16679](https://arxiv.org/abs/2605.16679) | Not noted | Prior authorisation, utilisation review, care management | Not noted | CC BY-SA 4.0 | Long agent tasks; best result 28.0% | ABSTRACT |
| MedHarnessBench | [2610.15714](https://arxiv.org/abs/2610.15714) | 342 tasks | Agent work | Not noted | Not checked | Agent tasks | ABSTRACT |
| CliniBench | [2509.26136](https://arxiv.org/abs/2509.26136) | Not noted | Discharge diagnosis from admission notes | Hospital record (MIMIC-IV) | Not checked | Needs a data agreement | ABSTRACT |
| Clinical code verification | [2510.07629](https://arxiv.org/abs/2510.07629) | Not noted | Is this ICD-10 code right for this note? | Two coders per note | arXiv only | Outpatient notes; access not checked | ABSTRACT |
| NordDRG AI Benchmark | [2506.13790](https://arxiv.org/abs/2506.13790) | 26 tasks | Nordic payment group logic | Not checked | arXiv only | Few items, not US rules | SAW |
| DRG-LLaMA | [article](https://www.nature.com/articles/s41746-023-00989-3) | MIMIC-IV stays | Payment group from the discharge summary | Hospital record | Not checked | Needs a data agreement; 51.5% right | SAW |
| ICD-10-CM coding with the official tools | EMNLP 2026, main.1583 | Not noted | Code a diagnosis | Not checked | Not checked | Closest to `diagnosis_code_lookup` | SAW |
| 13,102 ICD codes | medRxiv 2025.12.30.25343244 | 13,102 codes | Code against description | Not checked | Not checked | Closest to `diagnosis_code_lookup` | SAW |
| Triage and dispatch | [2504.16273](https://arxiv.org/abs/2504.16273), [2510.21228](https://arxiv.org/abs/2510.21228) | Not noted | Emergency triage; simulated ambulance calls | Not checked | Not checked | Triage level or simulated talk, not how the call ended | SAW |

**Not found:** a benchmark of how serious a nursing home inspection finding is; of how ambulance calls ended; of the cause of an outbreak in the CDC's outbreak records (closest: a prediction model by Tao and others, Foods 2023, 12:3825); of the CC and MCC levels of Medicare's payment groups; of hospital readmission penalties; of contradictions in filed cost reports.

**Not looked at in this session:** HICRIC and PubMedQA, which the repo's sector map lists. The first belongs to insurance and the second to science.

# 2. Real decisions

| Decision, and who takes it | Family |
|---|---|
| Find the code for a written diagnosis (medical coder) | `diagnosis_code_lookup` |
| May both codes stand on one record? (medical coder) | `diagnosis_codes_together` |
| Build a procedure code from what was done (medical coder) | `procedure_code_from_table` |
| Will the claim come back because of its first diagnosis, or because of the patient's age? (billing office) | `principal_diagnosis_edit`, `diagnosis_age_conflict` |
| Which part of Medicare's payment system does this stay fall in, and does a second diagnosis raise the payment? (coder, auditor) | `diagnosis_payment_category`, `diagnosis_severity_level` |
| What does Medicare pay when a patient is transferred? (hospital finance) | `transfer_stay_payment` |
| Is the readmission penalty right, and what comes next year? (hospital finance) | `readmission_measures_counted`, `readmission_penalty_next_year` |
| Accept or reject a filed cost report (Medicare contractor) | `real_hospital_report_error` |
| How serious is a finding, and does the report say what the inspector wrote? (state inspector, nursing home) | `citation_class`, `citation_statement_check` |
| Is an appeal worth it? (nursing home) | `citation_reduced_on_appeal` |
| Which services to inspect first (inspectorate) | `care_grade_next_inspection` |
| Were there enough nurses today? (inspector, nursing home) | `nursing_hours_standard` |
| How many calls will end in a hospital bed? Where will patients go after a stay? (ambulance service, discharge office) | `ambulance_call_outcome`, `hospital_discharge_destination` |
| What to test for first, and how long to plan for (health department, care home) | `outbreak_cause`, `outbreak_over_two_weeks` |

**Important decisions that are not covered**

| Decision | Why not |
|---|---|
| Anything that advises a patient: triage, treatment, dose | Left out on purpose |
| Scope and severity of nursing home deficiencies in the whole US, and the later follow-up | Medicare's file host refused the request (403). California's citations stand in for it |
| Coding a whole patient record | Needs patient data under an agreement |
| Prior authorisation, medical necessity, denied claims | In the insurance sector |
| Provider enrolment, revocation and exclusion | The lists name persons, and hold little to judge |
| Vaccine schedules and case definitions as written rules | The CDC's website refused the request (403) |
| Clinical scores and unit conversions | Not built. MedCalc-Bench covers them |
| Hospital inspections, hospices, home health agencies in the US | Same blocked host |
| Matching a provider to a taxonomy code | Copyright of the code list not cleared |

# 3. Sources

## Used

All were fetched on 30 December 2026 without an account. Rows, bytes, addresses and checksums are in `healthcare.lock.json`. Together they take 25 MB.

| Source | Publisher | Rows | Licence | Field the label comes from |
|---|---|---:|---|---|
| `cms-icd-10-cm-codes`, `-notes`, `-index` | Centers for Medicare & Medicaid Services (CMS), with the National Center for Health Statistics | 98,403 / 23,913 / 63,260 | US government work | The code printed in the index; the Excludes1 and Excludes2 notes |
| `cms-medicare-code-edits` | CMS | 6,731 | US government work | The lists of the claim editor: unacceptable, manifestation, external cause, age |
| `cms-ms-drg-diagnoses` | CMS | 66,355 | US government work | Major diagnostic category; CC or MCC level |
| `cms-ms-drg-weights` | CMS | 2,313 | US government work | Weight, mean stay, transfer rules |
| `cms-icd-10-pcs` | CMS | 80,174 | US government work | The value printed next to each entry of the code tables |
| `cms-readmission-penalties` | CMS | 24,175 | US government work | Payment cut, ratios and medians, fiscal years 2020 to 2027 |
| `cms-nursing-home-staffing` | CMS | 57,922 | US government work | Paid hours per job and day |
| `cms-hospital-cost-reports` | CMS | 48,866 | US government work | Figures as filed |
| `cdph-citation-narratives`, `cdph-enforcement-actions` | California Department of Public Health | 2,459 / 20,550 | CC BY, as listed in the state catalogue data.ca.gov | Class first given; amount first set and amount due after the appeal |
| `care-inspectorate-services` | Care Inspectorate (Scotland) | 37,504 | Open Government Licence v3.0 | Grades in the next yearly file |
| `fdny-ambulance-calls` | Fire Department of the City of New York | 128,845 | NYC Open Data, no restriction on use | How the call was closed |
| `nysdoh-hospital-discharges` | New York State Department of Health | 61,046 | OPEN-NY terms: free reuse | Patient disposition |
| `cdc-outbreaks` | Centers for Disease Control and Prevention | 66,713 | US public domain | Confirmed cause |
| `toronto-institution-outbreaks` | Toronto Public Health | 7,230 | Open Government Licence - Toronto | Date declared over |

I opened the licence or terms page of each publisher. Two rest on a catalogue entry instead: the CDC file on the licence field of its data set, and California on the licence shown in the state catalogue, because the portal's own terms page answered 403.

## Rejected

| Source | Reason |
|---|---|
| Nursing home, hospice and home health files, data.cms.gov/provider-data | 403. Stopped |
| Survey reports, qcor.cms.gov | 403. Stopped |
| Case definitions, vaccine schedules, NHAMCS, www.cdc.gov | 403. Stopped. NHAMCS also asks for a promise on use |
| ftp.cdc.gov | robots.txt disallows everything |
| Shortage areas, data.hrsa.gov | robots.txt names AI agents and disallows everything. I had made two requests before I read it (see Limits) |
| Hospital waiting times, england.nhs.uk | Empty answer 202, which looks like a bot check. Stopped |
| Aged care, health.gov.au | No answer |
| CQC ratings, England (OGL) | The overall rating follows from the five part ratings in 99.8% of 31,694 locations, so the question is a lookup. Earlier rating files are gone (404), so the next inspection could not be used |
| Health ombudsman decisions, England and Scotland | No licence for reuse found |
| Exclusion list, HHS OIG; revoked providers, CMS | Names of persons, little to judge |
| Laboratory certificates (CLIA), CMS | The test volumes nearly settle the answer |
| Hospital price transparency actions, CMS (13,355) | Almost no content to judge |
| Provider taxonomy, NUCC | Copyright not cleared |

# 4. Reading log

An AI system (Claude) did this reading. It is not a human review. No single label was changed: a rule was fixed for all items, or a family was dropped.

**How it was done, and one fault in it.** For the six coding families marked *, I wrote my answers down for the first ten test items and then opened the labels. For the other fourteen I read the first ten items too, but opened the labels before I had written my answers down. That does not count as a blind reading, so I took ten new test items per family (numbers 21 to 30 in the order of `check --read`), saved my answers in a file, and only then opened the labels. The table counts those. My viewer showed the short names of fixed options and not their full text, so in families with fixed options I had a little less than a model gets.

| Family | Read blind | Disagreements | What was found and what changed |
|---|---:|---:|---|
| `diagnosis_code_lookup` * | 10 | 0 | The items were built once more after the reading, because ties between words were broken at random. This changes some wrong options only |
| `diagnosis_severity_level` * | 10 | 3 | Fair but hard. The level is a payment decision, and a diagnosis that sounds serious can have none |
| `diagnosis_payment_category` * | 10 | 0 | |
| `principal_diagnosis_edit` * | 10 | 1 | "Cardiac tamponade" is not accepted, because its cause comes first. The option text now says that a condition whose cause must be coded first belongs to "unacceptable" |
| `diagnosis_age_conflict` * | 10 | 0 | Easy |
| `procedure_code_from_table` * | 10 | 0 | Easy to a reader, though word overlap finds nothing |
| `diagnosis_codes_together` | 10 | 0 | A header was printed twice in earlier items. Fixed |
| `transfer_stay_payment` | 10 | 0 | In 39% of items the full payment is right. More transfers to homes on the post-acute list were added, so that the third rule is used |
| `readmission_measures_counted` | 10 | 0 | |
| `readmission_penalty_next_year` | 10 | 8 | A forecast, and my viewer hid that "same" means within 0.10 points. Penalties for 2023 and 2024 are no longer asked for: Medicare left pneumonia out in 2023 only, which moved every hospital |
| `real_hospital_report_error` | 10 | 0 | |
| `citation_class` | 10 | 3 | A fall with a fracture can be class B, and so can repeated suicide attempts. Fair, but inspectors differ. The quoted rule and the legal words for a class are cut |
| `citation_statement_check` | 10 | 0 | In earlier items some false statements could be spotted without the text ("4502 hours", "8:9 AM", "ADM 31"). Such changes are now refused, and a list number left at the end of a sentence is cut |
| `citation_reduced_on_appeal` | 10 | 4 | A forecast. All four were "same", and I had said "less" |
| `care_grade_next_inspection` | 10 | 4 | A forecast. Staff counts under 1 are placeholders and are no longer shown |
| `nursing_hours_standard` | 10 | 0 | |
| `ambulance_call_outcome` | 10 | 6 | A forecast from very little. The kind of call alone gets 42% against 29% for the commonest answer, so there is something to find |
| `hospital_discharge_destination` | 10 | 7 | A forecast from very little |
| `outbreak_cause` | 10 | 5 | Several causes fit the same meal. Some outbreaks are famous, and I knew one from memory (frozen snacks, December 2012) |
| `outbreak_over_two_weeks` | 10 | 3 | A forecast. Outbreaks that began after September 2026 are left out, because the long ones are not over |

Total: 200 items, 44 disagreements: 37 in the seven forecast families, 3 in `citation_class`, 3 in `diagnosis_severity_level` and 1 in `principal_diagnosis_edit`.

**Dropped**

| Family | Read | Reason |
|---|---:|---|
| `ambulance_priority_change` | 10, 4 disagreements | Does the priority of a call change? What is known at the start does not settle it: 68% by the kind of call, against 67% for the commonest answer |
| Ratings of care homes in England | 0 | The answer is a rule (see the rejected sources) |

**`LOOK` lines of the gate that stay, and why**

| Family | Line | Reason |
|---|---|---|
| `procedure_code_from_table` | The right option is the longest in 100% of items | The line counts ties. All codes have seven characters, and the right one is never the longest alone |
| `transfer_stay_payment` | The right option is the longest in 85% of items | Ties again: amounts with the same number of digits. The right one is the longest alone in 1.4% of items |
| `citation_class` | Fewer than 5,000 items; one label is 71% | The file holds 2,459 narratives after the ones about sexual abuse are left out, and class B is the commonest. Read a score against 72%. Class AA has 56 items, so its own score is rough |
| `citation_reduced_on_appeal` | Fewer than 5,000 items | All closed appeals in the file are used |
| `outbreak_cause` | Fewer than 5,000 items | Twenty causes in equal shares: the rare ones set the limit |

**Easy families.** A word count gets 91% in `principal_diagnosis_edit` and 90% in `diagnosis_age_conflict`, because words such as "history of" or "newborn" carry much of the answer. That is how the real lists work. A model should beat those numbers before anyone credits it.

**People.** California's narratives name residents and staff by number or letter. Narratives about sexual abuse are not kept, and neither are those where a pattern finds a name with a title, a street address or a mailbox. A search of all items for email addresses, telephone numbers, social security numbers, titled names and street addresses found nothing after that. The hospital stays are the State's de-identified file. Stays of patients under 18 are left out, and so are ambulance calls about sexual assault and child abuse.

**Checks beyond the gate.** The rule of the readmission count (25 or more discharges and a ratio above the median) gives the same answer as Medicare's own flag in 118,220 of 118,255 measures. Four unit tests need the merged release and were skipped here. Three of their points were checked on this sector's items instead: every source has a licence, all 3,027 changed statements differ from the record, and no content appears with two answers. The test that prompts never show the evidence was not run. No family or source name of this sector is used by another sector's branch, as of today.

# 5. Limits

- **Forecasts have a low ceiling.** Seven families ask for something that the content does not settle. A low score there says that the decision should not be handed over on this information. It does not say that the model reads badly.
- **Balanced classes.** Classes are evened out, so a threshold must be checked on the user's own cases.
- **What a model may remember.** ICD-10 codes, payment groups and large outbreaks are in training data. The payment tables of fiscal year 2027 and the 2026 records are the newest.
- **Partly made by code.** The base rate and the days in `transfer_stay_payment`, and the ages in `diagnosis_age_conflict`, are chosen by code. The weights, the mean stays and the lists are Medicare's. The staffing rule in `nursing_hours_standard` is stated in the question and is not the law of any state. Its hours are real.
- **`diagnosis_codes_together` leaves out an exception.** The official guideline lets two codes under an Excludes1 note stand together when the conditions are unrelated. The question says to leave this aside.
- **"None" in `real_hospital_report_error`** means that the three checks hold. It does not mean that the report is right.
- **One country for most of it.** Coding and payment are US rules. The other places are Scotland and Toronto.
- **Requests I should not have made.** I made two requests to data.hrsa.gov before I read its robots.txt, which names AI agents and disallows everything. I also asked data.chhs.ca.gov twice through `/api/`, which its robots.txt disallows. I stopped both when I saw the rule. Nothing from the first is used. The California files come from its download addresses, which are allowed.
- **Not checked:** the full text of the papers in section 1; whether a person who knows the case could recognise it from a narrative; the narratives by eye beyond the items read here; the rules by a medical coder.
