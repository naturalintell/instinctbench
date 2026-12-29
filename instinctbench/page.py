"""Writes the results into the page's HTML, so that search engines and AI readers that do not run JavaScript see them.
app.js then draws the same facts as charts. Everything comes from site/data/main.json. Used by scripts/natural_inc.py."""
import html, json, re
from . import compare
HUB = "https://huggingface.co/datasets/naturalinc/instinctbench"; GIT = "https://github.com/naturalintell/instinctbench"; URL = "https://natural.inc/instinctbench/"
E = lambda s: html.escape(str(s)); P = lambda x, d=0: "%.*f%%" % (d, 100 * x); N = lambda x: format(x, ",")
def nice(s):
    s = s.replace("_", " "); s = s[0].upper() + s[1:]
    s = re.sub(r"\b(cot|lei|sec|cfr|xbrl|doj|fcm|bdc|sba|mp)\b", lambda m: m.group().upper(), s, flags=re.I); return re.sub(r"\bfed\b", "Fed", s)
KINDS = [("compute", "Arithmetic or a multi-step rule"), ("verify", "Checking a statement against its source"), ("classify", "Placing it in the publisher’s category"), ("match", "Telling near-identical names or terms apart"), ("read", "Finding what the text says"), ("forecast", "Predicting what happened later")]
ORIGINS = {"publisher_field": "A field the publisher filled in: an XBRL tag, a statutory code, a form field.", "injected_error": "Code changed one recorded value in a published text, or left it as it was.", "arithmetic": "Code worked it out from the content shown, under the rule in the question.", "later_record": "A later record settled it: a bank closing, a loan written off, a changed figure in a later filing."}
def fill(h):
    D = json.load(open("site/data/main.json")); st, F = D["stats"], D["families"]; Ms = sorted(D["models"], key=lambda m: -m["accuracy"]); total = st["items"] + st["real_errors"]
    def put(ident, inner):
        nonlocal h; pat = r'(<(\w+)[^>]*\bid="%s"[^>]*>)(</\2>)' % ident; assert len(re.findall(pat, h)) == 1, ident; h = re.sub(pat, lambda m: m.group(1) + inner + m.group(3), h)
    def mark(name, inner):
        nonlocal h; c = "<!--%s-->" % name; assert h.count(c) == 1, name; h = h.replace(c, inner)
    count = lambda v: sum(f["verdict"] == v for f in F); avg = lambda k, z: sum(f[z] for f in F if f["demand"] == k) / sum(f["demand"] == k for f in F)
    put("lead", "In %d of %d kinds of finance and regulatory decision, reasoning first makes a model clearly more accurate. Most of those take arithmetic, where it lifts accuracy from %s to %s. For sorting things into categories it adds little: %s to %s." % (count("reasoning pays"), len(F), P(avg("compute", "fast")), P(avg("compute", "slow")), P(avg("classify", "fast")), P(avg("classify", "slow"))))
    put("figures", "".join("<div><dt>%s</dt><dd>%s</dd></div>" % (k, N(v)) for k, v in (("Decisions", total), ("Kinds", len(F)), ("Areas of finance", st["verticals"]), ("Models scored", len(Ms)))))
    put("gapnote", "Two models, Claude Haiku 5.5 and GPT-6 Luna, answered the same items both ways, up to %d per family. A family high above the diagonal gains from reasoning. Choose a dot to read its items." % max(f["n"] for f in F))
    put("kinds", "".join('<div class="kind"><span>%s (%d)</span><span></span><span>%s to %s</span></div>' % (t, sum(f["demand"] == k for f in F), P(avg(k, "fast")), P(avg(k, "slow"))) for k, t in KINDS))
    put("boardnote", "%s test items from %d families, with the 95%% interval. Jev 1.16 is shown at its introductory price, which doubles on 1 January 2027." % (N(st["eval_items"]), len(F)))
    put("bh", "<tr><th>Model</th><th>Mode</th><th>Right</th><th>95% interval</th><th>Code can act on, at 5% wrong</th><th>Calibration error</th><th>Median response</th><th>Per 1,000 decisions</th></tr>")
    put("bb", "".join('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s to %s</td><td>%s</td><td>%.3f</td><td>%d ms</td><td>$%.3f</td></tr>' % (E(m["name"]), "fast" if m["mode"] == "fast" else "reasons first", P(m["accuracy"], 1), P(m["ci"][0], 1), P(m["ci"][1], 1), P(m["cover_5"]), m["ece"], round(m["p50_ms"]), m["usd_per_1000"]) for m in Ms))
    said = lambda m: sum(z["n"] * z["conf"] for z in m["calibration"]) / sum(z["n"] for z in m["calibration"])
    put("ch", "<tr><th>Rank</th><th>Model</th><th>Average probability</th><th>Right</th><th>Calibration error</th></tr>")
    put("cb", "".join('<tr><td>%d</td><td>%s</td><td>%s</td><td>%s</td><td>%.3f</td></tr>' % (i, E(m["name"]), P(said(m)), P(m["accuracy"]), m["ece"]) for i, m in enumerate(sorted(Ms, key=lambda m: m["ece"]), 1)))
    put("orig", "".join('<tr><td>%s</td><td class="n">%s</td></tr>' % (t, N(st["origins"][k])) for k, t in ORIGINS.items()))
    put("real", "%s items from %s documents and entities, across %d areas of finance and regulation. %s of them test published records that do not add up or misstate a rule, with correct records as controls. Those were checked by code, and in part by AI reviewers. No panel of experts has read them." % (N(total), N(st["source_documents"]), st["verticals"], N(st["real_errors"])))
    put("sources", "".join('<li>%s (%s): <a href="%s" rel="noopener">%s</a></li>' % (E(w), E(i.replace("-", " ")), E(u), E(t)) for i, w, t, u in D["sources"]))
    order = ["reasoning pays", "fast is enough", "hard for both", "no clear gap"]; rows = sorted(F, key=lambda f: (order.index(f["verdict"]), -f["gap"]))
    mark("kinds-table", '<details class="sources"><summary>All %d kinds as a table</summary><div class="scroll"><table><thead><tr><th>Kind</th><th>The step it stands for</th><th>Verdict</th><th class="n">Reasoning off</th><th class="n">Reasoning on</th></tr></thead><tbody>%s</tbody></table></div></details>' % (len(F), "".join('<tr><td>%s</td><td>%s</td><td>%s</td><td class="n">%s</td><td class="n">%s</td></tr>' % (E(nice(f["id"])), E(f["decision"]), nice(f["verdict"]), P(f["fast"]), P(f["slow"])) for f in rows)))
    me = compare.ours(st, len(F)); link = lambda r: '<a href="%s" rel="noopener">%s</a>' % (E(r[1]), E(r[0])) if r[1] else "<b>%s</b>" % E(r[0])
    mark("compare", '<div class="scroll"><table><thead><tr><th>Benchmark</th><th>Released size</th><th>Covers</th></tr></thead><tbody>%s</tbody></table></div>\n        <p style="margin-top:18px">%s</p>\n        <p>%s</p>' % ("".join("<tr><td>%s</td><td>%s</td><td>%s</td></tr>" % (link(r), E(r[2]), E(r[3])) for r in [me] + compare.ROWS), E(compare.basis(st)), E(compare.ARENA)))
    return h
def dataset_markup(description):
    """schema.org/Dataset, which Google Dataset Search reads."""
    st = json.load(open("site/data/main.json"))["stats"]; org = {"@type": "Organization", "name": "Natural Intelligence", "url": "https://natural.inc/"}
    d = {"@context": "https://schema.org", "@type": "Dataset", "name": "InstinctBench", "alternateName": "InstinctBench: a benchmark of System One models for finance", "description": description + " It shows how often fast models such as Jev are right on finance and compliance decisions, and where reasoning helps a model. No expert panel has read the items.",
         "url": URL, "sameAs": [HUB, GIT], "creator": org, "publisher": org, "datePublished": "2026-12-27", "dateModified": "2026-12-28", "version": "0.2.0", "isAccessibleForFree": True, "inLanguage": "en", "license": HUB + "/blob/main/docs/licences.md",
         "keywords": ["System One models", "decision models", "Jev", "finance benchmark", "regulation", "compliance", "calibration", "LLM evaluation"], "isBasedOn": "https://natural.inc/open-financial-data/",
         "variableMeasured": ["accuracy", "calibration error", "share of answers safe to act on at 5% error", "response time", "price per 1,000 decisions"], "size": "%s decisions" % N(st["items"] + st["real_errors"]),
         "includedInDataCatalog": {"@type": "DataCatalog", "name": "Hugging Face", "url": "https://huggingface.co/datasets"},
         "distribution": [{"@type": "DataDownload", "name": "Evaluation set", "encodingFormat": "application/vnd.apache.parquet", "contentUrl": HUB + "/resolve/main/eval/test.parquet"}, {"@type": "DataDownload", "name": "Leaderboard", "encodingFormat": "application/jsonl", "contentUrl": HUB + "/resolve/main/index/leaderboard.jsonl"}]}
    return '    <script type="application/ld+json">%s</script>' % json.dumps(d, ensure_ascii=False).replace("</", "<\\/")
