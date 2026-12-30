# Method

[← Back to the dataset card](https://huggingface.co/datasets/naturalinc/instinctbench)

## Reasoning off and on

Claude Haiku 5.5 and GPT-6 Luna answered the same items with reasoning off and on, up to 151 items per family. The rules were fixed before the results were read; q is the false discovery rate over all families.

| Verdict | Rule |
|---|---|
| Reasoning pays | gap of 10 points or more, q below 0.05 |
| Reasoning hurts | gap of -10 points or less, q below 0.05 (1 kinds) |
| Fast is enough | 90% or more with reasoning off |
| Hard for both | below 75% with reasoning on |
| No clear gap | everything else |

## How the models were scored

19,783 test items, up to 40 per family, chosen by hash. A failed call counts as wrong. The threshold behind "usable at 5% error" was chosen on these same items. Response times were measured from one machine and include the network. A model that states the same high probability for every answer has nothing usable.

The verdicts compare two chat models with reasoning off and on. They do not say that a System One model fails where reasoning pays: Jev 1.16 gets 90% or more right in many of those families.

GPT-6 Luna is listed three times. With reasoning on and off it is a chat model that writes its answer and a probability. "One step" is the same model name through OpenAI's Decisions API, which writes no text and returns a probability for every option. It refused 120 of the leaderboard items, and those count as wrong.

The models were run from December 27 to December 30, 2026, at the prices charged then. Most Claude answers came from the batch API, and the table shows the ordinary price. Response times of the Claude models come from a random sample of several hundred items that were asked live. The Jev 1.16 price is an introductory $0.021 per million input tokens. It becomes $0.042 on January 1, 2027, which doubles its cost per 1,000 decisions.

## The `real_errors` set

The `real_errors` config holds published records that do not add up or that misstate a rule, and correct records paired with some of them. It is for evaluation only.

- Balance sheets that do not balance and nonprofit returns that do not add up, exactly as filed. Each is paired with a filing that does.
- Filings whose figures do not add up. The answer is the one term that a later filing of the same company reports with a different value, which makes the identity hold. Each item's evidence names that filing, its date, the tag and both values. It shows which term the company changed, not that the first value was a mistake. In 485 of the 4,525 the later filing changed many other figures too (`other_figures_changed` is `many`), so the company may have restated its accounts. More than half of them (2,425 of 4,525) are labelled as sign errors. Flipping one sign to make the sum work points to a single term, the labelled one, in 2,365 of those.
- Errors in the published Code of Federal Regulations, each paired with corrected text. Code found them by applying the Federal Register instruction.
- Records of the other sectors that contradict themselves or a rule, exactly as published: hospital cost reports, audit forms, pay reports, ballot counts, barcodes, flood claims, travel claims, water samples, p-values and percentages in papers, and others.
- Texts that a later record corrected: EU law, research papers, college finances, benefit payments, and code with a bug that the project found later.

**What "checked" means here.** The code checks cover every item. The regulation errors were also reviewed by AI systems. The AI agents that built the set read samples of each kind, seeing the answers. No panel of experts has read this set. In most kinds the error is certain but its cause is not: the record may be wrong, or the form it was entered in.

## Splits

A hash of the source document or entity decides the split. Some kinds split by issuer, position or fund, so items whose document is also in a later split are then removed from train and validation. No SEC filing, Federal Register document, Federal Reserve release, National Science Foundation award or numbered small business award sits in two splits, and neither does a text of more than 500 characters that is the same apart from its numbers and punctuation. Shorter texts are not checked this way. Different documents about the same company, fund or lender can. Version 0.1.0 did not do this: in five kinds most test items shared a filing with a training item. One test item whose answer was wrong is gone (`short_interest_percent_check-bc3baac5254c`). It was never scored. The other test items are the same in both versions, so scores of models that were not trained on this dataset do not change. Generated items from documents in the real-error set, from the later filings that settle its answers and from the regulation sections it cites are removed from train and validation. The build fails if a split key, one of these documents or a repeated text is in two splits, if the same content and options appear in train and test, or if a label is not among the options.

## Next to earlier benchmarks

| Benchmark | Released size | Covers |
|---|---|---|
| **InstinctBench** | 6,068,632 decisions | 20 sectors of professional work, 495 kinds |
| [jev-decisions-v1](https://huggingface.co/datasets/samatv256/jev-decisions-v1) | 11,978,080 records | Steps of AI agents, made for training; 354,635 are test records |
| [tasksource-jev-typed-decisions](https://huggingface.co/datasets/tasksource/tasksource-jev-typed-decisions) | 6.31 million rows | General: 754 text tasks from public research datasets, also images, made for training; 77,087 are test rows |
| [Typed Decisions for Cybersecurity](https://huggingface.co/datasets/ericlewis/cybersec-typed-decisions) | 6,259,789 decisions | Security, 16 sets, 1,452,257 records; 72,711 are test records |
| [Muhakeme](https://huggingface.co/datasets/Sengil/muhakeme-tr-banking-decisions) | 1,126,177 questions | Finance: Turkish banking, made for training; 3,642 are test questions |
| [Social Routing Bench](https://huggingface.co/datasets/sonrayll/social-routing-bench) | 949,206 evaluation instances | General: which subreddit a post belongs to |
| [OmniDecisionBench](https://arxiv.org/abs/2611.28924) | 192,975 records | General, with images |
| [EnvLoop Financial Decision Bench](https://huggingface.co/datasets/EnvLoop/financial-decision-bench) | 176,400 rows | Finance: 58,800 cases, each in three languages |
| [XDecideBench](https://arxiv.org/abs/2611.01370) | 153,875 questions | General, 122 languages |
| [LDM Decision Bench](https://huggingface.co/datasets/esube-ai/LDM-Bench) | 137,294 public rows | 34 job categories, 161 tasks, also images, audio and video; 40 models; 99,087 more rows are private |
| [System1-Arena](https://arxiv.org/abs/2610.21244) | 92,125 questions | General, 105 tasks; also 138 interactive environments and 30 models |
| [JevFinBench](https://arxiv.org/abs/2612.07148) | 43,264 questions | Financial risk, 30 tasks; also 4,000 cases unlike the training data |
| [MMDM](https://arxiv.org/abs/2611.14309) | 5,448 questions | General, 16 categories |
| [FinDecisionMark](https://h2o.ai/blog/2026/findecisionmark) | 2,605 private questions | Finance; scores 27 models |
| [TypedBench](https://arxiv.org/abs/2610.11392) | seven generators | General, templated tasks |

These are the benchmarks and large collections for System One models that we could find on December 30, 2026. Collections without a test split are left out. "Broadest" counts kinds of decision taken from professional work: 495 here, and 161 tasks in the next, LDM Decision Bench, which covers more kinds of media and more models. InstinctBench is not the largest collection: jev-decisions-v1, tasksource-jev-typed-decisions and Typed Decisions for Cybersecurity have more rows, Social Routing Bench has more test instances, and tasksource-jev-typed-decisions has more tasks, taken from general research datasets. Of our 6,068,632 decisions, 4,762,298 are for training and 706,986 are for testing.

System1-Arena asks a similar question across general tasks, and covers more models and interactive work. InstinctBench uses published records from professional work, and states the origin of every answer.

## Known limits

- Classes were balanced before items with shared documents were removed, so some training sets are uneven: `fund_holding_asset_class` keeps 47 training items labelled as loans. Error rates and thresholds measured here do not carry over to a stream where one answer is rare. Check a threshold on your own data.
- A publisher's label is what the publisher filed. It is sometimes wrong or debatable: recall severity, audit findings and accident classes include cases where a careful reader would disagree.
- Some families can be solved exactly by a few lines of code. They are here to measure whether a model can, not to suggest it should.
- In the injected-error families changed numbers are drawn from the passage or nearby values. In `claim_vs_prospectus` a trained word model reaches 60%, because round legal numbers are more often the true ones. In the six `claim_vs_*` families, answering yes only when the statement appears word for word in the passage is right 68% to 91% of the time.
- Filed figures are rounded. In the kinds that ask whether filed totals hold, a small gap counts as holding: up to $2 in most kinds, one part in ten million for large company figures, and $1,000 in `bank_balance_sheet_check`, whose figures are in thousands of dollars. Where a ratio falls exactly between two roundings, either is accepted as right.
- Some records tell the outcome. About half of the fatal cases in `mine_injury_severity` mention the death, and 13 recalls were classified on or before the day the recall started. Read "later record" there as the final record, not as a forecast.
- When a model named an answer but gave it a probability below chance, the scorer reads that as the probability of the other side. This moves the calibration error of a model by at most 0.002.
- The code that picks the wrong names in `entity_other_name_match` gave different picks on each run until version 0.2.0. The released items are from the first run, so a rebuild gives other items for that family.
- Public records may be in a model's training data. Company names are shown where the task needs them.
- About 40 items per family on the leaderboard gives an interval of roughly 15 points either way for one family. Use the wider test split to compare models on one family.
- Mostly US records, in English. `france_recall_category` is in French and part of `curriculum_aim_builds_on` and `curriculum_aim_year` in Norwegian. `translation_matches` pairs languages, and a few other kinds hold single texts in other languages.

## Limits of the other sectors

- No expert in any of these fields has read the items. The AI agent that built a sector read samples of every kind, and a second reading of two items of each kind was done before the sectors were joined. One wrong reading of a source field was found that way and put right, in `trademark_disclaimer`.
- The models' answers helped to find faulty items, but never became an answer. Where the two strongest models agreed with each other, and were sure, against the answer given, the items were read against their evidence: all of them in the kinds that code computed, altered or took from real errors, and up to three of a kind in part of the others. Eighteen kinds had faulty items. Their rules were corrected and the kinds built again: `plan_benefit_statement`, `plan_cost_lookup`, `pack_total_active_ingredient`, `meeting_invite_check`, `patent_claim_reference`, `recall_covers_vehicle`, `setting_passes_audit`, `crash_form_check`, `questioned_cost_amount`, `real_percent_error`, `conclusion_agrees`, `real_net_contents_mismatch`, `real_typo_in_text`, `real_spec_unit_mismatch`, `real_specimen_coordinate_error`, `claim_presented_date`, `listing_answers_question` and `flight_times_wrong_entry`. Faulty items that no model disagreed with would not have been found this way.
- In 18 kinds a cheap method, trained on the training items, is right 90% of the time or more: `support_case_type` (96%), `unsafe_product_risk` (96%), `unsafe_product_category` (95%), `rental_building_audit_tier` (94%), `retraction_reason` (94%), `la_permit_type` (94%), `breach_type` (94%), `union_election_tally` (94%), `denied_claim_treatment_type` (93%), `study_evidence_tier` (92%), `rule_code_title` (92%), `truck_out_of_service` (92%), `political_ad_report_on_time` (92%), `drug_label_section` (92%), `kitchen_closed_by_inspector` (91%), `principal_diagnosis_edit` (91%), `migration_before_or_after_deploy` (91%), `document_kind` (90%). A model can pass there on surface words or simple comparisons.
- Some answers are one official's judgement, and another official might have judged otherwise: the risk level of unsafe products, accident causes, priorities of software issues, referee verdicts, and why a request was closed.
- Forecasts such as `hospital_discharge_destination`, `ambulance_call_outcome` and `civil_case_ending` are made from a few recorded facts. Nobody could get them all right.
- `support_case_type` and `support_next_step` use chats between paid role players, not real customers.
- Most medicine and device records come from the US Food and Drug Administration, and most courts, inspectors and agencies here are American or British.
- The records of the other sectors were checked for names of private people by code. Its lists come from the US census, so it misses names that are rare there.
- Each sector has a note with its sources, what was left out and why, and its own limits: [Accounting, audit & tax](https://github.com/naturalintell/instinctbench/blob/main/docs/research/accounting.md), [Agriculture, food & restaurants](https://github.com/naturalintell/instinctbench/blob/main/docs/research/agriculture-food.md), [Construction, engineering & real estate](https://github.com/naturalintell/instinctbench/blob/main/docs/research/construction-real-estate.md), [Cybersecurity](https://github.com/naturalintell/instinctbench/blob/main/docs/research/cybersecurity.md), [Education](https://github.com/naturalintell/instinctbench/blob/main/docs/research/education.md), [Energy, utilities, mining & environment](https://github.com/naturalintell/instinctbench/blob/main/docs/research/energy-environment.md), [Healthcare](https://github.com/naturalintell/instinctbench/blob/main/docs/research/healthcare.md), [Hiring, workplace & labor](https://github.com/naturalintell/instinctbench/blob/main/docs/research/hr-labor.md), [Insurance](https://github.com/naturalintell/instinctbench/blob/main/docs/research/insurance.md), [Legal services & courts](https://github.com/naturalintell/instinctbench/blob/main/docs/research/legal.md), [Manufacturing & product safety](https://github.com/naturalintell/instinctbench/blob/main/docs/research/manufacturing.md), [Media, advertising & telecom](https://github.com/naturalintell/instinctbench/blob/main/docs/research/media-telecom.md), [Customer service & office support](https://github.com/naturalintell/instinctbench/blob/main/docs/research/office-support.md), [Medicines & medical devices](https://github.com/naturalintell/instinctbench/blob/main/docs/research/pharma-devices.md), [Government & public services](https://github.com/naturalintell/instinctbench/blob/main/docs/research/public-administration.md), [Retail, wholesale & e-commerce](https://github.com/naturalintell/instinctbench/blob/main/docs/research/retail-wholesale.md), [Science & research](https://github.com/naturalintell/instinctbench/blob/main/docs/research/science-research.md), [Software engineering](https://github.com/naturalintell/instinctbench/blob/main/docs/research/software.md), [Transport, customs & logistics](https://github.com/naturalintell/instinctbench/blob/main/docs/research/transport-logistics.md).
