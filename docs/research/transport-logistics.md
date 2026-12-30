# Transport, customs and logistics: research, sources and reading log

State on 2026-12-30. The sector covers NAICS 48-49 (transport and warehousing), customs work, and vehicle safety. An AI system did the research, the code and the reading described here. No person has checked the items yet.

## 1. Existing benchmarks

"Read" means the abstract page or the dataset page was opened. "Search" means only a search result was seen. "Map" means the line comes from `sector-map.md`, or from `decision-model-benchmarks.md`, and was not checked again.

| Benchmark | Size | What it asks | Who made the labels | Licence | Weakness | Seen |
|---|---|---|---|---|---|---|
| [ATLAS](https://arxiv.org/abs/2509.18400) | 18,731 US customs rulings, 2,992 codes | The US tariff code of a product | US customs rulings | MIT on the model card; none stated on the abstract page | One decision. Free answer, not typed | Read; size from a search result |
| [HSCodeComp](https://arxiv.org/abs/2510.19631) | 632 products | The 10-digit code, for agents that search | Human experts | CC BY 4.0 on the paper | Small | Read |
| HS-BENCH ([NLLP 2026](https://aclanthology.org/2026.nllp-1.49/)) | 1,390 descriptions | A code with its legal reasons | Customs rulings | Not found | One decision | Search, map |
| CustomsBench | 2,520 tasks, 400 public | Customs tasks | Computed | Apache 2.0 for the public part | Mostly private | Map |
| [IMDG Code compliance](https://arxiv.org/abs/2608.21036) (DGEval) | 1,678 questions, 13 models | Dangerous goods rules at sea | Experts, and lookups in the dangerous goods list | CC BY 4.0 on the paper; data release not found | Knowledge questions, partly open-ended | Read |
| [Pre-Flight](https://arxiv.org/abs/2607.01829) | 300 questions | Airport ground operations and aviation rules | Practitioners | Data licence not found | Small. Knowledge, not cases | Read |
| [NOTAM-Evolve](https://arxiv.org/abs/2511.07982), [Knots](https://arxiv.org/abs/2511.12630) | 10,000 and 12,347 notices | Reading notices to pilots | Experts, partly with model help | Not found | One document type | Search |
| "NOTAM typed decisions" | Not checked | Not checked | Not checked | Not checked | Named in our survey; a new search did not find it | Map |
| [LogiScope-VQA](https://arxiv.org/abs/2609.09790) | Not checked | Hazards in warehouse pictures | Not checked | Not checked | Pictures only | Search |
| [Railway narratives study](https://arxiv.org/abs/1810.07382) | US rail accident reports | The cause code from the narrative | The railroads' own codes | Study, no released test set found | Most frequent causes only; about 75% accuracy | Search |

LDM Decision Bench is the broadest rival (see `decision-model-benchmarks.md`). Its categories were not checked for transport tasks here.

**What is missing in the field.** We found no typed benchmark for roadside inspection, roadworthiness, driver hours, recall matching, rail or air accident coding, flight punctuality or dispatch weather. This is what a limited search showed, not proof that none exists.

## 2. The decisions

| Step in the work | Who takes it | Family |
|---|---|---|
| Match a foreign recall notice to a campaign on file | Recall desk of a dealer or importer | `recall_same_defect_two_countries` |
| Stop the sale of a vehicle under recall | Dealer, fleet manager | `recall_covers_vehicle` |
| Grade a defect in an annual test | Vehicle tester | `mot_worst_defect` |
| Expect a car to fail next time | Fleet manager, warranty desk | `mot_fails_next_year` |
| Take a truck off the road after an inspection | Roadside inspector | `truck_out_of_service` |
| Check a carrier before giving it freight | Broker, shipper | `carrier_maintenance_measure` |
| Know how long a driver may still drive | Dispatcher | `driver_hours_limit` |
| Code the cause of a train accident | Railroad safety office | `rail_accident_cause` |
| Code the event of an air accident; pick its probable cause | Investigator, insurer | `aviation_accident_event`, `aviation_probable_cause` |
| Expect a late arrival | Operations control, travel desk | `flight_arrives_late` |
| Find the wrong time in a flight record | Data quality desk | `flight_times_wrong_entry` |
| Name an alternate airport | Flight dispatcher | `alternate_airport_needed` |
| Expect low cloud or poor visibility at arrival | Flight dispatcher | `arrival_weather_turns_low` |
| Compute the duty; send back an incomplete entry | Customs broker | `import_duty_due`, `customs_entry_missing_fact` |
| Classify goods | Customs broker, customs officer | `tariff_ruling_chapter`, `tariff_ruling_code` |
| Check a dangerous goods paper; load a mixed truck | Shipper, dangerous goods adviser | `shipping_paper_matches_table`, `dangerous_goods_segregation` |

**Not covered, and why**

- **Freight claims, late deliveries, carrier choice and freight invoices.** We found no open records with an outcome.
- **Ships and ports**: detention after a port inspection, ship accidents. The US Coast Guard, UNECE and Canadian accident pages refuse automated requests, and one ship warnings service was down.
- **Hazardous materials incidents.** The US download address answered 404.
- **Pipelines and public transit safety.** Not looked at for lack of time.
- **Export control and sanctions screening.** Sanctions belong to the finance sector. Export control was not looked at.
- **Airworthiness directives.** Two families were built and dropped (section 4).
- **Warehouse work**: stock counts, picking errors. No open records found.

## 3. Sources

### Used

"Label" is the field or the rule that gives the answer.

| Source | Publisher | Licence, and where it was read | Label |
|---|---|---|---|
| `nhtsa-recall-campaigns` | US National Highway Traffic Safety Administration | Public domain, stated on the [dataset page](https://data.transportation.gov/d/6axg-epim) | Campaign number; models, years and build dates |
| `tc-vehicle-recalls` | Transport Canada | [Open Government Licence - Canada](https://open.canada.ca/en/open-government-licence-canada) | Manufacturer's campaign number |
| `dvsa-mot-test-pairs`, `dvsa-mot-defect-list` | UK Driver and Vehicle Standards Agency | Open Government Licence, stated on the [dataset page](https://www.data.gov.uk/dataset/c63fca52-ae4c-4b75-bab5-8b4735e1a4c9/anonymised-mot-tests-and-results) | Grade of each defect; result of the later test |
| `fmcsa-truck-inspections` | US Federal Motor Carrier Safety Administration | US government work. The dataset page states no licence | Out-of-service flag; severity and time weights |
| `fra-rail-accidents` | US Federal Railroad Administration | Public domain, stated on the [dataset page](https://data.transportation.gov/d/85tf-25kj) | Primary cause code |
| `ntsb-aviation-accidents` | US National Transportation Safety Board | US government work. No licence page found | Defining event; probable cause |
| `bts-on-time-flights` | US Bureau of Transportation Statistics | US government work. Its policy page refuses automated requests, so it was not read | Times reported by the airline |
| `iem-airport-forecasts`, `iem-airport-observations` | Iowa Environmental Mesonet, from the US National Weather Service | Public domain, stated in its [disclaimer](https://mesonet.agron.iastate.edu/disclaimer.php) | The forecast's own groups; the later observation |
| `hmrc-advance-tariff-rulings` | HM Revenue & Customs | Open Government Licence, stated on the ruling pages | Commodity code of the ruling |
| `dbt-uk-tariff-codes`, `dbt-uk-tariff-measures` | UK Department for Business and Trade | Open Government Licence, stated on the [data page](https://data.api.trade.gov.uk/v1/datasets/uk-tariff-2021-01-01/versions/latest/metadata?format=html) | Codes in force; duty rates |
| `ecfr-title-49` | US Pipeline and Hazardous Materials Safety Administration, through GPO | US government work, see the [govinfo policy](https://www.govinfo.gov/about/policies) | Hazardous Materials Table; segregation table |

For US government works without a licence line, the licence address points to [title 17, section 105](https://www.copyright.gov/title17/92chap1.html#105) of the US Code, which keeps such works out of copyright. `robots.txt` was read for the hosts used. static.nhtsa.gov, tax.service.gov.uk and data.api.trade.gov.uk have none (404). data.transportation.gov asks for one second between requests.

**What was removed for privacy.** Vehicle identification numbers, plates, carrier numbers, aircraft registrations, and owner and operator names are not kept. Rail and aviation narratives pass a filter for names. The filter cannot promise to find every name.

### Rejected

| Source | Reason |
|---|---|
| US customs rulings (rulings.cbp.gov), US tariff (hts.usitc.gov) | Refuse automated requests |
| US Coast Guard, UNECE, Canadian Transportation Safety Board files | Refuse automated requests |
| www.nhtsa.gov, www.phmsa.dot.gov, railroads.dot.gov, transportation.gov pages | Refuse automated requests. Other official hosts serve the data that was used |
| US ship warnings (msi.nga.mil), Australian accident reports (atsb.gov.au) | Did not answer |
| US hazardous materials incidents (portal.phmsa.dot.gov) | Address answered 404 |
| UK recall search | Bot check |
| UK online tariff (trade-tariff.service.gov.uk) | Its robots.txt answered 403, so it was left alone |
| eCFR text service | robots.txt disallows it. The GPO bulk file was used |
| EU ship emissions (THETIS-MRV) | Address answered 404. Licence not checked |
| Canadian aviation occurrences (CADORS) | The open files have no narrative |
| MOT results for 2023 | The archive uses a compression our tools cannot read. Months of 2024 were used |
| FAA airworthiness directives | Fetched, then dropped with their two families |

## 4. Reading log

An AI system read test items of every family. It wrote its answers down first and then compared, except where the table says otherwise. A match shows that an item can be answered from its text. It does not prove that the publisher's label is right.

"Before" means an earlier version of the family.

| Family | Matched | What was found and changed |
|---|---|---|
| `recall_same_defect_two_countries` | 5 of 5 new items; before: 10 of 10, 9 of 10 | One "no" pair described nearly the same brake fault under two campaign numbers. Such pairs are now left out |
| `recall_covers_vehicle` | 10 of 10 | |
| `mot_worst_defect` | 10 of 10, some seen before; before: 9 of 10, 8 of 9 | The reader took a slightly loose silencer and a flat-looking tyre for the wrong grade; the manual decides. Common defects gave a word model 97%, so each worst defect now appears in 60 tests at most. The word model then gets 77% |
| `mot_fails_next_year` | 5 of 10 | A forecast, near chance for the reader and for the word model (59%). The hardest family |
| `truck_out_of_service` | 8 of 10 | One brake case and one English language case went the other way |
| `carrier_maintenance_measure` | 10 of 10 | |
| `driver_hours_limit` | 10 of 10 | |
| `rail_accident_cause` | 7 of 7 new items; before: 7 of 10, 11 of 14 | Earlier misses were narratives that never say why. A narrative must now hold a word that points to a cause. Catch-all codes are out |
| `aviation_accident_event` | 6 of 9; before: 4 of 10, 8 of 9 | Overlapping codes were merged and cut-off reports removed. The new misses: a tyre fire, an open canopy, and a report that only pointed to a longer one. The last kind is now left out |
| `aviation_probable_cause` | 10 of 10, some seen before; before: 8 of 10, 5 of 6 | Wrong causes that nearly repeat the right one are left out |
| `flight_arrives_late` | 8 of 10 | A forecast |
| `flight_times_wrong_entry` | 10 of 10; before: 10 of 10 | Changes of up to an hour gave odd values, and a small numeric model found the wrong entry in 53% of items. Changes are now 2 to 9 minutes, and that model gets 29% where the commonest answer gets 21% |
| `alternate_airport_needed` | 9 of 10 | The miss was a reading error: the reader overlooked a probable snow shower. Ten more items were read with the answers in view, and all looked right |
| `arrival_weather_turns_low` | 10 of 12 | A forecast. Both misses were weather that differed from the forecast. A temporary period stood before its main period; fixed |
| `import_duty_due` | 10 of 10 | |
| `customs_entry_missing_fact` | 16 of 16 new items; before: 12 of 12 | A missing customs value was too common and too easy, so other facts are now removed more often |
| `tariff_ruling_chapter` | 9 of 10 | A sleeping bag liner went to chapter 94, not 63 |
| `tariff_ruling_code` | 8 of 10 | Lines repeated a long shared beginning, which now stands in the heading. The misses: a pet dental powder and a wooden light arch. Some lines are close to each other |
| `shipping_paper_matches_table` | 10 of 10 | |
| `dangerous_goods_segregation` | 11 of 11 | Class names with commas were ambiguous and were rewritten |

A scan of all items found a few contact lines of foreign investigators, one telephone number, and a few rail reports that spoke of a child or a suicide. The rules now leave these out.

**Lines the gate marks "LOOK", and why they stay**

- `recall_same_defect_two_countries` (2,662 items) and `tariff_ruling_chapter` (4,586) have fewer than 5,000 items. The sources hold no more clean pairs, and one ruling gives one chapter item.
- `carrier_maintenance_measure` and `import_duty_due`: "the right option is the longest". The gate counts ties. The right option is longest on its own in 0.0% and 0.1% of items.
- `shipping_paper_matches_table` has no dates, because the table of a regulation has none for its rows.

### Built and dropped

| Family | Why |
|---|---|
| `real_rail_damage_total` | The 125 "errors" were totals above $1 million that the file had rounded |
| `railroads_agree_on_cause` | About 2,000 items, and the narratives often leave the answer out. 7 of 10 matched |
| `recall_later_expanded` | About 1,650 items. "No" only meant that no later reference was found |
| `airworthiness_directive_urgent` | Many abstracts hold no fact that decides the question; two of ten named no defect at all |
| `directive_compliance_time` | 12 of 12 matched, but counting shared words gave 49% where the commonest answer gave 27%. That would fail the gate |

**Added on December 30, 2026, after the models had answered.** `flight_times_wrong_entry`: in 131 items the changed departure delay read "on time" for a flight that left a few minutes early, which many would call right. Another value is used there now.

## 5. Limits

- **Coding families hold real noise.** `rail_accident_cause` and `aviation_accident_event` use the code that the railroad or the investigator chose. An accident is a chain of events, and two codes can both be defended. Do not expect 100%.
- **Forecast families have a ceiling.** `mot_fails_next_year`, `flight_arrives_late` and `arrival_weather_turns_low` ask about an outcome that the text does not settle. Judge them by calibration, not by accuracy alone.
- **Drawn cases.** In `recall_covers_vehicle`, `driver_hours_limit`, `import_duty_due`, `customs_entry_missing_fact`, `shipping_paper_matches_table` and `dangerous_goods_segregation`, code drew the case and the rules or rates are real. No such shipment or driver existed.
- **Rules are given in short form.** The duty families leave out quotas, suspensions and VAT. The alternate airport rule is the basic US one and has exceptions for some operators. The hours rule leaves out exceptions. The segregation family covers US road rules only. None of this is advice.
- **`truck_out_of_service` is easy.** A small word model reaches 92%, because some violations nearly always take a truck off the road.
- **`recall_same_defect_two_countries` leaves out the hardest pairs.** Two campaigns of one maker on nearly the same fault cannot be told apart from the text, so they were removed. The family is easier than the real task.
- **Mostly US and British data**, with one Canadian source. Rulings are British and start in 2024.
- **Models may know some records.** Accident reports, recalls and rulings are public, and older ones may be in training data.
- **Names.** A later scan with `instinctbench.private` found one railroad employee named in `rail_accident_cause`; narratives with a likely name are left out now. In the aviation families the hits are airports named after people and home-built aircraft, which are officially named after their builders.

**Added on December 30, 2026, after the models had answered.** `recall_covers_vehicle`: 55 items were replaced, most of them because the "other" model was a listed one in another spelling ("GEM EL" for "GEM eL").

**Names after a title, December 30, 2026.** The shared name check did not see a surname after a title ("Dr. Miller") or a name written surname first ("Smith, Mary J"). A second check, `private.titled`, now leaves such records out of the kinds where a name would stand beside a verdict, a complaint, an accident or a funding decision: `aviation_accident_event` (2) and `aviation_probable_cause` (4). It works by pattern, so a rare form can still slip through.
