"""Legal services and courts: litigation, sentencing, patents and trademarks, administrative appeals, legislation, employment law, contracts.

Names of private persons are taken out when the source rows are written (`unname`), and records about sexual offences or about children as victims are left
out (`TENDER`). One fetcher reads PDF files: `uv pip install pypdf` before fetching. Building the items does not need it."""
import datetime as dt, functools, html, io, json, re
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from ..core import *
from ..families.util import rows, YN
from ..private import AFTER, lists, named
from ..sources import sector, source

sector("legal", "Legal services & courts", ["5411", "922"], "Litigation, sentencing, patents and trademarks, administrative appeals, legislation, employment law, contracts.", {
    "courts": "Courts & litigation", "sentencing": "Criminal sentencing", "ip-law": "Patents & trademarks", "tribunals": "Administrative appeals & immigration",
    "legislation": "Legislation", "employment": "Employment law", "contracts": "Contracts",
})

# ------------------------------------------------------------------ helpers for the fetchers
TENDER = re.compile(r"(?i)\brap(?:e|ed|ist)\b|sexual(?:ly)? (?:assault|abus|offen|exploit|violen|contact|penetrat|activit|act\b|touch)|molest|child (?:porn|abuse|victim)|pornograph|\bincest|indecent|sodomy|prostitut|traffick\w+ (?:in|of) (?:persons|women|children|minors)|minor (?:victim|female|girl)|paedophil|pedophil|sexual misconduct|military sexual trauma|genital|infant plaintiff")
TITLE = r"(?:Mr|Mrs|Ms|Miss|Mx|Dr|Prof|Professor|Sir|Dame|Lord|Lady|Judge|Justice|Employment Judge|EJ|Officer|Detective|Sergeant|Agent)\.?"
NAMED = re.compile(r"\b" + TITLE + r"((?:\s+(?:[A-Z]\.?(?=\s)|[A-Z][\w'’-]+|(?:de|van|von|der|al|el|le|la|O['’])(?=\s?[A-Z]))){1,4})")
ORG = re.compile(r"(?i)\b(?:inc|incorporated|corp|corporation|co|company|ltd|limited|llc|llp|lp|plc|bank|trust|association|ass'n|union|local|university|college|school|board|department|dep't|commission|agency|authority|city|county|state|united states|commonwealth|council|society|church|hospital|insurance|ins|partners|partnership|group|holdings|railroad|railway|ry|r\.r|airlines|industries|products|services|systems|foundation|institute|district|bureau|committee|federation|brotherhood|nhs|gmbh|s\.a|a\.g|commissioner|secretary|director|administrator|people|republic|kingdom|fund|center|centre|club|press|news|oil|gas|steel|motors|electric|power|telephone|communications|international|national|american|general|service|office|ministry|royal|government)\b")
COMMON = set("The This That These Those In On At By For From With And But Or If As To Of It He She They We You His Her Their Our Its Court Judge Tribunal Board Act Section Rule Case Claimant Respondent Appellant Plaintiff Defendant Mr Mrs Ms Dr Miss An A No Not Was Were Is Are Had Has Have January February March April May June July August September October November December Monday Tuesday Wednesday Thursday Friday Saturday Sunday New York State States United Kingdom England Wales Scotland London North South East West White Black Green Long Young Law Day Bank Services Service Company Limited Council Manager Director Head Human Resources Hr Trust School Hospital University".split())
PLACE = set("Virginia Georgia Carolina Florida Dakota Washington Jackson Lincoln Madison Austin Dallas Houston Cleveland Denver Savannah Charlotte Phoenix Paris Kent Devon Chester Lancaster Preston Stanley Royal Christian America Israel Asia China India Kenya Jordan Chad Ireland Bristol Boston Brooklyn Carson Orlando Eugene Augusta Montana Alabama Holland Britain German French English Indian General Senior Junior Major Great Grand".split())
def people(get):
    """Given names from the 1990 census (US Census Bureau, public domain), used to find persons and never stored."""
    U = "https://www2.census.gov/topics/genealogy/1990surnames/dist."; L = lambda k: {w.split()[0].title() for w in get.text(U + k).splitlines() if len(w.split()) == 4 and len(w.split()[0]) > 2}
    return (L("female.first") | L("male.first")) - PLACE - COMMON
SOLO = re.compile(r"(?i)\bex rel|\bdebtor|d/b/a|\baka\b|a/k/a|known as|individual|\bin re\b|matter of|\bet ux|deceased|estate of|trustee|receiver\b|\b[js]r\b\.?|executor|executrix|administratrix|guardian|warden|superintendent|\bmr\b|\bmrs\b|\bdr\b|\b[A-Z]-?\d{3,}")
def maybe_person(title, first):
    """Could a party be a person? A given name or an initial with a word after it, or a word that goes with persons. Firms named after a person are caught too."""
    t = re.sub(r"\b(?:U\.\s?S|N\.\s?[YJAV]|D\.\s?C|S\.\s?A|A\.\s?G|B\.\s?V|R\.\s?R)\.", "", title); W = re.findall(r"[A-Za-z'’]+", title)
    return bool(SOLO.search(title) or re.search(r"(?:^|[\s,(])[A-Z]\.\s?(?:[A-Z]\.\s?)*[A-Z][\w'’]+", t) or any(a.title() in first and b[:1].isupper() for a, b in zip(W, W[1:])))
PAIRED = re.compile(r"\b(?=([A-Z][a-zé'’-]{2,})\s+((?:[A-Z]\.?\s+)?)([A-Z][\w'’-]{2,}))")
def persons(t, first, vocab=None):
    """Full names without a title: a given name and a capitalised word after it. With a vocabulary (the words that a whole collection uses in lower case): also every pair of capitalised words that are not in it."""
    low = set(re.findall(r"\b[a-z][a-z'’-]+", t)); bad, pairs = set(), set()
    for m in PAIRED.finditer(t):
        a, mid, b = m.groups(); b = re.sub(r"['’]s$", "", b)
        if a in COMMON or b in COMMON or a in PLACE or a.lower() in low or ORG.search(" %s " % b) or ORG.search(" %s " % a): continue
        if a in first and not (vocab and a.lower() in vocab and b.lower() in vocab) or vocab and a.lower() not in vocab and b.lower() not in vocab and not (a + b).isupper(): pairs.add(m.group(1) + r"\s+" + (re.escape(mid.strip()) + r"\s+" if mid else "") + re.escape(b)); bad |= {w for w in (a, b) if w.lower() not in low and w not in PLACE}
    return bad, pairs
def unname(t, *parties, who=None, vocab=None):
    """Replace the names of natural persons: whoever has a title in the text, and every party that is not an organisation. The first pass finds the surnames, the second removes them everywhere."""
    bad = set()
    if who:
        bad, pairs = persons(t, who, vocab)
        if pairs: t = re.sub(r"\b(?:%s)\b(?:['’]s\b)?" % "|".join(sorted(pairs, key=len, reverse=True)), "[name]", t)
    for p in parties:
        if p and not ORG.search(p): bad |= {w for w in re.findall(r"[A-Z][\w'’-]{2,}", p) if w.title() not in COMMON}
    for m in NAMED.finditer(t): bad |= {w for w in re.findall(r"[A-Z][\w'’-]{2,}", m.group(1)) if w.title() not in COMMON}
    t = NAMED.sub("[name]", t)
    if bad:
        b = "|".join(sorted((re.escape(w) for w in bad), key=len, reverse=True)); t = re.sub(r"\b(?:[A-Z][\w'’-]+\s+|[A-Z]\.\s*){0,2}(?:%s)\b(?:['’]s\b)?" % b, "[name]", t); t = re.sub(r"\b(?:%s)\b" % "|".join(sorted((re.escape(w.upper()) for w in bad), key=len, reverse=True)), "[name]", t)
    t = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "[email]", t); t = re.sub(r"\b(?:\+?\d{1,2}[ .-])?\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4}\b", "[phone]", t)
    return re.sub(r"\[name\](?:[\s,]*(?:and\s+)?\[name\])+", "[name]", t)
def fullnames(t, first):
    """Only full names (a given name with the word after it, where neither is an ordinary word of the text), names with a title, mail addresses and telephone numbers. A surname alone stays, because it is mostly the name of a firm."""
    low = set(re.findall(r"\b[a-z][a-z'’-]+", t)); P = set()
    for m in PAIRED.finditer(t):
        a, mid, b = m.groups(); b = re.sub(r"['’]s$", "", b)
        if a not in first or {a, b} & COMMON or a in PLACE or a.lower() in low or b.lower() in low or b.isupper() or ORG.search(" %s " % b) or re.fullmatch(r"(?:Street|Road|Drive|Avenue|Parkway|Place|Boulevard|Lane|Plains|Hills?|Park|Beach|Springs|City|County|Valley|Island|Kong)", b): continue
        P.add(re.escape(a) + r"\s+" + (re.escape(mid.strip()) + r"\s+" if mid else "") + re.escape(b))
    if P: t = re.sub(r"\b(?:%s)\b" % "|".join(sorted(P, key=len, reverse=True)), "[name]", t)
    t = re.sub(r"\b(?:Mr|Mrs|Ms|Dr)\.?\s+(?:[A-Z]\.?\s+)?[A-Z][\w'’-]+(?:\s+(?:[A-Z]\.\s+)?[A-Z][a-z][\w'’-]+)?", "[name]", t)
    t = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "[email]", t); return re.sub(r"\b(?:\+?\d{1,2}[ .-])?\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4}\b", "[phone]", t)
# Private persons in the finished texts.
# The fetchers cut names, but miss a surname that is also an ordinary word, a foreign first name before such a surname, a first name alone, and names in capitals. This second pass runs on every text and its evidence.
MONTHS = set("january february march april may june july august september october november december".split())
LOW3 = r"[A-Z][a-zé'’-]{2,}"; WHO = r"(?:(?:Mc-?|Mac|O['’])[A-Z][a-z'’-]{2,}|[A-Z][a-zé'’-]{2,}(?:[A-Z][a-z]{2,})?)"
KIN = r"(?:wife|husband|spouse|partner|son|sons|daughter|daughters|brother|sister|mother|father|cousin|nephew|niece|friend|colleague|girlfriend|boyfriend|child|children|baby|carer)"
STAFF = r"(?:manager|supervisor|employee|employees|worker|man|woman|person|driver|chef|nurse|boss|owner|director|witness|someone|gentleman|lady|tenant|resident|client|patient|student|pupil|assistant|carer|he|she|to|repeatedly was)"
CUED = re.compile(r"(?i:\b%s\b,?(?: (?:called|named))?|\b%s (?:is |was |were )?(?:called|named)|\b(?:manager|supervisor|director|owner|chef|franchisee|claimant|appellant|defendant|plaintiff|petitioner|beneficiary),|\b(?:heard|evidence|statement|letter|email|e-mail|text|message|call) (?:from|by)|\bletter to|\btestimony (?:of|from)|\bheard (?:oral |sworn |live )?evidence from|\bspoke (?:with|to)|\bmet with|\bsigned by|\binterviewed|\bwitness|\bimam|\bdoctor|\bsister|\breverend|\bpastor)\s+(?:(?:Imam|Doctor|Sister|Father|Pastor|Reverend|Rabbi|Bishop|Professor|Captain|Sergeant|Sheriff|Detective|Officer|Agent|Nurse)\s+)?(%s(?:\s+(?:[A-Z]\.?\s+)?%s){0,3})" % (KIN, STAFF, WHO, WHO))
CAPS = re.compile(r"\b(?:MR|MRS|MISS|DR|MESSRS)\b\.?\s+((?:[A-Z]\.\s?)*[A-Z][A-Z'’-]{2,}(?:\s+[A-Z][A-Z'’-]{2,})?)|\bMessrs\.?\s+(%s(?:(?:,| and|,? &)\s+%s)*)" % (LOW3, LOW3))
RANK = re.compile(r"\b(?:Captain|Capt\.|Major|Colonel|Col\.|Lieutenant|Lt\.|Sergeant|Sgt\.|Sheriff|Detective|Det\.|Officer|Agent|Inspector|Deputy|Trooper|Corporal|Constable)\s+((?:[A-Z]\.\s?){0,3})(%s)" % WHO)          # Captain A. B. Example
SHORT = re.compile(r"\b((?:[A-Z]\.\s?){1,3})(%s)(?=,? (?:who|was|is|had|an?|the|and (?:the|his|her)|testified|said|at|as|of|to|in|on|for|then|currently|left|owned)\b)" % WHO)          # A. B. Example, who
OWNS = re.compile(r"\b()(%s?)(?=['’]s? (?:action|claims?|motion|sentence|attorney|counsel|testimony|statements?|identification|wife|husband|home|house|apartment|car|truck|bond|consent|father|mother|son|daughter|biological|commanding|services|appeal|conviction|petition|brief|arguments?|trial|arrest|confession|complaint|request|death|injur\w+|employment|guilt|defense|rights|addiction|property|pocket|name)\b)" % LOW3)          # Example's sentence
LANDMARK = set("Miranda Terry Brady Batson Strickland Chevron Bivens Daubert Apprendi Booker Crawford Franks Garrity Hudson Carroll Jackson Monell Rooker Teague Younger Lanham Sherman Clayton Wagner Taft Hartley Hobbs Travis Congress".split())
ALONE = re.compile(r"\b(John|Ann(?!\.)|Don|Robert|Jean|Dan|David|Michael|Jason|Edward|Blanche|Thomas|Mark)\b(?=['’]s? [a-z]|,? [a-z(\[]|[.;)?])")          # given names that courts use alone for a person: "Don and [name]"
CONTACT = re.compile(r"(?:(?i:\battn\b)\s*[.:]?|(?i:\battention)\s*:)\s*((?:[A-Z][A-Za-z'’-]*\.?\s+){1,3}[A-Z][A-Za-z'’-]+)")
ROLE = re.compile(r"(?i)\b(?:president|vice|chief|officer|general|counsel|legal|department|dept|director|manager|secretary|treasurer|contracts?|administrat\w*|executive|senior|corporate|finance|business|affairs|development|head|office|group|operations|licens\w+|accounts?|chairman|partner|marketing|sales|relations|investment|bank\w*|services?|copy|with|if|to|the|and|syndicate|capital|equity|compliance|property|information|product|team|division|trust\w*)\b")
ROAD = r"(?:Street|St|Road|Rd|Avenue|Ave|Lane|Drive|Close|Terrace|Crescent|Gardens|Place|Grove|Mews|Boulevard|Blvd|Hill|Square|House|Court|Way)"
HOME = re.compile(r"(?<![\w.)§])(?:(?:Flat|Unit|Suite|Apartment|Apt\.?|FLAT) \w{1,5},? )?\d{1,5}[A-Za-z]?(?:\s?[-–]\s?\d{1,5}[A-Za-z]?)?,? (?!The )(?:(?:%s|[A-Z]{3,}|St|Mc[A-Z]\w+) ){1,3}(?:%s|%s)\b\.?(?! \d+[, ]|\d|, \d+ [A-Z]\.)" % (LOW3, ROAD, ROAD.upper()))
POSTCODE = re.compile(r"\b(?:[A-Z]{1,2}\d[A-Z\d]? ?\d[A-Z]{2})\b"); FLAT = re.compile(r"\b(?:Flat|FLAT|Apartment) \d+[A-Za-z]?\b")
BIRTH = re.compile(r"(?i)(\bborn (?:on |in )?(?:the )?|\bdate of birth (?:as|is|was|of|:)?\s*)((?:%s)\w*\.? \d{1,2},? \d{4}|\d{1,2}(?:st|nd|rd|th)? (?:of )?(?:%s)\w*,? \d{4}|\d{1,2}[/.-]\d{1,2}[/.-]\d{2,4})" % (("|".join(m[:3] for m in sorted(MONTHS)),) * 2))
PLACES = PLACE | set("Victoria Florence Sydney Adelaide Milan Lourdes Mercedes London Chelsea Hampton Clifton Lincolnshire Darlington Carlisle Bradford Stratford Barnet Hastings Warwick York Lancaster Windsor Ashton Beverley Shirley Barking Epsom Ascot Bond Baker Regent Oxford Cambridge Trinity Christ Easter Christmas Summer April June May August Santander Tesla Mercedes Ford Royce Morrison Burton Wilton Alton Newton Clyde Kingston Milton Houston Kelvin Tyne Derby Troy Leicester Islington Brent Dudley Kirby Leigh Barry Trent Costa Barclays Lloyds Redcar Coventry Norwich Kilmarnock Weston Kensington Hammersmith Tottenham Aberdeen Rochdale Walsall Trident Johnson Jaguar Synergy Scottish Majesty Bucks Welsh Women Olympic Marble Acorn Oxford Wells Sofia Venice Geneva Aurora Amelia Selma Katrina Kia Amparo Beth Alco Chas Eugenio Hallie Kermit Geraldo Audrey Alexandria Muny Taft Manchester Asda Barney Cheyenne Cherokee Olympia Spain France Germany Italy Poland Romania Newcastle Rotherhithe Stretford Portree Kyle Utah Texas Illinois Minnesota Louisiana Arizona Nevada Oregon Idaho Iowa Kansas Missouri Nebraska Ohio Michigan Wisconsin Indiana Kentucky Tennessee Mississippi Arkansas Oklahoma Colorado Wyoming Maine Vermont Maryland Delaware Connecticut Massachusetts Pennsylvania Hawaii Alaska".split())
GIVEN = set("Chester Stanley Jackson Victoria Florence Sydney Adelaide Lourdes Chelsea Beverley Shirley Dudley Kirby Leigh Barry Geneva Aurora Amelia Selma Katrina Audrey Charlotte Eugene Christian Jordan Chad Carson Austin Preston Paris Savannah Madison Lincoln Royce Warwick Clifton Clyde Troy Milton Alton Kelvin Trent Brent Barney Kermit Eugenio Geraldo Amparo Beth".split())          # places that are first names as well: "Florence Example" is a person
NEXT = set("branch ward police council cross garden gardens lodge manor castle medicine games yard wing room group league championship officer level retreat response borough court office form college academy care home hospice club brewery bakery brand green belt business health station stadium arena festival awards award act code rules test scale questionnaire syndrome disease method model force band block barge water rolling carrier holding well quick first second third fourth fifth sixth seventh eighth ninth tenth amendment lands".split())
SITE = (re.compile(r"\b(?:USS|USNS|USCGC|HMS|Fort|Camp|Admiral)\s(?:[A-Z][\w.]*\s)*$"), re.compile(r"\s+(?:Army|Naval|Navy|VA|Air|Branch|Medical|Health|Hosp|groundwater)\b"))          # ships, bases and hospitals that carry a name
@functools.lru_cache(None)
def vocabulary(key, col):
    """The words that at least two texts of a source write in lower case: a capitalised word outside it is a name of something."""
    C = Counter()
    for x in rows("select %s t from {%s}" % (col, key)): C.update(set(re.findall(r"\b[a-z][a-z'’-]{2,}", x["t"] or "")))
    return frozenset(w for w, n in C.items() if n > 1)
def veil(t, vocab=None, bad=frozenset(), cues=True, homes=True, lone=False):
    """-> the text without private persons, home addresses and dates of birth, and the surnames that were found."""
    first, last, words = lists(); bad = set(bad); cut = []
    whole = t; known = lambda w: w in COMMON or w in PLACES or w.lower() in MONTHS or bool(ORG.search(" %s " % w)) or bool(vocab and w.lower() in vocab)
    cited = lambda a, b: bool(re.match(r"[\w'’.,& -]{0,45}? v\.? ", t[b:b + 50]) or re.search(r" v\.? [\w'’.,& -]{0,45}$|\b(?:In re|Ex parte|Matter of) $", t[max(0, a - 50):a]))          # the published name of a case
    CASE = {w for m in re.finditer(r"((?:[A-Z][\w'’-]*[.,]{0,2} ?(?:and |& |of )?){1,4})(?: v\.? |-v-)((?:[A-Z][\w'’-]+ ?(?:and |& |of )?){1,3}|\[)|\b(?:In re|Ex parte) ()((?:[A-Z][\w'’-]+ ?){1,2})", t) for w in re.findall(r"[A-Z][\w'’-]{2,}", " ".join(g or "" for g in m.groups()))}
    dated = lambda a, b: t[a:b][:3] in ("Jan", "Apr", "May", "Jun", "Aug") and bool(re.search(r"\d(?:st|nd|rd|th)?[\s/.-]*$", t[max(0, a - 6):a]) or re.match(r"\.?[\s/-]*(?:(?:and|to|&) )?(?:\d|Feb|Dec|Mar)", t[b:b + 9]))          # "27 Jan", "Jan and Feb"
    def take(a, b, *names):
        cut.append((a, b)); bad.update(n for n in names if len(n) > 2 and n != "Jan" and (cues or not known(n)) and n.title() not in COMMON and n.lower() not in MONTHS and n.title() not in PLACES)
    for a, m, b in named(t):
        g = t[a:m].split()[0]
        if g.lower() in MONTHS and re.search(r"\d(?:st|nd|rd|th)? $", t[max(0, a - 5):a]) or dated(a, a + len(g)) or t[m:b].strip(".,") in ("Case", "Act") or not cues and t[m:b].strip(".,") == "Holding" or re.search(r"[a-z]{3}\.\s+$", t[a:m]) or re.search(r"[A-Za-z]{3}\.\s+$", t[a:m]) and known(t[m:b].strip(".,")) or cited(a, b) or SITE[1].match(t, b) or g.title() in PLACES - ({"Chester", "Stanley", "Jackson"} if "." in t[a:m] else GIVEN) and len(t[a:m].split()) == 1 and (known(t[m:b].strip(".,")) or t[m:b].strip(".,").lower() in AFTER | NEXT) or t[a:b].startswith("Cecil Field") or SITE[0].search(t[max(0, a - 40):a]): continue
        if not cues and t[m:b].strip(".,") == "Grant": b = m - 1          # "the Example Grant": an award of shares named after a person
        take(a, b, re.sub(r"['’]s$", "", t[m:b]).strip(".,"))
    if cues:
        for m in CUED.finditer(t):
            w = re.findall(r"[A-Z][\w'’-]*", m[1]); k = 0; kin = re.match(r"(?i)(?:%s\b,?(?: (?:called|named))?|%s\b.*(?:called|named)|imam|doctor|sister)\W" % (KIN, STAFF), m[0])          # after such a word a name is a person's, even if it is also an ordinary word
            know = lambda z: z in COMMON or bool(ORG.search(" %s " % z)) or known(z) and not (kin and (re.sub(r"['’]s$", "", z.lower()) in first | last or z == m[1] and not re.match(r"(?i)child|carer|baby", m[0]) and t[m.end():m.end() + 1] in (".", ",", ";", ")")))
            while k < len(w) and not know(w[k]) and len(w[k]) > 2: k += 1
            if not k and len(w) > 1 and w[0].lower() in first and w[1].lower() in last and w[1].lower() not in AFTER | NEXT: k = 2          # both are ordinary words: Mark Stone
            if ORG.search(" %s " % re.match(r"(?:(?:[A-Z&][\w&'’-]*|and|of),? ?){1,8}", t[m.start(1):m.start(1) + 90])[0]): k = 0
            if not k or cited(m.start(1), m.end(1)) or re.search(r"(?i)\bour brother\W*$", t[max(0, m.start(1) - 14):m.start(1)]): continue
            e = m.start(1) + [z.end() for z in re.finditer(r"[A-Z][\w'’-]*", m[1])][k - 1]; take(m.start(1), e, *[re.sub(r"['’]s$", "", z) for z in w[:k]])
        for m in CAPS.finditer(t):
            g = 1 if m[1] else 2
            if not cited(m.start(g), m.end(g)): take(m.start(g), m.end(g), *[z.title() for z in re.findall(r"[A-Za-z'’-]{3,}", m[g]) if z != "and"], *re.findall(r"[A-Z'’-]{3,}", m[g]))
        for m in [*RANK.finditer(t), *SHORT.finditer(t), *(OWNS.finditer(t) if lone == "first" else ())]:
            z = re.sub(r"['’]s?$", "", m[2])
            if known(z) or z in CASE | LANDMARK or z in ("Court", "Courthouse", "Mayor", "Hampshire", "Jersey", "Colonel", "General", "Commander", "Major") or cited(m.start(), m.end()) or m.re is not RANK and (z.lower() not in first | last or z.lower() in words) or m.re is SHORT and re.search(r"(?:[\d&]|\b(?:See|see|generally|re|and|by|cf\.)),? $", t[max(0, m.start() - 12):m.start()]): continue
            take(m.start(1), m.start(2) + len(z), z)
    for m in CONTACT.finditer(t):
        if not ROLE.search(m[1]) and not ORG.search(" %s " % m[1]): take(m.start(1), m.end(1), m[1].split()[-1])
    if lone:          # True: every first name alone, for tribunal texts; "first": only names that are never surnames, for court opinions, where most of the others are cases, places and firms
        alone = first if lone is True else first - last - words
        for m in PAIRED.finditer(t) if lone is True else ():
            a, mid, b = m.groups(); b = re.sub(r"['’]s$", "", b); e = m.start() + len(m[0]) + len(a) + 1; one = a in PLACES or known(a)
            if one or b.lower() not in last or b in COMMON or b.lower() in AFTER | NEXT or ORG.search(" %s " % b) or cited(m.start(), m.start()): continue
            z = re.compile(re.escape(a) + r"\s+" + (re.escape(mid.strip()) + r"\s+" if mid else "") + re.escape(b)).match(t, m.start())
            if z: take(z.start(), z.end(), b if b.lower() not in vocab else "", a)
        for m in re.finditer(r"\b([A-Z][a-z]{2,}|[A-Z]{4,})\b", t):          # a first name alone
            w = m[1].title()
            if w.lower() in alone and w.lower() not in words and not known(w) and m[1] not in CASE and not dated(m.start(), m.end()) and re.match(r"[\w'’-]*", t[m.start():m.start() + 40])[0] not in CASE and not re.match(r"['’]?s? L?J\b", t[m.end():m.end() + 6].lstrip()) and not re.search(r"(?:\bSt\.?|\bSaint|\bPort|&) $", t[max(0, m.start() - 6):m.start()]) and not re.match(r"\s+(?:%s|[A-Z][a-z]+ (?:Street|Road|Hospital|School|House|Limited|Ltd))" % "|".join(z.title() for z in sorted(AFTER | NEXT) if z.isalpha()), t[m.end():m.end() + 40]): take(m.start(), m.end(), m[1])
        for m in ALONE.finditer(t) if lone == "first" else ():
            if m[1] not in CASE and not re.search(r"(?:[A-Z][\w'’.-]*|v\.|&|-|\b(?:the|The|a|this|This|its|each))[ -]?$", t[max(0, m.start() - 14):m.start()]): take(m.start(), m.end())
    out, p = [], 0
    for a, b in sorted(cut, key=lambda z: (z[0], -z[1])):
        if a < p: p = max(p, b); continue
        out += [t[p:a], "[name]"]; p = b
    t = "".join(out) + t[p:]
    bad -= CASE
    if bad: t = re.sub(r"\b(?:%s)\b(?! v\.? |-v-| (?:case|doctrine|test|rule)\b)" % "|".join(sorted(map(re.escape, bad), key=len, reverse=True)), "[name]", t)
    t = re.sub(r"\b(?!(?:Non|Anti|Pro|Ex|Post|Pre|Mid|Co)-)[A-Z][a-z'’]+-\[name\]|\b(?:Jo|Al|Ed|Bo|Cy|Ty|Di|Vi|Mo|Su|Li)\s+\[name\]|\b[A-Z][a-z]+(?= \(i\.?e\.? \[name\]\))", "[name]", t)          # half of a double name, or a first name of two letters
    if lone:          # the surname after a first name that has just been cut: "[name] Young", "[name] La Roche"
        t = re.sub(r"(\[name\](?:\s+\(\[name\]\))?)\s+((?:(?:La|Le|De|Di|Da|Du|Van|Von|Al|El|St)\s)?)(%s)\b" % LOW3, lambda m: m[1] if m[2] or m[3].lower() in last and m[3].lower() not in AFTER | NEXT and not ORG.search(" %s " % m[3]) and m[3] not in COMMON - {"Young", "White", "Brown", "Black", "Green", "Long", "Day", "West", "North"} and m[3] not in PLACES | CASE else m[0], t)
    if lone is True: t = re.sub(r"(\[name\][”’\"']?(?:,| and|, and) [“‘\"']?)(%s)(?=[”’\"'.,;)]|\s+[a-z(])" % LOW3, lambda m: m[0] if known(m[2]) or m[2] in CASE else m[1] + "[name]", t)          # "[name] and X"
    elif cut: t = re.sub(r"(\[name\](?:,| and|, and) )(%s)(?=[\"'.,;)]|\s+[a-z(])" % LOW3, lambda m: m[1] + "[name]" if m[2].lower() in first | last and not known(m[2]) and m[2] not in CASE else m[0], t)
    t = BIRTH.sub(r"\1[date]", t)
    if homes: t = FLAT.sub("[address]", t); t = POSTCODE.sub("[postcode]", re.sub(r"\b\d{1,4}[A-Za-z]?,? The (?:Drive|Avenue|Grove|Crescent|Parade|Terrace|Mount)\b", "[address]", t)); t = POSTCODE.sub("[postcode]", HOME.sub(lambda m: m[0] if re.match(r"(?:19|20)\d\d .*(?:Court|House|Way|Place|Hill|Close|Square)$", m[0]) or re.search(r"(?i)(?:%s)\w*,? $" % "|".join(z[:3] for z in MONTHS), t[max(0, m.start() - 12):m.start()]) or {z.lower() for z in re.findall(r"[A-Za-z]+", m[0])} & MONTHS or re.search(r"(?i)\b(?:the|supreme|district|circuit|appeals?|county|high|crown|ohio|companies|act|rule|section) (?:court|st|house|way)\b", m[0]) else "[address]", t))
    return re.sub(r"\[name\](?:[\s,]*(?:and\s+)?\[name\])+", "[name]", t) if t != whole else t, bad
def veiled(source, col, **kw):
    """Run a family's texts and their evidence through veil()."""
    def wrap(fn):
        def go():
            V = vocabulary(source, col)
            for c in fn():
                c.state, bad = veil(c.state, V, **kw); c.evidence = {k: veil(v, V, bad, **kw)[0] if isinstance(v, str) else v for k, v in c.evidence.items()}; yield c
        return go
    return wrap
def many(get, urls, parse, workers=3, **kw):
    """Fetch many small pages, a few at a time and in order. A page that is gone is skipped; more than 60 failures in a row stop the run."""
    import urllib.error
    def one(u):
        try: return parse(u, get.open(u, **kw).read())
        except urllib.error.HTTPError as e:
            if e.code in (404, 410, 406): return None
            raise
    with ThreadPoolExecutor(workers) as ex:
        urls = list(urls); miss = 0
        for i in range(0, len(urls), 60):
            for r in ex.map(one, urls[i:i + 60]):
                miss = 0 if r is not None else miss + 1
                if miss > 60: raise ValueError("60 pages in a row are missing")
                if r: yield r
class Remote(io.RawIOBase):
    """A remote Parquet file read by byte range, so that only the row groups and columns in use are transferred."""
    def __init__(s, get, url): s.g, s.u, s.p = get, url, 0; s.n = int(get.open(url, headers={"Range": "bytes=0-0"}).headers["Content-Range"].split("/")[1])
    def readable(s): return True
    def seekable(s): return True
    def size(s): return s.n
    def tell(s): return s.p
    def seek(s, o, w=0): s.p = (0, s.p, s.n)[w] + o; return s.p
    def read(s, n=-1):
        n = s.n - s.p if n is None or n < 0 else min(n, s.n - s.p)
        if n <= 0: return b""
        b = s.g.open(s.u, headers={"Range": "bytes=%d-%d" % (s.p, s.p + n - 1)}, timeout=300).read(); s.p += len(b); return b
def sparql(get, q):
    import urllib.parse
    u = "https://publications.europa.eu/webapi/rdf/sparql?" + urllib.parse.urlencode({"query": "PREFIX cdm: <http://publications.europa.eu/ontology/cdm#> PREFIX xsd: <http://www.w3.org/2001/XMLSchema#> PREFIX skos: <http://www.w3.org/2004/02/skos/core#> " + q, "format": "application/sparql-results+json"})
    for i in range(6):  # the endpoint answers 202 with no body when it is busy; a bot challenge would also be a 202 and ends the fetch
        with get.open(u, timeout=180) as r:
            if r.headers.get("x-amzn-waf-action"): raise PermissionError("the endpoint asks for a browser check")
            b = r.read()
        if r.status == 200 and b.strip(): return [{k: v["value"] for k, v in x.items()} for x in json.loads(b)["results"]["bindings"]]
        print("sparql", r.status, len(b), dict(r.headers), flush=True); time.sleep(5 * (i + 1))
    raise ValueError("no answer")
def plain(b): return re.sub(r"[ \t\xa0]+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"(?is)<(script|style|head)\b.*?</\1>", " ", re.sub(r"(?i)</?(?:p|div|br|tr|li|h\d|table)\b[^>]*>", "\n", b)))))
ENG = "<http://publications.europa.eu/resource/authority/language/ENG>"

# ------------------------------------------------------------------ sources
@source("fjc-integrated-database-civil", "legal", "Federal Judicial Center; copy published by the Free Law Project", "US government work", "https://www.courtlistener.com/help/api/bulk-data/", "https://www.fjc.gov/research/idb",
        "The Center's own site asks scripts not to fetch the files, so the copy in the public CourtListener bulk bucket is used. The names of the parties are not kept.")
def _(get):
    import bz2, csv
    p = get.file("https://com-courtlistener-storage.s3-us-west-2.amazonaws.com/bulk-data/fjc-integrated-database-2026-09-30.csv.bz2", "fjc.csv.bz2")
    K = "docket_number office origin date_filed jurisdiction nature_of_suit title section subsection diversity_of_residence class_action monetary_demand date_terminated procedural_progress disposition nature_of_judgement judgment pro_se circuit_id district_id".split()
    with bz2.open(p, "rt", encoding="utf-8", errors="replace", newline="") as f:
        for i, x in enumerate(csv.DictReader(f, escapechar="\\")):
            if h("fjc", x["id"]) % 24 or not x["date_terminated"] or not (x["date_filed"] or "")[:4].isdigit(): continue
            yield {"id": x["id"], **{k: x[k] for k in K}}

@source("ussc-individual-offender-datafiles", "legal", "US Sentencing Commission", "US government work", "https://www.ussc.gov/policies-and-procedures", "https://www.ussc.gov/research/datafiles/commission-datafiles",
        "Age, sex, race, citizenship and district are not kept. Child pornography, commercialized vice, kidnapping, murder, obscenity and sexual abuse are left out by the offence code.")
def _(get):
    import csv, zipfile
    K = "USSCIDN SENTYR MONCIRC OFFGUIDE CASETYPE NOCOUNTS NEWCNVTN DSPLEA BASEHI BASADJHI ADJOFLHI ADJ_BHI ADJ_CHI ADJ_DHI ADJ_EHI ADJ_FHI ADJ_GHI ADJ_HHI ADJ_IHI ADJ_JHI AGGROLHI MITROLHI OBSTRCHI VULVCTHI OFFVCTHI ABUSHI RSTRVCHI FLIGHTHI GDLINEHI COADJLEV TOTUNIT ACCTRESP CAROFFLV ARMCRIM CAROFFEN CRIMLIV XFOLSOR XCRHISSR TOTCHPTS XMINSOR XMAXSOR GLMIN GLMAX STATMIN STATMAX SENTRNGE SENTIMP SENTTOT TOTPRISN SENSPLT0 SAFETY SAFE IS924C WEAPSOC LOSSHI WGT1 DRUGTYP1 COMBDRG2 PRESENT BOOKERCD GOVTDEP REAS1 AMENDYR ZONE CHAP2".split()
    for y in (25, 24, 23, 22, 21):
        p = get.file("https://www.ussc.gov/sites/default/files/zip/opafy%dnid_csv.zip" % y); z = zipfile.ZipFile(p)
        with io.TextIOWrapper(z.open(z.namelist()[0]), "latin-1", newline="") as f:
            r = csv.reader(f); H = {k: i for i, k in enumerate(next(r))}; I = [(k, H[k]) for k in K if k in H]
            for x in r:
                d = {k: x[i].strip() for k, i in I}
                if d.get("OFFGUIDE") in ("", "7", "8", "19", "22", "24", "27") or h("ussc", y, d["USSCIDN"]) % 3: continue
                yield {"fy": 2000 + y, **{k: d.get(k, "") for k in K}}

TM = "https://huggingface.co/datasets/illeatmyhat/uspto-trademarks/resolve/main/data/"
def casefiles(get, starts):
    import pyarrow.parquet as pq
    names = {"case_file": 3, "statement": 5, "intl_class": 1}; F = {t: [pq.ParquetFile(Remote(get, TM + "%s/data_%d.parquet" % (t, i))) for i in range(n)] for t, n in names.items()}
    def groups(t):
        for f in F[t]:
            c = f.schema_arrow.names.index("serial_no")
            for g in range(f.metadata.num_row_groups): s = f.metadata.row_group(g).column(c).statistics; yield f, g, s.min, s.max
    S = {t: list(groups(t)) for t in names}; W = 14000
    for a in starts:
        b = str(int(a) + W); D = {}
        def read(t, cols):
            for f, g, lo, hi in S[t]:
                if hi >= a and lo < b:
                    for x in f.read_row_group(g, columns=["serial_no", *cols]).to_pylist():
                        if a <= x["serial_no"] < b: yield x
        for x in read("case_file", "registration_no mark_id_char filing_dt registration_dt publication_dt abandon_dt cancel_dt renewal_dt status_cd status_dt mark_draw_cd std_char_claimed_in use_file_in use_intent_file_in for_app_file_in intl_reg_file_in attorney_name supp_reg_in acq_dist_in service_in trade_in amend_supp_reg_in".split()):
            x["represented"] = bool(x.pop("attorney_name")); D[x["serial_no"]] = {**{k: str(v) if isinstance(v, dt.date) else v for k, v in x.items()}, "goods": [], "disclaimer": "", "translation": "", "classes": []}
        for x in read("intl_class", ["intl_class_cd"]):
            if x["serial_no"] in D: D[x["serial_no"]]["classes"].append(x["intl_class_cd"])
        for x in read("statement", ["statement_type_cd", "statement_text"]):
            d, c = D.get(x["serial_no"]), x["statement_type_cd"]
            if not d: continue
            if c[:2] == "GS": d["goods"].append(c[2:5] + "|" + x["statement_text"][:900])
            elif c[:1] == "D": d["disclaimer"] = (d["disclaimer"] + " " + x["statement_text"][:300]).strip()
            elif c[:2] == "TR": d["translation"] = x["statement_text"][:300]
        for d in D.values():
            if d["goods"]: yield {**d, "goods": d["goods"][:4], "classes": sorted(set(d["classes"]))}
@source("uspto-trademark-case-files", "legal", "US Patent and Trademark Office; Parquet copy on Hugging Face", "US government work", "https://www.uspto.gov/terms-use-uspto-websites", "https://huggingface.co/datasets/illeatmyhat/uspto-trademarks",
        "Read by byte range: a sample of serial-number ranges of the case file, class and statement tables. Owners, attorneys and correspondents are not kept.")
def _(get): yield from casefiles(get, ["76300000", "77050000", "77500000", "77900000", "78200000", "78700000", "85200000", "85600000", "86100000", "86600000", "87100000", "87500000", "88000000", "88400000"])
@source("uspto-trademark-case-files-2022-2026", "legal", "US Patent and Trademark Office; Parquet copy on Hugging Face", "US government work", "https://www.uspto.gov/terms-use-uspto-websites", "https://huggingface.co/datasets/illeatmyhat/uspto-trademarks",
        "Read by byte range: a sample of serial-number ranges filed from 2022 to 2026, of the case file, class and statement tables. Owners, attorneys and correspondents are not kept.")
def _(get): yield from casefiles(get, ["97600000", "98300000", "98900000", "99300000", "99600000", "99920000", "50010000", "50070000", "50140000", "50200000"])      # after number 99 the office began a new series at 50, on 18 July 2026

@source("google-patents-us-grants", "legal", "Google Patents Public Data (IFI CLAIMS, from USPTO publications); Parquet copy on Hugging Face", "CC BY 4.0", "https://console.cloud.google.com/marketplace/product/google_patents_public_datasets/google-patents-public-data", "https://huggingface.co/datasets/labofsahil/patents-publications-dataset",
        "Read by byte range: US grants in a sample of row groups; title, abstract, claims, classification and dates only.")
def _(get):
    import pyarrow.parquet as pq
    T = lambda v: next((z["text"] for z in v or [] if z["language"] == "en"), "")
    for part, gs in ((2, (0, 9, 17)), (21, (3, 12)), (40, (5, 14))):
        f = pq.ParquetFile(Remote(get, "https://huggingface.co/datasets/labofsahil/patents-publications-dataset/resolve/main/patents-publications-%012d.parquet" % part)); C = "publication_number country_code kind_code title_localized abstract_localized claims_localized cpc filing_date grant_date".split()
        for g in gs:
            if g >= f.metadata.num_row_groups: continue
            for x in f.read_row_group(g, columns=C).to_pylist():
                if x["country_code"] != "US" or x["kind_code"] not in ("A", "B1", "B2") or not x["claims_localized"] or not x["cpc"]: continue
                c = next((z["code"] for z in x["cpc"] if z["first"]), x["cpc"][0]["code"])
                yield {"id": x["publication_number"], "title": T(x["title_localized"])[:300], "abstract": T(x["abstract_localized"])[:1800], "claims": T(x["claims_localized"])[:9000], "cpc_first": c, "cpc_all": sorted({z["code"][:4] for z in x["cpc"]}), "filed": str(x["filing_date"]), "granted": str(x["grant_date"])}

def bva(get, runs):
    import urllib.error
    def walk(a):
        y, pre, step, n, first, m = (*a, 0, 1)[:6]; out = []; gone = 0          # first number and month of a later start
        for k in range(first + 1 + h(y, pre) % 40, first + step * n, step):
            for mm in range(m, min(13, m + 3)):
                u = "https://www.va.gov/vetapp%d/Files%d/%s%06d.txt" % (y, mm, pre + str(y), k)
                try: t = get.open(u).read().decode("latin-1")
                except urllib.error.HTTPError as e:
                    if e.code in (404, 410): continue          # no such file; a 403 would be a refusal, and stops the fetch
                    raise
                if "Citation Nr" in t[:200]: m = mm; break
            else:
                gone += 1
                if gone > 12: break
                continue
            gone = 0; t = t.replace("\r", "")
            if TENDER.search(t): continue
            t = re.split(r"\n[^\n]{0,60}\n+\s*(?:Acting )?Veterans Law Judge", t)[0]; out.append({"id": u.split("/")[-1][:-4], "url": u, "date": (re.search(r"Decision Date:\s*(\S+)", t) or [0, ""])[1], "text": unname(clean(t))[:14000]})
        return out
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(walk, runs): yield from r

def govuk(get, fmt, fields, pages, keep):
    U = "https://www.gov.uk/api/search.json?filter_format=%s&order=public_timestamp&count=100&fields=title,link,indexable_content,tribunal_decision_decision_date,%s&start=%d"
    def parse(u, b): return [z for z in (keep(x) for x in json.loads(b)["results"]) if z] or [None]
    for r in many(get, [U % (fmt, fields, 100 * p) for p in pages], parse): yield from (x for x in r if x)
@source("va-board-of-veterans-appeals-decisions", "legal", "US Department of Veterans Affairs, Board of Veterans' Appeals", "US government work", "https://www.va.gov/web-policies/", "https://www.index.va.gov/search/va/bva.jsp",
        "Every 35th decision of 2022 to 2025. The Board removes the identity of the veteran before it publishes; names of judges and lawyers are cut here.")
def _(get): yield from bva(get, [(y, p, 35, 1090) for y in (25, 24, 23, 22) for p in ("A", "")])
@source("va-board-of-veterans-appeals-decisions-2026", "legal", "US Department of Veterans Affairs, Board of Veterans' Appeals", "US government work", "https://www.va.gov/web-policies/", "https://www.index.va.gov/search/va/bva.jsp",
        "Every 25th decision of January to April 2026. The Board removes the identity of the veteran before it publishes; names of judges and lawyers are cut here.")
def _(get): yield from bva(get, [(26, p, 25, 1600) for p in ("A", "")])
@source("va-board-of-veterans-appeals-decisions-2026-later", "legal", "US Department of Veterans Affairs, Board of Veterans' Appeals", "US government work", "https://www.va.gov/web-policies/", "https://www.index.va.gov/search/va/bva.jsp",
        "Every 50th decision from the end of June 2026 on. The Board removes the identity of the veteran before it publishes; names of judges and lawyers are cut here.")
def _(get): yield from bva(get, [(26, "A", 50, 320, 60000, 6), (26, "A", 50, 320, 76000, 7), (26, "A", 50, 600, 92000, 9), (26, "", 25, 500, 7000, 6)])

@source("uk-employment-tribunal-decisions", "legal", "HM Courts & Tribunals Service, on GOV.UK", "Open Government Licence v3.0", "https://www.gov.uk/help/terms-conditions", "https://www.gov.uk/employment-tribunal-decisions", "A sample of pages; decisions with reasons. The names of parties, witnesses and judges are removed: every name with a title, every given name in the 1990 US census list with the word after it, and every pair of capitalised words that the decisions never use in lower case.")
def _(get):
    P = people(get)
    def keep(x):
        t = x.get("indexable_content") or ""; t = re.sub(r"(?s)(?:Public |online )?access to employment tribunal decisions.{0,1500}?(?:rules-and-legislation-practice-directions/?|parties in a case\.?)", " ", t); ti = re.split(r":\s*\d", x["title"])[0]; p = re.split(r"\s+[vV]s?\.?\s+", ti)
        if len(t) < 6000 or TENDER.search(t) or len(p) < 2: return
        i = t.find("Case N"); t = clean(re.sub(r"(?m)^\s*(?:Case N\w+:?.*|\d{1,3}|Code P|Page \d+.*|.*of \d+)\s*$", "", t[max(i, 0):])); m = re.search(r"\n\s*(?:FULL |WRITTEN |SUMMARY )?REASONS\b", t); j = re.search(r"\bJUDGMENT\b", t)
        if not m or not j or m.start() < j.start(): return
        return {"id": x["link"], "date": x.get("tribunal_decision_decision_date"), "categories": x.get("tribunal_decision_categories") or [], "judgment": (t[j.end():m.start()], p), "reasons": (t[m.end():m.end() + 40000], p)}
    R = list(govuk(get, "employment_tribunal_decision", "tribunal_decision_categories", range(0, 1360, 3), keep)); C = Counter(w for x in R for w in set(re.findall(r"\b[a-z][a-z'’-]+", x["reasons"][0]))); V = {w for w, n in C.items() if n > 4}
    for x in R:
        for k, n in (("judgment", 2500), ("reasons", 15000)): t, p = x[k]; x[k] = unname(t, *p, who=P, vocab=V)[:n]
        x["id"] = "et-%012x" % (h(x["id"]) & 0xffffffffffff); yield x      # the page address holds the name of the claimant, so it is not kept
ONPERSONS = re.compile(r"(?i)\bappoint|nominat|restrictive measures|members and alternate|renewing the (?:Governing|Management|Administrative)|Al-?Qaida|Taliban|\bpersons and entities\b|\bstaff\b|vacanc")        # acts about persons: the correction is often the name of one
@source("eu-corrigenda", "legal", "Publications Office of the European Union (CELLAR)", "CC BY 4.0", "https://eur-lex.europa.eu/content/legal-notice/legal-notice.html", "https://eur-lex.europa.eu/", "English corrigenda to regulations, directives and decisions, 2010 to 2026, with the words as first published and as corrected.")
def _(get):
    def quarter(a): return sparql(get, 'SELECT DISTINCT ?c ?d ?m WHERE { ?w cdm:resource_legal_corrects_resource_legal ?o ; cdm:resource_legal_id_celex ?c ; cdm:work_date_document ?d . FILTER(?d >= "%s"^^xsd:date && ?d < "%s"^^xsd:date) ?e cdm:expression_belongs_to_work ?w ; cdm:expression_uses_language %s . ?m cdm:manifestation_manifests_expression ?e ; cdm:manifestation_type ?t . FILTER(str(?t)="xhtml") }' % (*a, ENG))
    Q = [("%d-%02d-01" % (y, m), "%d-%02d-01" % (y + (m == 10), (m + 2) % 12 + 1)) for y in range(2010, 2027) for m in (1, 4, 7, 10)]; L = {}
    with ThreadPoolExecutor(1) as ex:
        for r in ex.map(quarter, Q): L.update({x["m"] + "/DOC_1": x for x in r if x["c"].startswith("3")})
    def parse(u, b):
        t = plain(b.decode("utf-8", "replace")).strip()[:9000]; return None if ONPERSONS.search(t[:900]) else {"celex": L[u]["c"], "date": L[u]["d"], "text": t}
    yield from many(get, sorted(L, key=lambda u: h("corr", u))[:6500], parse, headers={"Accept": "*/*"})

@source("cuad-contracts", "legal", "The Atticus Project, from exhibits filed with the SEC", "CC BY 4.0", "https://huggingface.co/datasets/theatticusproject/cuad", "https://www.atticusprojectai.org/cuad", "Only the text of the 510 contracts is used. The annotations of the dataset are not used. Names of persons (a given name in the 1990 US census list with the word after it, and names with a title), mail addresses and telephone numbers are removed.")
def _(get):
    P = people(get) - set("Santa Hong See Page Nova Del San Von Van King Morgan Merrill Grant Price Royal Chase Wells Sterling Lloyd".split())      # places, headings and firms in these contracts
    for x in get.json("https://huggingface.co/datasets/theatticusproject/cuad/resolve/main/CUAD_v1/CUAD_v1.json", timeout=300)["data"]: yield {"title": x["title"], "text": fullnames("\n".join(p["context"] for p in x["paragraphs"]), P)}

SCT = re.compile(r"((?:[A-Z][\w.'’&-]*|of|the|and|for|ex|rel\.|&)(?: (?:[A-Z][\w.'’&-]*|of|the|and|for|ex|rel\.|&|in|on|re)){0,7} v\. [A-Z][\w.'’&-]*(?: (?:[A-Z][\w.'’&-]*|of|the|and|for|ex|rel\.|&|in|on)){0,8}),? (\d{1,3} U\. ?S\. \d{1,4})")
def opinion(t, name, people_):
    """Take the names of persons out of an opinion, but keep the titles of Supreme Court cases it cites."""
    keep = []; t = re.sub(r"\b(Judge|Justice|JUDGE|JUSTICE|JJ?)\.\s*", r"\1: ", t)
    def hold(m): keep.append(m.group()); return "⟦%d⟧" % (len(keep) - 1)
    who = [w.title() for side in re.split(r"\s+v\.\s+|;|\band\b", name) for u in [re.findall(r"\b[A-Z][A-Z'’-]{2,}\b", side)] if u and not ORG.search(" ".join(u) + side[-14:]) for w in u]     # the reporter prints surnames in capitals
    t = unname(SCT.sub(hold, t), *who, who=people_); return re.sub(r"⟦(\d+)⟧", lambda m: keep[int(m.group(1))], t)
COLD = "https://huggingface.co/datasets/harvard-lil/cold-cases/resolve/main/"
CIRC = {"Court of Appeals for the %s Circuit" % k: v for k, v in {"First": "1st Cir.", "Second": "2d Cir.", "Third": "3d Cir.", "Fourth": "4th Cir.", "Fifth": "5th Cir.", "Sixth": "6th Cir.", "Seventh": "7th Cir.", "Eighth": "8th Cir.", "Ninth": "9th Cir.", "Tenth": "10th Cir.", "Eleventh": "11th Cir.", "D.C.": "D.C. Cir.", "District of Columbia": "D.C. Cir.", "Federal": "Fed. Cir."}.items()}
@source("cold-cases-federal-appeals", "legal", "Harvard Law School Library Innovation Lab, COLD Cases, from CourtListener's bulk data", "CC0 1.0", "https://huggingface.co/datasets/harvard-lil/cold-cases", "https://huggingface.co/datasets/harvard-lil/cold-cases",
        "Read by byte range: one row group in each of fourteen files; decisions of the federal courts of appeals printed in the Federal Reporter, Second and Third Series. Two kinds of row. `opinion`: the opinions, each with its type. `record`: title, court, date and citation of the cases in which every party is an organization or a government; a title with a given name, an initial or a word such as debtor or warden is left out. Names of persons are removed, except in the titles of Supreme Court cases.")
def _(get):
    import pyarrow.parquet as pq; P = people(get); C = "id slug date_filed date_filed_is_approximate case_name case_name_full citations court_full_name opinions.list.element.type opinions.list.element.opinion_text".split()
    F = sorted(x["path"] for x in json.loads(get.text("https://huggingface.co/api/datasets/harvard-lil/cold-cases/tree/main")) if x["path"].endswith(".parquet"))
    role = {"020lead": "majority", "030concurrence": "concurrence", "040dissent": "dissent"}
    def body(t):
        t = re.sub(r"\n\s*\d{1,3}\n", "\n", html.unescape(t)); m = re.search(r"(?:Circuit|District|Chief|Senior) Judges?\s*[.:]\s*\n|(?i:per curiam)[.:]?\s*\n", t[:9000]); return clean(t[m.end():]) if m else ""
    for n, path in enumerate(F[::2][:14]):
        f = pq.ParquetFile(Remote(get, COLD + path)); T = f.read_row_group(n % f.num_row_groups, columns=C)
        k = [i for i, c in enumerate(T.column("citations").to_pylist()) if any(re.fullmatch(r"\d+ F\.[23]d \d+", z) for z in c or [])]
        for x in T.take(k).to_pylist():
            ops = [(o["type"], o["opinion_text"] or "") for o in x["opinions"] or []]; whole = " ".join(t for _, t in ops); full = x["case_name_full"] or x["case_name"] or ""; name = x["case_name"] or full; c = CIRC.get(x["court_full_name"])
            if not c or len(whole) < 1500 or TENDER.search(whole) or x["date_filed_is_approximate"]: continue
            base = {"kind": "", "id": str(x["id"]), "part": 0, "cite": next(z for z in x["citations"] if re.fullmatch(r"\d+ F\.[23]d \d+", z)), "name": "", "court": x["court_full_name"], "court_short": c, "date": str(x["date_filed"]), "type": "", "text": "", "url": "https://huggingface.co/datasets/harvard-lil/cold-cases"}          # the direct address holds the names of the parties
            side = re.split(r"\s+v\.\s+", clean(name))
            if len(side) == 2 and all(ORG.search(a) for a in side) and len(name) < 150 and x["slug"] and not maybe_person(name, P): yield {**base, "kind": "record", "name": clean(name), "url": "https://www.courtlistener.com/opinion/%s/%s/" % (x["id"], x["slug"])}
            parts = [(role[t], clean(html.unescape(b))) for t, b in ops if t in role]
            if len({a for a, _ in parts}) < 2 or parts[0][0] != "majority": parts = [("combined", body(ops[0][1]))] if len(ops) == 1 and ops[0][1].count(" U.S. ") > 1 else []
            for i, (a, b) in enumerate(parts):
                if len(b) > 900: yield {**base, "kind": "opinion", "part": i, "type": a, "text": opinion(b[:9500], full + ";" + name, P)[:9000]}

AAO = {"B2": "eb1a", "B3": "eb1b", "B4": "eb1c", "B5": "eb2", "B6": "eb3", "B7": "eb5", "C1": "religious", "D2": "h1b", "D7": "l1", "D8": "o1", "D6": "fiance", "E2": "citizenship"}
@source("uscis-administrative-appeals-office-decisions", "legal", "US Citizenship and Immigration Services, Administrative Appeals Office", "US government work", "https://www.uscis.gov/website-policies", "https://www.uscis.gov/administrative-appeals/aao-decisions/aao-non-precedent-decisions", "Non-precedent decisions on twelve kinds of petition. The Office removes names before it publishes. Petitions of victims of crime or abuse are not fetched.")
def _(get):
    get.pause = 10          # the crawl delay in the site's robots.txt
    import pypdf, urllib.parse, logging; logging.disable(logging.ERROR); B = defaultdict(list)
    for p in range(0, 330, 2):
        for u in re.findall(r'href="(/sites/default/files/err/[^"]+\.pdf)"', get.text("https://www.uscis.gov/administrative-appeals/aao-decisions/aao-non-precedent-decisions?page=%d&items_per_page=100" % p)):
            c = re.match(r"\w*", urllib.parse.unquote(u).split("/")[5]).group()          # the whole code: C10 is not C1
            if c in AAO: B[c].append(u)
        if all(len(B[c]) >= 420 for c in AAO): break
    def parse(u, b):
        try: t = clean("\n".join(g.extract_text() or "" for g in pypdf.PdfReader(io.BytesIO(b)).pages[:14]))
        except Exception: return None
        return None if len(t) < 1500 or TENDER.search(t) else {"id": u.split("/")[-1][:-4], "url": u, "folder": urllib.parse.unquote(u).split("/")[7], "text": unname(t)[:12000]}
    yield from many(get, ["https://www.uscis.gov" + u for c in sorted(B) for u in sorted(set(B[c]), key=lambda u: h("aao", u))[:330]], parse, workers=1)

# ------------------------------------------------------------------ courts: the federal civil docket
NOS = dict(x.split(" ", 1) for x in "110 Insurance|120 Marine contract actions|130 Miller Act|140 Negotiable instruments|150 Overpayments and enforcement of judgments|151 Overpayments under the Medicare Act|152 Recovery of defaulted student loans|153 Recovery of overpayments of veterans' benefits|160 Stockholders' suits|190 Other contract actions|195 Contract product liability|196 Contract franchise|210 Land condemnation|220 Foreclosure|230 Rent, lease, ejectment|240 Torts to land|245 Tort product liability|290 Other real property actions|310 Airplane personal injury|315 Airplane product liability|320 Assault, libel and slander|330 Federal employers' liability|340 Marine personal injury|345 Marine product liability|350 Motor vehicle personal injury|355 Motor vehicle product liability|360 Other personal injury|362 Medical malpractice|365 Personal injury, product liability|367 Health care and pharmaceutical personal injury|368 Asbestos personal injury|370 Other fraud|371 Truth in lending|375 False Claims Act|380 Other personal property damage|385 Property damage, product liability|400 State reapportionment|410 Antitrust|422 Bankruptcy appeal|423 Bankruptcy withdrawal|430 Banks and banking|440 Other civil rights|441 Voting rights|442 Civil rights, employment|443 Civil rights, housing and accommodations|444 Civil rights, welfare|445 Americans with Disabilities Act, employment|446 Americans with Disabilities Act, other|448 Education|450 Interstate commerce|462 Naturalization application|463 Habeas corpus, alien detainee|465 Other immigration actions|470 Civil racketeering (RICO)|480 Consumer credit|490 Cable and satellite TV|510 Prisoner's motion to vacate sentence|530 Prisoner's habeas corpus petition|540 Prisoner's mandamus and other petitions|550 Prisoner civil rights|555 Prison conditions|560 Civil detainee|610 Agricultural acts|620 Food and drug acts|625 Drug-related seizure of property|640 Railroad and trucks|650 Airline regulations|660 Occupational safety and health|690 Other forfeiture and penalty suits|710 Fair Labor Standards Act|720 Labor-management relations|730 Labor-management reporting and disclosure|740 Railway Labor Act|751 Family and Medical Leave Act|790 Other labor litigation|791 Employee Retirement Income Security Act|820 Copyright|830 Patent|835 Patent, abbreviated new drug application|840 Trademark|850 Securities, commodities, exchange|861 Medicare (1395ff)|862 Black lung|863 Social Security disability, worker or widow|864 Supplemental Security Income|865 Social Security retirement and survivors|870 Tax suits|871 IRS third-party suits|890 Other statutory actions|891 Agricultural acts|893 Environmental matters|895 Freedom of Information Act|896 Arbitration|899 Administrative Procedure Act review|950 Constitutionality of state statutes".split("|"))
ST = dict(x.split(":") for x in "al:Alabama ak:Alaska az:Arizona ar:Arkansas ca:California co:Colorado ct:Connecticut de:Delaware dc:District_of_Columbia fl:Florida ga:Georgia gu:Guam hi:Hawaii id:Idaho il:Illinois in:Indiana ia:Iowa ks:Kansas ky:Kentucky la:Louisiana me:Maine md:Maryland ma:Massachusetts mi:Michigan mn:Minnesota ms:Mississippi mo:Missouri mt:Montana ne:Nebraska nv:Nevada nh:New_Hampshire nj:New_Jersey nm:New_Mexico ny:New_York nc:North_Carolina nd:North_Dakota nmi:Northern_Mariana_Islands oh:Ohio ok:Oklahoma or:Oregon pa:Pennsylvania pr:Puerto_Rico ri:Rhode_Island sc:South_Carolina sd:South_Dakota tn:Tennessee tx:Texas ut:Utah vt:Vermont va:Virginia vi:Virgin_Islands wa:Washington wv:West_Virginia wi:Wisconsin wy:Wyoming".split())
DIV = {"n": "Northern ", "s": "Southern ", "e": "Eastern ", "w": "Western ", "m": "Middle ", "c": "Central ", "": ""}
def district(c):
    m = re.fullmatch(r"(nmi|[a-z]{2})([nsewmc]?)d", c or ""); return "%sDistrict of %s" % (DIV[m.group(2)], ST[m.group(1)].replace("_", " ")) if m and m.group(1) in ST else ""
def day(d, wd=False): return ("%s, " % d.strftime("%A") if wd else "") + "%d %s %d" % (d.day, MON[d.month - 1], d.year)
def when(s): s = str(s or "")[:10]; return dt.date.fromisoformat(s) if re.fullmatch(r"\d{4}-\d\d-\d\d", s) else None
ORIGIN = {"1": "Filed in this court", "2": "Removed from a state court", "3": "Sent back by the court of appeals", "4": "Reopened", "5": "Transferred from another district", "6": "Transferred for multidistrict litigation", "13": "Filed in this court as part of a multidistrict litigation"}
JUR = {"1": "The United States is the plaintiff", "2": "The United States is the defendant", "3": "Federal question", "4": "Diversity of citizenship"}
def docket(x):
    m = x["monetary_demand"]; t = "Court: US District Court, %s\nFiled: %s\nHow the case came: %s\nBasis of jurisdiction: %s\nNature of suit: %s" % (district(x["district_id"]), day(x["date_filed"]), ORIGIN[x["origin"]], JUR[x["jurisdiction"]], NOS[x["nature_of_suit"]])
    if x["section"]: t += "\nStatute cited: %ssection %s" % ("title %s, " % x["title"].lstrip("0") if x["title"].strip("0 ") else "", x["section"].lstrip("0"))
    if m not in ("", "0"): t += "\nAmount demanded: %s" % ("$9,999,000 or more" if m == "9999" else money(float(m) * 1000))
    if x["class_action"] == "t": t += "\nFiled as a class action"
    if x["pro_se"] in ("1", "2", "3"): t += "\nWithout a lawyer: %s" % {"1": "the plaintiff", "2": "the defendant", "3": "both sides"}[x["pro_se"]]
    return t
def cases(where, n):
    for x in rows("select * from {fjc-integrated-database-civil} where date_filed is not null and date_terminated >= date_filed and %s order by hash(id || 'k') limit %d" % (where, n)):
        if x["nature_of_suit"] in NOS and x["origin"] in ORIGIN and x["jurisdiction"] in JUR and district(x["district_id"]): yield x
FJCU = "https://www.fjc.gov/research/idb"; CASE = lambda x: "%s-%s-%s" % (x["district_id"], x["office"], x["docket_number"])

ENDS = {"12": "agreed", "13": "agreed", "5": "agreed", "2": "dismissed", "3": "dismissed", "4": "default", "6": "decided", "7": "decided", "8": "decided", "9": "decided", "0": "elsewhere", "1": "elsewhere", "10": "elsewhere", "11": "elsewhere"}
@family("civil_case_ending", "courts", "choice", "later_record", "forecast", "How did this federal civil case end?",
        {"agreed": "Settled, withdrawn or closed by a consent judgment", "decided": "Judgment by the court or a jury, on a motion or after trial", "default": "Default judgment", "dismissed": "Dismissed for want of prosecution or lack of jurisdiction", "elsewhere": "Sent to another court or agency"},
        "The disposition code the clerk's office reported when the case closed, in the Federal Judicial Center's Integrated Database. The codes are grouped into five endings; 'other' dismissals and judgments and statistical closings are left out.", ["fjc-integrated-database-civil"], numeric=True, cap=22000, balance=2.5, decision="Set the litigation budget and strategy when a case is opened")
def _():
    for x in cases("disposition in ('%s') and year(date_filed) between 1987 and 2019" % "','".join(ENDS), 90000):
        yield Cand(CASE(x), docket(x), ENDS[x["disposition"]], None, x["id"], FJCU, {"disposition code": x["disposition"], "closed": x["date_terminated"]}, date=str(x["date_terminated"]))

HOW = {"6": "Decided on a motion before trial", "7": "Decided by a jury verdict", "8": "Decided by a directed verdict", "9": "Decided by a judge after a trial"}
@family("civil_judgment_winner", "courts", "noul", "later_record", "forecast", "The court has given judgment in this federal civil case. Was the judgment for the plaintiff?", YN,
        "The 'judgment for' code the clerk's office reported when the case closed, in the Federal Judicial Center's Integrated Database. Judgments for both sides, unknown, by consent and by default are left out.", ["fjc-integrated-database-civil"], numeric=True, cap=16000, balance=1.2, decision="Value a claim before trial")
def _():
    for x in cases("disposition in ('6','7','8','9') and judgment in ('1','2')", 60000):
        yield Cand(CASE(x), docket(x) + "\nHow it was decided: " + HOW[x["disposition"]], "yes" if x["judgment"] == "1" else "no", None, x["id"], FJCU, {"judgment code": x["judgment"], "disposition code": x["disposition"]}, date=str(x["date_terminated"]))

SPAN = {"0": "Under 3 months", "1": "3 to 6 months", "2": "6 to 12 months", "3": "1 to 2 years", "4": "More than 2 years"}
@family("civil_case_duration", "courts", "score", "later_record", "forecast", "How long did this federal civil case stay open?", SPAN,
        "The filing and closing dates the clerk's office reported, in the Federal Judicial Center's Integrated Database. Cases sent to another court are left out.", ["fjc-integrated-database-civil"], numeric=True, cap=20000, balance=1.6, decision="Tell a client how long the case will take")
def _():
    for x in cases("disposition not in ('','0','1','10','11','18') and year(date_filed) between 1987 and 2018", 60000):
        n = (x["date_terminated"] - x["date_filed"]).days
        if any(abs(n - k) < 6 for k in (91, 182, 365, 730)): continue
        yield Cand(CASE(x), docket(x), str(sum(n > k for k in (91, 182, 365, 730))), None, x["id"], FJCU, {"closed": x["date_terminated"], "days": n}, date=str(x["date_terminated"]))

def holidays(y):
    """The legal holidays of Rule 26(a)(6)(A) on the day they fall, with the observed day beside a weekend one."""
    def nth(m, wd, n):
        d = dt.date(y, m, 1); d += dt.timedelta((wd - d.weekday()) % 7 + 7 * (n - 1)); return d
    last = dt.date(y, 5, 31); last -= dt.timedelta(last.weekday()); F = [(dt.date(y, 1, 1), "New Year's Day"), (dt.date(y, 7, 4), "Independence Day"), (dt.date(y, 11, 11), "Veterans Day"), (dt.date(y, 12, 25), "Christmas Day")] + ([(dt.date(y, 6, 19), "Juneteenth")] if y >= 2021 else [])
    return sorted(F + [(nth(1, 0, 3), "Birthday of Martin Luther King, Jr."), (nth(2, 0, 3), "Washington's Birthday"), (last, "Memorial Day"), (nth(9, 0, 1), "Labor Day"), (nth(10, 0, 2), "Columbus Day"), (nth(11, 3, 4), "Thanksgiving Day")])
@family("appeal_deadline", "courts", "choice", "arithmetic", "compute", "What is the last day to file a notice of appeal? The notice is due within 30 days after judgment is entered, or within 60 days if the United States is a party. Do not count the day of entry. If the last day is a Saturday, a Sunday or a listed holiday, the time runs to the next day that is none of these.", None,
        "Counted by code under the rule in the question, a short form of Federal Rules of Appellate Procedure 4(a)(1) and 26(a). The closing date in the Federal Judicial Center's file stands for the day judgment was entered. Dates near a holiday that falls on a weekend are left out.", ["fjc-integrated-database-civil"], numeric=True, cap=14000, decision="Docket the deadline for an appeal")
def _():
    D = dt.timedelta
    for x in cases("disposition in ('6','7','8','9') and judgment in ('1','2') and year(date_terminated) >= 1988", 60000):
        e = x["date_terminated"]; r = rng("appeal", x["id"]); us = x["jurisdiction"] in ("1", "2"); H = {d: n for y in (e.year, e.year + 1) for d, n in holidays(y)}; near = {d + D(k) for d in H if d.weekday() > 4 for k in (-1, 0, 1)}
        def roll(d, s=1):
            while d.weekday() > 4 or d in H: d += D(s)
            return d
        raw = e + D(60 if us else 30); a = roll(raw); other = roll(e + D(30 if us else 60))
        if e.weekday() > 4 or raw in near or a in near or (raw == a and r.random() < .45): continue
        w = [raw if raw != a else a + D(1), roll(raw - D(1), -1), other, a + D(r.choice([2, 3, 4])), roll(raw - D(r.choice([2, 7])), -1)]; opt, l = lettered(r, day(a), [day(d) for d in w][:5]); hs = [(d, n) for d, n in sorted(H.items()) if e <= d <= e + D(75) and d.weekday() < 5]
        yield Cand(CASE(x), "Court: US District Court, %s\nNature of suit: %s\nThe United States: %s\nJudgment entered: %s\nHolidays in the next 75 days: %s" % (district(x["district_id"]), NOS[x["nature_of_suit"]], {"1": "is the plaintiff", "2": "is the defendant"}.get(x["jurisdiction"], "is not a party"), day(e, True), "; ".join("%s (%s)" % (day(d, True), n) for d, n in hs) or "none"),
                   l, opt, x["id"], FJCU, {"entered": e, "days": 60 if us else 30, "before moving off a weekend or holiday": raw, "deadline": a})

# ------------------------------------------------------------------ sentencing
OFF = dict(x.split(":") for x in "1:Administration of justice|2:Antitrust|3:Arson|4:Assault|5:Bribery or corruption|6:Burglary or trespass|9:Drug possession|10:Drug trafficking|11:Environmental|12:Extortion or racketeering|13:Firearms|14:Food and drug|15:Forgery, counterfeiting or copyright|16:Fraud, theft or embezzlement|17:Immigration|18:Individual rights|20:Manslaughter|21:Money laundering|23:National defense|25:Prison offenses|26:Robbery|28:Stalking or harassing|29:Tax".split("|"))
ADJ = {"AGGROLHI": "Aggravating role", "MITROLHI": "Mitigating role", "OBSTRCHI": "Obstruction of justice", "VULVCTHI": "Vulnerable victim", "OFFVCTHI": "Official victim", "ABUSHI": "Abuse of trust or special skill", "RSTRVCHI": "Restraint of victim", "FLIGHTHI": "Reckless flight"}
ROM = " I II III IV V VI".split(" "); N0 = lambda v: float(v) if re.fullmatch(r"-?\d+(?:\.\d+)?", v or "") else None
def span(a, b): return "life" if a >= 9996 else "%d months to life" % a if b >= 9996 else "%d to %d months" % (a, b)
def sentenced():
    for x in rows("select * from {ussc-individual-offender-datafiles} order by hash(USSCIDN || fy::varchar)"):
        v = {k: N0(x[k]) for k in ("BASEHI", "COADJLEV", "ACCTRESP", "XFOLSOR", "XCRHISSR", "TOTCHPTS", "XMINSOR", "XMAXSOR", "TOTUNIT", "SENTTOT", "GLMIN", "GLMAX", "STATMIN", "STATMAX")}; yield x, v
SCU = "https://www.ussc.gov/research/datafiles/commission-datafiles"
@family("guideline_range", "sentencing", "choice", "arithmetic", "compute", "Which guideline range applies? Add the levels, take off the reduction for acceptance of responsibility, find the criminal history category from the points, and read the table.", None,
        "Computed by code from the levels and points shown. Only cases where the result equals the final offense level, category and range that the Sentencing Commission published are kept, so career offenders, several count groups and other overrides are left out.", ["ussc-individual-offender-datafiles"], numeric=True, cap=16000, decision="Check the range in a presentence report")
def _():
    T = defaultdict(Counter)
    for x, v in sentenced():
        if None not in (v["XFOLSOR"], v["XCRHISSR"], v["XMINSOR"], v["XMAXSOR"]): T[int(v["XFOLSOR"]), int(v["XCRHISSR"])][int(v["XMINSOR"]), int(v["XMAXSOR"])] += 1
    T = {k: c.most_common(1)[0][0] for k, c in T.items()}
    for x, v in sentenced():
        if None in [v[k] for k in ("BASEHI", "COADJLEV", "ACCTRESP", "XFOLSOR", "XCRHISSR", "TOTCHPTS", "XMINSOR", "XMAXSOR")] or v["TOTUNIT"] != 1 or x["CAROFFLV"] != "0" or x["ARMCRIM"] != "0": continue
        S = [N0(x[k]) or 0 for k in ("ADJ_BHI", "ADJ_CHI", "ADJ_DHI", "ADJ_EHI", "ADJ_FHI", "ADJ_GHI", "ADJ_HHI", "ADJ_IHI", "ADJ_JHI")]; A = {n: N0(x[k]) or 0 for k, n in ADJ.items()}; p = int(v["TOTCHPTS"]); cat = 1 + sum(p >= k for k in (2, 4, 7, 10, 13)); lev = int(v["BASEHI"] + sum(S) + sum(A.values()))
        if lev != v["COADJLEV"] or lev + v["ACCTRESP"] != v["XFOLSOR"] or cat != v["XCRHISSR"] or T.get((int(v["XFOLSOR"]), cat)) != (v["XMINSOR"], v["XMAXSOR"]): continue
        f = int(v["XFOLSOR"]); lo = max(1, f - 4 - h("g", x["USSCIDN"]) % 3); L = [l for l in range(lo, min(44, lo + 10)) if all((l, c) in T for c in range(1, 7))]
        if f not in L or not (sum(S) or any(A.values())): continue
        r = rng("range", x["USSCIDN"], x["fy"]); right = span(*T[f, cat]); w = [span(*T[k]) for k in ((f - int(v["ACCTRESP"]), cat), (f, cat + 1), (f, cat - 1), (f + 1, cat), (f - 1, cat), (f + 2, cat), (f - 2, cat)) if k in T and T[k] != T[f, cat]]; w = list(dict.fromkeys(w)); w = w[:1] + r.sample(w[1:], min(3, len(w) - 1)) if w else []
        opt, l = lettered(r, right, w)
        if len(opt) < 4: continue
        yield Cand("%s-%s" % (x["fy"], x["USSCIDN"]), "Guideline applied: §%s\nBase offense level: %d\n%s%s\nAcceptance of responsibility: %d\nCriminal history points: %d\n\nPoints and category: 0 or 1 = I; 2 or 3 = II; 4 to 6 = III; 7 to 9 = IV; 10 to 12 = V; 13 or more = VI\n\nSentencing table, months in prison\nLevel | %s\n%s" % (
            x["GDLINEHI"], v["BASEHI"], "".join("Specific offense characteristic: %+d\n" % s for s in S if s), "\n".join("%s: %+d" % z for z in A.items() if z[1]) or "Other adjustments: none", v["ACCTRESP"], p, " | ".join(ROM[1:]), "\n".join("%d | %s" % (k, " | ".join(span(*T[k, c]).replace(" to ", "-").replace(" months", "") for c in range(1, 7))) for k in L)),
            l, opt, "%s-%s" % (x["fy"], x["USSCIDN"]), SCU, {"final offense level": f, "category": ROM[cat], "published range": right}, date=str(x["fy"]))

WHERE = {"0": "within", "1": "above", "6": "above", "2": "government", "3": "government", "4": "government", "7": "government", "5": "below", "8": "below"}
@family("sentence_vs_guideline_range", "sentencing", "choice", "publisher_field", "forecast", "Where did the judge set the sentence against the guideline range?", {"within": "Within the range", "above": "Above the range", "government": "Below the range, on the government's motion or with its support", "below": "Below the range, without the government's support"},
        "The field 'sentence relative to the guideline range' that the Sentencing Commission coded from the court's statement of reasons. The guideline facts come from the same record; the sentence itself is withheld.", ["ussc-individual-offender-datafiles"], numeric=True, cap=20000, balance=2, decision="Advise on the likely sentence")
def _():
    for x, v in sentenced():
        l = WHERE.get(x["SENTRNGE"])
        if not l or None in (v["XFOLSOR"], v["XCRHISSR"], v["GLMIN"], v["GLMAX"], v["BASEHI"]) or x["OFFGUIDE"] not in OFF: continue
        st = v["STATMIN"]; A = [n for k, n in ADJ.items() if N0(x[k])]
        yield Cand("%s-%s" % (x["fy"], x["USSCIDN"]), "Fiscal year: %d\nOffense: %s\nGuideline applied: §%s\nCounts of conviction: %s\nConviction by: %s\nBase offense level: %d\nAdjustments: %s\nFinal offense level: %d\nCriminal history category: %s%s\nCareer offender: %s\nGuideline range: %s\nStatutory minimum: %s" % (
            x["fy"], OFF[x["OFFGUIDE"]], x["GDLINEHI"], x["NOCOUNTS"], {"0": "plea", "1": "trial"}.get(x["NEWCNVTN"], "not recorded"), v["BASEHI"], ", ".join(A).lower() or "none", v["XFOLSOR"], ROM[int(v["XCRHISSR"])], " (%d points)" % v["TOTCHPTS"] if v["TOTCHPTS"] is not None else "", "yes" if x["CAROFFLV"] not in ("0", "") else "no", span(v["GLMIN"], v["GLMAX"]), "none" if not st else "%d months" % st if st < 9996 else "life"),
            l, None, "%s-%s" % (x["fy"], x["USSCIDN"]), SCU, {"SENTRNGE": x["SENTRNGE"], "sentence in months": x["SENTTOT"]}, date=str(x["fy"]))

# ------------------------------------------------------------------ trademarks and patents
NICE = dict(x.split(":", 1) for x in "001:Industrial chemicals and adhesives|002:Paints, varnishes, inks and dyes|003:Cosmetics, toiletries and cleaning preparations|004:Industrial oils, fuels and candles|005:Pharmaceuticals, dietary supplements and medical preparations|006:Common metals and metal goods|007:Machines, machine tools and motors|008:Hand tools, cutlery and razors|009:Computers, software, electronics and scientific instruments|010:Medical apparatus and instruments|011:Lighting, heating, cooling and plumbing apparatus|012:Vehicles and their parts|013:Firearms, ammunition and fireworks|014:Jewelry, watches and precious metals|015:Musical instruments|016:Paper goods, printed matter and stationery|017:Rubber, plastic and insulating materials, not finished goods|018:Leather goods, bags and luggage|019:Building materials, not of metal|020:Furniture and goods of wood or plastic|021:Household utensils, glassware and containers|022:Ropes, nets, tents and sacks|023:Yarns and threads|024:Fabrics, bedding and household linen|025:Clothing, footwear and headwear|026:Lace, buttons, ribbons and hair accessories|027:Carpets, rugs and floor coverings|028:Toys, games and sporting goods|029:Meat, dairy, processed fruit and vegetables, snacks from them|030:Coffee, tea, bakery goods, confectionery, sauces and spices|031:Fresh produce, live plants, seeds and animal feed|032:Beer, soft drinks, water and juices|033:Wine and spirits|034:Tobacco and smokers' articles|035:Advertising, business management and retail services|036:Insurance, banking and real estate services|037:Construction, repair and installation services|038:Telecommunications services|039:Transport, storage and travel services|040:Treatment of materials and custom manufacturing|041:Education, training, entertainment and sporting services|042:Scientific, design, software and technology services|043:Restaurants, catering and temporary lodging|044:Medical, veterinary, beauty and agricultural services|045:Legal, security and personal services".split("|"))
def marks(where, n):
    for x in rows("select * from (select * from {uspto-trademark-case-files} union all by name select * from {uspto-trademark-case-files-2022-2026}) where %s order by hash(serial_no || 't') limit %d" % (where, n)):
        if TENDER.search(" ".join(x["goods"])) or not x["filing_dt"]: continue
        x["goods"] = [(g[:3], clean(g[4:], 900)) for g in dict.fromkeys(x["goods"])]; yield x          # the file lists the statement twice for 2025 and the first half of 2026
def tmu(x): return "https://tsdr.uspto.gov/#caseNumber=%s&caseType=SERIAL_NO&searchType=statusSearch" % x["serial_no"]
def goods(x): return "\n".join("Class %d: %s" % (int(c), g) if c.isdigit() else g for c, g in x["goods"])
def low(s): return s[:1].upper() + s[1:].lower() if s.isupper() else s

@family("trademark_class", "ip-law", "choice", "publisher_field", "classify", "In which international class do these goods or services belong?", {str(int(k)): v for k, v in NICE.items()},
        "The international class of the statement of goods and services in the USPTO case file. Only applications in one class. The class names are short descriptions written for this benchmark.", ["uspto-trademark-case-files", "uspto-trademark-case-files-2022-2026"], cap=18000, decision="Classify the goods and services in a trademark application")
def _():
    for x in marks("len(classes)=1 and len(list_distinct(goods))=1", 90000):
        c, g = x["goods"][0]
        if c not in NICE or len(g) < 12 or re.search(r"(?i)\bclass(?:es)?\b|\*|\[|\bU\.? ?S\.? CL", g): continue
        yield Cand(x["serial_no"], "Goods or services: " + low(clean(g, 700)), str(int(c)), None, x["serial_no"], tmu(x), {"class": c}, date=str(x["filing_dt"]))

QUO = re.compile(r"[\"“”']([^\"“”]{2,80})[\"“”']"); SMALL = set("THE A AN OF AND FOR IN ON TO & BY AT WITH YOUR MY OUR IS IT".split())
DISCLAIMER = re.compile(r"(?is)(?:no claim is made to the exclusive right to use\s*)?[\s\"“”']*[^\"“”]{2,80}[\s\"“”'.,]*(?:apart from the mark as shown\.?)?\s*")
@family("trademark_disclaimer", "ip-law", "choice", "publisher_field", "classify", "The examiner required a disclaimer: the applicant claims no exclusive right to some words of the mark apart from the mark as a whole. Which words were disclaimed?", None,
        "The disclaimer statement in the USPTO case file. The other options are other words of the same mark.", ["uspto-trademark-case-files", "uspto-trademark-case-files-2022-2026"], cap=14000, decision="Spot descriptive words in a proposed mark")
def _():
    for x in marks("disclaimer != '' and mark_id_char is not null", 90000):
        if not DISCLAIMER.fullmatch(x["disclaimer"]): continue  # the same field can hold the description of the mark, which also puts words in quotes
        q = QUO.findall(x["disclaimer"].upper()); W = re.findall(r"[A-Z0-9&'.-]+", x["mark_id_char"].upper()); q = [clean(z).strip(" .,") for z in q]
        if len(q) != 1 or not 3 <= len(W) <= 9: continue
        d = q[0].split(); n = len(d); at = [i for i in range(len(W) - n + 1) if W[i:i + n] == d]
        if len(at) != 1 or n >= len(W): continue
        r = rng("dis", x["serial_no"]); S = {" ".join(W[i:i + k]) for k in {1, 2, n} for i in range(len(W) - k + 1)}; S = [s for s in sorted(S) if s != q[0] and not set(s.split()) <= SMALL and s.split()[0] not in SMALL and s.split()[-1] not in SMALL and not set(s.split()) & set(d) - SMALL]; same = [s for s in S if len(s.split()) == n]
        r.shuffle(S); r.shuffle(same); w = list(dict.fromkeys(same[:2] + S))[:4]
        if len(w) < 2: continue
        opt, l = lettered(r, q[0], w); yield Cand(x["serial_no"], "Mark: %s\n%s" % (" ".join(W), clean(goods(x), 900)), l, opt, x["serial_no"], tmu(x), {"disclaimer": x["disclaimer"][:300]}, date=str(x["publication_dt"] or x["registration_dt"] or x["filing_dt"]))

def plus(d, y=0, m=0):
    m += d.month - 1; y += d.year + m // 12; m = m % 12 + 1
    try: return dt.date(y, m, d.day)
    except ValueError: return dt.date(y, m, 28)
TMW = {"none": "Nothing can be filed yet: the next window is not open", "use": "Declaration of use, within its normal year", "use_grace": "Declaration of use, in the grace period", "renew": "Renewal with a declaration of use, within its normal year", "renew_grace": "Renewal with a declaration of use, in the grace period", "expired": "Nothing: the last deadline and its grace period have passed"}
@family("trademark_maintenance_window", "ip-law", "choice", "arithmetic", "compute", "What can the owner of this registration file on the date shown? A declaration of use is due between the fifth and the sixth anniversary of registration. A renewal with a declaration of use is due between the ninth and the tenth anniversary, and again in the year before every tenth anniversary after that. Each has a grace period of six months after its last day.", TMW,
        "Counted by code under the rule in the question, a short form of sections 8 and 9 of the Trademark Act, from real registration dates. The date of the check and the filings since registration are assumptions made by code, and the content says so for the filings. Dates within three days of a boundary are left out.", ["uspto-trademark-case-files", "uspto-trademark-case-files-2022-2026"], numeric=True, cap=14000, balance=1.4, decision="Docket the upkeep of a registration")
def _():
    D = dt.timedelta
    for x in marks("registration_dt is not null and registration_no is not null and mark_id_char is not null", 24000):
        g = x["registration_dt"]; r = rng("8and9", x["serial_no"]); k = r.choice(list(TMW)); ten = r.choice([0, 0, 10]) if k != "use" and k != "use_grace" else 0
        W = {"use": (plus(g, 5), plus(g, 6)), "use_grace": (plus(g, 6), plus(g, 6, 6)), "renew": (plus(g, ten + 9), plus(g, ten + 10)), "renew_grace": (plus(g, ten + 10), plus(g, ten + 10, 6))}
        if k == "none": first = r.random() < .4; a, b = (g, plus(g, 5)) if first else (plus(g, ten + 6 if not ten else 10, 7), plus(g, ten + 9)); done = [] if first else ["use"] + (["renewal at 10 years"] if ten else [])
        elif k == "expired": first = r.random() < .5; a, b = (plus(g, 6, 6), plus(g, 9)) if first else (plus(g, ten + 10, 6), plus(g, ten + 13)); done = [] if first else ["use"] + (["renewal at 10 years"] if ten else [])
        else: a, b = W[k]; done = [] if k.startswith("use") else ["use"] + (["renewal at 10 years"] if ten else [])
        n = (b - a).days
        t = a + D(r.randrange(4, n - 3)); S = {"use": "Assumed: the declaration of use between years 5 and 6 was filed and accepted", "renewal at 10 years": "Assumed: the renewal at 10 years was filed and accepted"}; past = [S[z] for z in done]
        yield Cand(x["serial_no"], "Mark: %s\nRegistration no.: %s\nRegistered: %s\n%s\nDate of the check: %s" % (x["mark_id_char"], x["registration_no"], day(g), "\n".join(past) or "Assumed: nothing has been filed since registration", day(t)), k, None, x["serial_no"], tmu(x), {"registered": g, "check": t, "window": [a, b]})

DEP = re.compile(r"\b(?:of|in|to|by|with|from|under|per)\s+(?:any\s+(?:one\s+)?of\s+)?claim\s+(\d+)\b")
def claims(t):
    t = re.sub(r"\s+", " ", re.sub(r"^\s*(?:What is claimed is|I claim|We claim|The invention claimed is|What is claimed|Claims?)\s*:?\s*", "", t)); out = {}; k = 1; p = 0
    while True:
        m = re.compile(r"(?:(?<=^)|(?<=[.;] )|(?<=\s ))%d\s?\. (?=[A-Z])" % k).search(t, p)
        if not m: break
        if out: out[k - 1] = t[p:m.start()].strip()
        p = m.end(); out[k] = ""; k += 1
    if out: out[k - 1] = t[p:].strip()
    if out and not out[k - 1].endswith("."): out.pop(k - 1)     # cut off at the end of the row
    return out
@family("patent_claim_parent", "ip-law", "choice", "publisher_field", "match", "The dependent claim refers back to one of the claims shown. Which one must it be, so that everything it calls 'the ...' has been introduced before?", None,
        "The claim number printed in the patent. An item is kept only when code finds a part that the dependent claim calls 'the ...' and that is introduced with 'a' or 'an' in the claim it refers to, and in none of the claims offered as wrong options or in the claims those refer to.", ["google-patents-us-grants"], cap=14000, decision="Proofread claim dependencies before filing")
def _():
    for x in rows("select id,title,claims,granted from {google-patents-us-grants} order by hash(id)"):
        C = claims(x["claims"]); up = {}
        for k, t in C.items():
            m = DEP.search(t[:200]); up[k] = int(m.group(1)) if m and int(m.group(1)) < k else 0
            if re.search(r"claims \d|any (?:one )?of|or claim|preceding", t[:260]): up[k] = -1
        def chain(k):
            s = []
            while k > 0 and k in C: s.append(C[k].lower()); k = up[k]
            return " ".join(s), k
        n, all_ = 0, {j: chain(j) for j in C}
        for k, t in C.items():
            p = up[k]
            if p <= 0 or p not in C or not 60 < len(t) < 700 or n >= 2: continue
            low_ = re.sub(r"\s+", " ", t.lower()); m = DEP.search(t[:200]); body = low_[m.end():]; own = C[p].lower()
            T = [z for z in dict.fromkeys(re.findall(r"\b(?:the|said) ((?:[a-z][a-z-]+ ){1,2}[a-z][a-z-]+)", body))]
            def intro(z, s): return z in s and re.search(r"\b(?:an?|at least one|one or more|a plurality of|first|second) (?:[a-z-]+ ){0,2}?%s\b" % re.escape(z), s)
            hit = [z for z in ([" ".join(z.split()[:2]) for z in T] + T) if intro(z, own) and not re.search(r"\b(?:method|claim|system|apparatus|device|wherein|comprising)\b", z)]
            if not hit: continue
            w = [j for j in C if j != p and j < k and all_[j][1] == 0 and not any(z in all_[j][0] for z in hit) and p not in _line(up, j)]
            if len(w) < 2 or all_[p][1] != 0: continue
            r = rng("dep", x["id"], k); r.shuffle(w); O = w[:4] + [p]; r.shuffle(O); q = t[:m.start(1)] + "[?]" + t[m.end(1):]
            if DEP.search(q): continue
            hide = lambda z: re.sub(r"\bclaims? \d+(?:\s*(?:-|to|or|and|,)\s*\d+)*", "an earlier claim", z)
            opt = {LET[i]: "Claim " + LET[i] for i in range(len(O))}; l = LET[O.index(p)]; s = "Patent: %s\n\n%s\n\nDependent claim: %s" % (clean(x["title"]), "\n".join("Claim %s: %s" % (LET[i], clean(hide(C[j]), 650)) for i, j in enumerate(O)), clean(q))
            if any(clean(C[p], 650) != clean(C[p]) and not intro(z, clean(C[p], 650).lower()) for z in hit[:1]) or len(s) > 4200: continue
            n += 1; yield Cand(x["id"], s, l, opt, "%s claim %d" % (x["id"], k), "https://patents.google.com/patent/" + x["id"].replace("-", ""), {"claim": p, "introduced only there": hit[0]}, date=re.sub(r"^(\d{4})(\d\d)(\d\d)$", r"\1-\2-\3", x["granted"]))
def _line(up, k):
    out = set()
    while k > 0 and k not in out: out.add(k); k = up.get(k, 0)
    return out

# ------------------------------------------------------------------ contracts
CLA = re.compile(r"(?m)^[ \t]*(?:Section |SECTION |ARTICLE |Article )?(\d{1,2}(?:\.\d{1,2}){0,2})\.?\s+([A-Z][A-Za-z ,;&/'’-]{3,60})\.[ \t]+(?=[A-Z])([^\n]{120,})")
def signed(title):
    """The day the contract was filed with the SEC, which stands in the file name."""
    m = re.search(r"_(\d\d)_(\d\d)_((?:19|20)\d\d)|_((?:19|20)\d\d)(\d\d)(\d\d)_", title)
    return "" if not m else "%s-%s-%s" % (m[3], m[1], m[2]) if m[3] else "%s-%s-%s" % (m[4], m[5], m[6])
def contracts():
    for x in rows("select title,text from {cuad-contracts} order by title"): yield x["title"], x["text"].replace("\r", "")
CUA = "https://www.atticusprojectai.org/cuad"
@family("contract_clause_heading", "contracts", "choice", "publisher_field", "match", "Which heading did the drafters give this clause?", None,
        "The heading printed in front of the clause in the signed contract, taken out by code. The other options are headings of other clauses in the same contract. The labels of the CUAD annotators are not used.", ["cuad-contracts"], cap=12000, decision="Find and label clauses in contract review")
@veiled("cuad-contracts", "text", cues=False, homes=False)
def _():
    for t, b in contracts():
        D = {}
        for n, hd, c in CLA.findall(b):
            hd = clean(hd).title(); c = re.split(r"(?<=[.;:]) (?=(?:Section |Article )?\d{1,2}\.\d{1,2}(?:\.\d{1,2})?\.? +[A-Z])", clean(c))[0]          # stop where the next numbered clause begins
            if len(c) < 120: continue
            if not re.search(r"\b(?:shall|will|may|agree|is|are|means|has|have)\b", c) or len(hd.split()) > 7: continue
            D.setdefault(hd, c)
        ks = sorted(D)
        for k in ks:
            r = rng("clause", t, k); K = set(re.findall(r"[a-z]{4,}", k.lower())); w = [z for z in ks if z != k and not K & set(re.findall(r"[a-z]{4,}", z.lower()))]
            if len(w) < 4: continue
            opt, l = lettered(r, k, r.sample(w, min(5, len(w)))); yield Cand(t, clean(D[k], 1300), l, opt, "%s, %s" % (t[:80], k), CUA, {"heading": k}, date=signed(t))

NW = {**{w: i for i, w in enumerate(WORDS)}, "thirty": 30, "forty": 40, "forty-five": 45, "fifty": 50, "sixty": 60, "seventy": 70, "seventy-five": 75, "eighty": 80, "ninety": 90, "one hundred twenty": 120, "one hundred eighty": 180}
PLAIN = [(r"\bprior to\b", "before"), (r"\bin the event that\b", "if"), (r"\bin the event of\b", "upon"), (r"\bpursuant to\b", "under"), (r"\bincluding,? without limitation,?", "including but not limited to"), (r"\bnotwithstanding\b", "despite"), (r"\bcommence\b", "begin"), (r"\bterminate (?=this|the|such|any)", "end "), (r"\bfurnish\b", "provide"), (r"\bin accordance with\b", "in conformity with"), (r"\bsubsequent to\b", "after"), (r"\bprovided, however,? that\b", "except that"), (r"\bobtain\b", "get"), (r"\bexecute (?=(?:and deliver )?(?:this|the|an?|any|such|all) (?:\w+ ){0,3}(?:[Aa]greement|[Dd]ocument|[Ii]nstrument|[Aa]mendment)s?\b)", "sign "), (r"\bwith respect to\b", "regarding"), (r"\bset forth\b", "stated")]
PAIR = [("Licensor", "Licensee"), ("Buyer", "Seller"), ("Supplier", "Customer"), ("Distributor", "Company"), ("Franchisor", "Franchisee"), ("Purchaser", "Seller"), ("Provider", "Client"), ("Lessor", "Lessee"), ("Sponsor", "Company"), ("Contractor", "Company"), ("Consultant", "Company"), ("Agent", "Company"), ("Manufacturer", "Company")]
# A number counts only when it is an amount, a rate or a period: the number of a clause or of a statute changes nothing that a party owes.
QTY = re.compile(r"\$\d[\d,]*(?:\.\d+)?|\b\d+(?:\.\d+)?%|\b\d{1,3}(?= (?:business |calendar |consecutive |full |working )?(?:days?|months?|years?|weeks?|hours?|percent)\b)")
STATE = r"(?! (?:not|mean|have|include|constitute|refer|be (?:deemed|construed|defined|considered|entitled|interpreted|understood))\b)"      # words that define or describe, and set no duty
def alter(r, s):
    """One change of substance in one recorded place -> (text, kind, old, new) or None."""
    E = []
    for a, b, k in ((r"\bshall not\b", "shall", "prohibition dropped"), (r"\bmay not\b", "may", "prohibition dropped"), (r"\bshall\b" + STATE, "may", "duty made optional"), (r"\bwill\b" + STATE, "may", "duty made optional"), (r"\bmust\b" + STATE, "may", "duty made optional"), (r"(?<![-\w] )(?<!non-)(?<!not )(?<!co-)\bexclusive (?=right|licen[cs]e|distribut|agen|suppl|sublicen|manufactur)", "non-exclusive ", "exclusivity"), (r"\bnon-exclusive (?=right|licen[cs]e|distribut|agen|suppl|sublicen|manufactur)", "exclusive ", "exclusivity"), (r"\bmaterial (?=breach|adverse|respects?)", "", "materiality dropped"),
                    (r"\bprior written (?=consent|approval|notice)", "", "form of consent dropped"), (r"\bgreater (?=of\b)", "lesser ", "greater and lesser"), (r"\blesser (?=of\b)", "greater ", "greater and lesser"), (r"\bgreater (?=than\b)", "less ", "greater and lesser"), (r"\bafter\b", "before", "before and after"), (r"\beither party\b", "Company", "who may act"), (r"\bless than\b", "more than", "limit turned"), (r"\bat least\b", "at most", "limit turned"), (r"\bgross negligence\b", "negligence", "fault standard"), (r"\bcalendar days\b", "business days", "kind of days"), (r"\bbusiness days\b", "calendar days", "kind of days"), (r"\bnot be liable\b", "be liable", "liability turned"), (r"\bis not\b", "is", "negation dropped"), (r"\bdoes not\b", "does", "negation dropped")):
        E += [(m.start(), m.end(), b, k) for m in re.finditer(a, s) if k != "who may act" or "Company" in s]
    for a, b in PAIR:
        if a in s and b in s and not re.search(r"\b(?:%s|%s) (?:and|or|nor) (?:the )?(?:%s|%s)\b" % (a, b, a, b), s): E += [(m.start(), m.end(), b, "party swapped") for m in re.finditer(r"\b%s\b" % a, s)] + [(m.start(), m.end(), a, "party swapped") for m in re.finditer(r"\b%s\b" % b, s)]
    K = sorted({e[3] for e in E}); Q = list(QTY.finditer(s))
    if Q and r.random() < .6:
        m = r.choice(Q); a, b = m.span(); d = re.search(r"[1-9]", m.group())
        if d: a += d.start(); return s[:a] + r.choice([c for c in "123456789" if c != s[a]]) + s[a + 1:], "amount, rate or period", m.group(), None
    if not K: return None
    k = r.choice([z for z in K if z != "duty made optional"] or K); a, b, new, k = r.choice([e for e in E if e[3] == k]); return s[:a] + new + s[b:], k, s[a:b], new
def redline(r, s):
    s = re.sub(r"(?i)\b(%s) \((\d{1,3})\)" % "|".join(sorted(NW, key=len, reverse=True)), lambda m: m.group(2) if NW[m.group(1).lower()] == int(m.group(2)) else m.group(), s); did = 0
    for a, b in r.sample(PLAIN, len(PLAIN)):
        if did < 3 and re.search(a, s): s = re.sub(a, b, s, count=1); did += 1
    return s, did
@family("contract_silent_change", "contracts", "noul", "injected_error", "verify", "The other side returned this clause and said that only the wording was tidied. Does the returned clause change what a party must do, may do, or is owed?", YN,
        "Code tidied the wording and the form of numbers in every returned clause. In half of them it also made one change of substance, in a place that is recorded. The clauses come from signed contracts; the CUAD annotations are not used.", ["cuad-contracts"], cap=14000, balance=1.05, decision="Compare a returned draft with the agreed text")
@veiled("cuad-contracts", "text", cues=False, homes=False)
def _():
    for t, b in contracts():
        n = 0; P = [clean(p) for p in re.split(r"\n+", b)]; r0 = rng("silent", t); r0.shuffle(P)
        for p in P:
            if not 220 < len(p) < 1300 or not p.endswith(".") or p.count("____") or not re.search(r"\b(?:shall|will|may|must)\b", p) or n >= 45: continue
            r = rng("silent", t, p); q, did = redline(r, p); bad = r.random() < .5; e = alter(r, q)
            if not did or not e: continue          # both answers come from clauses that could have been changed
            s = restate(r, e[0] if bad else q); n += 1
            yield Cand(t, "Agreed clause:\n%s\n\nReturned clause:\n%s" % (p, s), "yes" if bad else "no", None, t[:100], CUA, {k: v for k, v in (("change", e[1]), ("was", e[2]), ("is", e[3])) if v is not None} if bad else {"change": "wording only"}, date=signed(t))

# ------------------------------------------------------------------ courts: opinions and citations
def cap(kind, where="true"): return rows("select * from {cold-cases-federal-appeals} where kind='%s' and %s order by hash(id || part::varchar)" % (kind, where))
TELL = re.compile(r"(?i)\bdissent|\bconcur|\bmajority|\bcolleague|\bjoin(?:s|ed)?\b|\bmy (?:view|brother)|\bpanel\b|\bseparately\b|\bwe (?:affirm|reverse|vacate|remand|hold)\b|\bthe court (?:today|now)\b")
def window(t, a, n, m):
    """Whole sentences from about position a, n to m characters."""
    q = re.search(r"(?<=[a-z0-9)”\"]\. )(?=[A-Z“\"])", t[a:]); a += q.start() if q else 0; s = t[a:a + m]; e = max(s.rfind(". "), s.rfind(".\n")); return clean(s[:e + 1]) if e > n else ""
@family("opinion_role", "courts", "choice", "publisher_field", "classify", "From which opinion in the case does this passage come?", {"majority": "The opinion of the court", "concurrence": "A concurring opinion", "dissent": "A dissenting opinion"},
        "The type that COLD Cases (CourtListener) records for the opinion: lead, concurrence or dissent. Only cases with opinions of more than one type. Passages that name their own role (dissent, concur, majority, colleagues, join) are left out.", ["cold-cases-federal-appeals"], cap=12000, balance=1.3, natural={"majority": .50, "dissent": .34, "concurrence": .16}, decision="Check that a quotation comes from the binding opinion")
@veiled("cold-cases-federal-appeals", "text", lone="first")
def _():
    for x in cap("opinion", "type in ('majority','concurrence','dissent')"):
        t = x["text"]; r = rng("role", x["id"], x["part"])
        for k, a in enumerate((250, 1700, 3200, 4700)[:2 if x["type"] == "majority" else 4]):
            w = window(t, a + r.randrange(200), 500, 1300)
            if w and not TELL.search(w): yield Cand(x["id"], w, x["type"], None, "%s opinion %d" % (x["cite"], x["part"]), x["url"], {"opinion type": x["type"], "case": x["cite"], "record in COLD Cases": x["id"]}, date=str(x["date"]))

ABBR = set("Inc Corp Co Cos Ltd Bros Mfg Mfrs Ins Assn Ass'n Comm'n Dep't Dept Educ Elec Indus Int'l Nat'l Sch Dist Bd Auth Hosp Univ Ry St Ste Ft Mt Dr Jr Sr Ct Cty Cnty Comm Commr Comm'r Comrs Admin Adm'r Sec Soc Fed Fin Gen Gov't Govt Hous Dev Transp Tel Telecomm Lab Labs Prods Props Pharm Pharms Publ'g Pub Ref Reg'l Res Rest Sav Serv Servs Sys Tech Cal Tex Mass Pa Va Fla Ill Ind Mich Minn Miss Mo Wash Wis Tenn Ala Ariz Ark Colo Conn Del Ga Kan Ky La Md Me Neb Nev Okla Or Vt Grp Hldgs Emps Emp Envtl Distribs Def Constr Cas Broad Bldg Atl Am Acad Adver Agric Mut Life Steel Prot Pac Petrol Mach Mkts Mktg Org Orgs Fid Found Guar Gas Ctr Ctrs Cent Bhd Bk Bank Auto Assoc Assocs Ex Rel rel".replace("’", "'").split())
def title(t):
    """The title of a cited case without the words of the sentence in front of it; empty when it is not a whole title."""
    w = t.split(" "); v = w.index("v.") if "v." in w else 0
    for k in range(v - 1, -1, -1):
        x = w[k].replace("’", "'")
        if x.endswith(".") and x.strip(".") not in ABBR and not re.fullmatch(r"(?:[A-Z]\.)+|[A-Z]\.", x): w = w[k + 1:]; break
    t = " ".join(w); t = re.sub(r"^(?:(?:In|See|And|The|But|Under|Cf\.|Compare|Accord|E\.g\.|Both|Like|Unlike|Since|After|also|of|for|and|the) )+(?=[A-Z])", "", t); t = re.sub(r"^(?:Supreme )?(?:Court|Commission|Board|Justices?)(?:['’]s)?(?: \w+){0,2} in (?=[A-Z])", "", t)
    return "" if not re.match(r"[A-Z][^ ]* .*v\. [A-Z]|[A-Z][^ ]* v\. [A-Z]", t) or re.match(r"(?:Inc|Corp|Co|Ltd|Bros|Assn|Ass['’]n|Ins|Dist|Educ|Bd|Rule|Section|Amendment|Act)\b", t) or t.startswith("v. ") else t
def supreme(t):
    """Supreme Court citations in a text -> (matches, {citation: title}). A match whose title needed cleaning cannot be asked about."""
    M = [m for m in SCT.finditer(t)]; full = defaultdict(Counter)
    for m in M:
        if title(m.group(1)): full[re.sub(" ", "", m.group(2))][title(m.group(1))] += 1
    return M, full
PLAINW = set("United States Board City County State Department Commission Corp National Company Union Bank Insurance General American".split())
@family("cited_authority", "courts", "choice", "publisher_field", "match", "Which Supreme Court case does the court cite at the place marked [citation]?", None,
        "The citation printed in the opinion at that place, taken out by code. The other options are Supreme Court cases the same opinion cites elsewhere, or that other opinions cite together with the right one. A case that any opinion in the sample cites within 400 characters of the right one is not offered. A wrong option may still bear on the point; the answer is the case the court printed.", ["cold-cases-federal-appeals"], cap=14000, decision="Find the authority for a point of law")
@veiled("cold-cases-federal-appeals", "text", lone="first")
def _():
    O = [(x, re.sub(r"\s+", " ", x["text"])) for x in cap("opinion")]; O = [(x, t, *supreme(t)) for x, t in O]; near, T, beside = defaultdict(Counter), defaultdict(Counter), defaultdict(set)
    for x, t, M, full in O:
        C = [(m.start(), re.sub(" ", "", m.group())) for m in re.finditer(r"\b\d{1,3} U\. ?S\. \d{1,4}\b", t)]
        for n, (p, a) in enumerate(C):          # two cases cited close together often stand for the same point, so neither is offered as a wrong answer for the other
            for q, b in C[n + 1:]:
                if q - p > 400: break
                beside[a].add(b); beside[b].add(a)
        for a in full:
            T[a].update(full[a])
            for b in full: near[a][b] += a != b
    name = {a: "%s, %s" % (min(c, key=lambda z: (-c[z], z)), re.sub(r"U\.S\.", " U.S. ", a)) for a, c in T.items()}          # one title for each case: the one printed most often
    for x, t, M, full in O:
        n = 0
        for m in M:
            k = re.sub(" ", "", m.group(2))
            if title(m.group(1)) != m.group(1) or k not in name: continue
            own = name[k]; s = t[max(0, m.start() - 700):m.start()]; b = re.search(r"(?<=[a-z)”\"]\. )(?=[A-Z“\"])", s)
            if not b or n >= 2: continue
            s = s[b.end():]; key = [w for w in re.findall(r"[A-Z][\w'’&-]{3,}", own.split(",")[0]) if w not in PLAINW]
            s = re.sub(r"\b(?:See|see|See also|see also|Cf\.|cf\.|E\.g\.|e\.g\.|accord|Accord|citing|quoting|In|in|Under|under)[,.]?\s*$", "", s).strip(" ,;(")
            if len(s) < 160 or any(re.search(r"\b%s\b" % re.escape(w), s) for w in key) or SCT.search(s[-60:]) or len(re.findall(r"\d+ U\. ?S\.|F\.\dd|S\. ?Ct\.", s)) > 1 or not re.search(r"[a-z]{4,}[^.]{0,30}$|[.”\"]$", s): continue
            r = rng("auth", x["id"], x["part"], m.start()); w = [name[j] for j in sorted(full) if j != k and j not in beside[k] and name[j].split(" v. ")[0] not in s]; r.shuffle(w)
            w = list(dict.fromkeys(w[:3] + [name[j] for j, c in sorted(near[k].items(), key=lambda z: (-z[1], z[0]))[:24] if c > 1 and j not in full and j not in beside[k] and name[j].split(" v. ")[0] not in s]))[:4]
            if len(w) < 3: continue
            n += 1; opt, l = lettered(r, own, w); yield Cand(x["id"], clean(s + " [citation]"), l, opt, x["cite"], x["url"], {"cited": own, "record in COLD Cases": x["id"]}, date=str(x["date"]))

CIR = {"1st Cir.": "First", "2d Cir.": "Second", "3d Cir.": "Third", "4th Cir.": "Fourth", "5th Cir.": "Fifth", "6th Cir.": "Sixth", "7th Cir.": "Seventh", "8th Cir.": "Eighth", "9th Cir.": "Ninth", "10th Cir.": "Tenth", "11th Cir.": "Eleventh", "D.C. Cir.": "District of Columbia", "Fed. Cir.": "Federal"}
@family("case_citation_check", "courts", "noul", "injected_error", "verify", "Is the citation in the brief right in every detail, checked against the entry in the case database?", YN,
        "Code wrote each citation from the entry in COLD Cases (CourtListener) and, in half of the items, changed one recorded part of it. Only cases in which every party is an organization or a government.", ["cold-cases-federal-appeals"], numeric=True, cap=14000, balance=1.05, decision="Cite-check a brief")
def _():
    for x in cap("record"):
        m = re.fullmatch(r"(\d+) F\.([23])d (\d+)", x["cite"]); c = x["court_short"]
        if not m or c not in CIR or re.search(r"\b(?:Rep|Serv|Cas|Cust|Dec)\.|\bP \d|\d{2},\d{3}|\d+ [A-Z][\w.]+ \d+|(?i:et al|a corporation|nos?\. \d)", x["name"]): continue
        v, s, a, d = int(m.group(1)), int(m.group(2)), int(m.group(3)), when(x["date"]); r = rng("cite", x["id"])
        if not d: continue
        P, D = x["name"].split(" v. ", 1); z = dict(p=P, d=D, v=v, s=s, a=a, c=c, y=d.year); bad = r.random() < .5; kind = ""; was = ""
        def digit(n): t = str(n); i = r.randrange(len(t)); return int(t[:i] + r.choice([q for q in "123456789" if q != t[i]]) + t[i + 1:])
        if bad:
            kind = r.choice(["year", "court", "volume", "first page", "series", "parties"])
            if kind == "year": was, z["y"] = z["y"], z["y"] + r.choice([-2, -1, 1, 2])
            elif kind == "court": was = c; z["c"] = r.choice([k for k in CIR if k != c])
            elif kind == "volume": was, z["v"] = v, digit(v)
            elif kind == "first page": was = a; z["a"] = digit(a)
            elif kind == "series": was = s; z["s"] = 5 - s
            else: was = P; z["p"], z["d"] = D, P
        yield Cand(x["id"], "Entry in the database\nTitle: %s\nCourt: United States Court of Appeals for the %s Circuit\nDecided: %s\nPrinted in: Federal Reporter, %s Series, volume %d, beginning at page %d\n\nCitation in the brief: %s v. %s, %d F.%dd %d (%s %d)" % (
            x["name"], CIR[c], day(d), {2: "Second", 3: "Third"}[s], v, a, z["p"], z["d"], z["v"], z["s"], z["a"], z["c"], z["y"]), "no" if bad else "yes", None, x["cite"], x["url"], {"changed": kind, "was": was} if bad else {"changed": "nothing"}, date=str(x["date"]))

# ------------------------------------------------------------------ tribunals
def without(t, rx, n, need=None):
    """Whole sentences up to n characters, leaving out every sentence that matches rx or lacks `need`."""
    out, k = [], 0
    for s in re.split(r"(?<=[a-z0-9)”\"’\]][.;:])\s+(?=[A-Z(“\"\[]|\d+\.? )", re.sub(r"[ \t]*\n[ \t]*", " ", t)):
        if rx.search(s) or need and not need.search(s): continue
        if k + len(s) > n: break
        out.append(s); k += len(s) + 1
    return clean(" ".join(out))
# ------------------------------------------------------------------ veterans' appeals
VAX = re.compile(r"(?i)\bthe Board\b|\bin excess of\b|\bno higher\b|\bnoncompensable\b|\bnot competent\b|\b(?:do|does|did|has|have) not (?:meet|met|reflect|show|shown|demonstrate|demonstrated|support|rise|approximate|more|been shown)|\bmeets? the (?:criteria|requirements)|more (?:nearly|closely) approximat|\btotality\b|\bin sum\b|\binstead,|\bthe (?:evidence|record|weight)(?: of (?:the )?(?:evidence|record))? (?:shows|reflects|demonstrates|establishes|indicates|supports|does|is)|\bfails? to (?:show|establish|demonstrate)|\bprobative\b|\bgrant|\bden(?:y|ied|ial)|\bwarranted\b|\bentitle|\b(?:are|is|been|not|were) met\b|preponderance|persuasive|benefit[- ]of[- ]the[- ]doubt|reasonable doubt|approximate balance|equipoise|\bthe Board (?:finds|concludes|notes|thus|therefore|acknowledges|assigns|affords|must|will|has)|probative|\bremand|\bnot supported\b|\bsupports?\b|\bweighs?\b|\b(?:claim|appeal) (?:is|must|fails)|\bat least as likely|\bless likely|\bin (?:his|her|the Veteran's) favor|\bfavorabl|\bin sum\b|\baccordingly\b")
VAP = re.compile(VAX.pattern + r"|20\.\d{3}|supplemental claim|\bAOJ\b|\b10182\b|modernization|direct review|board hearing|hearing docket|evidence submission|undersigned|for the reasons|38 (?:U\.S\.C|C\.F\.R)|Fed\. Cir|Vet\. ?App")
VAP = re.compile(VAP.pattern + r"|^(?:Cir|App|Fed|Vet)\b|^\W*\d+ \(|^\(|\bv\. [A-Z]|F\.[23]d|\b(?:See|see) (?:also )?[A-Z]|\ba veteran who\b|[Cc]ompetent (?:medical|lay) evidence|may (?:also |nonetheless )?be (?:established|presumed)|shall be (?:presumed|considered)|[Gg]enerally")
VAN = re.compile(r"\b(?:the|The) (?:Veteran|Appellant|appellant)|\b(?:He|She|he|she)\b|(?i:examiner|clinician|physician|treatment record|service record|examination)")          # a sentence about this case, not about the law
def vaissue(s):
    """An issue in one neutral wording. A granted order says "a rating of 50 percent, but no higher" and a denied one "a rating in excess of 50 percent", so the words of the order would give the outcome away."""
    if re.search(r"(?i)restor|reinstat|waiver|timel|extension|\bfees?\b|overpay|\bdebt|recogni|severance|sever\b|reduc|propriety|special monthly|temporary", s): return None
    def cut(c):
        c = re.sub(r"(?i)\b(?:an? )?(?:initial )?(?:disability )?\d+ percent (?:initial )?(?:disability )?(?:rating|evaluation)s? for", "the rating for", c)
        return re.split(r"(?i),? \(?(?:from|prior to|before|since|as of|effective|beginning|for the (?:entire|whole|period|appeal|rating|purpose)|but (?:no|not)|and (?:no|not)|not to exceed|throughout|on (?:and|or) after|in excess|rated|evaluated|under|at)\b|,? \(?\d", c)[0].strip(" ,;(.")
    U = r"(?:unemployab|unemployment|TDIU)"
    if re.search("(?i)" + U, s): return ("an earlier effective date for " if re.search(r"(?i)\beffective dates?\b.*" + U, s) else "") + "a total disability rating based on individual unemployability (TDIU)"
    for rx, form in ((r"(?i)\beffective dates?\b.*?\bfor (?!the (?:entire|period|appeal))(?:the |an? )?(?:(?:award|grant|assignment|establishment) of )?(?:entitlement to )?(.+)$", "an earlier effective date for %s"), (r"(?i)\b(?:rating|evaluation)s?\b.*?\bfor (?!the (?:entire|period|appeal|rating))(.+)$", "a higher rating for %s"), (r"(?i)\bservice connection for (.+)$", "service connection for %s")):
        m = re.search(rx, s)
        if m: c = cut(m.group(1)); return form % c if len(c) > 3 else None
def vatext(x):
    """Issues and outcomes from the ORDER, and the reasons without the Board's own findings."""
    t = x["text"]; m = re.search(r"\nORDER\n(.*?)\n(?:REMANDED|FINDINGS? OF FACT|INTRODUCTION|CONCLUSIONS? OF LAW|VETERAN'S CONTENTIONS)\b", t, re.S)
    if not m: return None
    o = re.sub(r"\s+", " ", m.group(1)); S = [s.strip() for s in re.split(r"(?<=[a-z0-9)])\.\s+(?=[A-Z])", o) if len(s) > 20]
    if re.search(r"(?i)reopen|readjudicat|new and (?:material|relevant)|to this extent|subject to|clear and unmistakable", re.sub(r"(?i),? subject to (?:the )?(?:laws|law|regulations|controlling|applicable|governing|statut)[^.;]*", "", o)): return None      # reopening a claim is not yet granting it
    out = {("yes" if re.search(r"(?i)\b(?:is|are) (?:hereby )?granted|restor", s) else "no" if re.search(r"(?i)\b(?:is|are) (?:hereby )?denied", s) else "?") for s in S}
    r = re.search(r"\nREASONS? AND BAS[EI]S[^\n]*\n", t)
    if len(out) != 1 or "?" in out or not 1 <= len(S) <= 4 or not r: return None
    t = re.split(r"\n(?:REASONS? FOR REMAND|REMAND(?:ED)?)\b[^\n]{0,20}\n", t[r.end():])[0]; r = re.search("", t)
    issue = [re.sub(r"(?i),?\s*(?:is|are) (?:hereby )?(?:granted|denied)\b.*$", "", s) for s in S]; return issue, out.pop(), t[r.end():], o
@family("veterans_appeal_granted", "tribunals", "noul", "publisher_field", "forecast", "Did the Board of Veterans' Appeals grant what the veteran asked for?", YN,
        "The words of the Board's own order ('is granted', 'is denied'), read by a fixed pattern. Only decisions of one to four issues that all ended the same way; a rating raised in part counts as granted. The issues are given in one neutral wording, because the wording of an order depends on its outcome. Issues that were sent back for more evidence are not named, and the part about them is cut. The order, the findings and every sentence in which the Board weighs the evidence are cut from the text shown.", ["va-board-of-veterans-appeals-decisions", "va-board-of-veterans-appeals-decisions-2026", "va-board-of-veterans-appeals-decisions-2026-later"], cap=6000, balance=2, decision="Advise a veteran on an appeal")
@veiled("va-board-of-veterans-appeals-decisions", "text", homes=False)
def _():
    for x in rows("select * from {va-board-of-veterans-appeals-decisions} union all by name select * from {va-board-of-veterans-appeals-decisions-2026} union all by name select * from {va-board-of-veterans-appeals-decisions-2026-later} order by id"):
        v = vatext(x)
        if not v: continue
        issue, l, t, o = v; issue = [vaissue(clean(i)) for i in issue]; s = without(t, VAP, 2400, VAN)
        if len(s) < 600 or None in issue: continue
        yield Cand(x["id"], "The veteran asks for: %s\n\n%s" % ("; ".join(dict.fromkeys(issue)), s), l, None, x["id"], x["url"], {"order": o[:300]}, date=re.sub(r"^(\d\d)/(\d\d)/(\d\d)$", r"20\3-\1-\2", x["date"]))

# ------------------------------------------------------------------ immigration petitions
IMM = {"eb1a": ("Immigrant petition: person of extraordinary ability", r"extraordinary|acclaim|\bEB-?1"), "eb1b": ("Immigrant petition: outstanding professor or researcher", r"outstanding|\bEB-?1"), "eb1c": ("Immigrant petition: multinational manager or executive", r"multinational|managerial|executive capacity|\bEB-?1"),
       "eb2": ("Immigrant petition: advanced degree or national interest", r"advanced degree|national interest|exceptional ability|\bEB-?2|\bNIW\b"), "eb3": ("Immigrant petition: skilled or other worker with a labor certification", r"skilled worker|other worker|labor certification|ability to pay|\bEB-?3|schedule A"),
       "eb5": ("Immigrant petition: investor who creates jobs", r"investor|entrepreneur|regional center|commercial enterprise|\bEB-?5|\binvest"), "religious": ("Immigrant petition: religious worker", r"religio|minister|church|denominat|\bR-1"), "h1b": ("Temporary worker in a specialty occupation (H-1B)", r"specialty occupation|\bH-?[1I]-?B|labor condition"),
       "l1": ("Temporary transfer inside a company (L-1)", r"intra-?company|\bL-?1|specialized knowledge|qualifying organi[sz]ation"), "o1": ("Temporary worker of extraordinary ability (O-1)", r"extraordinary|\b[O0]-?1"), "fiance": ("Petition for a fiance or fiancee (K-1)", r"fianc|\bK-?1\b|marry|marri"), "citizenship": ("Certificate of citizenship", r"citizenship|\bN-?600|naturali[sz]")}
IMMX = re.compile(r"(?i)\bsections? \d|\d+ (?:U\. ?S\. ?C|C\. ?F\. ?R|I&N)|§|\bForm\b|\b[INO0]-?\d{3}|classification|preference|\bvisa\b|In re|Matter of|\bthe Act\b|policy manual|nonimmigrant|immigrant|\d+ F\.\d?d|\bINA\b|\bmotions?\b|reconsider|reopen|burden|preponderance|de nov|\bAAO\b|Administrative Appeals|we (?:will|have|also )?\s*(?:dismiss|den|sustain|remand|withdr)|eligib|prior decision|on appeal|service center|\bUSCIS\b|instructions:|enclosed")
def issued(u):
    """The day in the file name (JUN262023_01B2203.pdf), or the year of the folder."""
    m = re.search(r"/([A-Za-z]{3})(\d\d)(20\d\d)_", u); y = re.search(r"Issued_in_(20\d\d)", u); M = "jan feb mar apr may jun jul aug sep oct nov dec".split()
    return "%s-%02d-%s" % (m[3], M.index(m[1].lower()) + 1, m[2]) if m and m[1].lower() in M else y[1] if y else ""
@family("immigration_petition_type", "tribunals", "choice", "publisher_field", "classify", "Which kind of petition or application is this immigration decision about?", None,
        "The folder in which the Administrative Appeals Office publishes the decision. Sentences with the usual words of any kind offered, sentences on procedure, form numbers and sections of law are cut from the text shown, and a kind is offered as a wrong option only if its usual words appear nowhere in the decision.", ["uscis-administrative-appeals-office-decisions"], cap=6000, decision="Sort an immigration case by the kind of petition")
@veiled("uscis-administrative-appeals-office-decisions", "text", homes=False)
def _():
    for x in rows("select * from {uscis-administrative-appeals-office-decisions} order by id"):
        k = AAO.get(re.match(r"\w*", x["folder"]).group()); t = x["text"]; low = t.lower()
        if not k: continue
        W = [c for c in sorted(IMM) if c != k and not re.search(IMM[c][1].lower(), low)]
        if len(W) < 3: continue
        r = rng("aao", x["id"]); w = r.sample(W, min(4, len(W))); b = re.search(r"(?:In Re:?|Date:?)[^\n]*\n", t); s = without(re.sub(r"[ \t]*\n[ \t]*", " ", t[b.end() if b and b.end() < 900 else 300:]), re.compile("(?i)" + "|".join(IMM[c][1] for c in [k, *w]) + "|" + IMMX.pattern[4:]), 1800, re.compile(r"(?i)petitioner|beneficiary|applicant|\b(?:he|she)\b"))
        if len(s) < 500: continue
        opt, l = lettered(r, IMM[k][0], [IMM[c][0] for c in w]); yield Cand(x["id"], s, l, opt, x["id"], x["url"], {"folder": x["folder"]}, date=issued(x["url"]))

# ------------------------------------------------------------------ employment law
ETC = {"unfair-dismissal": ("Unfair dismissal", r"dismiss"), "unlawful-deduction-from-wages": ("Unlawful deduction from wages", r"deduction|\bwages?\b|unpaid"), "breach-of-contract": ("Breach of contract", r"breach of contract|wrongful(?:ly)? dismiss|notice pay|breach"), "disability-discrimination": ("Disability discrimination", r"disab|reasonable adjustment|impairment"),
       "working-time-regulations": ("Working time and holiday pay", r"working time|holiday|annual leave|rest break"), "race-discrimination": ("Race discrimination", r"\brac(?:e|ial|ist|ism)\b|nationality|ethnic"), "public-interest-disclosure": ("Whistleblowing", r"disclosure|whistle|\bPIDA?\b"), "sex-discrimination": ("Sex discrimination", r"\bsex\b|gender"), "redundancy": ("Redundancy payment", r"redundan"),
       "age-discrimination": ("Age discrimination", r"\bage\b|\bageis"), "religion-or-belief-discrimination": ("Religion or belief discrimination", r"religio|belief"), "maternity-and-pregnancy-rights": ("Maternity and pregnancy rights", r"matern|pregnan"), "protective-award": ("Protective award for failure to consult", r"protective award|consult"), "transfer-of-undertakings": ("Transfer of an undertaking", r"TUPE|transfer of undertaking"), "equal-pay-act": ("Equal pay", r"equal pay|equality clause")}
FACT = re.compile(r"(?i)(?:^|\n)[\s\d.()]*(?:the )?(?:findings? of (?:relevant )?facts?|(?:relevant |background |material |the )?facts|factual background|background(?: facts)?|facts found|factual findings)\s*:?\s*(?=\n)")
def facts(x):
    t = x["reasons"] or ""; m = None
    for m in FACT.finditer(t): break
    return t[m.end():m.end() + 9000] if m else ""
ETU = "https://www.gov.uk/employment-tribunal-decisions"
@family("employment_claim_type", "employment", "choice", "publisher_field", "classify", "Which of these claims did the employee bring before the tribunal?", None,
        "The jurisdiction codes the tribunal service put on the decision when it published it. Sentences with the usual words of any claim offered are cut from the text shown, and a claim is offered as a wrong option only if its usual words appear nowhere in the decision.", ["uk-employment-tribunal-decisions"], cap=9000, decision="Spot the claims in a client's account")
@veiled("uk-employment-tribunal-decisions", "reasons", lone=True)
def _():
    for x in rows("select * from {uk-employment-tribunal-decisions} order by id"):
        C = [c for c in x["categories"] if c in ETC]; f = facts(x)
        if not C or len(f) < 1200: continue
        whole = ((x["judgment"] or "") + (x["reasons"] or "")).lower(); W = [c for c in sorted(ETC) if c not in x["categories"] and not re.search(ETC[c][1].lower(), whole)]
        if len(W) < 3: continue
        r = rng("etc", x["id"]); c = r.choice([k for k in C if k not in ("unfair-dismissal", "unlawful-deduction-from-wages")] or C); w = r.sample(W, min(4, len(W))); s = without(f, re.compile("(?i)" + "|".join(ETC[k][1] for k in [c, *w]) + r"|\bclaims? (?:of|for|that)\b|discriminat|\bborn (?:on|in)\b|date of birth"), 1900)
        if len(s) < 600 or GARBLED.search(s): continue
        opt, l = lettered(r, ETC[c][0], [ETC[k][0] for k in w]); yield Cand(x["id"], s, l, opt, x["id"], ETU, {"jurisdiction codes": ", ".join(x["categories"])}, date=str(x["date"] or ""))

GARBLED = re.compile("[\ue000-\uf8ff\U000f0000-\U0010ffff]")      # letters of a font the text extraction could not read
DAY = r"\d{1,2}(?:st|nd|rd|th)?(?: day)?(?: of)? (?:January|February|March|April|May|June|July|August|September|October|November|December),? (?:19|20)\d\d"
CLAIM = r"(?:claims?(?: form)?|ET ?1(?: claim)?(?: form)?|proceedings)"; FILE = r"(?:presented|lodged|submitted|filed|issued)"
FILED = re.compile(r"(?i)\b%s\b[^.;,\d]{0,50}?\b%s\b[^.;\d]{0,60}?\bon (?:the )?(%s)|\b%s (?:his|her|their|the|a|an|this|its|these)? ?(?:[a-z]+ ){0,4}%s\b[^.;\d]{0,60}?\bon (?:the )?(%s)|\bon (?:the )?(%s),? (?:the claimant|he|she|they) (?:then )?%s (?:[a-z]+ ){0,4}%s\b" % (CLAIM, FILE, DAY, FILE, CLAIM, DAY, DAY, FILE, CLAIM))
FILEDX = re.compile(r"(?i)\bresponse|\bET ?3|appeal|grievance|amend|\b(?:two|three|second|further|first|both|other|previous|earlier|another|new|separate) (?:sets? of )?(?:claims?|proceedings|ET)|\bnot\b|(?:should|could|would|must) have|high court|county court|counter-?claim|employer's contract|\bborn (?:on|in)\b|\b(?:statements?|letters?|documents?|bundles?|e-?mails?|requests?|applications?) (?:[a-z]+ ){0,3}(?:presented|lodged|submitted|filed|issued)\b|\bissued\b[^.;\d]{0,60}\be-?mailed\b")
# every other sentence that could give the day away, whatever the order of its words
FILEDQ = re.compile(r"(?i)^(?=.*\b(?:claims?|claim forms?|ET ?1s?|proceedings|complain(?:ts?|s|ed)|application)\b)(?=.*(?:%s|\b\d{1,2}[/.]\d{1,2}[/.](?:\d\d)?\d\d\b|\b(?:%s|present|lodge|submit|file|issue|received|brought|commenced|started|instituted|made|dated|sent|began|begun|registered|accepted|initiated)\b))|^(?=.*%s)(?=.*\btribunal)(?=.*\b(?:sent|%s|received|applied|complained|wrote|began|commenced)\b)(?!.*\b(?:respon(?:se|dent)|ET ?3|statements?|bundle|hearing)\b)|\b(?:present(?:ed|ation)|lodged|out of time|in time|time limits?|limitation|primary time|three months?|born (?:on|in)|date of birth)\b" % (DAY.split(",?")[0], FILE, DAY.split(",?")[0], FILE))
@family("claim_presented_date", "employment", "choice", "injected_error", "read", "On which day was the claim presented to the employment tribunal?", None,
        "The date in the tribunal's own sentence on when the claim was presented, found by a fixed pattern; decisions that give more than one such day are left out. From a third of the texts code removed that sentence, and there the right answer is that the text does not say. In every text, all other sentences on the claim and its timing are cut, so that nothing else gives the day away. The other options are other dates in the same text.", ["uk-employment-tribunal-decisions"], numeric=True, cap=9000, decision="Check whether a claim was brought in time")
@veiled("uk-employment-tribunal-decisions", "reasons", lone=True)
def _():
    norm = lambda d: "%d %s %s" % (int(re.match(r"\d+", d)[0]), re.search(r"(?i)[a-z]{3,}(?=,? \d{4}$)", d)[0].capitalize(), d[-4:]); days = lambda t: [norm(d) for d in re.findall(DAY, t)]
    for x in rows("select * from {uk-employment-tribunal-decisions} order by id"):
        t = re.sub(r"\s+", " ", x["reasons"] or ""); S = [clean(z) for z in re.split(r"(?<=[a-z0-9)”\"’\]][.;:])\s+(?=[A-Z(“\"\[]|\d+\.? )", t)]; H = [i for i, z in enumerate(S) if FILED.search(z)]
        if not H or any(FILEDX.search(S[i]) for i in H) or len({norm(m[1] or m[2] or m[3]) for m in (FILED.search(S[i]) for i in H)}) > 1 or len(S[H[0]]) > 700: continue
        i = H[0]; m = FILED.search(S[i]); right = norm(m[1] or m[2] or m[3]); r = rng("filed", x["id"]); want = int(2500 * r.uniform(.15, .85)); a = i; k = 0
        while a > 0 and k + len(S[a - 1]) < want: a -= 1; k += 0 if FILEDQ.search(S[a]) else len(S[a]) + 1
        b = i + 1; k += len(S[i])
        while b < len(S) and k + len(S[b]) < 2700: k += 0 if FILEDQ.search(S[b]) else len(S[b]) + 1; b += 1
        rest = [(n, S[n]) for n in range(a, b) if n != i and not FILEDQ.search(S[n])]; other = sorted(set(days(" ".join(z for _, z in rest))))
        if right in other or len(other) < 3: continue
        gone = h("filed", x["id"]) % 3 == 0; s = clean(" ".join(z for _, z in sorted(rest + ([] if gone else [(i, S[i])]))))
        if len(s) < 700 or GARBLED.search(s): continue
        near = [d for d in dict.fromkeys(days(S[i])) if d != right and d not in other]; w = r.sample(other, 3) if gone else (near[:1] + r.sample(other, 3))[:2]; no = "The text does not say"
        opt, l = lettered(r, no if gone else right, w if gone else [*w, no]); yield Cand(x["id"], s, l, opt, x["id"], ETU, {"sentence": S[i][:500], "removed from the text": "yes" if gone else "no"}, date=str(x["date"] or ""))

# ------------------------------------------------------------------ errors that were really printed
PERSONAL = re.compile(r"\b[A-Z][a-zé'-]+ [A-Z][A-Z'-]{2,}\b|(?i:\bborn\b|date of birth|\bdob\b|passport|\bMrs?\b|\bMs\b)")
@family("eu_corrigendum_reading", "legislation", "choice", "later_record", "verify", "An official corrigendum replaced one of these two readings with the other. Which one is the corrected text?", {"A": "Reading A", "B": "Reading B"},
        "The corrigendum in the Official Journal of the European Union, which prints the wrong words after 'for:' and the right words after 'read:'. Code put the two in random order. Corrections of persons' names, of acts about persons, and of punctuation or spacing alone are left out.", ["eu-corrigenda"], real=True, balance=1.1, decision="Catch an error in a published legal text")
def _():
    rx = re.compile(r"(?is)\bfor\s*:?\s*‘(.{3,900}?)’\s*[,;.]?\s*read\s*:?\s*‘(.{3,900}?)’\s*(?:[;.]|$)")
    for x in rows("select * from {eu-corrigenda} order by celex"):
        t = re.sub(r"\s+", " ", x["text"]); m0 = re.search(r"Corrigendum to (.{20,600}?) ?\( ?(?:Official Journal|OJ)", t); at = 0
        if not m0: continue
        for m in rx.finditer(t):
            a, b = clean(m.group(1)), clean(m.group(2)); place = re.sub(r"^.*Official Journal[^)]*\)", "", t[at:m.start()])[-220:].strip(" ,;:."); at = m.end()
            if PERSONAL.search(a + " " + b) or re.sub(r"\W", "", a).lower() == re.sub(r"\W", "", b).lower() or "for:" in a or "read:" in b or len(re.sub(r"\W", "", a)) < 3: continue
            r = rng("corr", x["celex"], m.start()); f = r.random() < .5
            yield Cand(x["celex"].split("R(")[0], "Act: %s\nPlace: %s\n\nReading A: %s\n\nReading B: %s" % (m0.group(1), place or "not stated", b if f else a, a if f else b), "A" if f else "B", None, x["celex"], "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:" + x["celex"].replace("(", "%28").replace(")", "%29"), {"for": a[:300], "read": b[:300], "corrigendum of": x["date"]}, date=str(x["date"]))
