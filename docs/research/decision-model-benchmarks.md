# Benchmarks for decision models: the field on 2026-12-30

This report answers two questions. Which benchmarks exist for System One, or typed decision, models? What must a cross-sector InstinctBench do to be more comprehensive than all of them, measured fairly?

## How to read this report

- **R** means we read the paper, dataset card or docs page directly. We read the abstract and the parts on data, labels and size, not every page.
- **A** means we read only the arXiv abstract.
- **S** means we saw only a search extract or a line in someone else's list.
- "Not found" means we looked in what we read and did not see it. "Not checked" means we did not look. Neither means "no".
- We downloaded no dataset. Counts come from papers, cards and the Hugging Face row counter. We did not check any label ourselves.
- Scores are the authors' own. Scores from different benchmarks cannot be compared.

**Search coverage.** An arXiv sweep from September 2026 on found 542 entries; 536 matched the topic, and 97 had an evaluation-type title. Searches by name on Hugging Face found about 363 datasets and 510 models. Each search stops at 100 results, so there are more. New ones appear daily.

## The short answer

1. **We missed the closest rival.** LDM Decision Bench (version 2.3.1, 2026-12-27) covers 34 job categories, 161 public tasks and 137,294 public rows, with a private split of 99,087 rows and 40 models. It says no model alone decides an answer. It already does much of what our expansion plans.
2. **"The largest open benchmark of System One models" is not safe.** Our 1.39M items are mostly train items. One open security dataset has 6.26M typed decisions with train, validation and test splits. An agent dataset has about 12M records with a test split of 354,635. We are also not first by test items or by kinds of decision.
3. **Breadth is shallow everywhere.** LDM Decision Bench has two insurance tasks, seven finance tasks, one procurement task and three energy tasks. Others count "domains" such as code, safety or dialogue, which are not industries.
4. **Many labels come from models.** This includes the vendor's own first evaluation. Recorded answers with a stated origin are still a real difference, but not a unique one.
5. **We found no benchmark that gives a tested threshold for each decision.** This is the most useful open place. Our own thresholds are not there yet: they are chosen and reported on the same items.

## 1. The rivals that matter most

| Benchmark | Released size | Scope | Where labels come from | Models | What it has that we lack | Main weakness |
|---|---|---|---|---|---|---|
| [LDM Decision Bench](https://huggingface.co/datasets/esube-ai/LDM-Bench) v2.3.1, 2026-12-27, R | 137,294 public rows; 99,087 private rows, not released | 34 categories, 161 public tasks, 109 sources; text, image, audio, video, PDF | 62.9% source labels, 25.6% recorded facts, 9.9% rules; the rest simulators, experts and code. A model wrote the question or template in 452 rows | 40 (25 decision, 15 language) | Private split, "not enough information" rows, media, multi-step cases, rewording test, contamination test | No person has checked the answers. 89.9% English. 14 tasks count in no score. One author. About 1,000 rows per task, few tasks per sector |
| [Decision Index](https://huggingface.co/spaces/multimodalart/jev-decision-index) 0.4.1, R | About 312,000 public questions (counted from a linked bundle's card); must be rebuilt from sources | 37 public benchmarks counted; general skills, not industries | Labels of the public benchmarks | 441 entries | Wide adoption; 60% private same-skill and 40% private new-domain tests in the full score | No sectors. Private part cannot be inspected |
| [System1-Arena](https://arxiv.org/abs/2610.21244), 2026-10-15, R | Paper: 92,125 questions. [Release](https://huggingface.co/datasets/C-Tianyu/S1-Arena): 49,592 requests, 254 sources | 16 domains, 105 tasks, 138 closed-loop environments | Source labels: tests, solvers, experts, annotators, resolved events | 30 | Fast against slow by domain, reasoning budgets, agents that act | Almost all English and text. Public sources may be in training data |
| [OmniDecisionBench](https://arxiv.org/abs/2611.28924), 2026-11-21, R | 192,975 records in the paper; the linked code repository was not found on 2026-12-30 | 45 datasets, five families, images | Existing annotations | 5 | Tests whether a threshold carries over to an unseen dataset. It often does not | Few models. No latency or cost |
| [XDecideBench](https://arxiv.org/abs/2611.01370), 2026-11-01, R | 153,875 questions over 88,425 texts; released as ids and hashes | Nine suites, 122 languages | Reused human labels and translations | 11 ranked | Languages. A threshold fitted in English gives more errors in other languages | Public NLP tasks, not work decisions. Parts are non-commercial |
| [cybersec-typed-decisions](https://huggingface.co/datasets/ericlewis/cybersec-typed-decisions), 2026-11-25, R | 1,452,257 records, 6,259,789 decisions; test 72,711 records | Security only, 16 subsets | Fields of NVD and advisories, plus question sets | None seen | More decisions than we have | One sector. 2.8M decisions come from one CVSS subset. Mixed licences |

## 2. The benchmarks already in our table

| Benchmark | Date | Released size | Sectors and decision kinds | Language, media | Labels | Calibration, latency, cost, thresholds, fast against slow | Licence | Weakness |
|---|---|---|---|---|---|---|---|---|
| [TypedBench](https://arxiv.org/abs/2610.11392), R | 2026-10-08 | Seven generators, nine suites; 500 items per generator in suite A, five wordings each | Support, phishing, logs, policy, guardrails; choice, yes/no, score | English; one ticket set in de, es, fr, hi | Code applies stated rules to templates; a language model audits | Calibration against a noise floor, cost of errors, selective prediction | Not found | Templated and narrow. Few models |
| [MMDM](https://arxiv.org/abs/2611.14309), R | 2026-11-10 | 5,448, all test | 16 categories; single, multi-select and soft labels; 2 to 1,024 options | Text | Source answers or rules. Models rewrote inputs and wrong options; five models screened items; people reviewed 928 | 28 models. Other measures not checked | [MIT](https://huggingface.co/datasets/shenjunhao/mmdm) | Items filtered by models |
| OmniDecisionBench, R | 2026-11-21 | See section 1 | | Text, images; mostly English | | ECE and threshold transfer; no latency or cost | Per source | See section 1 |
| XDecideBench, R | 2026-11-01 | See section 1 | | 122 languages | | Threshold transfer between languages | Code Apache-2.0, data per source | See section 1 |
| System1-Arena, R | 2026-10-15 | See section 1 | | English, text | | Brier, latency, cost, fast against slow; no threshold per decision | Per source | See section 1 |
| [JevFinBench](https://arxiv.org/abs/2612.07148), R | 2026-12-04 | **30 tasks, 43,264 questions**, plus 4,000 out-of-distribution cases ([card](https://huggingface.co/datasets/dongal/JevFinBench)) | Finance: default, fraud, bankruptcy; binary and ordered | English, tabular text | Outcomes in public data | AUC, Brier, recall at a review budget | Per source | The authors also train a model on this field. The paper's 47,264 includes a file that is not released |
| [Jev evaluation paper](https://arxiv.org/abs/2609.37647), R | v2 2026-10-29 | 346,009 requests over 37 datasets; a study, not a new dataset | General NLP, legal, safety, rubrics | Some low-resource languages | Existing | Calibration, selective prediction, tuned thresholds. Under $10 to run | [Code](https://github.com/AppliedMachineLearning-Lab/jev-benchmarking) MIT | Contamination cannot be ruled out |
| [Social Routing Bench](https://huggingface.co/datasets/sonrayll/social-routing-bench), R | Not checked | 949,206 rows over 874,928 posts; has train, dev and test | One kind: which of 1,242 communities | Post titles | The community a person posted to | Not checked | MIT; Reddit terms apply | One kind. Rows repeat posts by difficulty. The card estimates that 5% of hard items cannot be answered |
| [Muhakeme](https://huggingface.co/datasets/Sengil/muhakeme-tr-banking-decisions), R | Not checked | 1,126,177 rows, **test 3,642** | Turkish banking | Turkish; 3.3% synthetic images | **71% are model judgements**, 23% smoothed dataset labels, 6% rules | Not checked | Mixed | Mostly a training set with model labels |
| EnvLoop Financial Decision Bench, R | 2026-10-21 | 58,800 base cases in three languages: 176,400 rows. Final test of 16,500 rows is private | Finance, 11 abilities | en, zh, ja | Not checked in detail | Not checked | Part non-commercial | Translations are not new decisions |
| FinDecisionMark (H2O.ai blog), R | 2026-11-05 | 2,605, private | Finance, nine categories | English documents from 2026 | Not published in detail | Skill, ECE, latency, cost, intervals; 27 models | Not released | The maker's own model ties for first |

A sister set, FinDecisionHardMark, has 7,228 private items in 29 categories (R).

**Fix in our own docs.** `method.md` gives 47,264 for JevFinBench. That is the paper's count. The released count is 43,264 plus 4,000.

## 3. General benchmarks we missed

| Benchmark | Date | Released size | Scope | Labels | Reports | Weakness |
|---|---|---|---|---|---|---|
| LDM Decision Bench, R | 2026-12-27 | See section 1 | | | Accuracy, Brier, ECE, risk and coverage, selective action at a threshold, latency, cost, intervals | |
| Decision Index, R | Live | See section 1 | | | Chance-corrected score, latency limit of 1,000 ms | |
| Artificial Analysis Decision Index v2, R by extract; the leaderboard page would not open | 2026-11-08 | Private in part (45%) | Documents, consistency, knowledge | Not checked | A score that rewards calibration | Closed. Not by sector |
| System One Bench v2.0 (systemonebench.dev), R | Dec 2026 | 19 public samples; 1,315 private cases, 3,360 decisions | 17 suites, 18 models | Drafted and verified by models | ECE, skill, latency, cost, cascade | Model labels. Private |
| [JEVal](https://arxiv.org/abs/2610.03935), R | 2026-10-02 | 11,257 from 36 datasets | 10 domains, with medicine, finance and law; bilingual | Existing; two experts inspected | 25 configurations, calibration | Small per domain |
| [SO-Arena](https://arxiv.org/abs/2611.15777), R | 2026-11-11 | 2,919 tasks | 11 domains, 21 models | Source labels, checked by hand and by model | Option order, missing answer | Small |
| [DecisionPivot](https://arxiv.org/abs/2610.28522), R | 2026-10-20 | 40,033 items, 48 tasks | 7,800 generated, the rest from 35 public tests | Computed or existing | 54 models, coverage at 5% error, contrast pairs | Built by a model maker. Generated core |
| [AS1Bench](https://arxiv.org/abs/2612.22634), R | 2026-12-14 | 15,696 items, 80 tasks | Agent work; English and Chinese | Item kept only if two models agree with the reference | 18 decision and 9 judge models | Shared model bias, which the authors admit |
| [S1Arena-MM](https://arxiv.org/abs/2611.29773), R | 2026-11-22 | 51,060 questions, 94 tasks | Image, video, audio, games | Source | 33 open models | Not by industry |
| [VisualDecisionBench](https://arxiv.org/abs/2612.19976), R (card) | Dec 2026 | 9,143 questions on 1,696 images and videos | Visual | Not checked | Not checked | Made for one model's evaluation |
| DecisionNativeBench, R by extract | 2026-10-19 | 5,405 questions | 11 business domains, up to 512 options, 30 models | Synthetic, answers set by code | Accuracy, log loss, ECE, speed | All synthetic. The lab ranks its own models |
| LocalLLaMA/typed-decisions, R | 2026-09-16 | 400 test cases, 2,000 decisions | Four workflows | **Mean of three samples from a model of about 4B** | Calibration, latency, price | Scores above 0.735, the teacher's agreement with itself, say little |
| TypeSafe EvalSafe, two cards R, the rest not opened | Sept 2026 | 7,500 occupation questions; 6,874 invoice questions | Work tasks, synthetic documents | **Agreement of GPT-6 Astra and Claude Fable 5.1** | Vendor's own results | Measures agreement with language models |
| Hanno-Labs/decision-bench, R | Not checked | 23,900 rows, 43 tasks, 28 "domains" | General | Source labels; a model shortened inputs | Not checked | Licence "other" |
| atlanai/decision-bench, R | Not checked | 1,071 rows, 35 tasks | 11 use cases | Source or recorded fact | Calibration, latency, cost | Small |
| Praveenrajus/jev-bench, R | Not checked | 166,054 rows, 22,773 test | 22 sets, 46 models | Human | ECE, coherence | Public sets |
| [JevBench by Benchmark Heaven](https://github.com/fstandhartinger/jevbench), R (readme) | v1.6.1, 2026-10-06 | 231 public tasks (from a list); sealed part | General | Not checked | Accuracy, calibration, speed, cost; MIT | Sealed inputs. Small |
| JevBench, coherence ([2611.31533](https://arxiv.org/abs/2611.31533)), R (card) | Nov 2026 | 240 cases, 2,240 questions | 50 logical relations | No gold needed | 21 models | Synthetic |
| [ProbabilityBench](https://arxiv.org/abs/2610.17016), R (card), A | Oct 2026 | 4,500 rows, MIT | Three simulated domains, one on credit | Exact known probability | 16 models | Simulated |
| [DecisionReplay](https://arxiv.org/abs/2611.34627), A; dataset would not open | Nov 2026 | Probabilities of 17 models on 35 benchmarks | General | Existing | Cost, latency, routing | Not checked |
| hotchpotch S1MB, R (counts) | Not checked | English part 14,009 rows; also Japanese and vision | General | Not checked | Not checked | Not checked |
| SamuelChien821/typed-decision-bench, R | Not checked | 5,387 items, 25 tasks | 21 open datasets | Existing | Not checked | Small |

Narrow robustness sets, abstract only: [JevAdvBench](https://arxiv.org/abs/2609.31142) (862 questions; attacks flip 46.3% of Jev's correct answers), [DecisionRobust](https://arxiv.org/abs/2610.19118), [TUPLE-Bench](https://arxiv.org/abs/2610.23668) (privacy), [Sys1Cal-v1](https://arxiv.org/abs/2609.35342) (known probabilities). ReflexBench exists on GitHub (`brida-ai/reflexbench`, Apache-2.0); we did not read it.

**Big numbers that mislead.** textql/Decision-Bench has 7.5 billion rows, but they are simulated company records behind 209 agent tasks. jev-safety-bench has 1.49M rows but 83,183 distinct requests. AgentDecisionBench has 383,349 rows, mostly model answers. None of these is larger than us in distinct decisions.

## 4. Benchmarks by sector

| Sector | Benchmark | Size | Labels | Read |
|---|---|---|---|---|
| Health | [SystemOne-MedBench](https://arxiv.org/abs/2610.18529) | 8,742 cases, 15 datasets; 10 datasets public | Existing | R |
| Health | [MedDM-Bench](https://arxiv.org/abs/2612.05872) | 7,515 encounters, 14 tasks, x-rays and records | Not checked | A |
| Health | [MedJev](https://arxiv.org/abs/2610.36006) | Ten benchmarks | Existing | A |
| Regulated text | [2612.22646](https://arxiv.org/abs/2612.22646) | 27,740 items, 13 datasets, eight areas: tax, contracts, insurance policies, privacy, recalls, drug safety, biomedical, central banks | Existing; has a memory control | R |
| Finance | [2611.38951](https://arxiv.org/abs/2611.38951) | 21 tasks, Jev against GPT-6 Luna | Existing | R in part |
| Insurance | [InsClaimBench](https://arxiv.org/abs/2610.09671) | 3,780 cases, 86,656 rule judgements | A model writes cases from expert rules; formulas set payouts | R by extract |
| Insurance | [ClaimsBench](https://labs.taktile.com/benchmarks/claimsbench) (Taktile) | 1,260 cases, 20 insurers, 21 models | Model-written claims, code computes, judge models repair | R by extract |
| Insurance | [insurance-inbox-decisions](https://huggingface.co/datasets/agustinrojas/insurance-inbox-decisions) | 274 cases, 514 decisions, es and en, CC BY 4.0 | Generated by code | R |
| Legal | [2609.27678](https://arxiv.org/abs/2609.27678), [2610.29961](https://arxiv.org/abs/2610.29961) | Contract entailment; missing legal authority | Not checked | A; title only |
| Security | cybersec-typed-decisions | Section 1 | Advisory fields | R |
| Security | jev-class-cve-bench; Delvix | 1,500 hidden-answer items; 14,538 decisions | Not checked in detail | R |
| Third-party risk | [SPOF-Bench](https://arxiv.org/abs/2612.46406) | Not checked | Not checked | A |
| Code | SWE-DecisionBench | 4,000 questions, 20 tasks, Apache-2.0 | Not checked | R |
| Hiring | jobfit-jevbench | 250 synthetic CVs, AGPL-3.0 | Model judge | R |
| Support | [PolyRoute](https://arxiv.org/abs/2611.13843) | Not checked | All model-written | A; full text would not open |
| Invoices | sgsystems | Not published yet | Rules engine | R |
| Aviation | NOTAM typed decisions | Not checked | Not checked | R |
| Turkish | [HakemBench](https://arxiv.org/abs/2610.02293) | 2,346 items, 4,275 questions, CC BY 4.0 | Mostly one model family | R by extract |

Paper titles show where the field is crowded: health 35, code 34, finance 27. They also show where it is thin: hiring 1, insurance 2, legal 5, retail 8, energy and transport 9. This is a loose title match with some false hits. In the thin sectors most labels we could trace come from models or generators. That is where recorded answers add the most.

## 5. Large collections made mostly for training

| Collection | Size | Test split | Labels |
|---|---|---|---|
| samatv256/jev-decisions-v1 | 11,978,080 records of agent work | 354,635 | Taken from agent steps |
| cybersec-typed-decisions | 6,259,789 decisions | 72,711 records | Publisher fields |
| tasksource-jev-typed-decisions | 6.31M rows | 77,087 | Human or source |
| sulabhkatiyar mix; ZeeoRe open-jev-omni; hotchpotch bekko; HIT-TMG JevEmbed V2 | 11.2M; 8.2M; 6.6M cases; 6.05M | None seen | Mixed or not checked |
| [DecisionBank](https://huggingface.co/datasets/jgeuter/DecisionBank) | 624,517 rows | None | Half to all model-written |

Our docs say training-only collections are left out. But Muhakeme is in our table with a test split of 3,642, and the first three rows here have larger test splits. The rule must be the same for all.

## 6. Models for the leaderboard

Prices are US dollars per million input tokens on the OpenRouter public list, read 2026-12-30. Output is free unless stated. "Index" is the Artificial Analysis Decision Index shown in that list. Links follow `https://openrouter.ai/<id>`.

### API

| Model id | Listed | Input | Price | Index |
|---|---|---|---|---|
| google/gemini-decision-2 | 2026-12-15 | text, image, audio, video, file | 0.10 | 79 |
| subquadratic/subq-snap-1.3 | 2026-12-21 | text, image | 0.02 | 77 |
| nace-ai/drex-max-v2 | 2026-12-14 | text, image | 0.06 | 77 |
| liquid/d1.3-ultra | 2026-11-30 | text, image | 0.042 | 76 |
| liquid/d1.3 | 2026-12-15 | text, image | 0.02 | 75 |
| baseten/mammoth-1 | 2026-10-21 | text, image | 0.10 | 71 |
| liquid/d1-ultra | 2026-10-15 | text, image | 0.042 | 71 |
| perplexity/pplx-decider-v1.3 | 2026-11-12 | text, image | free listing | 70 |
| perplexity/pplx-decider-v1.2 | 2026-10-16 | text, image | 0.02 | 70 |
| liquid/d1.2 | 2026-11-16 | text, image | 0.02 | 69 |
| microsoft/microsoft-decision-1.1 | 2026-11-17 | text, image | 0.042 | 68 |
| typesafe/jev-1.14 | 2026-10-14 | text, image | 0.042 | 66 |
| google/gemini-decision-1 | 2026-11-11 | text, image, audio, video, file | 0.10 | 66 |
| baseten/elephant-1 | 2026-10-21 | text, image | 0.035 | 66 |
| perplexity/pplx-decider-flash-v1.3 | 2026-11-12 | text, image | free listing | 64 |
| celeris/celeris-1.1-decision | 2026-12-02 | text | 0.004 | 62 |
| openai/gpt-6-luna-decisions | 2026-10-06 | text, image | 0.10 | 60 |
| cloudflare/clef | 2026-10-01 | text, image | 0.192 | 60 |
| cloudflare/clef-omni | 2026-10-09 | text, image, audio, video | 0.15 | 58 |
| typesafe/jev-1.16 | 2026-12-16 | text, image | 0.021, then 0.042 from 2027-01-01 | none |
| cloudflare/clef-2 | 2026-12-11 | text, image | 0.24 | none |
| nvidia/nemotron-3.5-decision-8b | 2026-12-15 | text | 0.042 | none |
| baseten/bison-1; groundhog-1; joey-1 | Oct to Nov 2026 | text, image | 0.10; 0.035; 0.01 | none |
| heygen/heygen-decision-1; -turbo | 2026-11-12 | text, image, video, audio | 0.14; 0.09 | none |
| upstage/solar-decide; -flash | Sept to Oct 2026 | text | 0.05 | none |
| morph/prism; morph/reflex | Nov to Dec 2026 | text; text, image | 0.042 | none |
| respan/span-02; scaledown/classify-1; jaredpalmer/kev-4b | Sept to Oct 2026 | varies | 0.01; 0.04; 0.042 | none |
| levanto/sage2 | 2026-12-16 | text | 0.10, output 1.00 | none |
| langchain/raven-1; antdigital/lingdt-decision-fast-1.0 | Nov to Dec 2026 | text | free listing | none |
| parallel/decisions-fast | 2026-11-05 | text; looks things up on the web | 0.001 per request | none |

parallel/decisions-fast can look up the answer, so it must not be ranked with the others. Direct ids: `gpt-6-luna` at OpenAI's `POST /v1/decisions`, and `gemini-decision-2` at Google. We read both docs pages. TypeSafe's docs say `jev-latest` still points to 1.14.0, so always name the version. They also say `confidence` is computed from the whole distribution and is not the chance of being right. Set thresholds on the probability of the chosen option.

### Open weights

Links follow `https://huggingface.co/<id>`.

| Model id | Size | Licence |
|---|---|---|
| cloudflare/clef-2 | 56.8B | Apache-2.0 |
| Cloudflare/clef; Cloudflare/clef-flash | 27B; 9.4B | Apache-2.0 |
| perplexity-ai/pplx-decider-v1.2 | 26B | Apache-2.0 |
| nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16 | 8.5B | openmdw-1.1 |
| baselabs/bison-1; mammoth-1; elephant-1 | 31B; 27B; 9B | "mit-and-apache-2.0" |
| wenge-research/Decitron-Pulse-1.0 | Not checked | Apache-2.0; first on the Decision Index (75.22) |
| vllm-sr/mobius-1; vllm-sr/d3 | 26B | Apache-2.0 |
| fastino/GLiDE-27B, also 9B, 2B, 0.8B, 0.4B | as named | fastino-community |
| h2oai/h2o-lightning-4b; h2o-lightning-31b | 4B; 31B | Apache-2.0; non-commercial and gated |
| jaredpalmer/kev-9b | 9B | Apache-2.0 |
| StrandsAgents/strands-decider-31B; sthanika-ai/Sieve-31B-v4 | 31B | Apache-2.0 |
| StartLux-Decision-v1.1-27B-Instant | 27B | CC BY-NC |
| LiquidAI/d1-2B; LiquidAI/d1-3B | 2B; 3B | "other" |
| convaiinnovations/laya | 0.42B | Apache-2.0 |
| dongal/FinJev-9B | 9B | None stated |

## 7. What the research says

### Fast against slow

1. [To CoT or not to CoT](https://arxiv.org/abs/2409.12183), A: across more than 100 papers, step-by-step reasoning helps mainly on maths and symbolic tasks.
2. [System1-Arena](https://arxiv.org/abs/2610.21244), R: the gap between the best language model and the best fast model runs from 0.5 points on filtering to 13.3 on forecasting. Structured data is 12.2, code 13.1, professional work 8.9. More reasoning raised one model's accuracy from 70.2% to 75.6% but made its Brier score worse.
3. [Reasoning on a Spectrum](https://arxiv.org/abs/2502.12470), A: slow thinking wins on arithmetic and symbols, fast thinking on common sense.
4. [S1-Bench](https://arxiv.org/abs/2504.10368), A: tests reasoning models on simple questions. The name is close to several others; do not mix them up.

### Calibration and thresholds

5. [Guo et al.](https://arxiv.org/abs/1706.04599), A: modern networks are often miscalibrated; one temperature often fixes much of it.
6. [Kumar et al.](https://arxiv.org/abs/1909.10155), A: calibration is easy to overstate, and the usual error estimate is biased.
7. [Geifman and El-Yaniv](https://arxiv.org/abs/1705.08500), A: a model can refuse cases to meet a chosen risk with high probability.
8. [Learn then Test](https://arxiv.org/abs/2110.01052), A: gives a risk guarantee from a finite sample.
9. [Confidence Is Not a Promise](https://arxiv.org/abs/2610.36311), R: a threshold taken from a point estimate broke its promise in 147 of 190 evaluations. Learn then Test broke none. Calibrated in English, Jev kept a 95% promise in 8 of 51 locales.
10. [OmniDecisionBench](https://arxiv.org/abs/2611.28924), R: thresholds from other datasets often exceed the target risk on a new one.
11. [Kadavath et al.](https://arxiv.org/abs/2207.05221), A, and [Tian et al.](https://arxiv.org/abs/2305.14975), A: calibration depends on the question format and on tuning.

### Cascades and routing

12. [FrugalGPT](https://arxiv.org/abs/2305.05176), A; [RouterBench](https://arxiv.org/abs/2403.12031), A; [AutoMix](https://arxiv.org/abs/2310.12963), A: sending only hard cases to a larger model can cut cost.
13. [Rubric judges](https://arxiv.org/abs/2609.29769), A: language model judges repeat more than 85% of the fast models' most confident errors, so a cascade gained at most 2.7 points.
14. [DecisionReplay](https://arxiv.org/abs/2611.34627), A: when decision models are wrong, they pick the same wrong option 72% of the time. One good model is hard to beat.

### Labels written or checked by models

15. [LLM evaluators favour their own output](https://arxiv.org/abs/2404.13076), A.
16. [Great Models Think Alike](https://arxiv.org/abs/2502.04313), A: judges favour models that are like them.
17. [Correlated Errors](https://arxiv.org/abs/2506.07962), A: models agree 60% of the time when both are wrong. So agreement of two models is weak proof.
18. [Northcutt et al.](https://arxiv.org/abs/2103.14749), A: ten common test sets have at least 3.3% label errors on average. Human labels are not clean either.
19. [Follow the Policy, Fail the Benchmark](https://arxiv.org/abs/2611.07042), R in part: an audit of nine policy benchmarks found faults in inputs, reference programs and scorers. Code-made labels need an audit too.

### Leaks, shortcuts and practice

20. [Gururangan et al.](https://arxiv.org/abs/1803.02324), A: a model that saw only half of the input got about 67% on SNLI. DecisionPivot found a rule that ignores content scoring 73% on one public set.
21. [Sainz et al.](https://arxiv.org/abs/2310.18018), A; [Oren et al.](https://arxiv.org/abs/2310.17623), A; [GSM1k](https://arxiv.org/abs/2405.00332), A; [LiveBench](https://arxiv.org/abs/2406.19314), A: test data leaks into training. Fresh items show the size of the problem.
22. [Evidence audit of typed decision models](https://arxiv.org/abs/2609.32160), R: of the papers that should have done so, 5 of 26 had a label-probability baseline, 1 of 27 tested option names, 15 of 27 gave intervals, and 3 of 20 separated cached from uncached latency. This is a ready checklist for our method page.

## 8. What this should change in our design

1. **Change the headline.** Do not claim "largest" across the field. A claim that fits what we found: the deepest open benchmark of recorded decisions in finance and regulated work. Check it against LDM Decision Bench before each release.
2. **Compete on depth.** LDM Decision Bench has 34 categories and mostly one to eight tasks in each. Set a floor of kinds per sector, and cover the steps of a real workflow.
3. **Fix thresholds first.** Choose each threshold on one set, test it on another, and publish an upper bound on the error. With 40 items per kind this is not possible: even zero errors in 40 leaves an upper bound of 7.2%. At least 59 accepted items with no error are needed to show an error below 5% with 95% confidence. With 3% observed error it takes about 310.
4. **Raise items per kind.** At 95% accuracy the interval is 83% to 99% with 40 items, 91% to 97% with 200, and 93% to 97% with 500.
5. **Add a private or freshly dated split.** Decision Index, LDM Decision Bench, System One Bench and Artificial Analysis have one. Our records are public. Records published after a model's cutoff are a natural fit for us.
6. **Add "the evidence does not say" items.** Remove the deciding fact by code. LDM Decision Bench does this in 1,796 rows.
7. **Test stability.** Reorder options, reword questions, swap option names. Report how often the answer flips.
8. **Add models.** We have 6. LDM Decision Bench has 40, DecisionPivot 54, Decision Index 441 entries.
9. **Report natural rates.** Our classes are balanced. A threshold fitted on balanced items is wrong for rare events. Give each kind its real base rate where the source has it.
10. **Get people to check labels.** LDM Decision Bench says no person has checked its answers. A published human check of a random sample in each sector would be a clear lead. Say exactly how many were checked, by whom and what they found.
11. **Keep the label rule.** No model writes, chooses or corrects a label. Also do not drop items because models disagree with them: that favours the models that judged.

## What it takes to be the most comprehensive

"Best rival" is the highest number we found. All InstinctBench numbers are for the published finance set, except where stated. The targets are our proposal.

| Criterion | InstinctBench now | Best rival | Target |
|---|---|---|---|
| Industry sectors | 1; insurance has begun in the repo | 34 job categories (LDM Decision Bench; not all are industries) | **20 official industry sectors (NAICS), each named**, then functions such as legal, HR and security |
| Kinds of decision | 92 | 161 public (LDM Decision Bench) | **300 or more** |
| Kinds per sector | 92 in finance | Up to 8 per category | **At least 10 in every sector**, none counted twice |
| Sources | Count and publish | 268 (System1-Arena) | **300 or more**, at least 5 per sector |
| Distinct test decisions, open to download | 155,858 | About 312,000 (Decision Index, to rebuild); 354,635 (jev-decisions-v1) | **400,000 or more**, counted without rewordings or translations |
| Leaderboard items per kind | Up to 40 | About 500 per task (System1-Arena) | **At least 200; 500 where a threshold is published** |
| Label origins | 4: publisher field, later record, arithmetic, injected error | 7 (LDM Decision Bench) | **6 named: add expert ruling and human label; 0% from models; no origin above half** |
| Labels checked by people | State what was done | 928 items (MMDM) | **50 random items per kind, two readers, error rate published** |
| Decision types | Choice, yes/no, score | Up to 1,024 options, multi-select, multi-step (several benchmarks) | **8: yes/no, choice, 100+ options, score, multi-select, "evidence does not say", forecast with later outcome, linked steps**; 10 kinds of each |
| Media | Text | 5 (LDM Decision Bench) | **Text, tables, document images and PDF**; audio and video only where a sector needs them |
| Languages | English | 122 (XDecideBench) | **12 or more from original official records, not translations**, 1,000 items each. We will not lead on this count |
| Countries | Mostly US | Not reported in what we read | **15 or more legal systems**, no country above half |
| Models | 6 | 441 entries (Decision Index); 40 by job category (LDM Decision Bench) | **45 or more: 25 decision, 10 of them open weights, 10 reasoning, and 3 cheap baselines** |
| Fast against slow | One same-model pair on the leaderboard (GPT-6 Luna, one step and reasoning) | By domain (System1-Arena) | **3 or more model pairs, every kind, paired intervals** |
| Thresholds | Chosen and reported on the same items | Threshold transfer studied; none found per decision with a separate test | **Every kind: fit on one set, test on another, 95% upper bound, share automated.** Say "no safe threshold" where there is none |
| Probability quality | ECE and Brier | Brier, ECE, log loss, risk and coverage | **Brier, log loss, ECE against its noise floor, coverage at 1%, 5% and 10% error** |
| Stability | None | Option order, wording, names | **4 tests on 50 items of every kind** |
| Fresh or private items | None | 99,087 private (LDM Decision Bench) | **20% of leaderboard items dated after the cutoff of every ranked model, renewed each quarter**, hash published |
| Shortcut baselines | 3 | Similar tricks checked in LDM Decision Bench and DecisionPivot | **Commonest answer, small classifier, options only, label probabilities**, on every kind |
| Cost and speed | Yes | Yes | **Dollars per 1,000 decisions, median and 95th percentile, place, date, cached or not** |
| Licence | Per source | Per row (LDM Decision Bench) | **A licence and source link on every row** |

**Ranked by value.** Do these first: tested thresholds, 20 sectors with 10 kinds each, more models, a dated split, and human checks. We found no rival with the first or with depth in every sector. Languages, media and raw size are races that others already lead.

**Rules for a fair comparison.** Count distinct decisions, not rows. Give train and test apart. Give released and paper counts apart. Put every rival in the table by one rule, even when it beats us. Date the table and recheck it before each release, because the closest rival changed three days before this report.

## What we could not open or check

- The Artificial Analysis leaderboard page, the full text of PolyRoute, and these datasets: seffico/DecisionReplay, puneetUMD/OmniDecisionBench, Swindl/S1Arena-MM, DeepForAI/arabic-decision-index, LIQIIIII/Jeva-Eval, AAATK/jevarena-runs.
- LDM Decision Bench needs its terms accepted for the data. We read its public card, its datasheet, its protocol on GitHub and its leaderboard page, not its rows.
- "R by extract" rows were read through a search tool that returns long parts of a page, not the whole page.
- We ran no model and did not repeat any reported score.
