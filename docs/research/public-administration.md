# Government and public services: research, sources and reading log

Sector file: `instinctbench/sectors/public_administration.py` (NAICS 92). Written on 30 December 2026.
Everything here, the reading log included, was done by an AI system (Claude). No person has checked it.

## 1. Existing benchmarks

"Read" means I opened the paper's abstract or page. "Search" means I saw it only in a search result, so its row holds only what the result said.

| Benchmark | Size | What it asks | Who made the labels | Licence | Weakness for our purpose | Seen |
|---|---|---|---|---|---|---|
| [RTI-Bench](https://arxiv.org/abs/2605.16843) | 1,516 cases | Outcome and reasons in decisions of Indian information commissions | Rules that extract the label from the decision; 95.3% precision on 50 checked | Not found | One country, one kind of case; the extraction rule can be wrong | Read |
| [MÖVE](https://arxiv.org/abs/2608.17827) | Not noted | Tasks from the German public sector | Not noted | Not found | German only | Read |
| [CitizenQuery-UK](https://arxiv.org/abs/2602.04064) | 22,000 pairs | Questions citizens could ask, answered from gov.uk | Synthetic: written by a model from gov.uk pages | CC BY 4.0 (paper) | Questions and answers are not from real use | Read |
| [DOCKET](https://arxiv.org/abs/2611.17914) | 42.3M comments, 22,400 regulations | Public comments on US regulations | Records from regulations.gov | Not found | A corpus first, not a decision test | Read |
| [PolicyBench](https://arxiv.org/abs/2604.12995) | 21,000 cases | Policy knowledge and reasoning, US and China | Mixed; not checked further | Not found | Exam questions, not casework | Read |
| [CivicBench](https://arxiv.org/abs/2611.01145) | 400 tasks | Agent tasks on city data (311) of four cities | Not noted | Not found | Small | Read |
| [Agent benchmarks fail public sector requirements](https://arxiv.org/abs/2601.20617) | Over 1,300 papers reviewed | A review: does any agent benchmark meet the needs of public bodies? | - | - | It finds none that meets all criteria | Read |
| Vals AI Public Benefits Bench v1.1 | Not noted | Help with food benefits (SNAP), scored by rubric; best score 76.93% on 21 December 2026 | Experts' rubric, scored by a model | Proprietary | Closed; scores text, not one decision | Read |
| [POLIS-Bench](https://arxiv.org/abs/2511.04705) | - | Government policy tasks in two languages | - | - | - | Search |
| [Greek government decisions](https://arxiv.org/abs/2512.05647) | 1M decisions | A corpus of published decisions | - | - | - | Search |
| [Dutch governmental LLM evaluation](https://arxiv.org/abs/2608.09925) | - | - | - | - | - | Search |
| PolicyEngine PolicyBench | - | Tax and benefit amounts for households | A microsimulation program | - | Synthetic households | Search |
| Cornell SNAP_scenarios | 500 questions | SNAP rules | - | - | Behind a login | Search |
| [C-QUERI](https://arxiv.org/abs/2509.21548) | - | Questions in the US Congress | - | - | - | Search |
| CAN-Bench | 1,528 | Canadian government questions | - | CC BY-NC, gated | Non-commercial | Search |
| Procurement Bench V1 | 12 tasks | Procurement | - | - | Very small | Search |
| [UNSPSC categorisation](https://arxiv.org/abs/2503.04728) | - | Purchase descriptions to product codes | - | - | - | Search |
| [Occupational coding with retrieval](https://arxiv.org/abs/2611.31051) | - | Job descriptions to occupation codes | - | - | - | Search |

I found **no** public benchmark for: the type of a 311 request, the admission of a petition, the department that answers a parliamentary question, the outcome of a Canadian access request, the significance or the schedule of a planned rule, or set-asides in federal purchases. The search was in English, mostly on arXiv, and is not complete.

## 2. Decisions people take again and again

| Step | Who takes it | Family |
|---|---|---|
| Log a call to the city under the right type | 311 operator | `citizen_request_type` |
| Check a petition against the rules before it is published | Petitions staff | `petition_accepted` |
| Plan for petitions that will need a response | Petitions staff, departments | `petition_support` |
| Route a parliamentary question | Table office, departments' parliamentary teams | `question_department` |
| Send a request for records to the right institution | Access-to-information office | `access_request_institution` |
| Plan the review of a request and tell the requester what to expect | Access-to-information office | `access_request_outcome` |
| Decide whether a rule is significant | Agency rule writers, OIRA | `rule_significance` |
| Place a rule in the code | Agency rule writers | `rule_code_title` |
| Judge whether and when an announced rule will come | Compliance and policy teams | `rule_dropped`, `rule_on_schedule` |
| File a purchase under the right group | Contracting officer | `federal_purchase_category` |
| Check who may bid | Bidder, contracting officer | `notice_open_to_whom` |
| Check a contract entry against the notice; take the term from it | Contract registration | `contract_entry_matches_notice`, `contract_term_date_or_unstated` |
| Work out a benefit, check a budget, find a wrong payment | Eligibility worker, quality control reviewer | `snap_benefit_amount`, `snap_budget_correct`, `real_benefit_payment_error` |
| Code a survey answer | Statistical office coder | `occupation_for_job_description`, `industry_for_job_description` |

**Important decisions not covered, and why**

- Ombudsman findings, and appeals over access requests: the UK Information Commissioner and the Scottish ombudsman answer with a bot check, the Irish ones with 403, and the English local government ombudsman timed out twice.
- Benefit appeals: no open set of decisions that is free of personal details was found.
- Bid protests: gao.gov answers 403.
- Disaster declarations and aid: FEMA's terms and robots pages answered 403, so the terms could not be read.
- Permits and licences: the construction sector has the building permits. New York's licence applications say too little to decide anything.
- Grants: the finance release already uses grants.gov. No other grant data was tried.
- Public comments on rules: regulations.gov needs a key.
- Inspector general recommendations: oversight.gov answers 406. New York City's list could be fetched, and the family was dropped after reading (section 4).
- Which benefit cases have an error, forecast from facts about the household: left out on purpose. It would profile claimants.

## 3. Sources

Used. Rows are those kept in `data/raw`.

| Key | Publisher and address | Licence, and where I read it | Rows | Field that gives the label |
|---|---|---|---|---|
| `uk-parliament-petitions` | UK Parliament, [petition.parliament.uk](https://petition.parliament.uk/) | Open Government Licence v3.0, named in the site's footer | 46,660 | state, rejection code, number of signatures |
| `uk-parliament-written-questions` | UK Parliament, [written questions](https://questions-statements.parliament.uk/written-questions) | Open Parliament Licence v3.0. **The licence page itself answered with a bot check, so I did not read it.** The finance release uses the same licence | 32,308 | answering body |
| `canada-access-to-information-summaries` | Treasury Board of Canada Secretariat, [completed requests](https://open.canada.ca/data/en/dataset/0797e893-751e-4695-8229-a5066e4fe43c) | Open Government Licence - Canada, read; named in the dataset's metadata | 206,397 | institution, disposition |
| `us-unified-agenda` | US General Services Administration, Regulatory Information Service Center, [reginfo.gov](https://www.reginfo.gov/public/do/eAgendaXmlReport) | US government work | 118,297 | priority, CFR citation, timetable of later editions |
| `us-sam-contract-opportunities` | US General Services Administration, [SAM.gov](https://sam.gov/data-services/Contract%20Opportunities/datagov?privacy=Public) | US government work; terms read, see below | 54,335 | product and service code, set-aside |
| `nyc-city-record` | New York City, [City Record Online](https://data.cityofnewyork.us/City-Government/City-Record-Online/dg92-zbpx) | Public domain, in the dataset's metadata | 64,371 | figures and dates in the text |
| `baton-rouge-311` | Baton Rouge, [311 requests](https://data.brla.gov/Government/311-Citizen-Requests-for-Service/7ixm-mnvx) | Public domain, in the dataset's metadata | 300,000 | request type |
| `usda-snap-quality-control` | USDA Food and Nutrition Service, [SNAP QC public-use files](https://snapqcdata.net/datafiles) | US government work, called "public-use" on the site. The footer says © 2020 Mathematica, the contractor that runs the site | 130,058 | review status, amount of the error, benefit |
| `census-industry-occupation-write-ins` | US Census Bureau, [write-ins with codes](https://www2.census.gov/programs-surveys/demo/guidance/industry-occupation/) | US government work | 31,492 | occupation and industry code |

SAM.gov's terms forbid "automated data gathering" and scraping, and say that extracts are offered under `sam.gov/data-services`. The sector fetches one file from there: the daily public extract, which needs no login. Anyone who wants to be stricter should read those terms first.

I read robots.txt on each host. None of them forbids the paths used, and none carried a content signal on 30 December 2026. reginfo.gov and the written-questions API serve no robots file.

Rejected

| Source | Reason |
|---|---|
| UK Information Commissioner decisions; Scottish Public Services Ombudsman | Bot check |
| Local Government and Social Care Ombudsman (England) | Timed out twice |
| Irish Information Commissioner and Ombudsman; gao.gov; FEMA terms | 403 |
| oversight.gov recommendations | 406 |
| Housing Ombudsman (England) | No open licence |
| api.weather.gov | robots.txt forbids everything |
| regulations.gov | Needs a key |
| Chicago records requests | Licence "see terms of use", and names of requesters |
| New Orleans records requests | Names of private persons, and closing reasons that mix several things |
| New York hearings on summonses (OATH) | Fetched, then dropped: the construction sector uses the same summonses |
| Welsh and Scottish petitions | The Scottish site did not answer with data; the UK site alone was enough |
| New York Department of Investigation recommendations | Family dropped after reading; the metadata names no licence |
| White House review records (OIRA) | Family dropped: too few items, and no signal in the text |
| Answers that UK departments later corrected | Slow to fetch politely (over an hour), and the text alone rarely shows that a correction will follow. Free for another builder |

## 4. Reading log

Read by an AI system, not by a person. I printed test items without their answers, wrote my answers down, and then compared. "Agree" is my answer against the label. A low count is not always a fault: on forecasts nobody can be right every time. A first look at nine families (`access_request_outcome`, `petition_support`, the four rule families, `federal_purchase_category`, `notice_open_to_whom`, `contract_term_date_or_unstated`) came without written answers. It is not counted, but it found one of the faults.

| Family | Agree | What I found and changed |
|---|---|---|
| `citizen_request_type` | 12 of 14, then 9 of 10 | Overlap between types is real: tall grass or junk on a run-down lot; a broken cart to swap or to take away; "branches and bags" as woody waste or as a hand pile. Kept |
| `petition_accepted` | 10 of 14, then 7 of 10 | **Rule changed.** The code for local matters appeared only in 2023, and older local petitions were filed as "not the Government's responsibility". Now only petitions of the present Parliament. The rest are close calls by the staff, who are not always consistent |
| `petition_support` | 7 of 10 | A forecast. I was never off by more than one level |
| `question_department` | 13 of 14 | One question on land for logistics went to Transport, not Housing. Kept |
| `access_request_institution` | 11 of 14, 6 of 10, 6 of 10, 9 of 12 | **Rule changed twice.** Some requests fit any institution (staffing, pay, "your department", file numbers). These are filtered by pattern now. Some still get through, so a share of the items cannot be answered from the text. The question now asks who *received* the request |
| `access_request_outcome` | 9 of 10 | A forecast, helped by the kind of record asked for |
| `rule_significance` | 6 of 10 | The agency's own choice. The line between "substantive" and "significant" is soft |
| `rule_code_title` | 10 of 10 | A cheap word baseline gets about 92% as well: this one is easy |
| `rule_dropped` | 7 of 10, then 9 of 10 | **Labels wrong in part.** A final rule from years before the entry counted as the end of a later review. Now the final rule must come after the first entry |
| `rule_on_schedule` | 7 of 10, then 5 of 10 | **Labels wrong in part.** An agency renamed a step ("Final Rule", then "Final Rule (Order No. 1000)"), and the rule counted as never issued. Steps are matched by kind now, and "never" needs proof: a withdrawal, or an edition more than a year after the plan that still gives no date |
| `federal_purchase_category` | 10 of 10 | Notices for one spare part give little more than its name. About a third of the items are of that kind |
| `notice_open_to_whom` | 10 of 10 | **Labels wrong in part, before the change.** "Other than full and open competition" was read as open. Fixed, and notices for a single supplier are left out |
| `contract_entry_matches_notice` | 10 of 10, three times | **Rule changed.** In one notice code took the days for reading the draft as the contract term. The term now comes only from sentences about a term. Made-up dates fell on the 28th too often, which gave them away; fixed |
| `contract_term_date_or_unstated` | 10 of 10, twice | Same two changes |
| `snap_benefit_amount` | 10 of 10 | Worked out from the figures shown |
| `snap_budget_correct` | 10 of 10 | Worked out from the figures shown |
| `real_benefit_payment_error` | 10 of 10 | Worked out from the figures shown. An earlier ten also matched, but for four of those the answers were already on the screen |
| `occupation_for_job_description` | 7 of 10, then 10 of 10 | Two misses are the Bureau's finer rules (a process engineer in die casting is a materials engineer). One label looks odd: customer service in a call centre coded as "interviewers". Not touched |
| `industry_for_job_description` | 6 of 10, then 9 of 10 | **Rule changed.** Words such as "service" went to many sectors, because the coders also saw the employer's name, which is not published. Such answers are left out |

**Names.** A search of all built items for contact names, phone numbers and house numbers found names of officials after "contact" and "Attn", and names of repair crews in the 311 calls. Both are now cut by pattern. The first version of that pattern also cut "On-Call Services" in contract notices; it was narrowed. Lists of residents in 311 calls are left out.

**Names, second pass.** The shared check `python -m instinctbench.private` counts items that hold a common American first name and surname. It found 3,102 such items before this pass and 1,022 after it. The check misses rarer names, so the rules below also look for cue words ("owner is", "called in by", "emails of") and for capitalised words that the source never writes in lower case.

| Family | Items that may name a person, before | After | What the rule does now |
|---|---|---|---|
| `citizen_request_type` | 221 | 0 | Calls that seem to name a person or give a contact are left out, not masked |
| `access_request_institution` | 385 | 0 | Requests that may name a person, public or private, or that give a street address are left out |
| `access_request_outcome` | 331 | 13 | The same. What remains is the name of two institutions (a bridge company and a foundation) |
| `petition_accepted` | 34 | 0 | Petitions with a name left over, or about what happened to a named person, are left out |
| `petition_support` | 62 | 0 | The same |
| `question_department` | 121 | 96 | Questions about a named victim, prisoner or family are left out. Ministers, officials, authors and firms stay |
| `federal_purchase_category` | 1,050 | 469 | Contact people are replaced by `[name]`. What remains are bases, hospitals, buildings, parks and ships |
| `notice_open_to_whom` | 220 | 58 | The same |
| `contract_entry_matches_notice` | 85 | 0 | Contact people are replaced. Contracts with a person under their own name are left out, and so are some with firms named after a person |
| `contract_term_date_or_unstated` | 184 | 0 | The same |
| `rule_significance` | 87 | 82 | Rules that name a person who petitioned are left out. What remains are acts, places, plants and officials |
| `rule_code_title` | 125 | 115 | The same |
| `rule_dropped` | 79 | 75 | The same |
| `rule_on_schedule` | 118 | 114 | The same |

I read every different name that remains in the purchase notices and the access requests (108: hospitals, bases, ships, dams, buildings, roads and two institutions), every different name in the questions, and the rule hits that a pattern did not mark as an act or a place. I also read 110 calls and 140 access requests picked at random, before the last rebuild: no private person, but some ministers, three judges and one general. In samples of rare capitalised words in the petitions and notices I still found public figures and firms. A rare name of a private person can still slip through, most likely in a petition or a purchase notice.

The sector went from 281,218 to 279,946 items. The five families that lost most: `petition_support` -342, `contract_term_date_or_unstated` -276, `question_department` -241, `contract_entry_matches_notice` -204 and `petition_accepted` -188. The reading log above was made before this pass. No rule for an answer changed.

**Names, third pass.** The word list of the shared check had wrongly counted about 200 first names, John and Michael among them, as ordinary words. With the corrected check, 1,440 of the 279,946 items had a hit, and 1,337 have one now.

| Family | Items that may name a person, corrected check, before | After | What changed |
|---|---|---|---|
| `citizen_request_type` | 6 | 0 | Left out |
| `petition_accepted` | 15 | 0 | Left out |
| `petition_support` | 6 | 0 | Left out |
| `question_department` | 114 | 108 | Questions about someone's trial or complaint are left out too |
| `access_request_institution` | 15 | 0 | Left out |
| `access_request_outcome` | 23 | 13 | Left out. The two institutions remain |
| `rule_significance` | 115 | 111 | Rules that name a person who made a request are left out |
| `rule_code_title` | 155 | 151 | The same |
| `rule_dropped` | 108 | 103 | The same |
| `rule_on_schedule` | 168 | 164 | The same |
| `federal_purchase_category` | 607 | 589 | People are replaced by `[name]`. Bases, hospitals, dams, roads and ships remain |
| `notice_open_to_whom` | 93 | 80 | The same |
| `contract_entry_matches_notice` | 4 | 3 | Some firms named after a person are left out with the rule. A hospital and a community centre remain |
| `contract_term_date_or_unstated` | 11 | 15 | The rule now spares buildings and centres named after a person, so some notices came back. A municipal building, a hospital, a day care centre and two community centres remain |

- **Names that no check had found.** Reading random notices showed names in other forms: surname first ("Smith, Mary J"), a rank and a surname, a surname left over after a masked first name, and rare names right before a contact. 296 items of `federal_purchase_category` and 25 of `notice_open_to_whom` held one, most of them in a field for the manager of a spare part. They are masked now.
- **Phone numbers and meetings.** Phone numbers in more forms, links to online meetings and their codes are replaced. Contacts were left in 159 items of `federal_purchase_category`, 31 of `notice_open_to_whom` and 23 of `contract_term_date_or_unstated`; meeting codes in 118, 20 and 2,470. Clauses of the defence buying rules (252.2xx-7xxx) look like phone numbers. An earlier pattern had cut them out of the notices; they are back.
- **Access requests that cite a court case by a person's surname** ("Smith v. Canada") are left out, because some were immigration appeals.

The sector went from 279,946 to 279,874 items: `petition_accepted` -26, `question_department` -10, `petition_support` -9, `contract_entry_matches_notice` -7, `rule_*` -14, `contract_term_date_or_unstated` -3 and `federal_purchase_category` -3. For every record that is in both builds the answer is the same.

I read every different name that remains in the notices, contracts, access requests and questions, and the rule hits that a pattern did not mark as an act or a place. I also read 45 places around a contact in the notices, 70 access requests, 25 calls and 12 petitions picked at random. No private person was among them, except those in the court cases above, which led to that rule.

The first pass on names and the petition dates in UTC came after most of the reading. They change a few words in some items, and no rule for an answer.

**Dropped after reading or testing**

- `recommendation_accepted` (New York Department of Investigation): 6 of 10. The same recommendation went to many agencies and got different answers.
- `white_house_review_changes`: a word baseline did no better than the commonest answer, and only 1,744 items had an abstract from before the review.
- `contract_award_method`: replaced by `contract_term_date_or_unstated`. With one fixed list of answers a word baseline can read off the stated answer, and the gate counts that as a leak.

**What the gate found, and what was done**

- `occupation_for_job_description` failed: a second build gave other wrong options, because ties were broken by the order of a set. The order is fixed now.
- `citizen_request_type` passed twice and then failed: a second build gave other items. Its query has a long list of request types, and the database returned the rows in a changing order (8 orders in 8 runs). Where two calls have the same text the build keeps the first. Every query in the sector file now states its order.
- `federal_purchase_category` failed: one item held a part number in the form of a social security number (three, two and four digits). Such part numbers are masked now, although they identify nobody.
- `notice_open_to_whom` had 401 notices longer than 4,000 characters. They are cut at 3,800 now, and kept only if the sentence on who may bid is still there.

**`LOOK` lines that stay, with the reason**

- `rule_code_title`, a cheap method gets 92%: agencies write about their own subject, and the title of the code follows from it. The words are a fair clue, not a leak: citations are cut. It is an example of a decision where instinct is enough.
- `rule_dropped`, one label is 75% of the items: three in four rules are not withdrawn. This is close to the natural rate, and a word baseline does no better than always saying "no".
- `notice_open_to_whom`, `contract_entry_matches_notice` and `contract_term_date_or_unstated`, fewer than 5,000 items: the sources hold no more notices that state the fact plainly. All three pass the minimum of 1,500.
- `question_department`, `access_request_outcome`, the four rule families, `federal_purchase_category` and `notice_open_to_whom`, items that may name a person: see the table under "Names, third pass".
- `snap_benefit_amount`, the right option is the longest in 73% of items: these are ties between amounts with the same number of digits. The right option is longer than every other one in 0.02% of the items.

## 5. Limits

- **Few places.** The 311 calls come from one city, and the City Record from another. Rules, purchases and benefits are federal and American; petitions, questions and access requests are British and Canadian. Nothing here is in another language, although Canada also publishes French summaries.
- **Labels are what an office did, not what was right.** This matters most for `petition_accepted`, `rule_significance` and `access_request_institution`.
- **Class balance.** Rare answers are more common here than in the office. `petition_accepted` and `real_benefit_payment_error` carry the natural shares. For the others, check a threshold on your own cases.
- **SNAP rules.** The formula in the items is the one that reproduces about 98.5% of the reviewed cases. Cases it does not reproduce are left out: special rules in some states are missing. This is not advice on a benefit.
- **Names.** Records that name private people are left out, and contact people, phone numbers and meeting codes are replaced, all by pattern. Public figures, officials and firms can remain, and a rare name can slip through. Leaving out requests about a named person also means that the access requests here hold fewer personal files than an office gets. The items hold no race, sex, age, citizenship or state of any household.
- **Dates.** For 311 calls and purchases the date is that of the record itself. The census files name no date of publication, so the items carry the date on which the Bureau's server says each file was last changed (2017, 2024 and 2026). The files may be older than that.
- **Overlap with other sectors.** The manufacturing sector plans to ask for the federal supply class from item data. `federal_purchase_category` asks for the group from purchase notices.
