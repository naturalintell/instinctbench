# Retail, wholesale and e-commerce: research, sources and reading log

Sector `retail-wholesale`, NAICS 42 (wholesale trade) and 44-45 (retail trade). Code: `instinctbench/sectors/retail_wholesale.py`. Written in December 2026 by an AI system, which also did the reading in section 4. No retailer, buyer or label specialist has reviewed the items.

## 1. Existing benchmarks

"Read" means that I read extracts of the paper, page or repository itself. "Search result" means that I saw only what a search engine or this project's earlier notes said. "Not found" means that what I read did not say.

| Benchmark | What it asks | Size | Who made the labels | Licence | Weakness for our purpose | Seen as |
|---|---|---|---|---|---|---|
| [Shopping Queries (ESCI)](https://github.com/amazon-science/esci-data), Amazon | Does a product fit a search: exact, substitute, complement, irrelevant | About 2.6 million judgements, 130,000 queries | People, by hand | Apache 2.0 (repository) | A judgement, with no record behind it | Search result; licence read |
| [WANDS](https://github.com/wayfair/WANDS), Wayfair | Does a product fit a search: exact, partial, irrelevant | 233,448 judgements, 480 queries | Three annotators for each pair | MIT (repository) | The same | Search result; licence read |
| [WDC Products](https://webdatacommons.org/largescaleproductcorpus/wdc-products/), Mannheim | Are two web offers the same product | 11,715 offers, 2,162 products | Barcodes and part numbers that shops put on their pages; two annotators found about 4% wrong in a sample | Not found for the data; the paper is CC BY-NC-ND 4.0 | Text scraped from shops, no licence from them | Read |
| [Shopping MMLU](https://arxiv.org/html/2410.20745v2), Amazon and others | 57 tasks on concepts, reasoning, behaviour and languages | 20,799 questions | Shopper behaviour and human labels; Claude 2 wrote the data of some tasks | Apache 2.0 (repository and appendix) | Mixed origins inside one score; some data written by a model | Read |
| [EcomEval](https://arxiv.org/abs/2510.20632) | 37 kinds of task taken from the logs of one company | Not noted | Answers made with models and then checked | Not found | Labels touched by a model | Read in part |
| [EComStage](https://arxiv.org/html/2601.02752v1) | Seven customer-service tasks | 4,804 | Annotators; a language model filtered and translated | Not found | One company's chats; model filter | Read |
| [OxyEcomBench](https://arxiv.org/html/2605.13173v1), JD.com | 29 tasks for platform, merchant and customer, many with pictures | About 6,300 | "Authentic human feedback" and "model generations", checked by models and experts | Not found | Labels touched by a model; 100 to 600 items a task | Read |
| [ShoppingComp](https://arxiv.org/html/2511.22978v2) | Find products on the open web, write a report, notice a hazard | Not noted | Experts and language models write the rubrics; people check | Not found | Open web, graded by rubric | Read |
| [RetailBench](https://arxiv.org/abs/2606.15862v1) | Run one simulated supermarket for a long time: prices, orders, range | 96 products | The simulator's cash and stock | Not found | A simulator, no real outcomes | Read in part |
| [τ-bench, retail](https://arxiv.org/pdf/2406.12045), Sierra | An agent handles returns, exchanges and cancellations | 115 tasks, 500 users, 1,000 orders | End state of a database made with GPT-4 and by hand | MIT (repository) | Small; invented shop | Read |
| [FreshRetailNet-50K](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K), Dingdong | Forecast sales when stock-outs hide demand | 50,000 shop-product series | The retailer's own stock records | CC BY 4.0 | A forecasting set, not decisions; **used here as a source** | Read |
| M5 (Walmart), Favorita, Dominick's | Sales forecasts | Not noted | Sales records | Not established: a mirror says CC BY 4.0 for M5, the original terms were not read | Not used | Search result |
| Amazon-M2, KDD Cup 2024 | Next product in a session; Shopping MMLU as a contest | Not noted | Shopper behaviour | Not checked | Recommendation, not a decision with one right answer | Search result |

**What is missing.** The large sets measure whether people think that a product fits a search. The newer suites cover customer service, with answers written or checked by models. We found no open set in which the answer to a shop's own routine decisions comes from a register, a ledger, a price collector or arithmetic: is this barcode valid, may this "was" price be shown, does the delivery match the order, will the shelf be empty tomorrow. That is what this sector adds.

## 2. Real decisions, and the family that stands for each

<!-- families -->
| Decision | Who takes it | Family | Items (test) | Where the answer comes from | Cheap method / commonest answer |
|---|---|---|---|---|---|
| Answer a customer's question from the listing, or say that it is not stated | Shop assistant, chat desk | `listing_answers_question` | 20,916 (1,913) | Error put in by code | 0.52 / 0.52 |
| Put a new grocery line on the right shelf | Category manager, product data clerk | `grocery_shelf_category` | 24,000 (2,270) | Publisher's field | 0.86 / 0.09 |
| Merge or keep apart two supplier records of a product | Product data clerk | `same_product_listing` | 24,000 (2,728) | Publisher's field | 0.62 / 0.58 |
| Choose the shelf of a new product | Product data clerk | `electronics_shelf` | 24,000 (2,207) | Publisher's field | 0.43 / 0.18 |
| Reject a mistyped barcode before it enters the product file | Product data clerk, goods-in desk | `retail_barcode_check_digit` | 12,000 (1,160) | Error put in by code | 0.52 / 0.52 |
| Reject a mistyped barcode before it enters the product file | Product data clerk (errors that were really published) | `real_retail_barcode_check_digit` | 1,582 (169) | Arithmetic (real errors, test only) | 0.50 / 0.50 |
| Check the net quantity on a label before it goes to print | Label checker (errors that were really published) | `real_net_contents_mismatch` | 2,428 (228) | Arithmetic (real errors, test only) | 0.50 / 0.50 |
| Check the allergen statement of a food label against its ingredients | Label checker, own-brand technologist | `allergen_statement_names` | 5,882 (470) | Publisher's field | 0.59 / 0.52 |
| Choose where to buy a given quantity when shops run multi-buy offers | Buyer, price comparison desk | `cheapest_shop_for_quantity` | 8,139 (913) | Arithmetic | 0.33 / 0.33 |
| Clear a price reduction claim before it is advertised | Pricing or legal desk | `was_price_allowed` | 4,540 (477) | Arithmetic | 0.56 / 0.51 |
| Buy now or wait: judge how long a competitor's promotion will run | Pricing analyst | `sale_still_on_next_month` | 14,496 (1,924) | Later record | 0.55 / 0.52 |
| Pick the order lines to check before they leave the warehouse | Order desk of a wholesaler | `order_line_later_credited` | 14,000 (1,550) | Later record | 0.70 / 0.51 |
| Book in a delivery, or stop it at the goods-in desk | Goods-in desk | `delivery_matches_order` | 9,931 (1,036) | Error put in by code | 0.49 / 0.49 |
| Accept, cut or refuse a return | Returns desk | `return_request_decision` | 9,880 (1,092) | Arithmetic | 0.29 / 0.29 |
| Order more of a fresh product for tomorrow, or not | Shop manager, replenishment planner | `fresh_item_runs_out_tomorrow` | 20,000 (2,578) | Later record | 0.59 / 0.51 |
| Send the tanker earlier to a station that is likely to run dry | Fuel supply planner | `fuel_runs_out_next_week` | 20,000 (2,177) | Later record | 0.73 / 0.53 |
| Tell customers when a sold-out product will be back | Shop manager, customer desk | `fuel_stock_out_length` | 20,000 (2,119) | Later record | 0.38 / 0.29 |
| Judge how long a small shop is likely to last before giving it credit | Credit desk of a wholesaler | `retailer_gone_in_three_years` | 20,000 (1,991) | Later record | 0.67 / 0.52 |

18 families, 255,794 items. "Cheap method" is the best of a word model, a number model, word overlap and the commonest answer, on test items.
<!-- /families -->

### Important decisions that are not covered

| Decision | Why not |
|---|---|
| Does this product answer the customer's search | The only labels are people's judgements (ESCI, WANDS). The rules of this benchmark ask for a record |
| Which substitute to send when a product is missing | The same; no open record of accepted substitutes was found |
| How many to order, how deep to cut a price | An amount, not a choice, and no record says what the best amount was |
| Is this review fake or abusive; is this order a fraud | No open record with a confirmed outcome was found. We did not use shop reviews |
| Is this product banned, restricted by age, or missing a safety document | Needs the rules of a marketplace, and no open decisions were found. The EU's register of moderation decisions (DSA transparency database) opens, but it names the rule and not the listing |
| Is this product under recall | Taken by the manufacturing and food sectors |
| Which tariff code; which expense account | Taken by the transport and accounting sectors |
| Shelf space, shop layout, staff rotas, theft | No open records were found |

## 3. Sources

I read the licence page and robots.txt of each source that is used. `robots.txt` was absent (404) at ONS, data.gov.hk, donnees.roulez-eco.fr, UCI, storage.data.gov.my, the ABO bucket and raw.githubusercontent.com, and allowed the addresses used at the others.

### Used

<!-- sources -->
| Source | Publisher | Licence | Rows kept | Field that gives the label |
|---|---|---|---|---|
| [amazon-berkeley-objects](https://amazon-berkeley-objects.s3.amazonaws.com/index.html) | Amazon (Amazon Berkeley Objects) | [CC BY 4.0](https://amazon-berkeley-objects.s3.amazonaws.com/index.html) | 61,176 | colour, material, weight and sizes |
| [bestbuy-open-data-set](https://github.com/BestBuyAPIs/open-data-set) | Best Buy (developer open data set) | [CC0 1.0](https://github.com/BestBuyAPIs/open-data-set/blob/master/LICENSE) | 51,646 | `category` path; `upc` |
| [usda-branded-foods](https://fdc.nal.usda.gov/download-datasets/) | US Department of Agriculture, FoodData Central (data supplied by the brand owners) | [CC0 1.0](https://fdc.nal.usda.gov/api-guide/) | 465,522 | `gtin_upc`, `branded_food_category`, `package_weight`, `ingredients` |
| [hk-online-price-watch](https://data.gov.hk/en-data/dataset/cc-pricewatch-pricewatch) | Consumer Council, Hong Kong | [Free reuse with attribution, commercial use included (DATA.GOV.HK terms)](https://data.gov.hk/en/terms-and-conditions) | 159,249 | price and offer of each shop |
| [malaysia-pricecatcher](https://data.gov.my/data-catalogue/pricecatcher) | Ministry of Domestic Trade and Cost of Living and Department of Statistics, Malaysia | [CC BY 4.0](https://data.gov.my/data-catalogue/pricecatcher) | 3,476,138 | price by shop, item and day |
| [ons-price-quotes](https://www.ons.gov.uk/economy/inflationandpriceindices/datasets/consumerpriceindicescpiandretailpricesindexrpiitemindicesandpricequotes) | UK Office for National Statistics | [Open Government Licence v3.0](https://www.ons.gov.uk/help/termsandconditions) | 1,089,222 | `INDICATOR_BOX` flags and price of the next month |
| [french-fuel-prices](https://www.prix-carburants.gouv.fr/rubrique/opendata/) | French Ministry for the Economy (prix-carburants.gouv.fr) | [Licence Ouverte / Open Licence 2.0](https://www.prix-carburants.gouv.fr/rubrique/opendata/) | 70,852 | `rupture` start and end |
| [dingdong-fresh-stock](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K) | Dingdong (FreshRetailNet-50K) | [CC BY 4.0](https://huggingface.co/datasets/Dingdong-Inc/FreshRetailNet-50K) | 867,665 | `stock_hour6_22_cnt` of the next day |
| [uci-online-retail](https://archive.ics.uci.edu/dataset/502/online+retail+ii) | UCI Machine Learning Repository (Online Retail II, donated by Daqing Chen) | [CC BY 4.0](https://archive.ics.uci.edu/dataset/502/online+retail+ii) | 1,044,848 | credit notes; order lines |
| [fns-snap-retailers](https://www.fns.usda.gov/snap/retailer/historical-data) | US Department of Agriculture, Food and Nutrition Service | [US government work, public domain (17 U.S.C. 105)](https://www.usa.gov/government-copyright) | 703,441 | end date |

Together 122 MB of rows, fetched on 30 December 2026. Addresses and hashes are in `retail_wholesale.lock.json`.
<!-- /sources -->

Notes on three of them:

- **SNAP retailers.** The page of the Food and Nutrition Service states no licence. The file is cited as a work of the US government (17 U.S.C. 105). The [USAGov page](https://www.usa.gov/government-copyright) that we cite says that not everything on a federal site is such a work and advises to ask the agency. We did not ask.
- **French fuel prices.** `www.prix-carburants.gouv.fr` closes `/opendata/` to robots. Its own open data page names `donnees.roulez-eco.fr` as the place to download, and that is the address used.
- **USDA branded foods.** The records come from the brand owners and a label data company. USDA publishes them and does not check each one.

### Rejected or not used

| Source | Reason |
|---|---|
| Iowa liquor sales (data.iowa.gov); NSW FuelCheck (data.nsw.gov.au) | robots.txt carries `Content-Signal: ai-train=no`. This benchmark publishes a train split |
| Shopify product taxonomy | MIT, but we could not establish that its category mappings were made without a model |
| Shopify product catalogue (Hugging Face) | The origin of the labels is not stated |
| ESCI, WANDS | Labels are judgements |
| WDC Products | Scraped shop pages; licence of the data not found |
| Open Food Facts, Open Products Facts | ODbL and filled in by volunteers. USDA's file covers the same questions |
| New York City consumer department: inspections and complaints | Open by city law and good, but most cases are tow trucks, home contractors, garages and debt collectors, and the inspection is a decision of the city. The two families made from them were dropped |
| Montgomery County liquor inventory | Public domain and good, but the family made from it was small (3,747 items) and was dropped |
| Sales forecasting sets on Kaggle | Contest terms; not read |
| Argentina SEPA prices; DLA FLIS | Answered 403 |
| TTB label approvals; Brazil's consumidor.gov.br | Certificate error; host not found. Not pursued |
| EPREL, Discogs, Italian fuel prices, Seattle, Connecticut and Oregon data, UCI Online Shoppers, NYC weights and measures | Opened, not needed |
| Texas label approvals, Missouri product list, WA FuelWatch | No licence stated on the pages we read |

## 4. Reading log

The reader was the AI system that built the sector. For each family it wrote down answers to ten test items and only then compared them with the key. This finds unfair rules and broken items. It is not a measure of how well people do, and ten items cannot show a fault that is rare.

| Family | Agreed with the key | What the misses were |
|---|---|---|
| `listing_answers_question` | 20 of 20, and 12 of 12 after the rule changed | Two of the twenty were unfair although the reader agreed with the key; see below |
| `same_product_listing` | 20 of 20 | |
| `electronics_shelf`, `grocery_shelf_category` | 10 of 10 each | |
| `retail_barcode_check_digit`, `real_retail_barcode_check_digit`, `real_net_contents_mismatch` | 10 of 10 each | |
| `cheapest_shop_for_quantity` | 10 of 10, twice (before and after the rule changed) | |
| `was_price_allowed`, `return_request_decision`, `delivery_matches_order` | 10 of 10 each | |
| `allergen_statement_names` | 10, 10 and 9 of 10 (three versions), then 10 of 10 in the final one | A coconut oil item: some makers count coconut as a tree nut. The rule was changed and the family built again |
| `order_line_later_credited` | 8 of 10 | Forecast |
| `fuel_runs_out_next_week` | 8 of 10 | Forecast. Read before the rule for open stock-outs changed; the first ten items stayed the same |
| `fresh_item_runs_out_tomorrow` | 7 of 10 | Forecast |
| `retailer_gone_in_three_years` | 7 of 10 | Forecast |
| `fuel_stock_out_length` | 5 of 10, four classes | Forecast; three of the five misses were one class away, two were two classes away |
| `sale_still_on_next_month` | 5 of 10 | Forecast. The signal is weak: a small model with hand-made features reaches 0.63 where the commonest answer gets 0.51 |

The dropped families were read too: `listing_product_type`, `net_contents_agree` and `cheapest_per_unit` 10 of 10, `retailer_store_type` 13 of 20, `drinks_shelf_category` 9, `customer_orders_again` 7, `complaint_settled_by_mediation` 6, `shop_visit_finds_violation` and `back_in_stock_next_month` 5.

### Keys computed a second time

For the seven families with a computed key, a second script read only the text of the prompt and worked out the answer again. It was written apart from the code that makes the items, by the same AI system. It agreed on every item: `cheapest_shop_for_quantity` 8,139, `was_price_allowed` 4,540, `return_request_decision` 9,880, `delivery_matches_order` 9,931, `retail_barcode_check_digit` 12,000, `real_retail_barcode_check_digit` 1,582 and `real_net_contents_mismatch` 2,428. This shows that the arithmetic and the wording match. It says nothing about the publishers' data.

### What the gate and the reading changed

- `net_contents_agree` (printed ounces against grams, with errors put in by code) **leaked**: a cheap method got 93% where the commonest answer gets 50%, because true pairs such as 12 oz / 340 g repeat. Dropped. The version with mismatches that were really published stays.
- `allergen_statement_names`: all ten items of the first reading came from one company. Grouping by brand was not enough, because Campbell's then held 69% of them. Now at most 40 products of one brand are used. A doubled "Ingredients:" was also removed.
- `fuel_runs_out_next_week`: a stock-out that had begun but had no end yet was counted as "no stock-out". It now counts, and stations that are out of fuel at the moment of the question are left out even when the end is not recorded.
- `cheapest_shop_for_quantity` had two shortcuts that the gate does not see. One chain was the cheapest in 61% of the items, so its name was a good guess; and two chains often had the same price, so neither could be right. The shops are now numbers, offers have one wording, and shops with equal prices are merged. On the test items the lowest single price is now right in 24%, and the best price per pack inside an offer in 77%. The second is a fair first guess, not a leak, but a score should be read against it.
- `fresh_item_runs_out_tomorrow` was added late, when the search for benchmarks turned up a set that a retailer publishes under CC BY 4.0. The project's sector map had noted "no open record found" for this decision.
- `listing_answers_question`: in a second reading, a mirror was 20.25 inches wide in the text and 5.5 inches in the width field, and a pillow had its two sides the other way round. Sizes and weights are now asked about only where the text gives none. The odd question "What is its longest side, front to back?" became "What is its length?".
- `retailer_store_type` (the type of a shop from its trading name) was dropped after the second reading: 9 of 10 the first time, 4 of 10 the second. "Super V Trading Inc" is a meat shop and "Chicago Produce" a superstore, so the name often cannot settle it.
- `complaint_settled_by_mediation` and `shop_visit_finds_violation` were dropped: few of the cases concern shops.
- `listing_product_type` was too easy (a cheap method got 90%); `drinks_shelf_category` was small, and the reader could not tell the country of one wine from its name; `cheapest_per_unit` was one division repeated over a few shops; `customer_orders_again` was a fifth family on one ledger; `back_in_stock_next_month` mixed "still out of stock", "dropped" and "replaced" in one answer. All five were dropped.
- Two sectors had chosen the name `barcode_check_digit`. The families here are now called `retail_barcode_check_digit` and `real_retail_barcode_check_digit`. Manufacturing asks the same question about other registers.

### The gate

`python -m instinctbench.check retail-wholesale` on 30 December 2026, with the second build: 0 of 18 families fail. It leaves three remarks. `listing_answers_question` has no dates (see section 5). `was_price_allowed` has 4,540 items, fewer than the gate likes. In `cheapest_shop_for_quantity` "the right option is the longest in 100% of items", because all options have the same length ("Shop 1", "Shop 2").

**Added on December 30, 2026, after the models had answered.** `listing_answers_question`: in about 50 items the reply was marked "not stated" although the title gave the weight without a space ("100g"). The pattern now finds it. `real_net_contents_mismatch`: 58 items were left out because a dot marked the thousands ("1.644 g") and the figures agree when it is read that way, or because they were paired with such an item.

## 5. Limits

- **Old data in the orders families.** The wholesaler's ledger is from 2009 to 2011, of one British company that sells gifts. The invoices are real. The delivery notes, the returns policy and the requests are written by code.
- **Forecasts have a ceiling.** Nobody can know most of these outcomes for sure. A good result is a probability that is right on average.
- **Published does not mean correct.** Categories, allergen statements, pack sizes and barcodes are what brand owners put into the file. In the two `real_` families it is not known whether the label or the record is wrong.
- **The allergen family asks what the maker wrote**, not what is safe. It must not be used to clear a food for an allergic person.
- **The "was" price rule is the European one**, applied to Malaysian prices as an exercise. National rules have exceptions, for example for goods that perish or price cuts in steps.
- **Prices in Hong Kong dollars and Malaysian ringgit**. Another country's shops may look different.
- **No real dates for the listings.** The Amazon listings have none. The Best Buy items carry the month of the whole file, May 2016. A model may have seen both in training.
- **Class shares are balanced.** Really, 0.17% of the barcodes are wrong, 0.4% of the packs disagree and 2.4% of the order lines are credited. A threshold taken from these items must be checked at the real share.
- **The fresh-food stock records are from 2024**, of one Chinese chain, with coded shops and products and scaled sales.
- **Shop names** in `retailer_gone_in_three_years` are trading names, and some contain a personal name. No addresses are shown.
