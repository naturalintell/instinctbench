"""python -m instinctbench.datacard -> the Hugging Face dataset card: README.md, docs/*.md and index/*.jsonl in data/release.
Every number is read from the build and the runs. `python scripts/figures.py` takes the pictures."""
import json, os, re
from . import families  # noqa: F401
from .core import DEMANDS, FAMILIES, ORIGINS, shard
from . import score as S
from .models import ALL
from . import compare
from .names import CLAIM, GIT, HUB, MODELS, SITE, WORK, model
from .sources import SECTORS, area_name, facts, licences, sector_of
HEAD = """---
pretty_name: InstinctBench
language: [en, fr, "no"]
license: other
license_name: mixed-public-sources
license_link: https://huggingface.co/datasets/naturalinc/instinctbench#licenses
task_categories: [text-classification, zero-shot-classification, question-answering]
tags: [finance, regulation, @TAGSbenchmark, calibration, system-one, decision-models, jev, llm-evaluation, compliance, system-1, system-2]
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
- config_name: families
  data_files:
  - {split: train, path: index/families.parquet}
- config_name: leaderboard
  data_files:
  - {split: train, path: index/leaderboard.parquet}
- config_name: scores
  data_files:
  - {split: train, path: index/scores.parquet}
@SECTORS---
"""
EVAL = """name: InstinctBench
description: >
  Decisions from 20 sectors of work, for System One models. A model reads a short text,
  answers one typed question, and gives a probability for every option.
  No model wrote an answer. No expert panel has read the items.

# Scores are fractions from 0 to 1. An item a model fails to answer counts as wrong.
# Scoring: github.com/naturalintell/instinctbench, `python -m instinctbench card`.
# Open-model results: github.com/naturalintell/instinctbench/tree/main/results/open
# calibration_error is the expected calibration error of the stated probabilities.
leaderboard:
  base_models_only: false

tasks:
  - id: accuracy
    config: eval
    split: test
  - id: calibration_error
    config: eval
    split: test
    lower_is_better: true
"""
METHOD = """## Reasoning off and on

Claude Haiku 5.5 and GPT-6 Luna answered the same items with reasoning off and on, up to %d items per family. The rules were fixed before the results were read; q is the false discovery rate over all families.

| Verdict | Rule |
|---|---|
| Reasoning pays | gap of 10 points or more, q below 0.05 |
| Reasoning hurts | gap of -10 points or less, q below 0.05 (@HURTS) |
| Fast is enough | 90%% or more with reasoning off |
| Hard for both | below 75%% with reasoning on |
| No clear gap | everything else |

## How the models were scored

%s test items, up to 40 per family, chosen by hash. A failed call counts as wrong. The threshold behind "usable at 5%% error" was chosen on these same items. Response times were measured from one machine and include the network. A model that states the same high probability for every answer has nothing usable.

The verdicts compare two chat models with reasoning off and on. They do not say that a System One model fails where reasoning pays: Jev 1.16 gets 90%% or more right in many of those families.

GPT-6 Luna is listed three times. With reasoning on and off it is a chat model that writes its answer and a probability. "One step" is the same model name through OpenAI's Decisions API, which writes no text and returns a probability for every option. It refused @REFUSED of the leaderboard items, and those count as wrong.

The models were run from December 27 to December 31, 2026, at the prices charged then. Most Claude answers came from the batch API, and the table shows the ordinary price. Response times of the Claude models come from a random sample of several hundred items that were asked live. The Jev 1.16 price is an introductory $0.021 per million input tokens. It becomes $0.042 on January 1, 2027, which doubles its cost per 1,000 decisions.

## The `real_errors` set

The `real_errors` config holds published records that do not add up or that misstate a rule, and correct records paired with some of them. It is for evaluation only.

- Balance sheets that do not balance and nonprofit returns that do not add up, exactly as filed. Each is paired with a filing that does.
- Filings whose figures do not add up. The answer is the one term that a later filing of the same company reports with a different value, which makes the identity hold. Each item's evidence names that filing, its date, the tag and both values. It shows which term the company changed, not that the first value was a mistake. In 485 of the 4,525 the later filing changed many other figures too (`other_figures_changed` is `many`), so the company may have restated its accounts. More than half of them (2,425 of 4,525) are labelled as sign errors. Flipping one sign to make the sum work points to a single term, the labelled one, in 2,365 of those.
- Errors in the published Code of Federal Regulations, each paired with corrected text. Code found them by applying the Federal Register instruction.
- Records of the other sectors that contradict themselves or a rule, exactly as published: hospital cost reports, audit forms, pay reports, ballot counts, barcodes, flood claims, travel claims, water samples, p-values and percentages in papers, and others.
- Texts that a later record corrected: EU law, research papers, college finances, benefit payments, and code with a bug that the project found later.

**What "checked" means here.** The code checks cover every item. The regulation errors were also reviewed by AI systems. The AI agents that built the set read samples of each kind, seeing the answers. No panel of experts has read this set. In most kinds the error is certain but its cause is not: the record may be wrong, or the form it was entered in.

## Splits

A hash of the source document or entity decides the split. Some kinds split by issuer, position or fund, so items whose document is also in a later split are then removed from train and validation. No SEC filing, Federal Register document, Federal Reserve release, National Science Foundation award or numbered small business award sits in two splits, and neither does a text of more than 500 characters that is the same apart from its numbers and punctuation. Shorter texts are not checked this way. Different documents about the same company, fund or lender can. Version 0.1.0 did not do this: in five kinds most test items shared a filing with a training item. One test item whose answer was wrong is gone (`short_interest_percent_check-bc3baac5254c`). It was never scored. The other test items are the same in both versions, so scores of models that were not trained on this dataset do not change. Generated items from documents in the real-error set, from the later filings that settle its answers and from the regulation sections it cites are removed from train and validation. The build fails if a split key, one of these documents or a repeated text is in two splits, if the same content and options appear in train and test, or if a label is not among the options.

## Next to earlier benchmarks

%s
## Known limits

- Classes were balanced before items with shared documents were removed, so some training sets are uneven: `fund_holding_asset_class` keeps 47 training items labelled as loans. Error rates and thresholds measured here do not carry over to a stream where one answer is rare. Check a threshold on your own data.
- A publisher's label is what the publisher filed. It is sometimes wrong or debatable: recall severity, audit findings and accident classes include cases where a careful reader would disagree.
- Some families can be solved exactly by a few lines of code. They are here to measure whether a model can, not to suggest it should.
- In the injected-error families changed numbers are drawn from the passage or nearby values. In `claim_vs_prospectus` a trained word model reaches 60%%, because round legal numbers are more often the true ones. In the six `claim_vs_*` families, answering yes only when the statement appears word for word in the passage is right 68%% to 91%% of the time.
- Filed figures are rounded. In the kinds that ask whether filed totals hold, a small gap counts as holding: up to $2 in most kinds, one part in ten million for large company figures, and $1,000 in `bank_balance_sheet_check`, whose figures are in thousands of dollars. Where a ratio falls exactly between two roundings, either is accepted as right.
- Some records tell the outcome. About half of the fatal cases in `mine_injury_severity` mention the death, and 13 recalls were classified on or before the day the recall started. Read "later record" there as the final record, not as a forecast.
- When a model named an answer but gave it a probability below chance, the scorer reads that as the probability of the other side. This moves the calibration error of a model by at most 0.002.
- The code that picks the wrong names in `entity_other_name_match` gave different picks on each run until version 0.2.0. The released items are from the first run, so a rebuild gives other items for that family.
- Public records may be in a model's training data. Company names are shown where the task needs them.
- About 40 items per family on the leaderboard gives an interval of roughly 15 points either way for one family. Use the wider test split to compare models on one family.
- Mostly US records, in English. `france_recall_category` is in French and part of `curriculum_aim_builds_on` and `curriculum_aim_year` in Norwegian. `translation_matches` pairs languages, and a few other kinds hold single texts in other languages.
"""
NOTICES = """- Contains public sector information licensed under the Open Government Licence v3.0, and Parliamentary information licensed under the Open Parliament Licence v3.0.
- This product uses the Federal Emergency Management Agency's OpenFEMA API, but is not endorsed by FEMA.
- Public Plans Data, non-commercial use only: © 2026 Trustees of Boston College, Center for Retirement Research; MissionSquare Research Institute, National Association of State Retirement Administrators, and the Government Finance Officers Association.
- No agency listed here endorses this dataset."""
OWED = (   # wording that a publisher's terms ask for, printed when one of its sources is in the release: (what the source key or licence matches, text)
    (r"^openfema", "The Federal Government or FEMA cannot vouch for the data or analyses derived from the OpenFEMA data after the data have been retrieved from the Agency's website(s)."),
    (r"^mitre-attack", "MITRE ATT&CK®: © 2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation. License: The MITRE Corporation (MITRE) hereby grants you a non-exclusive, royalty-free license to use ATT&CK® for research, development, and commercial purposes. Any copy you make for such purposes is authorized provided that you reproduce MITRE's copyright designation and this license in any such copy."),
    (r"^mitre-cwe", "CWE™: © The MITRE Corporation. License: The MITRE Corporation hereby grants you a non-exclusive, royalty-free license to use CWE for research, development, and commercial purposes. Any copy you make for such purposes is authorized on the condition that you reproduce MITRE's copyright designation and this license in any such copy. CWE is a trademark of The MITRE Corporation."),
    (r"CVE terms", "CVE® descriptions: © The MITRE Corporation, reproduced under the [CVE terms of use](https://www.cve.org/Legal/TermsOfUse)."),
    (r"^ema-|EMA legal notice", "Source of the records on orphan designations and paediatric plans: European Medicines Agency (EMA)."),
    (r"rxnorm", "This product uses publicly available data courtesy of the U.S. National Library of Medicine (NLM), National Institutes of Health, Department of Health and Human Services; NLM is not responsible for the product and does not endorse or recommend this or any other product."),
    (r"NLOD", "Contains data under the [Norwegian licence for Open Government data (NLOD) 2.0](https://data.norge.no/nlod/en/2.0) distributed by the Norwegian Directorate for Education and Training. We shortened and reformatted the data."),
    (r"CC BY(?!-SA)|Licence Ouverte|Apache|DATA\.GOV\.HK", "Records under a license that asks for credit (CC BY, Licence Ouverte, Apache 2.0 and similar) are credited to the publisher named in the table. We shortened and reformatted them."),
)
def sector_limits(fam):
    """What the sectors other than finance add to the known limits."""
    new = [f for f in fam if f["sector"] != "finance"]; ids = list(dict.fromkeys(f["sector"] for f in new)); easy = sorted((f for f in new if (f["cheap_baseline"] or 0) >= .9), key=lambda f: -f["cheap_baseline"])
    if not new: return ""
    return "\n## Limits of the other sectors\n\n" + "\n".join("- " + x for x in (
        "No expert in any of these fields has read the items. The AI agent that built a sector read samples of every kind, and a second reading of two items of each kind was done before the sectors were joined. One wrong reading of a source field was found that way and put right, in `trademark_disclaimer`.",
        "The models' answers helped to find faulty items, but never became an answer. Where the two strongest models agreed with each other, and were sure, against the answer given, the items were read against their evidence: all of them in the kinds that code computed, altered or took from real errors, and up to three of a kind in part of the others. Eighteen kinds had faulty items. Their rules were corrected and the kinds built again: `plan_benefit_statement`, `plan_cost_lookup`, `pack_total_active_ingredient`, `meeting_invite_check`, `patent_claim_reference`, `recall_covers_vehicle`, `setting_passes_audit`, `crash_form_check`, `questioned_cost_amount`, `real_percent_error`, `conclusion_agrees`, `real_net_contents_mismatch`, `real_typo_in_text`, `real_spec_unit_mismatch`, `real_specimen_coordinate_error`, `claim_presented_date`, `listing_answers_question` and `flight_times_wrong_entry`. Faulty items that no model disagreed with would not have been found this way.",
        "In %d kinds a cheap method, trained on the training items, is right 90%% of the time or more: %s. A model can pass there on surface words or simple comparisons." % (len(easy), ", ".join("`%s` (%d%%)" % (f["family"], round(100 * f["cheap_baseline"])) for f in easy)),
        "Some answers are one official's judgement, and another official might have judged otherwise: the risk level of unsafe products, accident causes, priorities of software issues, referee verdicts, and why a request was closed.",
        "Forecasts such as `hospital_discharge_destination`, `ambulance_call_outcome` and `civil_case_ending` are made from a few recorded facts. Nobody could get them all right.",
        "`support_case_type` and `support_next_step` use chats between paid role players, not real customers.",
        "Most medicine and device records come from the US Food and Drug Administration, and most courts, inspectors and agencies here are American or British.",
        "The records of the other sectors were checked for names of private people by code. Its lists come from the US census, so it misses names that are rare there.",
        "Each sector has a note with its sources, what was left out and why, and its own limits: %s." % ", ".join("[%s](%s/blob/main/docs/research/%s.md)" % (title(s), GIT, s) for s in ids))) + "\n"
def alike(fam, L):
    """The kinds built from share-alike text, which cannot be passed on under CC BY."""
    k = [f["family"] for f in fam if any("BY-SA" in L[x][1] for x in f["sources"])]
    return "" if not k else "%s built from posts under a share-alike license, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) or its older versions, and the items carry the license of the post: %s. Credit goes to the authors of the posts, which each item links to. If you publish something made from these items, share it under the same license.\n\n" % ("One kind is" if len(k) == 1 else "%d kinds are" % len(k), ", ".join("`%s`" % x for x in k))
def notices(L):
    """The notices for these sources. L: source -> (publisher, licence, link)"""
    towns = sorted({m.group(1) for v in L.values() for m in [re.search(r"Open Government Licence - (.+?)(?: [\d.]+)?$", v[1])] if m})   # Canada, Toronto, City of Calgary: each asks for its own sentence
    return NOTICES + "".join("\n- " + t for r, t in OWED if any(re.search(r, k) or re.search(r, v[1]) for k, v in L.items())) + "".join("\n- Contains information licensed under the Open Government Licence – %s." % t for t in towns)
VERDICTS = (("reasoning pays", "Reasoning pays", "accuracy rises 10 points or more"), ("fast is enough", "Fast is enough", "90% or more without reasoning"), ("hard for both", "Hard for both", "below 75% even with reasoning"), ("no clear gap", "No clear gap", "everything else"), ("reasoning hurts", "Reasoning hurts", "accuracy falls 10 points or more"))
P = lambda x: "-" if x is None else "%.0f%%" % (100 * x)
def title(s): return SECTORS[s].name if s in SECTORS else "Finance"
def head(fam):
    """The card's front matter, with one config per sector, so that load_dataset("naturalinc/instinctbench", "legal") gives that sector alone."""
    ids = [s for s in ("finance", *SECTORS) if any(f["sector"] == s for f in fam)]; k = lambda s, x: any(f["sector"] == s and f[x] for f in fam)
    one = lambda s: "- config_name: %s\n  data_files:\n" % s + "".join("  - {split: %s, path: %s}\n" % (x, shard("items/" + x, s)) for x in ("train", "validation", "test") if any(f["sector"] == s and f["config"] == "items" and f[x] for f in fam))
    return HEAD.replace("@SECTORS", "".join(map(one, ids)) if len(ids) > 1 else "").replace("@TAGS", "".join(s + ", " for s in ids if s != "finance")).replace("1M<n<10M", "10M<n<100M" if sum(f["items"] for f in fam) >= 1e7 else "1M<n<10M")
n = lambda x: format(x, ",")
def img(name, alt, width="100%"): return '<img src="%s/resolve/main/assets/%s.png" alt="%s" width="%s">' % (HUB, name, alt, width)
MAKER = '<a href="https://natural.inc">%s</a>' % "".join('<img class="%s mx-auto" src="%s/resolve/main/assets/maker-%s.png" alt="A work of Natural Intelligence" width="260">' % (c, HUB, t) for t, c in (("light", "block dark:hidden"), ("dark", "hidden dark:block")))
def badge(href, alt, path): return '<a href="%s"><img alt="%s" src="https://img.shields.io/%s" style="display:inline;margin:0 2px"></a>' % (href, alt, path)
def details(title, inner): return "<details>\n<summary><b>%s</b></summary>\n\n%s\n\n</details>\n" % (title, inner)
def dump(name, rows):
    with open("data/release/index/%s.jsonl" % name, "w") as f: f.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)
    import duckdb   # load_dataset accepts one file format per dataset, so the configs read these; the .jsonl is for reading by eye or curl
    duckdb.execute("copy (select * from read_json('data/release/index/%s.jsonl', format='newline_delimited', sample_size=-1)) to 'data/release/index/%s.parquet' (format parquet)" % (name, name))

def index():
    """The three small tables an agent can read without the items: every family, the leaderboard, every model's score per family."""
    L = licences(); read = lambda k: [json.loads(x) for x in open("data/release/index/%s.jsonl" % k)]
    if not all(os.path.isdir("data/release/items/" + k) for k in ("train", "validation", "test")):
        print("The full data is not here, so the released index/ is used as it is."); fam = read("families"); return fam, read("leaderboard"), sorted({x for f in fam for x in f["sources"]}), L
    import duckdb
    base = facts("baselines"); R = S.runs(); G = S.gaps(); cnt = {}; r4 = lambda x: None if x is None else round(x, 4); src = {}
    for f, s, k, x in duckdb.execute("select family,split,count(*),list(distinct source) from read_parquet(['data/release/items/*/*.parquet','data/release/real_errors/test/*.parquet']) group by 1,2").fetchall(): cnt.setdefault(f, {})[s] = k; src.setdefault(f, set()).update(z for y in x for z in y.split(","))
    fam = []      # a kind that no model has answered yet has no verdict and no accuracy
    for f in FAMILIES.values():
        g, b, c = G.get(f.name) or dict.fromkeys(("verdict", "fast", "slow", "gap"), None) | {"ci": (None, None), "n": 0}, base.get(f.name, {}), cnt[f.name]; q = f.question or "varies by item"
        fam.append({"family": f.name, "decision": f.decision, "question": q, "sector": sector_of(f.vertical), "vertical": f.vertical, "type": f.type, "demand": f.demand, "config": "real_errors" if f.real else "items", "items": sum(c.values()), "train": c.get("train", 0), "validation": c.get("validation", 0), "test": c.get("test", 0),
                    "verdict": g["verdict"], "accuracy_reasoning_off": r4(g["fast"]), "accuracy_reasoning_on": r4(g["slow"]), "gap": r4(g["gap"]), "gap_low": r4(g["ci"][0]), "gap_high": r4(g["ci"][1]), "items_compared": g["n"],
                    "cheap_baseline": round(max(x for k, x in b.items() if k != "test_n"), 4) if b else None, "label_origin": f.origin, "label_source": f.label_source, "sources": sorted(src[f.name]), "noncommercial_only": "public-plans-database" in src[f.name]})
    board = []; scores = []
    for m, r in R.items():
        s = S.summary(list(r.values()), m); board.append({"model": m, "mode": ALL[m][2], "accuracy": round(s["accuracy"], 4), "accuracy_low": round(s["ci"][0], 5), "accuracy_high": round(s["ci"][1], 5), "calibration_error": round(s["ece"], 5), "brier": round(s["brier"], 4), "actionable_at_5pct_error": round(s["cover_5"], 4), "median_ms": round(s["p50_ms"]) if s["p50_ms"] else None, "usd_per_1000": None if s["usd_per_1000"] is None else round(s["usd_per_1000"], 4), "items": len(r)})
        for f, x in S.by_family(list(r.values())).items(): k = sum(y["ok"] for y in x); lo, hi = S.wilson(k, len(x)); scores.append({"model": m, "mode": ALL[m][2], "family": f, "items": len(x), "right": k, "accuracy": round(k / len(x), 4), "accuracy_low": round(lo, 4), "accuracy_high": round(hi, 4)})
    # System One models first, as everywhere
    board.sort(key=lambda z: (z["mode"] != "fast", -z["accuracy"])); os.makedirs("data/release/index", exist_ok=True); dump("families", fam); dump("leaderboard", board); dump("scores", scores)
    return fam, board, sorted({x for v in src.values() for x in v}), L

def main():
    st = json.load(open("data/release_stats.json")); fam, board, src, L = index(); total = st["items"] + st["real_errors"]; o = [head(fam)]; a = o.append; run = [f for f in fam if f["verdict"]]; sec = {}; [sec.setdefault(f["sector"], []).append(f) for f in fam]; by = lambda k: sorted((f for f in fam if f["verdict"] == k), key=lambda f: -f["gap"])
    D = {k: v for k in DEMANDS for v in [[f for f in run if f["demand"] == k]] if v}; avg = lambda k, c: sum(f[c] for f in D[k]) / len(D[k]); off, on = "accuracy_reasoning_off", "accuracy_reasoning_on"; B = {m["model"]: m for m in board}; fast, slow = ([m for m in board if m["mode"] == k] for k in ("fast", "slow")); top, one = slow[0], fast[0]; from . import page; site = page.Site("build/none"); assert site.one["name"] == one["model"]
    a('<h1 align="center">InstinctBench</h1>\n')
    a('<p align="center">\n%s\n</p>\n' % MAKER)
    a('<p align="center">\n<b>%s</b>\n</p>\n' % CLAIM)
    a('<p align="center">\nSystem One models answer in one step, without reasoning first.<br>\n<b>%s</b>\n</p>\n' % site.winner("of them"))
    a('<p align="center">\n<a href="%s">Website</a> · <a href="%sleaderboard/">Leaderboard</a> · <a href="%sdecisions/">Decisions</a> · <a href="%s">GitHub</a> · <a href="#score-your-model">Score your model</a>\n</p>\n' % (SITE, SITE, SITE, GIT))
    C = "labelColor=0b0c1a&color=3a2bff"; a('<p align="center">\n%s\n</p>\n' % "\n".join((badge(GIT, "GitHub stars", "github/stars/naturalintell/instinctbench?style=flat&label=stars&logo=github&" + C), badge(GIT + "/releases", "Latest release", "github/v/release/naturalintell/instinctbench?label=release&" + C), badge(GIT + "/blob/main/LICENSE", "Code: Apache 2.0", "badge/code-Apache%202.0-3a2bff?labelColor=0b0c1a"), badge("#licenses", "Data: CC BY 4.0", "badge/data-CC%20BY%204.0-3a2bff?labelColor=0b0c1a"))))
    a('<p align="center">\n<a href="%sleaderboard/">%s</a>\n</p>\n' % (SITE, img("banner", "System One ranking. " + ". ".join("%d: %s, %.1f%% right" % (i, model(m["model"]), 100 * m["accuracy"]) for i, m in enumerate(fast, 1)) + ".", "880")))
    a("%s test items, %d kinds of decision and %d sectors, from finance, law and healthcare to software, construction and logistics. Every model answers the same items. Jev 1.16 is shown at its introductory price, which doubles on January 1, 2027.\n" % (n(st["eval_items"]), len(run), len(site.at)))
    COLS = "| Model | How it answers | Right (95% interval) | Usable at 5% error | Calibration error | Response time | Price per 1,000 |\n|---|---|---|---|---|---|---|\n"
    rows = lambda g: COLS + "\n".join("| %s | %s | **%.1f%%** (%.1f to %.1f) | %s | %.3f | %s | %s |" % (*MODELS[m["model"]], 100 * m["accuracy"], 100 * m["accuracy_low"], 100 * m["accuracy_high"], P(m["actionable_at_5pct_error"]), m["calibration_error"], n(m["median_ms"]) + " ms" if m["median_ms"] else "-", "-" if m["usd_per_1000"] is None else ("$%.2f" if m["usd_per_1000"] >= .095 else "$%.3f") % m["usd_per_1000"]) for m in g) + "\n"
    s = sorted(((site.on(k, site.one)[0] / len(v), title(k).lower()) for k, v in site.at.items()), reverse=True); assert one["model"] == "jev-1.16.0"
    a(details("The ranking as a table, with intervals and calibration", rows(fast) + """
- **Usable at 5%% error** is the share of answers you could act on without a review while at most 5%% of them are wrong, going by the model's own probability. At 0%%, no cutoff gets there.
- **Calibration error** is how far stated probabilities are from the real hit rate. Lower is better.
- **Two kinds of model are here.** Jev%s are decision models: they are built to answer this way and return their own probabilities. The others are general models with reasoning off or at its lowest setting, asked to state a probability, which is a weaker signal.%s""" % ((", one-step GPT-6 Luna and the models with open weights", "\n- **Open weights** marks models that we ran ourselves on a laptop. They have no price, and their response times cannot be compared. [Every answer, and how to run them](https://github.com/naturalintell/instinctbench/tree/main/results/open).") if site.open else (" and one-step GPT-6 Luna", ""))))
    a(details("Models that reason first, for reference", rows(slow) + "\n%s is %.0f points ahead of Jev 1.16, at %d times the price and %.0f times the response time." % (model(top["model"]), 100 * (top["accuracy"] - one["accuracy"]), round(top["usd_per_1000"] / one["usd_per_1000"], -1), top["median_ms"] / one["median_ms"])))
    a("## %s\n\nIt does best in %s (%s right) and worst in %s (%s). %s\n" % (site.sector_title(), s[0][1], P(s[0][0]), s[-1][1], P(s[-1][0]), site.sector_lead()))
    a('<p align="center">\n<a href="%s#sectors">%s</a>\n</p>\n' % (SITE, img("sectors", "Share right for each System One model in each of %d sectors. %s. Its share in each: " % (len(s), site.sector_title()) + ", ".join("%s %s" % (k, P(v)) for v, k in s) + "." + site.sector_others(), "880")))
    if site.left: a("%s with open weights %s been run on the finance items of version 0.2.0 only, and %s not in the ranking. [See the results](https://github.com/naturalintell/instinctbench/blob/main/results/open/README.md).\n" % ((MODELS[site.left[0]][0], "has", "is") if len(site.left) == 1 else ("%d more models" % len(site.left), "have", "are")))
    a("""## Quick start

```python
from datasets import load_dataset

test = load_dataset("naturalinc/instinctbench", "eval", split="test")
print(test[0]["state"], test[0]["question"], test[0]["options"], test[0]["label"])
```

| Config | Rows | What it is for |
|---|---|---|
| `eval` | %s | Scoring a model. Every leaderboard model answers these. |
| `items` (default) | %s | Training and larger tests: `train` %s, `validation` %s, `test` %s |
| `real_errors` | %s | Testing on published records that do not add up or misstate a rule |
| `families` | %d | One row per kind of decision: what it is, how hard it is, where its answers come from |
| `leaderboard`, `scores` | %d, %s | Results by model, and by model and kind of decision |
""" % (n(st["eval_items"]), n(st["items"]), *(n(st["splits"][k]) for k in ("train", "validation", "test")), n(st["real_errors"]), len(fam), len(board), n(sum(1 for _ in open("data/release/index/scores.jsonl")))) + ("\nEvery sector is also a config of its own: `load_dataset(\"naturalinc/instinctbench\", \"%s\")`.\n" % list(sec)[-1] if len(sec) > 1 else ""))
    a(details("Load one kind of decision, or use pandas or DuckDB", """```python
import duckdb

duckdb.sql(\"""
    SELECT state, question, options, label
    FROM 'hf://datasets/naturalinc/instinctbench/items/test/*.parquet'
    WHERE family = 'claim_vs_prospectus' LIMIT 5
\""").show()
```

```python
import pandas as pd

families = pd.read_json("hf://datasets/naturalinc/instinctbench/index/families.jsonl", lines=True)
print(families[families.verdict == "fast is enough"][["family", "decision"]])
```"""))
    a("""## What a decision looks like

> **26-Week Bill, auctioned 1980-06-23**<br>
> Total tendered: $5,726,880,000<br>
> Total accepted: $3,500,005,000
>
> What was the bid-to-cover ratio (total tendered divided by total accepted), to two decimals?
>
> A. 1.94 &nbsp; B. 1.77 &nbsp; **C. 1.64** &nbsp; D. 1.85

The model returns an option and a probability. Here code worked out the answer from the two amounts. Some decisions are yes or no, some pick one of several options, and some pick a level on a scale.
""")
    a("## Where reasoning helps\n\nWe asked two models, Claude Haiku 5.5 and GPT-6 Luna, the same questions with reasoning off and on. **In %d of %d kinds of decision, reasoning clearly helped. In %d, the fast answer was already right at least 90%% of the time.**\n" % (len(by("reasoning pays")), len(run), len(by("fast is enough"))) + ("\n%d newer kinds have not been given to these models yet. They are marked `null` in `index/families.jsonl`.\n" % (len(fam) - len(run)) if len(run) < len(fam) else ""))
    a('<p align="center">\n' + img("reasoning", "Average accuracy with reasoning off and on. " + "; ".join("%s: %s to %s" % (WORK[k][0], P(avg(k, off)), P(avg(k, on))) for k in D), "620") + "\n</p>\n")
    a("Open a group to see its decisions. The two figures are accuracy with reasoning off and on.\n")
    for k, t, why in [v for v in VERDICTS if by(v[0])]: a(details("%s: %d kinds" % (t, len(by(k))) + " (%s)" % why, "| Kind | The step it stands for | Off | On |\n|---|---|---|---|\n" + "\n".join("| `%s` | %s | %s | %s |" % (f["family"], f["decision"], P(f[off]), P(f[on])) for f in by(k))))
    c = S.cascade(S.runs()["jev-1.16.0"], S.runs()["claude-sonnet-5.6 (thinking)"], "jev-1.16.0", "claude-sonnet-5.6 (thinking)")[6]
    a("## System One first, then reasoning\n\nLet Jev 1.16 answer everything, and send the %s it is least sure of to Claude Sonnet 5.6. Together they are **%.1f%% right, for $%.2f per 1,000**. Sonnet alone is %.1f%% right, for $%.2f. [Mix two models](%sleaderboard/#cascade)\n" % (P(c["sent_on"]), 100 * c["accuracy"], c["usd_per_1000"], 100 * B["claude-sonnet-5.6 (thinking)"]["accuracy"], B["claude-sonnet-5.6 (thinking)"]["usd_per_1000"], SITE))
    a("""## Score your model

```bash
git clone https://github.com/naturalintell/instinctbench && cd instinctbench && pip install -e .
python -m instinctbench export > items.jsonl
# answer every item, then:
python -m instinctbench card answers.jsonl --name my-model
```

Write one line per item, with a probability for every option:

```json
{"id": "auction_bid_to_cover-5ed773d8fb24", "probs": {"A": 0.03, "B": 0.05, "C": 0.9, "D": 0.02}, "ms": 71}
```

The report card gives accuracy, calibration, cost, results for each kind of decision, and the items the model got wrong with the evidence for each. An unanswered item counts as wrong.
""")
    a("""## For AI agents

Three small files answer most questions without loading the items. Each is JSON Lines and needs no login.

| To find out | Read |
|---|---|
| Can a System One model take this decision? | [`index/families.jsonl`](%(h)s/resolve/main/index/families.jsonl): match `decision` or `question`, then read `verdict` |
| Which model is best for it? | [`index/scores.jsonl`](%(h)s/resolve/main/index/scores.jsonl): filter on `family`, compare `accuracy_low` |
| Which System One model is best, and what does it cost? | [`index/leaderboard.jsonl`](%(h)s/resolve/main/index/leaderboard.jsonl) |
| What probability can I act on? | Run `python -m instinctbench threshold jev-1.16.0 claim_vs_prospectus --max-error 0.05` in the [repo](%(g)s) |

Follow these rules when you use or quote the benchmark:

1. Show a model only `state`, `question` and `options`. Never show it `label`, `label_origin` or `evidence`.
2. Do not train on `eval` or `real_errors`. `eval` is drawn from the `items` test split and `real_errors`.
3. Quote the interval. One kind has about 40 `eval` items, so its score can be off by 15 points either way.
4. Thresholds were measured with balanced answers. Check them on the user's own data before acting on them.
5. Drop rows where `family` is `pension_funding_status` from any commercial use.
""" % dict(h=HUB, g=GIT))
    a(details("Columns of a decision", "| Column | Meaning |\n|---|---|\n| `id` | unique name of the item |\n| `family`, `vertical`, `sector` | the kind of decision, its area and its sector |\n| `type` | `noul` (yes or no), `choice` (one of several) or `score` (ordered levels) |\n| `demand` | what the answer takes: " + "; ".join("`%s`: %s" % (k, d[0].lower() + d[1:-1]) for k, d in DEMANDS.items()) + " |\n| `state`, `question`, `options` | what the model sees; `options` is a JSON string, key to meaning |\n| `label` | the key of the right option |\n| `label_origin` | where the answer came from, see below |\n| `evidence` | JSON string: what the label was read from |\n| `split`, `group` | the split, and the source document or entity; a group is only ever in one split |\n| `source`, `source_id`, `source_url` | the source record |"))
    ORIG = {"publisher_field": ("Filled in by the publisher", "The tag a company put on a number in its filing"), "injected_error": ("Published values, kept or changed by code", "One figure in a fee table altered, or none"), "arithmetic": ("Worked out by code", "A ratio from two published amounts"), "later_record": ("Settled by a later record", "Whether the bank closed within two years")}; tot = sum(st["origins"].values())
    a("## Where the answers come from\n\nNo model wrote or chose any answer. An AI agent wrote the code that builds the items, and revised some kinds after reading items that models got wrong.\n\n| Origin | `label_origin` | Share | Example |\n|---|---|---|---|")
    for k, v in sorted(st["origins"].items(), key=lambda z: -z[1]): a("| %s | `%s` | %s | %s |" % (ORIG[k][0], k, P(v / tot), ORIG[k][1]))
    a("\n[Where the answers of every kind come from](%s/blob/main/docs/families.md)\n" % HUB)
    vert = {}
    for f in fam: vert.setdefault(f["vertical"], []).append(f)
    a("## What's inside\n\nThe finance records come from [Open Financial Data](https://huggingface.co/datasets/naturalinc/open-financial-data).%s\n" % (" The records of the other sectors were fetched from their publishers, and [every address, date and checksum](%s/tree/main/instinctbench/sectors) is kept." % GIT if len(sec) > 1 else ""))
    if len(sec) > 1: a("| Sector | Config | Areas | Kinds | Decisions | Publishers |\n|---|---|---|---|---|---|\n" + "\n".join("| %s | `%s` | %d | %d | %s | %d |" % (title(s), s, len({f["vertical"] for f in v}), len(v), n(sum(f["items"] for f in v)), len({L[x][0] for f in v for x in f["sources"]})) for s, v in sec.items()) + "\n")
    a(details("Decisions by area", "| Sector | Area | Kinds | Decisions |\n|---|---|---|---|\n" + "\n".join("| %s | %s | %d | %s |" % (title(sector_of(k)), area_name(k), len(v), n(sum(f["items"] for f in v))) for k, v in sorted(vert.items(), key=lambda z: -sum(f["items"] for f in z[1])))))
    a("## Next to other benchmarks\n\n" + compare.markdown(st, len(fam)))
    a("""## Know before you use it

- **Answers were balanced, then thinned.** Removing shared documents left some training sets uneven. Real work is far less balanced: errors are rare. Expect different error rates on your own data.
- **Publishers make mistakes too.** An answer is what the publisher filed, and a careful reader would sometimes disagree.
- **No expert panel has read it.** Code checked every item. The rule errors in `real_errors` were also reviewed by AI systems, and the AI agent that built the set read a sample of them, seeing the answers.
- **Some kinds need only a few lines of code.** They test whether a model can do it, not whether it should.
- **Models may have seen the records.** They are public, and mostly American and in English.
- **It names people.** Officials, authors, artists and people in the news keep their names, and so do entries on sanctions lists. Private people were taken out by code, with lists of American names, so rarer names and lone surnames remain. In three finance kinds about crimes and lawsuits, letters now stand for names. By our estimate from samples, a surname is still there in 2 to 5% of the items on press releases and 10 to 20% of those on SEC complaints. A person charged is presumed innocent. Do not use this to decide anything about a person.

[How it was built and how verdicts were set](@H/blob/main/docs/method.md)

## Licenses

Our questions, answers and results are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and the [code](@G) is Apache 2.0. Each source record keeps its publisher's terms.

**One kind is for non-commercial use only:** `pension_funding_status`, with credit to Public Plans Data. Leave it out of commercial work.

[Terms and credit for every source](@H/blob/main/docs/licences.md). See a license we got wrong? [Tell us](@H/discussions).

<sub>Contains public sector information licensed under the Open Government Licence v3.0, and Parliamentary information licensed under the Open Parliament Licence v3.0. No agency listed endorses this dataset.</sub>

## Citation

```bibtex
@misc{instinctbench,
  title  = {InstinctBench: an open benchmark of System One models},
  author = {{Natural Intelligence}},
  year   = {2026},
  url    = {https://huggingface.co/datasets/naturalinc/instinctbench}
}
```

A work of <a href="https://natural.inc">Natural Intelligence</a>: [website](https://natural.inc), [X](https://x.com/naturalintelinc), [GitHub](https://github.com/naturalintell), [Hugging Face](https://huggingface.co/naturalinc).
""".replace("@H", HUB).replace("@G", GIT))
    open("data/release/eval.yaml", "w").write(EVAL)
    os.makedirs("data/release/docs", exist_ok=True); back = "[← Back to the dataset card](%s)\n\n" % HUB; w = lambda p, s: (open("data/release/" + p, "w").write(s), print("data/release/" + p, len(s)))
    w("README.md", "\n".join(o))
    d = ["# Every kind of decision\n\n" + back + "The %d kinds, by area. The same table is in [`index/families.jsonl`](%s/resolve/main/index/families.jsonl), with more columns.\n\nThe simple baseline is the best of three: always giving the commonest answer, counting shared words, and a small classifier trained on the train split. Where it is near 100%%, a trained model can pass on surface patterns.\n" % (len(fam), HUB)]
    for k in sorted(vert, key=lambda k: (list(sec).index(sector_of(k)), k)): d.append("## %s: %s\n\n| Kind | The step it stands for | Decisions | Where the answer comes from | Off | On | Simple baseline |\n|---|---|---|---|---|---|---|\n" % (title(sector_of(k)), area_name(k)) + "\n".join("| `%s` | %s | %s | %s | %s | %s | %s |" % (f["family"], f["decision"], n(f["items"]), f["label_source"].replace("|", "/"), P(f[off]), P(f[on]), P(f["cheap_baseline"]) if f["cheap_baseline"] is not None else "-") for f in vert[k]) + "\n")
    w("docs/families.md", "\n".join(d))
    w("docs/licences.md", ("# Licenses\n\n" + back + "InstinctBench is free and open source. The code is Apache 2.0, and the questions, labels and model results are CC BY 4.0. The rights in each source record stay with its publisher. The finance rows come from [naturalinc/open-financial-data](https://huggingface.co/datasets/naturalinc/open-financial-data) at one pinned revision, and those of the other sectors from the publishers named below. Values were changed only where `label_origin` is `injected_error`, and numbers may be reprinted in another format.\n\nOne kind, `pension_funding_status`, may be used for non-commercial purposes only, with credit to Public Plans Data. @ALIKECorrections to any license are welcome: [open a discussion](%s/discussions).\n\n| Source | Publisher | Terms |\n|---|---|---|\n" % HUB + "\n".join("| `%s` | %s | [%s](%s) |" % (s, *L[s]) for s in src) + "\n\n" + notices({s: L[s] for s in src}) + "\n").replace("@ALIKE", alike(fam, L)))
    w("docs/method.md", "# Method\n\n" + back + (METHOD % (max(f["items_compared"] for f in fam), n(st["eval_items"]), compare.markdown(st, len(fam))) + sector_limits(fam)).replace("@REFUSED", str(sum("error" in r for r in S.runs()["gpt-6-luna (one step)"].values()))).replace("@HURTS", "%d kinds" % len(by("reasoning hurts")) if by("reasoning hurts") else "no family"))
if __name__ == "__main__": main()
