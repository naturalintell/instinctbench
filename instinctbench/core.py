"""Item model shared by every task family.

A family is a generator of candidate items. It never calls a model. `build.py` turns the
candidates into items: it fixes the split from the source document, removes duplicates and
near-duplicates across splits, balances classes and writes Parquet.
"""
import hashlib, html, random, re
from dataclasses import dataclass, field

HUB = "https://huggingface.co/datasets/naturalinc/instinctbench/resolve/main/"
def shard(part, sector):
    """Each sector has its own file. Finance keeps the name it had when it was the only one, so older copies of this code still find it."""
    return "%s/%s.parquet" % (part, "part-0" if sector == "finance" else sector)
def released(*parts):
    """Released files, as SQL: released("items/validation"). A fresh clone holds only the evaluation set, so the first use downloads them."""
    import json, os, sys, urllib.request
    P = [p for p in json.load(open("data/release_stats.json"))["files"] if os.path.dirname(p) in parts]
    for p in P:
        d = "data/release/" + p
        if os.path.exists(d): continue
        print("downloading %s from Hugging Face" % p, file=sys.stderr); os.makedirs(os.path.dirname(d), exist_ok=True); urllib.request.urlretrieve(HUB + p, d + ".part"); os.replace(d + ".part", d)
    return "read_parquet([%s], union_by_name=true)" % ",".join("'data/release/%s'" % p for p in P)
def test_files(): return released("items/test", "real_errors/test")

ORIGINS = {
    "publisher_field": "A structured field the publisher filled in (an XBRL tag, a statutory code, a form field).",
    "arithmetic": "Computed by code from the content shown, under a rule stated in the question.",
    "injected_error": "Published values are left as they are or changed by code in one recorded place.",
    "later_record": "A record dated after the text shown: a closing, a charge-off, a vote, a changed figure in a later filing.",
}
DEMANDS = {
    "read": "The answer is stated in the content, in other words.",
    "classify": "The content has to be placed in a category the publisher uses.",
    "match": "Two descriptions have to be recognised as the same thing among near misses.",
    "verify": "Every detail of a statement has to be compared with a source.",
    "compute": "The answer needs arithmetic or a multi-step rule.",
    "forecast": "The answer was not knowable for certain from the content.",
}
FAMILIES = {}

@dataclass
class Family:
    name: str; vertical: str; type: str; origin: str; demand: str; question: str
    options: dict; label_source: str; tables: list; fn: object = None
    numeric: bool = False      # the content is numbers, so near-duplicate removal keeps digits
    cap: int = 24000; balance: float = 3.0   # largest class at most `balance` x the smallest-but-one share
    real: bool = False         # errors that were in the published record, kept in their own config
    decision: str = ""         # the workflow step this stands for
    natural: dict = None       # share of each answer in the source, when the generator itself samples; otherwise the build counts it

def family(name, vertical, type, origin, demand, question, options, label_source, tables, **kw):
    assert origin in ORIGINS and demand in DEMANDS and type in ("choice", "noul", "score"), name
    def deco(fn):
        assert name not in FAMILIES, name
        FAMILIES[name] = Family(name, vertical, type, origin, demand, question, options, label_source, tables, fn, **kw)
        return fn
    return deco

@dataclass
class Cand:
    group: str                 # source document (or entity): the unit of the split
    state: str
    label: str
    options: dict = None       # only for families whose options differ by item
    source_id: str = ""
    url: str = ""
    evidence: dict = field(default_factory=dict)   # what the label was read from; never shown to a model
    doc: str = ""              # the published document, when `group` is something else (an issuer, a person): no document may sit in two splits
    date: str = ""             # when the record that settles the answer was published, YYYY-MM-DD, YYYY-MM or YYYY; items newer than a model's training data are scored apart

def h(*a):
    return int(hashlib.sha256("|".join(map(str, a)).encode()).hexdigest()[:15], 16)

def rng(*a):
    return random.Random(h(*a))

def split_of(group):
    x = h("split-v1", group) % 100
    return "train" if x < 80 else ("validation" if x < 90 else "test")

def clean(s, n=None):
    s = re.sub(r"[ \t\r\f\v\xa0]+", " ", html.unescape(html.unescape(str(s or "")))); s = re.sub(r"\s*\n\s*(\n\s*)*", "\n", s).strip()
    if n and len(s) > n:
        s = s[:n].rsplit(" ", 1)[0] + " [...]"
    return s

def money(x, d=0):
    x = float(x); s = ("{:,.%df}" % d).format(abs(x)); return ("-" if x < 0 else "") + "$" + s

def num(x, d=0):
    return ("{:,.%df}" % d).format(float(x))

LET = "ABCDEFGHIJ"
def lettered(r, right, wrong):
    """Shuffle one right and several wrong answers -> (options, label)."""
    seen, w = {str(right).strip().lower()}, []
    for x in wrong:
        k = str(x).strip().lower()
        if k and k not in seen: seen.add(k); w.append(x)
    xs = [right] + w; r.shuffle(xs)
    return {LET[i]: str(x) for i, x in enumerate(xs)}, LET[xs.index(right)]

def corrupt(r, v, others=()):
    """One plausible clerical error in a number -> (new value, kind). Always differs from v by > 0.5%."""
    v = float(v); s = str(int(abs(v))); sg = -1 if v < 0 else 1
    for _ in range(30):
        k = r.choice(["digit", "digit", "swap", "scale", "sign", "other"])
        if k == "digit" and len(s) > 1:
            i = r.randrange(0, min(3, len(s))); d = r.choice([c for c in "123456789" if c != s[i]]); n = sg * int(s[:i] + d + s[i + 1:])
        elif k == "swap" and len(s) > 2:
            i = r.randrange(0, min(3, len(s) - 1)); n = sg * int(s[:i] + s[i + 1] + s[i] + s[i + 2:])
        elif k == "scale": n = v * r.choice([10, 0.1]); n = float(int(n))
        elif k == "sign" and r.random() < .5: n = -v
        elif k == "other" and others: n = float(r.choice(list(others)))
        else: continue
        if abs(n - v) > max(2, 0.005 * abs(v)): return n, k
    return v * 1.1 + 3, "digit"

NUM = re.compile(r"(?<![\w.,§(\[-])\$?\d(?:[\d,]*\d)?(?:\.\d+)?%?(?![\w\]-])(?!\.\d)")   # not list markers, section numbers or footnotes
VAL = lambda s: float(re.sub(r"[^\d.]", "", s) or 0)
def sentences(t):
    return [re.sub(r"\s+\(?\d+[.)]$", "", s.strip()) for s in re.split(r"(?<=[a-z0-9)%][.;])\s+(?=[A-Z(])", re.sub(r"\s+", " ", t)) if s.strip()]

WORDS = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty".split()
MON = "January February March April May June July August September October November December".split()
def restate(r, s):
    """Rewrite how numbers and dates are printed, not what they are. Applied to true and false statements alike,
    so that a plain text search does not settle the question."""
    s = re.sub(r"\$(\d+)(?:\.(\d))? (million|billion)\b", lambda m: "$" + format(int((m.group(1) + (m.group(2) or "0"))) * (10 ** 5 if m.group(3) == "million" else 10 ** 8), ",") if r.random() < .8 else m.group(), s)
    s = re.sub(r"\$(\d{1,3})((?:,000)+)(?![\d,.])", lambda m: "$%s %s" % (m.group(1), {1: "thousand", 2: "million", 3: "billion"}[len(m.group(2)) // 4]) if len(m.group(2)) <= 12 and r.random() < .8 else m.group(), s)
    s = re.sub(r"(\d) ?(?:percent|per cent)\b", r"\1%", s) if "%" not in s else re.sub(r"(\d)%", r"\1 percent", s)
    s = re.sub(r"\b(%s) (\d{1,2}), (\d{4})\b" % "|".join(MON), r"\2 \1 \3", s)
    return re.sub(r"(?<![\w$.,/§-])(\d{1,2}) (?=(?:years?|months?|days?|members?|counts?|percent|people|banks?|funds?|companies|investors|quarters?|weeks?)\b)", lambda m: (WORDS[int(m.group(1))] if int(m.group(1)) <= 20 else m.group(1)) + " ", s)

def swap_number(r, sent, passage):
    """Replace one number in a sentence by another of the same form -> (sentence, old, new) or None."""
    ms = [m for m in NUM.finditer(sent) if len(re.sub(r"\D", "", m.group())) >= 1]
    if not ms: return None
    m = r.choice(ms); old = m.group(); form = (old[0] == "$", old[-1] == "%", len(re.sub(r"\D", "", old)) == 4 and "," not in old)
    pool = [x.group() for x in NUM.finditer(passage)]
    pool = [p for p in pool if VAL(p) != VAL(old) and (p[0] == "$", p[-1] == "%", len(re.sub(r"\D", "", p)) == 4 and "," not in p) == form and p not in sent]
    if pool and r.random() < .6: new = r.choice(pool)
    else:
        ds = [i for i, c in enumerate(old) if c.isdigit()]; i = ds[0] if len(ds) < 3 else r.choice(ds[-2:] if form[2] else ds[:2])
        new = old[:i] + r.choice([c for c in "123456789" if c != old[i]]) + old[i + 1:]
    return sent[:m.start()] + new + sent[m.end():], old, new
