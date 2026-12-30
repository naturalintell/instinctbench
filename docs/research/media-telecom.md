# Media, advertising and telecom (`media-telecom`, NAICS 51 without 5132 and 518, 5418, 71)

Written on 2026-12-30. The sector has 19 families in 6 areas, with 267,342 items (27,820 of them test items), from 13 sources by 11 publishers.

## How to read this

- **A** means only the abstract was read. **S** means only a search extract was seen. No benchmark below was downloaded or run, and no paper was read in full.
- "Not found" means it was not seen in what was read. It does not mean "no".

## 1. Existing benchmarks

| Benchmark | Size | What it asks | Who made the labels | Weakness for our use | Seen |
|---|---|---|---|---|---|
| AdCompliance (see `sector-map.md`) | 7,752 Japanese adverts | Does an advert break the rules | Reviewers of one company | One company's view, no regulator | Map |
| [EVADE-Bench](https://arxiv.org/abs/2505.17654) | 2,833 texts, 13,961 images (S) | Find product claims that dodge the rules, in Chinese | Not checked | Rules of shops, not of an authority | A |
| [Influencer marketing study](https://arxiv.org/abs/2510.08111) | 1,143 Instagram posts | Is a post an advert that is not marked as one | Student annotators trained in law (S) | Small; no authority's finding | A |
| [GMP](https://arxiv.org/abs/2603.01724) | Not found | Content moderation when rules change | Not checked | Rules written for the test | A |
| [TeleQnA](https://arxiv.org/abs/2310.15051) | 10,000 questions | Knowledge of telecom standards | Generated automatically, with human input | Knowledge, not decisions | A |
| [TeleLogs](https://arxiv.org/abs/2507.21974) | Not found | Name the cause of a 5G fault | "Annotated"; one repository calls it synthetic (S) | Not from a network's own record, as far as we saw | A |
| [TeleCom-Bench](https://arxiv.org/abs/2605.18025) | 22,678 samples, 12 sets | Telecom knowledge and industrial tasks | Partly built from a knowledge graph | Product knowledge of one supplier | A |
| [NetConfEval](https://github.com/NetConfEval/NetConfEval) | Not found | Turn requirements into router configuration | Expected configurations, run in containers | Generation, not one decision. Basic BGP only | S |
| [MiniCheck, LLM-AggreFact](https://arxiv.org/abs/2404.10774) | Joins existing sets | Is a claim supported by a document | Mostly people who judge model output | Errors of models, not of editors | A |
| LIAR and similar | See `sector-map.md` | Is a politician's claim true | Fact-checkers | Needs knowledge from outside the text | Map |

We found no benchmark of broadcasting complaints, of the validity of route origins, of numbering plans, of copyright renewals, of E-Rate funding, or of deadlines for reports on political adverts. The searches were short: two rounds, English only. Two papers study the EU transparency database ([2404.02894](https://arxiv.org/abs/2404.02894), [2504.06976](https://arxiv.org/abs/2504.06976), S) and neither is a benchmark.

## 2. Decisions, and what stands for them

| Step | Who takes it | Family |
|---|---|---|
| Judge whether a complaint about a broadcast is likely to be upheld | Broadcaster's complaints officer | `broadcast_complaint_upheld` |
| Send a complaint to the right part of the code | Complaints officer, regulator's intake | `complaint_raises_standard` |
| Check whether the origin of a route is authorised before accepting it | Network engineer | `route_origin_validity` |
| Trace where traffic for an address goes | Network engineer | `next_hop_for_address` |
| Tell mobile, landline, free and premium numbers apart before a call or a text | Dialler, billing, fraud desk | `phone_number_type` |
| Check a funding request before it is filed | School or library, consultant | `funding_request_adds_up` |
| Choose which requests need more evidence | School or library, consultant | `broadband_funding_outcome` |
| Sort purchase lines by type before an eligibility check | Reviewer of applications | `network_equipment_type` |
| Decide whether a marketing call may go out now | Call centre | `call_time_allowed` |
| Block a caller number, or wait | Phone company, call-blocking app | `caller_number_reported_again` |
| Spot a caller number that cannot exist | Phone company, call-blocking app | `real_impossible_caller_id` |
| Check the deadline of a report on a political advert | Compliance officer of a campaign group | `political_ad_report_on_time` |
| Check a spending report before it is accepted | Compliance officer, election commission | `real_ad_running_total` |
| Judge whether an old book is still in copyright | Library, publisher | `copyright_renewed` |
| Catalogue a new object | Museum registrar | `museum_object_class` |
| Pick the subject code for a story | News desk | `news_code_for_definition` |
| Tag a story for topic pages | News desk | `story_filed_under_topic` |
| Attach the right headline to a story | Web editor, archive | `news_headline` |
| Check a statement against the story, or see that the story does not say | Fact-checker, copy editor | `statement_in_news_story` |

### Important decisions that are not covered

| Decision | Why |
|---|---|
| Decide whether an advert breaks the code, and which rule | Every advertising regulator we tried either keeps its copyright, or asks automated clients to stay away (see the rejected sources) |
| Decide whether a domain name copies a brand | WIPO's panel decisions: it was not clear that their text may be reused |
| Sort a telecom complaint by issue | The FCC publishes codes only. Without the text of the complaint there is nothing to decide from |
| Name the cause of a network fault | Operators do not publish it |
| Filter faulty routes from a peer | Needs real AS paths. The archive that has them forbids programs |
| Choose the legal category of a content moderation decision | A family was written on the EU's transparency database and dropped before it was built (see the rejected sources) |
| Set an age rating | The Quebec register (CC0) gives title, director, country, year and a short notice. That is too little to judge a rating. Other registers refuse automated clients |
| Choose the code of a public alert | A family was built from FEMA's alert archive and dropped: fema.gov answers 403 for its robots.txt and its terms page, so the terms could not be read |
| Decide whether a story needs a correction | We looked for correction notices in Wikinews and found none that code could use |
| Decide whether a broadcast had to carry captions; check the timing of subtitles | No open record of rulings found. Not looked at closely |
| Equipment authorisation, station licences, call signs | fcc.gov and its data hosts answer 403 |
| Sports, live events, gambling, museums' lending (NAICS 71) | Only museum cataloguing is covered. The rest was not looked at |

## 3. Sources

Every source was fetched on 2026-12-30 with the neutral client of `sources.py`. The licence pages were read, and so was robots.txt of each host.

| Source | Publisher | Licence | Rows kept | Field that gives the label |
|---|---|---|---|---|
| [Decisions](https://www.bsa.govt.nz/decisions/all-decisions/) | Broadcasting Standards Authority, New Zealand | CC BY 3.0 NZ | 4,277 | The Authority's list of upheld decisions; the standards named beside each decision |
| [Stories](https://globalvoices.org/) | Global Voices | CC BY 3.0 | 13,600 | Topics chosen by the editors |
| [Funding requests](https://opendata.usac.org/d/qdmp-ygft) | USAC, for the FCC | Public domain | 75,084 | `status`, final commitment |
| [Purchase lines](https://opendata.usac.org/d/hbj5-2bpj) | USAC, for the FCC | Public domain | 405,139 | `form_471_product_name` |
| [Unwanted-call complaints](https://opendata.fcc.gov/d/3xyp-aqkj) | US Federal Communications Commission | US government work | 180,719 | A later complaint about the same number |
| [Independent expenditures](https://www.fec.gov/data/browse-data/?tab=bulk-data) | US Federal Election Commission | US government work | 313,089 | None: dates and amounts, and a rule |
| [Numbering plans](https://github.com/google/libphonenumber) | Google, from national plans | Apache 2.0 | 33,892 | Number type |
| [Address blocks by network](https://github.com/ipverse/as-ip-blocks) | ipverse | CC0 | 142,715 | None: blocks and AS numbers, and a rule |
| [Copyright entries](https://github.com/NYPL/catalog_of_copyright_entries_project) | New York Public Library | CC0 | 131,728 | None: the description only |
| [Copyright renewals](https://github.com/NYPL/cce-renewals) | New York Public Library | CC0 | 113,907 | A renewal some 28 years later |
| [Articles](https://dumps.wikimedia.org/enwikinews/) | Wikinews | CC BY 2.5 | 21,210 | Headline; sentences of the article |
| [Media topics](https://cv.iptc.org/newscodes/mediatopic/) | IPTC | CC BY 4.0 | 1,394 | Code and definition |
| [Collection](https://github.com/MuseumofModernArt/collection) | The Museum of Modern Art, New York | CC0 | 152,385 | `Classification` |

**Samples.** The address blocks are one in three. Funding requests end in 1, 4 or 7, and purchase lines belong to requests that end in 0, 2 or 5. Global Voices asks for 10 seconds between requests, so its stories are 136 pages spread over its archive.

### Rejected

| Source | Why |
|---|---|
| FEMA alert archive (IPAWS) | The programming interface answers, but robots.txt and the terms page answer 403 |
| RouteViews archive (CC BY 4.0) | Its robots.txt forbids all programs. Noticed only after one file had been fetched and three families built on it. The file and its family of real faulty routes are gone, and two families were rebuilt on another source |
| EU database of moderation decisions (Digital Services Act, CC BY 4.0) | Two days of 351 platforms were read. Of 12,394 different human decisions with one category, 88% carry the catch-all "breach of the platform's terms". The rest is about 1,450 texts, many of them templates that do not say what was wrong |
| ftc.gov (Do Not Call data), fcc.gov, data.fcc.gov, classificationoffice.govt.nz | 403 or 404 to the neutral client |
| enterpriseefiling.fcc.gov | robots.txt forbids everything |
| Ofcom | Blocked, as the map says |
| acma.gov.au, classification.gov.au | No answer in time |
| UK Advertising Standards Authority | Copyright, no open licence |
| adstandards.com.au, cbsc.ca | robots.txt forbids the cases, or this kind of client |
| asa.co.nz, crtc.gc.ca | robots.txt carries a content signal about AI use. Not pursued |
| WIPO domain name decisions | Not clear that the text may be reused |
| RIPE NCC | Rights restricted |
| rpki-client console, RPKIviews, NIST RPKI monitor | No licence found, or no bulk file found |
| ClaimReview feed | 3.5 GB, licence page not found |
| Google political adverts | 315 MB, licence not checked |
| Brazil's age ratings | CC BY-ND, and the server did not answer |
| Quebec film ratings (CC0) | Fetched, not used: nothing to judge a rating from |
| metmuseum.org, nypl.org | Bot check (the library's own GitHub copy was used) |
| MusicBrainz (CC0) | Too large for what it would give |
| IMDb | Non-commercial terms, as the task said |
| Wikipedia edits | Many reverts are made by a program's judgement, so the label would be a model's |

Usable and not used: advertising expenditures in Washington State (Public Disclosure Commission, public domain).

## 4. Reading log

**This is an AI system's reading, not an expert's.** The items were test items unless the table says otherwise. The answers were hidden, written down first, and then compared. "Read" adds up all samples; families that changed afterwards were read again where the table says so.

Twenty-four more items (12 of `network_equipment_type`, 12 of `museum_object_class`) were looked at, but no answers were written down before the labels were opened. That is not a blind reading, so they are not counted. Twenty of the items read for the two broadcasting families came from a part of the data, before the fetch was complete. In one later sample the longest texts were read only in part.

| Family | Read | Disagreed | What was found and changed |
|---|---|---|---|
| `broadcast_complaint_upheld` | 44 | 13 | A forecast. The first ten were not test items. The mask of names hid ordinary words ("Zealand's", "Liquor") and left some given names: repaired. Cases about a person's court or health matters are left out. The label was first read from the text; it now comes from the Authority's own list of upheld decisions Ten more were read after the names of everybody had been hidden. Four more were read after the last change of the rules for names |
| `complaint_raises_standard` | 62 | 7 | The first ten were not test items. In one item the account of the programme was so long that the complaint itself was cut off: the text now always goes on from the complaint. In two items nothing in the text pointed to the standard on the list: a case is now used only if its text has a word that points to every listed standard. The last twelve were read after that, and one differed. After that only the hiding of names changed Ten more were read after the names of everybody had been hidden. Code had also hidden parts of the names of groups and parties: repaired. Four more were read after the last change of the rules for names |
| `route_origin_validity` | 20 | 0 | Of the first ten, seven were **not a blind reading**: the labels were on the screen. Rows could repeat: fixed. Read again after the change of source |
| `next_hop_for_address` | 20 | 0 | Read again after the change of source |
| `phone_number_type` | 10 | 1 | A Slovak shared-cost number, taken for an internet number |
| `funding_request_adds_up` | 20 | 0 | A classifier got 74% from the size of the figures, because errors were often large. Errors are now 0.5% to 10%, and it gets 54% |
| `broadband_funding_outcome` | 10 | 5 | A forecast. Whether a cut follows can hardly be seen from the application |
| `network_equipment_type` | 34 | 4 | Three of the four differed because the applicant had filed a licence as software, or the reverse: these two types are now one. A type is now used only if applicants in at least two states agree on it. The last ten were read after both changes, and none differed |
| `call_time_allowed` | 10 | 0 | |
| `caller_number_reported_again` | 10 | 2 | A forecast. Nothing changed |
| `real_impossible_caller_id` | 10 | 0 | Easy |
| `political_ad_report_on_time` | 20 | 0 | Races for president in years without such an election left out. Reports near a limit are now kept more often |
| `real_ad_running_total` | 10 | 0 | Filings with one date only are left out |
| `copyright_renewed` | 10 | 2 | A forecast. Books whose renewal is doubtful are left out |
| `museum_object_class` | 10 | 0 | Titles that name the class are left out |
| `news_code_for_definition` | 10 | 0 | |
| `news_headline` | 46 | 0 | Word overlap found 92% of the answers, so the wrong headlines are now those that fit the story's words (66%). In that version one item had two headlines about the same event: such headlines are now left out. Leftover wiki markup removed Ten more were read after stories were dropped to protect private persons. Five more were read after the last change of the rules for names |
| `story_filed_under_topic` | 30 | 4 | Editors filed a story about a ban on books in the army under war, and one about peace talks under refugees. The label is the editors' choice, and the short text does not always show the reason Ten more were read after the change of the names |
| `statement_in_news_story` | 34 | 1 | One "not said" was said elsewhere in the story in other words. The rule is stricter now: no number of the statement may stand in the rest of the story Ten more were read after stories were dropped. Two held a date or a time that cannot be ("July 33"), which shows the answer without the story: 139 of 2,834 changed statements did. Such changes are no longer made. Five more were read after the last change of the rules for names |

### Dropped families

| Family | Why |
|---|---|
| `real_route_to_drop` | Read 10, none disagreed. Dropped with its source (robots.txt) |
| `alert_event_code` | 14 items looked at. Dropped with its source (terms page and robots.txt refused) |
| `moderation_category` | Too few texts that say what was wrong |

### Lines the gate marks as LOOK

| Line | Reason to keep it |
|---|---|
| `next_hop_for_address`: the right option is the longest in 63% of items | The options are port names of nearly the same length, so several tie for longest. The right one alone is longest in 0.3% |
| `phone_number_type`, `next_hop_for_address`: no dates | The publishers give no date for a numbering range or an address block |
| `real_impossible_caller_id`: one label is 75% of the items | Real complaints as they came. Most of the odd numbers are indeed impossible |
| `real_ad_running_total`: one label is 73% of the items | Real filings as they came |
| `political_ad_report_on_time`: a cheap method gets 92% | The answer follows from dates and amounts by a rule, and a classifier on the numbers learns most of the rule. Read its scores with that in mind |
| `broadcast_complaint_upheld`: 1,588 items, 75% one label | The Authority upholds about one complaint in five, and every usable upheld decision is in |
| Items that may name a person, in eleven families | See "Names of private persons" in section 5 |
| No family that only reads a value from a text | The records we could use are short, or already in fields |

## 5. Checks of the labels against the publishers' own figures

- Broadcasting: the label is the Authority's own list of upheld decisions. Code also read the printed outcome in 3,473 of the 4,277 decisions, and the two agree in 3,455 (99.5%). A decision is used for `broadcast_complaint_upheld` only if both could be read and agree.
- For every item of `funding_request_adds_up` the figures of the original request agree within $1; requests that do not are not used.
- A renewal is found by registration number **and** date. A number or a title that appears in a renewal under another date takes the book out of the family, rather than making it a "no".

### Names of private persons

The shared check (`python -m instinctbench.private`) was run before and after a revision on 2026-12-30. It finds likely names from lists of the US Census Bureau, so it counts officials, authors and athletes too.

The first word list of the check took John, Michael, David and about 200 other first names for ordinary words. It was corrected on the same day, and everything was scanned again and the families that use it were built again. The numbers of the two lists cannot be compared: the corrected one finds more in the same text.

| Family | Items at first | Likely names at first, first list | Likely names after the first round, corrected list | Items now | Likely names now, corrected list | What was done |
|---|---|---|---|---|---|---|
| `broadcast_complaint_upheld` | 1,588 | 47 | 10 | 1,588 | 6 | Every name that code finds is hidden, of presenters and politicians too, because code cannot tell them from guests. What is left was read: no names of persons ("Eden Park", or the end of one sentence and the start of the next) |
| `complaint_raises_standard` | 6,195 | 205 | 24 | 6,198 | 15 | The same |
| `story_filed_under_topic` | 22,368 | 281 | 48 | 21,219 | 19 | Names hidden. A sad story in which code still sees a name is left out. What is left was read: titles of blogs, places and sentence ends |
| `news_headline` | 13,918 | 5,492 | 5,117 | 10,100 | 4,980 | Stories dropped, see below. The names left are mostly politicians, officials and athletes |
| `statement_in_news_story` | 10,715 | 4,914 | 4,136 | 7,345 | 4,032 | The same |
| `broadband_funding_outcome` | 24,000 | 175 | 43 | 24,000 | 2 | Requests whose description names somebody are left out. What is left are schools named after a person |
| `copyright_renewed` | 24,000 | 6,985 | 8,590 | 24,000 | 8,590 | Authors in a public register: kept |
| `museum_object_class` | 14,689 | 335 | 411 | 14,687 | 326 | Artists and titles of works: kept. Works that may name a private person are left out, see below |
| `call_time_allowed` | 24,000 | 37 | 91 | 24,000 | 91 | Towns |
| `news_code_for_definition` | 5,923 | 1 | 10 | 5,923 | 10 | Founders and figures of religions |
| `network_equipment_type` | 5,517 | 0 | 2 | 5,517 | 2 | "Jack", a socket for a cable |

**Wikinews stories.** Stories filed under crime and law, obituaries or missing persons, and stories that give an age, were already out. Of the 13,924 left, 3,819 more are now out, and 10,105 stay.

- 2,168 stories are out because of their topic: accidents, disasters, fires, courts, deaths, police and similar, whether or not code sees a name. At first only those with a name were dropped. A wider search in the rest then found a witness and a victim that code had missed, so the topics were dropped whole.
- 1,651 stories are out because of one sentence: it is about crime, death, illness or a child, and it names somebody whom the same story does not show in a public role ("Senator X", "X, the chairman"). At first a public role in any story was enough. Then somebody killed by the police stayed in, because an official of the same name appears in other stories. For sports the list of words is shorter, because injuries and shots are part of the game.

**Museum titles.** A second reading found photographs of pupils, named together with their school, and a series on people who were wrongly convicted. Code now leaves out a title with a school, a sentence, a scene of a crime or similar, a title with a name and a family word, and every photograph whose title names somebody, because the catalogue does not say who is a public figure. 195 records were replaced by others.

**What can still be missed.** Code finds names by lists, by words that Wikinews never writes in lower case, and by what stands beside a name ("said X", "X, a witness"). A person whose given name and surname are both ordinary words can slip through, and so can a person known by one name. "Public role" is judged from the words beside a name, not checked. The address of a broadcasting decision, kept as the source of an item and never shown in a question, can hold the complainant's surname, as the Authority publishes it.

## 6. Limits

- **Places.** Funding, calls, adverts and copyright are American. Broadcasting complaints come from New Zealand, and about a quarter of them are from before 2000. Numbering plans and address blocks cover the world.
- **Forecasts are not certain.** For `broadband_funding_outcome`, `caller_number_reported_again`, `copyright_renewed` and `broadcast_complaint_upheld` the text does not settle the answer. A simple classifier (words and numbers, 7,000 training items, 1,500 test items) got an AUC of 0.90 for renewals, 0.81 for caller numbers, and 0.70 to 0.83 for the three outcomes of a funding request. For complaints to the broadcasting regulator it was 0.81, on fewer than 180 test items.
- **Choices of people.** Topics, museum classes, product types and the standards of a complaint were chosen by editors, curators, applicants and a regulator. Others might choose differently. A "no" in `story_filed_under_topic` or `complaint_raises_standard` says only that they did not choose it.
- **Exercise data.** The authorisations in `route_origin_validity` and most routes in `next_hop_for_address` are written by code. Only the address block and its network are real. No registry of real authorisations with a clear licence was found.
- **Not a legal finding.** `political_ad_report_on_time` applies the rule in the question to the dates and amounts filed. The commission did not decide these cases.
- **Complaints are not findings.** The FCC does not check complaints about calls, and a caller number can be faked.
- **Withheld details.** Code hides names of people in broadcasting decisions and news summaries. It works by pattern. Whoever complained is hidden by their role in the sentence. Now and then an ordinary word, a programme or a company is hidden as well. Wikinews stories keep the names they printed; stories about crime, courts, accidents, disasters, missing persons and deaths are left out (see section 5).
- **Age.** Copyright entries are from 1950 to 1955. Most Wikinews and Global Voices stories are older than any current model, so a model may have seen them.
- **Language.** English, except the names of topics in `news_code_for_definition` (twelve languages).
- **Not read by an expert.** No one who works in this sector has looked at the items.

**Names after a title, December 30, 2026.** The shared name check did not see a surname after a title ("Dr. Miller") or a name written surname first ("Smith, Mary J"). A second check, `private.titled`, now leaves such records out of the kinds where a name would stand beside a verdict, a complaint, an accident or a funding decision: `broadcast_complaint_upheld` (16) and `complaint_raises_standard` (63). It works by pattern, so a rare form can still slip through.
