# Agriculture, food and restaurants: research and reading log

Sector `agriculture-food`, NAICS 11, 311 and 72. Written by an AI system (Claude) on 30 December 2026. Pages marked "read" were opened; the benchmarks in the next section were seen only as search results.

## What already exists

None of these papers was read in full. The numbers come from search extracts.

| Benchmark | What it holds | Why it leaves room |
|---|---|---|
| FoodGuardBench, arXiv 2604.01444 | 3,339 safety queries about food | Questions to a chat model, not decisions on records |
| Food recall incidents (Randl and others), arXiv 2403.11904, and SemEval-2025 Task 9, arXiv 2503.19800 | More than 6,000 recall notices, labelled by people | Hazard and product category; no severity, no lot check |
| Food-safety regulation provisions, arXiv 2501.14683 | Classes of legal provisions | Rules, not cases |
| AgriEval, arXiv 2507.21773 | 14,697 multiple-choice and 2,167 open exam questions | Knowledge tests |
| AgriBench, AgMMU, AgriMM, AgroBench | Plant and pest pictures with questions | Images |

We found no benchmark of recorded decisions on kitchen inspections, pesticide registrations, residue results or grain certificates. A search can miss one.

## Decisions covered

| Area | Family | Decision | Origin |
|---|---|---|---|
| Food recalls | `food_recall_severity` | Rank an incoming recall by urgency | later record |
| | `recalled_lot_match` | Check stock against a recall notice | injected error |
| | `recall_reached_state` | Tell a chain whether a recall touches its states | arithmetic (a lookup by code) |
| | `france_recall_category` | File a French notice by product | publisher field |
| | `food_product_industry_code` | Code a product by its name, 33 fixed options | publisher field |
| Kitchens | `kitchen_inspection_item` | Code an inspector's note, 41 fixed options | publisher field |
| | `kitchen_score_check` | Check the sum on an inspection sheet | injected error |
| | `kitchen_closed_by_inspector` | Which findings mean an immediate closure | publisher field |
| | `kitchen_reinspection_grade` | Forecast the grade at the re-inspection | later record |
| | `kitchen_next_inspection` | Choose which kitchens to inspect first | later record |
| Pesticides | `pesticide_signal_word`, `pesticide_restricted_use`, `pesticide_product_type` | Storage, sale and filing of a product | publisher field |
| | `residue_presumptive_violation` | Pick out laboratory results to report | publisher field |
| | `organic_residue_limit` | Hold or release an organic lot | arithmetic |
| Grain and livestock | `grain_lot_grade` | Grade a lot from its factors | arithmetic |
| | `grain_contract_spec` | Accept, reject or query a shipment; one answer is "The record does not say" | injected error |
| | `cattle_average_price_check` | Check a weighted average in a market report | injected error |

## Sources used

| Source | Licence | How we know |
|---|---|---|
| openFDA food enforcement and food event files | CC0 | Read https://open.fda.gov/license/ |
| RappelConso, French Ministry of Economy | Licence Ouverte 2.0 | Site notice: all content is under this licence unless stated otherwise |
| Fulton County, Georgia, inspection comments | CC BY 4.0 | Licence field of the data set |
| King County, Washington, food inspections | Public domain | Licence field of the data set |
| New York City restaurant inspections | No licence requirement or restriction | NYC Administrative Code 23-502(d), read on a mirror of the code; the official code site refused us, and the wording may have been amended since |
| EPA pesticide product files (PPIS) | US government work | Read https://edg.epa.gov/EPA_Data_License.html |
| USDA Pesticide Data Program, USDA export grain inspections, USDA cattle price reports | US government work, 17 U.S.C. 105 | No USDA policy page could be opened, so the statute is the only basis |

Grade limits were read in 7 CFR part 810 and the organic limit in 7 CFR 205.671, on eCFR.

Withheld when fetching: names, addresses and telephone numbers of inspected businesses, and everything about the consumer in food event reports. E-mail addresses printed on labels are replaced by "[email]".

## Sources rejected

| Source | Reason |
|---|---|
| USDA FSIS recalls; NASS, ERS, ESMIS, FoodData Central | The sites refused the client (403) |
| USDA RMA cause of loss | The file server did not answer |
| FDA import refusals; FDA inspection citations | robots.txt forbids the first; the second needs a key |
| Chicago food inspections | The terms let the city end anyone's use |
| Florida restaurant inspections | Bot check |
| UK food alerts | 1,397 alerts, below the minimum |
| Boulder County, Colorado | Points on the sheet are maxima and do not add up to the score |
| Canadian food recalls | Open licence, but see "Dropped" |

## Dropped families

| Family | Reason |
|---|---|
| `canada_food_recall_class` | In 6 of 10 items the reader disagreed with the published class. The notice does not say how much allergen or how many people, and that decides the class |
| `france_recall_risk` | A word count got 97%: the reason for the recall names the risk |
| `grain_limiting_factor` | A small tree model on the numbers got 99.9% |
| Mismatch between printed grade and factors | Fewer than 100 lots have a better grade than their averages allow, and sampling rules may explain them, so we could not call them errors |

## Changes made to pass the gate

The design of two families was changed after the gate found shortcuts.

- `kitchen_score_check`: at first code also changed the points of a line. Each violation has fixed points, so a changed line gave itself away. Leaving out a line, or moving a total by 2 or 3 points, also left traces. In the fourth version only a total changes, by 5 points, on sheets with at least four lines. The cheap baseline is 63.4% and the limit is 64.2%, so it passes narrowly. A model that sees only the two totals gets 59%, so a small shortcut may remain.
- `grain_contract_spec`: went through nine versions. Now every item lacks one line, each limit and each missing line come with each answer equally often, the lines are in mixed order, and the contract uses other words than the record. The last shortcut came from the short list of limits: a value above the highest limit could only be a "yes". A longer list closed it. The missing line is always damage, foreign material, or shrunken or broken kernels. Test weight, protein and moisture are never missing, because their size gives them away. The cheap baseline went from 80% to 40%; the commonest answer gets 34%. With only the contract or only the record it gets 35% and 37%.

## Reading log

This was the reading of an AI system, not of an expert. It answered ten test items of each family before it saw the labels. For `kitchen_score_check` and `recalled_lot_match`, one of the ten was cut off on screen in the final version and was not judged. The final version of `grain_contract_spec` was read. The labels of some repeated items were known from the first reading. For the three kitchen families that show long lists and for `grain_lot_grade`, long items were cut at 900 to 2,200 characters while reading. After the reading, the risk category in `kitchen_next_inspection` got a label and scores lost their ".00".

| Family | Disagreements in 10 | Why |
|---|---|---|
| `food_recall_severity` | 3 | Hard: undeclared milk and possible salmonella are Class I in some recalls and Class II in others |
| `recalled_lot_match` | 0 of 9 | Two items of the first version showed a product number and a best-by date as a "lot code"; the rule now takes only codes that follow the word "lot". A later reading found an order number, and that is excluded too |
| `recall_reached_state` | 0 | |
| `france_recall_category` | 2 | Flax seed is filed under cereals; "tartinables" does not say it is fish |
| `food_product_industry_code` | 2 | Sauces fit two FDA categories; one infant formula brand is filed under supplements |
| `kitchen_inspection_item` | 0 | A later scan for private names found about 25 notes that name a manager or another member of staff. Notes with a likely name are left out now, and the family was rebuilt |
| `kitchen_score_check` | 0 of 9 | |
| `kitchen_closed_by_inspector` | 0 | |
| `kitchen_reinspection_grade` | 3 | A forecast: the outcome is not in the text |
| `kitchen_next_inspection` | 1 | A forecast |
| `pesticide_signal_word` | 2 | Danger or warning for disinfectants depends on tests that are not shown |
| `pesticide_restricted_use` | 0 | |
| `pesticide_product_type` | 2 | Sodium chlorate is a herbicide and a defoliant; an allethrin coil is filed as a repellent. A later check of samples found a fish poison labelled "rodenticide": code had read the EPA's "poison, single dose" and "poison, multiple dose" as rat poison, for 217 of 405 such labels. Only products that the EPA itself types as rodenticide are kept now |
| `residue_presumptive_violation` | 0 | |
| `organic_residue_limit` | 0 | |
| `grain_lot_grade` | 0 | |
| `grain_contract_spec` | 0 | |
| `cattle_average_price_check` | 0 | |

## Reasons for the LOOK lines

- Fewer than 5,000 items: `recalled_lot_match`, `recall_reached_state`, `kitchen_score_check` and `pesticide_restricted_use` are limited by the records that can be read safely by code. All have more than 200 test items.
- One label is 75% of the items: closures, restricted products and residue violations are rare. The build keeps three "no" for each "yes".

## Limits

- Kitchen families come from three local governments in the United States. Their forms and rules differ from others.
- "Later record" for `food_recall_severity` means that the class was given after the recall began. The description itself may have been edited since.
- EPA files mix active and cancelled registrations. Only `pesticide_restricted_use` is limited to active ones. Some old products have a signal word from before today's rules.
- `organic_residue_limit` applies the 5 percent rule to ordinary market samples, most of them not sold as organic, and does not ask whether a substance is allowed in organic farming.
- `residue_presumptive_violation` needs knowledge of EPA tolerances, which change. The label follows the tolerance table of the sampling year.
- Pesticide residue items carry the year after sampling as their date, because the program publishes its data the following year.
- `grain_contract_spec` is mostly wheat, because corn and soybean records have too few factors. The contract limits are written by code, and some are looser than a real buyer would write.
- `kitchen_next_inspection` and `kitchen_reinspection_grade` show only what the inspections recorded, so no reader can be right every time.

**Names after a title, December 30, 2026.** The shared name check did not see a surname after a title ("Dr. Miller") or a name written surname first ("Smith, Mary J"). A second check, `private.titled`, now leaves such records out of the kinds where a name would stand beside a verdict, a complaint, an accident or a funding decision: `kitchen_inspection_item` (4, replaced by others). It works by pattern, so a rare form can still slip through.
