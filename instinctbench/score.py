"""Metrics. Every number on the leaderboard and in a report card comes from here."""
import json, math, os, random
from collections import defaultdict
from .models import ALL, M, OPEN
from .run import slug

def wilson(k, n, z=1.96):
    if not n: return (0.0, 1.0)
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); s = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (max(0.0, (c - s) / d), min(1.0, (c + s) / d))

def read(path):
    """Answers file -> {id: record}. The last good answer to an item wins; an item with only failures stays a failure."""
    out = {}
    for l in open(path):
        r = json.loads(l)
        if "error" in r and r["id"] in out: continue
        r["ok"] = "probs" in r and r["answer"] == r["label"]
        if "probs" in r and r["probs"][r["answer"]] < 1 / len(r["probs"]):
            # The model named an answer and gave it less than chance: it stated the probability of the other side. The named answer counts.
            p = 1 - r["probs"][r["answer"]]; r["probs"] = {k: p if k == r["answer"] else (1 - p) / (len(r["probs"]) - 1) for k in r["probs"]}; r["flipped"] = True
        r["conf"] = r["probs"][r["answer"]] if "probs" in r else 0.0; out[r["id"]] = r
    return out

def pct(v, q): v = sorted(v); return v[min(len(v) - 1, int(q * len(v)))] if v else None

def bins(rs, n=10):
    b = [[] for _ in range(n)]
    for r in rs: b[min(n - 1, int(r["conf"] * n))].append(r)
    return [{"lo": i / n, "n": len(x), "conf": sum(r["conf"] for r in x) / len(x), "acc": sum(r["ok"] for r in x) / len(x)} for i, x in enumerate(b) if x]

def ece(rs):
    return sum(b["n"] * abs(b["conf"] - b["acc"]) for b in bins(rs)) / len(rs) if rs else None

def brier(rs):
    return sum(sum((p - (k == r["label"])) ** 2 for k, p in r["probs"].items()) for r in rs) / len(rs) if rs else None

def auroc(rs):
    """Does the model's own probability rank its right answers above its wrong ones? 0.5 is no better than chance."""
    a = sorted(rs, key=lambda r: r["conf"]); pos = sum(r["ok"] for r in a); neg = len(a) - pos
    if not pos or not neg: return None
    i = 0; s = 0.0
    while i < len(a):
        j = i
        while j < len(a) and a[j]["conf"] == a[i]["conf"]: j += 1
        s += sum(r["ok"] for r in a[i:j]) * (i + j + 1) / 2; i = j
    return (s - pos * (pos + 1) / 2) / (pos * neg)

def threshold(rs, max_error, upper=False):
    """Lowest probability at which code can act and keep the error rate of the accepted answers within max_error.
    upper=True asks for the 95% upper bound of the error rate, not the observed rate, to be within it."""
    a = sorted(rs, key=lambda r: -r["conf"]); best = None; w = 0
    for i, r in enumerate(a, 1):
        w += not r["ok"]
        if i < len(a) and a[i]["conf"] == r["conf"]: continue
        if (wilson(w, i)[1] if upper else w / i) <= max_error: best = {"threshold": r["conf"], "coverage": i / len(a), "error": w / i, "error_high": wilson(w, i)[1], "accepted": i, "of": len(a)}
    return best

def tested(fit, test, max_error, delta=.05):
    """Choose the threshold on one set of answers and test it on another, so that the reported error was not used for the choice.
    fit: candidates, most cautious last. The lowest one whose 95% upper bound on the fit set is within max_error is tried first; with no such
    threshold there, the lowest whose observed error is. The verdict comes only from `test`: "holds" when the upper bound (exact, one-sided,
    1 - delta) is within max_error, "breaks" when the lower bound is above it, otherwise "not shown", with the answers still needed."""
    t = threshold(fit, max_error, upper=True) or threshold(fit, max_error)
    if not t: return {"threshold": None, "verdict": "no safe threshold", "fit_items": len(fit), "test_items": len(test)}
    a = [r for r in test if r["conf"] >= t["threshold"]]; w = sum(not r["ok"] for r in a); n = len(a); hi = upper_bound(w, n, delta); lo = 1 - upper_bound(n - w, n, delta) if n else 0.0
    return {"threshold": t["threshold"], "fit_items": len(fit), "test_items": len(test), "accepted": n, "coverage": n / len(test) if test else 0.0, "wrong": w, "error": w / n if n else None, "error_high": hi, "verdict": "holds" if hi <= max_error else "breaks" if lo > max_error else "not shown"}

def upper_bound(k, n, delta=.05):
    """Exact (Clopper-Pearson) one-sided upper bound for a share, by bisection on the binomial tail."""
    if not n or k >= n: return 1.0
    def tail(p): return sum(math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) + i * math.log(p) + (n - i) * math.log1p(-p)) for i in range(k + 1))
    lo, hi = k / n, 1.0
    for _ in range(60):
        m = (lo + hi) / 2
        if 0 < m < 1 and tail(m) > delta: lo = m
        else: hi = m
    return hi

def summary(rs, model=None):
    good = [r for r in rs if "probs" in r]; n = len(rs); k = sum(r["ok"] for r in rs); lat = [r["ms"] for r in good if "ms" in r]
    s = {"n": n, "failed": n - len(good), "accuracy": k / n if n else None, "ci": wilson(k, n), "brier": brier(good), "ece": ece(good), "auroc": auroc(good), "p50_ms": pct(lat, .5), "p95_ms": pct(lat, .95), "timed": len(lat)}
    if model in M: pin, pout = M[model][4:]; s["usd_per_1000"] = 1000 * sum(r.get("tin", 0) * pin + r.get("tout", 0) * pout for r in good) / 1e6 / max(1, len(good)); s["tokens_out"] = sum(r.get("tout", 0) for r in good) / max(1, len(good))
    if model in OPEN: s.update(usd_per_1000=None, p50_ms=None, p95_ms=None, timed=0)
    for e in (.01, .05, .1): t = threshold(rs, e); s["cover_%d" % round(e * 100)] = t["coverage"] if t else 0.0
    return s

def cascade(F, L, f, s, points=21):
    """Ask the fast model first; send the answers it is least sure of to the slow model. Accuracy and cost for each share sent on."""
    pf, ps = ALL[f][4:], ALL[s][4:]; c = lambda r, p: (r.get("tin", 0) * p[0] + r.get("tout", 0) * p[1]) / 1e6; I = sorted(set(F) & set(L), key=lambda i: (F[i]["conf"], i)); n = len(I); base = sum(c(F[i], pf) for i in I); out = []
    for k in range(points):
        m = round(n * k / (points - 1)); up = I[:m]
        out.append({"sent_on": m / n, "below": F[I[m]]["conf"] if m < n else 1.0, "accuracy": (sum(L[i]["ok"] for i in up) + sum(F[i]["ok"] for i in I[m:])) / n, "usd_per_1000": 1000 * ((base if m < n else 0) + sum(c(L[i], ps) for i in up)) / n})
    return out

def by_family(rs):
    d = defaultdict(list)
    for r in rs: d[r["family"]].append(r)
    return d

def by_sector(rs):
    from .core import FAMILIES
    from .sources import sector_of
    d = defaultdict(list)
    for r in rs: d[sector_of(FAMILIES[r["family"]].vertical)].append(r)
    return d

PAIRS = [("claude-haiku-5.5 (no thinking)", "claude-haiku-5.5 (thinking)"), ("gpt-6-luna (no reasoning)", "gpt-6-luna (reasoning)")]
def signflip(d, key, B=4000):
    """Two-sided paired test on per-item differences; the item is the unit, so two model pairs on one item count once."""
    d = [x for x in d if x]; obs = abs(sum(d)); r = random.Random(key)
    if not d: return 1.0
    if len(d) <= 14: return sum(abs(sum(x if m >> i & 1 else -x for i, x in enumerate(d))) >= obs - 1e-9 for m in range(1 << len(d))) / (1 << len(d))
    return (1 + sum(abs(sum(x if r.random() < .5 else -x for x in d)) >= obs - 1e-9 for _ in range(B))) / (B + 1)

def gaps(R=None):
    """System 1 vs System 2, per family: the same two models with reasoning off and on, on the same items."""
    W = {m: "results/wide/%s.jsonl" % slug(m) for p in PAIRS for m in p}; out = {}; fam = defaultdict(list)
    if all(map(os.path.exists, W.values())): ids = current(wide=True); R = {m: {i: r for i, r in read(p).items() if i in ids} for m, p in W.items()}   # more items per family than the leaderboard
    R = R or runs()
    ids = set.intersection(*[set(R[m]) for p in PAIRS for m in p])
    for i in ids: fam[R[PAIRS[0][0]][i]["family"]].append(i)
    for f, I in sorted(fam.items()):
        d = [sum(R[s][i]["ok"] - R[q][i]["ok"] for q, s in PAIRS) / len(PAIRS) for i in sorted(I)]; n = len(I); m = sum(d) / n; sd = math.sqrt(sum((x - m) ** 2 for x in d) / max(1, n - 1) / n)
        out[f] = {"n": n, "fast": sum(R[q][i]["ok"] for q, _ in PAIRS for i in I) / n / len(PAIRS), "slow": sum(R[s][i]["ok"] for _, s in PAIRS for i in I) / n / len(PAIRS), "gap": m, "ci": (m - 1.96 * sd, m + 1.96 * sd), "p": signflip(d, f)}
    o = sorted(out, key=lambda f: out[f]["p"]); q = 1.0
    for i, f in reversed(list(enumerate(o, 1))): q = min(q, out[f]["p"] * len(o) / i); out[f]["q"] = q
    for f, g in out.items():        # rules fixed before the results were read
        g["verdict"] = "reasoning pays" if g["gap"] >= .1 and g["q"] < .05 else "reasoning hurts" if g["gap"] <= -.1 and g["q"] < .05 else "fast is enough" if g["fast"] >= .9 else "hard for both" if g["slow"] < .75 else "no clear gap"
    return out

def current(wide=False):
    import duckdb
    from .core import test_files
    q = test_files() if wide else "'data/release/eval/test.parquet'"
    return {i for (i,) in duckdb.execute("select id from " + q).fetchall()}

def runs(d="results/runs", o="results/open"):
    """Every model's answers to the current evaluation set; answers to items that are no longer in it are ignored. An open-weight model joins when it has answered every item."""
    ids = current(); out = {}
    for m in ALL:
        p = "%s/%s.jsonl" % (o if m in OPEN else d, slug(m))
        if os.path.exists(p):
            r = {i: r for i, r in read(p).items() if i in ids}
            if m in M or len(r) == len(ids): out[m] = r
    return out
