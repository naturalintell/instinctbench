"""Trained baselines on the items the models answered: released train split, model kind chosen on validation, scored once on the 150-item sets."""
import sys, json, re, warnings, collections, numpy as np
from concurrent.futures import ProcessPoolExecutor
from load import *
warnings.filterwarnings("ignore")
def nums(s):
    v = [float(x.replace(",", "")) for x in re.findall(r"-?\d[\d,]*\.?\d*", s.replace("$", ""))[:24]]; v += [0.] * (24 - len(v))
    return [np.sign(x) * np.log1p(abs(x)) for x in v] + [len(str(int(abs(x)))) - len(str(int(abs(x))).rstrip("0")) for x in v]
def one(a):
    f, ids = a; from sklearn.feature_extraction.text import TfidfVectorizer; from sklearn.linear_model import SGDClassifier; from sklearn.ensemble import HistGradientBoostingClassifier
    g = lambda s, n: q(f"select state,label from '{REL}/items/{s}/part-0.parquet' where family='{f}' order by id limit {n}"); tr, va = g("train", 8000), g("validation", 1500)
    if len(tr) < 100 or len(va) < 20: return f, None
    te = {i: (s, l) for i, s, l in q(f"select id,state,label from '{REL}/items/test/part-0.parquet' where family='{f}'")}; te = [(i, *te[i]) for i in ids if i in te]
    if not te or len({r[1] for r in tr}) < 2: return f, None
    y, yv = [r[1] for r in tr], np.array([r[1] for r in va]); V = TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True, max_features=80000); X = V.fit_transform([r[0][:3000] for r in tr])
    w = SGDClassifier(alpha=3e-6, max_iter=30, random_state=0).fit(X, y); h = HistGradientBoostingClassifier(max_iter=120, random_state=0).fit([nums(r[0]) for r in tr], y)
    vw, vh = np.mean(w.predict(V.transform([r[0][:3000] for r in va])) == yv), np.mean(h.predict([nums(r[0]) for r in va]) == yv)
    p = w.predict(V.transform([r[1][:3000] for r in te])) if vw >= vh else h.predict([nums(r[1]) for r in te])
    maj = collections.Counter(y).most_common(1)[0][0]
    return f, {"kind": "words" if vw >= vh else "numbers", "val": float(max(vw, vh)), "correct": {r[0]: int(a == r[2]) for r, a in zip(te, p)}, "majority": float(np.mean([maj == r[2] for r in te]))}
if __name__ == "__main__":
    opts = dict(q(f"select family,count(distinct options) from '{REL}/items/validation/part-0.parquet' group by 1")); W = wide(); fam = collections.defaultdict(list)
    for i, r in W["jev-1.16.0"].items():
        if i in W["claude-haiku-5.5-thinking"]: fam[r["family"]].append(i)
    jobs = [(f, v) for f, v in sorted(fam.items()) if opts.get(f) == 1]
    with ProcessPoolExecutor(5) as ex: R = {f: r for f, r in ex.map(one, jobs) if r}
    out = {}
    for f, r in R.items():
        I = list(r["correct"]); m = lambda k: float(np.mean([ok(W[k][i]) for i in I])); out[f] = dict(kind=r["kind"], val=r["val"], base=float(np.mean(list(r["correct"].values()))), majority=r["majority"], n=len(I), haiku=m("claude-haiku-5.5-thinking"), luna=m("gpt-6-luna-reasoning"), jev=m("jev-1.16.0"))
    json.dump({"families": out, "correct": {f: r["correct"] for f, r in R.items()}}, open("ledger/baselines_fair.json", "w"), indent=1); v = out.values()
    print(len(out), "kinds; baseline >= both reasoning models", sum(x["base"] >= max(x["haiku"], x["luna"]) for x in v), ">= their mean", sum(x["base"] >= (x["haiku"]+x["luna"])/2 for x in v), ">= Jev 1.16", sum(x["base"] >= x["jev"] for x in v), "| baseline >= .9:", sum(x["base"] >= .9 for x in v))
