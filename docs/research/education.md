# Education: research and reading log

Sector `education`, NAICS 61. Written by an AI system (Claude) on 30 December 2026. The sector map calls this a weak sector: most labels in education come from paid raters or from a model. We looked for records that settle a decision without either. 19 families hold up, with 204,425 items.

## What already exists

For the papers marked "abstract", the abstract was read on arXiv. The rest was seen only in search results. No paper was read in full.

| Benchmark | What it holds | Why it leaves room | Seen |
|---|---|---|---|
| OpenLearnLM, arXiv 2601.13882 | More than 124,000 items on knowledge, teaching skill and attitude | Questions and role play, not records | Abstract |
| EduBench, arXiv 2505.16160 | 9 scenarios, over 4,000 contexts | Synthetic data; answers graded by a model, checked by people | Abstract |
| K12-KGraph and K12-Bench, arXiv 2605.09635 | 23,640 questions on how the curriculum hangs together | Built from Chinese textbooks. Our Norwegian families use the authority's own links | Abstract |
| ZPD-SCA, arXiv 2508.14377 | Which school stage a Chinese text suits | Labels by 60 teachers | Abstract |
| FoundationalASSIST, arXiv 2602.00070 | 1.7 million answers from 5,000 pupils, tied to US standards | Will this pupil answer right; our rules exclude predictions about a school pupil | Abstract |
| MathTutorBench, arXiv 2502.18940 | Tutoring skill, partly scored by a reward model | Open answers, model judge | Abstract |
| MathFish, arXiv 2408.04226 | 9,900 maths problems and 385 US standards | One question on one subject: which standard a problem fits | Abstract |
| Eedi and MAP, two Kaggle contests | Which misconception explains a wrong answer | Labels by annotators, behind an account | Search |
| TutorBench; ASAP essay scores; MMLU-Pro and SuperGPQA (education parts) | Rubrics, rater scores, exam questions | See the sector map | Sector map |

Two lines of research come close to a family here. Kelchen, Ritter and Webber (NBER working paper 33216) predict college closures from federal data and find machine learning well ahead of simple models. Work on transfer credit suggests matching courses between colleges (arXiv 2601.05666, abstract read, and a poster at EDM 2025, seen in search). We found no public benchmark for either decision, and none for school inspection grades, school closures, admissions disputes, refunds of student aid or checks on school statistics. A search can miss one.

## Decisions covered

| Area | Family | Decision | Origin |
|---|---|---|---|
| School oversight | `england_next_inspection_grade` | Which schools to visit or support before the next inspection | later record |
| | `us_school_closes_next_year` | Plan places before a school closes | later record |
| | `school_admissions_decision` | Is an objection to admission rules, or a change to them, likely to succeed | publisher field |
| Courses and qualifications | `qualification_subject_area` | File a qualification under one of 49 subject areas | publisher field |
| | `real_qualification_credit_mismatch` | Query a register entry whose credits do not fit its hours (real records) | arithmetic |
| | `program_code_for_description` | Code a programme for federal reporting | publisher field |
| | `course_equivalent_at_other_college` | Give credit for a course taken elsewhere | publisher field |
| | `course_funding_type` | Set the course type that decides approval and funding | publisher field |
| Curriculum and assessment | `curriculum_aim_year` | Place a learning aim in the right school year (Norwegian) | publisher field |
| | `curriculum_aim_builds_on` | Find the earlier aim a new one rests on (Norwegian) | publisher field |
| | `pupil_mistake` | Name the wrong method behind three answers | arithmetic |
| | `coursework_reaches_pass` | Who has passed, who has not; one answer is "The record does not say" | injected error |
| | `learner_course_result` | Which adult distance learners a tutor calls first | later record |
| College finance, aid and evidence | `college_closes_within_three_years` | Which colleges a regulator reviews first | later record |
| | `real_college_figure_corrected` | Send a finance return back with a question (real records) | later record |
| | `enrolment_table_adds_up` | Accept or return an enrolment return | injected error |
| | `aid_return_on_withdrawal` | Work out the refund of federal aid | arithmetic |
| | `study_evidence_tier` | Does a programme qualify for evidence-based money | arithmetic |
| | `effect_size_from_scores` | How large a tested programme's effect was | arithmetic |

## Decisions not covered

- Scoring an essay or a short answer: only paid raters give labels.
- Admitting a student, giving a scholarship, judging misconduct, or placing a child in special education: no open record, or private.
- Matching a lesson to a standard: the open alignments are behind accounts, keys or a non-commercial licence.
- Accreditation, heightened cash monitoring and other federal findings on colleges: the sites refused us.
- Special-needs and school transport appeals: the texts are about a child.
- Hiring or assessing teachers: no open record without names.
- Predicting the result of a school pupil: left out by our own rules.

## Sources used

On 30 December 2026 we opened the licence page of every source and asked every host for its `robots.txt`. None of them forbids the addresses we use. Four hosts have no such file: assets.publishing.service.gov.uk, submit-learner-data.service.gov.uk, data.udir.no and archive.ics.uci.edu.

One licence needs a second look. Oregon tagged its course list "Public Domain U.S. Government". The page behind that tag says the term does not cover works of state governments. We rely on the state's own tag. Two families depend on it: `course_equivalent_at_other_college` and `course_funding_type`.

| Source | Rows | Licence |
|---|---|---|
| Ofsted, school inspections since 2005 | 110,631 | Open Government Licence v3.0 |
| Office of the Schools Adjudicator, decisions on GOV.UK | 2,336 | Open Government Licence v3.0 |
| Department for Education, Learning Aims Reference Service | 139,135 | Open Government Licence v3.0 |
| NCES: IPEDS college directory and enrolment, 2009 to 2024 | 112,605 | US government work |
| NCES: IPEDS finance, first and revised release | 91,164 | US government work |
| NCES: Common Core of Data, public schools, 2022 to 2026 | 510,974 | US government work |
| NCES: programme and school course codes | 4,116 | US government work |
| What Works Clearinghouse, study findings | 14,718 | US government work |
| Norwegian Directorate for Education, curriculum register | 40,237 | NLOD 2.0 |
| The Open University, learning analytics data (via UCI) | 32,593 | CC BY 4.0 |
| Oregon community college course list | 30,366 | Marked public domain in the data set |
| Cases generated by our own code | 21,000 | Apache-2.0 |

Withheld when fetching: names and addresses of US schools and colleges, and the age, gender, region, deprivation band and disability of Open University learners. The publisher had already removed the learners' identity. In the adjudicator's decisions, code replaces a title with a name, and an e-mail address, by "[name]". School names stay in those texts.

## Sources rejected

| Source | Reason |
|---|---|
| Ofqual register; Oak National Academy; French education portals; course catalogues of British Columbia and Ontario | `robots.txt` forbids it |
| Get Information About Schools (England); ed.gov, ope.ed.gov and the accreditation database; headstart.gov; gov.ie; Florida course numbers; ERIC | The site refused the client (403) |
| HESA and Discover Uni; Scottish ombudsman | Bot check |
| training.gov.au, CRICOS, data.gov.au | Did not answer (503) |
| Local Government Ombudsman, England | Timed out |
| ASSIST, California transfer agreements | Needs an agreement |
| Swedish school agency | No licence statement found |
| New York City school bus delays | No licence |
| Federal cohort default rates | Near zero since payments were paused |
| Texas childcare inspections | Open, but the reports tell what happened to children |

One slip: two files were requested from an archive of the University of North Texas in the same batch that fetched its `robots.txt`, which turned out to forbid our client. What came back was deleted, nothing from it is used, and the site was not visited again.

## Dropped families

| Family | Reason |
|---|---|
| Next verdict on a Dutch school | 2,787 items with little to go on: a date, a kind of visit and an earlier verdict |
| Verdict from the standards met (Netherlands) | Too few different combinations |
| Which federal debt limits a college programme meets | A small tree model on the numbers got 98% |
| Level of an English qualification from its title | The title says too little |

## Changes made to pass the gate

`coursework_reaches_pass` first asked about the usual pass mark of 40. A tree model on the numbers got 95%. It went through about ten versions. Now code sets a pass mark within about 2 points of the point where the answer turns, takes out a light piece of work, and lists the work in mixed order. Records with little work are left out. The cheap baseline is 54% and the commonest answer 46%. The margins are small on purpose, so this family tests exact sums and not a real pass mark.

`curriculum_aim_year` had 46 split groups, one per subject. Groups are now subject and stage. Aims of one subject can therefore stand in two splits, with different answers. The Norwegian register also lists some codes more than once, and the rows are now read in a fixed order.

`course_funding_type` failed the check for a second build once. The file on disk was older than a change to the way course descriptions are cleaned. After that, three builds of the whole sector with different seeds and numbers of workers gave the same items in every family.

### People named in course descriptions

A check for private names, added on 30 December 2026 after the first version of this sector, found course descriptions that name a teacher or a contact person, some with a phone number or an e-mail address. Our own first search for addresses had covered only the admissions decisions. Code now leaves out a course in the Oregon list if its text holds a phone number or an e-mail address, if the shared check finds a likely name in it, or if a cue such as "taught by" introduces a person. This also removes a few courses that name an author or a historical figure. 100 of 25,584 usable courses go.

| | Before | After |
|---|---|---|
| `course_funding_type`, items | 14,715 | 14,507 |
| items that may name a person | 44 | 0 |
| items with an e-mail address | 7 | 0 |
| items with a phone number, or a rule number of the same shape | 29 | 0 |
| `course_equivalent_at_other_college`, items | 4,660 | 4,656 |
| items that may name a person | 25 | 0 |
| items with an e-mail address | 3 | 0 |

The check knows names that are common in the United States. A rare name without a cue can still slip through.

## Reading log

This was the reading of an AI system, not of an expert. It fixed its answers before it saw the labels. "Open" means it could not choose between two answers.

For the seven families marked with a star, the numbers come from a last round on new items: the answers were saved to a file first, and the labels were opened after that. Five of them, and the final version of `coursework_reaches_pass`, had been read before without answers on record. Those readings are not counted.

| Family | Read | Disagreements | Why |
|---|---|---|---|
| `england_next_inspection_grade` * | 10 | 2 | A forecast; both schools fell from Good |
| `us_school_closes_next_year` * | 10 | 3 | A forecast; three large schools that closed looked like any other |
| `school_admissions_decision` * | 10 | 3 | The law decides, and the case is cut short. Earlier rounds: 2 of 11 and 4 of 10 |
| `qualification_subject_area` * | 10 | 4 | Areas overlap, such as administration and public services |
| `real_qualification_credit_mismatch` * | 10 | 0 |  |
| `program_code_for_description` | 10 | 0 | |
| `course_equivalent_at_other_college` | 10 | 0, 1 open | |
| `course_funding_type` * | 10 | 3 | Status depends on the college's application as well as the content |
| `curriculum_aim_year` | 11 | 3 | Neighbouring stages |
| `curriculum_aim_builds_on` | 11 | 1, 1 open | Two earlier aims fit |
| `pupil_mistake` | 11 | 0 | |
| `coursework_reaches_pass` * | 10 | 0 |  |
| `learner_course_result` | 11 | 5 | A forecast |
| `college_closes_within_three_years` | 11 | 2, 1 open | A forecast |
| `real_college_figure_corrected` | 11 | 5 | Often nothing in the table shows the fault |
| `enrolment_table_adds_up` | 11 | 0 | |
| `aid_return_on_withdrawal` | 10 | 0 | |
| `study_evidence_tier` | 10 | 0 | |
| `effect_size_from_scores` | 10 | 0 | |

What the reading changed:

- `program_code_for_description`: entries called "Reserved" were dropped, and so were descriptions with the title blanked out twice.
- `course_equivalent_at_other_college`: course numbers inside the text are hidden, wrong options that nearly repeat the right one are left out, and blanking no longer cuts into words. The re-read had no clear disagreement.
- `school_admissions_decision`: the adjudicator's own views were still in some texts. Sentences in the first person and unquoted sentences that weigh the case are now left out. In a later reading one text still held such a view. That pattern was fixed, and the last round found no text that gives the outcome away.
- `college_closes_within_three_years`: colleges without finance figures now say so in one line.

After their readings, the two Oregon families lost the courses that name a person. `college_closes_within_three_years` was rebuilt with the line on missing figures, and `curriculum_aim_year` with new split groups. None of the four was read again.

## Reasons for the LOOK lines

| Line | Reason |
|---|---|
| Fewer than 5,000 items (five families) | The publisher has no more. All are above 1,500 |
| One label is about 75% (`college_closes…`, `us_school_closes…`, `real_qualification…`) | Closures and mismatches are rare; the build stops at three to one |
| No item has a date (`course_equivalent…`, `course_funding_type`) | The state's list carries no dates |
| The right option is the longest (`aid_return…`, `effect_size…`) | The options are amounts of the same length, and the check counts ties |
| A cheap method gets 92% (`study_evidence_tier`) | A tree model learns the rule's limits from 3,500 examples. A model that sees the rule for the first time gets no such help. Still, read a high score here with care |
| Items may name a person (five families) | All hits were read with surnames masked. They are schools, saints, founders, authors and named programmes |
| No family with demand `read` | None was found where reading alone is the decision |

## Limits

- `course_equivalent_at_other_college`: the label is the shared course number in a state list. A registrar could decide otherwise.
- `course_funding_type`: the list gives code numbers only. Their meaning comes from Oregon Administrative Rule 589-006-0050 and from Portland Community College. The state's own table could not be opened.
- `school_admissions_decision`: the content comes from the decision itself, so its wording may lean towards the outcome. 183 test items give wide intervals.
- `us_school_closes_next_year`: a school that is merged or replaced also counts as closed.
- `real_college_figure_corrected`: 0.8% of tables are corrected in the source; the items are half and half. `us_school_closes_next_year` is also 0.8% in the source, and `college_closes_within_three_years` 6.6%.
- `study_evidence_tier` is a short form of the federal rule. The Clearinghouse's printed tier agrees or is blank for every item kept.
- `aid_return_on_withdrawal` uses invented cases and a short form of 34 CFR 668.22. The student's own share of the refund is not asked.
- `pupil_mistake` has a simulated pupil. Real pupils mix methods.
- For English qualifications, the date is the first day the unit is open to learners.
- Nothing here was checked by a teacher, a registrar or an inspector.
