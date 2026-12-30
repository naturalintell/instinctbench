"""python -m unittest  -- no network, no model calls. The release checks need data/release (python -m instinctbench.build, then finalize)."""
import json, os, random, unittest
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
class Score(unittest.TestCase):
    def test_wilson(self): a, b = S.wilson(38, 40); self.assertAlmostEqual(a, .835, 2); self.assertAlmostEqual(b, .986, 2)
    def test_perfect_calibration(self): self.assertAlmostEqual(S.ece([rec(.8, i < 8) for i in range(10)]), 0, 6)
    def test_auroc(self): self.assertEqual(S.auroc([rec(.9, True), rec(.6, False)]), 1.0); self.assertEqual(S.auroc([rec(.7, True), rec(.7, False)]), .5)
    def test_threshold_never_splits_a_tie(self): self.assertIsNone(S.threshold([rec(.9, i > 0) for i in range(10)], .05)); t = S.threshold([rec(.9, True)] * 9 + [rec(.6, False)], .05); self.assertEqual((t["threshold"], t["coverage"]), (.9, .9))
    def test_signflip(self): self.assertEqual(S.signflip([], "a"), 1.0); self.assertLess(S.signflip([1] * 12, "a"), .001); self.assertGreater(S.signflip([1, -1] * 20, "a"), .5)
@unittest.skipUnless(os.path.exists("data/release/items"), "no local build")
class Release(unittest.TestCase):
    def test_stats(self):
        s = json.load(open("data/release_stats.json")); self.assertGreater(s["items"], 1_000_000); self.assertFalse(any(s["checks"].values()))
    def test_sources_have_licences(self):
        import duckdb
        L = json.load(open("instinctbench/licences.json")); self.assertEqual([], [x for (s,) in duckdb.execute("select distinct source from read_parquet(['data/release/items/*/*.parquet','data/release/real_errors/test/*.parquet'])").fetchall() for x in s.split(",") if x not in L])
    def test_prompt_never_shows_evidence_or_label_field(self):
        from instinctbench.models import prompt
        from instinctbench.run import load
        for x in random.Random(0).sample(load(), 200): p = prompt(x); self.assertNotIn("label_origin", p); self.assertNotIn(x["evidence"], p) if len(x["evidence"]) > 12 else None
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
        rows = re.findall(r"^\| (.+?) \| \*\*([\d.]+)%\*\* \(([\d.]+) to ([\d.]+)\) \| ([\d,]+) ms \| \$([\d.]+) \|$", open("README.md").read(), re.M); self.assertGreater(len(rows), 4)
        for name, a, lo, hi, ms, usd in rows:
            m = board[name]; self.assertEqual([a, lo, hi, ms], ["%.1f" % (100 * m["accuracy"]), "%.1f" % (100 * m["accuracy_low"]), "%.1f" % (100 * m["accuracy_high"]), format(m["median_ms"], ",")], name); self.assertAlmostEqual(float(usd), m["usd_per_1000"], delta=.0051 if float(usd) >= .1 else .00051)

if __name__ == "__main__": unittest.main()
