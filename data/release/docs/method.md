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

3,663 test items, up to 40 per family, chosen by hash. A failed call counts as wrong. The threshold behind "safe to act on" was chosen on these same items. Response times were measured from one machine and include the network. A model that states the same high probability for every answer has nothing that is safe to act on.

## The real errors

The `real_errors` config holds errors people or companies made in published records. It is for evaluation only.

- Balance sheets that do not balance and nonprofit returns that do not add up, exactly as filed. Each is paired with a filing that does.
- Filings with one wrong term, located by a later filing of the same company that reports a different value which makes the identity hold.
- Errors in the published Code of Federal Regulations, each paired with corrected text. Code found them by applying the Federal Register instruction.

**What "checked" means here.** The code checks cover every item. The regulation errors were also reviewed by AI systems, with one sampled manual pass. No panel of lawyers or accountants has read this set.

## Splits

A hash of the source document or entity decides the split, so no document sits in two splits. Generated items from documents in the real-error set are removed from train and validation. The build fails if a document is in two splits, if the same content and options appear in train and test, or if a label is not among the options.

## Next to earlier benchmarks

| Benchmark | Size | Domain |
|---|---|---|
| [TypedBench](https://arxiv.org/abs/2610.11392) | seven generators | templated tasks |
| [MMDM](https://arxiv.org/abs/2611.14309) | 5,448 items | general |
| [XDecideBench](https://arxiv.org/abs/2611.01370) | 153,875 questions | general, 122 languages |
| [OmniDecisionBench](https://arxiv.org/abs/2611.28924) | 192,975 items | general, multimodal |
| [FinDecisionMark](https://h2o.ai/blog/2026/findecisionmark), and its harder version | 2,605 and 7,228 items | finance; scores 27 models |
| [JevFinBench](https://arxiv.org/abs/2612.07148) | 47,264 test items | financial risk, 31 tasks |
| [EnvLoop Financial Decision Bench](https://huggingface.co/datasets/EnvLoop/financial-decision-bench) | 176,400 rows | finance, the same questions in three languages |
| InstinctBench | 1.4 million items | finance and regulated work, 92 kinds of decision, with the origin of every label |

"Largest" means the released benchmarks of this kind we could find and count in December 2026. JevFinBench also describes a larger training pool that is not part of its release.

## Known limits

- Classes are balanced. Error rates and thresholds measured here do not carry over to a stream where one answer is rare. Check a threshold on your own data.
- A publisher's label is what the publisher filed. It is sometimes wrong or debatable: recall severity, audit findings and accident classes include cases where a careful reader would disagree.
- Some families can be solved exactly by a few lines of code. They are here to measure whether a model can, not to suggest it should.
- In the injected-error families changed numbers are drawn from the passage or nearby values. In `claim_vs_prospectus` a trained word model reaches 63%, because round legal numbers are more often the true ones.
- Public records may be in a model's training data. Company names are shown where the task needs them.
- About 40 items per family on the leaderboard gives an interval of roughly 15 points either way for one family. Use the wider test split to compare models on one family.
- Mostly US records, in English.
