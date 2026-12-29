"""Families from regulation, enforcement, public finance, politics, trade, insurance, ESG and research."""
import re
from collections import defaultdict, Counter
from ..core import *
from .util import rows, YN
from .money_side import table, inject, HOLD, edgar

# ------------------------------------------------------------------ regulation
ACT = {"final": "Final rule", "proposed": "Proposed rule or notice of proposed rulemaking", "interim": "Interim final or temporary rule", "correction": "Correction or correcting amendment", "comment_extension": "Extension or reopening of a comment period, or delay of a date"}
def act(a):
    a = a.lower()
    if re.search(r"correct", a): return "correction"
    if re.search(r"extension|reopening|delay", a): return "comment_extension"
    if re.search(r"temporary|interim", a) and re.search(r"propos|final (and|regulations|rules? and)|remov|withdraw", a): return   # two actions in one document
    if re.search(r"interim|temporary", a): return "interim"
    if re.search(r"propos", a): return "proposed"
    if re.search(r"^final (rule|regulation)s?\.?$", a): return "final"
@family("rule_action_type", "regulation", "choice", "publisher_field", "classify", "What kind of rulemaking document is this?", ACT,
        "The ACTION line of the Federal Register document, which is removed from the text shown.", ["federal-register"], decision="Decide whether a rule already binds")
def _():
    for x in rows("select * from {frrule}"):
        m = re.search(r"ACTION:\s*(.+?)\n", x["text"]); s = re.search(r"SUMMARY:\s*(.+?)(?:\n\n[A-Z]{4,}[ A-Z]*:|$)", x["text"], re.S)
        if not m or not s: continue
        a = act(m.group(1).strip())
        if a: yield Cand(x["id"], "Agency: %s\nTitle: %s\nSummary: %s" % (x["author"], x["title"], clean(s.group(1), 1200)), a, None, x["id"], x["url"], {"action_line": m.group(1).strip()[:200], "citation": x["citation"]})

@family("notice_issuing_agency", "regulation", "choice", "publisher_field", "classify", "Which agency issued this Federal Register notice?", {},
        "The agency on the Federal Register record. Agency names and acronyms are removed from the text shown.", ["federal-register"], decision="Route a notice to an owner")
def _():
    R = list(rows("select * from {frnotice}")); top = [a for a, n in Counter(x["author"].split(";")[-1].strip() for x in R if x["author"]).most_common(40)]
    for x in R:
        a = (x["author"] or "").split(";")[-1].strip()
        if a not in top: continue
        t = x["title"] + "\n" + re.sub(r"(?s)^.*?(SUMMARY:|DATE)", r"\1", x["text"], count=1)
        for b in (x["author"] or "").split(";"):
            b = b.strip(); t = re.sub(re.escape(b), "[agency]", t, flags=re.I); w = b.split(); ac = "".join(c[0] for c in w if c[0].isupper())
            if len(ac) > 1: t = re.sub(r"\b%s\b" % ac, "[agency]", t)
            if len(w) > 1: t = re.sub(r"(?i)\b(the )?" + re.escape(" ".join(w[:2])) + r"\b", "[agency]", t)
        r = rng("ag", x["id"]); o, l = lettered(r, a, r.sample([b for b in top if b != a], 5))
        yield Cand(x["id"], clean(t, 1100), l, o, x["id"], x["url"], {"agency": x["author"]})

@family("regulation_heading_match", "regulation", "choice", "publisher_field", "match", "Which is the heading of this section of the Code of Federal Regulations?", {},
        "The section heading in the eCFR. Wrong options are headings from the same CFR part or the nearest parts.", ["ecfr"], decision="Find the governing section")
def _():
    R = list(rows("select * from {ecfr}")); by = defaultdict(list)
    H = lambda x: re.sub(r"^§+\s*[\w.\-–]+\s*", "", x["title"]).strip(" .")
    for x in R: by[x["citation"].rsplit(".", 1)[0]].append(H(x))
    for x in R:
        me = H(x); pool = sorted(set(by[x["citation"].rsplit(".", 1)[0]]) - {me})
        if len(pool) < 5 or len(me) < 5: continue
        b = x["text"].split("\n", 1)[-1]
        if me.lower() in b[:1100].lower(): continue
        r = rng("hd", x["id"]); w = set(me.lower().split()); near = sorted(r.sample(pool, min(25, len(pool))), key=lambda p: -len(w & set(p.lower().split())))[:5]
        o, l = lettered(r, me, near); yield Cand(x["id"], clean(b, 1000), l, o, x["id"], x["url"], {"citation": x["citation"]})

@family("amendment_applied", "regulation", "noul", "injected_error", "verify", "Does the text after the amendment show the instruction applied exactly, with nothing else changed?",
        {"yes": "Every ordered change is made in the right place and nothing else differs.", "no": "A change is missing, wrong or misplaced, or something else was changed."},
        "The instruction is written by code from a paragraph of the CFR and applied by code. In half of the items code then puts in one error: the change is not made, made in the wrong place, made with a wrong word or number, or a second change is added.", ["ecfr"], decision="Check a consolidated legal text")
def _():
    for x in rows("select * from {ecfr}"):
        P = [p for p in clean(x["text"]).split("\n")[1:] if 120 < len(p) < 900]
        if len(P) < 2: continue
        r = rng("amd", x["id"]); i = r.randrange(len(P) - 1); ps = P[i:i + 3]; j = r.randrange(len(ps)); t = ps[j]
        W = t.split(); 
        if len(W) < 24: continue
        for _try in range(12):
            a = r.randrange(4, len(W) - 5); n = r.randint(2, 5); old = " ".join(W[a:a + n])
            if sum(q.count(old) for q in ps) == 1 and re.match(r"^[\w ,$%\-]+$", old): break
        else: continue
        src = [q for k, q in enumerate(P) if q not in ps] or ps; z = r.choice(src).split(); b = r.randrange(0, max(1, len(z) - 5)); new = re.sub(r"[^\w ,$%\-]", "", " ".join(z[b:b + r.randint(2, 5)])).strip()
        kind = r.choice(["replace", "replace", "remove", "add"])
        if not new or new == old: continue
        if kind == "replace": ins = "remove the words “%s” and add in their place the words “%s”" % (old, new); done = t.replace(old, new)
        elif kind == "remove": ins = "remove the words “%s”" % old; done = re.sub(r"  +", " ", t.replace(old, "")).strip()
        else: ins = "add the words “%s” after the words “%s”" % (new, old); done = t.replace(old, old + " " + new)
        after = list(ps); after[j] = done; e = {}
        if r.random() < .5:
            k = r.choice(["not_applied", "wrong_text", "extra_change", "misplaced", "partial"])
            if k == "not_applied": after[j] = t
            elif k == "wrong_text":
                q = done.split(); c = r.randrange(max(1, a - 1), min(len(q) - 1, a + n + 1)); q[c] = r.choice([y for y in t.split() if y != q[c]] or ["shall"]); after[j] = " ".join(q)
            elif k == "extra_change":
                m = [c for c in range(len(ps)) if c != j] or [j]; c = r.choice(m); q = after[c].split(); u = r.randrange(3, len(q) - 2); del q[u]; after[c] = " ".join(q)
            elif k == "misplaced":
                m = [c for c in range(len(ps)) if c != j]
                if not m: continue
                c = r.choice(m); after[j] = t; q = after[c].split(); u = r.randrange(3, len(q) - 2); after[c] = " ".join(q[:u] + ([new] if kind != "remove" else []) + q[u + (1 if kind != "add" else 0):])
            else: after[j] = done.replace(new, " ".join(new.split()[:-1]), 1) if kind != "remove" and len(new.split()) > 1 else t.replace(old, old.split()[0], 1)
            right = list(ps); right[j] = done
            if after == right: continue
            e = {"error": k, "correct_text": done}
        yield Cand(x["id"], "INSTRUCTION\nIn paragraph %d of the text below, %s.\n\nTEXT BEFORE\n%s\n\nTEXT AFTER\n%s" % (j + 1, ins, "\n".join("%d. %s" % z for z in enumerate(ps, 1)), "\n".join("%d. %s" % z for z in enumerate(after, 1))), "no" if e else "yes", None, x["id"], x["url"], e)

PA = ["Health", "Taxation", "Armed Forces and National Security", "International Affairs", "Government Operations and Politics", "Crime and Law Enforcement", "Public Lands and Natural Resources", "Foreign Trade and International Finance", "Education", "Transportation and Public Works", "Finance and Financial Sector", "Immigration", "Commerce", "Energy", "Labor and Employment", "Agriculture and Food", "Environmental Protection", "Housing and Community Development"]
slug = lambda s: re.sub(r"\W+", "_", s.lower()).strip("_")
@family("bill_policy_area", "politics-influence", "choice", "publisher_field", "classify", "Which policy area is this bill in the US Congress assigned to?", {slug(p): p for p in PA},
        "The policy area that Congressional Research Service legislative analysts assigned on congress.gov.", ["congress-gov-bills"], decision="Route a bill to a policy desk")
def _():
    S = {}
    for x in rows("select id,text from {billsum}"): S.setdefault(x["id"].split(":")[1], x["text"])
    for x in rows("select * from {bills}"):
        if x["policy_area"] not in PA: continue
        k = "%s-%s-%s" % (x["congress"], str(x["bill_type"]).lower(), x["number"])
        yield Cand("bill:" + k, clean(x["title"] + ("\n" + S[k] if k in S else ""), 900), slug(x["policy_area"]), None, k, "https://www.congress.gov/", {})

@family("roll_call_result", "politics-influence", "noul", "arithmetic", "compute", "Did the motion carry? A plain vote needs more yeas than nays; a vote marked 2/3 needs at least two thirds of the yeas and nays combined.", {"yes": "It carried.", "no": "It failed."},
        "Computed from the party tallies and required to agree with the result the House Clerk recorded. The totals are left out.", ["house-clerk-roll-call-votes"], numeric=True, balance=1.5, decision="Compute an outcome from a tally")
def _():
    for x in rows("select * from {roll} where total_yea+total_nay>50"):
        y, n = x["total_yea"], x["total_nay"]; ok = (3 * y >= 2 * (y + n)) if "2/3" in (x["vote_type"] or "") else y > n; res = {"Passed": 1, "Agreed to": 1, "Failed": 0}.get(x["vote_result"])
        if res is None or bool(res) != ok: continue
        yield Cand("roll:%s:%s" % (x["year"], x["rollcall_num"]), "US House roll call %s, %s\nQuestion: %s\nType: %s\nRepublicans: %s yea, %s nay\nDemocrats: %s yea, %s nay\nIndependents: %s yea, %s nay" % (x["rollcall_num"], x["date"], x["vote_question"], x["vote_type"], x["r_yea"], x["r_nay"], x["d_yea"], x["d_nay"], x["i_yea"], x["i_nay"]), "yes" if ok else "no", None, "%s-%s" % (x["year"], x["rollcall_num"]), "https://clerk.house.gov/Votes", {"result": x["vote_result"]})

UK = {"donation": ("Donations and other support", "Donation or other support for activities as an MP"), "uk_hospitality": ("Gifts, benefits and hospitality from UK", "Gift, benefit or hospitality from a UK source"), "earnings": ("Employment and earnings", "Employment or earnings"), "visit": ("Visits outside", "Visit outside the UK"), "land": ("Land and property", "Land or property"), "shareholding": ("Shareholdings", "Shareholding"), "misc": ("Miscellaneous", "Miscellaneous, such as unpaid roles")}
@family("mp_interest_category", "politics-influence", "choice", "publisher_field", "classify", "Under which category is this interest registered in the UK Parliament's Register of Members' Financial Interests?", {k: v[1] for k, v in UK.items()},
        "The register category.", ["uk-parliament-register-of-interests"], decision="Classify a conflict-of-interest disclosure")
def _():
    for x in rows("select * from {ukint}"):
        k = [k for k, v in UK.items() if x["category"].startswith(v[0])]; t = clean(x["description"] or x["summary"], 700)
        if k and len(t) > 25: yield Cand("mp:%s" % x["mnis_id"], t, k[0], None, str(x["id"]), x["link"] or "", {"category": x["category"]})

# ------------------------------------------------------------------ enforcement and sanctions
OC = {"FA": ("formal_agreement", "Formal agreement"), "C&D": ("cease_and_desist", "Cease and desist or consent order"), "CMP": ("civil_money_penalty", "Civil money penalty"), "TERM": ("termination", "Termination of an earlier action")}
@family("bank_enforcement_type", "enforcement-legal", "choice", "publisher_field", "classify", "Which kind of enforcement document is this?", dict(OC.values()),
        "The action type in the Comptroller of the Currency's enforcement search.", ["occ-enforcement-actions"], decision="Classify a regulator's document")
def _():
    for x in rows("select * from {occ}"):
        k = x["title"].rsplit(": ", 1)[-1]; k = "TERM" if "termination" in k else k
        if k in OC:
            t = clean(x["text"]); t = t[min(500, len(t) // 4):]
            yield Cand(x["id"], clean(t[t.find(" ") + 1:], 1200), OC[k][0], None, x["id"], x["url"], {"action": x["title"]})

DT = {"Tax": ("tax", "Tax"), "Healthcare Fraud": ("health_care_fraud", "Health care fraud"), "Public Corruption": ("public_corruption", "Public corruption"), "Antitrust": ("antitrust", "Antitrust"), "Securities, Commodities, & Investment Fraud": ("securities_fraud", "Securities, commodities or investment fraud"), "COVID-Related Fraud": ("covid_fraud", "Pandemic relief fraud"), "False Claims Act": ("false_claims", "False Claims Act (civil)"), "Export Control": ("export_control", "Export control"), "Mortgage Fraud": ("mortgage_fraud", "Mortgage fraud"), "Foreign Corruption": ("foreign_corruption", "Foreign corruption")}
@family("doj_case_topic", "enforcement-legal", "choice", "publisher_field", "classify", "Under which topic did the US Department of Justice file this press release?", dict(DT.values()),
        "The topic tag on justice.gov.", ["doj-press-releases"], cap=16000, decision="Classify adverse news")
def _():
    for x in rows("select * from {doj}"):
        if x["doc_type"] in DT: yield Cand(x["id"], clean(x["title"] + "\n" + x["text"], 1200), DT[x["doc_type"]][0], None, x["id"], x["url"], {"topic": x["doc_type"]})

@family("sanctions_alias_match", "enforcement-legal", "noul", "publisher_field", "match", "Does OFAC list the second name as an alias of the first party?", {"yes": "Both names belong to one listed party.", "no": "The names belong to two different listed parties."},
        "The alias table of the OFAC sanctions list. Negatives pair a party with the alias of another listed party that shares a word or a spelling with it.", ["ofac-sdn"], decision="Clear or escalate a screening hit")
def _():
    N = lambda x: ("%s %s" % (x["firstName"] or "", x["lastName"])).strip()
    E = {x["uid"]: x for x in rows("select * from {ofac}")}; A = [x for x in rows("select * from {ofacaka}") if x["entry_uid"] in E and x["lastName"]]; idx = defaultdict(set)
    tk = lambda s: {w[:5] for w in re.findall(r"[A-Z]{4,}", s.upper())}; ns = defaultdict(set)
    for u, z in E.items(): ns[u].add(N(z).lower())
    for z in A: ns[z["entry_uid"]].add(N(z).lower())
    for i, x in enumerate(A):
        for w in tk(N(x)): idx[w].add(i)
    for i, x in enumerate(A):
        e = E[x["entry_uid"]]; r = rng("ofac", x["uid"]); nm = N(e); al = N(x); lab = "yes"
        if r.random() < .5:
            c = set()
            for w in tk(nm): c |= set(sorted(idx[w])[:80])
            c = [j for j in c if A[j]["entry_uid"] != x["entry_uid"] and E[A[j]["entry_uid"]]["sdnType"] == e["sdnType"] and not ns[A[j]["entry_uid"]] & ns[x["entry_uid"]]]    # one party listed twice is not a negative
            if not c: continue
            j = max(r.sample(sorted(c), min(12, len(c))), key=lambda j: len(tk(nm) & tk(N(A[j]))) / (1 + len(tk(N(A[j]))))); al = N(A[j]); lab = "no"
        yield Cand("ofac:%s" % x["entry_uid"], "Listed party (%s): %s\nOther name: %s" % (e["sdnType"].lower(), nm, al), lab, None, str(x["uid"]), "https://sanctionssearch.ofac.treas.gov/", {"program": e["program"]})

# ------------------------------------------------------------------ entities
def lei_ok(s): return int("".join(str(int(c, 36)) for c in s)) % 97 == 1
@family("lei_checksum", "entities-ownership", "noul", "arithmetic", "compute", "Is this Legal Entity Identifier valid under ISO 17442? Replace each letter by a number (A=10 to Z=35), read the result as one integer; it is valid if the remainder on division by 97 is 1.", {"yes": "The check digits are valid.", "no": "The check digits are not valid."},
        "ISO 7064 mod 97-10, computed. Half are identifiers from the GLEIF file; in the other half code changed one or two characters.", ["gleif-lei"], numeric=True, cap=12000, decision="Validate an identifier")
def _():
    for x in rows("select * from {lei} limit 30000"):
        s = x["lei"]; r = rng("lei", s)
        if not lei_ok(s): continue
        e = {}
        if r.random() < .5:
            i = r.randrange(4, 20); t = s[:i] + r.choice([c for c in "0123456789" + ("ABCDEFGHJKLMNPQRSTUVWXYZ" if i < 18 else "") if c != s[i]]) + s[i + 1:]
            if lei_ok(t): continue
            e = {"published": s}; s = t
        yield Cand("lei:" + x["lei"], "LEI: " + s, "no" if e else "yes", None, x["lei"], "https://search.gleif.org/", e)

@family("entity_other_name_match", "entities-ownership", "noul", "publisher_field", "match", "Is the second name another registered name of the same legal entity (a former, trading or translated name)?", {"yes": "Both names belong to one entity.", "no": "The names belong to different entities."},
        "The other-name fields of the GLEIF record. Negatives take the other name of a different entity in the same country that shares a word with it.", ["gleif-lei"], decision="Resolve two records to one entity")
def _():
    R = [x for x in rows("select * from {lei} where other is not null and length(other)>3") if x["name"] and x["other"].lower() != x["name"].lower()]; idx = defaultdict(list)
    tk = lambda s: {w for w in re.findall(r"[A-Z]{4,}", s.upper())}
    for i, x in enumerate(R):
        for w in sorted(tk(x["other"])): idx[x["country"], w].append(i)
    for i, x in enumerate(R):
        r = rng("ent", x["lei"]); o, lab = x["other"], "yes"
        if r.random() < .5:
            c = [j for w in sorted(tk(x["name"])) for j in idx[x["country"], w][:200] if j != i and R[j]["name"] != x["name"]]
            if not c: continue
            j = max(r.sample(c, min(8, len(c))), key=lambda j: len(tk(x["name"]) & tk(R[j]["other"]))); o, lab = R[j]["other"], "no"
        yield Cand("lei:" + x["lei"], "Name: %s (%s, %s)\nOther name: %s" % (x["name"], x["city"], x["country"], o), lab, None, x["lei"], "https://search.gleif.org/", {"other_name_type": x["othertype"]})

SECT = {"finance": ((64, 66), "Financial and insurance activities"), "real_estate": ((68, 68), "Real estate"), "construction": ((41, 43), "Construction"), "manufacturing": ((10, 33), "Manufacturing"), "trade": ((45, 47), "Wholesale and retail trade"), "hospitality": ((55, 56), "Accommodation and food service"), "information": ((58, 63), "Information and communication"), "transport": ((49, 53), "Transport and storage"), "health": ((86, 88), "Health and social work"), "education": ((85, 85), "Education")}
@family("company_sector_from_name", "entities-ownership", "choice", "publisher_field", "classify", "Which sector does this UK company's registered business activity fall in?", {k: v[1] for k, v in SECT.items()},
        "The company's own SIC 2007 code at Companies House, grouped into sections. Many names say little, so this family has a low ceiling.", ["uk-companies-house-bulk"], decision="Enrich a customer record")
def _():
    for x in rows("select * from {ch}"):
        m = re.match(r"(\d{2})\d{3}", x["sic"] or "")
        k = [k for k, v in SECT.items() if m and v[0][0] <= int(m.group(1)) <= v[0][1]]
        if k: yield Cand("ch:" + x["num"], "%s\n%s, incorporated %s" % (x["name"], x["category"], x["inc"]), k[0], None, x["num"], "https://find-and-update.company-information.service.gov.uk/company/" + x["num"], {"sic": x["sic"]})

# ------------------------------------------------------------------ households and labour
@family("occupation_for_duties", "households-labor", "choice", "publisher_field", "match", "Which occupation do these duties describe?", {},
        "The title of the occupation in the Department of Labor's wage file. Wrong options are occupations of the same major group.", ["dol-oflc-prevailing-wage-data"], decision="Assign an occupation code")
def _():
    D = {}
    for x in rows("select distinct soc_code,title,description from {soc} where length(description)>60"): D.setdefault((x["title"], x["description"]), x["soc_code"])
    by = defaultdict(set)
    for (t, d), c in D.items(): by[c[:2]].add(t)
    for (t, d), c in sorted(D.items()):
        for v in range(3):
            r = rng("soc", t, d, v); pool = sorted(by[c[:2]] - {t})
            if len(pool) < 5: break
            o, l = lettered(r, t, r.sample(pool, 5)); yield Cand("soc:" + c, clean(d, 700), l, o, c, "https://flag.dol.gov/wage-data/wage-search", {"title": t})

@family("prevailing_wage_level", "households-labor", "score", "arithmetic", "compute", "Which is the highest prevailing wage level that this offered hourly wage meets or exceeds?", {"0": "Below level 1", "1": "Level 1", "2": "Level 2", "3": "Level 3", "4": "Level 4"},
        "Comparison with the four published wage levels. The levels come from the Department of Labor; the offer is drawn by code, sometimes as an annual salary for 2,080 hours.", ["dol-oflc-prevailing-wage-data"], numeric=True, cap=16000, decision="Check an offer against a wage floor")
def _():
    for x in rows("select * from {wages} where level4>level3 and level3>level2 and level2>level1 and level4<300"):
        L = [x["level%d" % i] for i in range(1, 5)]; r = rng("w", x["area"], x["soc_code"], x["wage_year"]); w = round(r.uniform(L[0] * .8, L[3] * 1.15), 2); lv = sum(w >= z for z in L)
        if min(abs(w - z) for z in L) < .05: continue
        an = r.random() < .5; lvl = "\n".join("Level %d: $%.2f per hour" % (i + 1, z) for i, z in enumerate(L))
        yield Cand("wage:%s|%s" % (x["area"], x["soc_code"]), "Occupation %s, area %s, wage year %s\n%s\nOffer: %s" % (x["soc_code"], x["area"], x["wage_year"], lvl, "$%s per year for 2,080 hours" % num(w * 2080) if an else "$%.2f per hour" % w), str(lv), None, "", "https://flag.dol.gov/wage-data/wage-search", {"hourly": w})

# ------------------------------------------------------------------ insurance
SE = {"thunderstorm_wind": "Thunderstorm Wind", "hail": "Hail", "flash_flood": "Flash Flood", "flood": "Flood", "high_wind": "High Wind", "tornado": "Tornado", "winter_storm": "Winter Storm", "heavy_snow": "Heavy Snow", "wildfire": "Wildfire", "drought": "Drought", "lightning": "Lightning", "coastal_flood": "Coastal Flood"}
@family("storm_event_type", "insurance", "choice", "publisher_field", "classify", "Which event type did the National Weather Service record for this loss narrative?", SE,
        "The event type in the NOAA Storm Events Database.", ["noaa-storm-events"], decision="Assign a cause of loss")
def _():
    inv = {v: k for k, v in SE.items()}
    for x in rows("select * from {storm} where length(EVENT_NARRATIVE)>80"):
        if x["EVENT_TYPE"] in inv: yield Cand("storm:%s" % x["EPISODE_ID"], clean(x["EVENT_NARRATIVE"], 800), inv[x["EVENT_TYPE"]], None, str(x["EVENT_ID"]), "https://www.ncdc.noaa.gov/stormevents/eventdetails.jsp?id=%s" % x["EVENT_ID"], {})

@family("storm_casualties_reported", "insurance", "noul", "publisher_field", "read", "Were any people killed or injured in this event?", {"yes": "At least one death or injury was recorded.", "no": "No death or injury was recorded."},
        "The death and injury counts in the NOAA Storm Events Database.", ["noaa-storm-events"], balance=1.0, decision="Flag a claim for special handling")
def _():
    for x in rows("select *, INJURIES_DIRECT+INJURIES_INDIRECT+DEATHS_DIRECT+DEATHS_INDIRECT n from {storm} where length(EVENT_NARRATIVE)>100 and (n>0 or regexp_matches(EVENT_NARRATIVE,'(?i)injur|people|man |woman|driver|resident|rescue|vehicle'))"):
        if x["n"] > 0 and not re.search(r"(?i)injur|kill|dea(d|th)|died|fatal|drown|hurt|hospital|lost (his|her|their) li|casualt|burn(s|ed) to|struck (a|an|the|by)", clean(x["EVENT_NARRATIVE"], 900)): continue   # recorded, but not in the narrative
        yield Cand("storm:%s" % x["EPISODE_ID"], clean(x["EVENT_NARRATIVE"], 900), "yes" if x["n"] > 0 else "no", None, str(x["EVENT_ID"]), "https://www.ncdc.noaa.gov/stormevents/eventdetails.jsp?id=%s" % x["EVENT_ID"], {"casualties": x["n"]})

FC = {"debris": "Debris Removal", "protective": "Emergency Protective Measures", "roads": "Roads and Bridges", "water_control": "Water Control Facilities", "buildings": "Buildings and Equipment", "utilities": "Utilities", "parks": "Parks, Recreational Facilities, and Other Items", "management": "Management Costs"}
@family("disaster_damage_category", "insurance", "choice", "publisher_field", "classify", "Which damage category did FEMA assign to this public assistance project?", FC, "The damage category code on the FEMA project record.", ["openfema-public-assistance-projects"], decision="Assign a claim category")
def _():
    inv = {v: k for k, v in FC.items()}
    for x in rows("select applicationTitle t,damageCategoryDescrip c,min(incidentType) i,min(disasterNumber) d,min(pwNumber) p from {fema} group by 1,2 qualify count(*) over (partition by t)=1"):
        if x["c"] in inv and re.search(r"[A-Za-z]{4}", x["t"]): yield Cand("fema:%s" % x["d"], "Incident: %s\nProject: %s" % (x["i"], x["t"]), inv[x["c"]], None, "%s-%s" % (x["d"], x["p"]), "https://www.fema.gov/openfema-data-page/public-assistance-funded-projects-details-v1", {})

@family("disaster_federal_share", "insurance", "choice", "arithmetic", "compute", "Which federal cost share was applied to this project (federal share divided by project amount)?", {"75": "75%", "90": "90%", "100": "100%"}, "Federal share obligated divided by project amount on the FEMA record.", ["openfema-public-assistance-projects"], numeric=True, cap=16000, balance=2, decision="Recover a rate from two amounts")
def _():
    for x in rows("select * from {fema} where projectAmount>5000 and federalShareObligated>0"):
        q = x["federalShareObligated"] / x["projectAmount"]; k = [z for z in (75, 90, 100) if abs(q - z / 100) < .0005]
        if k: yield Cand("fema:%s" % x["disasterNumber"], "%s, %s\nProject amount: %s\nFederal share obligated: %s" % (x["incidentType"], x["stateAbbreviation"], money(x["projectAmount"], 2), money(x["federalShareObligated"], 2)), str(k[0]), None, "%s-%s" % (x["disasterNumber"], x["pwNumber"]), "https://www.fema.gov/openfema-data-page/public-assistance-funded-projects-details-v1", {"ratio": round(q, 4)})

# ------------------------------------------------------------------ macro
@family("indicator_for_definition", "macro", "choice", "publisher_field", "match", "Which World Bank indicator does this definition describe?", {}, "The indicator name in World Development Indicators metadata. Wrong options come from the same topic.", ["world-bank-wdi"], decision="Find the right series")
def _():
    R = list(rows('select "Series Code" c,"Topic" t,"Indicator Name" n,"Long definition" d from {wdiser} where length("Long definition")>60')); by = defaultdict(list)
    D = {x["n"]: clean(x["d"]).lower() for x in R}
    for x in R: by[(x["t"] or "").split(":")[0]].append(x["n"])
    for x in R:
        pool = sorted(set(by[(x["t"] or "").split(":")[0]]) - {x["n"]}); pool = [p for p in pool if D[p] != D[x["n"]]]; w = set(x["n"].lower().split())   # indicators that share a definition cannot be told apart
        near = sorted(pool, key=lambda p: (-len(w & set(p.lower().split())) / len(w | set(p.lower().split())), p))[:14]
        for v in range(3):
            r = rng("wdi", x["c"], v)
            if len(near) < 5: break
            o, l = lettered(r, x["n"], r.sample(near, 5)); yield Cand("wdi:" + x["c"], clean(x["d"], 800), l, o, x["c"], "https://data.worldbank.org/indicator/" + x["c"], {})

@family("largest_change_in_series", "macro", "choice", "arithmetic", "compute", "In which year did this series rise most, in absolute terms, from the year before?", {}, "Largest year-on-year difference in the World Development Indicators values shown.", ["world-bank-wdi"], numeric=True, cap=20000, decision="Find an event in a series")
def _():
    ys = [str(y) for y in range(2005, 2025)]
    for x in rows("select * from {wdi} where hash(\"Country Code\"||\"Indicator Code\")%6=0"):
        r = rng("wl", x["Country Code"], x["Indicator Code"]); s = r.randrange(0, len(ys) - 7); Y = ys[s:s + 7]; v = [x.get(y) for y in Y]
        if any(z is None for z in v): continue
        v = [float(z) for z in v]; m = max(map(abs, v))
        if m == 0 or len(set(v)) < 6: continue
        d = 0 if m >= 1000 else 2 if m >= 1 else 4; v = [round(z, d) for z in v]; g = [b - a for a, b in zip(v, v[1:])]; q = sorted(g)
        if q[-1] <= 0 or q[-1] - q[-2] < .1 * q[-1]: continue
        yield Cand("wdi:" + x["Indicator Code"], "%s, %s\n" % (x["Indicator Name"], x["Country Name"]) + "\n".join("%s: %s" % (y, num(z, d)) for y, z in zip(Y, v)), "Y" + Y[1 + g.index(q[-1])], {"Y" + y: y for y in Y[1:]}, "%s|%s" % (x["Country Code"], x["Indicator Code"]), "https://data.worldbank.org/indicator/" + x["Indicator Code"], {"changes": [round(z, 6) for z in g]})

@family("country_income_group", "macro", "score", "publisher_field", "classify", "Which World Bank income group is this economy most likely in, given these indicators?", {"0": "Low income", "1": "Lower middle income", "2": "Upper middle income", "3": "High income"}, "The income group in the World Bank country file. The country's name is withheld.", ["world-bank-wdi"], numeric=True, decision="Band a country")
def _():
    G = {"Low income": "0", "Lower middle income": "1", "Upper middle income": "2", "High income": "3"}; C = {x["Country Code"]: x for x in rows("select * from {wdicty}")}; V = defaultdict(dict)
    K = {"SP.DYN.LE00.IN": "Life expectancy at birth, years", "SP.URB.TOTL.IN.ZS": "Urban population, %", "NV.AGR.TOTL.ZS": "Agriculture, value added, % of GDP", "IT.NET.USER.ZS": "Individuals using the internet, %", "SP.DYN.TFRT.IN": "Births per woman", "SH.DYN.MORT": "Under-5 deaths per 1,000 births"}
    for x in rows("select * from {wdi} where \"Indicator Code\" in (%s)" % ",".join("'%s'" % k for k in K)): V[x["Country Code"]][x["Indicator Code"]] = x
    for c, d in V.items():
        g = G.get((C.get(c) or {}).get("Income Group"))
        if g is None: continue
        for y in range(2016, 2024):
            p = [(K[k], d[k].get(str(y))) for k in K if k in d]; p = [(a, float(b)) for a, b in p if b is not None]
            if len(p) >= 4: yield Cand("country:" + c, "Indicators for %d\n" % y + "\n".join("%s: %.1f" % z for z in p), g, None, "%s-%d" % (c, y), "https://datahelpdesk.worldbank.org/knowledgebase/articles/906519", {"country": c})

# ------------------------------------------------------------------ public finance
FR = {"allowable_costs": ("B", "Allowable costs and cost principles"), "cash_management": ("C", "Cash management"), "eligibility": ("E", "Eligibility"), "equipment": ("F", "Equipment and real property management"), "matching": ("G", "Matching, level of effort, earmarking"), "period": ("H", "Period of performance"), "procurement": ("I", "Procurement, suspension and debarment"), "reporting": ("L", "Reporting"), "subrecipient": ("M", "Subrecipient monitoring"), "special_tests": ("N", "Special tests and provisions")}
def fac():
    F = {}
    for x in rows("select report_id,reference_number,min(type_requirement) t,count(distinct type_requirement) nt,min(is_material_weakness) m,max(is_material_weakness) m2,min(is_significant_deficiency) s,max(is_significant_deficiency) s2,min(is_repeat_finding) rp,max(is_repeat_finding) rp2,min(is_questioned_costs) q,max(is_questioned_costs) q2 from {facf} group by 1,2"): F[x["report_id"], x["reference_number"]] = x
    for x in rows("select * from {fact}"):
        f = F.get((x["report_id"], x["finding_ref_number"]))
        if f: yield x, f, clean(x["finding_text"])
FU = "https://app.fac.gov/dissemination/summary/"
@family("audit_finding_requirement", "public-finance", "choice", "publisher_field", "classify", "Which compliance requirement does this single-audit finding concern?", {k: v[1] for k, v in FR.items()}, "The compliance requirement code the auditor entered on the federal audit form.", ["federal-audit-clearinghouse"], decision="Route an audit finding")
def _():
    inv = {v[0]: k for k, v in FR.items()}
    for x, f, t in fac():
        if f["nt"] == 1 and f["t"] in inv: yield Cand("fac:" + x["report_id"], clean(t, 1300), inv[f["t"]], None, "%s|%s" % (x["report_id"], x["finding_ref_number"]), FU + x["report_id"], {"code": f["t"]})

@family("audit_material_weakness", "public-finance", "noul", "publisher_field", "classify", "Did the auditor classify this finding as a material weakness, rather than a significant deficiency?", {"yes": "Material weakness", "no": "Significant deficiency"}, "The auditor's check boxes on the federal audit form. The two terms are masked in the text.", ["federal-audit-clearinghouse"], balance=1.0, decision="Grade the severity of a finding")
def _():
    for x, f, t in fac():
        if f["m"] != f["m2"] or f["s"] != f["s2"] or {f["m"], f["s"]} != {"Y", "N"}: continue
        t = re.sub(r"(?i)material(ly)? weakness(es)?|significant deficienc(y|ies)", "[severity]", t)
        yield Cand("fac:" + x["report_id"], clean(t, 1500), "yes" if f["m"] == "Y" else "no", None, "%s|%s" % (x["report_id"], x["finding_ref_number"]), FU + x["report_id"], {})

@family("audit_questioned_costs", "public-finance", "noul", "publisher_field", "read", "Did this audit finding report questioned costs?", {"yes": "Questioned costs were reported.", "no": "No questioned costs were reported."}, "The questioned costs box on the federal audit form.", ["federal-audit-clearinghouse"], balance=1.0, decision="Find money at risk")
def _():
    for x, f, t in fac():
        if f["q"] == f["q2"] and f["q"] in ("Y", "N"): yield Cand("fac:" + x["report_id"], clean(t, 1800), "yes" if f["q"] == "Y" else "no", None, "%s|%s" % (x["report_id"], x["finding_ref_number"]), FU + x["report_id"], {})

GA = {"health": ("HL", "Health"), "science": ("ST", "Science, technology and other research"), "natural_resources": ("NR", "Natural resources"), "education": ("ED", "Education"), "environment": ("ENV", "Environment"), "social_services": ("ISS", "Income security and social services"), "law": ("LJL", "Law, justice and legal services"), "agriculture": ("AG", "Agriculture"), "energy": ("EN", "Energy"), "transportation": ("T", "Transportation"), "employment": ("ELT", "Employment, labor and training"), "humanities": ("HU", "Humanities")}
@family("grant_activity_category", "public-finance", "choice", "publisher_field", "classify", "Which category of funding activity did the agency give this grant opportunity?", {k: v[1] for k, v in GA.items()}, "The category code on grants.gov. Opportunities with more than one code are left out.", ["grants-gov-opportunities"], decision="Match an opportunity to a programme")
def _():
    inv = {v[0]: k for k, v in GA.items()}
    for x in rows("select * from {grants}"):
        if x["CategoryOfFundingActivity"] in inv: yield Cand("grant:%s" % x["OpportunityID"], clean(x["OpportunityTitle"] + "\n" + re.sub(r"<[^>]+>|&\w+;", " ", x["Description"]), 1100), inv[x["CategoryOfFundingActivity"]], None, str(x["OpportunityID"]), "https://www.grants.gov/search-results-detail/%s" % x["OpportunityID"], {})

@family("contract_goods_works_services", "public-finance", "choice", "publisher_field", "classify", "Did the buyer classify this public contract as goods, works or services?", {"goods": "Goods (supplies)", "works": "Works (construction)", "services": "Services"}, "The main procurement category on the UK government notice.", ["uk-contracts-finder-find-a-tender"], balance=1.5, decision="Apply the right procurement threshold")
def _():
    for x in rows("select distinct on(title,description) * from {ukcf}"): yield Cand("ocid:" + x["ocid"], clean(x["title"] + "\n" + x["description"], 900), x["main_category"], None, x["ocid"], x["url"] or "", {"cpv": x["cpv_description"]})

CQZ = {"education": "Education/training", "religion": "Religious Activities", "health": "The Advancement Of Health Or Saving Of Lives", "poverty": "The Prevention Or Relief Of Poverty", "arts": "Arts/culture/heritage/science", "sport": "Amateur Sport", "environment": "Environment/conservation/heritage", "animals": "Animals", "housing": "Accommodation/housing", "overseas": "Overseas Aid/famine Relief"}
@family("charity_purpose", "public-finance", "choice", "publisher_field", "classify", "Which single purpose did this charity register?", CQZ, "The 'what the charity does' classification in the Charity Commission register. Charities with more than one purpose are left out.", ["uk-charity-commission-register"], decision="Classify a donee")
def _():
    C = defaultdict(list); inv = {v.lower(): k for k, v in CQZ.items()}
    for x in rows("select registered_charity_number n,classification_description d from {charcls} where classification_type='What'"): C[x["n"]].append(x["d"])
    for x in rows("select * from {charity}"):
        d = C.get(x["registered_charity_number"], [])
        if len(d) == 1 and d[0].lower() in inv: yield Cand("charity:%s" % x["registered_charity_number"], clean(x["charitable_objects"], 800), inv[d[0].lower()], None, str(x["registered_charity_number"]), "https://register-of-charities.charitycommission.gov.uk/", {})

@family("nonprofit_return_check", "public-finance", "noul", "injected_error", "compute", "Do both relations hold: revenue less expenses = total revenue - total expenses, and net assets = total assets - total liabilities?", HOLD, "IRS Form 990 figures as filed; in half of them code changed one figure.", ["irs-form-990"], numeric=True, decision="Accept or reject an extracted return")
def _():
    N = {"total_revenue": "Total revenue", "total_expenses": "Total expenses", "revenue_less_expenses": "Revenue less expenses", "total_assets_eoy": "Total assets, end of year", "total_liabilities_eoy": "Total liabilities, end of year", "net_assets_eoy": "Net assets, end of year"}
    for x in rows("select * from {f990} where total_liabilities_eoy>500 and total_expenses>1000 and revenue_less_expenses is not null and net_assets_eoy is not null and total_assets_eoy is not null"):
        z = [float(x[k]) for k in N]
        if abs(z[0] - z[1] - z[2]) > 1 or abs(z[3] - z[4] - z[5]) > 1: continue
        v, k, e = inject(x["object_id"], {N[a]: x[a] for a in N}); yield Cand("990:%s" % x["object_id"], table("Form %s, tax year %s" % (x["return_type"], x["tax_year"]), v.items()), "no" if k else "yes", None, str(x["object_id"]), "https://www.irs.gov/charities-non-profits/form-990-series-downloads", e)

# ------------------------------------------------------------------ real estate
@family("loan_within_conforming_limit", "real-estate", "noul", "arithmetic", "read", "Is this mortgage within the conforming loan limit for the property?", {"yes": "At or below the limit for that number of units.", "no": "Above the limit for that number of units."}, "Comparison with the FHFA limit for the county and number of units. The limits are published; the loan amount is drawn by code.", ["fhfa-conforming-loan-limits"], numeric=True, decision="Apply an eligibility rule from a table")
def _():
    for x in rows("select * from {cll} where limit_4_units is not null"):
        L = [float(x[k]) for k in ("limit_1_unit", "limit_2_units", "limit_3_units", "limit_4_units")]; r = rng("cll", x["year"], x["basis"], x["state_fips"], x["county_fips"]); u = r.randrange(4); a = round(L[u] * r.uniform(.8, 1.2) / 500) * 500
        if abs(a - L[u]) < 1000: continue
        yield Cand("county:%s%s" % (x["state_fips"], x["county_fips"]), "%s, %s, %s limits\n1 unit: %s\n2 units: %s\n3 units: %s\n4 units: %s\nLoan: %s on a %d-unit property" % (x["county_name"], x["state"], x["year"], *map(money, L), money(a), u + 1), "yes" if a <= L[u] else "no", None, "%s-%s%s" % (x["year"], x["state_fips"], x["county_fips"]), "https://www.fhfa.gov/data/conforming-loan-limit", {"limit": L[u]})

@family("assessment_ratio_check", "real-estate", "noul", "injected_error", "compute", "Is the stated sales ratio equal to assessed value divided by sale amount?", {"yes": "The ratio is right.", "no": "The ratio is not what the two amounts give."}, "Connecticut property sale records; in half of them code changed the ratio or one amount.", ["connecticut-real-estate-sales"], numeric=True, decision="Check a derived figure")
def _():
    for x in rows("select * from {ct} where try_cast(salesratio as double) between 0.1 and 2"):
        a, s, q = float(x["assessedvalue"]), float(x["saleamount"]), float(x["salesratio"])
        if abs(a / s - q) > .006: continue
        r = rng("ct", x["serialnumber"], x["listyear"], x["town"]); q = a / s; e = {}
        if r.random() < .5:
            if r.random() < .5: n = q * r.choice([.7, .8, .88, 1.12, 1.2, 1.35]); e = {"changed": "ratio", "published": round(q, 3), "shown": round(n, 3)}; q = n
            else: n, k = corrupt(r, s); n = abs(n); n = n if abs(n / s - 1) > .06 else s * 1.2; e = {"changed": "sale amount", "published": s, "shown": n}; s = n
        yield Cand("ct:%s|%s" % (x["town"], x["address"]), "%s, %s, recorded %s\nAssessed value: %s\nSale amount: %s\nSales ratio: %.3f" % (x["propertytype"] or "Property", x["town"], str(x["daterecorded"])[:10], money(a), money(s), q), "no" if e else "yes", None, "%s|%s" % (x["listyear"], x["serialnumber"]), "https://data.ct.gov/", e)

# ------------------------------------------------------------------ research
RF = {"BLS": ("life_sciences", "Basic life sciences"), "HSC": ("health_sciences", "Health sciences"), "PHY": ("physical_sciences", "Physical sciences"), "B/T": ("business_technology", "Business and technology"), "SOC": ("social_sciences", "Social sciences"), "ENV": ("environment", "Environmental sciences"), "HUM": ("humanities", "Humanities")}
@family("retracted_paper_field", "research-text", "choice", "publisher_field", "classify", "Which broad field is this paper in?", dict(RF.values()), "The subject code in the Retraction Watch database. Papers coded in more than one field are left out.", ["retraction-watch-database"], decision="Route a document by subject")
def _():
    for x in rows("select * from {retract}"):
        k = set(re.findall(r"\(([A-Z/]{3})\)", x["subject"] or ""))
        if len(k) == 1 and list(k)[0] in RF and x["title"]: yield Cand("rw:%s" % x["rid"], "Title: %s\nJournal: %s" % (clean(x["title"], 400), x["journal"]), RF[list(k)[0]][0], None, str(x["rid"]), "https://gitlab.com/crossref/retraction-watch-data", {"subject": x["subject"][:200]})

# ------------------------------------------------------------------ trade
@family("tariff_heading", "trade-supply-chain", "choice", "publisher_field", "match", "Under which four-digit tariff heading does this product line fall?", {}, "The position of the line in the US Harmonized Tariff Schedule. Wrong options are headings of the same chapter.", ["usitc-hts-schedule"], decision="Classify goods for customs")
def _():
    head, path, L = {}, {}, []
    for x in rows("select * from {hts}"):
        c, i, d = (x["htsno"] or "").strip(), int(x["indent"] or 0), clean(re.sub(r"<[^>]+>", "", x["description"] or "")).strip(" :")
        path = {k: v for k, v in path.items() if k < i}; path[i] = d
        if i == 0 and len(c) == 4: head[c] = d
        elif len(re.sub(r"\D", "", c)) >= 8 and i > 0: L.append((c, [path[k] for k in sorted(path) if k > 0]))
    ch = defaultdict(list)
    for c in head: ch[c[:2]].append(c)
    for c, p in L:
        h4 = c[:4]; t = " > ".join(p)
        if h4 not in head or len(t) < 15 or len(ch[c[:2]]) < 6: continue
        r = rng("hts", c); near = sorted((k for k in ch[c[:2]] if k != h4), key=lambda k: abs(int(k) - int(h4)))[:12]; o, l = lettered(r, "%s %s" % (h4, head[h4][:260]), ["%s %s" % (k, head[k][:260]) for k in r.sample(near, 5)])
        yield Cand("hts:" + c[:7], "Product line: " + clean(t, 600), l, o, c, "https://hts.usitc.gov/search?query=" + c, {})

NS = {"11": "Agriculture, forestry and fishing", "21": "Mining, oil and gas", "31": "Food, beverage, textile and apparel manufacturing", "32": "Wood, paper, chemical, plastic and mineral products manufacturing", "33": "Metal, machinery, electronics and other manufacturing"}
@family("import_code_industry", "trade-supply-chain", "choice", "publisher_field", "classify", "Which industry produces this imported commodity?", {"n" + k: v for k, v in NS.items()}, "The NAICS code the Census Bureau assigns to the import code.", ["census-trade-code-schedules"], decision="Map trade lines to industries")
def _():
    for x in rows("select * from {sched}"):
        k = str(x["naics"] or "")[:2]
        if k in NS: yield Cand("hts:%s.%s" % (x["commodity"][:4], x["commodity"][4:6]), x["description_long"], "n" + k, None, x["commodity"], "https://www.census.gov/foreign-trade/schedules/b/", {"naics": x["naics"]})

# ------------------------------------------------------------------ venture and innovation
ND = {"MPS": "Mathematical and Physical Sciences", "CISE": "Computer and Information Science and Engineering", "ENG": "Engineering", "GEO": "Geosciences", "BIO": "Biological Sciences", "EDU": "STEM Education", "SBE": "Social, Behavioral and Economic Sciences", "TIP": "Technology, Innovation and Partnerships"}
@family("research_award_directorate", "venture-innovation", "choice", "publisher_field", "classify", "Which directorate of the US National Science Foundation funded this award?", ND, "The directorate on the NSF award record.", ["nsf-awards"], decision="Classify funded research")
def _():
    for x in rows("select * from {nsf}"):
        if x["dirAbbr"] in ND: yield Cand("nsf:%s" % x["id"], clean(x["title"] + "\n" + re.sub(r"<[^>]+>", " ", x["abstractText"]), 1200), x["dirAbbr"], None, str(x["id"]), "https://www.nsf.gov/awardsearch/showAward?AWD_ID=%s" % x["id"], {})

SA = {"defense": "Department of Defense", "health": "Department of Health and Human Services", "energy": "Department of Energy", "nasa": "National Aeronautics and Space Administration", "nsf": "National Science Foundation", "agriculture": "Department of Agriculture", "epa": "Environmental Protection Agency", "commerce": "Department of Commerce"}
@family("small_business_award_agency", "venture-innovation", "choice", "publisher_field", "classify", "Which agency made this small business research award?", SA, "The agency on the SBIR/STTR award record. Agency names and acronyms are masked.", ["sbir-sttr-awards"], decision="Match a technology to a buyer")
def _():
    inv = {v: k for k, v in SA.items()}
    for x in rows("select distinct on(title) * from {sbir}"):
        if x["agency"] in inv:
            t = re.sub(r"(?i)\b(DoD|NASA|NIH|NSF|DOE|USDA|EPA|NOAA|NIST|DARPA|Navy|Naval|Air Force|USAF|Army)\b|" + re.escape(x["agency"]), "[agency]", x["title"] + "\n" + x["abstract"])
            yield Cand("sbir:%s" % x["title"][:80].lower(), clean(t, 1100), inv[x["agency"]], None, str(x["num"]), "https://www.sbir.gov/awards", {})

FCL = {"0": "Class III: not likely to cause adverse health consequences", "1": "Class II: temporary or reversible health consequences, or a remote chance of serious ones", "2": "Class I: reasonable probability of serious health consequences or death"}
for nm, tb, src, wh in (("device_recall_severity", "fdadev", "openfda-device-bulk", "medical device"), ("drug_recall_severity", "fdadrug", "openfda-drug-bulk", "drug")):
    def gen(tb=tb):
        for x in rows("select event_id e,reason_for_recall t,classification c,min(product_description) p,min(recall_number) n,min(recall_initiation_date) i,max(center_classification_date) d from {%s} where length(reason_for_recall)>25 group by 1,2,3 qualify count(*) over (partition by e,t)=1" % tb):
            k = {"Class III": "0", "Class II": "1", "Class I": "2"}.get(x["c"])
            if k: yield Cand("fdaevent:%s" % x["e"], "Product: %s\nReason for recall: %s" % (clean(x["p"], 300), clean(x["t"], 800)), k, None, x["n"], "https://www.accessdata.fda.gov/scripts/ires/", {"recall_started": str(x["i"]), "classified_on": str(x["d"])})
    family(nm, "venture-innovation", "score", "later_record", "classify", "How severe did the FDA later judge this %s recall to be?" % wh, FCL, "The FDA's classification, made after the firm started the recall.", [src], balance=2.5, decision="Triage a product event before the regulator rules")(gen)

# ------------------------------------------------------------------ esg and safety
MC = {"handling": "HANDLING OF MATERIALS", "slip_fall": "SLIP OR FALL OF PERSON", "hand_tools": "HANDTOOLS (NONPOWERED)", "machinery": "MACHINERY", "roof_fall": "FALL OF ROOF OR BACK", "powered_haulage": "POWERED HAULAGE", "hoisting": "HOISTING", "electrical": "ELECTRICAL", "fire": "FIRE", "gas_ignition": "IGNITION OR EXPLOSION OF GAS OR DUST"}
@family("mine_accident_class", "esg-climate", "choice", "publisher_field", "classify", "Under which accident classification was this mine accident reported?", {k: v.capitalize() for k, v in MC.items()}, "The accident classification on the MSHA report.", ["msha-open-government-data"], cap=20000, decision="Code a safety incident")
def _():
    inv = {v: k for k, v in MC.items()}
    for x in rows("select * from {msha}"):
        if x["classification"] in inv: yield Cand("msha:%s" % x["document_no"], clean(x["narrative"], 700), inv[x["classification"]], None, str(x["document_no"]), "https://www.msha.gov/data-and-reports", {})

MS = {"ACCIDENT ONLY": "0", "NO DYS AWY FRM WRK,NO RSTR ACT": "1", "DAYS RESTRICTED ACTIVITY ONLY": "2", "DAYS AWAY FROM WORK ONLY": "3", "DYS AWY FRM WRK & RESTRCTD ACT": "3", "PERM TOT OR PERM PRTL DISABLTY": "4", "FATALITY": "5"}
@family("mine_injury_severity", "esg-climate", "score", "later_record", "forecast", "How severe was the outcome that was finally recorded for this mine accident?", {"0": "No injury", "1": "Injury with no lost or restricted days", "2": "Restricted duty only", "3": "Days away from work", "4": "Permanent disability", "5": "Death"}, "The degree of injury on the MSHA record, settled once lost days were known.", ["msha-open-government-data"], cap=20000, balance=4, decision="Set a reserve from a first report")
def _():
    for x in rows("select * from {msha}"):
        if x["degree_injury"] in MS: yield Cand("msha:%s" % x["document_no"], clean(x["narrative"], 700), MS[x["degree_injury"]], None, str(x["document_no"]), "https://www.msha.gov/data-and-reports", {"days_lost": x["days_lost"]})

@family("vehicle_complaint_component", "esg-climate", "choice", "publisher_field", "classify", "Which vehicle component did the owner file this complaint under?", {"engine": "Engine", "electrical": "Electrical system", "power_train": "Power train", "fuel": "Fuel or propulsion system", "steering": "Steering", "brakes": "Service brakes", "air_bags": "Air bags", "suspension": "Suspension", "collision_avoidance": "Forward collision avoidance", "visibility": "Visibility, wipers or exterior lighting"}, "The component field of the NHTSA complaint. Complaints filed under more than one component are left out.", ["nhtsa-complaints-recalls"], decision="Route a product complaint")
def _():
    M = [("engine", r"^ENGINE"), ("electrical", r"^ELECTRICAL"), ("power_train", r"^POWER TRAIN"), ("fuel", r"^FUEL"), ("steering", r"^STEERING"), ("brakes", r"^SERVICE BRAKES"), ("air_bags", r"^AIR BAG"), ("suspension", r"^SUSPENSION"), ("collision_avoidance", r"^FORWARD COLL"), ("visibility", r"^VISIBILITY|^EXTERIOR LIGHT")]
    for x in rows("select ODINO,min(COMPDESC) c,min(CDESCR) t,min(MAKETXT) mk,min(MODELTXT) md,min(YEARTXT) y from {nhtsa} group by 1 having count(distinct COMPDESC)=1"):
        k = [a for a, p in M if re.search(p, x["c"])]
        if len(k) == 1 and "," not in x["c"]: yield Cand("odi:%s" % x["ODINO"], "%s %s %s\n%s" % (x["y"], x["mk"], x["md"], clean(x["t"], 1100)), k[0], None, str(x["ODINO"]), "https://www.nhtsa.gov/recalls", {"component": x["c"]})

RC = {"electrical": "ELECTRICAL SYSTEM", "tires": "TIRES", "fuel": "FUEL SYSTEM, GASOLINE", "lighting": "EXTERIOR LIGHTING", "air_bags": "AIR BAGS", "structure": "STRUCTURE", "steering": "STEERING", "brakes": "SERVICE BRAKES, HYDRAULIC", "suspension": "SUSPENSION", "seat_belts": "SEAT BELTS", "power_train": "POWER TRAIN", "engine": "ENGINE AND ENGINE COOLING"}
@family("vehicle_recall_component", "esg-climate", "choice", "publisher_field", "classify", "Which component group is this vehicle recall filed under?", {k: v.capitalize() for k, v in RC.items()}, "The component name on the NHTSA recall campaign.", ["nhtsa-complaints-recalls"], decision="Match a defect to a supplier")
def _():
    inv = {v: k for k, v in RC.items()}
    for x in rows("select CAMPNO,min(split_part(COMPNAME,':',1)) c,min(DESC_DEFECT) t from {nhtsarec} where length(DESC_DEFECT)>60 group by 1 having count(distinct split_part(COMPNAME,':',1))=1"):
        if x["c"] in inv: yield Cand("nhtsarec:%s" % x["CAMPNO"], clean(x["t"], 900), inv[x["c"]], None, x["CAMPNO"], "https://www.nhtsa.gov/recalls?nhtsaId=" + x["CAMPNO"], {})

@family("emissions_allowances_surrendered", "esg-climate", "noul", "arithmetic", "read", "Did the installation surrender enough allowances to cover its verified emissions for the year?", {"yes": "Allowances surrendered are at least equal to verified emissions.", "no": "Allowances surrendered are below verified emissions."}, "Comparison of two figures in the EU emissions trading log. All shortfalls are as published.", ["eu-ets-eutl"], numeric=True, balance=1.0, decision="Check a compliance obligation")
def _():
    for x in rows("select * from {ets} where verified_emissions>100 and allocation is not null"):
        ok = x["surr_all"] >= x["verified_emissions"]
        if x["surr_all"] == x["verified_emissions"] and rng("ets", x["registry_code"], x["installation_identifier"], x["period_year"]).random() > .06: continue
        yield Cand("ets:%s%s" % (x["registry_code"], x["installation_identifier"]), "%s (%s), %s\nFree allocation: %s\nVerified emissions, tonnes: %s\nAllowances surrendered: %s" % (x["installation_name"], x["registry_code"], x["period_year"], num(x["allocation"]), num(x["verified_emissions"]), num(x["surr_all"])), "yes" if ok else "no", None, "%s%s-%s" % (x["registry_code"], x["installation_identifier"], x["period_year"]), "https://union-registry-data.ec.europa.eu/", {})
