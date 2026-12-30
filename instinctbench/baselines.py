"""What a cheap method gets without understanding: majority class, word overlap, and a small trained classifier.

A family where the trained classifier is near perfect has a surface pattern; an injected-error family where it
beats chance by much has a leak in the way errors are made."""
import json, os, re, sys, warnings
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
os.environ.setdefault("OMP_NUM_THREADS", "1")     # families already run side by side; on a busy machine, threads inside each one wait for each other for minutes
import duckdb, numpy as np
from . import families  # noqa: F401
from .core import FAMILIES, released
warnings.filterwarnings("ignore")
def nums(s):
    v = [float(x.replace(",", "")) for x in re.findall(r"-?\d[\d,]*\.?\d*", s.replace("$", ""))[:24]]; v += [0] * (24 - len(v))
    return [np.sign(x) * np.log1p(abs(x)) for x in v] + [len(str(int(abs(x)))) - len(str(int(abs(x))).rstrip("0")) for x in v]
def one(name):
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import SGDClassifier
    from sklearn.ensemble import HistGradientBoostingClassifier
    f = FAMILIES[name]
    if f.real: rows = lambda s, n: []; te = duckdb.execute("select state,options,label from 'data/items/%s.parquet'" % name).fetchall()
    else:
        own = "data/items/%s.parquet" % name     # a family that is not released yet is read from the build
        src = (lambda s: "'%s'" % own) if os.path.exists(own) else (lambda s: released("items/" + s))
        rows = lambda s, n: duckdb.execute("select state,options,label from %s where family='%s' and split='%s' order by id limit %d" % (src(s), name, s, n)).fetchall(); te = rows("test", 1500)
    tr = rows("train", 8000); y = [r[2] for r in te]; out = {"test_n": len(te), "majority": max(Counter(y).values()) / len(y)}
    if not f.options and list(json.loads(te[0][1]))[0] == "A":
        ok = 0
        for s, o, l in te:
            w = Counter(re.findall(r"[a-z]{3,}", re.sub(r"([a-z])([A-Z])", r"\1 \2", s).lower())); o = json.loads(o)
            tok = lambda v: set(re.findall(r"[a-z]{3,}", re.sub(r"([a-z])([A-Z])", r"\1 \2", v).lower()))
            sc = {k: sum(t in w for t in tok(v)) / (len(tok(v)) or 1) for k, v in o.items()}
            ok += max(sc, key=sc.get) == l
        out["overlap"] = ok / len(te)
    elif len(tr) > 100 and f.options:
        Y = [r[2] for r in tr]; V = TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True, max_features=80000); X = V.fit_transform([r[0][:3000] for r in tr])
        out["words"] = float(np.mean(SGDClassifier(alpha=3e-6, max_iter=30, random_state=0).fit(X, Y).predict(V.transform([r[0][:3000] for r in te])) == np.array(y)))
        if f.numeric: out["numbers"] = float(np.mean(HistGradientBoostingClassifier(max_iter=120, random_state=0).fit([nums(r[0]) for r in tr], Y).predict([nums(r[0]) for r in te]) == np.array(y)))
    return name, {k: round(v, 4) for k, v in out.items()}
if __name__ == "__main__":
    from .build import pick
    with ProcessPoolExecutor(int(os.environ.get("INSTINCTBENCH_WORKERS", 4))) as ex: R = dict(ex.map(one, pick(sys.argv[1:])))
    from .sources import save_facts
    save_facts("baselines", R)
    for k, v in sorted(R.items(), key=lambda z: -max(z[1].get("words", 0), z[1].get("numbers", 0), z[1].get("overlap", 0))): print("%-36s %-15s %s" % (k, FAMILIES[k].origin, v))
