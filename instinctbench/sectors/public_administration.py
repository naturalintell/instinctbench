"""Government and public services: requests from the public, access to records, rulemaking, public buying, benefits and official statistics."""
import calendar, json, re, urllib.parse
from collections import Counter, defaultdict
from ..core import *
from ..families.util import rows, YN
from ..private import AFTER, NOT, lists, named
from ..sources import sector, source

sector("public-administration", "Government & public services", ["92"], "Requests from the public, access to records, rulemaking, public buying, benefits and official statistics.", {
    "public-requests": "Requests, petitions & questions to government",
    "records-access": "Access to government records",
    "federal-rulemaking": "Planning & review of federal rules",
    "public-buying": "Public buying",
    "benefits-casework": "Benefits casework",
    "statistical-coding": "Official statistics & coding",
})

# ------------------------------------------------------------------ sources
OGL = ("Open Government Licence v3.0", "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/")
USG = "US government work"
def soda(get, host, id, limit=50000, pages=99, **q):
    """All rows of a Socrata query, page by page, in a fixed order."""
    for p in range(pages):
        x = get.json("https://%s/resource/%s.json?%s" % (host, id, urllib.parse.urlencode({"$limit": limit, "$offset": p * limit, **{"$" + k: v for k, v in q.items()}})), timeout=300)
        yield from x
        if len(x) < limit: return

def petition(x, body):
    """The public fields of a petition. The name of the person who started it is not kept."""
    a = x["attributes"]; r = a.get("rejection") or {}; g = a.get("government_response") or {}
    return {"id": "%s-%s" % (body, x["id"]), "url": (x.get("links") or {}).get("self", "").replace(".json", ""), "action": a.get("action"), "background": a.get("background"), "details": a.get("additional_details"), "state": a.get("state"), "signatures": a.get("signature_count"), "created": a.get("created_at"),
            "opened": a.get("opened_at"), "closed": a.get("closed_at"), "rejected": a.get("rejected_at"), "code": r.get("code"), "responded": g.get("responded_on") or a.get("government_response_at"), "departments": ";".join(d["name"] for d in a.get("departments") or [])}
def pages(get, url, body, step):
    d = get.json(url); last = int((re.search(r"page=(\d+)", d["links"]["last"] or "") or [0, 1])[1])
    for p in range(1, last + 1, step):
        for x in (d if p == 1 else get.json("%s&page=%d" % (url, p)))["data"]: yield petition(x, body)
@source("uk-parliament-petitions", "public-administration", "UK Parliament, Petitions Committee and Government Digital Service", OGL[0], "https://petition.parliament.uk/help", "https://petition.parliament.uk/", "Every petition of the present parliament and a fixed share of the pages of the earlier ones.")
def _(get):
    U = "https://petition.parliament.uk/"
    for s in ("rejected", "closed", "open"): yield from pages(get, U + "petitions.json?state=" + s, "uk", 1)
    for n, s, step in ((4, "rejected", 5), (4, "published", 2), (1, "rejected", 6), (1, "published", 3), (3, "rejected", 5), (3, "published", 3)): yield from pages(get, U + "archived/petitions.json?parliament=%d&state=%s" % (n, s), "uk-archive%d" % n, step)

WQ = "https://questions-statements-api.parliament.uk/api/writtenquestions/questions"
OPL = ("Open Parliament Licence v3.0", "https://www.parliament.uk/site-information/copyright-parliament/open-parliament-licence/")
@source("uk-parliament-written-questions", "public-administration", "UK Parliament", OPL[0], OPL[1], "https://questions-statements.parliament.uk/written-questions", "A fixed share of the questions of each half month since February 2023, when the present departments were formed. The list gives at most 255 characters of a question, so longer ones are left out.")
def _(get):
    for y in range(2023, 2027):
        for m in range(1, 13):
            if (y, m) < (2023, 3): continue
            for a, b in ((1, 15), (16, 28)):
                for skip in ((0,) if (y, m) < (2026, 7) else (0, 500, 1000)):
                    for x in get.json("%s?take=500&skip=%d&tabledWhenFrom=%d-%02d-%02d&tabledWhenTo=%d-%02d-%02d" % (WQ, skip, y, m, a, y, m, b))["results"]:
                        v = x["value"]
                        if len(v["questionText"]) < 250: yield {k: v[k] for k in ("id", "uin", "house", "dateTabled", "dateAnswered", "questionText", "heading", "answeringBodyId", "answeringBodyName", "isWithdrawn")}
@source("canada-access-to-information-summaries", "public-administration", "Treasury Board of Canada Secretariat", "Open Government Licence - Canada", "https://open.canada.ca/en/open-government-licence-canada", "https://open.canada.ca/data/en/dataset/0797e893-751e-4695-8229-a5066e4fe43c")
def _(get):
    p = get.file("https://open.canada.ca/data/dataset/0797e893-751e-4695-8229-a5066e4fe43c/resource/19383ca2-b01a-487d-88f7-e1ffbc7d39c2/download/ati-all.csv", "ati.csv")
    return "select year, month, request_number, summary_en, disposition, pages, owner_org, owner_org_title from read_csv('%s', all_varchar=true, header=true, delim=',', quote='\"', escape='\"', max_line_size=10000000) where length(summary_en)>30" % p

def text(e, k): return (e.findtext(k) or "").strip()
def bare(s): return clean(re.sub(r"(?s)<[^>]+>", " ", re.sub(r"(?i)</p>|<br ?/?>", "\n", s or "")))
REG = "https://www.reginfo.gov/public/do/XMLViewFileAction?f="
@source("us-unified-agenda", "public-administration", "US General Services Administration, Regulatory Information Service Center", USG, "https://www.usa.gov/government-copyright", "https://www.reginfo.gov/public/do/eAgendaXmlReport", "Names and contact details of officials are not kept.")
def _(get):
    import os, xml.etree.ElementTree as E
    for a in ["%d%02d" % (y, m) if y != 2012 else "2012" for y in range(2009, 2026) for m in (4, 10) if (y, m) not in ((2012, 10), (2018, 4))]:
        p = get.file(REG + "REGINFO_RIN_DATA_%s.xml" % a, a + ".xml")
        for _, e in E.iterparse(p):
            if e.tag != "RIN_INFO": continue
            yield {"rin": text(e, "RIN"), "agenda": a, "agency": text(e, "AGENCY/NAME"), "parent": text(e, "PARENT_AGENCY/NAME"), "title": text(e, "RULE_TITLE"), "abstract": bare(text(e, "ABSTRACT"))[:2600], "priority": text(e, "PRIORITY_CATEGORY"), "status": text(e, "RIN_STATUS"), "stage": text(e, "RULE_STAGE"),
                   "rfa": text(e, "RFA_REQUIRED"), "small": [x.text for x in e.iter("SMALL_ENTITY")], "levels": [x.text for x in e.iter("GOVT_LEVEL")], "cfr": [x.text for x in e.iter("CFR")][:40], "timetable": [[text(t, "TTBL_ACTION"), text(t, "TTBL_DATE"), text(t, "FR_CITATION")] for t in e.iter("TIMETABLE")]}
            e.clear()
        os.remove(p)
@source("us-sam-contract-opportunities", "public-administration", "US General Services Administration, SAM.gov", USG, "https://sam.gov/about/terms-of-use", "https://sam.gov/data-services/Contract%20Opportunities/datagov?privacy=Public", "Contact names, addresses, phone numbers and emails are not kept.")
def _(get):
    import csv; csv.field_size_limit(10 ** 9)
    p = get.file("https://sam.gov/api/prod/fileextractservices/v1/api/download/Contract%20Opportunities/datagov/ContractOpportunitiesFullCSV.csv?privacy=Public", "sam.csv")
    for x in csv.DictReader(open(p, encoding="cp1252", errors="replace", newline="")):
        d = bare(x.get("Description"))
        if len(d) > 60: yield {"id": x["NoticeId"], "title": x["Title"], "department": x["Department/Ind.Agency"], "office": x["Sub-Tier"], "posted": x["PostedDate"][:10], "type": x["Type"], "set_aside_code": x["SetASideCode"], "set_aside": x["SetASide"], "naics": x["NaicsCode"], "psc": x["ClassificationCode"], "description": d[:5000]}

@source("nyc-city-record", "public-administration", "New York City Department of Citywide Administrative Services", "Public domain", "https://data.cityofnewyork.us/City-Government/City-Record-Online/dg92-zbpx", "https://data.cityofnewyork.us/City-Government/City-Record-Online/dg92-zbpx", "Contact names, phone numbers and emails are not kept.")
def _(get):
    for x in soda(get, "data.cityofnewyork.us", "dg92-zbpx", select="request_id,start_date,agency_name,type_of_notice_description,category_description,short_title,selection_method_description,section_name,special_case_reason_description,additional_description_1", where="section_name in('Procurement','Contract Award Hearings') and length(additional_description_1)>80", order="request_id"):
        yield {**x, "additional_description_1": bare(x["additional_description_1"])[:4000]}
@source("baton-rouge-311", "public-administration", "City of Baton Rouge and Parish of East Baton Rouge", "Public domain", "https://data.brla.gov/Government/311-Citizen-Requests-for-Service/7ixm-mnvx", "https://data.brla.gov/Government/311-Citizen-Requests-for-Service/7ixm-mnvx", "Street addresses are not kept.")
def _(get): yield from soda(get, "data.brla.gov", "7ixm-mnvx", pages=6, select="id,createdate,closeddate,parenttype,typename,comments,department,division,statusdesc", where="createdate>'2019-01-01' and length(comments)>40 and not (typename like '%25MISSED GARBAGE%25')".replace("%25", "%"), order="id desc")

SNAPQ = "https://snapqcdata.net/sites/default/files/%s_csv.zip"
@source("usda-snap-quality-control", "public-administration", "US Department of Agriculture, Food and Nutrition Service", USG + ", public-use file", "https://snapqcdata.net/", "https://snapqcdata.net/datafiles", "Race, sex, age, citizenship and state are not kept.")
def _(get):
    import os, zipfile
    q = []; cols = "HHLDNO YRMONTH STATUS AMTERR RAWBEN CERTHHSZ FSUSIZE ACTNTYPE CERTMTH LASTCERT EXPEDSER CAT_ELIG ALLADJ CASE FSGRINC FSNETINC FSEARN FSUNEARN FSERNDED FSSTDDED FSDEPDED FSMEDDED FSCSDED FSSLTDED HOMEDED SHELCAP RENT UTIL SHELDED FSBEN BENMAX MINIMUM_BEN TPOV FSWAGES FSSLFEMP FSSOCSEC FSSSI FSUNEMP FSTANF FSCSUPRT FSCONT REP_SYS TIMELINESS ELEMENT1 NATURE1 AGENCY1 AMOUNT1 E_FINDG1 REGIONCD STRATUM".split()
    import duckdb
    for y, f in ((2022, "2024-05/qcfy2022"), (2023, "2025-03/qcfy2023"), (2024, "2026-08/qcfy2024")):
        z = zipfile.ZipFile(get.file(SNAPQ % f, "%d.zip" % y)); n = [m for m in z.namelist() if m.lower().endswith(".csv")][0]; p = z.extract(n, get.dir)
        r = "read_csv('%s', all_varchar=true, header=true, delim=',')" % p; have = {c[0].upper(): c[0] for c in duckdb.connect().execute("describe select * from " + r).fetchall()}
        q.append("select %d as fy, %s from %s" % (y, ", ".join('"%s" as %s' % (have[c], c) if c in have else "null as %s" % c for c in cols), r))
    return " union all ".join(q)

def sheet(path, want):
    """Rows of one worksheet of an .xlsx file as lists of strings, one per column (openpyxl is not a dependency)."""
    import zipfile
    z = zipfile.ZipFile(path); tx = lambda x: html.unescape("".join(re.findall(r"<t(?: [^>]*)?>([^<]*)</t>", x)))
    ss = [tx(x) for x in re.findall(r"(?s)<si>(.*?)</si>", z.read("xl/sharedStrings.xml").decode())]
    for n in sorted(m for m in z.namelist() if m.startswith("xl/worksheets/sheet")):
        R = []
        for r in re.findall(r"(?s)<row[^>]*[^/]>(.*?)</row>", z.read(n).decode()):
            c = {}
            for col, a, v in re.findall(r"(?s)<c r=\"([A-Z]+)\d+\"((?: [^>]*[^/>])?)>(.*?)</c>", r):
                v = re.search(r"(?s)<v>(.*?)</v>", v); c[col] = "" if not v else ss[int(v[1])] if 't="s"' in a else html.unescape(v[1])
            R.append([c.get(x, "") for x in "ABCDEFGH"[:max(["ABCDEFGH".find(x) + 1 for x in c] or [0])]])
        if any(want in " ".join(r) for r in R[:12]): yield R
CIO = "https://www2.census.gov/programs-surveys/demo/guidance/industry-occupation/"
@source("census-industry-occupation-write-ins", "public-administration", "US Census Bureau", USG, "https://www.usa.gov/government-copyright", CIO, "The Bureau's public-use samples of survey write-ins with the codes its staff gave them. The Bureau removed records that could identify a person.")
def _(get):
    p = get.file(CIO + "pub-io-write-ins-acs2019.xlsx"); codes = {}
    for R in sheet(p, "PUMS"):
        for kind in ("Occupation", "Industry"):
            if any("PUMS %s Code List" % kind in " ".join(r) for r in R[:3]):
                for r in R:
                    f = [x for x in r if x.strip()]; n = [x for x in f if re.fullmatch(r"\d{4}", x.strip())]; t = max(f, key=lambda x: len(re.sub(r"[^a-z]", "", x)), default="")
                    if len(f) > 1 and n: codes[(kind, n[0])] = t
    for (k, c), t in codes.items(): yield {"kind": "code " + k, "occ": c, "job": t}
    for y in (2009, 2019, 2024):
        for R in sheet(get.file(CIO + "pub-io-write-ins-acs%d.xlsx" % y), "Obs"):
            for r in R:
                if not r or not r[0].isdigit(): continue
                r = (r + [""] * 6)[:6]; r = r if y != 2009 else [r[0], r[1], r[2], "", r[3], r[4]]
                yield {"kind": str(y), "obs": r[0], "occ": r[1].zfill(4), "job": r[2], "duties": r[3], "ind": r[4].zfill(4), "employer": r[5]}

# ------------------------------------------------------------------ helpers
FIRST = "Aaron Adam Ahmed Alain Alan Albert Alex Alexander Alfred Alice Alison Allan Allen Amanda Amy Andre Andrea Andrew Andy Angela Anita Ann Anna Anne Annie Anthony Antonio Arthur Barbara Barry Ben Benjamin Benoit Bernard Beverly Bill Billy Bob Bonnie Brad Brandon Brenda Brent Brian Bruce Bruno Bryan Carl Carol Carole Caroline Carolyn Catherine Chantal Charles Charlie Cheryl Chris Christian Christina Christine Christopher Cindy Claire Claude Colin Craig Cynthia Dan Daniel Danielle Darren Dave David Debbie Deborah Debra Delbert Denis Dennis Derek Diana Diane Dominic Don Donald Donna Dorothy Doug Douglas Duncan Ed Edward Elizabeth Elliott Emily Emma Eric Ernest Eugene Evan Evelyn Frances Francis Francois Frank Fred Gabriel Gary Genevieve George Gerald Gilles Glen Glenn Gloria Gordon Graham Greg Gregory Guillaume Guy Harold Harry Heather Heidi Helen Henry Hillary Howard Hubert Ian Irene Isabelle Jack Jacob Jacques James Jamie Jane Janet Janice Jason Jay Jean Jeff Jeffrey Jennifer Jeremy Jerry Jessica Jim Jin Joan Joanne Joe Joel John Jonathan Jordan Jorge Josee Joseph Joshua Joyce Judith Judy Julia Julian Julie Justin Karen Katherine Kathleen Kathryn Kathy Keith Kelly Ken Kenneth Kevin Kim Kimberly Kirsten Kyle Larry Laura Laurie Lawrence Leonard Leslie Linda Lisa Lloyd Lori Louis Louise Luc Lynn Lynne Malcolm Marc Marcel Marco Margaret Maria Marie Marilyn Mario Mark Martha Martin Martine Mary Mathieu Matt Matthew Maureen Maurice Maxence Megan Melissa Michael Michel Michelle Mike Mohamed Mohammed Monique Murray Nancy Natalie Nathalie Nathan Neil Nicholas Nick Nicolas Nicole Nigel Norman Omar Pablo Pamela Parvinder Patrice Patricia Patrick Patty Paul Peter Phil Philip Philippe Phillip Pierre Rachel Raj Ralph Randy Ray Raymond Rebecca Richard Rick Rob Robert Robin Roger Ron Ronald Rose Ross Roy Russell Ruth Ryan Sabrina Sam Samantha Samuel Sandra Sandy Sarah Scott Sean Shannon Sharon Shawn Sheila Shirley Simon Sony Sophie Stanley Stephane Stephanie Stephen Steve Steven Stuart Sue Susan Suzanne Sylvain Sylvie Tanya Ted Teresa Terry Theresa Thomas Tim Timothy Todd Tom Tommy Tony Tracey Tracy Trevor Tyler Valerie Vic Vicky Victor Victoria Vince Vincent Vladimir Walter Wayne Wendy William Yves Yvonne"
NAMED = re.compile(r"\b(?:Mr|Mrs|Ms|Dr|Mme|Miss|Sir|Cpl|Sgt|Cst|Const)\.? [A-Z][A-Za-z'’-]+(?: [A-Z][A-Za-z'’-]{2,})?|\b(?:%s) (?:[A-Z]\.? )?[A-Z][A-Za-z'’-]{2,}" % FIRST.replace(" ", "|"))
PARTNO = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")     # part numbers that look like a social security number
CONTACT = re.compile(r"(?i)\S+@\S+|[\w.+-]+ ?@ ?[a-z][\w-]*(?:\.[a-z][\w-]*)+"
    r"|(?:\+?\b1[ .-]{0,3})?(?:\(\d{3}\)[ .-]{0,3}|(?:\b|(?<=[a-z]))(?!252\.2\d\d[ .–-]{1,3}7\d{3})\d{3}[ .–-]{1,3})\d{3}[ .–-]{1,3}\d{4}(?!\d|(?-i:[A-Z](?![a-z])))(?: ?(?:x|ext\.?) ?\d+)?"     # 252.2xx-7xxx is a clause of the defence buying rules (DFARS), not a phone number
    r"|\+[1-9]\d{0,2}[ ()-]{0,3}\d{1,5}(?:[ ()-]{1,3}\d{2,8}){1,4}\b|\+[1-9]\d{9,13}\b|\b(?:DSN|phone|tel(?:ephone)?|fax)\b\.?(?: ?(?:number|no\.?|#))?[ :#-]{0,3}\(?\d{3}\)?[ .-]?\d{3,4}(?:[ .-]?\d{4})?(?!\d)")
UKPHONE = re.compile(r"\b0\d{3} ?\d{3} ?\d{4}\b|\b0\d{4} ?\d{6}\b|\b0\d{2} \d{4} ?\d{4}\b")
MEET = re.compile(r"(?i)https?://\S*(?:zoom|teams\.|webex|gotomeeting|tel\.meet|meet\.google|meetup)\S*"
    r"|\b(?:meeting|webinar|conference|access|event|participant|guest|attendee|security|host(?! ?id))[ -]?(?:id|code|number|pin|passcode|password|key)\b(?: ?\([a-z ]+\))?(?: is| ?#)?[ :#]*(?=[^\s,;)]*\d)[^\s,;)]*[^\s,;).](?: ?\d[\d-]*\b)*#?"
    r"|\bmeeting ?#[ :]*\d[\d -]*\d|\b(?:passcode|password) ?:+ ?(?!\[)[^\s,;)]*[^\s,;).](?: \d[\d ]*#)?|\bpasscode(?: is)?[ :]{1,3}(?=[^\s,;)]*\d)[^\s,;)]*[^\s,;).]|\bconference \d{3} ?\d{3} ?\d{2,4}#|\bPIN: ?\d[\d ]{4,}#|,{1,4}\*?\d{4,}#[\d#,*]*")
def uncontact(t):
    """The same text without mail addresses, phone numbers, and the links and codes of online meetings."""
    return re.sub(r"\[meeting code\](?:[ ,;/]*\[meeting code\])+", "[meeting code]", CONTACT.sub("[contact]", MEET.sub("[meeting code]", t)))
TITLED = re.compile(r"\b[A-Z][a-z]+ [A-Z][a-z'’-]+,? \((?:Regional|Director|Deputy|Assistant|Associate|Senior|Manager|Chief|Vice|President|Executive)")
PERSON_AFTER = re.compile(r"(?<![-\w])((?:[Cc]ontact|CONTACT|[Aa]ttn|ATTN|[Aa]ttention|[Ee]-?mail|call):? )"
    r"(?!(?:The|Our|Your|This|Contract\w*|Officer|Department|Office|New|City|NYC|Public|Person|Customer|Us|All|Any|For|In|At|By|Us|See|Subject|Agency|Joint|Defense|Task|Vendor|When|Order|Opportunity)\b)"
    r"(?!(?:[A-Z][\w'’-]* ){0,2}(?:Services?|Desk|Help|Helpdesk|Unit|Center|Centre|Procurement|Purchasing|Information|Logistics|Review|Management|Hotline|Openings?|Address|Number|Phone|Name|Company|Technology|Broker|Meeting|Conference|Hearing|Access|Attachment|Teams?|Maintenance|Repair|Construction|Emergency)\b)"
    r"[A-Z][a-z][A-Za-z'’-]*(?: [A-Z]\.?)?(?: [A-Z][a-z][A-Za-z'’-]*){1,2}")
def veil(t):
    """Take out the name of the person a notice says to write to or call."""
    near = re.compile(r"(?i)contact|attn|attention|officer|specialist|administrator|representative|poc\b|manager|e-?mail|questions|submit|call\b")
    t = NAMED.sub(lambda m: "[name]" if near.search(t[max(0, m.start() - 70):m.end() + 60]) else m[0], t)
    return PERSON_AFTER.sub(r"\1[name]", t)
HARM = re.compile(r"(?i)\brap(?:e|ed|ist)|sexual|p(?:a)?edophil|child abuse|abuse of child|grooming|molest|incest|suicid")
WORD = re.compile(r"[A-Za-zÀ-ÿ][A-Za-zÀ-ÿ'’-]*")
def ordinary(texts, n=3, caps=False):
    """Words that n or more texts of a source write in lower case (with caps: use at all). A capitalised word outside this set is likely a name. Addresses of e-mail do not count, because they hold names in lower case."""
    return frozenset(w for w, k in Counter(w for t in texts for w in {x.lower() for x in WORD.findall(re.sub(r"\S*@\S*", " ", t)) if caps or x[0].islower()}).items() if k >= n)
def couples(t):
    """[(start, start of the second word, end, first word, second word)] of capitalised neighbours, a middle initial allowed."""
    L = [(m.start(), m.end(), m[0]) for m in WORD.finditer(t)]; out = []
    for i, (a, b, x) in enumerate(L[:-1]):
        j = i + 1
        if len(L[j][2]) == 1 and L[j][2].isupper() and j + 1 < len(L) and re.fullmatch(r"\.? ", t[L[j][1]:L[j + 1][0]]): j += 1
        a2, b2, y = L[j]
        if t[b:L[i + 1][0]] == " " and len(x) > 1 and len(y) > 2 and x[0].isupper() and y[0].isupper(): out.append((a, a2, b2, x, y))
    return out
def unusual(t, plain):
    """Likely names that the list of US surnames misses: a first name before a word that the source never uses as an ordinary word."""
    first, _, words = lists()
    return [c for c in couples(t) if len(c[3]) > 2 and c[3].lower() in first and c[3].lower() not in words and c[4].lower() not in plain and c[4].lower() not in AFTER and c[4].lower() not in {"afb", "afs", "geo", "bacon", "llc", "inc", "vamc", "ang", "arb"} and "%s %s" % (c[3].lower(), c[4].lower()) not in NOT]
SITE = re.compile(r"(?i)(?: +(?-i:[A-Z])[\w.'’&-]*){0,2} +(?-i:(?=[A-Z(]))(?:VA\b|VAMC|Veterans|Medical|Health|Hospital|Cent(?:er|re)|Federal|Building|Courthouse|U\.?S\.? (?:Court|Post)|AFB|AFS|Air |Base|Joint|Locks?\b|Dam\b|Dike|Reservoir|Lake|Space|National|State |Library|Memorial|Laborator|Airport|Freeway|Highway|Ranger|Forest|Park\b|Army (?!Contract)|Naval|Barracks|Hall\b|Residence|Technical|Institute|Job Corps|County|Class\b|School|Campus|Range\b|Island|Port\b|Bridge|Presidential|Conference|Power|Recreation|\(?(?:WMSL|WPC|WLB|WLM|WLI|WLIC|WAGB|WMEC|WTGB|WYTL|T-A|DDG|CVN|LPD|LHD|LCS|SSN|AS|ESB)\b)")
SHIP = re.compile(r"(?i)(?:\b(?:USCGC|CGC|USNS|USS|RV|R/V|M/V|MV|NOAAS|NOAA ship|cutter|ship|fort|ft\.?|camp|lake|mount|mt\.?|san|santa|st\.?|saint|port|prince|new|DISTRIBUTION|DEPOT)) ?$")
PLACES = re.compile(r"(?i)(?:(?-i:JACK [A-Z]+)|rocky mount\w*|sabine pass|lewis (?:main|north)|davis bacon|martin luther king|do[ñn]a ana \w+|point judith|troy lock|mount morris|miles (?:north|south|east|west)|warner robins|loma linda|booz allen|san francisco|cheyenne mountain|florida \w+|savannah \w+|austin \w+|alexandria \w+|virginia \w+|georgia \w+|carolina \w+|montana \w+|dakota \w+|jackson \w+|lincoln \w+|madison \w+|houston \w+|dallas \w+|denver \w+|tyler \w+|cleveland \w+)$")
TOLD = re.compile(r"(?i)(?:contact|specialist|officer|\bPOC|attn|attention|e-?mail(?:ed)?(?: to)?|(?:respond|submitted|sent|addressed|directed|forwarded) to|\b(?:mr|ms|mrs|dr)|\[name\]|\[contact\])[^A-Za-z\[]{0,4}(?:(?:and|or|is|to|at|with)[ -]+)?$")
THEN = re.compile(r"(?i)[ ,(–-]{0,3}(?:contract(?:ing)? (?:specialist|officer)|(?:(?:at|by|via) )?(?:e-?mail(?: address)?(?: at)?:? ?)?\[contact\])")
def place(t, a, e):
    """Whether a name is of a ship, a base, a hospital or a place, and not of someone to write to."""
    if re.match(r"[A-Za-z]{3,}\. ", t[a:e]): return True     # "in Georgia. See": two sentences
    if TOLD.search(t[max(0, a - 40):a]) or THEN.match(t[e:e + 60]): return False
    return bool(PLACES.search(t[a:e]) or SHIP.search(t[max(0, a - 14):a]) or SITE.match(t[e:e + 70]))
MAN = r"[A-Z][a-zà-ÿ][\w'’-]*(?: [A-Z]\.?)?(?: \([A-Z]\w+\))?(?: [A-Z][\w'’-]*[a-z][\w'’-]*){1,2}"
ROLE = re.compile(r"\b(?:(?i:contract(?:ing)? (?:specialist|officer)s?|\bcc(?:'?d| d)? to)|Contract(?:ing|s)? (?:Specialist|Officer|Administrator)s?(?: \([\w/]+\))?|Purchasing Agent|Buyer|P\.?O\.?C\.?s?|Points? of Contact|Contacts?|Attn|Attention|Specialist|Officer|Manager|Analyst|Engineer|Name(?:/Title)?|[Ss]ubmitted (?:by|to)|[Cc]ontacting|[Ee]-?mailing|[Ss]ent to|[Rr]equests? from|[Aa]ddressed to|[Dd]irected to|[Rr]espond to|c/o|SSgt|SrA|TSgt|MSgt|SMSgt|Capt|Maj|Lt|LT|Sgt|SGT|SSG|A1C|Mr|Ms|Mrs|Dr)\b\.?(?: (?:is|are|will be))?[ ,:–-]{1,3}(" + MAN + ")")
NEXT = re.compile(r"\b((?:" + MAN + r"|[A-Z]{3,}(?: [A-Z]\.?)? [A-Z][A-Z'’-]{2,}))(?=[ ,;:()–-]{0,5}(?:(?i:(?:at|via|by|on|or)\b:? ?)?(?i:(?:e-?mail|phone|tel(?:ephone)?)(?: address)?,?(?: at)?:? ?)?\[contact\]|(?i:(?:lead )?contract(?:ing)? ?(?:specialist|officer|administrator)|procurement (?:specialist|analyst|agent)|purchasing agent)))")
CUE = r"(?=[ ,;(–-]{1,4}(?:(?i:(?:at|via|by|on)\b:? ?)?(?i:(?:e-?mail|phone)(?: address)?(?: at)?:? ?)?\[contact\]|who can\b|(?i:contract(?:ing)? (?:specialist|officer))))"
HALF = re.compile(r"\[name\]Â ?[A-Z][\w'’-]+|\[name\] [A-Z]\.? [A-Z][\w'’-]{2,}(?: (?:II|III|Jr|Sr)\b\.?)?|\[name\] ([A-Z][a-z][\w'’-]+)" + CUE + r"|\b([A-Z][\w'’-]{2,})[.,(]? {1,2}(?=\[(?:name|contact)\])")
KEEP = frozenset("san santa loma fort captain president sen corp hague louis ashland associate deputy english contractspecialist contractingofficer buyersemail".split())
GEO = frozenset("monday tuesday wednesday thursday friday saturday sunday january february march april may june july august september october november december virginia georgia carolina dakota montana florida arizona nevada alberta england france paris china africa asia israel jordan kenya india ireland malta brazil germany hong regina geneva asa lincoln denver tracy madison austin houston dallas jackson zachary queen king".split())
REACH = re.compile(r"((?:(?<![\w'’.-])[A-Z][a-z][\w'’-]*(?: [A-Z]\b\.?)?[ Â]+|\[name\][ Â]*|[(\"“][A-Z][a-z]+[)\"”] )*(?:(?:de|del|van|von|la) )?)(?<![\w'’.-])((?:[A-Z][a-z]|de[A-Z])[\w'’-]*[a-z])(?=[ ,;:()|–-]{1,4}(?:(?i:at|via|by|with any questions at|by e-?mail at|via e-?mail at|e-?mail(?: address)?)\b:? ?)*\[contact\]|\. (?:She|He|They) can be|,? who can\b)")
JOINED = re.compile(r"\b([A-Z][a-z]+) [A-Z]\.[A-Z][a-z]+\b")
def reached(t, plain):
    """The same text with [name] for a rare capitalised word right before a contact or 'she can be reached', with the names in front of it."""
    first, last, words = lists()
    def f(m):
        w = m[2].lower()
        if w in plain or w in KEEP or w in GEO or w in AFTER or (w in words and w not in first): return m[0]
        k = m[1]
        while k and not k.startswith("[name]"):       # words in front that are no part of the name stay
            x = WORD.search(k).group(0).lower() if WORD.search(k) else ""
            if x in first or x not in plain and x not in GEO and x not in KEEP: break
            c = re.match(r"\S+[ Â]*", k); k = k[c.end():] if c else ""
        return m[1][:len(m[1]) - len(k)] + "[name]"
    t = JOINED.sub(lambda m: "[name]" if m[1].lower() in first else m[0], t)
    t = re.sub(r"\b([A-Z][a-z]+) ([A-Z][a-z'’-]+)(?= and \[name\])", lambda m: "[name]" if (m[1].lower() in first or m[1] in ("Ed", "Al", "Jo")) and m[2].lower() in last and m[2].lower() not in AFTER else m[0], t)
    return re.sub(r"\[name\](?:[ ,]*\[name\])+", "[name]", REACH.sub(f, t))
def whole(t, plain):
    """The same text with the other half of a name that is masked in part ('[name] Smith at [contact]') masked too."""
    first, last, _ = lists()
    def f(m):
        if not (m[1] or m[2]): return "[name]"
        w = (m[1] or m[2]).lower(); return "[name]" + (" " if m[2] else "") if w not in plain and w not in KEEP and (m[1] or w in first or w in last) else m[0]
    for _ in range(2): t = re.sub(r"\[name\](?:[ ,]*\[name\])+", "[name]", HALF.sub(f, t))
    return reached(t, plain)
TURN = re.compile(r"\b([A-Z][\w'’-]{2,}), ([A-Z][\w'’-]{2,})((?: [A-Z]\b\.?(?!\w))?)(?![\w'’])")
def turned(t, plain):
    """[(start, end, whether an initial follows)] of names written with the surname first: 'Smith, Mary J.'."""
    first, last, words = lists()
    return [(m.start(), m.end(), bool(m[3])) for m in TURN.finditer(t) for a, b in [(m[1].lower(), m[2].lower())] if b in first and b not in words and b not in GEO and (m[3] or a not in GEO) and (a in last or a not in plain)]
RANK = re.compile(r"\b(SSgt|TSgt|MSgt|SMSgt|CMSgt|SrA|A1C|Amn|Capt|CPT|LTJG|ENS|LCDR|CDR|CWO\d?|CW\d|SFC|SSG|SGT|Sgt|MSG|Maj|MAJ|LTC|Lt\.? Col|Lt|BMC|MKC|Mr\.?|Mrs\.?|Ms\.?|(?:MR|MS|MRS)\.(?= [A-Z]{2})) ([A-Z][\w'’-]{2,})(?:(?: [A-Z]\b\.?)?(?:, ?| )([A-Z][\w'’-]{2,})(?: [A-Z]\b\.?)?)?")
WORKS = re.compile(r"\b((?:[A-Z][a-z]+ [A-Z]\. )?[A-Z][a-z][\w'’-]+ [A-Z][a-z][\w'’-]+)(?=, ?(?:SEA \d+ )?(?:Contract|Food Service|COR\b|Manager|Director|Administrator|Chief|Supervisor|Engineer|Officer|Deputy|Buyer|Purchasing|Procurement|Project|Program|Branch|Division))")
ITEMS = re.compile(r"\bIM NAME: ?([A-Z][\w'’-]+,? [A-Z][\w'’-]+(?: [A-Z]\b\.?)?)")     # the manager of a spare part
HYPHEN = re.compile(r"\b([A-Z][a-z]+)-[A-Z][a-z]+ ([A-Z][a-z'’-]+)\b")
def others(t, plain):
    """[(start, end)] of names of people in a notice that are not a plain first name and surname: 'Smith, Mary at [contact]', 'SSgt Smith', 'Ms. Smith'."""
    first, last, words = lists(); S = []
    for a, e, initial in turned(t, plain):
        if initial or re.search(r"(?i)(?:name|specialist|officer|poc|contact|buyer|\bto|\]|ssg|sgt|sfc|maj|cpt|ltc)[^A-Za-z]{1,3}$", t[max(0, a - 24):a]) or re.match(r"[ |,;:(–-]{0,4}(?:(?:at|via|by) )?\[contact\]", t[e:e + 24]): S.append((a, e))
    for m in RANK.finditer(t):
        x, y = m[2].lower(), (m[3] or "").lower()
        if (m[1][:2] not in ("Mr", "Ms", "MR", "MS") or m[1] in ("MSgt", "MSG")) and (x in plain or not (x in last or m[2][1].islower())) or y in AFTER and y not in first: continue
        S.append((m.start(2), m.end() if m[3] and y not in GEO and (y not in plain or y in first and y not in words) else m.end(2)))
    S += [(m.start(1), m.end(1)) for m in WORKS.finditer(t) if all(w.lower() not in plain and w.lower() not in GEO for w in m[1].split()[-2:])] + [(m.start(1), m.end(1)) for m in ITEMS.finditer(t)]
    return S + [(m.start(), m.end()) for m in HYPHEN.finditer(t) if m[1].lower() in first and m[1].lower() not in words and m[2].lower() in last and m[2].lower() not in plain and m[2].lower() not in AFTER]
def unname(t, plain, every=True):
    """The same text with [name] for each likely name of a person (or only of those to write to); ships, bases, hospitals and places keep theirs."""
    S = [(m.start(1), m.end(1)) for r in (ROLE, NEXT) for m in r.finditer(t) if any(w.lower() not in plain for w in WORD.findall(m[1])[:2])]
    S += others(t, plain)
    if every: S += [(a, e) for a, _, e in named(t)] + [(c[0], c[2]) for c in unusual(t, plain)]
    L = []
    for a, e in sorted({x for x in S if "[" not in t[x[0]:x[1]] and not place(t, *x)}):     # overlapping finds become one
        if L and a < L[-1][1]: L[-1][1] = max(e, L[-1][1])
        else: L.append([a, e])
    for a, e in reversed(L): t = t[:a] + "[name]" + t[e:]
    first, _, words = lists(); t = re.sub(r"\b([A-Z][a-z]{2,})(?= \[contact\])", lambda m: "[name]" if m[1].lower() in first and m[1].lower() not in words else m[0], re.sub(r"(?<=\[contact\])@[\w.-]*\w", "", t))     # a first name whose surname went with the address
    return whole(re.sub(r"\[name\](?:[ ,]*\[name\])+", "[name]", re.sub(r"\[name\](?:(?:-[A-Z]\w+)|(?: (?:Jr|Sr|II|III)\b\.?))+", "[name]", t)), plain)
def tidy(s): return clean(re.sub(r"\x1a(?=s\b|t\b|re\b)", "'", s or "").replace("\x1a", " ").replace("\u00ad", "").replace("\ufffd", "'"))
def month(s):
    """'Jul 1, 2019', 'July 1,2019' or '07/01/2019' -> (2019, 7, 1)."""
    m = re.match(r"([A-Z][a-z]+)\.? (\d{1,2}),? ?(\d{4})$", s.strip())
    if m:
        k = [i for i, x in enumerate(MON) if x[:3] == m[1][:3]]; return (int(m[3]), k[0] + 1, int(m[2])) if k else None
    m = re.match(r"(\d{1,2})/(\d{1,2})/(\d{4})$", s.strip()); return (int(m[3]), int(m[1]), int(m[2])) if m and 1 <= int(m[1]) <= 12 else None
def day(d): return "%d %s %d" % (d[2], MON[d[1] - 1], d[0])

# ------------------------------------------------------------------ requests, petitions and questions
R311 = {"DAMAGED GARBAGE CART": "Damaged garbage cart", "MISSED WOODY WASTE SERVICE": "Missed collection of woody waste (limbs, branches, yard waste)", "MISSED HANDPILE SERVICE": "Missed collection of a hand pile (loose bulky items and bags at the kerb)", "MISSING GARBAGE CART": "Missing garbage cart", "MISSED RECYCLING SERVICE": "Missed recycling collection",
        "MISSED WHITE GOODS SERVICE/TIRES": "Missed collection of appliances or tyres", "NEW RESIDENT REQUEST FOR GARBAGE CART": "New resident needs a garbage cart", "NEW RESIDENT RECYCLING CART REQUEST": "New resident needs a recycling cart", "REQUEST PICK-UP OF UNWANTED GARBAGE CART": "Take away an unwanted garbage cart", "DAMAGED RECYCLING CART": "Damaged recycling cart",
        "GARBAGE TRUCK LEAKS/SPILLS/ISSUES": "Garbage truck leak, spill or other trouble with the truck or its crew", "STREET LIGHT OUTAGE OR DAMAGE": "Street light out or damaged", "TALL GRASS": "Tall grass on private property", "POTHOLE": "Pothole", "REQUEST DEBRIS REMOVAL - PUBLIC PROPERTY": "Remove debris from public property",
        "JUNK, TRASH, OR DEBRIS ON PRIVATE PROPERTY": "Junk, trash or debris on private property", "REQUEST A BARRICADE": "Put up a barricade", "ROADSIDE DRAINAGE ISSUE": "Roadside drainage problem", "REQUEST REMOVAL/TRIMMING OF TREE": "Remove or trim a tree", "REQUEST FOR MOWING": "Mow public land", "CAVE-IN/SINK HOLE (SEWER OR DRAINAGE RELATED)": "Cave-in or sink hole",
        "JUNK, INOPERABLE, OR ABANDONED VEHICLE": "Junk or abandoned vehicle", "MAJOR SIGNAL ISSUE": "Major traffic signal fault", "REQUEST REMOVAL OF DEBRIS IN A DITCH/WATERWAY": "Remove debris from a ditch or waterway", "PROPERTY NEEDS TO BE CONDEMNED OR TORN DOWN": "Building should be condemned or torn down", "ROAD BUCKLE/BLOWOUT/FAULT": "Road buckle or blowout", "DAMAGED TRAFFIC SIGN": "Damaged traffic sign",
        "PIPE REPAIRS NEEDED": "Drainage pipe needs repair", "BUILDING CODE VIOLATIONS": "Building code violation", "SIDEWALK ISSUE": "Sidewalk problem", "REQUEST STREET SWEEPING": "Sweep a street", "DAMAGED STREET NAME SIGN": "Damaged street name sign", "CATCH BASIN REPAIRS NEEDED": "Catch basin needs repair", "CATCH BASIN CLEANING NEEDED": "Catch basin needs cleaning",
        "REQUEST TRAFFIC SIGN": "Put up a new traffic sign", "ZONING CODE VIOLATION": "Zoning violation", "LARGE DEAD ANIMAL FOR PICK-UP": "Large dead animal to pick up", "REQUEST TRAFFIC CALMING STUDY": "Study traffic calming", "INSIDE RESIDENTIAL BACKUP": "Sewage backing up inside a home", "MANHOLE ISSUE": "Manhole problem"}
STREET = r"(?:ST|STREET|DR|DRIVE|AVE?|AVENUE|RD|ROAD|LN|LANE|CT|COURT|BLVD|HWY|HIGHWAY|PL|PKWY|WAY|CIR|TER|TRL|LOOP)"
def request(t):
    """A caller's words without house numbers, contacts, names or ticket numbers."""
    t = tidy(uncontact(t)); t = re.sub(r"(?i)[ .,]*(?:gave|given?) (?:the |her |him )?(?:caller )?(?:id|ref|service|ticket)?[^.]{0,20}(?:#|number)\.?", "", t)
    t = re.sub(r"(?i)\b(?:mr|mrs|ms)\.? [a-z]+(?: [a-z]+)?(?= )", "[name]", t); t = re.sub(r"(?i)\b(name(?: is)?|contact|call)[: ]+(?!the\b|me\b|is\b|be\b|to\b|and\b|back\b|for\b|on\b|if\b)[a-z]+ [a-z]+", r"\1 [name]", t)
    t = re.sub(r"(?i)\b[a-z]+ [a-z]+(?= (?:went (?:out|on)|was dispatched|responded|arrived)\b)", "[name]", t)
    return re.sub(r"\b\d{3,}(?:-\d+)?\b", "[number]", re.sub(r"(?i)\b\d{1,6} (?=(?:[NSEW]\.? )?[a-z'.]+(?: [a-z'.]+){0,2} %s\b)" % STREET, "[number] ", t))
SIGNED = re.compile(r"(?i)\b(?:called in by|call(?:ed)? from|reported by|spoke (?:to|with)|owner(?: of (?:the |this )?(?:property|home|house|lot))?(?: is|,|:)|owned by|resident|occupant|renter|tenant|homeowner|home owner|landlord|name (?:is|on [a-z ]{3,20} is)|per|thanks?(?: you)?|ask for|signed|sincerely|regards|(?:daughter|son|wife|husband|mother|father|neighbou?r|brother|sister|cousin|friend)(?: of)?|speak with|see|b/u|detective|det|ofc|officer|deputy|inspector|supervisor|foreman|mr|mrs|ms|miss|dr)[ ,:.!(-]{1,4}([a-z'’-]{3,})(?: ([a-z'’-]{3,}))?")
CREW = re.compile(r"(?i)\bper [a-z]\. ?[a-z]{3,}|\b(?:det|detective|ofc|officer|deputy|cpl|sgt|lt)\.? (?:[a-z]\.? )?[a-z]{3,}\b,? (?:brpd|impound|report|badge)|\b[a-z]\. ?[a-z'-]{3,} (?:and [^.]{0,30})?(?:went|w/o|closed|advised|responded|inspected|completed)\b")
END = re.compile(r"(?:^|[.!?,;:-] *|\n)([A-Za-z'’-]{3,})(?: [A-Za-z]\.?)?(?: [A-Za-z'’-]{3,})?[ .!]*$")
def caller(t, plain):
    """Whether a call may name a private person: a name of the list, a phone number, or a name where people sign or are pointed out."""
    first, _, words = lists()
    t = re.sub(r" *\n *", "\n", re.sub(r"[ \t]+", " ", t)); e = END.search(t) or END.search(t.split("\n")[0])
    return bool("[name]" in t or "[contact]" in t or "XXX-XX" in t or CREW.search(t) or (e and e[1].lower() in first and e[1].lower() not in words | {"june", "april", "august", "zachary"}) or named(t.upper()) or unusual(t.upper(), plain) or turned(t.upper(), plain)
        or any((m[1].lower() in first and m[1].lower() not in words) or (m[2] and m[1].lower() not in plain and m[2].lower() not in plain) for m in SIGNED.finditer(t)))
@family("citizen_request_type", "public-requests", "choice", "publisher_field", "classify", "Which kind of request should this call to the city be logged as?", R311,
        "The request type under which the 311 service of Baton Rouge logged the call. The type is withheld and house numbers are removed. Calls that seem to name a person or give a contact are left out. Types that overlap with another one (such as the status of a same-day collection) are left out.",
        ["baton-rouge-311"], decision="Log a call to the city under the right request type, which decides the crew that gets it")
def _():
    Q = "from {baton-rouge-311} where typename in(%s) order by all" % ",".join("'%s'" % k for k in R311); plain = ordinary((x["comments"] or "" for x in rows("select comments " + Q)), 200, True)
    for x in rows("select * " + Q):
        t = request(x["comments"])
        if len(t) < 40 or HARM.search(t) or re.search(r"[A-Z]: [A-Z]+ [A-Z]+ \[number\]", t) or caller(t, plain): continue
        yield Cand(str(x["id"]), t, x["typename"], None, x["id"], "https://data.brla.gov/resource/7ixm-mnvx.json?id=%s" % x["id"], {"type": x["typename"], "parent_type": x["parenttype"], "department": x["department"]}, date=str(x["createdate"])[:10])

KIN = r"\b(?:son|daughter|brother|sister|husband|wife|mother|father|mum|mam|dad|nan|child|baby|partner|friend|nephew|niece|cousin|family of|parents of|justice for|murder\w*|kill\w*|died|dies|death|dead|inquest|jail\w*|prison\w*|imprison\w*|detain\w*|detention|sentenc\w*|convict\w*|prosecut\w*|trial of|concerns of|permitted to|arrest\w*|extradit\w*|deport\w*|missing|remains|abducted|kidnap\w*|hostage|tortur\w*|victim|stabb\w*|misconduct|release of|case of|case involving|case against|matter of|execut\w*|removal of|removed by|visa|asylum|refus\w*|her name|his name|my name|named after|in memory|memory of|actions of|petition for|petition by|initiated by|started by|personal exp\w*|teenager|activist|journalist|photo ?journalist|soldier|veteran|student|nurse|teacher|pupil|schoolboy|schoolgirl|year[- ]old|aged \d+|law|expulsion of|expelled|(?:his|her|their) family|legal representation|hunger strike)\b"
def fate(t, plain):
    """Whether a text tells of what happened to a named private person: a victim, a prisoner, a family."""
    S = [(a, e) for a, _, e in named(t)] + [(c[0], c[2]) for c in unusual(t, plain)] + [(m.start(), m.end()) for m in re.finditer(r"\[name\]", t)] + [(c[0], c[2]) for c in couples(t) if c[3].lower() not in plain and c[4].lower() not in plain]
    return any(re.search("(?i)" + KIN, t[max(0, a - 90):a] + " # " + t[e:e + 70]) for a, e in S)
def petitions():
    """Petitions as (row, text) with [name] for people; those with a name left over, or about what happened to a private person, are left out."""
    R = list(rows(PETQ + " order by all")); raw = lambda x: clean("%s\n%s\n%s" % (x["action"], x["background"] or "", x["details"] or "")); plain = ordinary(map(raw, R))
    for x in R:
        t = NAMED.sub("[name]", raw(x))
        if len(t) < 80 or HARM.search(t) or CONTACT.search(t) or UKPHONE.search(t) or named(t) or unusual(t, plain) or fate(t, plain) or any(w.lower() not in plain for w in re.findall(r"\[name\] (?:[A-Z]\.? )?([A-Z][a-zà-ÿ'’-]{2,})", t)): continue
        yield x, t
PETQ = "select * replace (opened at time zone 'UTC' as opened, closed at time zone 'UTC' as closed, rejected at time zone 'UTC' as rejected) from {uk-parliament-petitions}"
PET = {"opened": "Accept it: it asks the UK Government or Parliament for a clear action", "no-action": "Reject it: it is not clear what the UK Government or Parliament is asked to do", "irrelevant": "Reject it: it asks for something the UK Government or Parliament is not responsible for", "local": "Reject it: it is about a local matter, for a council or another local body", "honours": "Reject it: it is about honours, appointments, resignations or confidence in a person"}
@family("petition_accepted", "public-requests", "choice", "publisher_field", "classify", "This petition was sent to the UK Parliament's petitions site. What should the staff who check petitions do with it?", PET,
        "The petition's state and the rejection code on the petitions site of the UK Parliament. Petitions rejected as duplicates, as already happening or for their wording are left out, because the text alone does not show that. Only petitions of the Parliament elected in July 2024, because the code for local matters is new and older local petitions were filed as outside the Government's responsibility. Names of persons are removed, and petitions about what happened to a private person are left out.",
        ["uk-parliament-petitions"], decision="Check a petition against the rules before it is published", natural={"opened": .685, "no-action": .136, "irrelevant": .115, "local": .05, "honours": .014})
def _():
    for x, t in petitions():
        if not re.match("uk-[0-9]+$", x["id"]) or (x["state"] == "rejected" and x["code"] not in ("no-action", "irrelevant", "local", "honours")): continue
        l = x["code"] if x["state"] == "rejected" else "opened"
        yield Cand(x["id"], t, l, None, x["id"], x["url"], {"state": x["state"], "rejection_code": x["code"]}, date=str(x["rejected"] or x["opened"] or "")[:10])

SIGN = {"1": "Fewer than 100 signatures", "2": "100 to 999", "3": "1,000 to 9,999", "4": "10,000 or more, so the Government has to respond"}
@family("petition_support", "public-requests", "score", "later_record", "forecast", "How many people signed this petition to the UK Parliament before it closed?", SIGN,
        "The number of signatures on the UK Parliament's petitions site after the petition closed. The petition is shown as it opened.", ["uk-parliament-petitions"], decision="Plan which petitions will need a Government response")
def _():
    for x, t in petitions():
        if x["state"] in ("rejected", "open") or not x["closed"] or not x["opened"]: continue
        n = x["signatures"]
        yield Cand(x["id"], "Opened: %s\nCloses: %s\n\n%s" % (str(x["opened"])[:10], str(x["closed"])[:10], t), "1" if n < 100 else "2" if n < 1000 else "3" if n < 10000 else "4", None, x["id"], x["url"], {"signatures": n, "closed": str(x["closed"])[:10]}, date=str(x["closed"])[:10])

DEP = {"17": "Health and Social Care", "60": "Education", "208": "Foreign, Commonwealth and Development Office", "11": "Defence", "1": "Home Office", "53": "Cabinet Office", "13": "Environment, Food and Rural Affairs", "7": "Housing, Communities and Local Government", "27": "Transport", "29": "Work and Pensions", "14": "Treasury", "215": "Energy Security and Net Zero", "54": "Justice", "214": "Business and Trade", "217": "Culture, Media and Sport", "216": "Science, Innovation and Technology", "31": "Women and Equalities", "21": "Northern Ireland Office", "9": "Church Commissioners (the Church of England's property and cathedrals)", "88": "Attorney General's Office"}
OWN = {"17": "health and social care", "60": "for education", "208": "foreign, commonwealth|foreign office|FCDO", "11": "ministry of defence|\\bMOD\\b", "1": "home office|home department|home secretary", "53": "cabinet office", "13": "environment, food|defra", "7": "levelling up|MHCLG|housing, communities", "27": "for transport", "29": "work and pensions|\\bDWP\\b", "14": "treasury|HMRC|exchequer", "215": "net zero|DESNZ", "54": "ministry of justice|for justice", "214": "business and trade", "217": "culture, media", "216": "innovation and technology|DSIT", "31": "women and equalities|equalities", "21": "northern ireland office", "9": "church commissioners", "88": "attorney general|solicitor general"}
@family("question_department", "public-requests", "choice", "publisher_field", "classify", "Which department has to answer this written question from a member of the UK Parliament?", DEP,
        "The answering department in the UK Parliament's record of written questions. The words that name the minister are removed, and questions that name the department elsewhere are left out. Up to June 2026, when three departments were merged.",
        ["uk-parliament-written-questions"], decision="Route a parliamentary question to the department that has to answer it")
def _():
    R = list(rows("select * from {uk-parliament-written-questions} where left(dateTabled::varchar,7)<'2026-07' and not coalesce(isWithdrawn,false) order by all")); plain = ordinary(x["questionText"] or "" for x in R)
    for x in R:
        b = str(x["answeringBodyId"]); b = "7" if b == "211" else b
        if b not in DEP: continue
        t = clean(x["questionText"]).replace("\n", " "); t = re.sub(r"(?i)^to ask (?:the )?(?:his majesty's government|(?:secretary of state|minister|chancellor|attorney|solicitor|member|parliamentary|president|prime|hon)\b.*?(?=, (?:what|whether|when|if|how|with|pursuant|which|who|why|for|where|on|to|further|in|by|has|and what|under|following)\b)),? *", "", t)
        if len(t) < 50 or re.match("(?i)to ask", t) or re.search("(?i)" + OWN[b], t) or HARM.search(t) or fate("%s: %s" % (x["heading"] or "", t), plain): continue
        yield Cand(str(x["id"]), t[0].upper() + t[1:], b, None, x["uin"], "https://questions-statements.parliament.uk/written-questions/detail/%s/%s" % (str(x["dateTabled"])[:10], x["uin"]), {"answering_body": x["answeringBodyName"], "heading": x["heading"]}, date=str(x["dateTabled"])[:10])

# ------------------------------------------------------------------ access to records
ORG = {"hc-sc": ("Health Canada", "health canada|\\bHC\\b"), "dfatd-maecd": ("Global Affairs Canada", "global affairs|\\bGAC\\b|DFATD|DFAIT|foreign affairs"), "dnd-mdn": ("National Defence", "national defen|\\bDND\\b|\\bCAF\\b|armed forces"), "lac-bac": ("Library and Archives Canada", "library and archives|\\bLAC\\b"), "ic": ("Innovation, Science and Economic Development Canada", "innovation, science|\\bISED|industry canada"), "cic": ("Immigration, Refugees and Citizenship Canada", "immigration, refugees|\\bIRCC|\\bCIC\\b|citizenship and immigration"),
       "tc": ("Transport Canada", "transport canada|\\bTC\\b"), "pco-bcp": ("Privy Council Office", "privy council|\\bPCO\\b"), "rcmp-grc": ("Royal Canadian Mounted Police", "\\bRCMP|mounted police"), "pwgsc-tpsgc": ("Public Services and Procurement Canada", "public services and procurement|\\bPSPC|PWGSC|public works"), "nrcan-rncan": ("Natural Resources Canada", "natural resources canada|NRCan"), "fin": ("Department of Finance", "finance canada|department of finance|\\bFIN\\b"),
       "cra-arc": ("Canada Revenue Agency", "revenue agency|\\bCRA\\b"), "dfo-mpo": ("Fisheries and Oceans Canada", "fisheries and oceans|\\bDFO\\b"), "cbsa-asfc": ("Canada Border Services Agency", "border services|\\bCBSA"), "pch": ("Canadian Heritage", "canadian heritage|\\bPCH\\b"), "ps-sp": ("Public Safety Canada", "public safety"), "jus": ("Department of Justice", "department of justice|justice canada|\\bDOJ\\b"), "tbs-sct": ("Treasury Board Secretariat", "treasury board|\\bTBS?\\b"),
       "ec": ("Environment and Climate Change Canada", "environment canada|environment and climate|\\bECCC|\\bEC\\b"), "csc-scc": ("Correctional Service of Canada", "correctional service|\\bCSC\\b"), "esdc-edsc": ("Employment and Social Development Canada", "employment and social|\\bESDC|HRSDC"), "cfia-acia": ("Canadian Food Inspection Agency", "food inspection|\\bCFIA"), "infc": ("Housing, Infrastructure and Communities Canada", "infrastructure canada|\\bINFC|\\bHICC"), "csis-scrs": ("Canadian Security Intelligence Service", "security intelligence|\\bCSIS"),
       "phac-aspc": ("Public Health Agency of Canada", "public health agency|\\bPHAC"), "pc": ("Parks Canada", "parks canada"), "cnsc-ccsn": ("Canadian Nuclear Safety Commission", "nuclear safety commission|\\bCNSC"), "aandc-aadnc": ("Crown-Indigenous Relations and Northern Affairs Canada", "crown-indigenous|CIRNAC|\\bINAC|AANDC"), "isc-sac": ("Indigenous Services Canada", "indigenous services|\\bISC\\b"), "ssc-spc": ("Shared Services Canada", "shared services|\\bSSC\\b"), "aafc-aac": ("Agriculture and Agri-Food Canada", "agri-food|\\bAAFC"),
       "vac-acc": ("Veterans Affairs Canada", "veterans affairs|\\bVAC\\b"), "ncc-ccn": ("National Capital Commission", "national capital commission|\\bNCC\\b"), "irb-cisr": ("Immigration and Refugee Board of Canada", "refugee board|\\bIRB"), "elections": ("Elections Canada", "elections canada"), "cmhc-schl": ("Canada Mortgage and Housing Corporation", "mortgage and housing|\\bCMHC"), "cer-rec": ("Canada Energy Regulator", "energy regulator|\\bCER\\b|\\bNEB\\b|national energy board")}
ATIQ = "select * from {canada-access-to-information-summaries} where length(summary_en) between 60 and 1500 order by all"
MAIL = re.compile(r"(?i)\b(?:e-?mails?|headers|messages|correspondence|communications?|texts?|calendars?|schedules?|agendas?|records|documents|files?|notes|letters|reports|work|visits?|name|individual|employee|officer|manager|director|minister|senator|mr|mrs|ms|dr)\b[^.;\n]{0,30}?\b(?:of|from|to|by|for|with|and|between|named|respecting|regarding|concerning|about|is)[ :]+(?:the )?([a-zà-ÿ'’-]{2,})(?: [a-z]\.?)? ([a-zà-ÿ'’-]{3,})")
LIFE = re.compile(r"(?i)\b(?:date of birth|born|deceased|died|death of|estates? of|personnel (?:file|record)|service (?:file|record)s? (?:of|for)|case files|my (?:own |personal )?(?:file|application|case|record)|(?:his|her) (?:file|application|case|employment|funeral)|DOB|personal information re|late (?:mr|mrs)|genealog|internment|prisoner of war)\b")
WHERE = re.compile(r"\b[A-Z]\d[A-Z] ?\d[A-Z]\d\b|(?i:names? withheld|redacted|municipal address|legally (?:described|known) as|\bPT LT\b)|\b\d{1,6} (?:[A-Z][\w'’.-]+ ){1,3}(?:Street|St|Avenue|Ave|Road|Rd|Drive|Dr|Court|Crt|Crescent|Cres|Lane|Boulevard|Blvd|Way|Place|STREET|AVENUE|ROAD|DRIVE)\b")
OFFICER = re.compile(r"\b(?:(?:Sub[ -]?)?Lieutenant|Lieut|Captain|Capt|Corporal|Sergeant|Constable|Inspector|Superintendent|[BML]Gen|LCol|Col|Colonel|Major|Maj|Commander|Cdr|MCpl|M?WO|Pte|Private|General)\b\.? ([A-Z][a-z'’-]{2,})")
CASE = re.compile(r"(?:\b([A-Z][a-z][\w'’-]*),? (?:and|et al\.?|&) )?\b([A-Z][a-z][\w'’-]*) (?:v|vs|c)\.? (?=Canada\b|Attorney|Minister|National|The Queen|R\b|HMQ|MCI|MNR)")     # 'Smith v. Canada'
def requests():
    """Access requests as (row, text) without those that may name a person, private or not: a name of the list, two rare capitalised words together, or a name after 'emails of' and the like."""
    first, last, words = lists(); R = [(x, clean(x["summary_en"])) for x in rows(ATIQ)]; plain = ordinary(t for _, t in R)
    two = lambda t: {(c[3], c[4]) for c in couples(t) if (c[3].lower() not in plain or c[3].lower() in first) and c[4].lower() not in plain and (c[3].lower() in first or not c[4].isupper())}; seen = Counter(k for _, t in R for k in two(t))
    for x, t in R:
        if "{" in t or re.search(r"\b(?:DR|MR|MRS|MS|PROF|Dr|Mr|Mrs|Ms|Prof)\b\.? [A-Z]", t) or NAMED.search(t) or TITLED.search(t) or CONTACT.search(t) or HARM.search(t) or LIFE.search(t) or WHERE.search(t) or named(t) or unusual(t, plain) or turned(t, plain) or any(m[1].lower() in last and m[1].lower() not in plain for m in OFFICER.finditer(t)) or any(w and w.lower() not in plain and w.lower() not in GEO and w != "Canada" for m in CASE.finditer(t) for w in m.groups()) or re.search(r"\bv\.? Canada \((?:Minister of )?(?:Citizenship|Immigration)", t) or any(seen[k] < (25 if k[0].lower() in first else 8) for k in two(t)): continue
        if any((a in first and a not in words and (b in last or b not in plain)) or (a in first and b in last and m[1][0].isupper() and m[2][0].isupper()) or (a not in plain and b not in plain and m[1][0].isupper() and seen[(m[1], m[2])] < 60) for m in MAIL.finditer(t) for a, b in [(m[1].lower(), m[2].lower())]): continue
        yield x, t
ANY = re.compile(r"(?i)\b(?:your|the|this) (?:department|agency|institution|organi[sz]ation|ministry)\b|\b(?:docket|file) (?:no|number|#|\d)|\b(?:completions?|staffing|hiring|job|candidates?|selection process|bonus(?:es)?|salar(?:y|ies)|performance pay|workforce adjustment|return to (?:the )?office|harassment|department-wide|office supplies|toner|hospitality|travel expenses?|call-?ups?|credit cards?)\b|\b(?:AS|CR|PM|EC|IS|CS|EX)[- ]?0?\d\b|(?:list|titles?|copies|copy) of (?:all )?(?:the )?(?:titles?|briefing notes?|memorand\w+|ATIP?|access to information)")
@family("access_request_institution", "records-access", "choice", "publisher_field", "classify", "Which institution of the Government of Canada received and answered this access-to-information request?", {k: v[0] for k, v in ORG.items()},
        "The institution that completed the request, from the Government of Canada's list of completed access-to-information requests. Left out are requests that name the institution or its initials, that say 'your department', that any institution could get (staffing, pay, travel, lists of briefing notes), or that say little beyond a file number, and requests that may name a person or give a street address. A subject can touch more than one institution; the answer is the one that had the request.",
        ["canada-access-to-information-summaries"], decision="Send a request for records to the institution that holds them")
def _():
    for x, t in requests():
        k = x["owner_org"]
        if k not in ORG or len(re.sub(r"\S*\d\S*", "", t)) < 90 or re.search("(?i)" + ORG[k][1], t) or ANY.search(t): continue
        yield Cand(k + x["request_number"], t, k, None, x["request_number"], "https://open.canada.ca/en/search/ati?search_text=%s" % urllib.parse.quote(x["request_number"]), {"institution": x["owner_org_title"], "request": x["request_number"]}, date="%s-%02d" % (x["year"], int(x["month"])))
DISP = {"DA": "All of the records were disclosed", "DP": "Part of the records was disclosed", "NE": "No records exist", "none": "Nothing was disclosed: every record was exempted or excluded"}
@family("access_request_outcome", "records-access", "choice", "later_record", "forecast", "How did this access-to-information request to a Canadian institution end?", DISP,
        "The disposition the institution recorded when it completed the request. The number of pages released is withheld. Requests that may name a person or give a street address are left out. 'All exempted' and 'all excluded' are one answer.",
        ["canada-access-to-information-summaries"], decision="Tell a requester what to expect, and plan the review of a request")
def _():
    for x, t in requests():
        yield Cand(x["owner_org"] + x["request_number"], "Institution: %s\nRequest: %s" % (x["owner_org_title"].split("|")[0].strip(), t), {"EX": "none", "EC": "none"}.get(x["disposition"], x["disposition"]), None, x["request_number"], "https://open.canada.ca/en/search/ati?search_text=%s" % urllib.parse.quote(x["request_number"]), {"disposition": x["disposition"], "pages": x["pages"]}, date="%s-%02d" % (x["year"], int(x["month"])))

# ------------------------------------------------------------------ federal rules
AGENDA = "https://www.reginfo.gov/public/do/eAgendaViewRule?pubId=%s&RIN=%s"
def when(a): return a[:4] + "-" + (a[4:] or "12")
def asked(t):
    """Whether a rule names a person who petitioned or sued: 'a petition submitted by ...'."""
    return any(re.search(r"(?i)petition|\brequest|submitted by|on behalf of|\bv\.|filed|complain|application|exemption|Ph\. ?D|M\.S\.", t[max(0, a - 160):a] + " # " + t[e:e + 60]) and not re.search(r"(?i)^[^.;]{0,90}\b(?:act|program|airport|manual|system|site|forest|park|scholarship|disaster)\b", t[a:a + 130]) for a, _, e in named(t))
def rules():
    """Every rule of the agenda with its entries, oldest first."""
    R = defaultdict(list)
    for x in rows("select rin, agenda, agency, parent, title, abstract, priority, stage, rfa, small, cfr, timetable from {us-unified-agenda} order by rin, case when length(agenda)=4 then agenda||'07' else agenda end"): R[x["rin"]].append({**x, "timetable": [(re.sub(r"(?i)\bper .*", "", a or "").strip() if re.match("(?i)inactive", a or "") else a, d, e) for a, d, e in x["timetable"] or []]})
    return [(k, v) for k, v in R.items() if not any(asked(x["abstract"] or "") for x in v)]
def about(x, who=True): return ("Agency: %s\n" % (x["agency"] if not x["parent"] or x["parent"] == x["agency"] else "%s, %s" % (x["parent"], x["agency"])) if who else "") + "Title: %s\nWhat the agency says about it: %s" % (clean(x["title"]), clean(x["abstract"], 1800))
PRI = {"1": "Routine, informational or administrative", "2": "Substantive, but not significant", "3": "Significant, but not economically significant", "4": "Economically significant: an effect on the economy above the threshold for a full economic analysis"}
PRIO = {"Info./Admin./Other": "1", "Routine and Frequent": "1", "Substantive, Nonsignificant": "2", "Other Significant": "3", "Economically Significant": "4", "Section 3(f)(1) Significant": "4"}
@family("rule_significance", "federal-rulemaking", "score", "publisher_field", "classify", "How significant is this planned federal rule under the executive order on regulatory review?", PRI,
        "The priority the agency gave the rule in the US Unified Agenda, in the newest entry. 'Info./Admin./Other' and 'Routine and Frequent' are one answer, and so are 'Economically Significant' and its 2023 to 2025 name 'Section 3(f)(1) Significant'. Entries whose text says how significant the rule is are left out.",
        ["us-unified-agenda"], decision="Decide which draft rules go to the White House for review and need an economic analysis")
def _():
    for rin, xs in rules():
        x = xs[-1]
        if x["priority"] not in PRIO or len(x["abstract"]) < 120 or re.search(r"(?i)significant (?:regulatory|rule|under)|economically significant|12866|major rule|routine and frequent|100 million|200 million", x["abstract"] + x["title"]): continue
        yield Cand(rin, about(x), PRIO[x["priority"]], None, rin, AGENDA % (x["agenda"], rin), {"priority": x["priority"], "agenda": x["agenda"]}, date=when(x["agenda"]))

CFR = {"2": "Grants and Agreements", "5": "Administrative Personnel", "6": "Domestic Security", "7": "Agriculture", "8": "Aliens and Nationality", "9": "Animals and Animal Products", "10": "Energy", "12": "Banks and Banking", "13": "Business Credit and Assistance", "14": "Aeronautics and Space", "15": "Commerce and Foreign Trade", "16": "Commercial Practices", "17": "Commodity and Securities Exchanges", "18": "Conservation of Power and Water Resources", "19": "Customs Duties", "20": "Employees' Benefits", "21": "Food and Drugs", "22": "Foreign Relations", "23": "Highways", "24": "Housing and Urban Development", "25": "Indians", "26": "Internal Revenue", "27": "Alcohol, Tobacco Products and Firearms", "28": "Judicial Administration", "29": "Labor", "30": "Mineral Resources", "31": "Money and Finance: Treasury", "32": "National Defense", "33": "Navigation and Navigable Waters", "34": "Education", "36": "Parks, Forests, and Public Property", "37": "Patents, Trademarks, and Copyrights", "38": "Pensions, Bonuses, and Veterans' Relief", "40": "Protection of Environment", "41": "Public Contracts and Property Management", "42": "Public Health", "43": "Public Lands: Interior", "44": "Emergency Management and Assistance", "45": "Public Welfare", "46": "Shipping", "47": "Telecommunication", "48": "Federal Acquisition Regulations System", "49": "Transportation", "50": "Wildlife and Fisheries"}
@family("rule_code_title", "federal-rulemaking", "choice", "publisher_field", "classify", "Which title of the Code of Federal Regulations would this rule change?", CFR,
        "The Code of Federal Regulations citation the agency entered in the US Unified Agenda. Rules that touch more than one title are left out; the agency is withheld and citations are cut from the text.",
        ["us-unified-agenda"], decision="Place a new rule in the right title of the code")
def _():
    for rin, xs in rules():
        x = xs[-1]; T = {(re.match(r"\s*(\d+) CFR", c or "") or ["", ""])[1] for c in x["cfr"]}
        if len(T) != 1 or (k := T.pop()) not in CFR or len(x["abstract"]) < 120: continue
        t = re.sub(r"\b\d+ ?(?:CFR|C\. ?F\. ?R\b\.?)(?: ?(?:chapter|parts?|sections?|subparts?|§+)?s? ?[\dIVX][\w.()-]*(?:,? (?:and |through |to )?\d[\w.()-]*)*)?|(?i:title) \d+(?=[^.;]{0,60}(?:Code of Fed|CFR|C\.F\.R))|(?:CFR|C\.F\.R\.|Regulations),? \(?(?i:title) \d+", "[citation]", about(x, False))
        yield Cand(rin, t, k, None, rin, AGENDA % (x["agenda"], rin), {"cfr": x["cfr"][:6], "agency": x["agency"]}, date=when(x["agenda"]))

FINAL = re.compile(r"(?i)final|direct|temporary rule|r&o|report and order"); GONE = re.compile(r"(?i)withdraw|terminat|discontinu|deleted at agency")
def plan(x, n=8): return "\n".join("- %s: %s" % (a, "planned for " + MON[int(d[:2]) - 1] + d[5:] if re.match(r"(?:0[1-9]|1[0-2])/00/\d{4}$", d) else d) for a, d, _ in x["timetable"][-n:])
def months(d): return int(d[6:]) * 12 + int(d[:2]) if re.match(r"\d\d/\d\d/\d{4}$", d) else 0
def issued(d): return bool(months(d)) and d[3:5] != "00"
def edition(x): return int(x["agenda"][:4]) * 12 + int(x["agenda"][4:] or 7)
def step(a):
    """'F' for the issue of a final rule, 'P' for a proposal, 'A' for an advance notice; names differ from edition to edition."""
    if re.search(r"(?i)effective|comment|withdr|correct|hearing|extend|reopen|review|package|date", a): return ""
    return "A" if re.search(r"(?i)\bANPRM", a) else "P" if re.search(r"(?i)NPRM|proposed rule", a) else "F" if FINAL.search(a) else ""
def closes(xs):
    """How the last entry of a rule ends: 'final', 'withdrawn' or nothing sure. A final rule counts only when it came after the first entry."""
    x = xs[-1]
    if x["stage"] != "Completed Actions" or not x["timetable"]: return ""
    T = [(a, d) for a, d, _ in x["timetable"]]; gone = [a for a, d in T if GONE.search(a)]
    return ("withdrawn" if GONE.search(T[-1][0]) else "") if gone else "final" if any(step(a) == "F" and issued(d) and months(d) >= edition(xs[0]) for a, d in T) else ""
@family("rule_dropped", "federal-rulemaking", "noul", "later_record", "forecast", "Did the agency later drop this rule instead of issuing it?", {"yes": "Yes, it was withdrawn or ended without a final rule", "no": "No, a final rule was issued"},
        "The action that closed the rule in a later edition of the US Unified Agenda. The rule is shown as the agency first announced it, before any final rule. Rules still open, or closed in another way, are left out.",
        ["us-unified-agenda"], decision="Judge which announced rules are likely to happen before preparing for them")
def _():
    for rin, xs in rules():
        x = xs[0]; k = closes(xs)
        if not k or len(xs) < 2 or x["stage"] not in ("Prerule Stage", "Proposed Rule Stage", "Final Rule Stage") or len(x["abstract"]) < 80 or GONE.search(x["title"] + x["abstract"] + plan(x)): continue
        yield Cand(rin, "First announced in the agenda of: %s\nStage: %s\n%s\nPriority: %s\nTimetable:\n%s" % (when(x["agenda"]), x["stage"], about(x), x["priority"], plan(x)), "yes" if k == "withdrawn" else "no", None, rin, AGENDA % (xs[-1]["agenda"], rin), {"closed_in_agenda": xs[-1]["agenda"], "last_actions": xs[-1]["timetable"][-3:]}, date=when(xs[-1]["agenda"]))
LATE = {"1": "On time: no later than three months after the planned month", "2": "Four to twelve months late", "3": "More than a year late, or never"}
@family("rule_on_schedule", "federal-rulemaking", "score", "later_record", "forecast", "How well did the agency keep to the date it planned for the next step of this rule?", LATE,
        "The date of the same step in later editions of the US Unified Agenda, against the month planned in the edition shown. A step counts as more than a year late or never taken when an edition over a year after the planned month still gives no date for it, or when the rule was withdrawn. Where the record does not settle it, the rule is left out. One edition per rule, chosen by a hash.",
        ["us-unified-agenda"], decision="Plan around the date an agency gives for a rule")
def _():
    for rin, xs in rules():
        E = []
        for i, x in enumerate(xs):
            nx = [(a, d) for a, d, _ in x["timetable"] if re.match(r"(?:0[1-9]|1[0-2])/00/\d{4}$", d)]
            if not nx or not re.fullmatch(r"(?i)A?NPRM|proposed rule|(?:interim |direct )?final (?:rule|action)|second nprm|supplemental nprm", nx[0][0]) or len(x["abstract"]) < 60: continue
            a, d = nx[0]; p, t0, w = months(d), edition(x), step(a)
            if p < t0 or p - t0 > 18 or any(b == a and issued(e) for b, e, _ in x["timetable"]): continue
            later = [(step(b), e) for y in xs[i + 1:] for b, e, _ in y["timetable"] if issued(e) and months(e) >= t0 - 3]; done = [months(e) for c, e in later if c == w]
            if done: late = min(done) - p; k = "1" if late <= 3 else "2" if late <= 12 else "3"
            elif not any(c == "F" for c, _ in later) and (closes(xs) == "withdrawn" or edition(xs[-1]) > p + 12): late = None; k = "3"
            else: continue
            E.append((x, a, d, late, k))
        if not E: continue
        x, a, d, late, k = E[h("edition", rin) % len(E)]
        yield Cand(rin, "Edition of the agenda: %s\nStage: %s\n%s\nPriority: %s\nTimetable:\n%s\nNext step: %s, planned for %s %s" % (when(x["agenda"]), x["stage"], about(x), x["priority"], plan(x), a, MON[int(d[:2]) - 1], d[6:]), k, None, rin, AGENDA % (x["agenda"], rin), {"step": a, "planned": d, "months_late": late}, date=when(xs[-1]["agenda"]))

# ------------------------------------------------------------------ public buying
PSC = {"10": "Weapons", "13": "Ammunition and explosives", "14": "Guided missiles", "15": "Aircraft and airframe structural parts", "16": "Aircraft components and accessories", "17": "Aircraft launching, landing and ground handling equipment", "20": "Ship and marine equipment", "23": "Motor vehicles, trailers and cycles", "25": "Vehicle components", "28": "Engines, turbines and their components", "29": "Engine accessories", "30": "Mechanical power transmission equipment", "31": "Bearings", "34": "Metalworking machinery", "39": "Materials handling equipment", "41": "Refrigeration, air conditioning and air circulating equipment", "42": "Fire fighting, rescue and safety equipment", "43": "Pumps and compressors", "47": "Pipe, tubing, hose and fittings", "48": "Valves",
       "49": "Maintenance and repair shop equipment", "53": "Hardware and abrasives", "58": "Communication, detection and coherent radiation equipment", "59": "Electrical and electronic equipment components", "61": "Electric wire, and power and distribution equipment", "65": "Medical, dental and veterinary equipment and supplies", "66": "Instruments and laboratory equipment", "68": "Chemicals and chemical products", "71": "Furniture", "84": "Clothing, individual equipment and insignia", "89": "Food (subsistence)", "91": "Fuels, lubricants, oils and waxes", "7": "Information technology products",
       "A": "Research and development services", "C": "Architect and engineering services", "D": "Information technology and telecommunication services", "F": "Natural resources and conservation services", "G": "Social services", "H": "Quality control, testing and inspection services", "J": "Maintenance, repair and rebuilding of equipment", "N": "Installation of equipment", "Q": "Medical services", "R": "Professional, administrative and management support services", "S": "Utilities and housekeeping services", "U": "Education and training services", "V": "Transportation, travel and relocation services", "W": "Lease or rental of equipment", "X": "Lease or rental of facilities", "Y": "Construction of structures and facilities", "Z": "Maintenance, repair or alteration of real property"}
def spoken(): return ordinary(x["t"] for x in rows("select title||' '||left(description, 2500) as t from {us-sam-contract-opportunities} order by all"))
def notice(x, plain, n=2200):
    """Title and text of a federal notice without class codes, stock numbers and contacts."""
    t = re.sub(r"^\s*[A-Z0-9]{1,4}\s*-{1,2}\s*(?=[A-Z])", "", uncontact(clean(x["title"]))); d = PARTNO.sub("[part number]", uncontact(clean(x["description"])))
    t, d = unname(t, plain), unname(veil(d), plain); f = lambda s: re.sub(r"\b\d{4}-?\d{2}-?\d{3}-?\d{4}\b", "[stock number]", re.sub(r"(?i)\b(?:PSC|FSC|FSG|product (?:or |/ ?)?service codes?|federal supply (?:class|group|code)s?|classification codes?)\b(?: ?\(?(?:PSC|FSC)\)?)?(?: ?code)?(?: (?:is|for this [a-z]+ is))?[ :#-]*[A-Z0-9]{2,4}\b[^.\n]{0,60}", "[class withheld]", s))
    return f(t), clean(f(d), n)
@family("federal_purchase_category", "public-buying", "choice", "publisher_field", "classify", "Under which product or service group is this US federal purchase filed?", PSC,
        "The product and service code of the notice on SAM.gov: the first two digits for goods, the first letter for services. The codes, the stock numbers that contain them and contacts are cut from the text. Small groups and 'miscellaneous' are left out.",
        ["us-sam-contract-opportunities"], decision="File a purchase under the right product or service group so that suppliers find it")
def _():
    plain = spoken()
    for x in rows("select * from {us-sam-contract-opportunities} where psc<>'' and description not like '%|||%' order by all"):
        c = x["psc"].strip().upper(); k = c[0] if c[0].isalpha() or (c[0] == "7" and len(c) == 4 and c[1] in "ABCDEFGHJK") else c[:2]
        if k not in PSC or (c[0].isalpha() and len(c) < 4): continue
        t, d = notice(x, plain)
        if len(d) < 80: continue
        yield Cand(re.sub(r"[^a-z]", "", t.lower())[:60] or x["id"], "%s\n%s" % (t, d), k, None, x["id"], "https://sam.gov/opp/%s/view" % x["id"], {"psc": x["psc"], "title": unname(uncontact(x["title"]), plain)}, date=str(x["posted"])[:10])

SA = {"small": "For small businesses only (total small business set-aside)", "8a": "For firms in the 8(a) business development program", "sdv": "For small businesses owned by service-disabled veterans", "wo": "For women-owned small businesses", "open": "Open to all firms, large and small (unrestricted, full and open)"}
SAC = {"SBA": "small", '["SBA"]': "small", "8A": "8a", "SDVOSBC": "sdv", "WOSB": "wo", "NONE": "open", "": "open", '[""]': "open"}
SAID = {"small": r"(?i)\b(?:total |100% |100 percent |exclusively |entirely )?small[- ]business(?:es)?(?: \(SB\))?(?: concerns?)? set[- ]?aside|set[- ]?aside (?:\w+ ){0,5}(?:for |to )(?:\w+ ){0,2}small business(?! \(?(?:HUB|8))", "8a": r"(?i)8 ?\(a\)[^.]{0,40}(?:set[- ]?aside|competit)|set[- ]?aside[^.]{0,60}8 ?\(a\)", "hub": r"(?i)hub ?zone[^.]{0,60}set[- ]?aside|set[- ]?aside[^.]{0,80}hub ?zone", "sdv": r"(?i)(?:service[- ]disabled|SDVOSB)[^.]{0,80}set[- ]?aside|set[- ]?aside[^.]{0,80}(?:service[- ]disabled|SDVOSB)", "wo": r"(?i)(?:wom[ae]n[- ]owned|WOSB)[^.]{0,80}set[- ]?aside|set[- ]?aside[^.]{0,80}(?:wom[ae]n[- ]owned|WOSB)", "open": r"(?i)(?<!than )\bunrestricted\b|(?<!than )full and open competition|not (?:a |being )?(?:\w+ )?set[- ]?aside"}
HINT = re.compile(r"(?i)set[- ]?aside|\b8 ?\(a\)|hub ?zone|small[- ](?:disadvantaged )?business|unrestricted|full and open|service[- ]disabled|veteran[- ]owned|wom[ae]n[- ]owned|SDVOSB|WOSB|other than small|large business|52\.219|socio[- ]?economic|size standard|\bSBA?\b|sole[- ]source|only one (?:responsible )?source|6\.302")
CLOSED = re.compile(r"(?i)other than (?:full|unrestricted)|sole[- ]source|only one (?:responsible )?source|6\.302|limited (?:sources|competition)|only (?:to|for) (?:firms|holders|phase)")
@family("notice_open_to_whom", "public-buying", "choice", "publisher_field", "read", "Which firms may bid for this US federal contract, according to the notice?", SA,
        "The set-aside field of the notice on SAM.gov. Kept only where a sentence of the notice says the same, found by code. Notices for a single supplier are left out.",
        ["us-sam-contract-opportunities"], balance=6.0, decision="Check whether a firm may bid before work on an offer starts")
def _():
    plain = spoken()
    for x in rows("select * from {us-sam-contract-opportunities} where type in('Combined Synopsis/Solicitation','Solicitation','Presolicitation') and description not like '%|||%' order by all"):
        k = SAC.get(x["set_aside_code"] or ""); t, d = unname(uncontact(clean(x["title"])), plain), unname(veil(PARTNO.sub("[part number]", uncontact(clean(x["description"], 3800)))), plain)
        if not k or len(d) < 250: continue
        hit = [y for y in re.split(r"(?<=[a-z0-9)%][.;:])\s+(?=[A-Z(\d])|\n", d) if HINT.search(y)]; full = " ".join(hit); said = {a for a, p in SAID.items() if re.search(p, full)}
        if k not in ("small", "open"): said.discard("small")
        if said != {k} or (k == "open" and CLOSED.search(d)): continue
        yield Cand(re.sub(r"[^a-z]", "", t.lower())[:60] or x["id"], "%s\n%s" % (t, d), k, None, x["id"], "https://sam.gov/opp/%s/view" % x["id"], {"set_aside": x["set_aside"] or "none given", "sentence": hit[:6]}, date=str(x["posted"])[:10])

CITY = "https://data.cityofnewyork.us/resource/dg92-zbpx.json?request_id=%s"
def shift(d, y, m):
    """The same day some years or months away; the last day of a month stays a last day."""
    last = lambda a, b: calendar.monthrange(a, b)[1]; n = d[0] * 12 + d[1] - 1 + y * 12 + m; a, b = n // 12, n % 12 + 1
    return (a, b, last(a, b) if d[2] == last(d[0], d[1]) else min(d[2], last(a, b)))
DATE = r"((?:[A-Z][a-z]+\.? \d{1,2}, ?\d{4})|\d{1,2}/\d{1,2}/\d{4})"
FIRM = re.compile(r"(?i)\b(?:inc|incorporated|llc|llp|pllc|corp|corporation|co|ltd|pc|company|services?|cent(?:er|re)|council|college|university|hospital|society|house|housing|community|foundation|institute|group|family|health|systems?|solutions|partners|fund|church|school|museum|alliance|coalition|network|league|union|bank|energy|engineers?|construction|consult\w+|legal|aid|homes?|development|program|department|authority|york|city|bronx|brooklyn|queens|harlem|island|club|project|academy|library|office|agency|technolog\w+|medical|care|international|american?s?|national|settlement|association|federation|army|village|architects?|associates|enterprises?)\b")
def term(S):
    """First and last day of the contract term, from the sentences that speak of a term and not of the days on which papers can be read."""
    T = [m for y in S if re.search(r"(?i)\bterm\b|period of performance|contract period", y) and not re.search(r"(?i)inspect|available for", y) for m in re.findall(r"(?:from|of|be) " + DATE + r",? (?:to|through|until|and ending|-) " + DATE, y)]
    T = [(month(a), month(b)) for a, b in T]; return T if T and all(T[0]) and T[0][0] < T[0][1] else []
SELF = re.compile(r"\b(?:Ph\.? ?D|M\.? ?D|Psy\.? ?D?|Esq|R\.?N|L\.?C\.?S\.?W)\b\.?|\bDr\. |(?i:\bd/?b/?a\b)|, P\.? ?C\.?(?=[ ,])")
def hearings(whole=False):
    """Hearing notices of one proposed contract with a firm, as sentences, without the vendor's address and contacts; `whole` keeps the opening and the closing about the hearing itself."""
    R = list(rows("select * from {nyc-city-record} where section_name='Contract Award Hearings' order by all")); plain = ordinary(x["additional_description_1"] or "" for x in R)
    for x in R:
        t = tidy(x["additional_description_1"])
        if len(re.findall("IN THE MATTER", t)) != 1: continue
        w = re.search(r"\b(?:and|with) ((?:Mr\.? |Ms\.? |Dr\.? )?[A-Z][\w.'’-]+(?: [A-Z][\w.'’-]*){1,2}),? (?:to |for |located|whose|d/b/a|\d)", t[t.index("IN THE MATTER"):])
        if w and not FIRM.search(w[1]): continue                 # the contractor may be one private person
        if not whole: t = t[t.index("IN THE MATTER"):]
        e = None if whole else re.search(r"(?i)\n?(?:In order to access|An? (?:draft |extract |summary )?(?:copy |extract )?of the (?:draft|proposed)|A (?:draft )?copy of|To access the|The proposed contract is available|Pursuant to Section 2-11|Any(?:one| person)|If you|Written notice|Join|Contact )", t); t = t[:e.start()] if e else t
        t = re.sub(r"(?i),? ?(?:which is |is )?(?:located|whose (?:address|principal)[^,]{0,30}) (?:at|is)? ?[^;\n]{5,120}?\b(?:[A-Z]{2}|New York|Jersey|Connecticut|Pennsylvania),? ?\d{5}(?:-\d{4})?", "", t); t = veil(clean(re.sub(r"(?im)^.*address\b.*$", "", uncontact(t)))); t = unname(t, plain, False)
        u = t.replace("\n", " ")
        if any(not place(u, a, e) for a, _, e in named(u)) or any(not FIRM.search(t[c[2]:c[2] + 40]) for c in unusual(t, plain)) or SELF.search(t): continue     # a contractor under a private person's name
        yield x, [y.strip() for y in re.split(r"(?<=[a-z0-9)][.;])\s+(?=[A-Z])|\n", t) if y.strip()]
@family("contract_entry_matches_notice", "public-buying", "noul", "injected_error", "verify", "Does every detail of the contract register entry agree with the public notice?", YN,
        "The amount, the term and the contract number of a hearing notice in The City Record, copied by code into a short entry. In about half of the items code changed one of them, and the change is recorded.",
        ["nyc-city-record"], numeric=True, decision="Check a contract entry against the published notice before it is registered")
def _():
    for x, S in hearings():
        t = "\n".join(S); A = re.findall(r"\$ ?(\d{1,3}(?:,\d{3})+(?:\.\d\d)?)", t); T = term(S); P = re.findall(r"(?i)E-?PIN ?s?#?[ :#]*([A-Z0-9]{10,16})\b", t)
        if len(set(A)) != 1 or not T or T[0][1][0] - T[0][0][0] > 30: continue
        a, b = T[0]
        r = rng("entry", x["request_id"]); v = {"amount": A[0], "start": a, "end": b, "pin": P[0].upper() if len(set(P)) == 1 else ""}; ch = {}
        if r.random() < .5:
            k = r.choice(["amount", "amount", "start", "end", "end"] + ["pin"] * bool(v["pin"])); o = v[k]
            if k == "amount":
                D = [i for i, c in enumerate(o) if c.isdigit()][:4]; i = r.randrange(len(D) - 1)
                n = o[:D[i]] + r.choice([c for c in "123456789" if c != o[D[i]]]) + o[D[i] + 1:]
                if o[D[i]] != o[D[i + 1]] and o[D[i + 1]] != "0" and r.random() < .5: L = list(o); L[D[i]], L[D[i + 1]] = L[D[i + 1]], L[D[i]]; n = "".join(L)
            elif k == "pin":
                D = [i for i, c in enumerate(o) if c.isdigit()][3:]; i = r.choice(D); n = o[:i] + r.choice([c for c in "123456789" if c != o[i]]) + o[i + 1:]
            else:
                w = r.choice(["year", "year", "month"]); step = r.choice([-1, 1]); n = shift(o, step, 0) if w == "year" else shift(o, 0, step)
                if (k == "start" and n >= b) or (k == "end" and n <= a): n = shift(o, 1 if k == "end" else -1, 0)
            v[k] = n; ch = {"changed": k, "from": o if isinstance(o, str) else day(o), "to": n if isinstance(n, str) else day(n)}
        e = ["Amount: $" + v["amount"], "Term: %s to %s" % (day(v["start"]), day(v["end"]))] + ["Contract number (E-PIN): " + v["pin"]] * bool(v["pin"])
        yield Cand(x["request_id"], "Notice:\n%s\n\nContract register entry:\n%s" % (t, "\n".join(e)), "no" if ch else "yes", None, x["request_id"], CITY % x["request_id"], ch or {"changed": "nothing", "amount": A[0], "term": [day(a), day(b)]}, date=str(x["start_date"])[:10])

@family("contract_term_date_or_unstated", "public-buying", "choice", "injected_error", "read", "Which date does this public notice give for what is asked at the end?", {},
        "The first and the last day of the contract term, read by code from the hearing notice in The City Record. In part of the items code removed every sentence about the term, and then the right answer is 'The notice does not say'. The wrong dates come from the same notice where it has others, and else lie a year or a month away.",
        ["nyc-city-record"], decision="Take the term of a contract from a notice, and see when it is not there")
def _():
    for x, S in hearings(True):
        t = "\n".join(S); T = term(S)
        if not T or not 30 < (T[0][1][0] - T[0][0][0]) * 365 + (T[0][1][1] - T[0][0][1]) * 30 + 31 < 9000: continue
        r = rng("term", x["request_id"]); ask = r.choice([0, 1, 1]); right = T[0][ask]; every = [d for d in (month(m) for m in re.findall(DATE, t)) if d]
        gone = r.random() < .3; cut = [y for y in S if re.search(r"(?i)\bterms?\b|renew", y) or any(month(m) in T[0] for m in re.findall(DATE, y))]; keep = [y for y in S if y not in cut]
        if gone and (len(" ".join(keep)) < 250 or "IN THE MATTER" not in " ".join(keep) or not re.search(DATE, " ".join(keep))): continue
        near = [d for d in dict.fromkeys(every) if d != right]; far = [shift(right, k, 0) for k in (1, -1, 2)] + [shift(right, 0, 1), shift(right, 0, -1)]; r.shuffle(near); r.shuffle(far)
        W = list(dict.fromkeys(near[:3] + far))[:4]; o, l = lettered(r, day(right), [day(d) for d in W] + ["The notice does not say"])
        if gone: l = [k for k, v in o.items() if v == "The notice does not say"][0]
        yield Cand(x["request_id"], "%s\n\nAsked: the %s day of the contract term, before any renewal" % ("\n".join(keep if gone else S), ("first", "last")[ask]), l, o, x["request_id"], CITY % x["request_id"], {"term": [day(d) for d in T[0]], **({"removed": cut} if gone else {})}, date=str(x["start_date"])[:10])

# ------------------------------------------------------------------ benefits
F = lambda x: int(float(x or 0))
def households(where):
    """SNAP cases whose edited figures follow the program's own formula to the dollar."""
    for x in rows("select * from {usda-snap-quality-control} where ALLADJ='1' and \"CASE\"='1' and coalesce(HOMEDED,'1') in('1','2') and " + where + " order by all"):
        v = {k: F(x[k]) for k in "FSEARN FSUNEARN FSGRINC FSNETINC FSERNDED FSSTDDED FSDEPDED FSMEDDED FSCSDED FSSLTDED SHELCAP RENT UTIL BENMAX MINIMUM_BEN FSUSIZE CERTHHSZ FSBEN RAWBEN AMTERR".split()}
        if not v["FSUSIZE"] or not v["BENMAX"] or v["FSUSIZE"] != v["CERTHHSZ"]: continue
        for cap in (v["SHELCAP"], 0):
            w = work(v, cap)
            if abs(w["shelter"] - v["FSSLTDED"]) <= 1 and abs(w["net"] - v["FSNETINC"]) <= 2 and abs(w["benefit"] - v["FSBEN"]) <= 1:
                yield x, v, cap, w; break
def half(x): return int(x + .5)
def work(v, cap, **o):
    """The benefit formula. `o` puts a slip into one step."""
    w = {"earned": o.get("earned", v["FSEARN"] // 5)}; w["adjusted"] = o.get("adjusted", max(0, v["FSEARN"] + v["FSUNEARN"] - w["earned"] - v["FSSTDDED"] - v["FSDEPDED"] - v["FSMEDDED"] - v["FSCSDED"]))
    e = max(0, v["RENT"] + v["UTIL"] - w["adjusted"] / 2); w["excess"] = half(e); w["shelter"] = o["shelter"](w["excess"]) if "shelter" in o else min(w["excess"], cap) if cap else w["excess"]
    w["net"] = max(0, w["adjusted"] - w["shelter"]); w["benefit"] = max(0, v["BENMAX"] - half(.3 * w["net"] + 1e-9)); w["benefit"] = max(w["benefit"], v["MINIMUM_BEN"]) if v["FSUSIZE"] <= 2 else w["benefit"]; return w
RULE = "How the benefit is worked out:\n1. Earned income deduction: 20% of earned income.\n2. Adjusted income: all income less the earned income deduction and the other deductions, not below 0.\n3. Shelter deduction: rent or mortgage plus utilities, less half of the adjusted income, not below 0 and not above the shelter limit if there is one.\n4. Net income: adjusted income less the shelter deduction, not below 0.\n5. Benefit: the maximum benefit less 30% of net income. A household of one or two people gets at least the minimum benefit."
def facts(x, v, cap):
    return "Household of %d, %s %s. Dollars a month.\nEarned income: %s\nOther income: %s\nStandard deduction: %s\nDependent care: %s\nMedical deduction: %s\nChild support paid: %s\nRent or mortgage: %s\nUtilities: %s\nShelter limit: %s\nMaximum benefit for this household: %s\nMinimum benefit: %s" % (v["FSUSIZE"], MON[int(x["YRMONTH"][4:]) - 1], x["YRMONTH"][:4], num(v["FSEARN"]), num(v["FSUNEARN"]), num(v["FSSTDDED"]), num(v["FSDEPDED"]), num(v["FSMEDDED"]), num(v["FSCSDED"]), num(v["RENT"]), num(v["UTIL"]), num(cap) if cap else "none for this household", num(v["BENMAX"]), num(v["MINIMUM_BEN"]))
SNAPU = "https://snapqcdata.net/datafiles"
def seen(x): return {"fiscal_year": x["fy"], "case": x["HHLDNO"], "month": x["YRMONTH"]}
SHARE = lambda x, a, b: a <= h("use", x["fy"], x["YRMONTH"], x["HHLDNO"]) % 100 < b
def key(x): return "%s-%s-%s" % (x["fy"], x["YRMONTH"], x["HHLDNO"])
@family("snap_benefit_amount", "benefits-casework", "choice", "arithmetic", "compute", "What is this household's monthly SNAP (food stamp) benefit? Take the closest amount.", {},
        "The federal benefit formula stated in the content, worked out by code from the household's figures. Only households are used where the result equals the benefit in the Department of Agriculture's quality control file. The other options are results of common slips.",
        ["usda-snap-quality-control"], numeric=True, decision="Work out a household's food benefit from verified income and costs")
def _():
    for x, v, cap, w in households("STATUS='1'"):
        if not SHARE(x, 0, 45): continue
        r = rng("snap", key(x))
        if w["net"] == 0 and r.random() < .8: continue
        inc = v["FSEARN"] + v["FSUNEARN"]; B = [work(v, cap, earned=0), work(v, cap, shelter=lambda e: 0), work(v, 0 if cap else v["SHELCAP"]), work(v, cap, shelter=lambda e: min(half(max(0, v["RENT"] + v["UTIL"] - w["adjusted"])), cap or 10 ** 6)), work(v, cap, adjusted=max(0, inc - w["earned"])), work(v, cap, earned=inc // 5)]
        B = [b["benefit"] for b in B] + [v["BENMAX"], max(0, v["BENMAX"] - half(.3 * inc)), max(0, v["BENMAX"] - half(.3 * v["FSUNEARN"]))]; r.shuffle(B); W = []
        for b in B + [w["benefit"] + d for d in (41, -37, 63, -58)]:
            if b > 0 and all(abs(b - y) >= 9 for y in W + [w["benefit"]]) and len(W) < 4: W.append(b)
        if len(W) < 4: continue
        o, l = lettered(r, money(w["benefit"]), [money(b) for b in W])
        yield Cand(key(x), "%s\n\n%s" % (facts(x, v, cap), RULE), l, o, key(x), SNAPU, {**seen(x), "net_income": v["FSNETINC"], "benefit_in_file": v["FSBEN"]}, date=x["YRMONTH"][:4] + "-" + x["YRMONTH"][4:])
@family("snap_budget_correct", "benefits-casework", "noul", "injected_error", "verify", "Is this SNAP budget worked out correctly? Differences of a dollar or two from rounding do not count.", YN,
        "The steps of the federal benefit formula, worked out by code from a household's figures in the Department of Agriculture's quality control file. In about half of the items code put one slip into one step and carried it through to the benefit; the slip is recorded.",
        ["usda-snap-quality-control"], numeric=True, decision="Check a caseworker's budget before the benefit is issued")
def _():
    for x, v, cap, w in households("STATUS='1'"):
        if not SHARE(x, 45, 100) or w["net"] == 0: continue
        r = rng("budget", key(x)); inc = v["FSEARN"] + v["FSUNEARN"]; e = {}
        if r.random() < .5:
            E = {"shelter deduction left without the limit" if cap else "shelter limit used although there is none": work(v, 0 if cap else v["SHELCAP"]), "20% taken of all income": work(v, cap, earned=inc // 5), "no earned income deduction": work(v, cap, earned=0), "standard deduction left out": work(v, cap, adjusted=max(0, w["adjusted"] + v["FSSTDDED"])),
                 "all of the adjusted income taken from the shelter costs, not half": work(v, cap, shelter=lambda z: min(max(0, v["RENT"] + v["UTIL"] - w["adjusted"]), cap or 10 ** 6)), "utilities left out": work(v, cap, shelter=lambda z: min(half(max(0, v["RENT"] - w["adjusted"] / 2)), cap or 10 ** 6))}
            if v["FSCSDED"]: E["child support left out"] = work(v, cap, adjusted=w["adjusted"] + v["FSCSDED"])
            if v["FSDEPDED"]: E["dependent care left out"] = work(v, cap, adjusted=w["adjusted"] + v["FSDEPDED"])
            E["digits swapped in the net income"] = {**w, "net": n, "benefit": max(0, v["BENMAX"] - half(.3 * n))} if (n := int("".join([(s := str(w["net"]).zfill(3))[1], s[0], s[2:]]))) else w
            E = sorted((k, y) for k, y in E.items() if abs(y["benefit"] - w["benefit"]) >= 6)
            if not E: continue
            k, y = r.choice(E); e = {"slip": k, "right_benefit": w["benefit"]}; w = y
        yield Cand(key(x), "%s\n\n%s\n\nThe worker's budget:\nEarned income deduction: %s\nAdjusted income: %s\nShelter deduction: %s\nNet income: %s\nBenefit: %s" % (facts(x, v, cap), RULE, num(w["earned"]), num(w["adjusted"]), num(w["shelter"]), num(w["net"]), num(w["benefit"])), "no" if e else "yes", None, key(x), SNAPU, {**seen(x), **(e or {"slip": "none", "benefit_in_file": v["FSBEN"]})}, date=x["YRMONTH"][:4] + "-" + x["YRMONTH"][4:])
PAID = {"right": "The amount paid was right", "over": "Too much was paid", "under": "Too little was paid"}
@family("real_benefit_payment_error", "benefits-casework", "choice", "later_record", "compute", "A reviewer later checked this household's facts, shown here. Was the SNAP (food stamp) benefit that the state agency paid right? Differences of up to $10 count as right.", PAID,
        "The finding of the federal quality control review of the payment (amount correct, overissuance, underissuance). The household's figures are those the reviewer established. Kept only where the paid amount, the error the reviewer recorded and the benefit from the established figures fit together, and where the error is more than $10.",
        ["usda-snap-quality-control"], numeric=True, real=True, cap=6000, decision="Find benefit payments that were wrong", natural={"right": .71, "over": .18, "under": .11})
def _():
    for x, v, cap, w in households("STATUS in('1','2','3')"):
        s = x["STATUS"]; d = v["RAWBEN"] - v["FSBEN"]
        if (s == "1" and abs(d) > 2) or (s != "1" and (v["AMTERR"] <= 10 or abs(d - (v["AMTERR"] if s == "2" else -v["AMTERR"])) > 3)) or not v["RAWBEN"]: continue
        yield Cand(key(x), "%s\n\n%s\n\nBenefit the agency paid: %s" % (facts(x, v, cap), RULE, num(v["RAWBEN"])), {"1": "right", "2": "over", "3": "under"}[s], None, key(x), SNAPU, {**seen(x), "status": s, "amount_in_error": v["AMTERR"], "benefit_in_file": v["FSBEN"]}, date=x["YRMONTH"][:4] + "-" + x["YRMONTH"][4:])

# ------------------------------------------------------------------ statistical coding
IOU = CIO + "pub-io-write-ins-acs%s.xlsx"; ACS = {"2009": "2017-09-14", "2019": "2024-04-25", "2024": "2026-10-07"}     # when the Bureau last changed each file
def writein(x): return "Job title: %s\nMost important duties: %s\nEmployer's kind of business: %s" % (x["job"].strip(), x["duties"].strip() or "not given", x["employer"].strip())
VAGUE = re.compile(r"(?i)^other |all other|miscellaneous|n\.e\.c|not specified|unemployed")
@family("occupation_for_job_description", "statistical-coding", "choice", "publisher_field", "match", "Under which census occupation should this person's job be coded?", {},
        "The occupation code that the US Census Bureau's coding staff gave to this answer in the American Community Survey. The wrong options are codes that the Bureau gave to other people with the same or a similar job title, and neighbours in the code list. Residual codes ('other ...') are left out.",
        ["census-industry-occupation-write-ins"], decision="Code a survey answer to an occupation")
def _():
    R = [x for x in rows("select * from {census-industry-occupation-write-ins} where kind in('2019','2024') order by all")]; N = {x["occ"]: clean(x["job"]) for x in rows("select occ, job from {census-industry-occupation-write-ins} where kind='code Occupation' order by all")}
    C = sorted(k for k in N if not VAGUE.search(N[k])); W = defaultdict(Counter); toks = lambda s: {t for t in re.findall(r"[A-Z]{3,}", s.upper()) if t not in ("THE", "AND", "FOR", "OWNER", "WORKER", "WORK")}
    for x in R:
        for t in toks(x["job"]): W[t][x["occ"]] += 1
    for x in R:
        k = x["occ"]
        if k not in C or len(x["job"].strip()) < 3 or not x["employer"].strip(): continue
        r = rng("occ", x["kind"], x["obs"]); near = Counter()
        for t in sorted(toks(x["job"] + " " + x["duties"])):
            n = sum(W[t].values())
            for c, m in W[t].items(): near[c] += m / (n + 3)
        A = [c for c, _ in sorted(near.items(), key=lambda z: (-round(z[1], 9), z[0]))[:12] if c != k and c in C][:4]; i = C.index(k); A += [c for c in C[max(0, i - 3):i + 4] if c != k and c not in A]; A = A[:4] + r.sample(A[4:], min(3, len(A) - 4)) if len(A) > 4 else A
        o, l = lettered(r, N[k], [N[c] for c in A[:7]])
        if len(o) < 6: continue
        yield Cand("%s-%s" % (x["kind"], x["obs"]), writein(x), l, o, "%s-%s" % (x["kind"], x["obs"]), IOU % x["kind"], {"occupation_code": k, "title": N[k]}, date=ACS[x["kind"]])
SECT = [("agr", "Agriculture, forestry, fishing and hunting", 170, 290), ("min", "Mining, quarrying, and oil and gas extraction", 370, 490), ("con", "Construction", 770, 770), ("man", "Manufacturing", 1070, 3990), ("who", "Wholesale trade", 4070, 4590), ("ret", "Retail trade", 4670, 5791), ("tra", "Transportation and warehousing", 6070, 6390), ("uti", "Utilities", 570, 690), ("inf", "Information (publishing, broadcasting, telecommunications, data processing, libraries)", 6470, 6781), ("fin", "Finance and insurance", 6870, 6992), ("rea", "Real estate and rental and leasing", 7070, 7190), ("pro", "Professional, scientific and technical services", 7270, 7490),
        ("adm", "Administrative and support services and waste management", 7580, 7790), ("edu", "Educational services", 7860, 7890), ("hea", "Health care and social assistance", 7970, 8470), ("art", "Arts, entertainment and recreation", 8560, 8590), ("foo", "Accommodation and food services", 8660, 8690), ("oth", "Other services (repair, personal care, religious and civic organisations, private households)", 8770, 9290), ("pub", "Public administration", 9370, 9590), ("mil", "Armed forces", 9670, 9870)]
@family("industry_for_job_description", "statistical-coding", "choice", "publisher_field", "classify", "Under which industry sector should this person's employer be coded?", {k: t for k, t, _, _ in SECT},
        "The industry code that the US Census Bureau's coding staff gave to this answer in the American Community Survey, taken up to its sector by the ranges of the Bureau's code list. Answers whose words for the employer the Bureau spread over many sectors ('service', 'sales') are left out: the coders also saw the employer's name, which is not published.",
        ["census-industry-occupation-write-ins"], decision="Code a survey answer to an industry")
def _():
    R = list(rows("select * from {census-industry-occupation-write-ins} where kind in('2009','2019','2024') and length(trim(employer))>2 and length(trim(job))>2 order by all"))
    sec = lambda x: ([a for a, _, lo, hi in SECT if x["ind"].isdigit() and lo <= int(x["ind"]) <= hi] or [""])[0]; W = defaultdict(Counter); word = lambda x: x["employer"].strip().upper()
    for x in R: W[word(x)][sec(x)] += 1
    for x in R:
        k = sec(x); w = W[word(x)]; n = sum(w.values())
        if not k or (n > 3 and max(w.values()) < .6 * n): continue
        yield Cand("%s-%s" % (x["kind"], x["obs"]), writein(x) if x["kind"] != "2009" else "Job title: %s\nEmployer's kind of business: %s" % (x["job"].strip(), x["employer"].strip()), k, None, "%s-%s" % (x["kind"], x["obs"]), IOU % x["kind"], {"industry_code": x["ind"]}, date=ACS[x["kind"]])
