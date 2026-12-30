"""Generate every family -> data/items/<family>.parquet, one process per family.

Order of the steps, per family: generate; drop empty or malformed items; drop exact duplicates;
drop an item from train or validation if a near-duplicate (same words, digits ignored) is in a later split;
balance the classes; cap the size.
"""
import json, os, re, sys, time, traceback
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
import pyarrow as pa, pyarrow.parquet as pq
from . import families  # noqa: F401
from .core import FAMILIES, split_of, h

OUT = "data/items"
SCHEMA = pa.schema([(k, pa.string()) for k in ("id", "family", "vertical", "type", "demand", "label_origin", "state", "question", "options", "label", "split", "group", "source", "source_id", "source_url", "evidence", "doc", "date")])
RANK = {"train": 0, "validation": 1, "test": 2}

def build(name):
    t0 = time.time(); f = FAMILIES[name]; seen = {}; conflict = set(); n = 0; items = []
    for c in f.fn():
        n += 1; opt = c.options or f.options
        if c.label not in opt or not c.state or len(c.state) > (60000 if f.real else 9000): continue
        k = h(c.state.lower(), json.dumps(opt) if c.options and f.type == "choice" and "Y2" not in str(list(opt)[0]) else "")
        if k in seen:
            if seen[k] != c.label: conflict.add(k)     # the same content with two answers: neither is kept
            continue
        seen[k] = c.label; items.append((k, c, opt))
    items = [x for x in items if x[0] not in conflict]
    near = {}
    if not f.numeric:
        for k, c, o in items:
            w = re.sub(r"[^a-z]+", " ", c.state.lower())[:1500]; s = RANK[split_of(c.group)]; near[w] = max(near.get(w, 0), s)
        items = [x for x in items if RANK[split_of(x[1].group)] == near[re.sub(r"[^a-z]+", " ", x[1].state.lower())[:1500]]]
    natural = Counter(c.label for _, c, _ in items); items.sort(key=lambda x: h("order", name, x[0]))
    if f.options and natural:                           # fixed classes: limit the large ones
        s = sorted(natural.values()); base = s[0] if len(s) == 2 else s[max(0, len(s) // 3)]; lim = max(int(base * f.balance), 1); lim = min(lim, max(1, int(f.cap * (.5 if len(s) == 2 else max(.2, 2 / len(s))) * (1.02 if len(s) == 2 else 1))))
        got = Counter(); keep = []
        for x in items:
            if got[x[1].label] < lim: got[x[1].label] += 1; keep.append(x)
        items = keep
    items = items[:f.cap]; R = defaultdict(list)
    for k, c, o in items:
        q = {"id": "%s-%012x" % (name, k & 0xffffffffffff), "family": name, "vertical": f.vertical, "type": f.type, "demand": f.demand, "label_origin": f.origin, "state": c.state, "question": f.question, "options": json.dumps(o, ensure_ascii=False), "label": c.label,
             "split": split_of(c.group), "group": "%015x" % h("g", c.group), "source": ",".join(f.tables), "source_id": str(c.source_id), "source_url": c.url or "", "evidence": json.dumps(c.evidence, ensure_ascii=False, default=str), "doc": c.doc, "date": str(c.date or "")[:10]}
        for a in SCHEMA.names: R[a].append(q[a])
    os.makedirs(OUT, exist_ok=True); pq.write_table(pa.table(dict(R), schema=SCHEMA) if R else SCHEMA.empty_table(), "%s/%s.parquet" % (OUT, name), compression="zstd")
    return {"family": name, "candidates": n, "conflicts_dropped": len(conflict), "items": len(items), "splits": dict(Counter(R["split"])), "labels": dict(Counter(R["label"]).most_common()), "natural_labels": f.natural or dict(natural.most_common()), "seconds": round(time.time() - t0, 1)}

def run(n):
    try: return build(n)
    except Exception: return {"family": n, "error": traceback.format_exc()[-700:]}

def pick(names):
    """Family names, sector ids or area ids -> family names. A sector id wins over an area of the same name."""
    from .sources import SECTORS, sector_of
    out = [k for k, f in FAMILIES.items() if not names or k in names or any(sector_of(f.vertical) == n if n in SECTORS else f.vertical == n for n in names)]
    if not out: sys.exit("no family, sector or area called %s" % " ".join(names))
    return out

def main(names):
    from .sources import facts, save_facts
    names = pick(names); S = facts("build_stats"); new = {}
    with ProcessPoolExecutor(int(os.environ.get("INSTINCTBENCH_WORKERS", 4))) as ex:
        for r in ex.map(run, names):
            S[r["family"]] = new[r["family"]] = r
            if "error" in r: print("ERR", r["family"], r["error"][-420:], flush=True)
            else: print("%-34s %6d of %7d  test %5d  %5.0fs  %s" % (r["family"], r["items"], r["candidates"], r["splits"].get("test", 0), r["seconds"], str(r["labels"])[:110]), flush=True)
    save_facts("build_stats", {k: {a: b for a, b in v.items() if a != "seconds"} for k, v in new.items() if "error" not in v}); ok = [v for k, v in S.items() if "items" in v and k in FAMILIES]
    print(len(ok), "families", sum(v["items"] for v in ok), "items", len({FAMILIES[v["family"]].vertical for v in ok if v["items"]}), "verticals")

if __name__ == "__main__": main(sys.argv[1:])
