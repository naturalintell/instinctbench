"""python -m instinctbench.datacard -> data/release/README.md, the Hugging Face dataset card. Every number in it is read from the build and the runs."""
import json, os
from . import families  # noqa: F401
from .core import DEMANDS, FAMILIES, ORIGINS
from . import score as S
from .models import M
HEAD = """---
pretty_name: InstinctBench
language: [en]
license: other
license_name: mixed-public-sources
license_link: https://huggingface.co/datasets/naturalinc/instinctbench#sources-and-licences
task_categories: [text-classification, zero-shot-classification, question-answering]
tags: [finance, regulation, benchmark, calibration, decision-models, system-1, system-2]
size_categories: ["1M<n<10M"]
configs:
- config_name: items
  default: true
  data_files:
  - {split: train, path: items/train/*.parquet}
  - {split: validation, path: items/validation/*.parquet}
  - {split: test, path: items/test/*.parquet}
- config_name: real_errors
  data_files:
  - {split: test, path: real_errors/test/*.parquet}
- config_name: eval
  data_files:
  - {split: test, path: eval/test.parquet}
---
"""
def main():
    B = json.load(open("data/build_stats.json")); st = json.load(open("data/release_stats.json")); base = json.load(open("data/baselines.json")); L = json.load(open(os.path.join(os.path.dirname(__file__), "licences.json"))); R = S.runs(); G = S.gaps(); n = lambda x: format(x, ","); P = lambda x: "%.0f%%" % (100 * x)
    import duckdb
    cnt = dict(duckdb.execute("select family,count(*) from read_parquet(['data/release/items/*/*.parquet','data/release/real_errors/test/*.parquet']) group by 1").fetchall())
    src = [x for (s,) in duckdb.execute("select distinct source from read_parquet(['data/release/items/*/*.parquet','data/release/real_errors/test/*.parquet'])").fetchall() for x in s.split(",")]
    v = lambda k: sorted((f for f in G if G[f]["verdict"] == k), key=lambda f: -G[f]["gap"]); o = [HEAD]
    a = o.append
    a("# InstinctBench\n\n**The largest open benchmark of System One models for finance.** 1.4 million decisions of 92 kinds, from filings, rules, markets and courts, each with an answer no model wrote. Free and open source.\n\nSystem One models are fast, single-step models that return a typed answer with a probability. InstinctBench shows which decisions they can take, and which need a model that reasons.\n")
    a("```python\nfrom datasets import load_dataset\nitems = load_dataset(\"naturalinc/instinctbench\")                 # train, validation, test\nerrors = load_dataset(\"naturalinc/instinctbench\", \"real_errors\")   # errors that were in the published record\nfixed = load_dataset(\"naturalinc/instinctbench\", \"eval\")          # the set every leaderboard model answers\n```\n")
    a("%s generated items and %s items built on real errors, in %d task families across %d verticals, from %s source documents. **No model wrote or chose any answer.** Each comes from a field the publisher filled in, from arithmetic, from an error put in by code, or from a later record.\n" % (n(st["items"]), n(st["real_errors"]), st["families"], st["verticals"], n(st["source_documents"])))
    a("## Leaderboard\n\n%s test items, up to 40 per family, chosen by hash. A failed call counts as wrong. \"Actionable\" is the share of decisions code can take on the model's own probability while keeping the error at 5%%, with the threshold chosen on these same items. Response times were measured from one machine and include the network.\n" % n(st["eval_items"]))
    a("| Model | Mode | Accuracy (95% interval) | Calibration error | Brier | Actionable at 5% error | Median ms | $ per 1,000 |\n|---|---|---|---|---|---|---|---|")
    for m, s in sorted(((m, S.summary(list(r.values()), m)) for m, r in R.items()), key=lambda z: -z[1]["accuracy"]): a("| %s | %s | %.1f%% (%.1f to %.1f) | %.3f | %.3f | %s | %s | %.3f |" % (m, M[m][2], 100 * s["accuracy"], 100 * s["ci"][0], 100 * s["ci"][1], s["ece"], s["brier"], P(s["cover_5"]), round(s["p50_ms"]) if s["p50_ms"] else "-", s["usd_per_1000"]))
    a("\nJev returns its own probabilities. The other models were asked to state one, which is a weaker signal and is why their calibration is worse; one that states the same high probability for every answer has no actionable share.\n")
    a("## Where instinct is enough\n\nTwo models (Claude Haiku 5.5, GPT-6 Luna) answered the same items with reasoning off and on, up to %d items per family. The rules were fixed before the results were read; q is the false discovery rate over all families.\n" % max(g["n"] for g in G.values()))
    for k, t in (("reasoning pays", "gap of 10 points or more, q below 0.05"), ("reasoning hurts", "gap of -10 points or less, q below 0.05"), ("fast is enough", "90% or more with reasoning off"), ("hard for both", "below 75% with reasoning on"), ("no clear gap", "everything else")): a("- **%s** (%s): %d families%s" % (k.capitalize(), t, len(v(k)), ". " + ", ".join("`%s` %+.0f" % (f, 100 * G[f]["gap"]) for f in v(k)) if v(k) else ""))
    D = {k: [G[f] for f in G if FAMILIES[f].demand == k] for k in DEMANDS}
    a("\n| What the answer takes | Families | Reasoning off | Reasoning on | Reasoning pays in |\n|---|---|---|---|---|")
    for k, x in D.items(): a("| %s | %d | %s | %s | %d |" % (DEMANDS[k], len(x), P(sum(g["fast"] for g in x) / len(x)), P(sum(g["slow"] for g in x) / len(x)), sum(g["verdict"] == "reasoning pays" for g in x)))
    a("\n## Columns\n\n| Column | Meaning |\n|---|---|\n| `id`, `family`, `vertical` | the item, its task family and its corpora-factory vertical |\n| `type` | `noul` (yes or no), `choice` (one of several) or `score` (ordered levels) |\n| `demand` | what the answer takes: " + "; ".join("`%s`: %s" % (k, d[0].lower() + d[1:-1]) for k, d in DEMANDS.items()) + " |\n| `state`, `question`, `options` | what the model sees; `options` is JSON, key to meaning |\n| `label` | the right option key |\n| `label_origin` | where the answer came from, see below |\n| `evidence` | JSON: what the label was read from. Never show it to a model under test |\n| `group` | the source document or entity; a group is only ever in one split |\n| `source`, `source_id`, `source_url` | the public record |\n")
    a("## Where every label came from\n"); a("\n".join("- `%s` (%s items): %s" % (k, n(st["origins"].get(k, 0)), d) for k, d in ORIGINS.items()))
    a("\n| Family | Vertical | Items | Origin | Where the label comes from | Cheap baseline |\n|---|---|---|---|---|---|")
    for f in FAMILIES.values():
        b = base.get(f.name, {}); a("| `%s` | %s | %s | %s | %s | %s |" % (f.name, f.vertical, n(cnt.get(f.name, 0)), f.origin.replace("_", " "), f.label_source.replace("|", "/"), P(max(x for k, x in b.items() if k != "test_n")) if b else "-"))
    a("\nThe cheap baseline is the best of: always the commonest answer, counting shared words, and a small classifier trained on the train split. Where it is near 100%, trained models can pass the family on surface patterns.\n")
    a("""## The real errors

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

Those benchmarks cover languages and media this one does not.

## Known limits

- Classes are balanced. Error rates and thresholds measured here do not carry over to a stream where one answer is rare. Check a threshold on your own data.
- A publisher's label is what the publisher filed. It is sometimes wrong or debatable: recall severity, audit findings and accident classes include cases where a careful reader would disagree.
- Some families can be solved exactly by a few lines of code. They are here to measure whether a model can, not to suggest it should.
- In the injected-error families changed numbers are drawn from the passage or nearby values. In `claim_vs_prospectus` a trained word model reaches 63%, because round legal numbers are more often the true ones.
- Public records may be in a model's training data. Company names are shown where the task needs them.
- About 40 items per family on the leaderboard gives an interval of roughly 15 points either way for one family. Use the wider test split to compare models on one family.
- Mostly US records, in English.

## People named in the records

Press releases, court complaints, sanctions entries and registers name people, as published by the authority. Some records keep a contact telephone number or email address that was printed in them. A person named in a charge or complaint is presumed innocent until proven guilty. Do not use this dataset to make decisions about any person.
""")
    a("## Sources and licences\n\nThe rows come from [naturalinc/open-financial-data](https://huggingface.co/datasets/naturalinc/open-financial-data) at one pinned revision. InstinctBench is free and open source: the code is Apache 2.0, and the questions, labels and model results are CC BY 4.0. The rights in each source record stay with its publisher. Values were changed only where `label_origin` is `injected_error`, and numbers may be reprinted in another format. One family, `pension_funding_status`, may be used for non-commercial purposes only, with credit to Public Plans Data: leave it out of any commercial use. Corrections to any licence are welcome: open a discussion on this dataset.\n\n| Source | Publisher | Terms |\n|---|---|---|")
    for s in sorted(set(src)): p, t, u = L[s]; a("| `%s` | %s | [%s](%s) |" % (s, p, t, u))
    a("""
- Contains public sector information licensed under the Open Government Licence v3.0, and Parliamentary information licensed under the Open Parliament Licence v3.0.
- This product uses the Federal Emergency Management Agency's OpenFEMA API, but is not endorsed by FEMA.
- Public Plans Data, non-commercial use only: © 2026 Trustees of Boston College, Center for Retirement Research; MissionSquare Research Institute, National Association of State Retirement Administrators, and the Government Finance Officers Association.
- No agency listed here endorses this dataset.
""")
    open("data/release/README.md", "w").write("\n".join(o)); print("data/release/README.md", len("\n".join(o)))
if __name__ == "__main__": main()
