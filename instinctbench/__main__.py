"""instinctbench: a benchmark for fast decision models in professional work, sector by sector.

  python -m instinctbench sectors                                   the sectors, with their areas and sizes
  python -m instinctbench families [--sector S] [--vertical V]      what is measured, and where each label comes from
  python -m instinctbench show <item-id>                            one item with its evidence and every model's answer
  python -m instinctbench export > items.jsonl                      the evaluation items without answers, for a model of your own
  python -m instinctbench card <model | answers.jsonl> [--name N]   report card (HTML, Markdown, JSON, failed items)
  python -m instinctbench threshold <model> <family> [--max-error E]  when may code act on the answer, and how often will it be wrong
  python -m instinctbench route [--max-error E]                     per family: the cheapest model that is good enough
  python -m instinctbench cascade <fast> <slow>                     fast model first, unsure answers to the slow one: accuracy and cost
  python -m instinctbench compare <old> <new>                       which families got better or worse between two models
  python -m instinctbench leaderboard                               the System One models ranked, then those that reason first, and the gap per family

--sector limits families, export, card, route, compare, cascade and leaderboard to one sector. Every command takes --json. An answers file has one line per item: {"id": "...", "probs": {"option": probability, ...}, "ms": optional}.
"""
import argparse, json, os, sys
from . import families  # noqa: F401
from .core import FAMILIES, ORIGINS
from .sources import SECTORS, area_name, sector_of
from .models import ALL, M, OPEN
from .run import load, slug
from . import score as S

def answers(m):
    if os.path.exists(m) and m.endswith(".jsonl"):
        L = {x["id"]: x for x in load(wide=True)}; tmp = {}
        for l in open(m):
            r = json.loads(l)
            if r["id"] not in L: continue
            x = L[r["id"]]; o = json.loads(x["options"])
            if set(r["probs"]) != set(o): sys.exit("%s: probabilities must be given for %s" % (r["id"], list(o)))
            t = sum(r["probs"].values()) or 1; r["probs"] = {k: v / t for k, v in r["probs"].items()}; r.update(family=x["family"], label=x["label"], conf=max(r["probs"].values()), answer=max(r["probs"], key=r["probs"].get)); r["ok"] = r["answer"] == r["label"]; tmp[r["id"]] = r
        for x in load():   # an evaluation item that was not answered is wrong, not missing
            tmp.setdefault(x["id"], {"id": x["id"], "family": x["family"], "label": x["label"], "ok": False, "conf": 0.0, "error": "not answered"})
        return tmp
    R = S.runs(); k = [n for n in R if n == m or slug(n) == slug(m)] or [n for n in R if m.lower() in n.lower()]
    if len(k) != 1: sys.exit("model %r: choose one of %s" % (m, ", ".join(R)))
    w = "results/wide/%s.jsonl" % slug(k[0]); return R[k[0]], k[0], w

def get(m):
    a = answers(m); return (a, os.path.basename(m)[:-6], "") if isinstance(a, dict) else a

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("cmd", choices="sectors families show export card threshold route cascade compare leaderboard".split()); p.add_argument("args", nargs="*"); p.add_argument("--json", action="store_true"); p.add_argument("--vertical"); p.add_argument("--sector", choices=["finance", *SECTORS]); p.add_argument("--name"); p.add_argument("--max-error", type=float, default=.05); a = p.parse_args(); out = lambda x: print(json.dumps(x, indent=1, ensure_ascii=False))
    P = lambda x: "   -  " if x is None else "%5.1f%%" % (100 * x)
    inside = lambda f: a.sector is None or sector_of(FAMILIES[f].vertical) == a.sector; only = lambda r: {i: v for i, v in r.items() if inside(v["family"])}
    if a.cmd == "sectors":
        T = [{"sector": s, "name": SECTORS[s].name if s in SECTORS else "Finance", "naics": SECTORS[s].naics if s in SECTORS else ["52"], "families": len(k), "areas": {v: area_name(v) for v in dict.fromkeys(FAMILIES[f].vertical for f in k)}} for s in ("finance", *SECTORS) for k in [[f for f in FAMILIES if sector_of(FAMILIES[f].vertical) == s]]]
        return out(T) if a.json else [print("%-16s %-34s %3d kinds in %2d areas" % (t["sector"], t["name"], t["families"], len(t["areas"]))) for t in T]
    if a.cmd == "families":
        F = [{"family": f.name, "sector": sector_of(f.vertical), "vertical": f.vertical, "type": f.type, "needs": f.demand, "label_origin": f.origin, "label_source": f.label_source, "question": f.question, "stands_for": f.decision, "sources": f.tables, "real_errors": f.real} for f in FAMILIES.values() if a.vertical in (None, f.vertical) and inside(f.name)]
        return out(F) if a.json else [print("%-34s %-22s %-7s %-9s %s" % (x["family"], x["vertical"], x["type"], x["needs"], x["label_source"])) for x in F]
    if a.cmd == "export": return [print(json.dumps({"id": x["id"], "type": x["type"], "state": x["state"], "question": x["question"], "options": json.loads(x["options"])}, ensure_ascii=False)) for x in load() if inside(x["family"])]
    if a.cmd == "show":
        from .card import items
        x = items([a.args[0]])[a.args[0]]; x["options"] = json.loads(x["options"]); x["evidence"] = json.loads(x["evidence"]); x["label_origin_means"] = ORIGINS[x["label_origin"]]; x["answers"] = {m: {"answer": r[x["id"]].get("answer"), "probability": round(r[x["id"]]["conf"], 3), "right": r[x["id"]]["ok"]} for m, r in S.runs().items() if x["id"] in r}; return out(x)
    if a.cmd == "card":
        from .card import write
        r, n, _ = get(a.args[0]); d, c = write((a.name or n) + ("" if a.sector is None else " " + a.sector), only(r)); return out(c) if a.json else print("wrote %s/card.html, card.md, card.json and failed.jsonl\naccuracy %s, calibration error %.3f, %s of decisions actionable at 5%% error" % (d, P(c["overall"]["accuracy"]).strip(), c["overall"]["ece"], P(c["overall"]["cover_5"]).strip()))
    if a.cmd == "threshold":
        r, n, w = get(a.args[0]); now = S.current(wide=True); pool = S.read(w) if w and os.path.exists(w) else r; x = [v for i, v in pool.items() if i in now and v["family"] == a.args[1]]   # answers to items since rebuilt do not count
        if not x: sys.exit("no answers for family %r" % a.args[1])
        tn = "results/tune/%s.jsonl" % slug(n); fit = [v for v in S.read(tn).values() if v["family"] == a.args[1]] if os.path.exists(tn) else []; proof = S.tested(fit, x, a.max_error) if len(fit) >= 50 else None
        t = S.threshold(x, a.max_error); u = S.threshold(x, a.max_error, upper=True); r = {"model": n, "family": a.args[1], "items": len(x), "accuracy": sum(v["ok"] for v in x) / len(x), "max_error": a.max_error, "observed": t, "with_95pct_certainty": u, "tested_on_other_items": proof, "note": "Measured on class-balanced test items. Check the threshold on your own data before relying on it."}
        if a.json: return out(r)
        print("%s on %s: %d items, accuracy %s" % (n, a.args[1], len(x), P(r["accuracy"]).strip()))
        print("  act at probability %.3f or more: %s of decisions, %s wrong (at most %s with 95%% certainty)" % (t["threshold"], P(t["coverage"]).strip(), P(t["error"]).strip(), P(t["error_high"]).strip()) if t else "  no threshold keeps the error within %s: send this decision to a person or a slower model" % P(a.max_error).strip())
        print("  to be 95%% certain of staying within %s: %s" % (P(a.max_error).strip(), "act at %.3f or more (%s of decisions)" % (u["threshold"], P(u["coverage"]).strip()) if u else "not enough evidence at any threshold"))
        if proof: print("  chosen on %d validation items, tested on %d test items: %s" % (proof["fit_items"], proof["test_items"], "no safe threshold" if proof["threshold"] is None else "at %.3f, %s accepted, %s wrong, at most %s with 95%% certainty: %s" % (proof["threshold"], P(proof["coverage"]).strip(), P(proof["error"]).strip(), P(proof["error_high"]).strip(), proof["verdict"])))
        else: print("  this threshold was chosen and measured on the same items; no validation answers of this model are stored")
        return print("  " + r["note"])
    R = {m: x for m, r in S.runs().items() if (x := only(r))}
    if a.cmd == "compare":
        (x, m, _), (y, n, _) = get(a.args[0]), get(a.args[1]); x, y = only(x), only(y); fx, I = {}, set(x) & set(y)
        for i in I: fx.setdefault(x[i]["family"], []).append(y[i]["ok"] - x[i]["ok"])
        T = sorted(({"family": f, "items": len(d), "change": sum(d) / len(d), "fixed": d.count(1), "broken": d.count(-1), "p": S.signflip(d, f)} for f, d in fx.items()), key=lambda z: z["change"]); r = {"old": m, "new": n, "items": len(I), "families": T}
        if a.json: return out(r)
        print("%s -> %s on %d shared items: %+.1f points" % (m, n, len(I), 100 * sum(y[i]["ok"] - x[i]["ok"] for i in I) / len(I))); return [print("  %-34s %+6.1f points  fixed %2d broken %2d  p=%.3f%s" % (t["family"], 100 * t["change"], t["fixed"], t["broken"], t["p"], "  REGRESSION" if t["change"] < 0 and t["p"] < .05 else "")) for t in T if t["change"]]
    if a.cmd == "cascade":
        (x, m, _), (y, n, _) = get(a.args[0]), get(a.args[1]); T = S.cascade(only(x), only(y), m, n)
        free = [z for z in (m, n) if z in OPEN]; note = "%s has open weights and no price, so what it costs you to run is not counted." % " and ".join(free) if free else None
        if a.json: return out({"fast": m, "slow": n, "points": T, "note": note})
        if note: print(note)
        print("%s first, answers below the probability go to %s:" % (m, n)); return [print("  below %.2f  %3.0f%% sent on  accuracy %s  $%.3f per 1,000" % (t["below"], 100 * t["sent_on"], P(t["accuracy"]), t["usd_per_1000"])) for t in T]
    if a.cmd == "route":
        T = []
        for f in filter(inside, FAMILIES):
            c = []; full = max(sum(v["family"] == f for v in r.values()) for r in R.values())
            for m, r in R.items():
                if m in OPEN: continue      # it has no price to compare
                x = [v for v in r.values() if v["family"] == f]
                if len(x) >= .9 * full > 0: s = S.summary(x, m); c.append((s["usd_per_1000"], m, s["accuracy"], s["ci"][0], s["p50_ms"]))
            ok = sorted(z for z in c if 1 - z[2] <= a.max_error); b = ok[0] if ok else max(c, key=lambda z: z[2]) if c else None
            if b: T.append({"family": f, "enough": bool(ok), "model": b[1], "mode": ALL[b[1]][2], "accuracy": b[2], "accuracy_low": b[3], "usd_per_1000": b[0], "p50_ms": b[4]})
        if a.json: return out(T)
        print("Cheapest model whose error on the evaluation items is within %s (about 40 items a family, so read the lower bound):" % P(a.max_error).strip()); return [print("  %-34s %s %-32s %s (at least %s)  $%.3f per 1,000" % (t["family"], "ok  " if t["enough"] else "NONE", t["model"], P(t["accuracy"]), P(t["accuracy_low"]), t["usd_per_1000"])) for t in sorted(T, key=lambda t: (not t["enough"], t["mode"] != "fast", t["family"]))]
    L = {m: {"mode": ALL[m][2], **S.summary(list(r.values()), m), "sectors": {k: {"n": len(v), "accuracy": sum(z["ok"] for z in v) / len(v), "ci": S.wilson(sum(z["ok"] for z in v), len(v))} for k, v in S.by_sector(list(r.values())).items()}, "family_mean": (lambda B: sum(sum(v["ok"] for v in x) / len(x) for x in B.values()) / len(B))(S.by_family(list(r.values())))} for m, r in R.items()}
    try: G = S.gaps(R)
    except (KeyError, IndexError): G = {}
    order = sorted(L.items(), key=lambda z: (z[1]["mode"] != "fast", -z[1]["accuracy"])); L = dict(order)     # System One models first
    if a.json: return out({"models": L, "gaps": G})
    print("%-34s %-5s %6s %9s %7s %7s %8s %8s %9s %6s" % ("model", "mode", "right", "fam.mean", "ECE", "Brier", "cover5%", "p50 ms", "$/1,000", "n"))
    for m, s in order: print("%-34s %-5s %s   %s %7.3f %7.3f   %s %8s %9s %6d" % (m, s["mode"], P(s["accuracy"]), P(s["family_mean"]), s["ece"], s["brier"], P(s["cover_5"]), round(s["p50_ms"]) if s["p50_ms"] else "-", "-" if s["usd_per_1000"] is None else "%.3f" % s["usd_per_1000"], s["n"]))
    if len({k for s in L.values() for k in s["sectors"]}) > 1:
        ks = [k for k in ("finance", *SECTORS) if any(k in s["sectors"] for s in L.values())]; print("\nright, by sector" + "".join("%16s" % k[:15] for k in ks))
        for m, s in order: print("%-16s" % m[:15] + "".join("%16s" % (P(s["sectors"][k]["accuracy"]).strip() if k in s["sectors"] else "-") for k in ks))
    for v in ("fast is enough", "reasoning pays", "reasoning hurts", "hard for both", "no clear gap"):
        x = sorted((f for f in G if G[f]["verdict"] == v), key=lambda f: -G[f]["gap"]); print("\n%s (%d): %s" % (v, len(x), ", ".join("%s %+.0f" % (f, 100 * G[f]["gap"]) for f in x)))
if __name__ == "__main__": main()
