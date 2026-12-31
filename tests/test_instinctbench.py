"""python -m unittest  -- no network, no model calls. The release checks need data/release (python -m instinctbench.build, then finalize)."""
import json, os, random, re, unittest
from instinctbench import families  # noqa: F401
from instinctbench.core import DEMANDS, FAMILIES, NUM, ORIGINS, VAL, clean, split_of, swap_number
from instinctbench import score as S
def rec(c, ok, k="yes"): return {"conf": c, "ok": ok, "label": k, "answer": k if ok else "no", "probs": {k: c if ok else 1 - c, "no": 1 - c if ok else c}}
class Core(unittest.TestCase):
    def test_families(self):
        self.assertGreaterEqual(len(FAMILIES), 50); self.assertGreaterEqual(len({f.vertical for f in FAMILIES.values()}), 24)
        for f in FAMILIES.values(): self.assertIn(f.origin, ORIGINS); self.assertIn(f.demand, DEMANDS); self.assertTrue(f.label_source and f.question and f.decision, f.name)
    def test_split_is_stable(self): self.assertEqual([split_of(str(i)) for i in range(50)], [split_of(str(i)) for i in range(50)])
    def test_html_codes_are_not_numbers(self): self.assertEqual(clean("the fund&#8217;s 5&nbsp;days"), "the fund\u2019s 5 days")
    def test_numbers(self):
        self.assertEqual([m.group() for m in NUM.finditer("(3) On 5 May it paid $2,000.")], ["5", "$2,000"]); self.assertEqual(VAL("$5.00"), VAL("$5"))
class Sectors(unittest.TestCase):
    def test_names_after_a_title_are_seen(self):
        from instinctbench.private import titled
        for s in ("conducted by Dr. Miller in 2009", "PI: Smith, Mary J Project", "Mr New complained to the station", "Prof. de Jong agreed"): self.assertTrue(titled(s), s)
        for s in ("Thank you Mr Speaker", "sent to the Dr. The knee was bruised", "a Dr. Pepper bottle", "with improved A1C. One study"): self.assertFalse(titled(s), s)
    def test_every_family_has_a_sector_and_declared_sources(self):
        from instinctbench.sources import SECTORS, SOURCES, area_name, licences, sector_of
        L = licences()
        for f in FAMILIES.values():
            s = sector_of(f.vertical); self.assertTrue(area_name(f.vertical), f.name)
            if ".sectors." in f.fn.__module__: self.assertIn(s, SECTORS, f.name); self.assertEqual(f.fn.__module__.split(".")[-1], s.replace("-", "_"), "%s stands in another sector's file" % f.name); [self.assertIn(t, SOURCES, f.name) for t in f.tables]
            [self.assertIn(t, L, f.name) for t in f.tables]
    def test_licences_allow_reuse(self):
        from instinctbench.check import bad_licence
        from instinctbench.sources import SOURCES
        for s in SOURCES.values(): self.assertFalse(bad_licence(s.licence), s.key); self.assertTrue(s.licence_url.startswith("http") and s.home.startswith("http"), s.key)
    def test_a_licence_that_forbids_use_is_caught(self):
        from instinctbench.check import bad_licence
        for s in ("CC BY-NC 4.0", "for non-commercial purposes only", "CC BY-ND 4.0", "licence not stated", "commercial use forbidden, non-commercial use allowed"): self.assertTrue(bad_licence(s), s)
        for s in ("CC BY 4.0", "may be reproduced for non-commercial and commercial purposes", "free for commercial and non-commercial use"): self.assertFalse(bad_licence(s), s)
    def test_credit_a_licence_asks_for_is_printed(self):
        from instinctbench.datacard import NOTICES, notices
        from instinctbench.sources import SOURCES
        for x in SOURCES.values():
            if re.search(r"(?i)copyright notice|acknowledg|CVE terms|Government Licence - |NLOD|CC BY(?!-SA)|Licence Ouverte|Apache|rxnorm|(?<!no )attribution", x.licence): self.assertNotEqual(notices({x.key: (x.publisher, x.licence, x.licence_url)}), NOTICES, x.key)
    def test_share_alike_kinds_are_named(self):
        from instinctbench.datacard import alike
        L = {"a": ["x", "CC BY-SA 4.0 (older posts: CC BY-SA 2.5 or 3.0)", "u"], "b": ["y", "CC BY 4.0", "u"]}; t = alike([{"family": "from_posts", "sources": ["a"]}, {"family": "other", "sources": ["b"]}], L)
        self.assertIn("`from_posts`", t); self.assertNotIn("`other`", t); self.assertEqual(alike([{"family": "other", "sources": ["b"]}], L), "")
    def test_fetching_names_no_person(self):
        from instinctbench.sources import AGENT
        self.assertNotIn("@", AGENT)
class Score(unittest.TestCase):
    def test_wilson(self): a, b = S.wilson(38, 40); self.assertAlmostEqual(a, .835, 2); self.assertAlmostEqual(b, .986, 2)
    def test_perfect_calibration(self): self.assertAlmostEqual(S.ece([rec(.8, i < 8) for i in range(10)]), 0, 6)
    def test_auroc(self): self.assertEqual(S.auroc([rec(.9, True), rec(.6, False)]), 1.0); self.assertEqual(S.auroc([rec(.7, True), rec(.7, False)]), .5)
    def test_threshold_never_splits_a_tie(self): self.assertIsNone(S.threshold([rec(.9, i > 0) for i in range(10)], .05)); t = S.threshold([rec(.9, True)] * 9 + [rec(.6, False)], .05); self.assertEqual((t["threshold"], t["coverage"]), (.9, .9))
    def test_exact_bound(self): self.assertAlmostEqual(S.upper_bound(0, 59), .0495, 3); self.assertAlmostEqual(S.upper_bound(0, 40), .0722, 3); self.assertEqual(S.upper_bound(3, 3), 1.0)
    def test_a_threshold_is_judged_on_other_items(self):
        fit = [rec(.95, True)] * 200 + [rec(.6, False)] * 50
        self.assertEqual(S.tested(fit, [rec(.96, True)] * 100, .05)["verdict"], "holds"); self.assertEqual(S.tested(fit, [rec(.96, i % 2 == 0) for i in range(100)], .05)["verdict"], "breaks"); self.assertEqual(S.tested(fit, [rec(.96, True)] * 40, .05)["verdict"], "not shown")
        self.assertEqual(S.tested([rec(.9, False)] * 60, [rec(.9, True)] * 60, .05)["verdict"], "no safe threshold")
    def test_signflip(self): self.assertEqual(S.signflip([], "a"), 1.0); self.assertLess(S.signflip([1] * 12, "a"), .001); self.assertGreater(S.signflip([1, -1] * 20, "a"), .5)
@unittest.skipUnless(os.path.exists("data/release/items"), "no local build")
class Models(unittest.TestCase):
    def test_a_scale_is_sent_in_its_own_order(self):
        import httpx
        from instinctbench.models import call
        it = {"type": "score", "state": "s", "question": "q", "options": '{"less": "Less", "same": "The same", "more": "More"}'}; seen = []
        def answer(r):
            b = json.loads(r.content); q = b["questions"]; q = q[0] if isinstance(q, list) else q["q"]; seen.append(q.get("criteria") or [x["description"] for x in q["levels"]]); u = {"input_tokens": 1}
            return httpx.Response(200, json={"usage": u, "answers": {"q": {"probabilities": {"0": .1, "1": .2, "2": .7}}}} if "typesafe" in str(r.url) else {"usage": u, "answers": [{"type": "score", "probabilities": [{"value": i, "probability": p} for i, p in enumerate((.1, .2, .7))]}]})
        with httpx.Client(transport=httpx.MockTransport(answer)) as cl:
            for m in ("jev-1.16.0", "gpt-6-luna (one step)"): self.assertEqual(call(cl, m, it, "k")["probs"], {"less": .1, "same": .2, "more": .7})
        self.assertEqual(seen, [["Less", "The same", "More"]] * 2)
import glob
FULL = unittest.skipUnless(glob.glob("data/release/items/test/*.parquet"), "needs the full data in data/release")
class Release(unittest.TestCase):
    def test_stats(self):
        s = json.load(open("data/release_stats.json")); self.assertGreater(s["items"], 1_000_000); self.assertFalse(any(s["checks"].values()))
    @FULL
    def test_sources_have_licences(self):
        import duckdb
        from instinctbench.sources import licences
        L = licences(); self.assertEqual([], [x for (s,) in duckdb.execute("select distinct source from read_parquet(['data/release/items/*/*.parquet','data/release/real_errors/test/*.parquet'])").fetchall() for x in s.split(",") if x not in L])
    def test_prompt_never_shows_evidence_or_label_field(self):
        from instinctbench.models import prompt
        from instinctbench.run import load
        for x in random.Random(0).sample(load(), 200): p = prompt(x); self.assertNotIn("label_origin", p); self.assertNotIn(x["evidence"], p) if len(x["evidence"]) > 12 else None
    @FULL
    def test_injected_errors_change_the_value(self):
        import duckdb
        for f, e in duckdb.execute("select family,evidence from 'data/release/items/test/*.parquet' where family like 'claim_vs%' and label='no'").fetchall(): e = json.loads(e); self.assertNotEqual(e["published"], e["shown"], f)

class Pages(unittest.TestCase):
    def test_every_link_on_the_site_leads_somewhere(self):
        import contextlib, io, re, tempfile
        from pathlib import Path
        from instinctbench import page
        with tempfile.TemporaryDirectory() as t:
            with contextlib.redirect_stdout(io.StringIO()): page.main(t + "/site")
            root = Path(t, "site").resolve(); pages = sorted(root.rglob("*.html")); ids = {p: set(re.findall(r'\bid="([^"]+)"', p.read_text())) for p in pages}; self.assertGreater(len(pages), 100)
            for p in pages:
                h = p.read_text(); self.assertEqual(h.count("<h1"), 1, p); self.assertIsNone(re.search(r"\[\[[a-z-]+\]\]", h), p)
                for u in set(re.findall(r'(?:href|src)="([^"]+)"', h)):
                    if re.match(r"[a-z]+:", u): continue
                    path, _, mark = u.partition("#"); q = (p.parent / path.partition("?")[0]).resolve() if path else p; q = q / "index.html" if q.is_dir() else q
                    self.assertTrue(q.exists(), "%s links to %s" % (p.name, u))
                    if mark: self.assertIn(mark, ids[q], "%s links to %s" % (p.name, u))
    def test_readme_shows_the_leaderboard_as_it_is(self):
        import re
        from instinctbench.names import model
        board = {model(m["model"]): m for m in map(json.loads, open("data/release/index/leaderboard.jsonl"))}
        rows = re.findall(r"^\| (.+?) \| \*\*([\d.]+)%\*\* \(([\d.]+) to ([\d.]+)\) \| (-|[\d,]+)(?: ms)? \| (?:-|\$([\d.]+)) \|$", open("README.md").read(), re.M); self.assertEqual(sorted(r[0] for r in rows), sorted(board))      # every model, once
        for name, a, lo, hi, ms, usd in rows:
            m = board[name]; self.assertEqual([a, lo, hi, ms], ["%.1f" % (100 * m["accuracy"]), "%.1f" % (100 * m["accuracy_low"]), "%.1f" % (100 * m["accuracy_high"]), format(m["median_ms"], ",") if m["median_ms"] else "-"], name)
            if m["usd_per_1000"] is None: self.assertEqual(usd, "")
            else: self.assertAlmostEqual(float(usd), m["usd_per_1000"], delta=.0051 if float(usd) >= .1 else .00051)

if __name__ == "__main__": unittest.main()
