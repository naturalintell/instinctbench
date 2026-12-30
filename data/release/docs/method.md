# Method

[← Back to the dataset card](https://huggingface.co/datasets/naturalinc/instinctbench)

## Reasoning off and on

Claude Haiku 5.5 and GPT-6 Luna answered the same items with reasoning off and on, up to 150 items per family. The rules were fixed before the results were read; q is the false discovery rate over all families.

| Verdict | Rule |
|---|---|
| Reasoning pays | gap of 10 points or more, q below 0.05 |
| Reasoning hurts | gap of -10 points or less, q below 0.05 (no family) |
| Fast is enough | 90% or more with reasoning off |
| Hard for both | below 75% with reasoning on |
| No clear gap | everything else |

## Leaderboard

3,663 test items, up to 40 per family, chosen by hash. A failed call counts as wrong. The threshold behind "usable at 5% error" was chosen on these same items. Response times were measured from one machine and include the network. A model that states the same high probability for every answer has nothing usable.

The verdicts compare two chat models with reasoning off and on. They do not say that a System One model fails where reasoning pays: Jev 1.16 gets 90% or more right in many of those families.

GPT-6 Luna is listed three times. With reasoning on and off it is a chat model that writes its answer and a probability. "One step" is the same model name through OpenAI's Decisions API, which writes no text and returns a probability for every option. It refused 22 of the leaderboard items, and those count as wrong.

Prices are the ones charged on December 27, 2026, or on December 28 for one-step GPT-6 Luna. The Jev 1.16 price is an introductory $0.021 per million input tokens. It becomes $0.042 on January 1, 2027, which doubles its cost per 1,000 decisions.

## The `real_errors` set

The `real_errors` config holds published records that do not add up or that misstate a rule, and correct records paired with some of them. It is for evaluation only.

- Balance sheets that do not balance and nonprofit returns that do not add up, exactly as filed. Each is paired with a filing that does.
- Filings whose figures do not add up. The answer is the one term that a later filing of the same company reports with a different value, which makes the identity hold. Each item's evidence names that filing, its date, the tag and both values. It shows which term the company changed, not that the first value was a mistake. In 485 of the 4,525 the later filing changed many other figures too (`other_figures_changed` is `many`), so the company may have restated its accounts. More than half of them (2,425 of 4,525) are labelled as sign errors. Flipping one sign to make the sum work points to a single term, the labelled one, in 2,365 of those.
- Errors in the published Code of Federal Regulations, each paired with corrected text. Code found them by applying the Federal Register instruction.

**What "checked" means here.** The code checks cover every item. The regulation errors were also reviewed by AI systems, and the AI agent that built the set read a sample of them, seeing the answers. No panel of lawyers or accountants has read this set.

## Splits

A hash of the source document or entity decides the split. Some kinds split by issuer, position or fund, so items whose document is also in a later split are then removed from train and validation. No SEC filing, Federal Register document, Federal Reserve release, National Science Foundation award or numbered small business award sits in two splits, and neither does a text of more than 500 characters that is the same apart from its numbers and punctuation. Shorter texts are not checked this way. Different documents about the same company, fund or lender can. Version 0.1.0 did not do this: in five kinds most test items shared a filing with a training item. One test item whose answer was wrong is gone (`short_interest_percent_check-bc3baac5254c`). It was never scored. The other test items are the same in both versions, so scores of models that were not trained on this dataset do not change. Generated items from documents in the real-error set, from the later filings that settle its answers and from the regulation sections it cites are removed from train and validation. The build fails if a split key, one of these documents or a repeated text is in two splits, if the same content and options appear in train and test, or if a label is not among the options.

## Next to earlier benchmarks

| Benchmark | Released size | Covers |
|---|---|---|
| **InstinctBench** | 1,385,714 decisions | Finance and regulated work, 92 kinds |
| [Muhakeme](https://huggingface.co/datasets/Sengil/muhakeme-tr-banking-decisions) | 1,126,177 questions | Finance: Turkish banking, made for training; 3,642 are test questions |
| [Social Routing Bench](https://huggingface.co/datasets/sonrayll/social-routing-bench) | 949,206 evaluation instances | General: which subreddit a post belongs to |
| [OmniDecisionBench](https://arxiv.org/abs/2611.28924) | 192,975 records | General, with images |
| [EnvLoop Financial Decision Bench](https://huggingface.co/datasets/EnvLoop/financial-decision-bench) | 176,400 rows | Finance: 58,800 cases, each in three languages |
| [XDecideBench](https://arxiv.org/abs/2611.01370) | 153,875 questions | General, 122 languages |
| [System1-Arena](https://arxiv.org/abs/2610.21244) | 92,125 questions | General, 105 tasks; also 138 interactive environments and 30 models |
| [JevFinBench](https://arxiv.org/abs/2612.07148) | 47,264 test questions | Financial risk, 31 tasks |
| [MMDM](https://arxiv.org/abs/2611.14309) | 5,448 questions | General, 16 categories |
| [FinDecisionMark](https://h2o.ai/blog/2026/findecisionmark) | 2,605 private questions | Finance; scores 27 models |
| [TypedBench](https://arxiv.org/abs/2610.11392) | seven generators | General, templated tasks |

This counts released decisions, among the benchmarks for System One models that we could find on December 29, 2026. InstinctBench has 1,385,714, of which 1,090,251 are for training. The next largest, Muhakeme, has 1,126,177, of which 1,100,127 are for training. Counting test items alone, Social Routing Bench and OmniDecisionBench are larger than our 155,858. Bigger collections made only for training are left out.

System1-Arena asks a similar question across general tasks, and covers more models and interactive work. InstinctBench goes deep on one field at a time, starting with finance, and states the origin of every answer.

## Known limits

- Classes were balanced before items with shared documents were removed, so some training sets are uneven: `fund_holding_asset_class` keeps 47 training items labelled as loans. Error rates and thresholds measured here do not carry over to a stream where one answer is rare. Check a threshold on your own data.
- A publisher's label is what the publisher filed. It is sometimes wrong or debatable: recall severity, audit findings and accident classes include cases where a careful reader would disagree.
- Some families can be solved exactly by a few lines of code. They are here to measure whether a model can, not to suggest it should.
- In the injected-error families changed numbers are drawn from the passage or nearby values. In `claim_vs_prospectus` a trained word model reaches 60%, because round legal numbers are more often the true ones. In the six `claim_vs_*` families, answering yes only when the statement appears word for word in the passage is right 68% to 91% of the time.
- Filed figures are rounded. In the kinds that ask whether filed totals hold, a small gap counts as holding: up to $2 in most kinds, one part in ten million for large company figures, and $1,000 in `bank_balance_sheet_check`, whose figures are in thousands of dollars. Where a ratio falls exactly between two roundings, either is accepted as right.
- Some records tell the outcome. About half of the fatal cases in `mine_injury_severity` mention the death, and 13 recalls were classified on or before the day the recall started. Read "later record" there as the final record, not as a forecast.
- When a model named an answer but gave it a probability below chance, the scorer reads that as the probability of the other side. This moves the calibration error of a model by at most 0.002.
- The code that picks the wrong names in `entity_other_name_match` gave different picks on each run until version 0.2.0. The released items are from the first run, so a rebuild gives other items for that family.
- Public records may be in a model's training data. Company names are shown where the task needs them.
- About 40 items per family on the leaderboard gives an interval of roughly 15 points either way for one family. Use the wider test split to compare models on one family.
- Mostly US records, in English.
