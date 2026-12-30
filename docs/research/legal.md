# Legal services and courts: research notes

Sector `legal`, NAICS 5411 (legal services) and 922 (courts). Written on 30 December 2026 by an AI system (Claude), which also wrote the generators and did the reading in section 4. No lawyer has checked these families.

## 1. Existing benchmarks

How each was read: **abstract** = the paper's abstract on arXiv; **card** = the licence field of the dataset's page; **notes** = an earlier set of research notes, not checked again; **search** = seen only in a search result. No paper was read in full, except that parts of the text of "Commit or Abstain?" were searched.

| Benchmark | Size | What it asks | Who made the labels | Licence | Weakness for our purpose | Read |
|---|---|---|---|---|---|---|
| [Commit or Abstain?](https://arxiv.org/abs/2610.29961) (Oct 2026) | 5,314 CaseHOLD items, the right holding taken out of 1,670 | Pick the holding, or say that none fits | CaseHOLD's own answers; removal by code | not found | One task. It is the closest work to ours: it tests decision models that return probabilities | abstract, parts of the text |
| [LegalBench](https://arxiv.org/abs/2308.11462) (2023) | 162 tasks | Six kinds of legal reasoning | Legal professionals, by hand; some tasks come from older sets | CC BY 4.0 | Many small tasks; public since 2023, so models may have seen it | abstract, card |
| [LexGLUE](https://arxiv.org/abs/2110.00976) (2021) | 7 datasets | Topics, violations, unfair terms, holdings | Those of the older sets | CC BY 4.0 | Repackages older sets | abstract, card, notes |
| [LEXTREME](https://arxiv.org/abs/2301.13126) (2023) | 11 datasets, 24 languages | Classification in many languages | Those of the older sets | CC BY 4.0 | Repackages older sets | abstract, card |
| [CaseHOLD](https://arxiv.org/abs/2104.08671) (2021) | over 53,000 questions | Which holding belongs to a cited case | Taken from court opinions (from memory) | none stated on the card | One task | abstract, card |
| [CUAD](https://arxiv.org/abs/2103.06268) (2021) | 510 contracts, over 13,000 annotations | Mark the clauses a lawyer must look at | Legal experts of The Atticus Project | CC BY 4.0 | Finding text, not deciding. We use its contracts and not its annotations | abstract, card |
| [MAUD](https://arxiv.org/abs/2301.00876) (2023) | over 39,000 examples | Deal points in merger agreements | Experts, for a study of the American Bar Association | CC BY 4.0 | One kind of contract | abstract, card |
| [ContractNLI](https://arxiv.org/abs/2110.01799) (2021) | 607 contracts | Does the contract entail a statement | Annotators | CC BY-NC-SA 4.0 on the copy we saw | Non-commercial | abstract, card |
| [LEXam](https://arxiv.org/abs/2505.12864) (2025) | 7,537 questions in the abstract, 4,886 in later versions | Law school exams | Reference answers of 340 exams | CC BY 4.0 | Exams, not work | abstract, card, notes |
| [Harvey LAB](https://github.com/harveyai/harvey-labs) (2026) | over 1,200 tasks, 75,000 criteria | Long tasks done by an agent | Lawyers of a vendor wrote the criteria; a model grades | MIT | Measures agents, not one decision | licence file, notes |
| [BigLaw Bench](https://github.com/harveyai/biglaw-bench) (2024) | not found | Billable tasks | A vendor's lawyers | not found | Scores reported by the vendor | README, notes |
| [Legal Research Bench](https://arxiv.org/abs/2610.00609) (2026) | 413 questions | Open research questions for agents | Experts; a model grades | not found | Agents | abstract |
| [PRBench, legal part](https://arxiv.org/abs/2511.11562) (2025) | 500 legal questions | Free-text professional questions | Professionals; a model grades | CC BY 4.0 | Free text | card, notes |
| [LegalBench-RAG](https://arxiv.org/abs/2408.10343) (2024) | 6,858 questions | Find the passage | Experts, traced back from older sets | MIT on the repository | Retrieval only | abstract, notes |
| [LegalCiteBench](https://arxiv.org/abs/2605.10186) (2026) | about 24,000 items from 1,000 opinions | Recall and check citations without a source | Taken from opinions in the Caselaw Access Project | not found | Tests memory of case law | abstract |
| [Who Checks the Citations?](https://arxiv.org/abs/2606.21155) (2026) | 1,300 excerpts of briefs | Find citations that were made up | Errors put in on purpose | not found | Needs search tools | abstract |
| [CaseFacts](https://arxiv.org/abs/2601.17230) (2026) | 6,294 claims | Supported, refuted or overruled | **Models** wrote the claims from expert summaries | not found | Breaks our rule on labels | abstract |
| [PILOT-Bench](https://arxiv.org/abs/2601.04758) (2026) | not found | Three tasks on patent trial decisions | not found | not found | Patents only | notes |
| [UA-Legal-Bench](https://arxiv.org/abs/2605.29170) (2026) | about 8,300 items | Five tasks on Ukrainian decisions | Built from the state register of court decisions | not found | One country | abstract |
| [Long-horizon dispute resolution](https://arxiv.org/abs/2612.23283) (2026) | not found | Open research on real disputes | Experts, then widened with synthetic versions | not found | Partly synthetic | abstract |
| [HUPD](https://arxiv.org/abs/2207.04043) (2022) | over 4.5 million patent applications | Patentability and classes | Patent office fields | CC BY-SA 4.0 | Share-alike, 342 GB | abstract, card |
| Vals Legal AI Report (2025) | not public | Seven tasks, tools against lawyers | Lawyers | tasks not public | A study | notes |
| LegalPincite (2026) | not found | Exact page of a citation | not found | not found | | search |

What is missing in all of them, as far as we found: short, repeated decisions with a stated probability, over many kinds of legal work, with answers that come only from official records. Deadlines, maintenance windows, sentencing arithmetic, reporter citations and corrigenda did not appear as tasks in what we read.

Public figures on how much time these decisions take are weak. The searches gave vendor surveys on contract review and nothing on docketing or citation checks, so this file gives no hours.

## 2. Real decisions, and what stands for them

| Decision | Who takes it | Family |
|---|---|---|
| Compute the last day to appeal | docketing clerk, paralegal | `appeal_deadline` |
| Is the citation in the brief right | paralegal, law clerk | `case_citation_check` |
| Which authority supports this sentence | associate, law clerk | `cited_authority` |
| Is this passage the court's view or a dissent | associate, law clerk | `opinion_role` |
| How will this case end, who wins, how long will it take | litigator, insurer, litigation funder | `civil_case_ending`, `civil_judgment_winner`, `civil_case_duration` |
| Which guideline range applies, and will the judge stay in it | defence lawyer, prosecutor, probation officer | `guideline_range`, `sentence_vs_guideline_range` |
| In which class does a mark belong, which words must be disclaimed | trademark lawyer, examiner | `trademark_class`, `trademark_disclaimer` |
| When was this claim presented, or is it not stated | employment lawyer, tribunal clerk | `claim_presented_date` |
| What can be filed for this registration today | trademark docketing clerk | `trademark_maintenance_window` |
| Which claim does a dependent claim need as its parent | patent lawyer, examiner | `patent_claim_parent` |
| Will the veteran's appeal be granted | veterans' representative | `veterans_appeal_granted` |
| What kind of immigration petition is this | immigration paralegal | `immigration_petition_type` |
| Which claims does the client's story hold | employment lawyer, intake clerk | `employment_claim_type` |
| What does this clause deal with | contract reviewer | `contract_clause_heading` |
| Did the other side change the deal and not say so | contract reviewer | `contract_silent_change` |
| Which of two printed readings is the corrected one | legal publisher, drafter | `eu_corrigendum_reading` |

Important decisions that are not covered:

- **Privilege and relevance in document review.** No open source publishes the call made on a document.
- **Conflicts of interest, client intake, billing codes.** Held inside law firms.
- **Is this case still good law, and will a decision stand on appeal.** Citators are commercial. A family on later reversals was built and dropped (section 4).
- **Is this clause acceptable under our playbook.** Playbooks are private.
- **Patent office actions and trial decisions** (novelty, obviousness, institution of a review). The Open Data Portal of the patent office asks for a key.
- **Say that no authority fits.** "Commit or Abstain?" shows that it matters. We could not label it without judging whether another case also fits.
- **Privacy law.** A breach notice family was built from the Washington State register and dropped (section 4). No other open register with dates was found.
- **State courts, family law and housing.** Records with names, or no open outcome field that we found.

## 3. Sources

Used. Rows and size are what is kept in `data/raw`.

| Source | Publisher | Address | Licence | Kept | What gives the label |
|---|---|---|---|---|---|
| `fjc-integrated-database-civil` | Federal Judicial Center; copy of the Free Law Project | https://www.fjc.gov/research/idb | US government work | 385,315 rows, 5.7 MB | disposition, judgment for, filing and closing dates |
| `ussc-individual-offender-datafiles` | US Sentencing Commission | https://www.ussc.gov/research/datafiles/commission-datafiles | US government work | 99,127 rows, 2.5 MB | offence level and history category (arithmetic); sentence relative to the range |
| `uspto-trademark-case-files` | US Patent and Trademark Office; copy on Hugging Face | https://huggingface.co/datasets/illeatmyhat/uspto-trademarks | US government work | 186,940 rows, 17.1 MB | class, disclaimer statement, registration date (arithmetic) |
| `uspto-trademark-case-files-2022-2026` | the same copy, ten runs of serial numbers from 2022 to November 2026 | https://huggingface.co/datasets/illeatmyhat/uspto-trademarks | US government work | 137,147 rows, 14.3 MB | class, disclaimer statement, registration date (arithmetic) |
| `google-patents-us-grants` | Google Patents Public Data; copy on Hugging Face | https://huggingface.co/datasets/labofsahil/patents-publications-dataset | CC BY 4.0 | 27,881 rows, 33.2 MB | the claim number a dependent claim names |
| `cold-cases-federal-appeals` | Harvard Law School Library Innovation Lab, COLD Cases, from CourtListener's bulk data | https://huggingface.co/datasets/harvard-lil/cold-cases | CC0 1.0 | 21,019 rows, 48.2 MB | opinion type; the citation a court printed; title, court, date and citation of a case |
| `va-board-of-veterans-appeals-decisions` | US Department of Veterans Affairs | https://www.index.va.gov/search/va/bva.jsp | US government work | 5,010 rows, 10.1 MB | the words of the order |
| `va-board-of-veterans-appeals-decisions-2026` | the same, every 25th decision of January to April 2026 | https://www.index.va.gov/search/va/bva.jsp | US government work | 1,743 rows, 3.7 MB | the words of the order |
| `va-board-of-veterans-appeals-decisions-2026-later` | the same, every 50th decision from the end of June 2026 on | https://www.index.va.gov/search/va/bva.jsp | US government work | 713 rows, 1.6 MB | the words of the order |
| `uscis-administrative-appeals-office-decisions` | US Citizenship and Immigration Services | https://www.uscis.gov/administrative-appeals/aao-decisions/aao-non-precedent-decisions | US government work | 2,787 rows, 5.3 MB | the folder the decision is filed in |
| `uk-employment-tribunal-decisions` | HM Courts & Tribunals Service | https://www.gov.uk/employment-tribunal-decisions | Open Government Licence v3.0 | 8,626 rows, 36.6 MB | jurisdiction codes |
| `cuad-contracts` | The Atticus Project, from SEC exhibits | https://www.atticusprojectai.org/cuad | CC BY 4.0 | 510 rows, 6.8 MB | the heading in the contract; a change made by code |
| `eu-corrigenda` | Publications Office of the European Union | https://eur-lex.europa.eu/ | CC BY 4.0 | 1,547 rows, 0.6 MB | the words "for" and "read" of the corrigendum |

Two notes of the shared base were used as a start and checked: `sector-map.md` (section 4.4) and `decision-model-benchmarks.md`. The decisions that the map lists for this sector are in section 2, either with a family or as not covered.

Rules that arithmetic families use, and where they were read: Federal Rule of Appellate Procedure 4(a)(1), 30 or 60 days (read on the web); the windows of years 5 to 6 and 9 to 10 and the six-month grace period for trademarks (read on the office's page and in 15 U.S.C. 1058); the sentencing table (the computed range was compared with the range the Commission published for the same case, and only cases that agree are kept). The meaning of the Federal Judicial Center's codes comes from the model file that CourtListener publishes.

Two breaches of the rules on robots.txt, found late on 30 December 2026 when every address was checked:

- **static.case.law** (Caselaw Access Project) says `Disallow: /` to every client. It was fetched twice before this was noticed. All rows from it were deleted, and the three case-law families were built again from COLD Cases on Hugging Face, which allows it.
- **uscis.gov** asks for ten seconds between two requests. The stored 2,787 immigration decisions were fetched at about six a second, and an earlier run went as fast. The pages themselves are allowed. The fetcher now waits ten seconds and uses one worker, so a new fetch takes about eight hours. The stored rows were not fetched again. Whoever merges this sector should decide whether to keep `immigration_petition_type`.

The other hosts allow the addresses used, and name no delay and no content signal for a general client (gov.uk and census.gov name delays for certain search engines only). The site of The Atticus Project explains content signals but restricts none; the contracts come from Hugging Face, not from that site. The robots.txt of index.va.gov could not be read; that address is only linked, and the decisions come from www.va.gov. The sector map marks the veterans' site as blocked: that is true of the folder page (https://www.va.gov/vetapp24/ answers 403), which was never used here. Single decision files answer 200 to the same plain client, a missing one answers 404, and robots.txt does not exclude them. The fetcher stops at a 403. The CourtListener bucket gives a 403 for its robots.txt and serves the bulk file that CourtListener's help page links to.

Rejected or not used:

| Source | Reason |
|---|---|
| UK Information Commissioner's Office | the site answers with a bot check |
| SEC full text of agreements | the site refuses undeclared scripts (403) |
| Comptroller General decisions (GovInfo) | fetched and built, then dropped with its family (section 4); gao.gov itself refuses scripts |
| US Code, EU legislation metadata, Washington breach notices | fetched and built, then dropped with their families (section 4) |
| PatentsView bulk files | 403 |
| USPTO Open Data Portal (patent trials, trademark trials, office actions) | needs a key, according to earlier notes |
| legislation.gov.uk | timeouts and a 504 |
| European Court of Human Rights (HUDOC) | no terms of reuse found |
| UK Find Case Law | computational use needs a separate licence, according to earlier notes |
| Pile of Law | non-commercial |
| Supreme Court Database | non-commercial, from memory |
| Harvard USPTO Patent Dataset | share-alike and 342 GB |
| National Labor Relations Board | no bulk file found |
| Cornell collective bargaining agreements | non-commercial |
| French Cour de cassation | the layout of a decision gives the outcome away; a judgement, not a test |
| Copyright Claims Board | too few cases; not checked further |
| Titles of the patent classification (CPC) | no terms of reuse stated |
| EU court judgments, UK property tribunal | fetched for a trial, then dropped to save space |
| Caselaw Access Project (static.case.law) | robots.txt disallows every client, see above |
| UK Planning Inspectorate casework | left to the construction sector |

How new the records are. Every item from a record carries the date of that record; the two families of pure arithmetic do not, and 7 to 8% of the contract items have no date in the file name. Items dated July 2026 or later:

| Family | Items | Newest |
|---|---|---|
| `trademark_class` | 3,937 of 18,000 | 2026-11-12 |
| `trademark_disclaimer` | 676 of 7,246 | 2026-12-22 |
| `veterans_appeal_granted` | 241 of 2,442 | 2026-09-30 |
| `employment_claim_type` | 111 of 4,308 | 2026-11-24 |
| `immigration_petition_type` | 102 of 2,283 | 2026-12-02 |
| `eu_corrigendum_reading` | 72 of 1,837 | 2026-12-18 |
| `claim_presented_date` | 52 of 1,784 | 2026-11-10 |

The other sources end earlier: civil cases in January 2022 (the public copy ends in March 2022), case law in 2019 (the copy ends in 2023; in the three parts looked at, no decision had a citation to the Fourth Series, so the newest ones do not pass our filter), contracts in 2020, patents in October 2025, sentences in fiscal year 2025.

Names. Decisions can hold names of private persons even where the publisher allows reuse. They are cut when the source is fetched, before anything is stored: names with a title, given names from the 1990 US census list with the word after them, the parties, and in the tribunal decisions every pair of capitalised words that the decisions never write in lower case. A count on the tribunal items of `employment_claim_type` found 17 pairs of words that still look like a name; some were persons, some firms or places. The same count finds 14 pairs in `claim_presented_date`, most of them streets and firms, 65 pairs in the veterans' items and 41 in the immigration items, nearly all of them hospitals, ships and places, and a few that may be persons. In the contracts, full names, names with a title, mail addresses and telephone numbers are removed; a surname alone stays, because it is mostly the name of a firm. A last count on the finished items (30 December) found that titles of court cases still named private co-parties, that EU corrigenda named sanctioned and appointed persons, and that contract clauses named signatories. All three are now closed by a rule. The stored EU corrigenda were not fetched again: the new rule of the fetcher was applied to the stored rows. The direct address of a court case holds the names of the parties, so it is given only for cases between organizations, and a title with a given name, an initial or a word such as debtor or warden is left out; other case-law items link to the dataset and give the number of the record. Single surnames can remain in court opinions. Names of judges are kept, and so are the names in the titles of Supreme Court cases.

A second pass (30 December) runs over the finished texts and their evidence in eight families. It uses the project's shared name check (`python -m instinctbench.private legal`) and looks beyond it for a name after a cue word ("heard from", "spoke with", "his wife", "witness", "Captain", "Attn"), names in capitals, first names alone, a surname next to a name that was already cut, street addresses, UK postcodes and dates of birth. In court opinions a first name alone is cut only if it is never a surname or is one of 13 common given names, because most of the others there are cases, places and firms. They become [name], [address], [postcode] and [date]. No item was dropped and no label changed. In `claim_presented_date` the day still stands in every text whose answer is a day.

The shared check was corrected the same day: it had taken about 70 common first names (John, Michael, David) for ordinary words. The pass was then run again. The counts are with the corrected check.

| Family | Items | Texts changed | Items flagged, before the pass and after | What is still flagged |
|---|---|---|---|---|
| `employment_claim_type` | 4,308 | 382 | 35, 9 | places and months at the end of a sentence, a police force, a case number, a pension firm |
| `claim_presented_date` | 1,784 | 187 | 18, 3 | the same |
| `veterans_appeal_granted` | 2,442 | 8 | 14, 7 | two hospitals, a fort, an air station, a ship, a medal, a published case name |
| `immigration_petition_type` | 2,283 | 4 | 2, 1 | a state at the end of a sentence |
| `opinion_role` | 6,032 | 260 | 41, 23 | states and cities at the end of a sentence, power companies, an airline, school and parole boards, a hospital, a wagon firm, a ship, case names, a customs officer named by surname in an old opinion |
| `cited_authority` | 3,389 | 48 | 45, 42 | names of reported cases, 40 of them in the options |
| `contract_silent_change` | 4,843 | 4 | 9, 5 | a firm, a currency, a loyalty programme |
| `contract_clause_heading` | 5,371 | 1 | 6, 5 | the same |
| `appeal_deadline` | 14,000 | 0 | 5,576, 5,576 | only "Columbus Day" and "Luther King" in the list of holidays |
| whole sector | 196,556 | 894 | 6,046, 5,971 | see the LOOK lines in section 4 |

After this table was made, `trademark_disclaimer` went from 7,820 to 7,246 items and the sector to 195,982. The field for the disclaimer can also hold the description of the mark. In 527 items the answer had come from that description, alone or joined to the disclaimer. Now an item is made only where the field is a disclaimer and nothing else. The fault was found by reading two items of each kind.

What this pass does not do. It works with lists and patterns, so a rare name without a cue word can remain, and so can a surname alone in a court opinion. It also cuts some firms and places that look like names; that costs a little sense and no answer. Notice addresses of firms in contracts stay. The stored source rows were not fetched or changed again, so they still hold what the second pass removes; they are not part of the published items. The shared check reads the text and the options of an item, not its evidence; the evidence of these eight families was checked separately and has ten hits, all published names of reported cases.

Sentences with a date of birth are cut from the tribunal texts.

Records about sexual offences and about children as victims are left out by offence code or by a word filter.

## 4. Reading log

An AI system (Claude) read ten test items of each family, wrote its answers down first and compared them with the key afterwards. Long texts were read cut to 650 to 3,200 characters. This is not a check by a lawyer. In forecast families a disagreement is expected, because the answer is not in the text.

| Family | Agree | Disagreements and what was changed |
|---|---|---|
| `civil_case_ending` | 6 of 10 | forecast |
| `civil_judgment_winner` | 6 of 10 | forecast |
| `civil_case_duration` | 3 of 10 | forecast |
| `appeal_deadline` | 10 of 10 | |
| `opinion_role` | 7, then 5 of 10 after the change of source | All disagreements are passages from dissents and concurrences that tell the facts or the law neutrally; I took them for the majority, except one concurrence that I took for a dissent. One was looked up in the source: the label is right (Judge Bork's dissent, 763 F.2d 1436). |
| `cited_authority` | 8, then 10 of 10 four times; 9 of 10 after the change of source | First reading: titles of options held scraps of the passage; fixed. Later: two options that courts cite for the same point (Twombly and Iqbal). Now two cases cited within 400 characters of each other in any opinion are never offered together. The miss of the last reading is a ruling on whether a seizure order can be appealed, where I took the older leading case |
| `case_citation_check` | 10 of 10 twice; then 10 and 10 of 10 after the change of source | The page inside the case is no longer asked about: the new source does not give the last page |
| `guideline_range` | 10 of 10 | |
| `sentence_vs_guideline_range` | 6 of 10 | forecast |
| `trademark_class` | 10; 9 of 10 with all 45 classes; 10 of 10 with the newest marks added | The miss: acrylic repair material in syringes, read as class 1, the key is class 17. Six items of the last ten were also in the ten before |
| `trademark_disclaimer` | 10, then 10 of 10 with the newer marks | |
| `trademark_maintenance_window` | 10, then 10 of 10 with the newer marks | The content now says that the filings since registration are assumed |
| `patent_claim_parent` | 10 of 10 | |
| `veterans_appeal_granted` | 9, 9 and 9 of 10, 7 of 10 with decisions of early 2026 added; the three new ones of the last build 3 of 3 | forecast. **Leaks found by reading and closed**: the issue was given in the words of the order, and a granted order says "50 percent, but no higher" where a denied one says "in excess of 50 percent"; now every issue has one neutral wording. Sentences with the Board's own findings ("does not meet the criteria", "the Board approximates") were still shown; now cut. **A fault found in the last reading**: in 15 items the order was about the effective date of a rating for unemployability, and our wording named only the rating; corrected, and the wording of all items was then compared with the kind of order |
| `immigration_petition_type` | 10 of 10 | Before that, decisions on repeat motions left only words on procedure; those sentences are now cut and a decision with nothing else left is dropped |
| `employment_claim_type` | 9 of 10; the one new item after the second pass on names, 0 of 1 | A story about sick leave: read as unpaid wages, the key is religious discrimination. The new one tells of a colleague's promotion: read as equal pay, the key is disability discrimination, which the text shown does not mention |
| `claim_presented_date` | 10 of 10, and 10 of 10 after the fix; the one new item after the second pass on names, 1 of 1 | **A fault in the rule, found by a search and not by reading**: sentences with the date first ("On 12 June 2023, the claimant submitted a claim form") stayed in the text, so in some items "The text does not say" was wrong. All sentences that name a claim together with a date or a verb of filing are now cut, whatever their order. Every sentence left in the removed items that names a claim and a date was then listed and read: none gives the day. Five of the second ten were read before the fix as well |
| `contract_clause_heading` | 10 of 10 | One text ran on into the next clauses; now cut at the next clause number |
| `contract_silent_change` | 9, then 10 of 10 | **A fault in the rule**: 399 "changed" clauses had only their own clause number altered. Now only money, percentages and periods can be altered, and changes that leave the sense alone are excluded |
| `eu_corrigendum_reading` | 7, 6, then 7 of 10 | Of the four misses of the second reading, two were items that differ by a hyphen only. Corrections of punctuation or spacing alone are now left out, and so are corrections of persons' names and of acts about persons (appointments, sanctions lists) |

Families that were built, read and then dropped:

| Family | Why |
|---|---|
| `trademark_application_outcome` | the best cheap method was below the commonest answer: no signal in the fields shown |
| `bid_protest_sustained` | the same, with 73% of one answer and 1,716 items |
| `employment_claim_upheld` | 1,667 items, cheap method .757 against .717 |
| `statute_section_heading`, `statute_defined_term` | counting shared words gives 73% and 61% |
| `eu_act_in_force` | a cheap method gets 87.5% |
| `eu_act_subject` | few people take this decision |
| `patent_class` | the same kind of question as `trademark_class` |
| `court_decision_later_reversed` | 410 items, sound, but its texts came only from static.case.law |
| `breach_notice_deadline` | exactly 1,500 items, 75% "no", a cheap method gets 87% |
| `planning_appeal_allowed` | its source belongs to the construction sector |

The gate's LOOK lines and why they stay:

- **Fewer than 5,000 items** in `cited_authority`, `case_citation_check`, `veterans_appeal_granted`, `immigration_petition_type`, `employment_claim_type`, `claim_presented_date` and `contract_silent_change`: the sources are fetched one page or one volume at a time, and strict rules drop many texts. A larger sample is possible with a longer fetch, except for the contracts (510 in all).
- **Items that may name a person**, 5,971 by `python -m instinctbench.private legal`; the gate shows 5,909, because it reads the text of an item and not its options. 5,576 are `appeal_deadline`, where the check takes "Columbus Day" and "Luther King" in the list of holidays for people. 293 are in the trademark families: marks in `trademark_disclaimer` (192) and `trademark_maintenance_window` (93), and goods as the register describes them in `trademark_class` (8). They are the published text of public records, and the mark or the goods are what the question is about. 46 are names of reported cases in `cited_authority` (42) and `case_citation_check` (4), published names of public records as well. The passages of `cited_authority` are not case names, so they go through the second pass: one named a person accused of false testimony. Three are a ceramics firm and an island in `eu_corrigendum_reading`. The other 53 are listed in section 3.

The word baseline of `contract_silent_change` stands at .606 in the records and stood at .557 before three texts changed. That is chance in the training of the small classifier: over 16 seeds it gets .576 on average (.562 to .606), and .577 on the items before the pass. A classifier without chance gets .579 on both.

**Added on December 30, 2026, after the models had answered.** `claim_presented_date`: in 6 items the day belonged to a witness statement, a letter or an e-mail that the same sentence names. The pattern now leaves such sentences out: 1,778 items instead of 1,784.

## 5. Limits

- The families are about the United States, except for UK employment tribunals and EU corrigenda.
- `civil_judgment_winner`, `civil_case_ending` and `civil_case_duration` see only the fields of the docket, not the pleadings. Their ceiling is low for any model.
- Classes are balanced, so a probability from a forecast family is not a real rate. Check a threshold on your own cases.
- Older opinions carry scan errors, and so do the immigration decisions ("1-140" for "I-140").
- `case_citation_check` and `contract_silent_change` hold errors that code put in. Real mistakes in briefs and drafts can look different.
- Court opinions, patents and contracts are public, so a model may have seen them in training.
- `opinion_role`: many passages carry no sign of their role. An AI reader got 12 of 20. A low probability is the right answer there.
- `cited_authority` asks which case the court printed. Another case can also support the sentence.
- `appeal_deadline` applies the general rule for civil appeals. It leaves out motions that stop the clock and extensions.
- `trademark_maintenance_window` shows a date that code picked and filings that it assumes; the real registration may stand differently.
- `claim_presented_date`: a pattern finds the sentence. A decision that gives the day only in other words is left out, and in a third of the texts the day is missing because code removed it, not because the tribunal left it out.
- `opinion_role` comes only from cases with more than one opinion. Among the opinions of those cases 50% are the court's, 34% dissents and 16% concurrences; in all decisions the court's opinion is far more common.
- Nothing here is legal advice, and no threshold from these items replaces a lawyer's review.
