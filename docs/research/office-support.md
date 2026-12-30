# Customer service and office support: research, sources and reading log

Sector `office-support`: NAICS 56 without 5613 (employment services) and 562 (waste), and NAICS 81. Built on 30 December 2026 by an AI system (Claude). This is the work that AI agents are given most often: route a request, take the next step of a procedure, match and merge records, check an entry against its source, file and dispose of documents, put a meeting into a calendar, check a claim.

## 1. Existing benchmarks

"Read" means that the abstract, the repository page or the licence file was opened for this survey. No paper was read in full.

| Benchmark | Size and question | Who made the labels | Licence | Weakness for our purpose | Seen how |
|---|---|---|---|---|---|
| [tau-bench](https://arxiv.org/abs/2406.12045), [tau2-bench](https://arxiv.org/abs/2506.07982) | Agents serve a simulated customer under a written policy; the final state of a database is compared with a goal state | The authors; the customer is a language model | MIT | Scores whole dialogues, not single decisions, and the customers are not people | Abstracts and licence files read |
| [tau-Knowledge](https://arxiv.org/abs/2603.04370) | As above, with a large body of unstructured documents | The authors | Not checked | As above | Abstract read |
| [DRIP-R](https://arxiv.org/abs/2605.07699) | Return cases for which the shop's policy has no single right reading | The authors | Not checked | No single answer, by design | Abstract read |
| [ABCD](https://arxiv.org/abs/2104.00783) | Over 10,000 chats between paid players, 55 customer cases, every button of the agent logged | The scenario given to the player, and the tool's log | MIT | A made-up shop; role play | Abstract, repository and data read; **used here** |
| [BANKING77](https://arxiv.org/abs/2003.04807) | Intent of a bank customer's sentence | The authors | CC BY 4.0 | Labels by authors, which our rules do not allow; in very wide use | Abstract and licence read |
| [CLINC150](https://arxiv.org/abs/1909.02027) | 150 intents, with sentences outside the scope | Crowd workers | CC BY 3.0 | Sentences written to order for a known intent | Abstract and licence read |
| [OfficeBench](https://arxiv.org/abs/2407.19056) | Agents work across office applications | The authors | Apache 2.0 | Long tasks; one score at the end | Abstract and licence read |
| [SpreadsheetBench](https://arxiv.org/abs/2406.14991) and [SpreadsheetBench 2](https://arxiv.org/abs/2606.29955) | 912 questions from Excel forums; 321 business workflows | The authors and experts | No licence file found in the first repository | Tests the making of a sheet, not the decision whether a figure is right | Abstracts read |
| [OmegaUse-OfficeVal](https://arxiv.org/abs/2607.27155) | 100 long office tasks with their cost in human hours | Practitioners and the authors | Not checked | Few, long tasks | Abstract read |
| [DocOps](https://arxiv.org/abs/2607.19865) | Document operations that code can check | The authors | Not checked | Agent skill, not judgement | Abstract read |
| [Work Agents](https://arxiv.org/abs/2610.35845) | A survey, no data | | | | Abstract read |

What is missing: single office decisions, in large number, with an answer that comes from a record and not from the benchmark's authors. No open benchmark of real support tickets with their recorded outcome was found.

## 2. Real decisions of the sector

| Step of the work | Who takes it | Family |
|---|---|---|
| Recognise what a customer wants | Support agent | `support_case_type` |
| Take the next step under a written procedure, or hand the case over | Support agent | `support_next_step` |
| Route a request to the right queue; send on a misrouted one | First-line support | `support_request_queue`, `support_request_moved` |
| Answer a request as it stands, or send it back | First-line support | `support_request_closed` |
| Find the earlier request that a new one repeats | Support agent | `support_same_question` |
| Pick the stored reply that answers a request | Support agent | `support_reply_match` |
| Merge two records of one organisation | Data steward | `merge_company_records` |
| Check a typed record against its source | Data-entry clerk | `typed_record_check` |
| File a document under the right type | Records clerk, front desk | `document_kind` |
| Set how long records are kept; destroy, transfer or keep | Records manager | `retention_period`, `record_disposal_due` |
| Check a translation before it is sent out | Office of a bilingual body | `translation_matches` |
| Check a formula in a sheet | Any office | `spreadsheet_formula_result` |
| Check an invitation against the notice; convert a time zone; catch a wrong date | Assistant | `meeting_invite_check`, `meeting_local_time`, `real_meeting_weekday` |
| Check travel claims | Travel clerk | `per_diem_total`, `real_travel_claim_total` |

Important decisions that are not covered:

- **Refund or goodwill credit for a real customer.** No shop publishes its cases with the outcome. ABCD has the step, but in a made-up shop.
- **Escalate a real call or ticket.** No open record of escalations was found. `support_next_step` holds the step "Notify Internal Team" only.
- **Reply to an email, sort a mailbox.** Public email sets (Enron and similar) hold private people's mail; left out for privacy.
- **Repair or replace (NAICS 811).** The Open Repair Alliance publishes such records, but its robots.txt shuts out AI crawlers by name. See section 3.
- **Find a free slot for several people.** No open calendars exist; an item would be made up from start to end.
- **Decide whether a new request is a duplicate at all.** Tried and changed: that nobody closed a request is no proof that it is new (section 4).
- **Match a supplier's name to a company register.** Written, but the source could not be fetched within its rate limit (section 3).
- **Find the right form; file records under the right series.** Built, read and dropped as too small (section 4).
- **Refer a consumer complaint to another agency.** Built from New York City's records and dropped: see section 4.
- **Postage and parcel rates; phone, IBAN and VAT check digits.** Left out: one is a table look-up, the other is a checksum, which the finance set already has.
- **Working-day deadlines.** Other sectors have deadline families; the date sums here are in `record_disposal_due`.

## 3. Sources

The licence page and the robots.txt of every source below were opened by the AI system that built the sector. No lawyer read them.

### Used

| Source | Publisher | Licence as read | What the label comes from |
|---|---|---|---|
| `asapp-abcd-dialogues` | ASAPP Research | MIT | The scenario given to the customer's player; the log of the agent's buttons |
| `stack-exchange-dump-2024-04` | Stack Exchange, Inc. and the authors, on the Internet Archive | CC BY-SA 4.0 (share-alike) | The queue in which a question stands; the record of a move, a closing with its reason, a duplicate link, an accepted answer |
| `gleif-lei-duplicates` | Global Legal Entity Identifier Foundation | CC0 1.0 | The status "duplicate" and the surviving identifier |
| `gov-uk-publications` | UK government departments | Open Government Licence v3.0 | The content type and the title of the document |
| `federal-register-meeting-notices` | US National Archives, Office of the Federal Register | US government work | The text of the notice; its own wrong weekdays |
| `gsa-per-diem-rates` | US General Services Administration | US government work | The rate tables |
| `canada-travel-expenses` | Treasury Board of Canada Secretariat and the reporting bodies | Open Government Licence - Canada | The amounts; their own wrong totals |
| `canada-dataset-descriptions` | Government of Canada, Open Government Portal | Open Government Licence - Canada | The two language versions |
| `texas-retention-schedules` | Texas State Library and Archives Commission | Its web policy says that its works "are not copyright protected" | Series title and retention period |
| `washington-retention-schedules` | Washington State Archives, Secretary of State | Its policy page says "This is a public domain web site" | Series title, retention period and final action |

**Share-alike.** The Stack Exchange text is under CC BY-SA. Items built from it carry that licence. The dump is the one of April 2024: later dumps ask for an account and for terms to be accepted, so they were not used. The API was not used either, because its use means agreeing to terms.

**Credit for every post shown.** `support_reply_match` and `support_same_question` show other people's posts as options. The `evidence` of each item holds the address of the post behind every option, the right one included, under `option_posts`; the item's own link leads to the request. The addresses are in no prompt, because they give the answer away. All 198,200 of them were compared with the dump: each post is there and its text fits the option. The other three families built on the dump show one post, the one the item links to. Posts are shortened, and signatures and user names are cut.

**Private people.** The shared check (`python -m instinctbench.private office-support`) looks for a common US first name beside a common US surname. It was run twice, because the first version of its word list took John, Michael, David and some 200 other first names for ordinary words.

| Step | Items | Marked by the first list | Marked by the corrected list |
|---|---|---|---|
| Before any clean-up | 225,620 | 5,148 | not counted |
| After the first clean-up | 225,226 | 2,850 | 7,205 |
| After the second clean-up (now) | 225,142 | not counted | 6,670 |

Of the 6,670, 3,136 are chats that hold one of three harmless names: a clothing brand that the made-up shop sells and two example names in its instructions. Posts and documents left out were mostly replaced by others from the same source. The new marks were read in samples, by the same AI system and with surnames masked: all of them in the small families, 24 to 40 in each large one, and then 20 per family from the shared command. The rest of the documents and forum posts were not read one by one. What was done:

- **Forum posts.** Outside the queues on films, music, games, board games and writing, a post with any likely full name, or a "Mr" or "Mrs" with a name, is left out. In those five queues a post is left out if the name stands beside thanks, a comment, an answer, or a word for a relative or a person at work. In every queue, "my colleague" or "my wife" with a name is enough. In family history, posts that tell of births, marriages or ancestors and hold a name are left out, so that queue now has mostly questions on methods, records and software. It fell from 598 to 146 items in `support_request_queue`, and it is no longer an option in `support_request_moved`, where only 6 items had it as the answer.
- **Government documents.** Left out: teacher misconduct panels, disqualified directors, sanctions, sentences, forfeited honours, inquests and other cases of one person; case studies that present a person; and every record with a name that has no public role in the words around it. The second reading showed that a role word was too weak a sign near words of punishment, illness or death (a banned company director is a "director"). There a clearly public title is now needed, and records on named victims, hostages, prisoners, fallen soldiers and patients that the rules and a search by subject could find are left out whatever the title. An MP who was killed in office stays.
- **Meeting notices.** Contact people and hosts of calls are replaced by [name].
- **Travel claims.** Rows with a person's name where the post should be are left out. This cost 14 of the 920 real errors.
- **Canadian descriptions.** Items on lobbying investigations, a contact person, a founder or a portrait of a business owner are left out (14 in all).
- **Register entries.** `typed_record_check` and `merge_company_records` hold firms, foundations and charities that are registered under a person's name. These are entries of a public register (GLEIF, CC0) and stay. Wills, executors, family trusts and bare personal names stand in the same register; about 170 such names are left out.

| Family | First list, after the first clean-up | Corrected list, same items | Corrected list, now | What the remaining ones are |
|---|---|---|---|---|
| `document_kind` | 1624 | 2094 | 2030 | Ministers, officials, members of public boards, heads of public bodies |
| `support_next_step` | 106 | 3136 | 3136 | A clothing brand and two example names in the made-up shop's own instructions |
| `support_reply_match` | 326 | 667 | 434 | Actors, characters, musicians, authors, game designers |
| `support_same_question` | 248 | 414 | 321 | Actors, characters, musicians, authors, game designers |
| `support_request_queue` | 122 | 242 | 173 | Actors, characters, musicians, authors, game designers |
| `support_request_closed` | 128 | 225 | 173 | Actors, characters, musicians, authors, game designers |
| `spreadsheet_formula_result` | 73 | 106 | 106 | Places |
| `translation_matches` | 54 | 81 | 79 | Ministers, judges, heads of agencies, authors of data sets, an explorer; places |
| `typed_record_check` | 54 | 78 | 76 | Firms and foundations named after people; places |
| `meeting_invite_check` | 28 | 47 | 42 | Rivers, forests, parks, buildings and prizes named after people; one panel of judges |
| `merge_company_records` | 29 | 39 | 37 | Firms, foundations and charities named after people; places |
| `record_disposal_due` | 15 | 15 | 15 | A law named after a politician |
| `support_request_moved` | 10 | 23 | 11 | Characters, authors, and example names in questions about grammar |
| `real_travel_claim_total` | 8 | 11 | 11 | Places; holders of public office |
| `meeting_local_time` | 9 | 9 | 9 | Buildings and a prize |
| `retention_period` | 7 | 8 | 8 | The same law, a bridge, and a list named after a court case |
| `per_diem_total` | 7 | 7 | 7 | Places |
| `real_meeting_weekday` | 2 | 3 | 2 | A campus and a harbour |

The check cannot see names that are rare in the United States, or a first name alone ("John keeps interrupting me"). In the government documents a search by subject (bans, sentences, deaths, ages) found people whom the check had missed. Rules on Mr, Mrs and Ms, on words for relatives, and on people quoted in case studies catch some of the rest. A few private names may remain.

Dropped posts also took links between requests with them. `support_same_question` now groups requests by every link in the dump: before, one group of three items lay in two splits; now none does.

### Rejected

| Source | Reason |
|---|---|
| Open Repair Alliance (openrepair.org) | Its robots.txt names anthropic-ai, ClaudeBot and Claude-Web and shuts them out. The file was read in the same step as one page of the site; after that nothing more was fetched, and nothing from the site is used |
| Federal Register web pages and full texts | A bot check answers programs. The API, to which that page sends programs, gave the fields used here |
| Public Record Office Victoria | Bot check |
| BANKING77, CLINC150 | Labels by authors or crowd workers; in very wide use |
| New York City consumer complaints | Fetched and read; the family built on it was dropped (section 4) and the source with it |
| US National Archives general records schedules | Usable (CC0), but only some 200 items |
| Translation memory of the European Commission (DGT) | Usable; the Canadian pairs are closer to office text and already come in whole documents |
| GOV.UK spreadsheets, for formulas with results | 23 of 70 workbooks held formulas, nearly all in blank templates. Formulas are now worked out over published rows |
| National Archives of Australia, data.gov.au, IMLS library survey, catalog.data.gov API | No answer, an error or a time-out on the day |
| data.brisbane.qld.gov.au | robots.txt shuts programs out of the API |
| UK bank holidays | Fetched, but no family needs it any more |
| Contracts Finder with the Companies House register (UK) | The notices service answered HTTP 429 (too many requests). The fetch was stopped and the family dropped. Whoever tries again: the notices are under the Open Government Licence, but the government's catalogue lists the company file as Creative Commons Attribution |

## 4. Reading log

**This is an AI system's reading, not a professional's.** The same system (Claude) that wrote the families read test items without their answers, wrote its answers down, and then opened the key. "Agree" counts only those items. Items that were printed together with their key, or whose key was opened before an answer was written down, are not counted.

| Family | Agree | Disagreements, and what changed |
|---|---|---|
| `support_next_step` | 15 of 15 | |
| `support_case_type` | 17 of 20 | Two cases ("where is it", "it did not arrive") could not be told apart: merged. One chat was filed under a case that the players had not played: chats whose buttons do not belong to the procedure of their case are now left out (1,196 of 10,009). One print was cut off; the item is clear in full |
| `support_request_queue` | 9 of 10 | Keeping company with smokers: filed under household tricks, read as getting along with people. Left as it is; two queues can fit |
| `support_request_moved` | 15 of 15 | |
| `support_request_closed` | 7 of 12, then 9 of 12 | "Unclear" and "too broad" overlapped: merged into one option after the first sample. The rest are the queue's own rules, which the item does not show, and votes that could have gone the other way |
| `support_same_question` | 7 of 10 and 6 of 12 as yes or no; 19 of 20 as rebuilt | The "no" pairs were linked requests that nobody had closed, and some plainly asked the same thing. Limiting the family to queues that close many duplicates did not help. It now asks which of five earlier requests the new one was closed against, which the record does settle. In the one miss, two earlier requests about the same kind of fraud both fit |
| `support_reply_match` | 11 of 11 | First names under posts and names of users are now cut (this holds for all five forum families). Full names inside posts were cleaned up later (section 3) |
| `merge_company_records` | 19 of 20 | Two funds of one house in two countries, "Europe" and "Euroland": the register calls them one. An earlier version had pairs whose names share no word, because the name had changed: left out |
| `typed_record_check` | 10 of 10 | |
| `document_kind` | 30 of 36 | Data tables filed as research, a Christmas message filed as news, a prison action plan, the results of a call for evidence, a summary of badger control and a review filed as a case study. The publisher's types overlap at the edges |
| `retention_period` | 12 of 20 exact, 17 of 20 within one step | Hard: the period is a rule of the archive, not a fact in the text. Periods tied to a person's age are left out |
| `record_disposal_due` | 16 of 16 | None of these had the answer "archives"; five such items were worked out by hand with the key known, and all were right |
| `translation_matches` | 20 of 20 | Records on sexual offences and HTML tags are now left out. Where code put in a sentence from another description, `evidence` holds the address of that record under `new_from` |
| `spreadsheet_formula_result` | 10 of 10 | |
| `meeting_invite_check` | 10, 17 and 12, all of them, in three versions | Rewritten twice, because counting words found the error too often. Wrong dates fell on weekends, wrong times on odd hours, an invitation with a length never had a wrong start, and the answer "the notice does not say" was too common. All four are fixed; the best cheap method now gets 37% where the commonest answer gets 28% |
| `meeting_local_time` | 10 of 10 | |
| `per_diem_total` | 10 of 10 | |
| `real_meeting_weekday` | 10 of 10 | |
| `real_travel_claim_total` | 8 of 8, then 11 of 11 | Gaps of one or two dollars were whole-dollar rounding: only gaps of $5 or more count now, and smaller ones are left out |

Families that were dropped:

- `complaint_referred` (6 of 12 agree): four short codes per complaint, and the same text with opposite outcomes. New York City's source went with it.
- `right_form` (10 of 10 after a fix) and `record_series_match` (10 of 10 after a fix): fair, but only 2,332 and 3,378 items.
- `supplier_register_match`: never built, because its source could not be fetched.

**A fault that the gate did not show.** For one commit (`a0df7b3`) three families could not be built: `support_case_type`, `retention_period` and `record_disposal_due`. Two names in the sector file were defined twice. The gate still passed, because `build` goes on after a crash and the old items file was then compared with itself. The names are now distinct, all 19 families were built again from an empty folder, and these three gave the same items as before. After the last gate, every items file was checked to be newer than the start of the gate.

Notes of the gate ("LOOK") and why they stand:

- **`support_case_type`, a cheap method gets 96%.** The players were given one of 53 cases and wrote what the case told them to, so the words give it away. The family is kept as an easy one; it shows whether a model can use a long list of options at all.
- **`retention_period`, no item has a date; under 5,000 items.** The schedules carry no dates, and two states give no more series.
- **`merge_company_records`, under 5,000 items.** Every record that the register marks as a duplicate was read; the rest fall out because the names share no word or are the same on both sides.
- **`meeting_local_time`, `spreadsheet_formula_result`, `per_diem_total`, the right option is often the longest.** These options are times or amounts of nearly the same length, and the gate counts a tie as "longest". The share of the right letter is even, and the cheap baselines stay at the level of guessing.
- **"Items may name a person", in every family but one.** Section 3, "Private people", says what was left out and what the remaining names are.
- **No family with the demand "read".** The questions of this sector are to route, match, check and work out. Finding a passage in a long text is covered by other sectors, such as those on public buying and health plans.

## 5. Limits

- **One AI reader.** No customer-service agent, records manager or clerk has read an item. Ten to thirty items per family can show a broken rule, not a rare fault.
- **Role play.** The chats of `support_next_step` and `support_case_type` were typed by paid players for a made-up shop. `support_case_type` is nearly solved by counting words, so a high score there says little about real customers.
- **A forum is not a help desk.** Five families use Stack Exchange. The people who close, move and link requests are experienced users, not staff; the closings are votes; the text is the last edit, not always the one that was judged. The rules of each forum are not shown.
- **Share-alike.** Items of those five families carry the CC BY-SA licence of their text.
- **Registers have gaps.** Two records that the identifier register keeps apart may still be one organisation that nobody has reported.
- **Published translations are free.** A French text that differs a little from the English one is marked complete unless code changed it.
- **No dates in the schedules.** The retention schedules of Texas and Washington do not say when each rule was written, so those families cannot be split by date.
- **Made by code.** The trips of `per_diem_total`, the file dates of `record_disposal_due`, the formulas of `spreadsheet_formula_result` and all typing slips are made by code over published rows. Real slips may look different. Only `real_meeting_weekday` and `real_travel_claim_total` hold errors that somebody really made.
- **A wrong total is not a wrong claim.** The travel rows show that the parts do not add up to the total, not that anybody was paid too much.
- **English, and four countries.** The United States, the United Kingdom, Canada and an international register.

**Added on December 30, 2026, after the models had answered.** `meeting_invite_check`: two of its five answers could both be true when the invitation had no end time. The fifth now reads "The invitation gives an end or a length that the notice does not state". The items and their answers are the same.
