"""Independent reader of the released files. Does not import anything from the benchmark's own code."""
import json, os, glob
import duckdb
BENCH = os.environ.get("BENCH") or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."))   # this repo, with data/release filled from Hugging Face
REL = BENCH + "/data/release"
OLD = os.environ.get("BENCH_OLD", "")   # a copy of version 0.1.0, for the scripts that compare the two
ONESTEP = BENCH + "/results/wide/gpt-6-luna-one-step.jsonl"
con = duckdb.connect()
def q(s): return con.execute(s).fetchall()
def eval_items():
    cur = con.execute(f"select * from '{REL}/eval/test.parquet'"); n = [d[0] for d in cur.description]
    return {r[0]: dict(zip(n, r)) for r in cur.fetchall()}
def test_ids():
    return {i for (i,) in q(f"select id from '{REL}/items/test/part-0.parquet' union all select id from '{REL}/real_errors/test/part-0.parquet'")}
def answers(path, keep):
    """Last successful record per id; a failure only if nothing succeeded. No confidence repair here."""
    out = {}
    for l in open(path):
        r = json.loads(l)
        if r["id"] not in keep: continue
        if "error" in r and "error" not in out.get(r["id"], {"error": 1}): continue
        out[r["id"]] = r
    return out
LEADER = {"claude-sonnet-5.6-thinking":(2,10),"gpt-6.2-sol-reasoning-high":(2,10),"gpt-6.2-sol-reasoning-medium":(2,10),"gpt-6-luna-reasoning":(.1,.5),"claude-haiku-5.5-thinking":(.1,.5),"jev-1.16.0":(.021,0),"gpt-6-luna-no-reasoning":(.1,.5),"gemini-3.5-flash-lite-minimal":(.3,2.5),"jev-1.14.0":(.042,0),"claude-haiku-5.5-no-thinking":(.1,.5),"jev-1.13.0":(.042,0),"grok-4.3-no-reasoning":(1.25,2.5)}
OPEN = ["nemotron-3.5-decision-8b","d3-flash","kev-4b","laya"]
def leaderboard():
    ev = eval_items(); R = {m: answers(f"{BENCH}/results/runs/{m}.jsonl", ev) for m in LEADER}
    R.update({m: answers(f"{BENCH}/results/open/{m}.jsonl", ev) for m in OPEN}); return ev, R
def wide():
    t = test_ids(); return {os.path.basename(p)[:-6]: answers(p, t) for p in glob.glob(BENCH + "/results/wide/*.jsonl") if p != ONESTEP}   # one-step Luna is read on its own
def ok(r): return "probs" in r and r["answer"] == r["label"]
def conf(r, flip=True):
    """Probability on the stated answer. flip=True reproduces the benchmark's repair of below-chance statements."""
    p = r["probs"][r["answer"]]; return 1 - p if flip and p < 1 / len(r["probs"]) else p
