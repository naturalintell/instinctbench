# Insurance: research note

Sector `insurance`, NAICS 524. Written on 30 December 2026. The survey, the choice of sources, the rules and the reading were done by an AI system (Claude). No model wrote, chose or corrected a label.

**22 families in 8 areas, 367,796 items, 15 sources.**

| Area | Family | Origin of the answer | Demand | Items | Test items | Cheap method | Commonest | Since July 2026 |
|---|---|---|---|---:|---:|---:|---:|---:|
| Health claims & medical necessity | `denied_claim_overturned` | later record | forecast | 24,000 | 2,438 | 62% | 51% | 0 |
| Health claims & medical necessity | `denied_claim_treatment_type` | publisher field | classify | 15,315 | 1,509 | 93% | 21% | 0 |
| Health claims & medical necessity | `appeal_reasoning_direction` | publisher field | read | 20,096 | 1,971 | 88% | 50% | 0 |
| Health claims & medical necessity | `medicare_claim_improper` | later record | forecast | 24,000 | 3,778 | 62% | 54% | 1,513 |
| Health claims & medical necessity | `billing_code_description` | publisher field | match | 8,041 | 572 | 72% | 24% | 192 |
| Health plans & cost sharing | `member_cost_share` | arithmetic | compute | 21,012 | 2,547 | 21% | 21% | 2,661 |
| Health plans & cost sharing | `plan_benefit_statement` | injected error | verify | 17,682 | 1,936 | 58% | 51% | 5,300 |
| Health plans & cost sharing | `plan_cost_lookup` | injected error | read | 14,261 | 1,508 | 22% | 22% | 4,206 |
| Workers' compensation | `work_injury_nature` | publisher field | classify | 22,544 | 2,308 | 86% | 15% | 303 |
| Workers' compensation | `work_injury_cause` | publisher field | classify | 19,680 | 1,941 | 78% | 10% | 322 |
| Workers' compensation | `comp_weekly_benefit` | arithmetic | compute | 24,000 | 2,396 | 20% | 20% | 114 |
| Property & flood claims | `flood_claim_paid` | later record | forecast | 24,000 | 2,317 | 72% | 52% | 244 |
| Property & flood claims | `flood_building_payment` | arithmetic | compute | 24,000 | 2,363 | 21% | 21% | 216 |
| Property & flood claims | `flood_claim_dates_conflict` | arithmetic (real errors) | compute | 3,000 | 296 | 50% | 50% | 11 |
| Motor claims | `vehicle_movement_before_crash` | publisher field | read | 14,937 | 1,590 | 77% | 41% | 0 |
| Motor claims | `crash_form_check` | injected error | verify | 4,626 | 478 | 54% | 54% | 0 |
| Motor claims | `crash_worst_injury` | later record | forecast | 11,579 | 1,213 | 51% | 31% | 1,924 |
| Underwriting & pricing | `household_premium` | arithmetic | compute | 16,090 | 1,197 | 22% | 22% | 5,091 |
| Underwriting & pricing | `flood_building_rating_era` | arithmetic | compute | 24,000 | 2,396 | 88% | 50% | 0 |
| Policy wording | `policy_wording_meaning` | injected error | verify | 6,038 | 647 | 55% | 51% | 180 |
| Complaints & market conduct | `insurance_complaint_moved_insurer` | later record | forecast | 24,000 | 2,403 | 63% | 51% | 3,152 |
| Complaints & market conduct | `premium_rebate_owed` | arithmetic | compute | 4,895 | 500 | 46% | 24% | 0 |

"Cheap method" is the best of the simple baselines in `insurance.baselines.json`. "Commonest" is the share of the commonest answer in the same test items. "Since July 2026" counts items whose record is dated July 2026 or later (see Dates).

# 1. Existing benchmarks

**How to read this.** READ = I opened the paper, card or official page and read at least the parts used here (not always the full paper). SAW = only a search snippet, a listing or a third-party mention. "not found" = I could not confirm it. A "record" label is an outcome or code that an agency, insurer or ombudsman published in the course of its work. Labels made by code from a model-written case are counted as model/rule, not as record.

## 1.1 What matters most for a benchmark where no model and no crowd worker may write a label

- **Most claim-decision benchmarks of 2025-2026 use model-written cases, model-derived rules or model-repaired keys**: InsClaimBench, InsLogicBench, ClaimsBench, InsQABench (most of it), ActuBench and several Hugging Face prior-authorisation sets.
- **LegalBench's insurance task has crowd labels** (Prolific votes), so it fails the rule.
- **Sets whose outcome comes from a record**: California IMR (and New York appeals inside HICRIC), Korean dispute mediation, Indian ombudsman awards, OSHA injury codes, NHTSA CISS crash codes, NFIP and pricing tables. Extraction still matters: HICRIC adds model pseudo-labels, and the Indian set reads verdicts with regular expressions.
- **HICRIC is the closest benchmark, and it shares a source with this sector.** Three families here (`denied_claim_overturned`, `denied_claim_treatment_type`, `appeal_reasoning_direction`) and HICRIC start from the same California reviews. In HICRIC a model marked the background part of each text and the "insufficient" cases. Here the recorded determination or category is the only label, fixed rules cut the text, and split decisions are left out. HICRIC also has New York appeals, which sit behind a bot check today. A model trained on HICRIC has seen many of these cases, so its score on the three families says less.
- **System One models have already been tested near this area**: OIICS injury coding (Jev), LegalBench insurance (8 models), JevFinBench claim prediction, Persian/English insurance QA routing, Texas crash narratives (Jev). A claim to be the first test of such models on insurance would be wrong.
- **Not found**: a public, record-labelled, one-step test of policy-wording coverage; workers' compensation claims with WCIO codes; reservation of rights, subrogation, or complaint-reason coding. "Not found" means my searches did not surface one, not that none exists.

## 1.2 Table

### A. Insurance knowledge, exams and question answering

| Name | Link | Year | Size | What it asks | Who made the labels | Licence | Main weakness for one-step decisions | Status |
|---|---|---|---|---|---|---|---|---|
| InsuranceQA (Feng et al.) | [repo](https://github.com/shuzi/insuranceQA), [paper](https://arxiv.org/abs/1508.01585) | 2015 | V2: 12,889 train / 2,000 valid / 2,000 test questions; 27,413 answers | Pick the right answer from a pool | Expert (answers by insurance professionals); wrong candidates retrieved by a search engine | "as is and for research purpose only"; no standard licence | Ranks advice text; no case, no decision | READ (repo) |
| InsQABench | [paper](https://arxiv.org/abs/2501.10943), [repo](https://github.com/HaileyFamo/InsQABench) | 2025 | 10k common-sense training samples, 990 test; 25k products in the database task | Chinese common-sense, product-database and clause QA | Mostly model (GPT-3.5, Gemini), with some expert-written pairs and human review | Apache-2.0 (repo) | Free text; model-written answers | READ |
| INSEva (Ant Group) | [paper](https://arxiv.org/abs/2509.04455) | 2025 | 38,704 | Chinese insurance knowledge, reasoning, service, compliance | Exam keys and authoritative sources, plus model augmentation, checked by 10 experts (kappa 0.87) | not found | Model-touched items; LLM judges on open tasks; public data not found | READ |
| CUFEInse v3.0 | [repo](https://github.com/CUFEInse/CUFEInse), [data](https://huggingface.co/datasets/CUFEInse/CUFEInse), [v1 paper](https://arxiv.org/abs/2511.07794) | 2025; v3.0 Nov 2026 | 22,073 (v1: 14,430); 3,841 public across versions | Chinese insurance theory, products, claims, underwriting, 1,740 multimodal | Expert (faculty, actuaries, compliance staff), four-level review | Code Apache-2.0; data CC BY 4.0 | Exam style, Chinese; full set by application only | READ |
| ActuBench | [paper](https://arxiv.org/abs/2604.20273), [site](https://actubench.de/en/) | 2026 | 100 multiple-choice + 100 open | Actuarial knowledge and reasoning | Model (LLM agents write and verify) | not found (paper CC BY 4.0) | Model labels; actuarial, not claims | READ (abstract) |
| INS-ActBench (Fudan) | [paper](https://arxiv.org/abs/2607.24273), [repo](https://github.com/FDU-INS/INS-ActBench) | 2026 | 12,050 (9,749 knowledge, 1,149 case, 1,152 practice) | Actuarial exams of 16 associations | Exam key, reformatted and expert-verified | none stated in repo | Exam recall and calculation; contamination risk | READ |
| AEPC-QA (Quebec) | [paper](https://arxiv.org/abs/2603.07825) | 2026 | 807 multiple-choice | Quebec licensing-handbook questions | Exam key (regulator handbooks) | Private because of copyright | Not public; knowledge, not cases | READ |
| Graph evidence retrieval and System 1 decisions | [paper](https://arxiv.org/abs/2612.15075) | Dec 2026 | 400 questions; 20+ Iranian regulations, 67 Singapore wordings | Insurance QA, including coverage and exclusion questions | Half human-written, half AI-generated; keys checked against sources | not found | System One models route and rerank; they do not take the coverage decision. Half the questions are AI-written | READ (first part) |
| CFinBench; FinGAIA | [CFinBench](https://arxiv.org/abs/2407.02301), [FinGAIA](https://arxiv.org/abs/2507.17186) | 2024; 2025 | not found | Chinese finance with some insurance | not found | not found | General finance; small insurance share | SAW |

### B. Coverage, claims and disputes

| Name | Link | Year | Size | What it asks | Who made the labels | Licence | Main weakness for one-step decisions | Status |
|---|---|---|---|---|---|---|---|---|
| LegalBench insurance_policy_interpretation | [task](https://github.com/HazyResearch/legalbench/tree/main/tasks/insurance_policy_interpretation) | 2023 | 138 | Policy + claim: covered, not covered, ambiguous | **Crowd** (Prolific votes; "ambiguous" when votes are not clear) | CC BY 4.0 | Lay opinion, not legal coverage; small | READ |
| System One models on regulated text (reuses LegalBench) | [paper](https://arxiv.org/abs/2612.22646), [repo](https://github.com/shaman-narayanasamy/system-one-eval) | Dec 2026 | 74 insurance items of 13 datasets | 8 System One models, one-call answers | Crowd (inherited) | not found | **Direct prior art**; tiny sample, crowd labels | READ |
| InsLogicBench (Fudan / Ant) | [paper](https://aclanthology.org/2026.acl-long.1035/), [repo](https://github.com/lius64909-prog/InsLogicBench) | 2026 | 110 Chinese policies; number of questions not found | Is the claim paid, and why | Model parses clauses and writes questions; truth computed by logic; 3 experts checked 200 (kappa 0.81) | Apache-2.0 | Labels depend on model-parsed clauses | READ |
| InsClaimBench (Fudan) | [paper](https://arxiv.org/abs/2610.09671) | Oct 2026 | 3,780 cases; 86,656 rule judgments | Motor, property, health: rules, payout decision, amount | Rules by experts and LLMs; cases by GPT-5.6-sol; key by formula; 4 experts reviewed about 10% | not found (paper CC BY 4.0) | Synthetic; best payout-decision accuracy 80.19%; release not found | READ |
| ClaimsBench (Taktile Labs) | [site](https://labs.taktile.com/benchmarks/claimsbench) | Nov 2026 | 660 German + 600 US health claims | 4-way decision and amount against the contract | Claims by models; key by code, then repaired by judge models (18% of German, 7% of US keys replaced); expert reviewed 107 | not found | Model hand in the key; synthetic; download not found | READ |
| Claim-Bench | [site](https://claim-bench.com/) | Dec 2026 | not found | US workers' compensation claim agent | not found (simulated cases, expert reserve range) | not found | Long agent task; hidden answers | READ |
| Insurance Agent Benchmark (Cooper Labs) | [site](https://www.askcooper.ai/labs/insurance-agent-benchmark) | Sep 2026 | 166 commercial-lines documents, 11 tracks | Document reading and comparison | Expert (insurance professionals); LLM judge scores | Private corpus | Vendor comparison; not decisions; cannot be reproduced | READ |
| InsureBench (Huzzle Labs) | [site](https://www.insurebench.com/) | 2026 | not found | Underwriting and claims against a "recorded outcome" | Record plus practitioners (site's claim) | not found | Scores pending; nothing to check yet. Worth watching: same idea of recorded outcomes | READ |
| Insurbench (Skisquaw) | [repo](https://github.com/Skisquaw/insurbench) | Oct 2026 | Withheld | Email sorting, extraction, browser tasks | "Consensus agreement"; who is not found | not found | Private corpus | READ |
| Evergreen insurance agency | [repo](https://github.com/tvaroska/insurance-agency) | Dec 2026 | 259 tasks, 20 workflows | Agent in a simulated P&C agency | Author-made; graded by database state | Apache-2.0 | Multi-step, synthetic | READ |
| Oak Bench | [repo](https://github.com/cuga-project/oak-bench) | not found | not found | Health-insurance API agent tasks | not found | Unclear (NOASSERTION) | Tool use, not judgment | READ |
| insurance-ai-reliability-benchmark | [data](https://huggingface.co/datasets/pashas/insurance-ai-reliability-benchmark) | Feb 2026 | 510 scenarios | 4 routing decisions | not found | Apache-2.0 | Label origin not stated | READ |
| Life-insurance gap and overlap | [paper](https://arxiv.org/abs/2604.10853), [repo](https://github.com/brains-group/gap_and_overlap_analysis_insurance_contract_benchmark) | 2026 | 10 simplified contracts, 58 scenarios | Does a contract respond to a scenario | Rule (query over an ontology); contracts reviewed by an expert | not found | Very small; simplified contracts | READ (abstract) |
| Computable contracts (Kant et al.) | [paper](https://arxiv.org/abs/2502.17638) | 2025 | 9 claims, one simplified policy | Coverage answer with and without logic code | not found | not found | Too small to score | SAW |
| Korean insurance disputes | [paper](https://arxiv.org/abs/2401.14654) | 2024 | 473 (287 for customer, 186 for insurer) | Predict the mediation result from facts and claims | **Record** (Financial Supervisory Service and Korea Consumer Agency); authors mapped it to two classes | CC BY-NC-SA 4.0 (paper) | Small, Korean, mixed results dropped; download not found | READ |
| Indian Insurance Ombudsman awards (Bima Sahayak) | [data](https://huggingface.co/datasets/dakshchpra12/bima-sahayak-ombudsman-awards) | Nov 2026 | 15,305 awards, 2003-2023; outcome unknown for about 42% | Outcome, denial grounds, clauses | **Record** verdict, read by regular expressions, no human check | **None granted; research use only** | Award text states the outcome; unredacted personal data; 208 unsplit files; grounds are only "mentioned" | READ |
| Ombudsman-decisions | [data](https://huggingface.co/datasets/Hanrakio/Ombudsman-decisions) | 2026 | Monthly files, 2013-04 to 2026-08; rows not found | not found | not found (which ombudsman not confirmed) | not found | Gated; not opened | SAW (listing) |
| Small synthetic sets | [motor claims](https://huggingface.co/datasets/bdr-ai-org/insurance-motor-claims-decision-v1), [Japanese documents](https://huggingface.co/datasets/cvusk/japanese-insurance-document-understanding), [Strata](https://huggingface.co/datasets/NikolaiSachok/strata-insurance-corpus) | 2025-2026 | 800; 5,085 QA; 671 questions | Claim decision; document QA; retrieval | Rule; model (Claude); by construction | MIT; CC BY 4.0; CC BY 4.0 | Synthetic; a model reads back a rule or another model | READ |

### C. Underwriting and multimodal

| Name | Link | Year | Size | What it asks | Who made the labels | Licence | Main weakness for one-step decisions | Status |
|---|---|---|---|---|---|---|---|---|
| UNDERWRITE / SnorkelUnderwrite | [paper](https://arxiv.org/abs/2602.00456), [sample](https://huggingface.co/datasets/snorkelai/Multi-Turn-Insurance-Underwriting) | 2025-2026 | 380 public traces | Appetite, products, limits, small-business eligibility, deductibles, NAICS class | Expert-validated (CPCU) over synthetic companies; LLM judge scores | Apache-2.0 (sample) | Multi-turn agent; invented firms and rules. Its six task types map well to real decisions | READ |
| INS-MMBench | [paper](https://arxiv.org/abs/2406.09105), [data](https://huggingface.co/datasets/FDU-INS/INS-MMBench) | 2024; ICCV 2025 | 12,052 images, 10,372 questions | Motor, property, health, farm images | Inherited from public image sets; questions by experts; GPT-4o wrote some wrong options | Apache-2.0 on HF; image rights mixed | Mostly perception | READ |
| AgentDS-Insurance | [paper](https://arxiv.org/abs/2603.19005), [data](https://huggingface.co/datasets/lainmn/AgentDS-Insurance) | 2026 | 3 challenges; rows not found | Claim complexity, pricing, fraud modelling | Synthetic generator | CC BY-NC-SA 4.0 | Tests model building, not judgment | READ |
| CarDD | [site](https://cardd-ustc.github.io), [paper](https://arxiv.org/abs/2211.00945) | 2022 | 4,000 images, 9,000+ instances, 6 damage types | Find and classify damage | Human annotators | Research only, signed form, no redistribution | Images; no repair or coverage decision | READ (paper, part) |
| Car parts and damage | [data](https://huggingface.co/datasets/DrBimmer/car-parts-and-damage-dataset) | not found | 1,812 images, 24,851 polygons | Segment parts and damage | Manual; by whom not found | MIT | Images only | READ |

### D. Health insurance: prior authorisation, necessity, denials, appeals

| Name | Link | Year | Size | What it asks | Who made the labels | Licence | Main weakness for one-step decisions | Status |
|---|---|---|---|---|---|---|---|---|
| **HICRIC / imr-appeals** | [paper](https://arxiv.org/abs/2508.03718), [data](https://huggingface.co/datasets/Persius/imr-appeals), [repo](https://github.com/TPAFS/hicric) | 2024-2025 | 64,067 train / 9,920 test | Case background: upheld, overturned, insufficient. **Uses California IMR (DMHC and CDI) and New York external appeals** | **Record** for the outcome; **model** pseudo-labels for the background span and "insufficient" (trained on about 1,000 author annotations) | Data CC BY-SA 4.0; code Apache-2.0 | Authors say summaries are not enough to adjudicate; duplicates and leakage | READ |
| imr-appeals-cleaned | [data](https://huggingface.co/datasets/utcompliance1/imr-appeals-cleaned) | Sep 2026 | 60,096 train / 9,846 test | Same | Same, filtered | none stated | Reports 2,769 exact duplicates dropped and 1,276 rows quarantined, so the parent set needs care | READ |
| california-imr-outcomes | [data](https://huggingface.co/datasets/theery/california-imr-outcomes), [state source](https://catalog.data.gov/dataset/independent-medical-review-imr-determinations-trend) | Nov-Dec 2026 | 42,710 decisions, 2001-2026 | Overturned or upheld | **Record** (state DMHC) | CalHHS terms + CC BY 4.0 | A data release, not a benchmark; findings text states the outcome | READ |
| IMR analysis (Brasoveanu et al.) | [paper](https://ceur-ws.org/Vol-2657/paper1.pdf) | 2020 | 26,361 | Predict upheld or overturned | **Record** (DMHC) | CC BY 4.0 (paper) | Same leakage risk; argues the reviews are perfunctory | READ |
| K-NHIB | [repo](https://github.com/seo-see/K-NHIB), [paper](https://www.jmir.org/2026/1/e95877) | 2026 | 222 cases, 74 regimens | Cancer drug: eligible, ineligible, undeterminable | Built from public criteria; checked by 3 gynaecologic-oncology experts and a review nurse (abstract); who set the key not found | Data CC BY 4.0; code MIT | Constructed. Closest in format to a one-step decision | READ (repo); SAW (paper) |
| PA-RA-Bench | [paper](https://www.jmcp.org/doi/10.18553/jmcp.2027.33.1.19) | Dec 2026 | 100 cases (57 approve, 43 deny) | Rheumatoid arthritis drug authorisation | **Expert**: pharmacist-written cases, several pharmacists decide (kappa 0.698 and 0.747) | not found | Synthetic, one policy, small; experts disagree in part | SAW |
| AuthBench (GLP-1) | [repo](https://github.com/abhisat16/authbench) | Dec 2026 | 299 published case notes, 17 checks | GLP-1 authorisation | not found | Labels not yet released; note source CC BY-NC-SA 4.0 | Working paper; rules matched the best free LLMs (92.7% vs 92.5% per check) | READ (repo) |
| chi-Bench | [paper](https://arxiv.org/abs/2605.16679), [repo](https://github.com/actava-ai/chi-bench) | 2026 | 75 tasks, 25 of them payer review | Long payer, provider and care-management workflows | Model-built cases; human walkthrough is the key, checked by a clinician and authors | Apache-2.0 | Long agent task; only 25 payer decisions | READ |
| HealthAdminBench (Stanford) | [paper](https://arxiv.org/abs/2604.09937), [repo](https://github.com/som-shahlab/health-admin-bench) | 2026 | 135 tasks, 1,698 checks | Computer use: authorisation, appeals, equipment orders | Expert-designed, synthetic patients | Apache-2.0 | Tests clicking through portals | READ |
| HealthOpsBench (Kairos) | [paper](https://arxiv.org/abs/2612.06078) | Dec 2026 | 40 tasks | Authorisation, claim and referral work on de-identified records | Expert (revenue-cycle staff) | not found | Small; agent; release not found | READ |
| BABA-Bench | [paper](https://arxiv.org/abs/2610.41076) | Oct 2026 | 47 worlds | Benefit advocacy from real cases | Model draft, expert final | not found (paper CC BY 4.0) | Model drafts the label; long task | READ |
| INSURE-Dial | [paper](https://arxiv.org/abs/2602.18448) | 2026 | 50 real calls + 1,000 synthetic | Phases and compliance in benefit-verification calls | Expert-trained annotators (real, kappa 0.95); program check (synthetic) | not found | Gated; call auditing, not claims | READ |
| DenialBench | [data](https://huggingface.co/datasets/alexablaze559/denialbench) | 2026 | 2,520 tasks, 400 public | Denial handling | Rule, on synthetic cases | Apache-2.0 | Vendor-made, synthetic | READ |
| PriorAuthBench and similar | [PriorAuthBench](https://huggingface.co/datasets/heartandkarma/prior-auth-claims-eval-200-sample), [curated-600](https://huggingface.co/datasets/StarsMakeGalaxy/healthcare-prior-auth-curated-600), [necessity reviews](https://huggingface.co/datasets/AniketAsla/adaption-medical-necessity-reviews) | 2026 | 200 free of 1,524; 600; 35,976 | Authorisation verdicts and rationales | Synthetic or model-processed | Apache-2.0; Apache-2.0; none stated | Model text and model labels | READ |
| ReMedE denial task (NYU); Deep Claim | [ReMedE](https://arxiv.org/abs/2511.13703), [Deep Claim](https://arxiv.org/abs/2007.06229) | 2025; 2020 | not found | Predict the payer's response | **Record** (real claim outcomes) | Private data | Not public | READ (parts) |
| Vals MedCode | [site](https://www.vals.ai/benchmarks/medcode), [data](https://huggingface.co/datasets/vals-ai/medcode) | 2026 | 2,755 inpatient records | Assign ICD-10-CM codes | not found | not found | Hospital billing, not an insurer decision | READ (card) |

### E. Injury and crash coding

| Name | Link | Year | Size | What it asks | Who made the labels | Licence | Main weakness for one-step decisions | Status |
|---|---|---|---|---|---|---|---|---|
| **OIICS 3.0 injury coding (Gydeai)** | [data](https://huggingface.co/datasets/Gydeai/oiics-3.0-injury-coding-bench) | Dec 2026 | 8,131 train / 903 validation / 9,543 test, + 2,000 ITA | Nature, body part, event, source from an injury narrative | **Record** (codes published by OSHA). The 2,000 ITA labels are **model** output (BLS autocoder) | CC0 | **Direct prior art: tests Jev 1.16** (event 50.7%, source 38.1%). In 100 hand-checked disagreements, 16 labels relied on facts not in the text | READ |
| NIOSH injury coding competition | [data](https://huggingface.co/datasets/mayerantoine/injury-narrative-coding), [repo](https://github.com/NASA-Tournament-Lab/CDC-NLP-Occ-Injury-Coding) | 2018-2019 | 153,956 train / 75,864 test, 48 codes | Two-digit OIICS event code | Annotators not stated on the card | Apache-2.0 | 48 options; old code version; likely seen in training | READ |
| NEISS | [data](https://huggingface.co/datasets/Layered-Labs/neiss-injury-data) | 2005-2024 | 7,326,429 emergency visits | Diagnosis, body part, product | **Record** (hospital coders) | US public domain | Medical surveillance, not claims | READ |
| CISS crash narratives | [paper](https://arxiv.org/abs/2510.09434), [repo](https://github.com/hiXixi66/PLMs-Crash-Narrative-Analysis) | 2025 | not found | Manner of collision, crash type | **Record** (trained crash investigators) | not found | Authors note some wrong labels; not fault or coverage | READ |
| Arkansas fatal crash narratives | [paper](https://arxiv.org/abs/2607.29064) | Jul 2026 | 5,587 narratives, 4,194 matched | 6 LLMs against official crash codes | **Record** (official codes) | not found | Always choosing the commonest code beat every LLM on raw agreement, so balance the classes | READ (part) |
| Jev on Texas crash narratives | [paper](https://arxiv.org/abs/2610.00213) | Sep 2026 | 5,018,079 narratives | Find crashes involving pregnancy | Human review, blind | not found | **Prior art for Jev on crash text**; one rare flag | READ (abstract) |

I found no benchmark built on NMVCCS, and no public workers' compensation claim set with WCIO codes.

### F. Tables: pricing, claim prediction, fraud, flood

| Name | Link | Year | Size | What it asks | Who made the labels | Licence | Main weakness for one-step decisions | Status |
|---|---|---|---|---|---|---|---|---|
| **JevFinBench / FinJev** | [paper](https://arxiv.org/abs/2612.07148), [data](https://huggingface.co/datasets/dongal/JevFinBench) | Dec 2026 | 31 tasks; 5 claim-prediction tasks and 1 claim-fraud task, 2,000 questions each | Will this policy have a claim; is this claim fraud | **Record** in the source tables; origin of the fraud table not confirmed | Each source keeps its own terms | **Direct prior art**. Forecasts chance events, not a judgment a reader can check; smallest gain of its risk groups on claims (+3.80 AUC points) | READ |
| freMTPL2 | [reference](https://dutangc.github.io/CASdatasets/reference/freMTPL.html) | about 2011-2013 | 677,991 policies | Claim count and cost | **Record** (insurer) | GPL-2 on copies; original not confirmed | Pure pricing; no text | READ (reference page) |
| Porto Seguro Safe Driver | [Kaggle](https://www.kaggle.com/c/porto-seguro-safe-driver-prediction) | 2017 | not found | Claim within a year | **Record** (insurer) | Kaggle competition rules | Hidden feature names; nothing to reason about | SAW |
| Allstate Claims Severity | [Kaggle](https://www.kaggle.com/c/allstate-claims-severity) | 2016 | 188,318 training rows | Claim cost | **Record** (insurer) | Kaggle rules, non-commercial (third-party statement) | Hidden feature names; amount, not decision | SAW |
| insurance_claims (fraud) | [Mendeley](https://data.mendeley.com/datasets/992mh7dk9y/2) | 2023 upload | 1,000 (247 fraud) | Fraud reported, yes or no | not found; uploader says insurers, not verified | not found | Origin doubtful; "reported" is not "proven" | READ (page); size SAW |
| NFIP redacted claims | [FEMA](https://www.fema.gov/openfema-data-page/nfip-redacted-claims-v3), [copy](https://huggingface.co/datasets/claritystorm/fema-nfip-flood-insurance-claims) | data refreshed Nov 2026 | 2,731,064 records (FEMA page) | Paid amounts, cause, building facts | **Record** (FEMA) | US public domain | No narrative and no coverage reasoning; no LLM benchmark on it found | READ |

## 1.3 What practitioners decide again and again

1. **Is this loss covered?** Claims staff ask the same short questions each time: is the person insured, did the loss fall in the policy period, is the cause covered, is the property or injury covered, does an exclusion apply, is there other insurance. [IRMI, The Art and Skill of Analyzing Coverage](https://www.irmi.com/articles/expert-commentary/the-art-and-skill-of-analyzing-coverage)
2. **Accept or deny, on time, and on which clause?** The NAIC model regulation asks for acknowledgement within 15 days, accept or deny within 21 days of proof of loss, and a denial that names the provision relied on. [NAIC Model 902](https://content.naic.org/sites/default/files/model-law-902.pdf)
3. **Pay, reserve, investigate or refer?** Claims work includes checking coverage from forms, settling within authority, adjusting reserves and referring questionable claims. [O*NET, claims adjusters](https://www.onetonline.org/link/summary/13-1031.00)
4. **Is a reservation of rights letter needed?** When coverage may be missing, the adjuster warns the insured and keeps investigating. [Independent Agents, an adjuster's perspective](https://www.independentagent.com/vu_resource/the-claims-handling-process-for-agents-an-adjusters-perspective/)
5. **Is this claim suspicious enough for the special investigation unit?** Flagged claims go to further review; the rest are processed normally. [Triple-I, insurance fraud](https://www.iii.org/article/background-on-insurance-fraud)
6. **Did the injury arise from work?** Frontline workers' compensation staff rank compensability investigation first among the skills that drive outcomes; reserving ranks fifth. [Rising, 2019 benchmarking study](https://www.risingms.com/wp-content/uploads/2019/12/2019WorkCompBenchmarkStudy_Rising.pdf)
7. **Which part, nature and cause code?** Workers' compensation injury reports use three WCIO code tables. [WCIO cause table, Utah copy](https://www.laborcommission.utah.gov/wp-content/uploads/2019/11/WCIO_Cause_Table-1.pdf), [California WCIS](https://www.dir.ca.gov/dwc/wcis/WCIS_tables/Tables1-3/WCIS_Reports-Table1-3.html)
8. **Is it direct physical loss by or from flood, and what does the form limit?** FEMA trains flood adjusters on this insuring agreement, its definitions and limits. [FEMA IS-1104](https://emilms.fema.gov/IS1104/groups/358.html)
9. **Approve, deny or ask for more?** Payers must answer within 72 hours (urgent) or 7 days (standard) and give a specific denial reason. [CMS-0057-F](https://www.cms.gov/newsroom/fact-sheets/cms-interoperability-and-prior-authorization-final-rule-cms-0057-f). California workers' compensation reviewers approve, modify, delay or deny. [8 CCR 9792.9.1](https://www.law.cornell.edu/regulations/california/8-CCR-9792.9.1)
10. **Does the record support the denial, and under which reason?** OIG found that 13% of the prior-authorisation requests and 18% of the payment requests that plans denied met Medicare coverage rules. [HHS OIG](https://oig.hhs.gov/oei/reports/OEI-09-18-00260.asp). In 2023 marketplace plans only about 6% of in-network denial reasons were medical necessity; administrative reasons were 21% and excluded services 14%. [KFF](https://www.kff.org/private-insurance/claims-denials-and-appeals-in-aca-marketplace-plans-in-2023/)
11. **Is this submission in appetite, cleared and worth quoting?** Underwriters in a vendor survey said 1 in 4 submissions fall outside appetite. [Federato 2025](https://www.federato.ai/articles/introducing-the-2025-federato-state-of-underwriting-report). Core tasks include declining excessive risks and adding endorsements or ratings. [O*NET, underwriters](https://www.onetonline.org/link/summary/13-2053.00)
12. **What is this complaint about, and is it upheld?** In 2024, 65.2% of closed US complaints were about claim handling, mostly delays (22.2%) and low settlements (12.2%). [ValuePenguin on NAIC data](https://valuepenguin.com/most-common-insurance-complaints) (Claims Journal prints 62.5%). Ireland's ombudsman publishes decisions by complaint type and outcome. [FSPO](https://fspo.ie/complaint-outcomes/investigation-services/legally-binding-decisions/)

## 1.4 Limits of this survey

- BLS, NHTSA, WCIO and the CMS appeals-guidance PDF refused my requests, and PubMed, JMIR and JMCP did not serve their pages. I did not work around this. Those facts come from other hosts or are marked SAW.
- Gated sets (INSURE-Dial data, Ombudsman-decisions) were not opened, because that needs a login or accepting terms.
- Vendor pages (Taktile, Cooper, Huzzle, Federato, Claim-Bench) describe their own work; I did not check their numbers.
- Licences are as stated by the publisher. Several cover the repository or paper, not clearly the underlying records.
- Names searched without finding a separate public benchmark: "InsuranceBench", "PolicyBench", an insurance-contract NLI corpus, a SARA-like coverage set, an insurance domain in tau-bench, a Vals insurance-claims benchmark, a benchmark on UK or Irish insurance ombudsman decisions.

# 2. Real decisions

The list in the section above ("What practitioners decide again and again") says where each decision comes from. This table says which family stands for it.

| Workflow step | Who takes it | Family |
|---|---|---|
| Look again at a denied claim before the appeal | Utilisation reviewer, appeals nurse | `denied_claim_overturned` |
| Send an appeal to the right clinical reviewer | Appeals intake | `denied_claim_treatment_type` |
| Check that the reasons in a decision letter fit the result | Appeals quality reviewer | `appeal_reasoning_direction` |
| Choose paid claims for a medical record review | Payment integrity analyst | `medicare_claim_improper` |
| Match a billed item to its code | Claims coder | `billing_code_description` |
| Work out what the member owes | Claims examiner, member service | `member_cost_share` |
| Check what a member is told about cover | Member service quality reviewer | `plan_benefit_statement` |
| Answer a member's question about a cost, or say that the summary is silent | Member service | `plan_cost_lookup` |
| Code the cause on a first report | Workers' compensation intake | `work_injury_cause` |
| Code the nature of injury on a first report | Workers' compensation intake | `work_injury_nature` |
| Set the weekly payment on a lost-time claim | Workers' compensation examiner | `comp_weekly_benefit` |
| Send an adjuster or close the claim quickly | Property claims triage | `flood_claim_paid` |
| Work out the payment on an adjusted building claim | Flood adjuster, claims examiner | `flood_building_payment` |
| Stop a record with impossible dates | Claims data quality | `flood_claim_dates_conflict` |
| Record what each driver was doing | Motor claims handler | `vehicle_movement_before_crash` |
| Check the claim form against the account of the crash | Motor claims handler | `crash_form_check` |
| Set a first injury reserve | Motor injury adjuster | `crash_worst_injury` |
| Quote a family health premium | Underwriting or enrolment assistant | `household_premium` |
| Put a building into its rating group | Flood underwriter | `flood_building_rating_era` |
| Check a summary of cover against the wording | Policy wording or compliance reviewer | `policy_wording_meaning` |
| Decide which complaints to look at again | Complaint team | `insurance_complaint_moved_insurer` |
| Check a premium rebate filing | Actuarial or compliance analyst | `premium_rebate_owed` |

**Important decisions that no family covers**

| Decision | Why not |
|---|---|
| Is this loss covered by this private policy? | The policy forms belong to their publishers, and claim files are private. Public court opinions state coverage results, but the label would have to be read out of the text. |
| Does an exclusion apply? Is a reservation of rights letter needed? | Same reason. |
| Is this injury work-related (compensability)? | New York's file mixes "no benefits" with "not compensable". The federal appeals board (ECAB) refused the automated client. |
| Should this claim go to the fraud unit? | No public record with a proven outcome. The common fraud tables have a doubtful origin or are synthetic. |
| Prior authorisation: approve, deny or ask for more | No public request file. The California reviews start after the denial. |
| Is this risk in appetite? Decline, refer or quote? | Insurers do not publish submissions. |
| How large should the reserve be? | Amounts at the first report are not public. `crash_worst_injury` stands in for the severity part only. |
| Who was at fault, and in what share? | The crash investigators do not record fault. |
| Can the insurer recover from a third party (subrogation)? | No public record found. |
| Will this workers' compensation claim turn into lost time? | Built and dropped: the public fields do not settle it (see the reading log). |

# 3. Sources

## Used

| Source key | Publisher and address | Licence | Rows kept | Field that gives the answer |
|---|---|---|---|---|
| `ca-dmhc-independent-medical-review` | California Department of Managed Health Care, [page](https://data.ca.gov/dataset/independent-medical-review-imr-determinations-trend) | [CC BY, changes made](https://data.ca.gov/dataset/independent-medical-review-imr-determinations-trend) | 42,749 | Determination; treatment category |
| `cms-cert-claim-reviews` | Centers for Medicare & Medicaid Services, [page](https://data.cms.gov/quality-of-care/medicare-fee-for-service-comprehensive-error-rate-testing) | [US government work](https://www.cms.gov/about-cms/web-policies-important-links/web-policies) | 955,747 | Review decision of each line |
| `cms-hcpcs-level-ii` | Centers for Medicare & Medicaid Services, [page](https://www.cms.gov/medicare/coding-billing/healthcare-common-procedure-system/quarterly-update) | [US government work](https://www.cms.gov/about-cms/web-policies-important-links/web-policies) | 8,929 | Short and full description of the code |
| `cms-marketplace-plans` | Centers for Medicare & Medicaid Services, [page](https://www.cms.gov/marketplace/resources/data/public-use-files) | [US government work](https://www.cms.gov/about-cms/web-policies-important-links/web-policies) | 163,930 | Deductible, coinsurance, out-of-pocket maximum (rule by code) |
| `cms-marketplace-benefits` | Centers for Medicare & Medicaid Services, [page](https://www.cms.gov/marketplace/resources/data/public-use-files) | [US government work](https://www.cms.gov/about-cms/web-policies-important-links/web-policies) | 328,074 | Copay and coinsurance of each benefit |
| `cms-marketplace-rates` | Centers for Medicare & Medicaid Services, [page](https://www.cms.gov/marketplace/resources/data/public-use-files) | [US government work](https://www.cms.gov/about-cms/web-policies-important-links/web-policies) | 9,455 | Rate by age and tobacco use (rule by code) |
| `cms-medical-loss-ratio-rebates` | Centers for Medicare & Medicaid Services, [page](https://www.cms.gov/marketplace/resources/data/medical-loss-ratio-data-systems-resources) | [US government work](https://www.cms.gov/about-cms/web-policies-important-links/web-policies) | 76,919 | Numerator, denominator, credibility, reported rebate (rule by code) |
| `ny-wcb-assembled-claims` | New York State Workers' Compensation Board, [page](https://data.ny.gov/Government-Finance/Assembled-Workers-Compensation-Claims-Beginning-20/jshw-gkgu) | [OPEN-NY terms of use: free reuse, no attribution required](https://data.ny.gov/download/77gx-ii52/application/pdf) | 262,367 | Wage and accident date (rule by code) |
| `msha-mine-injury-reports` | US Mine Safety and Health Administration, [page](https://arlweb.msha.gov/OpenGovernmentData/OGIMSHA.asp) | [US government work](https://www.dol.gov/general/aboutdol/copyright) | 170,508 | Nature of injury; accident type |
| `openfema-nfip-claims` | FEMA, OpenFEMA, [page](https://www.fema.gov/openfema-data-page/nfip-redacted-claims-v3) | [OpenFEMA terms: statistical use, no re-identification, FEMA does not endorse](https://www.fema.gov/about/openfema/terms-conditions) | 356,000 | Net payments, reason for non-payment, damage, cover, dates |
| `openfema-nfip-policies` | FEMA, OpenFEMA, [page](https://www.fema.gov/openfema-data-page/nfip-redacted-policies-v3) | [OpenFEMA terms: statistical use, no re-identification, FEMA does not endorse](https://www.fema.gov/about/openfema/terms-conditions) | 72,000 | Construction date |
| `openfema-nfip-communities` | FEMA, OpenFEMA, [page](https://www.fema.gov/openfema-data-page/nfip-community-status-book-v1) | [OpenFEMA terms: statistical use, no re-identification, FEMA does not endorse](https://www.fema.gov/about/openfema/terms-conditions) | 25,144 | Date of the community's first rate map |
| `nhtsa-crash-investigation-sampling` | US National Highway Traffic Safety Administration, [page](https://static.nhtsa.gov/nhtsa/downloads/CISS/2022/CISS_2022_CSV_files.zip) | [US government work](https://www.nhtsa.gov/about-nhtsa/privacy-policy) | 32,306 | Pre-event movement, contact planes, highest injury score |
| `govinfo-insurance-regulations` | Office of the Federal Register and US Government Publishing Office, [page](https://www.govinfo.gov/bulkdata/CFR) | [US government work](https://www.govinfo.gov/about/policies) | 2,059 | The published text itself |
| `ct-insurance-complaints` | Connecticut Insurance Department, [page](https://data.ct.gov/Business/Insurance-Company-Complaints-Resolutions-Status-an/t64r-mt64) | [Public domain](https://data.ct.gov/api/views/t64r-mt64.json) | 94,410 | Disposition |

Notes on the licences:

- **California reviews.** The portal data.chhs.ca.gov shows a bot check on its terms page, and its robots.txt disallows `/api/`. The licence was therefore read on the State's main portal, data.ca.gov, which lists the same dataset under Creative Commons Attribution. Only the published file is used, never the API.
- **OpenFEMA.** The terms ask for statistical use, no re-identification, and no altered data under FEMA's name. So no injected-error family uses FEMA records, and location fields finer than the community name are not fetched. Notice asked for by the terms: *This product uses the FEMA OpenFEMA API, but is not endorsed by FEMA. The Federal Government or FEMA cannot vouch for the data or analyses derived from these data after the data have been retrieved from the Agency's website(s).*
- **Billing codes.** Only HCPCS Level II codes are used. CPT belongs to the American Medical Association and the D codes to the American Dental Association, so claims with such lines, and review texts that print CPT codes, are left out.
- **Crop policy wording.** The current code marks 7 CFR 400 to 457 as reserved, so the annual edition of 1 January 2025 is used.

## Rejected

| Source | Reason |
|---|---|
| CAL FIRE damage inspections | Built, then dropped: the answer depended mostly on the name of the fire, and the inspection fields are unknown when a building is destroyed |
| Texas Department of Insurance complaints | Terms allow only non-commercial or unaltered use |
| OSHA severe injury reports | The site refused the automated client |
| Department of Labor appeals board (ECAB) decisions | Access denied |
| New York external appeals | The site is behind a bot check |
| CMS appeals by qualified independent contractors | Access denied |
| USDA crop insurance cause-of-loss files | The server timed out |
| UK Financial Ombudsman decisions | Copyright, no open licence |
| Australian AFCA decisions; SERFF rate filings | Bot check; blocked |
| Irish FSPO decisions | No licence stated |
| Dutch Kifid; South African FAIS Ombud | Terms could not be confirmed |
| Oregon workers' compensation claims | CC0, but coded fields only and no text. Kept as a reserve |
| California rate review, enforcement and provider complaint files | Small, no text, or totals only |
| Washington wildfire claims | Totals only |
| HCPCS coverage code | Almost every code has the same value ("carrier judgment") |
| eCFR API | robots.txt disallows it; the bulk files are used instead |
| HICRIC, LegalBench insurance, InsClaimBench and the other sets above | Labels from a crowd or a model, or cases written by a model. The primary records were used instead |

## Dates

Every item has a date, except where a regulation section gives none (110 items). The date is when the record was published. Where the source only tells when something happened, the date is that earlier day, so an item is never called newer than it is.

| Source | Date used |
|---|---|
| California reviews | Report year |
| Medicare claim reviews | Month in which the yearly file came out, or its year where the month is not known |
| Billing codes | Day the code was added |
| Marketplace plans, benefits and rates | November of the year before the plan year. Open enrolment starts then, so the plans are public. |
| Premium rebates | The year after the reporting year, when the filings are published |
| New York claims | Day the claim was assembled |
| Mine injury reports | Day of the accident |
| Flood claims, flood policies | Day the claim was opened, day the policy term began |
| Crash files | October 2026 for the crashes of 2025. For the others, the year after the crash: the first year in which the file can have come out. |
| Regulations | Last Federal Register day in the section's source note |
| Connecticut complaints | Day the complaint was closed |

## Natural shares

These are the shares among the records that pass the family's rules, before the classes are balanced. For `crash_worst_injury` they use the survey's case weights, for `flood_claim_dates_conflict` all claims that were fetched.

| Family | Shares in the source |
|---|---|
| `denied_claim_overturned` | The denial was overturned 50.8%; The denial was upheld 49.2% |
| `appeal_reasoning_direction` | No 51.8%; Yes 48.2% |
| `medicare_claim_improper` | No 71.7%; Yes 28.3% |
| `flood_claim_paid` | Yes 88.0%; No 12.0% |
| `flood_claim_dates_conflict` | No, the dates fit together 97.4%; Yes: the loss is before the policy first began 2.3%; Yes: the loss is before the building was built 0.4%; Yes: the claim was opened before the loss 0.0% |
| `vehicle_movement_before_crash` | Going straight 62.4%; Turning left 13.2%; Stopped or slowing in the road 11.2%; Following a curve 8.5%; Changing lanes 2.6%; Turning right 2.0% |
| `crash_worst_injury` | Nobody was injured 67.9%; Minor 24.7%; Moderate 4.6%; Serious 2.8% |
| `flood_building_rating_era` | Yes 54.6%; No 45.4% |
| `insurance_complaint_moved_insurer` | No 56.3%; Yes 43.7% |

The share of a family with lettered options, or with errors made by code, says nothing about the world, so none is given.

# 4. Reading log

An AI system (Claude) read the test items, wrote its answers down first and only then opened the key. This is not a human review. No single answer was changed: a rule was fixed for all items, or a family was dropped. For `medicare_claim_improper` and `plan_metal_level` two notes of the first answers differ on some items, so those two counts can be off by one.

| Family | Read | Disagreements | What was found and what changed |
|---|---|---|---|
| `denied_claim_overturned` | 22 | 7 | A forecast: the request, the diagnosis and the ground do not settle the result. No fault in the items. Requests that print CPT codes are now left out. |
| `denied_claim_treatment_type` | 22 | 1 | The pilot's overlap is settled: categories that overlap are gone, and so are requests with words of a second category (an implanted defibrillator filed as equipment). One disagreement, laser hair removal filed as general surgery, added "laser" and "hair" to that rule. |
| `appeal_reasoning_direction` | 34 | 1 | One text did not say what was asked for, so the reasons pointed the wrong way. The request must now stand in the text. More phrases that give the conclusion away are cut. |
| `medicare_claim_improper` | 12 | 4 | A forecast. The bill shows what was billed, not whether the records support it. |
| `billing_code_description` | 12 | 0 | |
| `member_cost_share` | 12 | 0 | |
| `plan_benefit_statement` | 12 | 0 | Amounts were printed in two ways ("$3100", "$3,100"). Now one way. |
| `plan_cost_lookup` | 24 | 0 | The first build had a leak: a summary with a removed line had nine lines, all others ten. Now ten lines stand in every summary, and every cost that is offered stands in it too, whichever way the answer goes. "No charge and no charge" is now printed once. |
| `work_injury_cause` | 84 | 15 | 6 of 24, 3 of 14, 3 of 16, 3 of 14, then 0 of 16. Codes overlapped: a fall from a ladder on a machine, a step on a rock, dust in an eye (filed under three codes), a falling or a rolling rock. Reports with the words of a second cause are now left out, "rubbed or abraded" was dropped, and codes that differ only in detail were joined: 17 options are left. The last sample was drawn after the last change. |
| `work_injury_nature` | 48 | 7 | 2, 1, 4 and 0 in four samples. Reports that name no injury are left out, and so are eye injuries by hot or chemical matter, which are filed as a burn or as dust. Some records name an injury that the report does not tell. |
| `comp_weekly_benefit` | 17 | 0 | Five of them are accidents from June and July 2026. |
| `flood_claim_paid` | 24 | 10 | 7 of 12, then 3 of 12. A forecast, but one field misled: a water depth of 0 was printed as "0 inches". It now reads "0, or not measured", and other depths say that some entries are in feet. |
| `flood_building_payment` | 12 | 0 | |
| `flood_claim_dates_conflict` | 12 | 0 | |
| `vehicle_movement_before_crash` | 36 | 2 | 2, 0 and 0. The recorded movement was not told in the description. It must now be told of the vehicle that is asked about, and nothing else may be told of it. |
| `crash_form_check` | 36 | 2 | 1, 1 and 0. Same cause, same rule. |
| `crash_worst_injury` | 35 | 20 | 6 of 11, 8 of 12 (crashes of 2025), then 6 of 12. The content was too thin, and codes for an unknown speed limit were printed as speeds ("999 km/h"). The items now show what the police noted at the scene, the airbag and whether someone was trapped. Crashes in which the police recorded a death are left out. Still a forecast. |
| `household_premium` | 11 | 0 | |
| `flood_building_rating_era` | 11 | 0 | |
| `policy_wording_meaning` | 34 | 0 | "Policy wording" was too narrow a name, because many of the texts are federal rules: the heading now names the rule book. Years and amounts at the end of a sentence were lost through the shared helper `core.sentences`, so the sector now splits sentences itself. |
| `insurance_complaint_moved_insurer` | 11 | 0 | |
| `premium_rebate_owed` | 11 | 0 | |

**Dropped after the reading**

| Family | Read | Disagreements | Reason |
|---|---|---|---|
| `comp_claim_outcome`, then `comp_claim_cash_benefits` | 12 + 12 | 11 + 6 | First three levels, then yes or no. The public fields (cause, nature, body part, age, industry) do not carry the severity. A cheap method got 60% against 51%. |
| `plan_metal_level` | 12 | 2 | The cost figures of neighbouring levels overlap: an expanded bronze plan and a gold plan both read as silver. |
| `crash_manner` | 12 | 0 | A cheap method got 92%, and the two other crash families read the same texts. |
| `flood_replacement_cost` | 24 | 0 | Sound, but a third payment rule on the same claims, and a cheap method got 88%. |
| `policy_defined_term` | 24 | 0 | Only 1,562 items, and some terms were not terms ("Definitions"). |

Also tried and not kept: cause of a flood loss (the other fields do not settle it) and wildfire damage (see the rejected sources).

**`LOOK` lines of the gate that stay, and why**

| Family | Line | Reason |
|---|---|---|
| `denied_claim_treatment_type` | A cheap method gets 93% | The name of the treatment is the evidence, and a reviewer uses it as well. It is a real routing step, and an easy one. That is a result, not a leak. |
| `premium_rebate_owed` | The right option is the longest in 46% of items | This is the answer "No rebate is owed", which is right in 46% of the test items. Always giving it scores 46%, so read a score against that and not against 20%. |
| `premium_rebate_owed`, `crash_form_check` | Fewer than 5,000 items | The filings where the insurer reports the same rebate, and the two-vehicle crashes whose description tells both movements, give no more. |
| `appeal_reasoning_direction`, `flood_building_rating_era`, `policy_wording_meaning`, `insurance_complaint_moved_insurer`, `premium_rebate_owed` | 38 items may name a person | All were read: study authors, towns, insurers and one cited decision. See "Names of private people". |

**People.** The California reviews are de-identified by the State. Texts where a pattern finds the name of a doctor or a clinic are left out, and so are all 241 reviews (of 42,749) that mention a sexual offence or the abuse of a person. Regulation passages and mine injury reports with telephone numbers, addresses for e-mail or such offences are left out as well.

**Names of private people.** The shared check `instinctbench.private` found 52 items that may name a person. Twelve were mine injury reports, and several of those named an injured worker, a caller or an inspector. The check knows only names that are common in the United States, so the rule for the mine reports is stricter. A report is left out if it holds a word from the Census Bureau's name lists that the 170,508 reports together hardly ever write in lower case, a capitalised word that they never write in lower case, a first name with a capital inside a sentence, or a surname after a cue such as "per", "called" or "employee". Reports written in capitals are left out too, because a name cannot be told from any other word there, and so are reports that mention a social security number or a date of birth. This removes 21,849 of 170,115 reports, 12,030 of them in capitals. Most name nobody: brands and towns go as well. For the California reviews, requests that say who provided the service are now left out; one named a practice after its owners.

| Family | Items before | Items after | Hits before | Hits after |
|---|---:|---:|---:|---:|
| `work_injury_nature` | 24,000 | 22,544 | 7 | 0 |
| `work_injury_cause` | 21,776 | 19,680 | 5 | 0 |
| `denied_claim_overturned` | 24,000 | 24,000 | 1 | 0 |
| `denied_claim_treatment_type` | 15,338 | 15,315 | 1 | 0 |
| `appeal_reasoning_direction` | 20,134 | 20,096 | 7 | 7 |
| The other 17 families | 266,161 | 266,161 | 31 | 31 |
| Sector | 371,409 | 367,796 | 52 | 38 |

The 38 that remain were all read: authors of cited studies, a diet programme, a disease and the abbreviation of a test in the reviews (7), names of towns (4), insurers (26) and one published board decision that a regulation cites (1). After the rebuild, searches for cue words, initials, possessives and nicknames in the mine items, and 45 reports read at random, showed no person's name. A rule like this can still miss a name that is also an everyday word. The source file in `data/raw` keeps the reports as published, with the names, so it should not be released.

**Checks beyond the gate.** Four unit tests need the merged release and were skipped here. Their checks were run on this sector's items instead: every source has a licence, none of 2,200 sampled prompts shows the evidence or the origin of the label, and every changed statement differs from the record. No content appears with two answers.

**Files fetched again.** Newer years were added on 30 December 2026: crashes of 2025, flood losses of 2026 and New York accidents of 2023 to 2026. No file with premium rebates for 2025 was out yet.

**Row counts.** After a warning from a sibling session, six downloaded files were counted a second time with Python's csv module: California reviews 42,749, Connecticut complaints 94,410, plans 2026 22,059, benefits 2026 1,457,952 and rates 2026 2,235,761 were the same. The mine injury file was not: 193,745 of 276,489 rows had been read. The reading options were corrected, and the file was fetched again.

# 5. Limits

- **Forecast families have a low ceiling.** `denied_claim_overturned`, `medicare_claim_improper`, `insurance_complaint_moved_insurer` and `crash_worst_injury` ask for an outcome that the content does not settle. A low score there says that the decision should not be handed over on this information. It does not say that the model reads badly.
- **Balanced classes.** Most families are balanced. In the source files the shares differ (see the table of natural shares), so a threshold must be checked on the user's own cases.
- **"The summary does not say"** is right in 40% of the test items of `plan_cost_lookup`. Always giving that answer scores 40%, so read a score against that and not against 20%.
- **Partly made by code.** The households in `household_premium`, the bills in `member_cost_share` and the disability percentages in `comp_weekly_benefit` are made up by code. The rates, plans, wages and maximums are real.
- **Medicare claims.** The build drops identical claims that ended with two results. That removes the commonest kinds of claims, so the family leans to unusual ones.
- **Flood rules.** FEMA's recorded payment equals the rule in `flood_building_payment` for 89% of the actual-cash-value claims tested (143,366 of 160,194), and only claims that fit are kept. The post-FIRM rule agrees with FEMA's flag on 95% of 66,547 policies. Real files need the exceptions as well.
- **Water depth.** FEMA says that some depths were entered in feet. Among claims with a depth of 0, 66% were paid, so a 0 often seems to stand where nothing was measured. The items say so.
- **Crash descriptions end in 2022.** The files for 2023 to 2025 hold no text. So the two families that read a description stop there, and about half of the injury forecasts have no description.
- **Cause of injury.** A cheap method gets 78% on `work_injury_cause`. Before the last rules, coders and this reader differed on about one report in five, so some label noise is left.
- **Workers' compensation.** New York accidents from 2015 to 2026. Injury reports come from mines only, which have their own mix of injuries.
- **One state each.** Medical reviews are from California and complaints are from Connecticut.
- **Wording.** `policy_wording_meaning` uses federal policies and rules, because private policy forms are not open. The changed statements turn one word or phrase round; they are not the subtle misreadings of a real dispute.
- **Not the first.** System One models have already been tested on injury coding, crash narratives, a small insurance task and claim prediction (see section 1).

**Added on December 30, 2026, after the models had answered.** `crash_form_check`: some records name another side of a vehicle than the description does, so an entry changed by code could agree with the text. Items are now kept only where the record fits the description and the changed entry goes against it (4,626 items before, 3,880 now). `plan_benefit_statement`: a cost of "no charge" could be changed to "0% coinsurance" or a "$0 copay", which is the same to the member. Such pairs are no longer used, there or as wrong options in `plan_cost_lookup`.
