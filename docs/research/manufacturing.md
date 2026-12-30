# Manufacturing and product safety: research note

Sector `manufacturing`, NAICS 31 to 33 without food (311, 312), medicines (3254) and medical devices (3391). Written on 30 December 2026. The survey, the choice of sources, the rules and the reading were done by an AI system (Claude). No model wrote, chose or corrected a label.

**19 families in 6 areas, 162,586 items, 11 sources from 10 publishers.**

| Area | Family | Type | Origin of the answer | Demand | Items | Test items | Cheap method | Commonest |
|---|---|---|---|---|---:|---:|---:|---:|
| Unsafe products | `unsafe_product_risk` | choice | publisher field | classify | 6,765 | 735 | 96% | 23% |
| Unsafe products | `unsafe_product_category` | choice | publisher field | classify | 13,513 | 1,418 | 95% | 16% |
| Unsafe products | `product_recalled_from_buyers` | yes/no | publisher field | forecast | 11,234 | 1,232 | 80% | 50% |
| Unsafe products | `brand_reported_again` | yes/no | later record | forecast | 5,395 | 543 | 76% | 68% |
| Unsafe products | `uk_product_risk_level` | score | publisher field | classify | 3,291 | 337 | 69% | 65% |
| Unsafe products | `recall_refund_or_fix` | yes/no | publisher field | forecast | 4,576 | 454 | 87% | 54% |
| Unsafe products | `recall_unit_check` | choice | injected error | read | 16,000 | 1,617 | 41% | 34% |
| Product rules | `real_barcode_error` | yes/no | arithmetic (real errors) | compute | 1,112 | 120 | 50% | 50% |
| Product rules | `fridge_energy_limit_check` | yes/no | injected error | compute | 5,348 | 722 | 55% | 51% |
| Chemical hazards | `hazard_label_check` | yes/no | injected error | verify | 3,536 | 342 | 60% | 53% |
| Chemical hazards | `mixture_skin_hazard` | choice | arithmetic | compute | 12,000 | 1,313 | 61% | 30% |
| Quality control | `control_chart_signal` | choice | arithmetic | compute | 10,647 | 912 | 47% | 30% |
| Quality control | `engine_audit_decision` | choice | arithmetic | compute | 6,000 | 619 | 51% | 40% |
| Production planning | `industry_of_product` | choice | publisher field | classify | 8,877 | 883 | 86% | 18% |
| Production planning | `industry_code_match` | choice | publisher field | match | 8,877 | 883 | 38% | 23% |
| Production planning | `factory_output_next_month` | yes/no | later record | forecast | 20,000 | 1,778 | 64% | 50% |
| Production planning | `capacity_use_check` | yes/no | injected error | compute | 4,760 | 570 | 59% | 50% |
| Aircraft parts | `aircraft_defect_system` | choice | publisher field | classify | 17,160 | 1,626 | 88% | 9% |
| Aircraft parts | `aircraft_defect_comes_back` | yes/no | later record | forecast | 3,495 | 338 | 62% | 59% |

"Cheap method" is the best of the simple baselines in `manufacturing.baselines.json`. "Commonest" is the share of the commonest answer in the same test items.

# 1. Existing benchmarks

**A** means only the arXiv abstract was read. **F** means that a file of the project was opened as well. No paper was read in full and no dataset was downloaded. "Not found" means that what was read does not say it.

| Benchmark | Size | What it asks | Who made the labels | Licence | Weakness for our purpose | Read |
|---|---|---|---|---|---|---|
| [RECALL-MM](https://arxiv.org/abs/2503.23213) (2025) | 6,874 recalls, by a search result | Groups US consumer product recalls and predicts hazards from product pictures | CPSC records, "augmented using generative methods" | Not found | Part of the fields come from a model | A |
| [IndustryBench](https://arxiv.org/abs/2605.10267) (2026) | 2,049 items, in four languages | Questions on industrial procurement, from Chinese national standards and product records | Drafted by a language model, 70.3% rejected after a search-based check; answers scored by a model | CC BY-NC-SA 4.0, by a search result | Model-made questions and a model as judge | A |
| [FailureSensorIQ](https://arxiv.org/abs/2506.03278) (2025) | 8,296 questions, by a search result | Which sensor shows which failure mode | Not found | CC BY 4.0 (licence file opened) | Knowledge questions, not cases | A, F |
| [AssetOpsBench](https://arxiv.org/abs/2506.03828) (2025) | 140+ queries | Agents for the upkeep of industrial assets | Queries written by people; a simulated plant | Not found | Small; tasks for agents, not decisions | A |
| [CAMB](https://arxiv.org/abs/2508.20420) (2025) | Not found | Knowledge and reasoning in civil aviation maintenance | Not found | Not found | Origin of the answers not stated in the abstract | A |
| [Knowledge extraction for maintenance](https://arxiv.org/abs/2507.22935) (2025) | Not found | Names, links and relations in FAA maintenance text | A baseline set derived from public FAA data | Not found | Extraction, not a decision | A |
| [DesignQA](https://arxiv.org/abs/2404.07917) (2024) | About 1,450 questions, by a search result | Finding and applying the rules of a student racing competition | Not found | Not found | One rule book; pictures needed | A |
| [FORGE](https://arxiv.org/abs/2604.07413) (2026) | Not found | Checking workpieces, surfaces and assemblies in pictures and 3D scans | Not found | Not found | Pictures | A |
| [UniPCB](https://arxiv.org/abs/2601.19222) (2026) | Not found | Inspection of circuit boards in pictures | Collected from other datasets | Not found | Pictures | A |
| [IMDD-1M](https://arxiv.org/abs/2512.24160) (2025) | 1,000,000 pairs of picture and text | Naming and describing surface defects | "Expert-verified annotations" | Not found | Pictures; who wrote the first text is not in the abstract | A |
| [Defect Spectrum](https://arxiv.org/abs/2310.17316) (2023) | Not found | Marking defects in pictures | Refined from four older datasets | Not found | Pictures, some made by a generator | A |
| [ChemSafetyBench](https://arxiv.org/abs/2411.16736) (2024) | More than 30,000 samples | Properties, legal uses and synthesis of chemicals | Templates written by hand | Not found | Tests refusals; one part asks for syntheses, which we leave alone | A |
| [Safety data extraction](https://arxiv.org/abs/2606.11204) (2026) | More than 50,000 extracted fields | Reading safety data sheets into fields | Not found | Not found | Extraction, not a decision | A |

What the survey shows:

- Most work on manufacturing tests pictures of defects. Text decisions are rare.
- We found no public benchmark that asks for the system code of an aircraft defect report, the class of a chemical mixture under the EU rules, the check of a hazard label, or the handling of a product safety alert. We searched by name and topic on the web. A gap in our search is possible.
- Where text questions exist, a language model often drafted them or judged the answers.

# 2. Real decisions

| Workflow step | Who takes it | Family |
|---|---|---|
| Name the hazard of a product defect | Product safety engineer, market surveillance officer | `unsafe_product_risk` |
| File a reported product in a category list | Market surveillance officer | `unsafe_product_category` |
| Recall from buyers, or only take off the shelves | Manufacturer, authority | `product_recalled_from_buyers` |
| Keep a brand on the watch list | Market surveillance officer, marketplace | `brand_reported_again` |
| Set the risk level of an unsafe product | Authority | `uk_product_risk_level` |
| Give a refund, or repair and replace | Manufacturer | `recall_refund_or_fix` |
| Tell a customer whether their unit can belong to a recall | Customer service | `recall_unit_check` |
| Find wrong barcodes in a published register | Packaging and master data clerk | `real_barcode_error` |
| Check the figures of an energy label | Compliance engineer | `fridge_energy_limit_check` |
| Check a chemical label against the classification | Regulatory affairs | `hazard_label_check` |
| Classify a mixture from its ingredients | Regulatory affairs | `mixture_skin_hazard` |
| Stop a line when the process leaves control | Quality engineer | `control_chart_signal` |
| Go on testing, pass or fail in a sampling plan | Quality inspector | `engine_audit_decision` |
| Give a plant or supplier its industry code | Purchasing, statistics | `industry_of_product`, `industry_code_match` |
| Plan for more or less output next month | Production planner | `factory_output_next_month` |
| Check the ratios of a production report | Controller | `capacity_use_check` |
| Code a defect report by aircraft system | Maintenance records clerk | `aircraft_defect_system` |
| Pick the repairs that need a second look | Reliability engineer | `aircraft_defect_comes_back` |

**Important decisions that are not covered**

- *Does an injury or complaint report lead to a recall?* It needs the US injury data (NEISS) and the notices of violation. www.cpsc.gov refuses automated clients.
- *Tariff code of a product.* Customs rulings belong to transport and trade; that sector was asked to look at them first.
- *Is a part within tolerance, does a stack of tolerances fit, is a bill of materials complete?* We found no open records with drawings and results. Items made only from templates were left out on purpose.
- *Does an aircraft defect lead to an airworthiness directive?* The link between reports and directives is not a field in the FAA data.
- *Is a surface defect acceptable?* It needs pictures, or measurements whose meaning is documented.
- *Does an article meet the limits for lead, phthalates and the like?* We built a family on the law that an alert names, and dropped it: the text almost always gives the law away.
- *Scheduling, make or buy, supplier choice, price quotes.* No public record of the options and the outcome was found.

# 3. Sources

## Used

| Source | Publisher | Address | Licence | Rows | Field that gives the label |
|---|---|---|---|---:|---|
| `census-naics-index` | US Census Bureau | https://www.census.gov/naics/ | [US government work](https://www.census.gov/about/policies/open-gov/open-data.html) | 10,164 | Industry code of each index entry |
| `cfr-product-rules` | Office of the Federal Register, GPO | https://www.govinfo.gov/app/collection/cfr | [US government work](https://www.govinfo.gov/about/policies) | 342 | Equations of the energy limits; pass and fail numbers |
| `cpsc-recalls` | US Consumer Product Safety Commission | https://www.saferproducts.gov/RestWebServices/Recall?format=json&RecallNumber=24001 | [US government work](https://www.saferproducts.gov/RestWebServices/Recall) | 10,144 | Remedy options; sale period, price, country |
| `ec-safety-gate-alerts` | European Commission, Directorate-General for Justice and Consumers | https://ec.europa.eu/safety-gate-alerts/screen/webReport | [CC BY 4.0, changes made](https://commission.europa.eu/legal-notice_en) | 26,749 | Risk type, category, measures; later alerts; barcode |
| `epa-energy-star-barcodes` | US Environmental Protection Agency, ENERGY STAR | https://data.energystar.gov/d/8edu-y555 | [US government work](https://edg.epa.gov/EPA_Data_License.html) | 40,427 | Barcode (check digit) |
| `epa-energy-star-refrigeration` | US Environmental Protection Agency, ENERGY STAR | https://data.energystar.gov/d/p5st-her9 | [US government work](https://edg.epa.gov/EPA_Data_License.html) | 5,704 | Product class, adjusted volume, federal maximum |
| `eu-clp-annex-vi` | Publications Office of the European Union (CELLAR) | https://eur-lex.europa.eu/eli/reg/2008/1272/oj | [CC BY 4.0, changes made](https://op.europa.eu/en/web/about-us/legal-notices/publications-office-of-the-european-union-copyright) | 4,372 | Hazard classes and label elements |
| `faa-service-difficulty-reports` | US Federal Aviation Administration | https://sdrs.faa.gov/ | [US government work](https://sdrs.faa.gov/FAQ.aspx) | 51,012 | JASC system code; later reports of the same aircraft |
| `fed-industrial-production` | Federal Reserve Board | https://www.federalreserve.gov/releases/g17/ | [US government work](https://www.federalreserve.gov/disclaimer.htm) | 760 | Index of the next month; output, capacity, use |
| `uci-secom` | UCI Machine Learning Repository | https://archive.ics.uci.edu/dataset/179/secom | [CC BY 4.0](https://archive.ics.uci.edu/dataset/179/secom) | 428 | Readings only; the rules give the label |
| `uk-opss-product-safety` | UK Office for Product Safety and Standards | https://www.gov.uk/product-safety-alerts-reports-recalls | [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/) | 3,938 | Product risk level |

Notes on the sources:

- **Safety Gate.** We take the weekly reports in XML that the Commission publishes for reuse. A first version used a copy on public.opendatasoft.com. That copy also held the fields "found in other countries" and "product segment". Its robots.txt closes `/api/` to automated clients, which we noticed late, so we deleted the copy and the two families that needed those fields.
- **Code of Federal Regulations.** For the same reason we moved from the interface of ecfr.gov to the yearly edition on govinfo.gov. All 317 table values that we use were equal in both.
- **FAA reports.** We ask the public query page day by day and keep to a fixed random 40% of the aircraft, to spare the server. Registration numbers are not stored. Serial numbers are stored as a hash. Reports that seem to name a mechanic, an inspector or another person, or that give a worker's number, a stamp, a telephone number or an email address, are left out of the items: 470 of 51,012, false alarms included.
- **Licences.** Works of US agencies are taken as US government work. www.cpsc.gov is closed to us, so we did not read a terms page of the CPSC. The Census page that we cite does not name a licence. We did not reach the legal notice of EUR-Lex and rely on the notice of the Publications Office.
- **robots.txt.** We looked at the file of every host that we use. saferproducts.gov, sdrs.faa.gov, archive.ics.uci.edu and federalreserve.gov have none (404).
- **Barcodes.** Barcodes with an error made by code belong to the retail sector. Here only errors that stand in published registers are used.
- **Names.** The CPSC contact lines are not stored. Sentences with number patterns that look like social security numbers (they are style numbers) are left out.

## Rejected

| Source | Why |
|---|---|
| Safety Gate copy, Opendatasoft | robots.txt closes the interface; see above |
| CPSC injury data (NEISS), violations, recall pages | www.cpsc.gov answers 403 |
| Australian recalls, productsafety.gov.au | 403 |
| Health Canada recalls | Only 365 links to US recalls could be followed, too few for a match family |
| Defence supply codes, dla.mil | 403 |
| Tariff rulings, usitc.gov | 403; left to transport and trade |
| EU chemicals agency, echa.europa.eu | 403; Annex VI of the regulation is used in its place |
| British list for chemicals, hse.gov.uk | robots.txt closes the spreadsheets |
| Aircraft register and type data, av-info.faa.gov | 503 |
| Steel plate faults, UCI | The page does not say who set the labels, and the measurements are not explained |
| Pass or fail in SECOM, UCI | Only 104 failures and 590 unnamed sensors. Only the readings are used |
| AI4I 2020 and NASA turbofan data | Simulated, by our own knowledge; not checked on the page |
| Later expansions of CPSC recalls | Only 184 titles |

# 4. Reading log

The items were read by an AI system (Claude), not by a person with training in the field. For each family it read test items without the answer, wrote down its own answer, and then compared. A disagreement is not always an error of the label.

| Family | Read | Disagreements | What was found and changed |
|---|---:|---:|---|
| `unsafe_product_risk` | 34 | 1 or 2 | Lead in the solder of electrical goods is filed as a risk to the environment, not as chemical. The option now says so. |
| `unsafe_product_category` | 36 | 4 | The second set of 24 held only small categories. Three of the four disagreements lay in stationery, communication equipment and boats, which held 20 to 30 mixed entries each; these options were removed. "Lighting chain" stands under two categories (286 and 51 alerts in a part of the data). A product name is now used only if four in five of its alerts share a category, and only with that category. |
| `product_recalled_from_buyers` | 24 | 7 of the first 12, 2 of the second 12 | The outcome follows the habits of the reporting country, which the first version did not show. The item now says how many of that country's last 20 alerts listed a recall. The second dozen was read after that. |
| `brand_reported_again` | 12 | 2 | A forecast. None. |
| `uk_product_risk_level` | 24 | 10 | The text named the level ("serious chemical risk") in some reports; the filter was widened, and lines about updates were cut. The second dozen was read after that fix, with the same share of disagreements: 5 of 12. The level is the judgement of the office. |
| `recall_refund_or_fix` | 24 | 2 | It began with three answers (refund, repair, replace). The publisher's "replace" is often a new part, so the last two could not be told apart, and they became one answer. The second dozen was read after that. |
| `recall_unit_check` | 12 | 0 | Some purchase dates lay in the future; they are now capped. |
| `real_barcode_error` | 1 worked by hand | 0 | The wrong barcode was one that a spreadsheet had rounded (193015000000). |
| `fridge_energy_limit_check` | 19 | 0 | A cheap method reached 82%, as the wrong limit stood out from the measured energy use. The measured use was cut, and the wrong limit is now the published limit of another product of the same class. The last 10 were read after that. |
| `hazard_label_check` | 19 | 0 | Two statements that share one class (H335 and H336) are no longer swapped. The last 10 were read after that. |
| `mixture_skin_hazard` | 12 | 0 | Sums are computed in whole tenths of a percent. |
| `control_chart_signal` | 12 | 0 | A second computation showed 82 items whose answer depends on how the first readings of a chart are counted. They are now left out. |
| `engine_audit_decision` | 12 | 0 | None. |
| `industry_of_product` | 22 | 1 | "Whiting manufacturing" was misread; the index files this white filler under pigments, so under chemicals. |
| `industry_code_match` | 12 | 0 | None. |
| `factory_output_next_month` | 11 | 5 | A forecast. None. |
| `capacity_use_check` | 12 | 0 | None. |
| `aircraft_defect_system` | 56 | 6 | The first 30 were read on parts of the data (2025), the last 26 on the full data. Masking of manual references also hit dates; fixed. Two of the later disagreements were oil faults: the code table has two places for engine oil, code 7261 in the engine chapter and chapter 79. The few reports under 79 are now left out, and the last 12 were read after that (1 disagreement). |
| `aircraft_defect_comes_back` | 62 | 19 | A forecast. The first 40 were read on parts of the data (15 disagreements), the last 22 on the full data (4). The first version gave little to go on. The item now says how often the same code came back on other aircraft, counted from cases settled by that day. In a part of the data 6% came back where that share was lowest and 28% where it was highest. |

**Second computation.** Separate code read only the text of every item, train and test, and worked out the answer again for `real_barcode_error`, `fridge_energy_limit_check`, `capacity_use_check`, `engine_audit_decision`, `mixture_skin_hazard`, `control_chart_signal` and `recall_unit_check`. After the change to the control charts all answers agree. The same system wrote both programs, so a shared misreading of a rule would not show.

Families that were built, read and dropped:

- `eu_product_law_breached` (which EU law does the alert name?): 0 of 10 disagreements, but counting words already reaches 97.7%. Too easy.
- `substance_later_reclassified` (did the EU later tighten the class of this substance?): 4 of 12 disagreements, all on petroleum entries. 239 of the 449 changes were one legal act on such entries. Without them only 210 changes were left.
- `alert_found_in_other_countries` and `unsafe_product_segment`: sound when read (6 or 7 of 12, a forecast; 3 of 12), but dropped with their source; see section 3.
- A family on the condition of an aircraft part (cracked, worn, leaking): never built, because the report names the condition in about 95% of cases.

## Reasons for every LOOK of the gate

| Family | LOOK | Reason to keep it |
|---|---|---|
| `unsafe_product_risk` | A trained word count gets 96% | The defect text often names the substance or the fault. It is a real and frequent decision, and a case where a fast model should be enough. Its use is to find the threshold, not to rank strong models. |
| `unsafe_product_category` | A trained word count gets 95% | The same: filing by product name is easy for most items. The rare categories carry the difficulty. |
| `uk_product_risk_level` | 3,291 items | The reports start in March 2022, and there are 3,938. All that name a level and a hazard are used. It is the sector's only family with ordered levels. |
| `recall_refund_or_fix` | 4,576 items | The remedy field is filled from October 2009 on. Recalls that offered several remedies are left out. |
| `hazard_label_check` | 3,536 items | One entry gives one item, so that a substance does not appear with two labels. Annex VI has 4,372 entries. |
| `capacity_use_check` | 4,760 items | Only months whose three figures agree are used, from a limited number of industries. |
| `industry_of_product`, `industry_code_match` | No item has a date | The index is one list of 2022. |
| `aircraft_defect_comes_back` | 3,495 items | All 1,398 cases that came back are used, with one and a half times as many that did not. A case needs 180 days of history before it and at least 60 days of data after it, and the sample is 40% of the aircraft. |
| 9 families with product texts | 363 items may name a person | Every distinct hit was read. They are brands, shops, places, toys, model names, and artists or athletes whose name is on the product. |
| `aircraft_defect_system`, `aircraft_defect_comes_back` | 21 items may name a person | None does: "MIA DUE TO" (an airport), "EDDY CURRENT" (a test), "MEL" with a chapter, "MEG OHMS". |

# 5. Limits

- **Balanced answers.** Classes are cut to similar sizes. Real rates differ: most Safety Gate alerts concern chemicals, and most aircraft defects do not come back within 60 days. Set a threshold on your own data. `natural_labels` in `manufacturing.build_stats.json` holds the shares before the cut.
- **The label is what the authority wrote.** Risk types, risk levels, measures and categories are decisions of an office. Two offices can differ. `uk_product_risk_level` shows it: a careful reader disagrees with the office in about four of ten cases.
- **Practice differs by country.** In `product_recalled_from_buyers` much depends on the habits of the reporting country, which is shown.
- **One defect, several hazards.** Alerts with more than one risk type are left out of `unsafe_product_risk`, so real alerts are harder than the items.
- **Brand names.** `brand_reported_again` compares names without case and punctuation. Two firms with one name count as one brand, and spelling variants as two.
- **Code and drawn values.** In `mixture_skin_hazard` and `engine_audit_decision` the rules, classes and tables are published, but the percentages and test results are drawn by code. In `control_chart_signal` the readings are real.
- **One rule out of many.** `mixture_skin_hazard` covers skin effects by the sum of the ingredients only. It leaves out tests, pH and special concentration limits. Do not use it to classify a product.
- **Revised figures.** `factory_output_next_month` uses the Federal Reserve's figures as revised in December 2026, not those that a planner knew at the time.
- **A share of the aircraft.** The FAA families see 40% of the aircraft and only what operators reported. "No other report" does not prove that the repair held. About 6% of the items of `aircraft_defect_system` still hold a number of the operator's own order that contains the chapter.
- **Memory.** Many recalls, alerts and brands are public and can be in a model's training data. Dates are given where the source has them, so that newer items can be scored apart. The industry index, the label checks and the computed families have no useful date.
- **Language.** All text is English. Safety Gate texts are partly translations by the Commission.
- **No expert has checked any item.**
