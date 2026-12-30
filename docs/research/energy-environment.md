# Energy, utilities, mining and environment (`energy-environment`)

Research, sources and reading log for the sector file `instinctbench/sectors/energy_environment.py` (NAICS 21, 22, 562). Written on 30 December 2026 by an AI system (Claude). Nobody else has checked it.

## 1. Existing benchmarks

"Read" means the abstract or the project page, not the whole paper. "Search only" means a search result, nothing more. I did not check any licence in this table.

| Name | Size | What it asks | Who made the answers | Weakness for our use | Seen |
|---|---|---|---|---|---|
| [NEPAQuAD](https://arxiv.org/abs/2407.07321) | not noted | Questions about U.S. environmental impact statements | GPT-4 with experts, says a search summary | Answers partly from a model; tests reading, not decisions | Abstract |
| [NEPABench](https://www.pnnl.gov/projects/permitai/models-and-benchmarks-thrust) | not found | A suite for permitting: questions, drafting, extracting fields, public comments | not found | About documents, not about what happened later | Project page |
| [WuYu-EnvLE-Bench](https://arxiv.org/abs/2607.17745) | 2,521 items, 14 tasks | Environmental law enforcement in China, from complaint to penalty | Real cases, rules and expert review | Small; a search summary says a model grades the answers | Abstract |
| [Not Your Typical Government Tipline](https://aclanthology.org/2025.emnlp-main.1788/) | not found | Routing citizen tips to the right EPA division | not found | Close to our `complaint_program`; the page gave no abstract | Title |
| [AtmosCoder-Bench](https://arxiv.org/abs/2608.18726) | 436 problems, 3,910 variants | Calculations in environmental science | Built by a pipeline and validated | Science problems, not an office's decisions | Abstract |
| [Climate-Eval](https://arxiv.org/abs/2505.18653) | 25 tasks from 13 datasets | Text classification and questions about climate change | Existing datasets | Discourse about the climate, no records | Abstract |
| [CLIMATE-FEVER](https://arxiv.org/abs/2012.00614) | not noted | Is a claim about the climate supported? | Annotators | Claims from the internet, no records | Abstract |
| [ElecBench](https://arxiv.org/abs/2407.05365) | not noted | Power dispatch knowledge | not found | Knowledge and style, no later record | Abstract |
| [ElectriQ](https://arxiv.org/abs/2507.22911) | 550,000 dialogues, says a search summary | Customer service of power companies | not found | Judges dialogue; no bill to work out | Abstract |
| [WattWorks, EPRI](https://wattworks.epri.com/) | not noted | Questions about power systems, by experts | 94 experts, says a search summary | Knowledge questions | Home page |
| [Energy analytics agents](https://arxiv.org/abs/2606.26346) | 243 problems | Market data and analysis with tools | Experts | Small; tests agents | Abstract |
| PowerGridQA | 28,000+ | Questions on power grids | Textbook and synthetic | Synthetic; licence given as "other" | Search only |

I found no benchmark that asks whether a violation comes back, how a contested penalty ends, whether a planned plant is built or whether a flood alert turns into a warning, with the answer taken from later records. That is what I found in about ten searches, not proof that none exists.

## 2. Real decisions

| Step in the work | Who takes it | Family |
|---|---|---|
| Which water systems need a closer look after an exceedance | Drinking water regulator | `water_limit_exceeded_again` |
| Send a violation record back before it is published | State data steward | `real_water_violation_value` |
| Screen discharge reports for exceedances | Permit compliance officer | `discharge_within_limit` |
| Does a series of exceedances have to be reported as significant | Permit compliance officer | `discharge_reportable_noncompliance` |
| From when may a facility stop filing a greenhouse gas report | Environmental manager | `greenhouse_reporting_first_exit` |
| Turn readings into the public air quality category | Air agency | `air_quality_category` |
| Warn people about tomorrow's air | Air agency | `unhealthy_air_next_day` |
| Which planned plants will be there in time | Grid planner, lender | `planned_generator_outcome` |
| Count on a plant that is planned to close, or not | Grid planner | `planned_retirement_kept` |
| Fill in the technology of a generator record | Energy statistician | `generator_technology` |
| Check a customer's bill | Utility billing office | `electricity_bill_amount` |
| Check a proposed mine safety penalty | Mine operator | `mine_penalty_amount` |
| Is a penalty worth contesting | Mine operator, counsel | `mine_penalty_after_contest` |
| Route a complaint to the right program | Environmental agency intake | `complaint_program` |
| Which complaints are likely to end in a notice | Investigations manager | `complaint_leads_to_notice` |
| Rank violations by severity | Enforcement officer | `violation_severity_class` |
| Which spill cases will take long | Spill response manager | `spill_case_open_after_year` |
| Is a renewable project likely to get permission | Developer, planner | `renewable_project_decision` |
| Call in staff after a flood alert | Flood incident manager | `flood_alert_escalates` |

**Important decisions we do not cover**

| Decision | Why not |
|---|---|
| Cause of a pipeline incident | The PHMSA site refuses automated requests |
| Cause of an offshore incident | BSEE was not explored |
| How serious a nuclear finding is | nrc.gov refuses automated requests |
| Must a power cut be reported | The federal pages with the form's records refuse automated requests |
| Cause of an oil or chemical spill | The robots.txt of the National Response Center timed out four times, so I did not fetch its data. New York's cause field is shown to the reader in our spill family |
| Hazardous waste codes, toxic release forms | Not built. Both are open |
| Environmental impact statements, protected species | Not built. The Australian referrals publish only a project title, too little to decide on |

## 3. Sources

### Used

All were fetched on 30 December 2026. Row counts are of what is kept in `data/raw` (84 MB in total). The addresses are in `energy_environment.lock.json`.

| Key | Publisher | Licence | Rows | Field that gives the answer |
|---|---|---|---|---|
| `epa-sdwis` | U.S. EPA, drinking water violations | Public domain | 451,974 | Value, unit, federal limit; later violations |
| `epa-discharge-monitoring` | U.S. EPA, discharge monitoring reports | Public domain | 1,937,566 | Reported value, limit, exceedance code |
| `epa-greenhouse-facilities` | U.S. EPA, greenhouse gas reports | Public domain | 8,737 | Yearly totals |
| `epa-daily-air-monitors` | U.S. EPA, Air Quality System | Public domain | 1,797,437 | Readings |
| `epa-daily-county-aqi` | U.S. EPA, Air Quality System | Public domain | 1,381,503 | Index and category |
| `eia-generators` | U.S. EIA forms 860 and 923, prepared by Catalyst Cooperative (PUDL) | CC BY 4.0 | 508,358 | Status, technology, retirement date |
| `openei-utility-rates` | OpenEI, U.S. Utility Rate Database | CC0 | 57,359 | Prices and time tables |
| `tx-environment-complaints` | Texas Commission on Environmental Quality | Public domain unless noted | 245,980 | Program, type of notice |
| `tx-environment-violations` | Texas Commission on Environmental Quality | Public domain unless noted | 134,885 | Class of the violation |
| `ny-spill-incidents` | New York State Department of Environmental Conservation | OPEN NY terms | 241,262 | Closing date |
| `uk-renewable-planning` | UK Department for Energy Security and Net Zero | OGL v3.0 | 14,968 | Dates of permission, refusal, withdrawal |
| `uk-flood-warnings` | Environment Agency (England) | OGL v3.0 | 85,982 | Type and time of later messages |
| `msha-assessed-penalties` | U.S. Mine Safety and Health Administration | Public domain | 158,087 | Points and proposed penalty |
| `msha-contested-penalties` | U.S. Mine Safety and Health Administration | Public domain | 446,721 | Penalty after the decision |

Rules shown in the items come from the published texts: 40 CFR 98.2(i), 40 CFR 123.45 Appendix A, 30 CFR 100.3 (all read in the bulk files of govinfo.gov) and 30 Texas Administrative Code 60.2(d) (read in the agency's adoption document). EPA's air quality breakpoints were compared with the table on aqs.epa.gov on 30 December 2026: all of them match.

**Licence points to know**

- MSHA: the Labor Department's copyright page answered "forbidden" to an automated request, so I could not read it. The licence rests on 17 U.S.C. 105, under which works of the U.S. Government have no copyright.
- Texas: the agency's policy says content is public domain "unless otherwise noted". I saw no other note on the two data sets.
- `robots.txt` was read for every host that has one. aqs.epa.gov, arlweb.msha.gov, assets.publishing.service.gov.uk have none (404). The Amazon S3 host of the PUDL files answers 403 for it; Catalyst's documentation offers that bucket for public download. None of the hosts carries a content signal against training.

### Rejected

| Source | Reason |
|---|---|
| National Response Center (spill reports) | robots.txt timed out four times; treated as "do not fetch" |
| phmsa.dot.gov, eia.gov, nrc.gov, data.gov.au, sdi.eea.europa.eu, doe417.pnnl.gov, oe.netl.doe.gov, nopsema.gov.au, opendata.nstauthority.co.uk, data.nsw.gov.au | Blocked, closed or refused an automated request. Not worked around |
| ghgdata.epa.gov | Timed out; the yearly spreadsheet on epa.gov is used instead |
| Sodir (Norwegian wells) | Server error, then time-outs |
| Australian EPBC referrals | Only a project title is published |
| Canada Energy Regulator incidents and non-compliances | Too few usable incidents; non-compliances have no text |
| EIA-861 outage indexes | One index is computed from the other two and always agrees; only two contradictions |

## 4. Reading log

This is an AI system's reading, not a human's. For each family I wrote down my answers to test items before I looked at the labels. "Agreed" counts how often my answer was the label. In a forecast, a disagreement mostly means that the future was not in the record.

| Family | Agreed | What I found and changed |
|---|---|---|
| `discharge_within_limit` | 10 of 10 | Fair |
| `discharge_reportable_noncompliance` | 20 of 20 | Fair. Ten were read before the change and ten after it; some may be the same items. Series with a single exceedance made it easy for a tree on the numbers (92%), so three in five of them are left out (now 89%) |
| `real_water_violation_value` | 10 of 10 | Fair, easy |
| `air_quality_category` | 10 of 10 | Fair, easy. A tree on the numbers got 96% from their position; the pollutants now stand in random order (89%) |
| `mine_penalty_amount` | 10 of 10 | Fair. The gate says the right option is often the longest, because it counts ties: amounts with the same number of digits are equally long |
| `greenhouse_reporting_first_exit` | 12 of 12 | Replaces a yes/no question on the same table. I agreed on 10 of 10 there, but a tree on the numbers got 98.6%, so it was dropped |
| `electricity_bill_amount` | 20 of 20 | One right answer was two cents off the shown prices: bills were computed with six decimals and shown with five. Now both use five. The gate's note on the longest option has the same cause as above |
| `planned_generator_outcome` | 18 of 22 | For 2024 reports "two years later" is the monthly report of October 2026, not the end of the year. The record now says which report is meant |
| `planned_retirement_kept` | 8 of 10 | Fair forecast |
| `generator_technology` | 15 of 22 | Gas engines, gas turbines and oil units look alike when little is stated. The empty value "not stated MW" was fixed |
| `flood_alert_escalates` | 8 of 10 | Fair forecast |
| `unhealthy_air_next_day` | 10 of 12 | Fair forecast; smoke arrives without a sign |
| `mine_penalty_after_contest` | 9 of 12 | Fair forecast. Withdrawn cases are left out, because the file gives 0 for all of them |
| `water_limit_exceeded_again` | 8 of 10 | The generator often took a system's last exceedance, which cannot be followed by another. It now takes a random one |
| `renewable_project_decision` | 5 of 10 | Hard. The record is thin, but it does carry a signal: in our items onshore wind was refused 53% of the time up to 2015, solar 11% since 2016 |
| `complaint_program` | 18 of 22 | Some complaints fit two programs, such as an unlicensed operator of a water system |
| `complaint_leads_to_notice` | 13 of 22 | Hard. The text seldom shows what the investigator will find |
| `spill_case_open_after_year` | 9 of 20 | Hard, close to chance for me. Kept because source and cause do carry a signal: 70% of tank test failures stay open in our items, 30% of storm spills. Newest cases were not thinned like the others, so the date gave a hint; fixed |
| `violation_severity_class` | 3 of 10, then 10 of 14 | The options did not say what the classes mean. They now sum up the rule. Codes such as "[C7]" gave the class away; such texts are now dropped |

In the first look at `water_limit_exceeded_again` and `renewable_project_decision` the tool printed the answers with the items. Those 24 items are not counted.

**Private persons.** Complaint and violation texts are free text and name people. My first filter, a list of common first names, was not good enough: the shared check (`python -m instinctbench.private`) still found likely names in the finished items, some of them of private people who are accused of something. The filter was made stricter and the three families were built again:

| Family | Items that may name a person, before | After | Items before | Items after |
|---|---|---|---|---|
| `complaint_leads_to_notice` | 42 | 0 | 24,000 | 24,000 |
| `complaint_program` | 49 | 0 | 23,131 | 20,771 |
| `violation_severity_class` | 37 | 0 | 24,000 | 24,000 |

- **What the filter does now.** It reads the original text, before any change of case. This matters: about one complaint in seven was typed in capitals and is shown in small letters, where the shared check cannot see a name. Before the change, 108 usable complaints of this kind had a likely name. A text is dropped when a proper name in it is in the Census Bureau's lists, or follows a word such as "alleged that", "owner", "operator", "resident" or "by", unless a word for a firm or a place comes next. Texts with a house number and no word for "street" are dropped too, and the initials of the agency's staff at the end of a complaint are cut off.
- **What it costs.** 4% to 7.5% of the usable texts, among them many that name only a firm or a town.
- **What was read afterwards.** All 294 different pairs of proper names left in the three families, all 63 unknown words that follow such a cue in the texts typed in capitals, and 44 whole texts. Two pairs looked like private operators and were taken out. The rest are firms, water systems, subdivisions, creeks, roads and towns, some of them named after people.
- **What remains in the other families.** `flood_alert_escalates` has 1,023 hits, which are 46 different names of English rivers and areas. `electricity_bill_amount` has one, a tariff named after an island.
- **What can still slip through.** A rare name that stands alone without a cue word, or a person's name used as the name of a firm. The files `tx-environment-complaints` and `tx-environment-violations` in `data/raw` still hold the original texts with names, so they should not be published.

## 5. Limits

- Most sources are from the United States. England's floods and the United Kingdom's planning data are the only others.
- Forecast labels say what was recorded, not what happened. A water system that stops sampling, a state that enters data late or a case that nobody closes changes the answer.
- "No later exceedance" was looked up in EPA's edition of the third quarter of 2026, with a full year of room after the last period used.
- `violation_severity_class` holds an agency's own class. Its staff do not always follow the written definition.
- `generator_technology` counts a unit under the publisher's technology, even where another would fit the numbers.
- `air_quality_category` keeps only days on which our computation and EPA's published category agree. They differ on 1.2% of days, mostly where the published index rests on a reading that is not in our list. Those days are dropped.
- In `unhealthy_air_next_day`, `spill_case_open_after_year` and `discharge_reportable_noncompliance` one class is thinned out. The natural shares are stored with the family. Use them when you choose a threshold.
- `discharge_within_limit` judges one line of a report. Whether a facility is in violation can depend on permit terms that the report does not show.
