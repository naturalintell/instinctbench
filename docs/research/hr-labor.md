# Hiring, workplace and labour: research, sources and reading log

Sector `hr-labor`, NAICS 5613 (employment services), and the personnel work inside every other sector. Code: `instinctbench/sectors/hr_labor.py`. Written on 30 December 2026 by an AI system, which also did the reading in section 4. No personnel officer, employment lawyer or safety officer has reviewed the items.

## 1. Existing benchmarks

"Read" means that I read the page, the abstract or the repository's front page, not the whole paper or the data. "Search result" means that I saw only what a search engine or `sector-map.md` said. "Not found" means that the part I read did not say.

| Benchmark | What it asks | Size | Who made the labels | Licence | Weakness for our purpose | Seen as |
|---|---|---|---|---|---|---|
| [WorkRB](https://github.com/techwolf-ai/workrb) ([paper](https://arxiv.org/abs/2604.13055), March 2026) | Rank skills for a job, jobs for a skill, normal forms of titles and skills; also people for a search or a project | 21 tasks on its front page, for example 3,039 jobs against 13,939 skills; up to 28 languages | Mostly ESCO's own links and earlier datasets | Not checked for each dataset; Apache 2.0 for the code | Ranking, not single decisions; leans on one classification | Read |
| [WorkRB skill extraction challenge](https://arxiv.org/abs/2611.03525) (November 2026) | Grade how well a skill fits a sentence | Five datasets, 13,939 skills | A language model gives the grades, 0 to 4 | Not found | A model made the labels | Read |
| [TalentCLEF 2026](https://arxiv.org/abs/2606.31692) ([data](https://zenodo.org/records/19652670)) | Rank résumés for a vacancy; find the skills of a job title and say which are core | More than 400 runs by the teams; data in two files of 4 and 6 MB | Not found for 2026. The [2025 edition](https://arxiv.org/abs/2507.13275) was annotated by hand | CC BY 4.0 | One of its two tasks ranks people for jobs, which we do not want to measure | Read |
| [SkillSpan](https://arxiv.org/abs/2204.12811) (2022) | Mark the skills in a job advert | 14,500 sentences, 12,500 spans | Domain experts | Not found | Marks spans of text; no decision | Read |
| HRMark (Remote, December 2026) | Answer real personnel questions | 2,500 questions, 50 countries | Reference answers; a model grades the replies | No public licence seen | A model is the judge; free text | Read |
| PayMark (Remote, December 2026) | Work out a payslip | 2,000 real payslips, 48 countries | Real payslips, but three models decided which lines are statutory | No public licence seen | Models had a part in the labels; not open | Read |
| [LabourLawBench](https://arxiv.org/abs/2601.09972) | Chinese labour law | Not noted | Partly scored by GPT-4 | Not found | One country; exam style | Read |
| [German employment contract clauses](https://arxiv.org/abs/2501.17194) | Is this contract clause valid, unfair or void? | 1,094 clauses, by a secondary source | Two lawyers, by a search summary | CC BY-NC 4.0, by the same summary | Non-commercial, so we could not use it | Abstract read; the rest is a search result |
| [CLC-UKET](https://arxiv.org/abs/2409.08098) | Predict the outcome of UK employment tribunal claims | About 19,000 cases | A language model annotated the facts | Not found | A model made the labels. The legal sector here covers tribunals from the primary record | Read |
| [Payroll schema study](https://arxiv.org/abs/2601.18012) | Compute pay from rules | Not noted | Synthetic | Not found | Invented data | Read |
| [Injury narrative coding](https://huggingface.co/datasets/mayerantoine/injury-narrative-coding) (NIOSH and NASA challenge) | Give an injury report one of 48 event codes | 229,820 reports | Trained coders at NIOSH, as far as I know | Apache 2.0 | One task; shows sex and age, which we do not | Read |
| JobSkape, ESCO matchers without training data, UKET shortcut study, LabourCrew, SLED, CSDataset | Skills in adverts; tribunal outcomes; labour law | Not noted | Not noted | Not noted | | Search result |

Not found: an open benchmark for union elections, for wage and hour rules, for federal pay setting, or for checking a job notice against its order.

**What is missing.** Most work here ranks skills and job titles, often with labels from a model. I found no open set of the small decisions that a personnel office, a payroll desk, a labour board clerk or a safety officer takes all day, with answers from a record.

## 2. Real decisions, and the family that stands for each

| Step | Who decides | Family |
|---|---|---|
| Code a job title | Statistics office, personnel system administrator | `uk_occupation_code` |
| Say which training a job needs | Job analyst, immigration or careers adviser | `job_training_level` |
| Check a job description for tasks that do not belong | Recruiter, job analyst | `task_from_another_job` |
| Choose the must-have skills of a role | Recruiter, job analyst | `essential_skill` |
| Choose an apprenticeship for a job | Training manager | `apprenticeship_for_duties` |
| Classify a new position by occupation and by grade | Classification specialist | `federal_job_series`, `federal_job_grade` |
| Plan for vacancies that will not be filled | Staffing planner | `vacancy_cancelled` |
| Answer applicants from the advert, and say so when it is silent | Recruiting assistant | `job_ad_answer_check` |
| Check a notice against the approved order | Compliance officer | `job_notice_matches_order` |
| Set pay on promotion | Pay setter | `promotion_pay_rate` |
| See when an offer falls under the wage floor | Payroll or compliance officer | `pay_falls_below_minimum` |
| Settle a seasonal contract | Farm payroll clerk, wage inspector | `work_guarantee_owed` |
| Choose whom to remind before a deadline | Regulator | `pay_gap_report_late` |
| Check a pay gap report before it goes out | Reward analyst, regulator | `real_pay_gap_contradiction` |
| Read an election tally | Labour board agent, union, employer | `union_election_tally`, `real_ballot_total_wrong` |
| Code an incident for the safety log | Safety officer | `injury_event_code`, `injured_body_part` |

### Important decisions that we do not cover

- **Screening, ranking or rejecting candidates.** Left out on purpose. I know of no open record of real hiring decisions that could label it without copying the bias of whoever decided. The sets that exist use invented résumés or a person's opinion. A family here would also reward a model for sorting people, and names, schools and dates in a résumé point to protected traits. No family in this sector ranks, scores or rejects a person, and none uses or guesses such a trait.
- **Who is an employee and who is a contractor, and who is exempt from overtime.** The rulings are on dol.gov, which refused our client (HTTP 403).
- **Unfair labour practice charges.** The labour board's list of charges has no text about what happened, and its charge pages load slowly. The result cannot be judged from the list.
- **How a union petition ends.** Built and dropped: see section 4.
- **Workplace safety citations, amputations and fatality reports.** osha.gov and the NIOSH fatality pages refused our client (HTTP 403).
- **Mine safety penalties after a contest.** Built and dropped: the energy sector asks the same question on the same records.
- **Layoff notices.** Texas states no clear licence, and California's current file has about 680 rows.
- **Leave, sickness and disability cases, grievances, discipline, collective agreements, work permits.** No open record with a usable label was found in the time spent.
- **Payroll tax and withholding, workers' compensation, tribunal claims.** Covered by the accounting, insurance and legal sectors.

### The families

The last two columns show what the best cheap method and the commonest answer get on test items (up to 1,500 of them). The two families of real errors are never for training, so all their items count as test items.

| Family | Area | Type | Label from | Demand | Items | Test | Cheap | Commonest |
|---|---|---|---|---|---|---|---|---|
| `uk_occupation_code` | Jobs & skills | choice | publisher_field | match | 24,000 | 2,270 | 32% | 18% |
| `job_training_level` | Jobs & skills | choice | publisher_field | classify | 7,007 | 728 | 57% | 35% |
| `task_from_another_job` | Jobs & skills | choice | injected_error | verify | 7,352 | 800 | 9% | 19% |
| `essential_skill` | Jobs & skills | choice | publisher_field | match | 23,224 | 2,311 | 36% | 18% |
| `apprenticeship_for_duties` | Jobs & skills | choice | publisher_field | match | 6,784 | 632 | 35% | 19% |
| `federal_job_series` | Vacancies | choice | publisher_field | classify | 20,000 | 2,017 | 84% | 6% |
| `federal_job_grade` | Vacancies | score | publisher_field | classify | 20,000 | 1,995 | 72% | 39% |
| `vacancy_cancelled` | Vacancies | noul | later_record | forecast | 20,000 | 2,131 | 61% | 52% |
| `job_ad_answer_check` | Vacancies | choice | injected_error | read | 15,080 | 1,515 | 41% | 34% |
| `job_notice_matches_order` | Vacancies | choice | injected_error | verify | 14,000 | 1,418 | 39% | 34% |
| `promotion_pay_rate` | Pay & hours | choice | arithmetic | compute | 9,993 | 967 | 21% | 23% |
| `pay_falls_below_minimum` | Pay & hours | choice | arithmetic | compute | 12,818 | 1,220 | 33% | 22% |
| `work_guarantee_owed` | Pay & hours | choice | arithmetic | compute | 10,000 | 989 | 16% | 19% |
| `pay_gap_report_late` | Pay & hours | noul | later_record | forecast | 6,052 | 628 | 58% | 51% |
| `real_pay_gap_contradiction` | Pay & hours | noul | arithmetic, real errors | verify | 1,632 | 1,632 | 50% | 50% |
| `union_election_tally` | Unions | choice | arithmetic | compute | 7,854 | 785 | 94% | 44% |
| `real_ballot_total_wrong` | Unions | noul | arithmetic, real errors | verify | 498 | 498 | 50% | 50% |
| `injury_event_code` | Safety | choice | publisher_field | classify | 6,696 | 644 | 78% | 10% |
| `injured_body_part` | Safety | choice | publisher_field | read | 9,338 | 895 | 85% | 8% |

| Area | Families | Items |
|---|---|---|
| Jobs & skills | 5 | 68,367 |
| Vacancies | 5 | 89,080 |
| Pay & hours | 5 | 40,495 |
| Unions | 2 | 8,352 |
| Safety | 2 | 16,034 |
| **Total** | **19** | **222,328** |

## 3. Sources

### Used

| Source | Publisher | Licence | Rows kept | Field that gives the label |
|---|---|---|---|---|
| [onet-database](https://www.onetcenter.org/database.html) | US Department of Labor, O*NET | [CC BY 4.0](https://www.onetcenter.org/license_db.html) | 18,838 | Occupation of a task (`Task Statements`) |
| [esco-occupations](https://esco.ec.europa.eu/en/classification) | European Commission, ESCO | [CC BY 4.0](https://commission.europa.eu/legal-notice_en) | 113,739 | Relation of a skill to an occupation: essential or optional |
| [uk-soc2020-coding-index](https://www.ons.gov.uk/methodology/classificationsandstandards/standardoccupationalclassificationsoc/soc2020/soc2020volume2codingrulesandconventions) | UK Office for National Statistics | [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/) | 32,670 | `SOC_2020` code of a job title |
| [canada-noc-2021](https://www.statcan.gc.ca/en/subjects/standard/noc/2021/indexV1) | Statistics Canada and Employment and Social Development Canada | [Statistics Canada Open Licence](https://www.statcan.gc.ca/en/reference/licence) | 44,037 | The training level inside the code (TEER) |
| [skills-england-standards](https://skillsengland.education.gov.uk/apprenticeship-standards) | Skills England | [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/) | 2,116 | Title of the standard that holds the duties |
| [usajobs-announcements](https://huggingface.co/datasets/abigailhaddad/usajobs-scraping) | US Office of Personnel Management, USAJOBS (from a public copy by A. Haddad) | [US government work, copy released under CC0 1.0](https://huggingface.co/datasets/abigailhaddad/usajobs-scraping) | 108,000 | Occupational series, grade, later status of the vacancy, and the fields of the advert |
| [canada-job-bank-postings](https://open.canada.ca/data/en/dataset/ea639e28-c0fc-48bf-b5dd-b8899bd43072) | Employment and Social Development Canada, Job Bank | [Open Government Licence - Canada](https://open.canada.ca/en/open-government-licence-canada) | 282,721 | Pay, hours and date of the posting (facts, not labels) |
| [canada-minimum-wages](https://open.canada.ca/data/en/dataset/390ee890-59bb-4f34-a37c-9732781ef8a0) | Employment and Social Development Canada, Labour Program | [Open Government Licence - Canada](https://open.canada.ca/en/open-government-licence-canada) | 597 | Date and rate of each minimum wage |
| [opm-general-schedule](https://www.opm.gov/policy-data-oversight/pay-leave/salaries-wages/) | US Office of Personnel Management | [US government work](https://www.opm.gov/information-management/privacy-policy/) | 25,950 | Annual rate for each grade and step |
| [uk-gender-pay-gap](https://gender-pay-gap.service.gov.uk/viewing/download) | UK Government Equalities Office, gender pay gap service | [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/) | 94,224 | `SubmittedAfterTheDeadline`; the quarters and the median gap |
| [dol-h2a-job-orders](https://seasonaljobs.dol.gov/feeds) | US Department of Labor, SeasonalJobs | [US government work](https://www.dol.gov/general/aboutdol/copyright) | 26,813 | Terms of the job order; wage, hours and dates |
| [nlrb-election-tallies](https://www.nlrb.gov/reports/graphs-data/recent-election-results) | US National Labor Relations Board | [US government work](https://www.usa.gov/government-copyright) | 25,749 | Votes, challenged ballots and total on the tally |
| [fra-employee-injuries](https://data.transportation.gov/d/rash-pd2d) | US Federal Railroad Administration | [Public domain](https://data.transportation.gov/d/rash-pd2d) | 57,555 | Event code; injured body part |

Notes on the sources:

- **USAJOBS.** data.usajobs.gov tells automated clients to stay away in robots.txt. One request had gone to its API in the same moment in which I read that rule; none has since. The rows come from a CC0 copy on Hugging Face made by a third party. I did not compare the copy with the original.
- **Canada's portal** asks for 20 seconds between requests. My first download of eight monthly files did not keep to that. I noticed later, set the pause in the reader, and fetched the present files with it.
- **Labour board.** The site's export sometimes ignores the dates asked for and sends the whole list since 1935. The reader compares each file with the count on the page and with the dates, and splits the range when they differ. The page has no licence line; the records are the work of a federal agency.
- **Canada's minimum wage table** skips some rises before October 2024. From what I know, Ontario, Manitoba and Saskatchewan each had a rise on 1 October 2023 that the table lacks. It also gives British Columbia two rates for 1 June 2026. We use only postings from October 2024 on and leave out tables with that double date. I did not check the remaining rates against the provinces' own pages.
- **OPM.** Four pay tables of 2024 (Chicago, Davenport, Fresno, Sacramento) are files of zero bytes and are missing here.
- **ESCO.** The API answered with an error for four of its 2,942 occupations; they are missing. The API does not say when a link was made, so the items carry no date.
- **Railroad injuries.** Age, test results and place are not kept. The report key is kept as the reference to the source and is not part of the question. Reports that mention sexual assault, suicide or children are left out.

### Rejected

| Source | Why |
|---|---|
| dol.gov (wage and hour opinions, enforcement data), osha.gov, NIOSH fatality reports | Refused our client: HTTP 403 |
| enforcedata.dol.gov, data.usajobs.gov | Needs a key; asks automated clients to stay away |
| Great Britain's Health and Safety Executive notices | HTTP 403 |
| Fair Work Commission, Modern Awards Pay Database, Fair Work Ombudsman (Australia); ILOSTAT | HTTP 403, or no answer |
| data.gov.au, abs.gov.au, data.gov.uk | HTTP 502 or 503 on the day |
| Washington State apprentices | Would predict what becomes of a person; no licence stated |
| New York City datasets on pay and titles | No licence named |
| Cambridge (Massachusetts) permits for foreign workers | Too small |
| US seasonal jobs outside farming (H-2B) | Fetched and removed: no family needed it |
| US labour board petitions, mine safety penalties | Fetched and removed with their families |

## 4. Reading log

I am an AI system, and this is an AI system's reading. I wrote my answers down before I saw the key. "Agree" counts the items on which the key and I gave the same answer. All items are from the test split. Where a family changed after a reading, the table says so and what the count covers. After the last reading, texts that name a person were taken out of the vacancy and railroad families and new items took their place. I read the two railroad families again after the first of these changes. I did not read the vacancy, farm job and union tally families again; the rules only take texts away.

| Family | Read | Agree | What I found, and what changed |
|---|---|---|---|
| `uk_occupation_code` | 16 | 16 | Titles under five letters and entries marked "nos" said too little: left out. The last 6 items were read after that change |
| `job_training_level` | 16 | 14 | Misses: a pharmacy supply assistant and a military technician, each one level off. Duty lines that were only headings are now left out; the last 6 items were read after that change |
| `task_from_another_job` | 10 | 10 | |
| `essential_skill` | 23 | 23 | The first version kept skills that share a word with the occupation, but never as a wrong option, which was a clue. Now no option does. The last 12 items were read after that change |
| `apprenticeship_for_duties` | 10 | 10 | |
| `federal_job_series` | 12 | 10 | Read again after the names of the jobs, web addresses and codes were cut (before: 10 of 10, with leaks). Misses: a pharmacist who runs a quality programme, which I called nursing, and an armoury storekeeper whose duties read like police work |
| `federal_job_grade` | 18 | 14 | With one option for each grade I agreed on 4 of 10, always one step off. Neighbouring grades were joined, and all four later misses are one band off. The last 8 items were read after web addresses were cut |
| `vacancy_cancelled` | 10 | 3 | A forecast. Nothing on the page was unfair, but the signs are weak: the cheap baseline gets 61%, the commonest answer 52% |
| `job_ad_answer_check` | 15 | 15 | |
| `job_notice_matches_order` | 10 | 10 | |
| `promotion_pay_rate` | 10 | 10 | |
| `pay_falls_below_minimum` | 10 | 10 | The reading of its first version showed that the government's table lacks rises of October 2023; only later postings are used now. More postings were added after the reading, under the same rule |
| `work_guarantee_owed` | 12 | 12 | |
| `pay_gap_report_late` | 10 | 7 | A forecast. In a first reading (5 of 10) one miss came from the wording: a report sent on the due date counts as late. It now says "due before", and this is the reading after that change |
| `real_pay_gap_contradiction` | 13 | 13 | |
| `union_election_tally` | 12 | 12 | Tallies that need the challenged ballots are rare, so they stay rarer than the other two answers |
| `real_ballot_total_wrong` | 12 | 12 | The slips are the board's own: a total copied from one side's votes, or off by one. If the void ballots explain the gap, the tally is left out |
| `injury_event_code` | 10 | 9 | Read again at the very end, on the final items. Earlier versions: 8 of 10, 9 of 12, 13 of 14. The deciding fact (ice, grease, repetition) was missing from some reports, so a report must now name it, and two vague codes went. The miss: a slip on a "wet/muddy" tie, filed as a slippery substance and not as weather. That border stays blurred |
| `injured_body_part` | 24 | 21 | The last 10 were read on the final items. Misses: twice something hit the face and the railroad filed the eye; once a fall on the "lower back/side" was filed as the ribs. These are the railroads' own entries |

### Built, read and dropped

| Family | Why it went |
|---|---|
| Days lost after a railroad injury | I agreed on 4 of 16, less than always giving the commonest answer. The report does not carry what decides it |
| How a union petition ends | The facts shown hold almost no signal: type and size of the unit give 50.5% where the commonest answer gives 48% |
| Mine penalty after a contest | The energy sector asks the same question on the same records |
| Offer meets the minimum wage on a check date | A cheap classifier reached 99%: rises fall on the same few days, so the check date gave the answer away. Replaced by `pay_falls_below_minimum`, which has no invented date |
| Real errors in the hours of a job order | The differences came from half hours cut off in the feed, not from employers |
| General work activity of a task (O*NET) | The published link often looked wrong to a reader |

### Lines that the gate marks LOOK

The last full run ended with `0 of 19 families fail` (30 December 2026: 222,328 items, 5 areas, 13 sources). It marked eight families LOOK:

- `promotion_pay_rate`, `work_guarantee_owed`: "the right option is the longest". The options are amounts with the same number of digits, and the gate counts ties. A length rule gains nothing there.
- `essential_skill`: "no item has a date". ESCO's API gives none.
- `union_election_tally`: "a cheap method gets 94%". The method is a tree over the numbers of the tally, trained on thousands of tallies, and it learns the sum. The words alone give 59%. Nothing in the text states the answer.
- `federal_job_series`, `federal_job_grade`, `vacancy_cancelled`, `job_ad_answer_check`, `promotion_pay_rate`, `union_election_tally`: "items may name a person". These are places, institutions and firms: see section 6.

## 5. Limits

- **English only, and four governments**: the United States, Canada, the United Kingdom and the European Union's classification. Pay and labour rules differ elsewhere.
- **A publisher's code is one office's view.** The occupation, grade, event and body part codes were typed in by people. I did not check them. Near the borders two offices could code the same case differently.
- **Rules are shortened.** `promotion_pay_rate` and `work_guarantee_owed` state a short form of 5 CFR 531.214 and 20 CFR 655.122(i). Real cases have more steps: special rates, retained pay, holidays, abandonment. Do not use them to settle a real case.
- **Some facts are made up by code** and the family says so: the employee's step in `promotion_pay_rate`, the hours offered in `work_guarantee_owed`, the drafts in `job_ad_answer_check`, the changed term in `job_notice_matches_order`.
- **Forecasts are hard on purpose.** Nobody can know from an advert whether it will be cancelled. These families show how well a model weighs weak signs, and whether its probabilities can be trusted. Do not act on them for a single person or employer.
- **Balanced classes.** Most families have about as many items of each answer. The real shares are in `hr_labor.build_stats.json` under `natural_labels`. Late pay gap reports, for instance, are about 6% of the real ones, not half.
- **Names of private persons.** See the section below. A rare name can still slip through. The names remain in the publishers' files under `data/raw`, which git ignores.
- **Employer names** stand in the union tallies, as on the labour board's public list. Some firms carry a person's name, such as a car dealer or a doctor's practice.

## 6. Names of private persons

The first version named people: contacts and former holders of a job in vacancy texts, injured workers in railroad reports, labour contractors in farm job orders, and in the union tallies some persons who had asked for the vote. I removed most of them in a first round, with rules of my own. The shared check (`python -m instinctbench.private hr-labor`) then found some that my rules had missed. It looks for a first name next to a surname in the US Census Bureau's lists.

The check itself was corrected later on the same day: its first version took John, Michael and about 200 other first names for ordinary words. The items were scanned and built again with the corrected version.

| Family | First version: before | after | Corrected version: before | after | What the last hits are |
|---|---|---|---|---|---|
| `federal_job_series` | 22 | 21 | 45 | 45 | Clinics, bases and towns |
| `federal_job_grade` | 19 | 18 | 30 | 30 | Clinics, bases, towns, a park, a law |
| `vacancy_cancelled` | 93 | 87 | 200 | 200 | Clinics, bases, federal buildings, space centres |
| `job_ad_answer_check` | 100 | 96 | 213 | 211 | The same |
| `injury_event_code` | 1 | 0 | 6 | 0 |  |
| `injured_body_part` | 3 | 0 | 3 | 0 |  |
| `job_notice_matches_order` | 0 | 0 | 6 | 0 |  |
| `union_election_tally` | 82 | 77 | 119 | 119 | Employers: firms, hospitals and colleges that carry a person's name; a writers' union |
| `promotion_pay_rate` | 175 | 175 | 175 | 175 | One pay area in Virginia |
| Others | 0 | 0 | 0 | 0 | |
| **Total** | **495** | **474** | **797** | **780** | |

The first "before" is the version after my own first round (commit `acafe00`), in which 19 farm job notices with a contractor's name had already gone. The two "before" columns count different items, so they do not add up.

I went through the last hits. Known bases, clinics and space centres were set aside by a pattern, but I read one line for each of their names too. I found no private person. The corrected version brought up none that my own list of first names had missed: its new hits were places, tools ("jack") and names of states at the end of a sentence. It leaves out 11 more railroad reports and 11 more farm job orders than the first version did. I read all 22, and none names a person.

What is left out now:

- **Vacancies** (7.5% of the announcements): a common first name before a surname; a military rank or Mr, Mrs, Ms or Dr before a name; and, name or not, every text with a phrase such as "vice:", "selecting supervisor:", "supervisor for this vacancy is" or "point of contact ... is:".
- **Railroad reports** (0.8%): any common first name, any hit of the shared check, Mr or Dr, a surname straight after a job or after "witness" (except "began", "heard" and "dove", which are verbs in every one of these reports), and 19 reports by number.
- **Farm job orders** (0.6%): any hit of the shared check, and those that open with a contractor's own name and a head count.
- **Union tallies** (1.4% of the usable ones): those where the field for the union does not read like an organisation of workers. That field sometimes holds a private person or a lawyer.

The cue words matter because the lists only hold names that are common in the United States.
