# Sector map: what "all major sectors" would have to cover

Research note, 30 December 2026. Written by an AI agent. It proposes sectors, decisions and sources. It sets no label.

## 0. Short answer

- **Sectors.** 20 sector files (finance plus 19) touch all 20 NAICS sectors. NAICS 55 (holding companies), 71 (arts and recreation) and 81 (repair, personal services, associations) are only touched. Say so when the claim is made.
- **Decisions.** Section 4 lists 195 recurring decisions in the 19 new sectors. For 131 of them we found no benchmark at all. Several of the rest are covered only by synthetic cases or by labels made partly by a model.
- **What others cover.** Cross-industry benchmarks grade long deliverables with expert rubrics. We found none that is organised by sector, asks for single decisions, and takes its answers from public records.
- **The widest gap** is later outcomes: was the denial overturned, was the recall widened, did the trial stop, was the paper retracted. We found very few benchmarks that use such records. HICRIC (health insurance appeals) and CLC-UKET (employment tribunal) do, and both used a model somewhere in the labelling.
- **Honest claim today:** "finance". **Honest claim after the build:** "at least 12 kinds of decision in each of N sectors, which touch all 20 NAICS sectors; mostly US and UK records, English, text only, desk decisions".

### How to read the evidence marks

| Mark | Meaning |
|---|---|
| R | Read directly: the page, card, abstract or paper text, whole or in long extracts |
| S | Seen only in a search result or a search extract |
| N | Taken from earlier notes in the corpora-factory repo (dated December 2026), not checked again |
| M | Known from memory, not checked in this work |
| OK | The address answered a light request on 30 December 2026 |
| BLOCKED | The address refused our plain client (403, bot check or no answer). We did not try to get round it |
| KEY | The address works but needs a key or an account, which `docs/SECTOR_GUIDE.md` rules out |

"None found" means that our searches found none. It does not prove that none exists. "Not found" in a cell means the fact was looked for and not found.

## 1. Cross-industry and professional benchmarks

| Benchmark | Size | Sectors covered | Who made the answers | What it measures | Seen |
|---|---|---|---|---|---|
| GDPval (OpenAI) | 1,320 tasks, 220 public; 44 occupations | 9 NAICS sectors, each over 5% of US GDP (see below) | Professionals write tasks and references; blinded experts compare outputs in pairs. An automated grader agrees with experts 65.7% of the time; experts agree with each other 70.8% | Quality of a deliverable | R |
| APEX-v1-extended (Mercor) | 400 held out, 100 dev | Investment banking, consulting, law, medicine | Expert rubrics, model judge. CC BY 4.0 | Deliverable | R |
| APEX-Agents | 480 tasks | Banking, consulting, law | Expert rubrics, model judge. CC BY 4.0 | Agent work | R |
| APEX-Agents Pro (17 Dec 2026) | 100 public, 100 private | 10: finance 22, law 16, accounting 14, investment banking 10, HR 10, insurance 7, healthcare 7, marketing 6, physical engineering 5, sales 3 (public set) | 250 experts, rubrics, model judge | Agent work | R |
| XpertBench (2604.02368) | 1,346 tasks, 80 categories | Finance, healthcare, law, education, research (STEM and humanities) | Expert rubrics of 15 to 40 points, model judge | Open-ended answers | R (abstract) |
| ProfBench (2510.18941) | over 7,000 response and criterion pairs | Physics, chemistry, finance, consulting | Human experts | Answers and judging | S |
| JobBench (2605.26329) | 130 tasks, 35 occupations, 10 job groups | Broad office work | 4,631 yes/no criteria by experts | Deliverable | R |
| Agents' Last Exam (2606.05405) | 1,490 instances, 150 public | 13 clusters, 55 subdomains; no physical work | 250+ experts, mostly checked by scripts | Agent work | R |
| $OneMillion-Bench (2603.07980) | 400 tasks | Law, finance, industry, healthcare, natural science | Expert rubrics | Deliverable | R (abstract) |
| DAYJOB (2610.01306) | 130 tasks | Healthcare 50, finance 80 | Rubrics, model judge | Agent work | R (abstract) |
| Remote Labor Index | 240 projects, 10 public | 23 of 64 Upwork categories; no physical work | Human evaluators, 94.4% agreement | Finished freelance projects | R |
| TheAgentCompany | 175 tasks | One simulated software company: engineering, product, HR, finance, admin | Scripts and model graders. MIT | Agent work | R |
| OfficeQA (Full, Pro, Pro V2) | 246, 133, 90 | One: US Treasury documents | Questions with fixed answers. CC BY-SA 4.0 | Reading and arithmetic over documents | R |
| OccuBench (2604.10866) | 100 scenarios, 382 instances | 10 industries, 65 domains | Tasks and tool worlds simulated by models | Agent work | R |
| EconEvals (2607.19375) | 226 benchmarks of 50 | Up to 1,016 O*NET occupations | Mostly synthetic prompts; a model judge states a preference | Preference | R |
| Humanity's Last Exam | 2,500 | Academic: maths 41%, biology and medicine 11%, computing 10% | Experts, reviewed by experts; kept only if models failed | Hard closed questions | R |
| MMLU-Pro | 12,032 | 14 disciplines; law 1,101, business 789, health 818 | Exam questions; a model wrote extra wrong options; expert review. MIT | Exam knowledge | R |
| SuperGPQA | 26,529 | 13 disciplines, 285 subfields; management 501, agriculture 485, education 484 | Textbook and web questions, experts and crowd, model filter. ODC-BY | Exam knowledge | R |
| Anthropic Economic Index | Monthly releases | O*NET tasks | Usage shares, not answers. CC BY | Where a model is used. It is a map, not a benchmark | R |

**System One benchmarks**, which ask for quick decisions:

| Benchmark | Size | Sector view | Labels | Seen |
|---|---|---|---|---|
| System1-Arena (2610.21244) | 92,125 questions, 105 tasks, 268 sources | "Professional domains" is one of 16 domains: 9 tasks, 8,313 questions | From the original public sets | R |
| OmniDecisionBench (2611.28924) | 192,975 records, 45 public sets | By skill, not by sector | From the original sets | R |
| MMDM (2611.14309) | 5,448 questions | 16 skill categories | Screened by five models | R |

### What they miss

- GDPval names real estate, government, manufacturing, professional services, healthcare and social assistance, finance and insurance, retail, wholesale, and information. These make up 75.7% of US GDP on its own figures.
- It leaves out 11 of the 20 NAICS sectors: agriculture (11), mining (21), utilities (22), construction (23), transport (48-49), management of companies (55), administrative services (56), education (61), arts (71), food and lodging (72), other services (81).
- Agents' Last Exam counts how many of its 55 subdomains older benchmarks reach: MMLU 26, HLE 20, GDPval 16, RLI 14. Sixteen older benchmarks together still leave 13 uncovered. (R)
- The professional ones score deliverables with rubrics, and often a model applies the rubric. They do not say at what probability a single yes/no can be acted on.
- The System One ones have the right shape but are organised by skill or by data set.

## 2. Benchmarks per sector

Size, labels and licence are as the source states them. "Outcome" says whether a later real event gives the answer.

| Sector | Benchmark | Size | Labels made by | Licence | Outcome? | Seen |
|---|---|---|---|---|---|---|
| Insurance | HICRIC appeals task (2508.03718) | 73,987 case descriptions; test set 9,745 | Real appeal outcomes (New York DFS, California CDI and DMHC). Models trained on about 1,000 hand-marked cases cut out the background text and set the "insufficient" class | Corpus card says CC BY-SA 4.0 | Yes, partly by model | R |
| | ClaimsBench (Taktile) | 1,260 cases | Claims written by models; code computes the answer; judge models helped to repair the key | Not found | No | R |
| | InsClaimBench (2610.09671) | 3,780 cases | Model-written cases, expert rules | CC BY 4.0 | No | R |
| | CoverageBench (coveragebench.org) | 1,050 claims | Fixed key | Not found | Not found | S |
| | InsureBench (insurebench.com) | Not found | Says "recorded outcome" | Not found | Claimed | S |
| Accounting, audit, tax | FinBalance (2606.15949) | 710 records, 230 with a forced inconsistency | Computed from the ledger | CC BY 4.0 data | No | R |
| | FinancialAuditBench (2609.32835) | 90 tasks, six synthetic engagements | Certified accountants | CC BY 4.0 (paper) | No | R |
| | AccountingBench (Mercor) | 100 tasks | Rubrics, model judge | Not found | No | S |
| | TaxCalcBench | 51 returns | Tax engine | Not found | No | N |
| Legal | LegalBench | 162 tasks (M) | Mostly lawyers and existing sets | Mixed | No | N |
| | CUAD, ContractNLI | Not noted | Expert annotators | CC BY 4.0 | No | N |
| | Harvey LAB | 1,200 to 2,010 tasks (counts differ) | Expert rubrics | MIT | No | N |
| | CLC-UKET (2409.08098) | About 19,000 cases | A model extracted facts and outcomes from real judgments | "All rights reserved" in the repository (S) | Yes, extracted by model | R (abstract) |
| | LexGLUE, European Court tasks | Not checked | Court's own findings | Not checked | Yes | M |
| Software | SWE-bench family | Varies | Unit tests | Varies | No | N |
| | PrimeVul | 435 pairs | Taken from security fixes | Not noted | Partly | N |
| Cybersecurity | CTIBench | 4,610 + 1,000 | NVD, CWE, CVSS and ATT&CK records | CC BY-NC-SA 4.0 | No | R |
| | SALAD-SOC | 2,778,424 alerts | Rules; its authors warn of leakage | CC BY 4.0 | No | R |
| | SEC-bench, CVE-Bench, CyberGym | 200 for SEC-bench | Working tests | Not noted | No | N |
| Healthcare | MedHELM | 35 benchmarks, 121 tasks | Mixed | Mixed | No | N |
| | MedCalc-Bench | Over 1,000 | Formulas and extraction; a 2026 audit doubts about 27% of test labels | Not noted | No | N, S |
| | HealthAdminBench | 135 tasks | Scripts and rubrics | Not noted | No | N |
| | chi-Bench | Not noted | Best score 28.0% | CC BY-SA 4.0 | No | N |
| Pharma and devices | TrialBench | 23 data sets, 8 tasks | Registry fields; some labels by GPT | One part is non-commercial | Yes for some | R |
| | CTO (trial outcomes) | About 125,000 trials | Several weak signals combined, model reads among them | Not found | Partly | S |
| | CT-ADE | 168,984 drug and event pairs | Registry results coded in MedDRA | MIT (code) | Yes | R |
| Science | SPOT | 83 papers, 91 errors | Errors confirmed by authors or retraction | CC BY 4.0 | Yes | R |
| | FLAWS | 713 | Errors put in by a model | Not found | No | S |
| | PaperAudit-Bench | 220 papers, 2,200+ errors | Synthetic errors | Not found | No | S |
| Government | CAN-Bench | 1,528, gated | Not found | CC BY-NC 4.0 | No | S |
| | CitizenQuery-UK | 22,000+ | Synthetic questions from gov.uk | Not found | No | S |
| | Procurement Bench V1 | 12 tasks, private | Model judge, human review | Not found | No | S |
| Education | TutorBench | 1,490 | Rubric, model judge | CC BY-NC-ND 4.0 (paper) | No | S |
| | SAS-Bench | 1,030 questions, 4,109 answers | Answers written by models, scored by experts | Not found | No | S |
| | EduBench | 4,000+ situations | Synthetic | MIT | No | S |
| HR and labour | WorkRB | 13 tasks, 28 languages | ESCO taxonomy and existing sets | Apache 2.0 | No | S |
| | TalentCLEF 2026 | Not found | Synthetic CVs, human judgments | CC BY 4.0 | No | S |
| Customer service and office | tau-bench | 50 airline, 114 retail, 114 telecom, and banking | End state of a simulated database | Not found | No | R |
| | CRMArena-Pro | 4,280 queries, 22 tasks | Synthetic company | CC BY-NC 4.0 | No | R |
| | WorkArena++ | 682 tasks | Scripts | Not found | No | S |
| | ABCD, BANKING77 | Not noted | Human labels | MIT, CC BY 4.0 | No | R, S |
| Retail | Amazon ESCI | 2,621,738 judgements | At least three human annotators | Apache 2.0 | No | R |
| | WANDS, WDC Products | Not noted | Human labels; product identifiers | MIT, not noted | No | S |
| | Shopping MMLU | Not found | Mixed | Apache 2.0 | No | S |
| Manufacturing | FailureSensorIQ | 8,296 questions | From ISO documents | CC BY 4.0 | No | R |
| | AssetOpsBench | 141 scenarios | Experts | Not found | No | R |
| | RECALL-MM | 6,874 recalls | Hazard label by GPT-4o; 100 checked by people | Not found | Real records, model labels | R |
| Energy | ElecBench (CEPRI) | 34,030 entries, Chinese | Not found | Not found | No | S |
| | PowerGridQA | 28,000+ | Textbook questions and synthetic ones | "Other" | No | S |
| Construction, real estate | AEC-Bench | 196 tasks | Experts | Apache 2.0 | No | S |
| | AECBench | 4,800, Chinese | Engineers | CC BY-NC | No | S |
| | CSDataset (2508.09203) | Not found | US safety regulator's records | Not found | Yes for some | R (abstract) |
| | SafeBuild-Bench (2608.00068) | 3,314 tasks | Expert-checked photographs | Not found | No | R (abstract) |
| Transport and customs | ATLAS (2509.18400) | 18,731 US rulings, 2,992 codes | Customs rulings | MIT on the model card (S) | Official decision | R (abstract) |
| | HS-BENCH (NLLP 2026) | 1,390 descriptions | Customs rulings | Not found | Official decision | S |
| | CustomsBench | 2,520 tasks, 400 public | Computed | Apache 2.0 (public part) | No | S |
| Agriculture and food | AgroBench | 4,342 image questions | One PhD annotator | None stated | No | R |
| | CROP | 5,045 questions | Model-assisted | Not found | No | S |
| | FoodMonitor (2605.24503) | 477 kitchen videos, 3,307 violations | Human annotation | Not found | No | R (abstract) |
| Media and telecom | AdCompliance | 7,752 Japanese adverts | A company's own reviewers | Unclear | Real decision | R |
| | Open Telco (GSMA) | 20,588 on one page, 16,866 on another | Mixed; TeleQnA was model-assisted | Mixed; TeleQnA MIT | No | R |

Two lessons from this table:

1. **Leakage is the usual fault.** HICRIC had to cut out the reviewer's reasoning because it gives the answer away. A multi-language legal set scored 96% with keywords alone (N). SALAD's authors warn of the same thing. `denied_claim_overturned` in `instinctbench/sectors/insurance.py` uses one of the three sources that HICRIC uses. It is therefore not the first benchmark of that decision. What is new is the label straight from the field, with no model in between.
2. **Many "industry" benchmarks are written by models.** That holds for the best known insurance, CRM and occupation sets above.

## 3. How the sector list was chosen

Three lists were compared.

- **NAICS** has 20 sectors. It is the usual frame for "all sectors". It is poor at showing decisions: legal, accounting and software all sit in sector 54, and insurance sits inside 52.
- **O*NET and BLS occupations** show who takes repeatable decisions. O*NET lists 1,016 occupations and 18,796 tasks (R, through EconEvals).
- **GDPval** picks by share of GDP. That drops transport, energy, farming and education.

People in occupations whose work is largely repeatable decisions, from the BLS wage survey of May 2025 (all occupations: 155,495,730). Read directly. The grouping is ours. Workers in these jobs do other things too, so this is an upper bound and not a count of decisions.

| Sector id | Occupations added up | People |
|---|---|---|
| `office-support` | Customer service representatives 2,595,750; secretaries and assistants 3,284,600; general office clerks 2,464,940; data entry 127,080 | 8,472,370 |
| `education` | School and special education teachers | 4,373,040 |
| `healthcare` | Registered nurses 3,379,720; pharmacists 321,970; medical records specialists 194,720 | 3,896,410 |
| `accounting` | Accountants and auditors 1,449,500; bookkeeping clerks 1,373,680; billing clerks 404,060; payroll clerks 153,140; tax preparers 76,480 | 3,456,860 |
| `software` | Developers 1,687,890; user support 717,190; testers 186,740 | 2,591,820 |
| `transport-logistics` | Shipping clerks 816,870; logisticians 251,040; dispatchers 202,810; cargo agents 97,670; baggage screeners 50,290; inspectors 24,500 | 1,443,180 |
| `legal` | Lawyers 754,500; paralegals 392,880; adjudicators 16,370 | 1,163,750 |
| `manufacturing` | Inspectors and testers 597,370; planning clerks 390,160; safety specialists 140,610 | 1,128,140 |
| `hr-labor` | HR specialists 912,430; HR assistants 90,220 | 1,002,650 |
| `construction-real-estate` | Property managers 311,180; cost estimators 224,220; building inspectors 146,720; appraisers 57,070 | 739,190 |
| `insurance` | Adjusters 324,230; claims and policy clerks 214,260; underwriters 105,420 | 643,910 |
| `retail-wholesale` | Buyers 491,430; order clerks 75,200 | 566,630 |
| `finance` | Loan officers 274,330; financial examiners 67,830; credit analysts 64,390 | 406,550 |
| `public-administration` | Court and licence clerks 179,750; benefit eligibility interviewers 154,800; tax examiners 56,610 | 391,160 |
| `cybersecurity` | Information security analysts | 190,650 |
| `pharma-devices`, `science-research` | Medical scientists | 172,340 |
| `media-telecom` | Editors | 91,690 |
| `agriculture-food` | Produce graders 25,180; agricultural inspectors 14,410 | 39,590 |
| `energy-environment` | Not found as a separate group in the parts of the table we read | not found |

Compliance officers (417,070) work in every sector and are not in the table. Some rows of the BLS table were read only in part.

**What this says.** Office and customer service work is the largest group and has the weakest public data. Small groups still matter where one wrong decision is costly: food inspectors, transport inspectors, building inspectors.

## 4. The sector map

Ids `insurance`, `accounting`, `legal` and `software` match the sector work that had already started in the repo. The other ids are proposals.

| # | id | Display name | NAICS |
|---|---|---|---|
| 1 | `finance` | Finance (published: 92 kinds) | 52 without 524; also touches 55 |
| 2 | `insurance` | Insurance | 524 |
| 3 | `accounting` | Accounting, audit and tax | 5412 |
| 4 | `legal` | Legal services and courts | 5411, part of 922 |
| 5 | `software` | Software engineering and IT | 5415, 5132, 518 |
| 6 | `cybersecurity` | Cybersecurity | cuts across; 5415 |
| 7 | `healthcare` | Healthcare | 621, 622, 623 |
| 8 | `pharma-devices` | Medicines and medical devices | 3254, 3391 |
| 9 | `science-research` | Science and research | 5417 |
| 10 | `public-administration` | Government and public services | 92, 624 |
| 11 | `education` | Education | 61 |
| 12 | `hr-labor` | Hiring, workplace and labour | 5613; cuts across, also head offices (55) |
| 13 | `office-support` | Customer service and office support | 56 without 5613 and 562; also 81 |
| 14 | `retail-wholesale` | Retail, wholesale and e-commerce | 42, 44-45 |
| 15 | `manufacturing` | Manufacturing and product safety | 31-33 without 3254, 3391, 311, 312 |
| 16 | `energy-environment` | Energy, utilities, mining and environment | 21, 22, 562 |
| 17 | `construction-real-estate` | Construction, engineering and real estate | 23, 53, 5413 |
| 18 | `transport-logistics` | Transport, customs and logistics | 48-49 |
| 19 | `agriculture-food` | Agriculture, food and hospitality | 11, 311, 312, 72 |
| 20 | `media-telecom` | Media, advertising and telecom | 51 without 5132 and 518, 5418, 71 |

**Still not covered:** management consulting (5416), design (5414), veterinary work (5419), gambling and sport as businesses (71), repair and personal care (81), defence and the military (part of 92), and all physical work.

In the tables below, "Label" says where an answer could come from without a model. "Benchmark" names one that already covers the decision with labels not made by a model. "—" means none found. Rows marked † have a label source that we could not reach or have not checked. All these are candidates, not promises. Each must still pass `docs/SECTOR_GUIDE.md`.

### 4.1 Finance (`finance`)

Published and frozen: 92 kinds in 24 areas. See `data/release/docs/families.md`. Some kinds already stand for other sectors: storm and disaster losses, mine and vehicle safety, audit findings, tariff headings, occupation codes. New sectors should not repeat them. Known gaps from the earlier notes: derivatives and currency trading, private markets outside the US.

### 4.2 Insurance (`insurance`)

| Decision | Label | Benchmark |
|---|---|---|
| Decide whether a denied health claim should be overturned on review | Later review decision (California IMR) | HICRIC, partly by model |
| Decide which kind of denial a case is: not necessary, experimental, or emergency | IMR `Type` | — |
| Route an appealed claim to the right clinical reviewer | IMR `TreatmentCategory` | — |
| Decide whether a consumer complaint against an insurer is confirmed | Texas `complaint_confirmed_code` | — |
| Sort a complaint by reason and line of cover | Texas `reason`, `coverage_type` | — |
| Decide whether a paid claim was coded correctly | CERT `Review Decision`, `Error Code` | — |
| Decide whether two procedures may be billed together | NCCI edit table, joined by code | — |
| Decide whether a flood claim is payable, and if not, why | FEMA non-payment reason † | — |
| Check that a payment equals loss less deductible, within the limit | Arithmetic | ClaimsBench (computed key, model-written claims) |
| Decide whether a policy clause covers an event | Court ruling † | LegalBench insurance task (crowd votes) |
| Accept, refer or decline a risk | No public record found | Snorkel set (synthetic) |

### 4.3 Accounting, audit and tax (`accounting`)

| Decision | Label | Benchmark |
|---|---|---|
| Check that a statement or ledger adds up | Arithmetic, injected error | FinBalance |
| Decide which line a figure belongs to | Filer's own tag | FinTagging (N) |
| Decide whether published accounts will be restated | Later amended filing † | — |
| Decide whether an audit finding is a material weakness | Auditor's flag (already in finance) | InstinctBench |
| Decide whether an audit finding will come back next year | Next year's report | — |
| Decide which auditing standard a deficiency breaks | Citation in the inspection report | — |
| Decide whether a group qualifies for tax exemption | IRS ruling letters | — |
| Decide which section of the tax code a question falls under | Number on the ruling | — |
| Compute tax due and check a return | Arithmetic under a stated rule | TaxCalcBench, SARA (N) |
| Decide which return schedule must be filed | Form rules, checked by code | — |
| Match an invoice to an order and a receipt | Injected error on a true record | — |

### 4.4 Legal services and courts (`legal`)

| Decision | Label | Benchmark |
|---|---|---|
| Predict whether an appeal court will reverse | Court's disposition | — |
| Predict whether a tribunal claim succeeds | Published decision | CLC-UKET (model-extracted) |
| Say which rights article a case turns on | Court record | LexGLUE (M) |
| Sort a new case by type of claim | FJC `nature of suit` | — |
| Predict how a civil case will end: settled, dismissed, judgment | FJC disposition | — |
| Decide whether a cited case is still good law | Later overruling | — |
| Check that a quotation or a citation is right | Injected error | — |
| Decide on which ground a patent claim was rejected | Office action codes | — |
| Decide whether a trademark is refused, and why | Case file events | — |
| Decide whether a clause is present in a contract | Expert annotation only | CUAD, ContractNLI |
| Decide whether a domain name should be transferred | WIPO panel result | — |
| Decide whether a filing deadline was met | Arithmetic under a stated rule | — |

### 4.5 Software engineering and IT (`software`)

| Decision | Label | Benchmark |
|---|---|---|
| Decide whether a pull request will be merged | Later merge event | — |
| Decide whether a change will be reverted | Later revert commit | — |
| Set the severity of a bug | Bugzilla `severity` | — |
| Route a bug to the right component | Bugzilla `component` | — |
| Decide whether a report is a duplicate, invalid or real | Bugzilla `resolution` | — |
| Say what a function returns | Running the code | CRUXEval (M) |
| Decide whether a patch passes the tests | Running the tests | SWE-bench family |
| Decide whether an update breaks compatibility | Version number and registry | — |
| Decide whether a dependency has a known flaw | OSV version ranges | — |
| Decide which answer solved a question | Accepted answer mark | — |
| Decide whether a licence allows a use | Published licence matrix | — |

### 4.6 Cybersecurity (`cybersecurity`)

| Decision | Label | Benchmark |
|---|---|---|
| Decide whether a flaw will be used in attacks | Later entry in CISA KEV | — |
| Set the severity of a flaw | NVD CVSS by analysts | CTIBench, System1-Arena |
| Name the weakness type | NVD CWE | CTIBench, System1-Arena |
| Map an observed act to an attack technique | ATT&CK examples | CTIBench |
| Decide whether a product version is affected | NVD or OSV ranges | — |
| Decide how a breach happened and where the data was | HHS breach portal fields | — |
| Decide whether an alert is a true positive | Rule-made only | SALAD-SOC (authors warn) |
| Decide whether a message is phishing | Old mail corpora only | — |
| Decide whether a code change fixes a security flaw | Commit linked from a CVE record | PrimeVul |

### 4.7 Healthcare (`healthcare`)

| Decision | Label | Benchmark |
|---|---|---|
| Choose the diagnosis code for a description | ICD-10-CM index and table | — with open data; others need patient-record access (M) |
| Decide whether a code may be the main diagnosis | CMS code edits | — |
| Decide whether a service is medically necessary | Review decision (IMR, CERT) | HICRIC |
| Compute a clinical score or dose | Arithmetic under a stated formula | MedCalc-Bench |
| Triage an emergency visit | Triage level by nurses † | System1-Arena (KTAS) |
| Decide how serious a nursing home fault is | Inspector's scope and severity † | — |
| Decide whether two medicines should not be combined | Label section | — |
| Decide whether a provider may bill Medicare | CMS revocation list | — |
| Decide whether a study supports a treatment claim | Abstract's stated finding | PubMedQA (M) |

Two warnings. Labels from reviewers are decisions, not patient outcomes. Open data on triage and treatment is thin, and we did not find a good source.

### 4.8 Medicines and medical devices (`pharma-devices`)

| Decision | Label | Benchmark |
|---|---|---|
| Decide whether a side-effect report is serious | FAERS `serious` | — |
| Code a side effect in the standard term | FAERS reaction term | CT-ADE (related) |
| Set the class of a recall: I, II or III | openFDA `classification` | — |
| Find the root cause of a device recall | openFDA `root_cause_description` | — |
| Set the risk class of a device | openFDA `device_class` | — |
| Decide whether a trial will stop early | ClinicalTrials.gov `overallStatus` | TrialBench, CTO (partly model) |
| Sort why a trial stopped | Free text only; no coded field found | — |
| Say which phase a trial is | Registry field | TrialBench |
| Decide whether a trial met its main goal | Posted p-value and stated threshold | CTO (partly model) |
| Decide whether a warning belongs on the label | Later boxed warning † | — |
| Decide whether an inspection needs official action | FDA inspection classification † | — |

### 4.9 Science and research (`science-research`)

| Decision | Label | Benchmark |
|---|---|---|
| Decide whether a paper will be retracted | Retraction Watch | SPOT (91 errors) |
| Say why a paper was retracted | Retraction Watch reason codes | — |
| File a paper under the right field | arXiv category, MeSH | Several older sets (M) |
| Decide which funder or panel should review a proposal | NIH institute, study section | — |
| Check that a table agrees with the text | Injected error | FLAWS (model-made errors) |
| Check a reported statistic | Recomputed from the numbers shown | — |
| Decide whether a claim follows from an abstract | Injected error | SciFact (M, expert labels) |
| Decide whether a paper will be accepted | OpenReview decision † | Several sets (M) |
| Say what type of study a paper reports | PubMed publication type | — |

### 4.10 Government and public services (`public-administration`)

| Decision | Label | Benchmark |
|---|---|---|
| Route a citizen's request to the right office | 311 `agency` | — |
| Sort a request by type | 311 `complaint_type` | — |
| Decide whether a ticket or summons will be dismissed | OATH hearing result, ECB `hearing_status` | — |
| Decide whether a benefits appeal succeeds | Board decision † | — |
| Decide which benefit rule a household meets | Arithmetic under a stated rule | — |
| Sort a purchase as goods, works or services | Contract notice field (in finance) | InstinctBench |
| Decide whether a contract needs open competition | Threshold rule and notice | — |
| Decide whether a rule is final, proposed or corrected | Federal Register (in finance) | InstinctBench |
| Decide whether a notice will be corrected later | Later correction notice | — |
| Decide whether a record can be released | FOIA exemption cited; agency totals only | — |
| Decide whether a licence should be issued | Licence status register | — |

### 4.11 Education (`education`)

| Decision | Label | Benchmark |
|---|---|---|
| Score a short answer or an essay | Human raters | ASAP and similar sets, used in System1-Arena |
| Decide whether a student is at risk of failing | OULAD `final_result` | — |
| Set the grade of a school after inspection | Ofsted grade | — |
| Decide whether an answer to a question is right | Item key, arithmetic | Many |
| Name the mistake a pupil made | Annotators only | — |
| Match a lesson to a curriculum standard | Publisher's alignment † | — |
| Say what level a course or text is | Publisher's level | — |
| Classify a degree programme | IPEDS programme code | — |
| Decide whether credit transfers | No open record found | — |

This is a weak sector. Scores by paid raters are not on the guide's list of label origins.

### 4.12 Hiring, workplace and labour (`hr-labor`)

| Decision | Label | Benchmark |
|---|---|---|
| Match a job title to a standard occupation | O*NET alternate titles, ESCO | WorkRB |
| Decide which skills a job needs | ESCO essential and optional links | WorkRB |
| Decide whether an unfair dismissal claim succeeds | UK tribunal decision | CLC-UKET (model-extracted) |
| Say which employment right a claim is about | Tribunal jurisdiction code | CLC-UKET (model-extracted) |
| Decide whether a wage-hour breach happened, and which law | US Labor Department case data † | — |
| Code a workplace injury | Safety regulator's codes † | CSDataset (construction) |
| Decide whether an injury must be reported | Stated rule | — |
| Decide whether an unfair labour charge has merit | NLRB later status | — |
| Compute overtime or final pay | Arithmetic under a stated rule | — |
| Decide whether a candidate fits a job | No open real record; high risk of bias | TalentCLEF (synthetic CVs, human labels) |

### 4.13 Customer service and office support (`office-support`)

| Decision | Label | Benchmark |
|---|---|---|
| Sort a complaint by product or issue | FCC `issue_type`, `issue` | InstinctBench `complaint_product` for finance |
| Say through which channel and with what problem a customer came | FCC `method`, `issue` | — |
| Recognise what a customer wants | Human labels | BANKING77, ABCD |
| Decide the next step under a policy | Action a person took | ABCD, tau-bench (simulated) |
| Send a case on to a specialist | Human handover in ABCD | ABCD |
| Decide what kind of document this is | Archive's own document type | Document image sets (M) |
| Check a form for missing or wrong fields | Injected error | — |
| Check a date, total or address against the source | Injected error | — |
| Merge or keep apart two contact records | Register identifiers | — |
| Decide whether a message is spam | Corpus folders | — |

### 4.14 Retail, wholesale and e-commerce (`retail-wholesale`)

| Decision | Label | Benchmark |
|---|---|---|
| Put a product in the right category | Shopify taxonomy, Open Food Facts | Shopping MMLU (mixed) |
| Decide whether two listings are the same product | Shared barcode or product number | WDC Products |
| Decide whether a result fits a search | Human judgement | ESCI, WANDS |
| Decide whether a product is under recall | CPSC and NHTSA records | — |
| Decide whether a barcode is valid | Check digit | — |
| Check pack size, unit price or discount | Arithmetic | — |
| Decide whether a review is helpful | Vote counts | — |
| Say how many stars a review gave | Reviewer's own rating | Many (M) |
| Decide which allergens or claims a label supports | Label fields, written by volunteers | — |
| Forecast whether an item will run out | No open record found | — |

### 4.15 Manufacturing and product safety (`manufacturing`)

| Decision | Label | Benchmark |
|---|---|---|
| Decide what remedy a recall needs: refund, repair, replace | CPSC `RemedyOptions` | — |
| Say what hazard a defect causes | CPSC hazard text; the coded field was empty in our sample | RECALL-MM (model labels) |
| Decide whether complaints will lead to a recall | Later NHTSA recall | — |
| Name the failed part from a complaint | NHTSA component (in finance) | InstinctBench |
| Name the kind of surface fault from measurements | UCI steel plates | — |
| Decide whether a unit passes final test | UCI SECOM | — |
| Decide whether a reading is within tolerance | Arithmetic | — |
| Match a symptom to a failure mode | Standards tables | FailureSensorIQ |
| Set the risk level of an unsafe product | EU Safety Gate risk field | — |
| Decide whether an aircraft part defect needs action | Later FAA directive | — |

### 4.16 Energy, utilities, mining and environment (`energy-environment`)

| Decision | Label | Benchmark |
|---|---|---|
| Decide whether a site is in significant violation | EPA ECHO flags | — |
| Decide whether a discharge is over its permit limit | Arithmetic on reported values | — |
| Decide which penalty tier a violation gets | EPA case records | — |
| Set the class and severity of a mine accident | MSHA (in finance) | InstinctBench |
| Name the cause of an offshore incident | BSEE records | — |
| Name the cause of a pipeline incident | PHMSA `cause` † | — |
| Say what fuel or plant type a unit is | EIA-860 † | — |
| Decide how serious a nuclear finding is | NRC colour finding † | — |
| Decide whether a power cut must be reported | DOE rule and record † | — |
| Say how a chemical release was handled | TRI fields | — |

### 4.17 Construction, engineering and real estate (`construction-real-estate`)

| Decision | Label | Benchmark |
|---|---|---|
| Set how serious a building violation is | New York ECB `severity`, housing `class` | — |
| Decide whether a building violation will be dismissed | ECB `hearing_status` | — |
| Decide which kind of permit work needs | Chicago `permit_type` | — |
| Predict whether planning permission is granted | UK planning records † | — |
| Decide whether an assessed value is fair against the sale price | Connecticut sales (in finance) | InstinctBench |
| Say what kind of property a sale is | Connecticut, UK Land Registry | — |
| Give a home its energy rating | UK certificate band; needs a login † | — |
| Name the hazard on a site | Safety regulator's codes † | CSDataset, SafeBuild-Bench (photos) |
| Check a bill of quantities | Arithmetic, injected error | — |
| Decide whether a drawing agrees with the specification | Expert | AEC-Bench |

### 4.18 Transport, customs and logistics (`transport-logistics`)

| Decision | Label | Benchmark |
|---|---|---|
| Name the cause of a rail accident | FRA `primaryaccidentcause` | — |
| Name the type of a rail accident | FRA `accidenttype` | — |
| Decide how badly an aircraft was damaged | NTSB damage field | — |
| Name the probable cause of an aviation accident | NTSB findings, a later report | — |
| Decide whether an unsafe condition needs an urgent directive | Federal Register rule type | — |
| Take a truck or driver off the road | FMCSA out-of-service count | — |
| Choose the tariff code for goods | Customs ruling (tariff heading is in finance) | ATLAS, HS-BENCH |
| Decide whether a ruling will be revoked | Later ruling † | — |
| Decide whether a shipment is dangerous goods | Hazard table lookup | — |
| Decide whether a flight will be late | BTS on-time data | — |
| Compute demurrage or chargeable weight | Arithmetic under a stated rule | CustomsBench (related) |

### 4.19 Agriculture, food and hospitality (`agriculture-food`)

| Decision | Label | Benchmark |
|---|---|---|
| Set the class of a food recall | openFDA `classification` | — |
| Decide whether a kitchen passes inspection | Chicago `results` | — |
| Decide whether a hygiene breach is critical | New York `critical_flag` | FoodMonitor (video) |
| Decide whether a place will fail its next inspection | Later Chicago inspection | — |
| Name the cause of a crop loss | USDA cause of loss | — |
| Decide what risk a food alert carries | EU RASFF risk decision † | — |
| Decide whether a pesticide may be used on a crop | EPA label | — |
| Decide how processed a food is | Open Food Facts `nova_group`, computed by its rules | — |
| Compute a nutrition grade | Published formula | — |
| Decide whether an organic certificate is valid | USDA register status | — |
| Name a pest or disease from a photo | Annotators | AgroBench |

### 4.20 Media, advertising and telecom (`media-telecom`)

| Decision | Label | Benchmark |
|---|---|---|
| Decide whether an advert breaks the code | UK ASA ruling | AdCompliance (Japan, company reviewers) |
| Say which rule an advert breaks | ASA rule cited | — |
| Decide whether a broadcast broke the code | Ofcom ruling † | — |
| Sort a telecom complaint | FCC `issue_type`, `issue` | — |
| Decide whether a claim in the news is true | Fact-checker's rating | LIAR and similar (M) |
| Decide whether a domain copies a brand | WIPO panel result | — |
| Decide whether a political advert file is complete | FCC public file | — |
| Name the cause of a network fault | Operator data, not open | TeleLogs (labels not checked) |
| Decide whether a call is an unwanted robocall | FTC and FCC complaint type † | — |
| Decide whether a story needs a correction | Later correction notice † | — |

## 5. Sources

Counts were read from the address on 30 December 2026 unless marked. "US public" means the publisher marks it as US government work or it is a federal record. The terms page must still be read before use, as the guide asks. A blank licence is never a permission.

All 109 addresses below were requested once more at the end. API roots at ERIC, Bugzilla, arXiv and OSV answer only with a query, and answered with one. The New York hearings and rail accident addresses answered with a small query and timed out without a row limit.

### Insurance, accounting, legal

| Source and publisher | Address | Licence | Size | Label field | Status |
|---|---|---|---|---|---|
| Independent Medical Review, California DMHC | https://data.chhs.ca.gov/dataset/independent-medical-review-imr-determinations-trend | Portal terms; the record names no licence | 42,749; about 22,500 mention "Overturned" | `Determination`, `Type`, `TreatmentCategory` | API OK. The HTML page shows a bot check |
| Insurance complaints, Texas TDI | https://data.texas.gov/resource/ubdr-4uff.json | None named in the record | 312,985; confirmed 59,298 | `complaint_confirmed_code`, `reason` | OK |
| CERT claim reviews, CMS | https://data.cms.gov/data-api/v1/dataset/6395b458-2f89-4828-8c1a-e1e16b723d48/data | US public | 161,901 in the 2026 file; `Review Decision` is "Disagree" on 24,632; 3,175 carry the code "Overturned". A file for each year since 2011 | `Review Decision`, `Error Code` | OK. Codes only, no text |
| NCCI edits, CMS | https://www.cms.gov/medicare/coding-billing/national-correct-coding-initiative-ncci-edits/medicare-ncci-procedure-procedure-ptp-edits | Procedure codes belong to the AMA; check | not found | Edit pair and modifier flag | Page OK |
| Flood claims, FEMA | https://www.fema.gov/openfema-data-page/fima-nfip-redacted-claims-v2 | US public | not found | Non-payment reason | BLOCKED |
| External appeals, New York DFS | https://www.dfs.ny.gov/public-appeal/search | not found | not found | Decision | BLOCKED |
| Single audits, Federal Audit Clearinghouse | https://app.fac.gov | US public | not found | Finding type, repeat finding | Web OK; API needs a KEY |
| Inspection reports, PCAOB | https://pcaobus.org/oversight/inspections/firm-inspection-reports | Site terms; check | not found | Standard cited | Page OK |
| Form 990 returns, IRS | https://www.irs.gov/charities-non-profits/form-990-series-downloads | US public | not found | Filed fields; amended returns | Page OK |
| Written determinations, IRS | https://www.irs.gov/written-determinations | US public | not found | Code section, outcome in text | Page OK |
| SEC filings and data sets | https://www.sec.gov | US public | not found | Restatement items, tags | BLOCKED for a client without a contact address |
| Bulk case data, CourtListener | https://www.courtlistener.com/help/api/bulk-data/ | "Free of known copyright restrictions" | not found | Disposition, citations | OK; API needs a KEY |
| Integrated Database, Federal Judicial Center | https://www.fjc.gov/research/idb | US public | not found | Nature of suit, disposition | OK. Codes only |
| Employment tribunal decisions, UK government | https://www.gov.uk/employment-tribunal-decisions | Open Government Licence; check the page | 136,554 | Jurisdiction code; outcome is in the text | API OK |
| Find Case Law, UK National Archives | https://caselaw.nationalarchives.gov.uk/atom.xml | Its own licence; check computational use | not found | Appeal outcome in text | OK |
| Office actions, USPTO | https://www.uspto.gov/ip-policy/economic-research/research-datasets/office-action-research-dataset-patents | US public | not found | Rejection ground | Page OK |
| Trademark case files, USPTO | https://www.uspto.gov/ip-policy/economic-research/research-datasets/trademark-case-files-dataset | US public | About 12.7 million (page text, cut off) | Status and events | Page OK |
| Supreme Court Database | http://scdb.wustl.edu | CC BY-NC 3.0 | not found | Winning party | OK, but **the licence rules it out** |

### Software and cybersecurity

| Source and publisher | Address | Licence | Size | Label field | Status |
|---|---|---|---|---|---|
| GH Archive | https://www.gharchive.org/ | Code licences vary; check terms | Hourly files, very large | Merged flag, later revert | OK |
| Bugzilla, Mozilla | https://bugzilla.mozilla.org/rest/bug | Check | not found | `severity`, `component`, `resolution` | OK |
| OSV, Google and others | https://api.osv.dev | Varies by feed | not found | Affected versions | OK |
| npm registry | https://registry.npmjs.org | Varies | not found | Versions, deprecation | OK |
| Stack Exchange dump | https://archive.org/details/stackexchange | CC BY-SA | not found | Accepted answer | OK; share-alike |
| NVD, NIST | https://services.nvd.nist.gov/rest/json/cves/2.0 | US public | 456,439 | CVSS, CWE, versions | OK |
| Known Exploited Vulnerabilities, CISA | https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json | Check (CC0, M) | 1,882 | Presence, `dateAdded`, ransomware flag | OK |
| ATT&CK, MITRE | https://github.com/mitre-attack/attack-stix-data | Free use with MITRE's notice | not found | Technique of each example | OK |
| Breach portal, HHS | https://ocrportal.hhs.gov/ocr/breach/breach_report.jsf | US public | not found | Type of breach, location | OK |
| EPSS, FIRST | https://api.first.org/data/v1/epss | Check | 436,592 | **A model's score: not a label** | OK |
| URLhaus, abuse.ch | https://urlhaus.abuse.ch | — | — | Threat type | KEY |

### Healthcare, medicines, science

| Source and publisher | Address | Licence | Size | Label field | Status |
|---|---|---|---|---|---|
| ICD-10-CM, CMS and CDC | https://www.cms.gov/medicare/coding-billing/icd-10-codes | US public | not found | Code, code edits | Page OK |
| Revoked providers, CMS | https://data.cms.gov/data-api/v1/dataset/a6496a7d-4e19-479a-a9ad-d4c0a49e07c3/data | US public | not found | Reason for revocation | Listed in the catalogue; rows not read |
| Nursing home deficiencies, CMS | https://data.cms.gov/provider-data | US public | not found | Scope and severity | BLOCKED |
| Emergency visits (NHAMCS), CDC | https://www.cdc.gov/nchs/nhamcs/documentation/index.html | US public | not found | Triage level | BLOCKED |
| Drug events, openFDA | https://api.fda.gov/drug/event.json | openFDA terms (CC0, M) | 21,054,159 | `serious` and its reasons | OK |
| Drug recalls, openFDA | https://api.fda.gov/drug/enforcement.json | same | 18,237: class I 1,766, II 14,743, III 1,726 | `classification` | OK |
| Device recalls, openFDA | https://api.fda.gov/device/enforcement.json and https://api.fda.gov/device/recall.json | same | 40,821 enforcement records | `classification`, `root_cause_description` | OK |
| Device classes, openFDA | https://api.fda.gov/device/classification.json | same | 7,108 | `device_class` | OK |
| Drug labels, openFDA | https://api.fda.gov/drug/label.json | same | 266,582 | Section headings | OK |
| Trials, ClinicalTrials.gov | https://clinicaltrials.gov/api/v2/studies | US public; check terms | 339,292 completed; 35,069 terminated; 17,156 withdrawn; 81,671 with results; 48,170 give a reason for stopping | `overallStatus`, phase, p-values | **Corrected 30 December:** `robots.txt` disallows `/api/`, so no sector uses it |
| Inspections, FDA | https://datadashboard.fda.gov/oii/cd/inspections.htm | US public | not found | Inspection class | Page OK; data not reached |
| Retraction Watch, Crossref | https://gitlab.com/crossref/retraction-watch-data | Check (open, M) | not found; Crossref shows 83,037 retraction notices | Reason, type of notice | OK, dated 29 Dec 2026 |
| PubMed, NLM | https://eutils.ncbi.nlm.nih.gov | Abstracts keep their own copyright | 36,482 retracted | MeSH, publication type | OK |
| arXiv API | https://export.arxiv.org/api/query | Metadata CC0 (M) | not found | Main category | OK |
| Awards, US National Science Foundation | https://api.nsf.gov/services/v1/awards.json | US public | not found | Programme | OK |
| Reviews, OpenReview | https://api2.openreview.net | not found | not found | Decision | BLOCKED |

### Government, education, labour, office

| Source and publisher | Address | Licence | Size | Label field | Status |
|---|---|---|---|---|---|
| 311 requests, New York City | https://data.cityofnewyork.us/resource/erm2-nwe9.json | None named in the record; check city terms | 23,644,953 | `agency`, `complaint_type` | OK |
| Hearings (OATH), New York City | https://data.cityofnewyork.us/resource/jz4z-kudi.json | same | not found | `hearing_result` | OK |
| Federal Register, US National Archives | https://www.federalregister.gov/api/v1/documents | US public | not found | `type`, `action`, corrections | OK |
| Contracts Finder, UK government | https://www.contractsfinder.service.gov.uk | Open Government Licence; check | not found | Procedure, value, category | OK |
| Awards, USAspending | https://www.usaspending.gov | US public | not found | Competition, product code | Page OK |
| Veterans' appeals, US VA | https://www.va.gov/vetapp24/ | US public | not found | Outcome | BLOCKED. Copies on Hugging Face are machine-labelled and non-commercial, or carry no provenance |
| Learning analytics (OULAD), Open University | https://archive.ics.uci.edu/dataset/349 | CC BY 4.0 | About 32,600 student records (M) | `final_result` | OK |
| School inspections, Ofsted | https://www.gov.uk/government/statistical-data-sets/monthly-management-information-ofsteds-school-inspections-outcomes | Open Government Licence; check | not found | Grades | OK |
| ERIC, US Department of Education | https://api.ies.ed.gov/eric | Check | 167,016 for "reading" | Descriptors, education level | OK |
| Colleges, IPEDS and College Scorecard | https://nces.ed.gov/ipeds and https://collegescorecard.ed.gov/data | US public | not found | Programme code, completion | OK |
| Essay and short-answer scores (ASAP), Kaggle | https://www.kaggle.com/c/asap-sas | Competition rules; account needed | not found | Rater scores | KEY |
| O*NET, US Department of Labor | https://www.onetcenter.org/database.html | CC BY 4.0 | 1,016 occupations | Titles, tasks, ratings | OK |
| ESCO, European Commission | https://ec.europa.eu/esco/api | Check | not found | Occupation and skill links | OK |
| Elections and charges, NLRB | https://www.nlrb.gov/reports/graphs-data/recent-election-results | US public | not found | Status, result | Page OK |
| Enforcement data, US Labor Department | https://dataportal.dol.gov/datasets | US public | not found | Violation type, penalty | Catalogue page OK; data not reached |
| Severe injuries, OSHA | https://www.osha.gov/severe-injury-reports | US public | not found | Event, body part, source codes | BLOCKED |
| Consumer complaints, FCC | https://opendata.fcc.gov/resource/3xyp-aqkj.json | US public (stated) | 3,849,392 | `issue_type`, `issue`, `method` | OK. No complaint text seen |
| Industry documents, UCSF | https://www.industrydocuments.ucsf.edu | Check; documents belong to others | not found | Document type | OK |

### Retail, manufacturing, energy

| Source and publisher | Address | Licence | Size | Label field | Status |
|---|---|---|---|---|---|
| Product taxonomy, Shopify | https://github.com/Shopify/product-taxonomy | MIT | not found | Category tree and attributes | OK |
| Product catalogue, Shopify | https://huggingface.co/datasets/Shopify/product-catalogue | Apache 2.0 | 48,300 | Category. **How it was labelled was not checked** | OK |
| Open Food Facts | https://world.openfoodfacts.org/data | ODbL: last resort under the guide | not found | Categories, `nova_group`, nutrition grade | OK |
| WDC Products, University of Mannheim | https://webdatacommons.org/largescaleproductcorpus/wdc-products/ | Check | not found | Same product, by identifier | OK |
| Amazon Reviews 2023, UCSD | https://amazon-reviews-2023.github.io | Not clear | not found | Category, rating | OK, but **licence unclear** |
| Recalls, US CPSC | https://www.saferproducts.gov/RestWebServices/Recall?format=json | US public | not found | `RemedyOptions`; `HazardType` empty in the sample | OK |
| Vehicle recalls, NHTSA | https://api.nhtsa.gov/recalls | US public | not found | Component, later recall | OK |
| Safety Gate, European Commission | https://ec.europa.eu/safety-gate-alerts/screen/webReport | Check | not found | Risk type and level | Page OK; export not tested |
| Service difficulty reports, FAA | https://sdrs.faa.gov | US public | not found | Part, condition | Page OK |
| SECOM and steel plates, UCI | https://archive.ics.uci.edu/dataset/179 and https://archive.ics.uci.edu/dataset/198 | Check (CC BY 4.0, M) | 1,567 and 1,941 (M) | Pass or fail; fault type | OK. Numbers without names |
| Compliance history (ECHO), US EPA | https://echodata.epa.gov/echo/echo_rest_services.get_facilities | US public | 18,979 sites in Delaware alone | Significant violation, penalties | OK |
| Toxics Release Inventory, US EPA | https://www.epa.gov/toxics-release-inventory-tri-program | US public | not found | Release route, chemical | Page OK |
| Mines, MSHA | https://arlweb.msha.gov/OpenGovernmentData/OGIMSHA.asp | US public | not found | Class, severity | OK; already used in finance |
| Offshore incidents, BSEE | https://www.data.bsee.gov | US public | not found | Incident type, cause | Page OK; field not read |
| Pipelines, PHMSA | https://www.phmsa.dot.gov/data-and-statistics/pipeline | US public | not found | Cause | BLOCKED |
| Power plants (EIA-860), EIA | https://www.eia.gov/electricity/data/eia860/ | US public | not found | Fuel, technology | BLOCKED; API needs a KEY |
| Nuclear events and findings, NRC | https://www.nrc.gov | US public | not found | Emergency class, colour | BLOCKED |

### Construction, transport, food, media

| Source and publisher | Address | Licence | Size | Label field | Status |
|---|---|---|---|---|---|
| Building violations (ECB), New York City | https://data.cityofnewyork.us/resource/6bgk-3dad.json | None named in the record; check city terms | 1,852,464; 300,936 dismissed | `severity`, `hearing_status`, with a description | OK |
| Housing violations, New York City | https://data.cityofnewyork.us/resource/wvxf-dwi5.json | same | About 11.6 million | `class` A, B, C, I | OK |
| Building permits, Chicago | https://data.cityofchicago.org/resource/ydr8-5enu.json | City terms | About 856,000 | `permit_type`, `permit_status` | OK |
| Building permits, San Francisco | https://data.sfgov.org/resource/i98e-djp9.json | Check | 1,300,180 | Permit type, status | OK |
| Property sales, Connecticut | https://data.ct.gov/resource/5mzw-sjtu.json | Check | 1,188,997 | Property type, sale ratio | OK; used in finance |
| Price paid, HM Land Registry | https://www.gov.uk/government/statistical-data-sets/price-paid-data-downloads | Open Government Licence; check address terms | not found | Property type, tenure | Page OK |
| Planning applications, UK ministry | https://www.planning.data.gov.uk/dataset/planning-application | Open Government Licence 3.0 | **The query returned 0 records** | Decision | Page OK, data thin |
| Planning appeals, UK Planning Inspectorate | https://acp.planninginspectorate.gov.uk | — | not found | Allowed or dismissed | Error 502 |
| Rail accidents (Form 54), FRA | https://data.transportation.gov/resource/85tf-25kj.json | US public (stated) | 225,826 | `accidenttype`, `primaryaccidentcause`, with a narrative | OK |
| Truck inspections, FMCSA | https://data.transportation.gov/resource/fx4q-ay7w.json | US public; check | 8,308,113 | Out-of-service counts (field name to confirm) | OK |
| Aviation accidents, NTSB | https://data.ntsb.gov/avdata | US public | Yearly and monthly files | Damage, findings, probable cause | OK |
| Airworthiness directives, Federal Register | https://www.federalregister.gov/api/v1/documents | US public | At least 10,000 rules (count is capped) | Immediate or normal rule, comment stage | OK |
| Aviation safety reports (ASRS), NASA | https://asrs.arc.nasa.gov/search/database.html | Check | 47,723 in a copy | Analyst codes | Page OK |
| Flight delays, BTS | https://www.transtats.bts.gov | US public | not found | Delay, cause | Page OK |
| Customs rulings (CROSS), US CBP | https://rulings.cbp.gov | US public | 18,731 used by ATLAS | Tariff code, revoked by | BLOCKED |
| Tariff schedule, USITC | https://hts.usitc.gov | US public | not found | Heading tree | Data export OK earlier the same day; home page BLOCKED |
| Binding tariff information, European Commission | https://ec.europa.eu/taxation_customs/dds2/ebti/ebti_home.jsp | Check | not found | Tariff code | Page OK |
| Food inspections, Chicago | https://data.cityofchicago.org/resource/4ijn-s7e5.json | City terms | Pass 165,950, fail 61,685, and others | `results`, with inspectors' notes; next inspection | OK |
| Restaurant inspections, New York City | https://data.cityofnewyork.us/resource/43nn-pn8j.json | None named; check | 154,660 critical, 132,583 not | `critical_flag`, with a description | OK |
| Food recalls, openFDA | https://api.fda.gov/food/enforcement.json | openFDA terms | 29,717: class I 13,057, II 14,857, III 1,802 | `classification` | OK |
| Cause of loss, USDA RMA | https://www.rma.usda.gov | US public | not found | Cause of loss | Page OK; the file server did not answer |
| Food alerts (RASFF), European Commission | https://webgate.ec.europa.eu/rasff-window | Check | not found | Risk decision | Page OK; export not tested |
| Pesticide labels, US EPA | https://www.epa.gov/pesticide-labels | Labels belong to makers | not found | Site and rate in text | Page OK |
| Recalls, USDA FSIS | https://www.fsis.usda.gov/fsis/api/recall/v/1 | US public | not found | Class | BLOCKED |
| Rulings, UK Advertising Standards Authority | https://www.asa.org.uk/codes-and-rulings/rulings.html | **Copyright ASA and CAP** | not found | Upheld or not | OK; permission is likely needed |
| Bulletins, Ofcom | https://www.ofcom.org.uk | Check | not found | Breach or not | BLOCKED |
| Domain name decisions, WIPO | https://www.wipo.int/amc/en/domains/search | Check | not found | Transfer, denied | OK |

## 6. Strongest and weakest

**Strongest sources** (text next to a structured label, large, reachable now, no key):

1. Food, drug and device recalls at openFDA. Three clear classes and a written reason. Three sectors can use them.
2. Building violations in New York. Severity and a later hearing result on the same record.
3. Chicago food inspections. Inspectors' notes, a result, and the next inspection as a later record.
4. Rail accidents (Form 54). A narrative and a cause code. Many narratives are short, and some name the cause.
5. ClinicalTrials.gov. A plan written first and a status recorded later. Not used after all: `robots.txt` disallows `/api/`.
6. California medical reviews. A real review decision with text. The reasoning must be cut out.
7. NVD with CISA KEV. Analyst fields plus a later fact.
8. Retraction Watch with PubMed. A later record with reason codes.
9. Employment tribunal decisions. Large and open, but the outcome is in the text and must be cut out by rule.

**Weakest sectors:**

| Sector | Why |
|---|---|
| `office-support` | The largest workforce and the least open data. Real tickets are private. FCC complaints seem to have no text |
| `education` | Good labels are rater scores behind an account. Curriculum and tutoring data are mostly synthetic |
| `energy-environment` | The richest US sources (PHMSA, NRC, EIA) refused our client. EPA ECHO works |
| `media-telecom` | Regulators' rulings are the right label, but ASA is under copyright and Ofcom blocked us |
| `hr-labor` | Hiring decisions have no open real record. Tribunal decisions and codes are strong |
| `healthcare` | Codes and reviews are open. Triage and treatment are not. Use reviews and rules, and say so |
| `retail-wholesale` | Best sets are crowd-labelled, share-alike or of unclear licence |

**Gaps that no benchmark we found covers with labels from a record:**

- Class of a food, drug or device recall, and the remedy it needs.
- Food hygiene and building inspections, and whether a violation survives a hearing.
- Cause of rail and aviation accidents.
- Whether a trial stops, straight from the registry without model-made labels.
- Whether a flaw will be used in attacks.
- Whether a pull request is merged or a change reverted.
- Whether a complaint against an insurer is confirmed, and whether a paid claim was coded correctly.
- Routing of citizens' requests.
- Environmental compliance.
- Whether an advert or a broadcast broke the code, in English.

## 7. When is "all major sectors" honest?

These are proposals. The first two follow from `docs/SECTOR_GUIDE.md`.

1. Every sector named has at least 12 kinds of decision, in at least three areas.
2. Every sector has at least three kinds whose answer is a later record or a real published error.
3. Every sector is scored on its own. With about 40 leaderboard items a kind, 12 kinds give about 480 items, or roughly ±4.5 points at a score of 50%. One kind alone gives about ±15.
4. The map names all 20 NAICS sectors and says which are only touched: 55, 71, 81.
5. No sector is filled by one source. Two publishers at least, and not only one city or one agency.
6. A sector that misses these marks is listed as "started" and is not counted.
7. The claim always carries its limits: mostly US and UK, English, text, desk decisions, class-balanced items, records that were made public.

If only sectors that pass are counted, the sentence can be: "InstinctBench measures decisions in N sectors, which touch all 20 NAICS sectors". Do not write "all jobs", "the whole economy" or "outcomes" without the limits.

**Suggested order after the four sectors in progress:** agriculture and food, medicines and devices, transport, cybersecurity, construction and real estate, science, government. All seven have strong open records. Then manufacturing, healthcare, hiring and labour, energy. Leave retail, education, media and office support for last, since each needs a licence decision or a new source first.

## 8. Limits of this note

- Sector benchmarks were found by web search. Many were seen only as extracts, as marked. Sizes and licences marked "not found" need a look before anyone cites them.
- No data set was downloaded. Field names come from one or a few rows. Whether a text gives the answer away was not tested, apart from what other papers report.
- A blocked address may well work from another network or with a contact address. Blocked means blocked for us, on one day.
- Licences were read in the record where it states one. "Check" means nobody has read the terms page yet.
- The earlier notes on law, healthcare, software and finance were used as they stand. One statement in them needs softening: they say no benchmark is graded on a real outcome. HICRIC, CLC-UKET, SPOT and parts of TrialBench are, at least in part.
