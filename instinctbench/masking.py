"""People's names replaced by [person A], [person B] ... in texts about crimes and lawsuits, the same letter for the same person in the whole item.

Everyone is masked, officials too: the questions on these texts are about topics and numbers, never about who it was. Letters are used because some questions compare numbers.
Names are found by the census lists of private.py and by the way these texts introduce people (an age, a title, an alias, the parties of a case). A rare name in an unusual place can slip through."""
import collections, json, re
from .private import AFTER, NOT, lists, named
MASKED = ("claim_vs_doj_release", "doj_case_topic", "claim_vs_sec_complaint")
W = r"(?:[A-Z][a-zà-ÿ]+(?:[-'’][A-Z]?[a-zà-ÿ]+)*|(?:Mc|Mac|De|La|Le|Van|O['’])[A-Z][a-zà-ÿ]+|[A-Z]{2,}(?:[-'’][A-Z]+)*)"; I = r"[A-Z]\."; SFX = r"(?:,? (?:Jr|Sr|JR|SR)\b\.?|,? (?:II|III|IV)\b)"
PART = r"(?:de la|de los|de|del|da|dos|van der|van|von|bin|al|el|la)"
FULL = r"(?:%s|%s)(?: (?:%s|%s|%s|[\"“(][A-Z][A-Za-z .'’]{1,25},?[\"”)]))*? %s%s?" % (W, I, W, I, PART, W, SFX)
AGE = re.compile(r"(%s),? (?:age )?\d{2}(?=[,;]| (?:of|and|was|years|a)\b)" % FULL)
ROLE = re.compile(r"(?:(?:U\.?S\.?|United States|Assistant|Acting|Deputy|Associate|First|Trial|Special|Chief|District|Magistrate|Resident|Senior|State|Attorney|Inspector|Agent)[ ,]+)*\b(?:Attorneys?|Judges?|General|Agents?|Director|Commissioner|Inspector|Sheriff|Prosecutors?|Counsel|Secretary|Administrator|Chief|Officer|defendants?|Defendants?|Mr\.|Mrs\.|Ms\.|Dr\.|Messrs\.|Hon\.|Honorable|(?:[Aa]lso|formerly) known as|[aAdDfF]/?[kK]/?[aA]/?)[ :,]+[\"“]?(%s)" % FULL)
CASE = re.compile(r"\b(?:v\.|vs\.|against) ((?:%s(?:,? and |, )?){1,6})" % FULL); ONE = re.compile(FULL)
STOP = set("""the and of for in on at to by with from a an united states department justice district court attorney office general criminal civil division section special agent agents federal bureau investigation internal revenue service securities exchange commission southern northern eastern western central middle new york jersey mexico hampshire
america american national bank company corporation inc llc ltd lp fund funds capital management group partners holdings investment investments advisors city county state states press release act code title rule rules medicare medicaid medical health human services homeland security immigration customs enforcement drug administration police
january february march april may june july august september october november december monday tuesday wednesday thursday friday saturday sunday washington columbia judge chief director inspector officer defendant defendants plaintiff plaintiffs complaint judgment order final passage statement north south east west san los las santa saint fort virgin puerto rico
fraud money laundering tax taxes conspiracy wire mail trial jury grand indictment information project safe neighborhoods task force unit team strike program insurance education labor energy defense army navy air veterans affairs postal treasury social environmental protection agency public integrity antitrust consumer branch deputy assistant acting senior associate principal secretary commissioner""".split())
key = lambda n: re.sub(r"[^a-z]", "", n.lower())
letter = lambda i: ("" if i < 26 else letter(i // 26 - 1)) + chr(65 + i % 26)      # A ... Z, AA, AB ...: never a digit, some questions compare numbers
SOFT = set("hill hills ford park hall field house bay beach mill mills lane place church case test law bridge fort port price stone wood woods brooks rivers homes home shop inn rice west east north south may august april june march new general judge chief summer winter sunday columbia washington montana santos".split())
CALLED = {"april", "june", "august", "may"}
STATES = set("Alabama Alaska Arizona Arkansas California Colorado Connecticut Delaware Florida Georgia Hawaii Idaho Illinois Indiana Iowa Kansas Kentucky Louisiana Maine Maryland Massachusetts Michigan Minnesota Mississippi Missouri Montana Nebraska Nevada New North South West Rhode Ohio Oklahoma Oregon Pennsylvania Tennessee Texas Utah Vermont Virginia Washington Wisconsin Wyoming Puerto Mexico Canada Germany Pakistan India".split())
def person(n, sure=False, cue=False):
    """The words of a name, or nothing when it reads like an office, a firm or a place."""
    n = re.sub(SFX + r"$", "", n.strip(" ,\"“”()")); w = [x for x in re.findall(r"[^\W\d_][\w'’\-]*\.?", n) if not re.fullmatch(r"[A-Za-z]\.?", x)]
    if len(w) < 2 or any((x.lower().rstrip(".") in STOP or x.lower().rstrip(".") in AFTER) and not (sure and i and x.lower() in SOFT) and not (cue and i == 0 and x.lower() in CALLED) for i, x in enumerate(w)) or " ".join(w[-2:]).lower() in NOT: return []
    return w
PLACE = set("florence charlotte jackson houston austin dallas israel chad jordan india china asia lexington madison lincoln carolina georgia paris london sydney cleveland denver kenya milan savannah tyler troy orlando santa santo saint san el la le de del an so my so see his her long price major honor chance hope faith grace joy rich art page case sunny royal star early golden king prince queen duke earl baron".split())
DID = re.compile(r"(%s)(?=,? (?:pleaded|pled|was (?:sentenced|convicted|charged|indicted|arrested|employed|ordered)|admitted|conspired|a/?k/?a|also known as|who (?:was|is|had|has)|age[d]? \d|\d{2},|of [A-Z]\w+, [A-Z]))" % FULL)
LOWER, PAIRS, WORDS = collections.Counter(), collections.defaultdict(set), collections.defaultdict(set)      # filled by learn()
PAIR = re.compile(r"(?<![\w'’&-])([A-Z][a-zà-ÿ]{2,}(?:-[A-Z][a-zà-ÿ]+)?) (?:[A-Z]\. )?([A-Z][a-zà-ÿ]{2,}(?:-[A-Z][a-zà-ÿ]+)?)(?![\w'’&-])")
SINGLE = re.compile(r"(?<![\w'’&-])[A-Z][a-zà-ÿ]{2,}(?![\w'’&-]|’[a-z]{2})")
FIRM = {"inc", "llc", "ltd", "corp", "co", "lp", "llp", "sa", "ag", "gmbh", "plc", "limited", "county", "city", "&", "am", "holding", "army", "arsenal"}
def learn(rows):
    """Read all the texts once, as (document, text): which words also occur in lower case, and in how many documents each pair of capitalised words stands."""
    for d, t, *_ in rows:
        LOWER.update(set(re.findall(r"(?<![A-Za-z])[a-z]{3,}(?![A-Za-z])", t)))
        for m in PAIR.finditer(t): PAIRS[m.group(1), m.group(2)].add(d)
        for w in set(SINGLE.findall(t)): WORDS[w].add(d)
def seldom(text):
    """Pairs of capitalised words that are never ordinary words and stand in at most three documents: names too rare for the census lists."""
    out = set()
    for m in PAIR.finditer(text):
        a, b = m.groups(); before = re.search(r"(\w+)\W*$", text[:m.start()]); after = re.match(r",? ?([\w&]+)", text[m.end():])
        if not LOWER or LOWER[a.lower()] > 1 or LOWER[b.lower()] > 1 or len(PAIRS[a, b]) > 3 or not person(m.group()): continue
        if before and before.group(1).lower() in ("in", "at", "near", "from", "the", "to") or after and (after.group(1).lower() in AFTER or after.group(1).lower() in FIRM): continue
        out.add((m.start(), m.group()))
    return out
def alone(text):
    """Surnames that stand alone: in the census list, never an ordinary word, in at most three documents, and never after "in" or "of" like a place."""
    last = lists()[1]; bad = set(); out = set()
    for m in SINGLE.finditer(text):
        n = m.group(); b = n.lower(); before = re.search(r"(\w+)\W{0,2}$", text[:m.start()]); after = re.match(r"(,)? ?([\w&]+)", text[m.end():]); many = before and before.group(1).lower() == "the" and b.endswith("s") and b[:-1] in last
        if not LOWER or LOWER[b] > 1 or LOWER[b.rstrip("s")] > 1 or len(WORDS[n]) > 3 or b in STOP or b in AFTER or b in PLACE or not (b in last or many): continue
        if before and before.group(1).lower() in ("in", "of", "at", "near", "from", "to") or before and before.group(1).lower() == "the" and not many or after and (after.group(2).lower() in AFTER | FIRM or after.group(1) and after.group(2).title() in STATES or not after.group(1) and after.group(2)[0].isupper()): bad.add(n)
        else: out.add((m.start(), n))
    return {(a, n) for a, n in out if n not in bad}
def people(text):
    """[(full name as printed, its words)] in the order they appear."""
    first, last, words = lists(); F = [(a, text[a:c]) for a, _, c in named(text)] + [(m.start(1), m.group(1)) for m in ROLE.finditer(text)]
    sure = {(m.start(1), m.group(1)) for r in (AGE, DID) for m in r.finditer(text) if person(m.group(1), False, True)}
    for m in CASE.finditer(text): F += [(m.start(1) + k.start(), k.group()) for k in ONE.finditer(m.group(1))]
    F = {(a, n) for a, n in F if person(n)} | sure | seldom(text); ok = lambda w: w in first and w not in PLACE and w not in STOP and w not in words
    for m in re.finditer(r"(?<![\w-])[A-Z][A-Za-zà-ÿ]+", text):      # a common first name, whatever follows
        k = ONE.match(text, m.start()) if ok(m.group().lower()) else None
        if k and person(k.group(), True):
            e = k.end(); x = re.match(r"[ -]([A-Z][A-Za-zà-ÿ]+)(?![\w-])", text[e:])
            if x and x.group(1).lower() in last and x.group(1).lower() not in words and x.group(1).lower() not in STOP | AFTER: e += x.end()      # a second surname
            F.add((k.start(), text[k.start():e]))
    old = 0
    while len(F) > old:      # whoever stands beside a person in a list is a person too
        old = len(F); N = sorted({n for _, n in F}, key=len, reverse=True); near = re.compile(r"(?:%s)%s?(?:,? \d{2})?(?:,? and |, |; |, and )(%s)(?=[,;.]| and | of | were | was |$)" % ("|".join(map(re.escape, N)), SFX, FULL)); F |= {(m.start(1), m.group(1)) for m in near.finditer(text) if person(m.group(1))}
    known = {x.lower() for _, n in F for x in n.split()}
    return [(n, w) for _, n in sorted(F) for w in [person(n, True, True)] if w] + [(n, [n]) for n in sorted({n for _, n in alone(text)}) if n.lower() not in known]
def nameless(*texts):
    """The texts with every person replaced. The same person gets the same letter in all of them."""
    whole = "\n".join(texts); words = lists()[2]; who = {}; subs = []; low = set(re.findall(r"(?<![A-Za-z])[a-z]{3,}(?![A-Za-z])", whole))
    for n, w in people(whole):
        k = key(w[-1]); who.setdefault(k, "[person %s]" % letter(len(who))); subs.append((n, who[k]))
        if len(k) > 2 and w[-1].lower() not in low and w[-1].lower() not in words: subs += [(x, who[k]) for x in {w[-1], w[-1].upper(), w[-1].title()}]
    subs = sorted(set(subs), key=lambda s: (-len(s[0]), s[0]))
    if not subs: return list(texts)
    to = dict(reversed(subs)); rx = re.compile(r"(?<![\w-])(?:%s)(?:%s)?(?![\w-])" % ("|".join(re.escape(n) for n, _ in subs), SFX)); out = []
    def put(m): return to.get(m.group()) or to.get(re.sub(SFX + "$", "", m.group())) or next(v for n, v in subs if m.group().startswith(n))
    for t in texts:
        t = rx.sub(put, t); t = re.sub(r"(?:%s |%s )+(?=\[person)" % (I, "(?!.)"), "", t); out.append(re.sub(r"(\[person \w+\])(?: \1)+", r"\1", t))
    return out
def mask_item(state, evidence):
    """An item's text and its evidence, masked together."""
    e = json.loads(evidence) if evidence else {}; k = [x for x in e if isinstance(e[x], str) and x in ("sentence", "title")]; r = nameless(state, *[e[x] for x in k]); return r[0], json.dumps({**e, **dict(zip(k, r[1:]))}, ensure_ascii=False) if evidence else evidence
