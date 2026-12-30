# Construction, engineering and real estate (`construction-real-estate`, NAICS 23, 53, 5413)

Written on 2026-12-30. 20 families in 8 areas, 316,424 items, 15 sources from 13 publishers in four countries.

## How to read this

- **A** means only the abstract was read. **S** means only a search extract was seen. No benchmark below was downloaded or run, and no paper was read in full.
- "Not found" means it was not seen in what was read. It does not mean "no".

## 1. Existing benchmarks

| Benchmark | Size | What it asks | Who made the labels | Licence | Weakness for our use | Seen |
|---|---|---|---|---|---|---|
| [AECBench](https://arxiv.org/abs/2509.18776) | 4,800 questions, 23 tasks | Building codes, calculation, document writing | Written mainly by engineers, checked in two rounds by experts | Paper CC BY-NC-ND 4.0; data licence not checked | Exam-style knowledge; long answers are scored by a model | A |
| [AEC-Bench](https://arxiv.org/abs/2603.29199) | 196 tasks (S) | Construction drawings, references across sheets, project coordination | Not checked | Apache 2.0 | Tests agents that work with images, not one decision | A |
| [CSDataset](https://arxiv.org/abs/2508.09203) | More than 50,000 incidents, about 100,000 inspections (S) | Construction injuries, inspections and violations | US safety regulator's records | Not checked | A dataset with first baselines, not a benchmark of decisions | A |
| [SafeBuild-Bench](https://arxiv.org/abs/2608.00068) | 3,314 tasks from more than 3,000 images | Name or describe a hazard on a site photo | Checked by experts | Paper CC BY 4.0; data licence not checked | Photos only | A |
| [REAL](https://arxiv.org/abs/2507.03477) | 5,316 entries, 14 categories | Knowledge and service in housing sales | Written by real estate experts | Paper CC BY 4.0; data licence not checked | Questions made for the test, not records | A |
| [ReCoQA](https://arxiv.org/abs/2604.17944) | 29,270 questions | Property search with SQL and map calls | Checked by machine | Not checked | Tool use, not a professional's decision | A |

Seen in search extracts only: a study of language models in property appraisal (2506.11812), one on house prices (2611.01615), one on construction safety exams (2411.08320). We found no benchmark of planning permission, building permits, violations, bridge or dam records, or the checking of specifications.

## 2. Decisions, and what stands for them

| Step | Who takes it | Family |
|---|---|---|
| Judge the chance that permission is refused | Planning consultant, buyer of a site | `irish_planning_refused` |
| Advise whether to appeal | Planning consultant | `irish_planning_appeal` |
| Route an application: discretionary or permitted | City planner at intake | `calgary_discretionary_use` |
| Send work to the right permit counter | Permit clerk | `la_permit_type` |
| Follow up permits before they lapse | Permit office, property manager | `sf_permit_expires` |
| Plan for the next inspection | Site manager | `la_inspection_result` |
| Set how serious a building violation is | Building inspector | `nyc_construction_violation_class` |
| Set the deadline for a housing repair | Housing inspector | `nyc_housing_violation_class` |
| Schedule the next audit of a rental building | City inspector | `rental_building_audit_tier` |
| Check a price against comparable sales | Appraiser, agent | `house_sale_price_band` |
| Accept or return an energy report | City reviewer, building owner | `energy_report_adds_up` |
| Check the summary of a bridge inspection, or see that the record is incomplete | Bridge engineer | `bridge_summary_checks` |
| Choose bridges to repair first | Road authority | `bridge_falls_to_poor` |
| Screen dams by hazard | Dam safety engineer | `dam_hazard_class` |
| Pick tenders that fit a trade | Contractor | `works_tender_trade` |
| File a clause under the right division | Specification writer | `spec_division` |
| Check conversions between units | Specification writer, estimator | `spec_dual_units_check`, `real_spec_unit_mismatch` |
| Check that cited standards are listed | Specification writer | `spec_cited_standard_listed` |
| Cite the right standard | Specification writer | `standard_for_title` |

### Important decisions that are not covered

| Decision | Why |
|---|---|
| Cite and classify a site safety violation | The US and UK regulators' sites answered 403; the bulk files we knew of are gone |
| Discipline or license a contractor | State registers were not checked one by one |
| Score the condition of public housing | huduser.gov answered with a bot check; the map service holds one snapshot only |
| Give a home its energy rating | The UK register needs a login; the French one forbids robots |
| Review or award a bid | Texas publishes tabulations without a licence. Quebec's tenders (CC BY) need about 900 MB of downloads and are in French |
| Decide a flood or elevation question | FEMA's robots.txt gave 403, and the claims address gave 404 |
| Grant a variance; decide a UK planning appeal | Open data name the case but not what was asked for |
| Agree a drawing with the specification; judge a site photo | Needs images |
| Lease, eviction and property management decisions | Not looked at |

## 3. Sources

Every source below was fetched on 2026-12-30 with the neutral client of `sources.py`. The licence pages were read. robots.txt was checked by program for each address: it allows them, except that `services.arcgis.com` answers 403, and Contracts Finder and the dam inventory answer 404, for the robots file itself. Those three publish these addresses as open data interfaces, and the data requests were answered normally.

| Source | Publisher | Licence | Rows kept | Field that gives the label |
|---|---|---|---|---|
| [Planning register](https://data-housinggovie.opendata.arcgis.com/) | Department of Housing, Ireland | CC BY 4.0 | 135,878 | `Decision`, `AppealDecision` |
| [Development permits](https://data.calgary.ca/d/6933-unw5) | City of Calgary | Open Government Licence, Calgary 2.1 | 134,020 | `permitteddiscretionary` |
| [Building permits](https://data.lacity.org/d/pi9x-tg5x) | Los Angeles, Building and Safety | CC BY 4.0 | 430,523 | `permit_type` |
| [Inspections](https://data.lacity.org/d/9w5z-rg2h) | Los Angeles, Building and Safety | CC0 | 272,860 | `inspection_result` |
| [Building permits](https://data.sfgov.org/d/i98e-djp9) | San Francisco, Building Inspection | PDDL 1.0 | 112,589 | `status` |
| [Construction violations](https://data.cityofnewyork.us/d/6bgk-3dad) | New York, Buildings | NYC Open Data: no restrictions on use | 230,324 | `severity` |
| [Housing violations](https://data.cityofnewyork.us/d/wvxf-dwi5) | New York, Housing Preservation | same | 447,775 | `class` |
| [Property sales](https://data.cityofnewyork.us/d/w2pb-icbu) | New York, Finance | same | 165,446 | `sale_price` |
| [Building energy](https://data.cityofnewyork.us/d/5zyy-y8am) | New York, Climate and Environmental Justice | same | 146,275 | none: the published figures agree, code changes one |
| [Apartment building evaluations](https://open.toronto.ca/dataset/apartment-building-evaluation/) | City of Toronto | Open Government Licence, Toronto | 18,922 | area scores; the published score is the check |
| [National Bridge Inventory](https://www.fhwa.dot.gov/bridge/nbi/ascii.cfm) 2025 and 2019 | US Federal Highway Administration | US government work | 155,598 and 153,658 | component ratings, `BRIDGE_CONDITION` |
| [National Inventory of Dams](https://nid.sec.usace.army.mil/) | US Army Corps of Engineers | US government work | 92,675 | `Hazard Potential Classification` |
| [Unified Facilities Guide Specifications](https://www.wbdg.org/dod/ufgs) | US Army Corps of Engineers, Navy, Air Force | US government work | 680 sections | section number, reference list, paired units |
| [Contracts Finder](https://www.contractsfinder.service.gov.uk/Search), works notices | UK Cabinet Office | OGL v3.0 | 87,768 | `cpvCodes` |

The bridge files are a one in four sample of structures, the same ones in both years.

### Rejected

| Source | Why |
|---|---|
| osha.gov, notices.hse.gov.uk, data.vancouver.ca | 403 to the neutral client |
| huduser.gov, data.boston.gov | Bot check |
| data.ademe.fr, webarchive.nationalarchives.gov.uk, FEMA | robots.txt forbids it, or answers 403 |
| data.dol.gov | Bulk files no longer there |
| Philadelphia | "reserves all rights in the database" |
| Cook County | Users must presume that they need permission |
| Chicago | The city may order any user to stop |
| UK Housing Ombudsman, Texas bid tabulations, California wildfire damage inspections | No open licence stated |
| UK energy performance certificates | Login |
| UK planning appeals casework (OGL) | Fetched, 186,970 rows, but no description of the scheme: nothing to decide from |
| Toronto Committee of Adjustment (OGL) | A family was built and dropped: the record does not say which variances were asked for |
| Seattle and Los Angeles building energy (public domain) | Fetched for a family that was dropped |
| San Francisco notices of violation (PDDL) | Fetched, not used |
| New Orleans permits | Owner names in the rows |
| Connecticut property sales | The finance release uses them |
| Quebec tenders (SEAO) | Not needed. While looking, the portal's interface was called twice before its robots.txt was read. It disallows that path, and it was not used again |

Usable and not used: Montgomery County (Maryland) permits, Edmonton permits, the planning portal of New South Wales.

## 4. Reading log

**This is an AI system's reading, not an expert's.** The items were test items. The answers were hidden, written down first, and then compared. "Read" adds up the samples, which were taken from the build of that moment; samples of one family can share some items, and families changed afterwards were read again where the table says so. A disagreement does not mean the published answer is wrong.

| Family | Read | Disagreed | What was found and changed |
|---|---|---|---|
| `irish_planning_refused` | 20 | 6 | Two councils (Dún Laoghaire-Rathdown, Wexford) cut every description at 80 characters: both left out. Notes on information sent in later are cut off |
| `irish_planning_appeal` | 20 | 5 | Same source, same changes |
| `calgary_discretionary_use` | 10 | 2 | Nothing changed |
| `la_permit_type` | 20 | 4 | All four in the first ten. Notes on an earlier permit ("supplemental", "department error") could not be answered: left out |
| `sf_permit_expires` | 20 | 5 | The first ten were all "no", so ten more were read, and five of those differed. Hard, but not without signal (see limits). Street addresses in lower case are now masked |
| `la_inspection_result` | 10 | 3 | A forecast. Nothing changed |
| `nyc_construction_violation_class` | 20 | 7 | The register spells the title of one section in several ways, and some spellings go with one class: each section now has one title. Rare class 3 is sampled more. Number plates masked. The same section can carry any of the three classes, so part of this is the inspector's judgement |
| `nyc_housing_violation_class` | 10 | 1 | The same words with two classes are left out |
| `rental_building_audit_tier` | 20 | 0 | Too easy at first (a classifier got 97%): all scores near a limit are kept, and one in three of the others |
| `house_sale_price_band` | 10 | 4 | A forecast from five earlier sales. Nothing changed |
| `energy_report_adds_up` | 20 | 0 | Errors of ten times could be seen from size alone: errors are now 6% to 70% |
| `bridge_summary_checks` | 12 | 0 | Replaces `bridge_condition_class` (10 read, 0 disagreed), whose rule a classifier could learn from the numbers |
| `bridge_falls_to_poor` | 10 | 2 | A forecast. Nothing changed |
| `dam_hazard_class` | 20 | 4 | Small drainage areas were printed as 0: decimals are now shown |
| `works_tender_trade` | 44 | 5 | Counted after a redesign. In the first design, kinds of building (school, homes) overlapped with trades: left out, and so are fire doors. One more item of the 44 said too little to answer. Names, signatures and instructions for the portal are cut |
| `spec_division` | 10 | 2 | Both arguable (water treatment, grounding of an airfield) |
| `spec_dual_units_check` | 10 | 0 | The inch-pound value now stands in brackets |
| `real_spec_unit_mismatch` | 18 | 0 | **Not a blind reading**: the arithmetic of all 18 test items was checked with the answers known. All 78 mismatches of the family were also looked at. Some are slips in unit names, some are coarse rounding such as "1 mm (1/16 inch)" |
| `spec_cited_standard_listed` | 14 | 0 | Sections that list a tank standard with a number like a US social security number are left out |
| `standard_for_title` | 10 | 1 | Local instructions known by a number only cannot be told from a title: left out |

The last changes to tenders, to the masks of telephone numbers and addresses, and to `standard_for_title` were made after these readings. They were checked by searching the items, not by a new blind reading. The same holds for the records left out because they may name a person (next table).

### Private people

Free text in public registers names applicants, tenants, workers and contact persons. Records that may do so are left out, not masked. The hits come from the shared check (`python -m instinctbench.private`) on 2026-12-30. Its first version passed over John, Michael and about 200 other common first names. The corrected version finds more, so the last column but one is not on the same footing as "hits before".

| Family | Items before | Items now | Hits before, first version | Hits now, corrected version | What the hits now are |
|---|---|---|---|---|---|
| `irish_planning_refused` | 24,000 | 24,000 | 75 | 5 | The national water company, a height |
| `irish_planning_appeal` | 11,832 | 11,456 | 47 | 9 | The national water company |
| `la_permit_type` | 24,000 | 24,000 | 20 | 4 | Heights of walls, a slope |
| `la_inspection_result` | 18,276 | 18,238 | 12 | 2 | Heights and lengths of walls |
| `sf_permit_expires` | 9,776 | 9,628 | 0 | 0 | The check needs capitals, and this register has none: its records were tested with capitals added |
| `nyc_construction_violation_class` | 24,000 | 24,000 | 47 | 1 | A ramp |
| `nyc_housing_violation_class` | 24,000 | 24,000 | 11 | 0 | |
| `works_tender_trade` | 15,784 | 15,442 | 195 | 144 | Schools, hospital wings, parks, a ship, places and firms |
| `spec_division` | 15,304 | 15,303 | 4 | 0 | |
| `calgary_discretionary_use` | 18,290 | 18,290 | 3 | 4 | A city depot, an arena and two brands |
| `house_sale_price_band` | 24,000 | 24,000 | 25 | 88 | Two neighbourhoods of Queens |
| `dam_hazard_class` | 24,000 | 24,000 | 6 | 25 | Counties |
| `standard_for_title` | 4,077 | 4,077 | 2 | 2 | A method of titration |
| All | 317,329 | 316,424 | 447 | 284 | |

The rule goes further than the shared check. It also leaves out a record with a telephone number, a personal licence or registration number, a notice in which someone applies (a person or a company), a named inspector, a given name common in Ireland, or two words rare in that register after a word such as "tenant" or "worker". It leaves out some harmless records too, mostly with names of streets and firms.

All 284 hits that remain were read by an AI system, and none is a private person. The corrected check brought up no private person that the rule had let through. A separate search, for a given name before a word such as "Hill", found one, in the address block of a tender: that form is now covered. About 140 notes were read in full on an earlier build of the same day. None held a name, and one held a registration number, which is covered too.

### Dropped families

| Family | Why |
|---|---|
| `toronto_variance_refused` | The record does not hold the variances that were asked for |
| `building_energy_next_year` | Weakest signal of the forecasts: a classifier's AUC was 0.62, and 3 of 10 were read differently |
| `bridge_condition_class` | Replaced by `bridge_summary_checks` |

### Lines the gate marks as LOOK

| Line | Reason to keep it |
|---|---|
| `la_permit_type`: a cheap method gets 94% | A real and easy decision. It shows where a fast model is enough |
| `rental_building_audit_tier`: a cheap method gets 94% | Adding the scores approximately is often enough. What is left is near a limit |
| `sf_permit_expires`, `bridge_falls_to_poor`: one label is 75% | The build limits classes to 3 to 1. In the source the rare answer is 5% and about 6% |
| `house_sale_price_band`: the right option is the longest in 49% | Ties. It is the only longest option in 6% |
| `house_sale_price_band`, `dam_hazard_class`, `works_tender_trade` and four others: items may name a person | Read: places, buildings, firms, brands and a method, no private person (table above) |
| `spec_dual_units_check` (4,939) and `standard_for_title` (4,077): fewer than 5,000 items | All that the specifications hold |
| No family with the demand `read` | None fits a decision of this sector without being made up |

## 5. Checks of the labels against the publisher's own figures

- The federal rule for bridge condition gave the published class for every bridge of the 2025 file.
- The score rule for Toronto's buildings gave the published score for 11,759 of 11,759 evaluations.
- New York's energy intensity equals energy divided by the floor area the owner reported, within 1%, for 97.5% of reports. Only reports that agree within 1% are used.
- No three-week window of the UK tenders came near the interface's limit of 1,000 notices (the largest had 802).
- Of 18,342 paragraphs with a citation in the specifications, 8 cite a standard that their list does not hold. That is too few for a family of real errors.

**Added on December 30, 2026, after the models had answered.** `real_spec_unit_mismatch`: 250 boiler horsepower is 2,452 kW, and "13/4 inch" stands for one and three quarters. Paragraphs that fit in such a reading were left out: 152 items instead of 156.

## 6. Limits

- **Places.** New York gives four families, Los Angeles two and San Francisco one. Ireland, Calgary, Toronto and the United Kingdom give the rest of the local records; bridges, dams and specifications are federal and American. Rules differ elsewhere.
- **Forecasts are not certain.** For the six `later_record` families the content does not settle the answer. Simple classifiers got an AUC of 0.65 (inspections) to 0.80 (appeals, bridges); prices were not measured this way.
- **Natural rates.** Refusals are 12.7% of Irish decisions, expired permits about 5% in San Francisco, and bridges that fell from fair to poor about 6%. The items are more balanced than that, so a threshold has to be checked on the user's own data.
- **Classes set by people.** Violation classes, dam hazard and tender codes are the publisher's entries. We did not check them against the site, and some are likely wrong.
- **Withheld details.** Records that may name a private person are left out, and code hides addresses, postcodes, e-mail addresses and number plates. Both work by pattern, so a rare or misspelled name in free text may have been missed. Names of companies, public bodies, and buildings and places called after a person are shown.
- **Age.** `rental_building_audit_tier` ends in February 2023, because the city changed its method. The energy reports and bridges are dated by year.
- **Specifications.** They are American military guide texts with blanks and choices in brackets, not the final text of a project.
