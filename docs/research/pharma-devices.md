# Medicines and medical devices (`pharma-devices`)

Built on 30 December 2026. This sector covers products and their regulation: regulatory affairs, quality and drug safety. Hospitals, coding and clinical care belong to the healthcare sector.

## 1. Existing benchmarks

"Read" means the page or paper was opened, in part or in full. "Seen" means only a search result or the sector map.

| Benchmark | Size | What it asks | Labels made by | Licence | Weakness | Seen |
|---|---|---|---|---|---|---|
| [MADE](https://arxiv.org/abs/2604.15203) | 488,273 device incident reports, 1,154 labels | All problem codes of a report | FDA coding, mapped to IMDRF codes | Not found in the part read | Authors state that coding consistency was not measured. Many labels per report, so no single decision | Read (first two thirds) |
| [FDARxBench](https://arxiv.org/abs/2603.19539) | 17,223 questions on 700 drug labels | Answer from the label, or refuse | A model wrote most questions; a model and a few people checked them; a model grades | Not found | Not a decision; labels depend on models | Read (first four fifths) |
| TrialBench | 23 data sets, 8 tasks | Trial duration, dropout, failure and more | Registry fields; some labels by GPT | One part non-commercial | Part of the labels come from a model | Sector map |
| CTO | About 125,000 trials | Did the trial succeed | Weak signals combined, model reads among them | Not found | Labels are estimates | Sector map |
| [CT-ADE](https://arxiv.org/abs/2404.12827) | 168,984 drug and event pairs | Side effects by organ class | Registry results in MedDRA | MIT for the code (sector map) | Prediction of science, not a work decision | Seen |
| [CL4Health 2024 corpus](https://aclanthology.org/2024.cl4health-1.29) | 935 device reports, 12,252 spans | Mark entities | Annotators | Not found | Extraction only | Seen |
| [EU reference set for signals](https://arxiv.org/abs/2603.26544) | 125,026 drug and event pairs | When a side effect was added to the EU label | EU labels, read with a language model | Not found | Labels depend on a model | Seen |

Three searches were made. They found no benchmark for 510(k) device types, device risk classes, recall causes, reporting deadlines, waivers or patent counts. That is not proof that none exists. `device_problem_code` asks a narrower form of the question that MADE asks, on the same public reports.

## 2. Real decisions

| Step | Who | Family |
|---|---|---|
| Set the risk class of a device | Regulatory affairs | `device_risk_class` |
| Send the file to the right review panel | Regulatory affairs | `device_review_panel` |
| Choose the product code | Regulatory affairs | `device_type_for_clearance` |
| Plan a launch around the review | Regulatory affairs, finance | `device_cleared_within_90_days` |
| Choose which products to watch | Quality | `cleared_device_later_recalled` |
| Send a recall to the team that must fix the cause | Quality | `device_recall_cause` |
| Answer from a record, or say it is silent | Quality, distributors | `recall_record_answer` |
| Decide what kind of report an incident needs | Device safety | `device_incident_outcome` |
| Code the problem | Device safety | `device_problem_code` |
| Check the reporting deadline | Device safety | `incident_report_on_time` |
| Accept or query a device identifier | Supply, distributors | `real_recall_device_identifier` |
| Predict the class of an application | Regulatory affairs | `new_drug_application_type` |
| Check when a generic could be launched | Generics firms | `drug_protection_in_force` |
| Ask for a paediatric waiver or plan studies | Clinical development | `paediatric_study_waived` |
| Judge whether a rare-disease programme goes on | Portfolio, investors | `orphan_designation_dropped` |
| Put a statement in the right label section | Labeling | `drug_label_section` |
| Check a message against the regulator's alert | Labeling, medical information | `claim_vs_medicines_alert` |
| Work out how much substance a pack holds | Supply, controlled drugs | `pack_total_active_ingredient` |
| Map a product to the standard list | Data, purchasing | `standard_drug_name_match` |
| Decide how a medicine may be sold | Regulatory affairs | `canada_drug_schedule` |

Important decisions that are **not covered**:

- **Clinical trials** (stops early, phase, met its goal). ClinicalTrials.gov forbids automated access to `/api/` in robots.txt, and the other registers failed for the reasons in section 3.
- **Is a side effect serious, and what is its term?** The FDA's drug reports have no narrative, and the terms are MedDRA, which has its own licence.
- **Recall class I, II or III.** Finance already has `device_recall_severity` and `drug_recall_severity` on the same data.
- **Does an inspection need official action?** The dashboard with the outcomes was not reached. The lists of observations are templates with too few different texts.
- **Does a new warning belong on the label?** It needs old versions of each label. The archive on `download.nlm.nih.gov` is closed to robots.
- **Kind of change to an approved high-risk device.** Built and dropped, see section 4.
- Batch release, deviations and corrective actions. No public records were looked for.

## 3. Sources

Used. Sizes are rows kept. Addresses, dates and hashes are in `instinctbench/sectors/pharma_devices.lock.json`.

| Source | Rows | Licence | Field that gives the label |
|---|---|---|---|
| FDA device classification | 7,108 | CC0 | class, medical specialty, name of the type |
| FDA 510(k) clearances | 177,032 | CC0 | product code, dates received and decided |
| FDA device recalls | 60,094 | CC0 | root cause, dates, 510(k) numbers, codes |
| FDA device incident reports, a sample | 211,358 | CC0 | event type, problem, dates |
| Drugs@FDA | 29,550 | CC0 | submission class |
| Orange Book, products with patents or exclusivity | 2,940 | CC0 | expiry dates |
| National Drug Code directory | 139,128 | CC0 | strength, pack, RxNorm link |
| FDA drug labels, a sample of sections | 48,459 | CC0 | section |
| EMA paediatric plans | 3,457 | EMA legal notice | decision type |
| EMA orphan designations | 3,371 | EMA legal notice | status |
| RxNorm Current Prescribable Content | 20,265 | US public domain | standard name |
| Health Canada Drug Product Database | 13,428 | Open Government Licence, Canada | schedule |
| MHRA alerts and Drug Safety Update | 1,729 | Open Government Licence v3 | none: errors are injected |

All FDA rows come from openFDA. Its licence page says CC0 1.0 unless something is marked otherwise. The EMA notice allows reproduction and distribution, commercial use included, if EMA is acknowledged; it does not cover third-party content. The text of the UK licence itself was not opened.

Rejected:

| Source | Why |
|---|---|
| ClinicalTrials.gov | robots.txt disallows `/api/`, where the data and the bulk file are. The sector map had marked it as open |
| AACT | Needs an account |
| ISRCTN | The whole site answered "Application Unavailable" |
| EU clinical trials portal | No reuse licence found on the pages checked, and it holds investigators' names and addresses |
| Health Canada clinical trials | No phase, and the status only says ongoing, closed or pending |
| FDA drug side-effect reports | Structured only, with MedDRA terms |
| FDA complete response letters | 471, and they name people |
| FDA drug shortages | 1,613 rows |
| FDA inspection observations | Template sentences, about 876 different ones in the year checked |
| FDA premarket approvals | Fetched, then removed with its family: see section 4 |
| FDA warning letters | robots.txt disallows the pages |
| DailyMed files | `download.nlm.nih.gov` disallows robots |
| EMA safety report outcomes, referrals, letters, shortages | Too few, or only a substance name with nothing to decide from |
| MHRA recall class | About 600 records |
| Health Canada recalls | Titles only, no reason |
| Therapeutic Goods Administration (Australia) | The client got no answer |

## 4. Reading log

An AI system read the items, not a specialist in the field. It wrote its answers down before it opened the key. For `device_risk_class` and `device_review_panel`, ten more items were seen with the key in the same output, and they are not counted.

| Family | Read | Differed from the key | What was found and changed |
|---|---|---|---|
| `device_risk_class` | 10 | 1 | Sentences that name a class, a route or a guidance document are removed |
| `device_review_panel` | 10 | 1 | Same removal. Some devices could sit in two panels |
| `device_type_for_clearance` | 30 | 1 | Near twins of the right type stood among the options: now left out. Products that share no word with their type are left out |
| `device_cleared_within_90_days` | 20 | 6 | A forecast. The device class was removed from the content, because the file holds today's class |
| `cleared_device_later_recalled` | 20 | 10 | A forecast, and hard: the reader did no better than chance. The class was removed here too |
| `device_recall_cause` | 20 | 2 | With seven causes the reader differed on 5 of 10: design, material and process cannot be told apart from the reason. Now five groups. Reasons that use words of another group are left out |
| `recall_record_answer` | 20 | 1 | The first day of the recall could be read from the letter date after the line was removed: such records are left out. Sentences with contact details are removed |
| `device_incident_outcome` | 20 | 1 | At most 25 reports per brand and outcome |
| `device_problem_code` | 20 | 1 | Terms with nearly the same meaning never stand together |
| `incident_report_on_time` | 20 | 0 | Most late reports were very late: more are now near the limit |
| `real_recall_device_identifier` | 10 | 0 | Each sum was worked out by hand |
| `new_drug_application_type` | 30 | 4 | Remarks that the FDA added later are cut. Applications whose class contradicts the earlier approvals shown are left out. A new salt is still hard to see |
| `drug_protection_in_force` | 20 | 0 | The date now falls between two expiries in most items |
| `paediatric_study_waived` | 20 | 3 | A forecast of an agency's judgement |
| `orphan_designation_dropped` | 20 | 7 | A forecast. Many old programmes that stopped still stand in the register, because nobody withdrew them |
| `drug_label_section` | 20 | 1 | Warnings and patient counseling share sentences |
| `claim_vs_medicines_alert` | 20 | 0 | Sentences cut before a year, reference lists and contact lines are left out |
| `pack_total_active_ingredient` | 20 | 0 | Easy to read, needs arithmetic |
| `standard_drug_name_match` | 20 | 0 | One listing had a wrong strength: listings that disagree with the standard name are left out |
| `canada_drug_schedule` | 20 | 0 | The source query took the wrong column for the unit: fixed and fetched again |

Rules changed after some of these readings, so part of the items read are no longer in the set.

Dropped after they were built:

- `pma_change_type` (kind of change to an approved device, 13,694 items). The FDA's own coding was not consistent: the reader differed on 5 of 40. The word rules that removed the doubtful items let a cheap method reach 93%.
- `paediatric_plan_area` (therapeutic area of a plan, 2,249 items). Fair, but the least useful decision, and the limit is 20 families.

Remarks of the gate that stay:

- **No dates** in `device_risk_class`, `device_review_panel`, `standard_drug_name_match` and `canada_drug_schedule`: these tables describe the present and give no date for the field.
- **Fewer than 5,000 items** in `new_drug_application_type`, `paediatric_study_waived`, `orphan_designation_dropped`, `claim_vs_medicines_alert` and `drug_protection_in_force`: that is what the sources hold.
- **"The right option is the longest"** in `drug_protection_in_force`: the options are small numbers of the same length.

## 5. Limits

- 16 of the 20 families use FDA data, so the sector is mostly American.
- The device class, the specialty and the names of types are today's values. A device cleared long ago may have been classed otherwise then.
- `cleared_device_later_recalled`: a recall that names no clearance number is missed. A "no" means "none on record".
- `device_cleared_within_90_days` only holds devices that were cleared. Refused and withdrawn submissions are not public.
- `orphan_designation_dropped`: every item carries the month of the table as its date, so all count as recent. Many of the withdrawals happened years ago, and a model may have read about them. The same holds for older items of the other forecasts.
- `device_incident_outcome` and `device_problem_code` repeat what the reporter chose. Nobody checked it.
- `incident_report_on_time` uses the plain 30-day rule in the question. It leaves out weekends, exemptions, the 5-day report and summary reporting. It is not legal advice.
- `real_recall_device_identifier` has 94 items. The wrong identifiers are printed that way in the published record; the cause of each is not known.
- Classes are balanced. Real rates are given only for `incident_report_on_time`, and those are rates of the sample.
- Incident reports carry only what the FDA de-identified. Reports about minors or with sexual or suicidal content were filtered by word lists, which can miss some. Records with e-mail addresses or direct phone numbers are left out in five families by a pattern. Public phone lines of companies, mostly toll-free, stay in some label passages and recall texts.
- **Names.** A later scan with `instinctbench.private` found a dentist named in an incident report, contact people in some recall notices, and contact people in UK medicine alerts. Those sentences or records are left out, and `device_problem_code`, `recall_record_answer` and `claim_vs_medicines_alert` were rebuilt. The hits that remain are device, brand and place names.

**Added on December 30, 2026, after the models had answered.** `pack_total_active_ingredient`: packs of injections, powders and liquids are left out whose innermost count equals the strength ("54 injection in 1 vial" at 54 mg), because the record then seems to state the strength twice.
