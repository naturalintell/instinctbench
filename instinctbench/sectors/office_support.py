"""Customer service and office support: help desks, registers and data entry, records, scheduling and travel, documents (NAICS 56 without 5613 and 562; also 81)."""
import datetime, gzip, itertools, json, os, re, subprocess, urllib.error, urllib.parse, zipfile, zoneinfo
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from ..core import *
from ..private import AFTER, lists, named
from ..families.util import rows, YN
from ..sources import sector, source

S = "office-support"
sector(S, "Customer service & office support", ["56", "81"], "Help desks, registers and data entry, records, scheduling and travel, documents and translations.", {
    "help-desk": "Help desk & customer service",
    "registers-data-entry": "Registers, matching & data entry",
    "records-documents": "Records, documents & forms",
    "scheduling-travel": "Scheduling & travel",
})
OGL = ("Open Government Licence v3.0", "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/")
USG = ("US government work, public domain", "https://www.usa.gov/government-copyright")
MAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"); PHONE = re.compile(r"(?<![\d/.-])(?:\+?\d{1,3}[ .-]?)?\(?\d{3,5}\)?[ .-]\d{3}[ .-]?\d{3,4}(?![\d/-])")
def scrub(t):
    """Contact details of people are cut from free text."""
    return PHONE.sub("[phone]", MAIL.sub("[email]", t or ""))

# ------------------------------------------------------------------ sources
@source("asapp-abcd-dialogues", S, "ASAPP Research, Action-Based Conversations Dataset", "MIT", "https://github.com/asappresearch/abcd/blob/master/LICENSE", "https://github.com/asappresearch/abcd",
        note="Written by paid workers who played customer and agent of a made-up shop. The names, orders and addresses are made up.")
def _(get):
    B = "https://raw.githubusercontent.com/asappresearch/abcd/master/data/"; d = json.load(gzip.open(get.file(B + "abcd_v1.1.json.gz"))); G = {}
    for flow, f in get.json(B + "guidelines.json").items():
        for sub, s in f["subflows"].items(): G[(flow, sub)] = [{"button": a.get("button") or "", "text": a.get("text") or "", "more": a.get("subtext") or []} for a in s["actions"]]
    yield {"id": "guidelines", "flow": "", "subflow": "", "turns": json.dumps([[list(k), v] for k, v in G.items()], ensure_ascii=False)}
    for part in d.values():
        for x in part:
            yield {"id": str(x["convo_id"]), "flow": x["scenario"]["flow"], "subflow": x["scenario"]["subflow"], "turns": json.dumps([[t["speaker"], t["text"], t["targets"][2]] for t in x["delexed"]], ensure_ascii=False)}

SITES = ("webapps android apple sharepoint workplace travel money diy mechanics bicycles cooking gardening pets parenting photo graphicdesign webmasters law softwarerecs hardwarerecs music movies boardgames fitness "
         "outdoors genealogy ux networkengineering raspberrypi pm expatriates freelancing writers sound ebooks homebrew lifehacks crafts interpersonal wordpress gaming academia").split()
def attrs(l): return dict(re.findall(r'(\w+)="([^"]*)"', l))
def plain(b):
    """Post body (escaped HTML) -> text. Quotes of the 'possible duplicate' banner, code and images are cut."""
    b = html.unescape(b); b = re.sub(r"(?s)<blockquote>\s*<p><strong>Possible Duplicate.*?</blockquote>", " ", b); b = re.sub(r"(?s)<pre.*?</pre>", " [code] ", b); b = re.sub(r"<img[^>]*>", " [image] ", b)
    return scrub(clean(re.sub(r"<[^>]+>", " ", re.sub(r"</(p|li|h\d|blockquote)>|<br\s*/?>", "\n", b))))
def se_site(get, site):
    name = "%s.stackexchange.com.7z" % site; p = get.file("https://archive.org/download/stackexchange/" + name, name)
    def lines(f):
        q = subprocess.Popen(["bsdtar", "-xOf", p, f], stdout=subprocess.PIPE)
        for l in q.stdout:
            if b"<row " in l: yield l.decode("utf-8", "replace")
        if q.wait(): raise ValueError("bsdtar failed on %s of %s" % (f, name))
    closed, moved, links = {}, {}, []
    for l in lines("PostHistory.xml"):
        m = re.search(r'PostHistoryTypeId="(10|11|36)"', l)
        if not m: continue
        a = attrs(l); i = a["PostId"]
        if m[1] == "10": closed[i] = [a.get("Comment", ""), a["CreationDate"][:10]]
        elif m[1] == "11": closed.pop(i, None)
        else:
            u = re.search(r"https?://([\w.]+)/", a.get("Comment", ""))
            if u: moved[i] = [u[1], a["CreationDate"][:10]]
    for l in lines("PostLinks.xml"): a = attrs(l); links.append((a["PostId"], a["RelatedPostId"], a["LinkTypeId"], a["CreationDate"][:10]))
    Q, A = {}, {}
    for l in lines("Posts.xml"):
        if ' PostTypeId="1"' in l:
            a = attrs(l); t = [x for x in re.split(r"[|<>]|&lt;|&gt;", a.get("Tags", "")) if x]
            Q[a["Id"]] = {"title": clean(a.get("Title", "")), "body": a.get("Body", ""), "tags": t, "created": a["CreationDate"][:10], "score": int(a.get("Score", 0)), "acc": a.get("AcceptedAnswerId", ""), "answers": int(a.get("AnswerCount", 0)), "closed": "ClosedDate" in a}
        elif ' PostTypeId="2"' in l: A[re.search(r' Id="(\d+)"', l)[1]] = l
    base = {"site": site, "from_site": "", "reason": "", "other_id": "", "other_title": "", "other_body": "", "settled": ""}
    row = lambda i, kind, **k: {**base, "kind": kind, "id": i, "title": Q[i]["title"], "body": plain(Q[i]["body"])[:1600], "tags": " ".join(Q[i]["tags"]), "created": Q[i]["created"], "score": Q[i]["score"], **k}
    out = []; take = lambda what, xs, n: sorted(xs, key=lambda i: h("se", what, site, str(i)))[:n]
    out += [row(i, "moved", from_site=moved[i][0], settled=moved[i][1]) for i in take("m", [i for i in moved if i in Q and not Q[i]["closed"]], 1500)]
    out += [row(i, "closed", reason=closed[i][0], settled=closed[i][1]) for i in take("c", [i for i in closed if i in Q and Q[i]["closed"] and closed[i][0] in ("102", "103", "104", "105")], 1500)]
    good = [i for i in Q if Q[i]["acc"] in A and not Q[i]["closed"] and Q[i]["score"] >= 1]
    out += [row(i, "answered", other_id=Q[i]["acc"], other_body=plain(attrs(A[Q[i]["acc"]])["Body"])[:900], settled=attrs(A[Q[i]["acc"]])["CreationDate"][:10]) for i in take("a", good, 1300)]
    dup = {(a, b): d for a, b, t, d in links if t == "3" and a in Q and b in Q and Q[a]["closed"]}; tied = {x for k in dup for x in k}; near = {}
    for a, b, t, d in links:
        if t == "1" and a in Q and b in Q and a != b and (a, b) not in dup and (b, a) not in dup and not Q[a]["closed"] and not Q[b]["closed"] and Q[a]["answers"] and Q[b]["answers"] and set(Q[a]["tags"]) & set(Q[b]["tags"]): near[(a, b)] = d
    for kind, P in (("duplicate", dup), ("related", near)): out += [row(a, kind, other_id=b, other_title=Q[b]["title"], other_body=plain(Q[b]["body"])[:1600], settled=P[(a, b)]) for a, b in take(kind, list(P), 700)]
    n = {"site": site, "kind": "count", "id": site, "title": json.dumps({"open": sum(not q["closed"] for q in Q.values()), **Counter(closed[i][0] for i in closed if i in Q and Q[i]["closed"])})}
    os.remove(p); return out + [{**base, "body": "", "tags": "", "created": "", "score": 0, **n}]
@source("stack-exchange-dump-2024-04", S, "Stack Exchange, Inc. and the authors of the posts; dump published by the company on the Internet Archive", "CC BY-SA 4.0 (older posts: CC BY-SA 2.5 or 3.0)", "https://creativecommons.org/licenses/by-sa/4.0/", "https://archive.org/details/stackexchange",
        note="Share-alike. Used because no openly licensed set of real help requests with a recorded outcome was found. Dump of 2 April 2024: later dumps need an account. Unpacking needs bsdtar (libarchive). User names are not kept.")
def _(get):
    with ThreadPoolExecutor(2) as ex:
        for r in ex.map(lambda s: se_site(get, s), SITES): yield from r

LEIAPI = "https://api.gleif.org/api/v1/lei-records?"
def lei_row(x, **k):
    a = x["attributes"]; e, r = a["entity"], a["registration"]; ad = e["legalAddress"]
    return {"lei": x["id"], "name": e["legalName"]["name"], "language": e["legalName"].get("language") or "", "other_names": "; ".join(o["name"] for o in e.get("otherNames") or [])[:300], "city": ad.get("city") or "", "postcode": ad.get("postalCode") or "", "country": ad.get("country") or "",
            "register": (e.get("registeredAt") or {}).get("id") or "", "number": e.get("registeredAs") or "", "form": (e.get("legalForm") or {}).get("id") or "", "category": e.get("category") or "", "created": (e.get("creationDate") or "")[:10], "status": r["status"], "first_registered": r["initialRegistrationDate"][:10], "updated": r["lastUpdateDate"][:10], "renewal": (r.get("nextRenewalDate") or "")[:10], "successor": (e.get("successorEntity") or {}).get("lei") or "", **k}
@source("gleif-lei-duplicates", S, "Global Legal Entity Identifier Foundation", "CC0 1.0", "https://www.gleif.org/en/meta/lei-data-terms-of-use", "https://www.gleif.org/en/lei-data/gleif-golden-copy", note="Sole proprietors are left out. Street lines are not kept.")
def _(get):
    get.pause = 1.05; q = lambda **k: get.json(LEIAPI + urllib.parse.urlencode(k))["data"]; D, n = [], 1
    while True:
        r = q(**{"filter[registration.status]": "DUPLICATE", "page[size]": 200, "page[number]": n}); D += [lei_row(x, kind="duplicate", near="") for x in r]; n += 1
        if len(r) < 200: break
    D = [d for d in D if d["category"] != "SOLE_PROPRIETOR" and d["successor"]]; yield from D; ids = sorted({d["successor"] for d in D}); K = []
    for i in range(0, len(ids), 100): K += [lei_row(x, kind="kept", near="") for x in q(**{"filter[lei]": ",".join(ids[i:i + 100]), "page[size]": 100})]
    K = [k for k in K if k["category"] != "SOLE_PROPRIETOR"]; yield from K; seen = {k["lei"] for k in K} | {d["lei"] for d in D}
    for k in sorted(K, key=lambda k: h("near", k["lei"]))[:1700]:       # entities whose name is close to that of an entity with a duplicate
        w = [t for t in re.findall(r"[\w&'-]+", k["name"]) if len(t) > 1][:2]
        if len(w) < 2: continue
        for x in q(**{"filter[entity.names]": " ".join(w), "filter[entity.legalAddress.country]": k["country"], "page[size]": 12}):
            z = lei_row(x, kind="near", near=k["lei"])
            if z["lei"] not in seen and z["category"] != "SOLE_PROPRIETOR": seen.add(z["lei"]); yield z

DOCT = "press_release news_story guidance official_statistics research corporate_report policy_paper speech foi_release correspondence consultation_outcome notice independent_report written_statement oral_statement case_study impact_assessment international_treaty transparency decision map authored_article service_standard_report recruitment travel_advice statutory_guidance regulation medical_safety_alert drug_safety_update complaints_procedure promotional".split()
@source("gov-uk-publications", S, "Government Digital Service (UK), GOV.UK", *OGL, "https://www.gov.uk/search/all", note="Read through the public search API. Tribunal decisions and notices about people who died are left out.")
def _(get):
    get.pause = .3; U = "https://www.gov.uk/api/search.json?fields=title,description,link,public_timestamp,indexable_content&count=250&start=%d&order=-public_timestamp&filter_content_store_document_type=%s"
    for t, n in [(t, 1250) for t in DOCT] + [("form", 5000)]:
        for s in range(0, n, 250):
            R = get.json(U % (s, t))["results"]
            for x in R: yield {"type": t, "id": x["link"], "title": clean(x.get("title")), "description": clean(x.get("description")), "body": scrub(clean(x.get("indexable_content"), 1800)), "date": (x.get("public_timestamp") or "")[:10]}
            if len(R) < 250: break

@source("federal-register-meeting-notices", S, "Office of the Federal Register, US National Archives", *USG, "https://www.federalregister.gov/developers/documentation/api/v1", note="Read through the public API, which gives the DATES section of each notice.")
def _(get):
    get.pause = .5; F = "&".join("fields[]=" + f for f in ("document_number", "title", "dates", "action", "abstract", "publication_date", "html_url", "agency_names"))
    for y in range(2003, 2027):
        for a, b in (("01-01", "03-31"), ("04-01", "06-30"), ("07-01", "09-30"), ("10-01", "12-31")):
            for p in range(1, 5):
                R = get.json("https://www.federalregister.gov/api/v1/documents.json?per_page=1000&page=%d&conditions[type][]=NOTICE&conditions[term]=meeting&conditions[publication_date][gte]=%d-%s&conditions[publication_date][lte]=%d-%s&%s" % (p, y, a, y, b, F)).get("results", [])
                for x in R:
                    if x.get("dates") and re.search(r"\d", x["dates"]): yield {"id": x["document_number"], "title": clean(x["title"]), "dates": scrub(clean(x["dates"], 1800)), "action": clean(x.get("action")), "abstract": scrub(clean(x.get("abstract"), 700)), "published": x["publication_date"], "url": x["html_url"], "agency": "; ".join(z for z in x.get("agency_names") or [] if z)}
                if len(R) < 1000: break

def xlsx(p):
    """First sheet of a workbook -> rows as {column letter: text}."""
    z = zipfile.ZipFile(p); T = lambda s: html.unescape("".join(re.findall(r"<t[^>]*>([^<]*)</t>", s))); ss = [T(x) for x in re.findall(r"(?s)<si>(.*?)</si>", z.read("xl/sharedStrings.xml").decode())]
    for r in re.findall(r"(?s)<row [^>]*>(.*?)</row>", z.read(sorted(n for n in z.namelist() if re.match(r"xl/worksheets/sheet\d+\.xml", n))[0]).decode()):
        yield {c: clean(ss[int(v)] if 't="s"' in a else v) for c, a, v in re.findall(r'(?s)<c r="([A-Z]+)\d+"([^>]*)>(?:<f[^>]*>.*?</f>|<f[^>]*/>)?<v>(.*?)</v>', r)}
def exceldate(v, fy=0):
    """A date cell: a serial number, "October 1, 2026", or "October 1" of a fiscal year that starts in October."""
    if re.fullmatch(r"\d{5}(\.0)?", v): return (datetime.date(1899, 12, 30) + datetime.timedelta(int(float(v)))).isoformat()
    m = re.fullmatch(r"([A-Z][a-z]+) (\d{1,2})(?:, (\d{4}))?", v)
    if not m or m[1] not in MON: return ""
    k = MON.index(m[1]) + 1; y = int(m[3] or (fy - 1 if k > 9 else fy)); d = int(m[2])
    return datetime.date(y, k, 28 if (k, d) == (2, 29) and y % 4 else d).isoformat()
@source("gsa-per-diem-rates", S, "US General Services Administration", *USG, "https://www.gsa.gov/travel/per-diem-rates/per-diem-rate-files")
def _(get):
    B = "https://www.gsa.gov/system/files/"; F = {2027: "FY2027_PerDiemRates_Validated090126.xlsx", 2024: "FY2024_PerDiemMasterRatesFile_correction.xlsx", **{y: "FY%d_PerDiemMasterRatesFile.xlsx" % y for y in (2021, 2022, 2023, 2025, 2026)}}
    for y, f in sorted(F.items()):
        H = None
        for r in xlsx(get.file(B + f)):
            V = {k: v.upper() for k, v in r.items()}
            if "DESTINATION" in V.values(): H = {("lodging" if "LODG" in v else "mie" if "M&IE" in v else "begin" if "BEGIN" in v else "end" if "END" in v else "county" if "COUNTY" in v else "state" if v == "STATE" else "destination" if v == "DESTINATION" else ""): k for k, v in V.items()}; continue
            if not H: continue
            x = {n: r.get(c, "") for n, c in H.items() if n}; std = "standard conus" in " ".join(r.values()).lower()
            if std and not re.search(r"(?i)standard", x.get("destination", "")): x["destination"] = "Standard CONUS rate"
            if x.get("lodging") and x.get("mie"): yield {"fiscal_year": y, "standard": std, "state": x.get("state", ""), "destination": x["destination"], "county": x.get("county", ""), "begin": exceldate(x.get("begin", ""), y), "end": exceldate(x.get("end", ""), y), "lodging": x["lodging"], "mie": x["mie"]}

@source("canada-travel-expenses", S, "Treasury Board of Canada Secretariat and the reporting institutions", "Open Government Licence - Canada", "https://open.canada.ca/en/open-government-licence-canada", "https://open.canada.ca/data/en/dataset/009f9a49-c2d9-4d29-a6d4-1a228da335ce", note="Names of the travellers are not kept.")
def _(get):
    p = get.file("https://open.canada.ca/data/dataset/009f9a49-c2d9-4d29-a6d4-1a228da335ce/resource/8282db2a-878f-475c-af10-ad56aa8fa72c/download/travelq.csv", max_mb=200)
    return "select ref_number, title_en, purpose_en, start_date, end_date, destination_en, destination_2_en, destination_other_en, airfare, other_transport, lodging, meals, other_expenses, total, additional_comments_en, owner_org, split_part(owner_org_title,' | ',1) owner from read_csv('%s', all_varchar=true, header=true, delim=',', quote='\"', escape='\"')" % p

@source("canada-dataset-descriptions", S, "Government of Canada, Open Government Portal", "Open Government Licence - Canada", "https://open.canada.ca/en/open-government-licence-canada", "https://open.canada.ca/data/en/dataset")
def _(get):
    get.pause = 20                                      # robots.txt asks for 20 seconds between requests
    for s in range(0, 40000, 1000):
        R = get.json("https://open.canada.ca/data/api/3/action/package_search?rows=1000&start=%d&sort=metadata_created+asc&fq=jurisdiction:federal" % s, timeout=240)["result"]["results"]
        for p in R:
            t, n = p.get("title_translated") or {}, p.get("notes_translated") or {}
            if p.get("license_id") == "ca-ogl-lgo" and n.get("en") and n.get("fr"): yield {"id": p["id"], "org": (p.get("organization") or {}).get("name") or "", "date": (p.get("metadata_created") or "")[:10], "title_en": clean(t.get("en")), "title_fr": clean(t.get("fr")), "en": scrub(clean(n["en"]))[:2200], "fr": scrub(clean(n["fr"]))[:2600]}
        if len(R) < 1000: break

def docx_rows(p):
    x = zipfile.ZipFile(p).read("word/document.xml").decode("utf-8", "replace")
    for t in re.findall(r"(?s)<w:tr[ >].*?</w:tr>", x):
        yield ["\n".join(q for q in (clean("".join(re.findall(r"<w:t(?: [^>]*)?>([^<]*)</w:t>", b))) for b in re.findall(r"(?s)<w:p[ >].*?</w:p>", c)) if q) for c in re.findall(r"(?s)<w:tc>.*?</w:tc>", t)]
@source("texas-retention-schedules", S, "Texas State Library and Archives Commission", "Not copyright protected (web policy of the Commission)", "https://www.tsl.texas.gov/webpolicies", "https://data.texas.gov/See-Category-Tile/Local-Government-Retention-Schedules/qf2n-igjr")
def _(get):
    get.pause = 1
    for x in get.json("https://data.texas.gov/resource/qf2n-igjr.json?$limit=5000&$order=:id"): yield {"schedule": "Local government, " + x.get("schedule", ""), "id": x.get("record_number", ""), "title": clean(x.get("record_title")), "description": clean(x.get("record_description")), "retention": clean(x.get("retention_period")), "remarks": clean(x.get("remarks"))}
    for d, s in (("f6ng-hrgc", "State agencies"), ("dfmk-62hi", "Universities")):
        for x in get.json("https://data.texas.gov/resource/%s.json?$limit=5000&$order=:id" % d): yield {"schedule": s, "id": x.get("rsin", ""), "title": clean(x.get("record_series_title")), "description": clean(x.get("record_series_description")), "retention": " + ".join(z for z in (x.get("retention_code", ""), x.get("years", "") and x["years"] + " years", x.get("months", "") and x["months"] + " months", x.get("days", "") and x["days"] + " days") if z), "remarks": clean((x.get("ac_definition") or "") + " " + (x.get("remarks") or ""))}
@source("washington-retention-schedules", S, "Washington State Archives, Office of the Secretary of State", "Public domain web site (policy of the Office)", "https://www.sos.wa.gov/web-sites-privacy-policy", "https://www.sos.wa.gov/archives/help-government-agencies/records-retention-schedules")
def _(get):
    H = "https://www.sos.wa.gov"; L = sorted(set(re.findall(r'href="([^"]+\.docx)"', get.text(H + "/archives/help-government-agencies/records-retention-schedules"), re.I))); get.pause = .5
    for u in L:
        sec = ""
        try: p = get.file(u if u.startswith("http") else H + u, re.sub(r"\W+", "_", u)[-90:] + ".docx")
        except urllib.error.HTTPError as e:
            if e.code != 404: raise
            continue                                    # the page still links to a few files that are gone
        for r in docx_rows(p):
            if len(r) == 1 and r[0].split("\n")[0].isupper(): sec = r[0].split("\n")[0]
            if len(r) >= 3 and re.match(r"[A-Z]{2}\s?\d{2,4}[A-Z]?-\d+|\d{2}-\d{2}-\d+", r[0]): yield {"schedule": re.sub(r"(?i)[-_ ]*records[-_ ]retention.*", "", urllib.parse.unquote(u.split("/")[-1])).replace("-", " "), "section": sec, "id": clean(r[0]).replace("\n", " "), "title": r[1].split("\n")[0], "description": "\n".join(r[1].split("\n")[1:]), "retention": r[2], "designation": r[3] if len(r) > 3 else ""}

NORM = lambda s: re.sub(r"\s+", " ", re.sub(r"[^A-Z0-9 ]", " ", re.sub(r"[.'’]", "", (s or "").upper()).replace("&", " AND "))).strip()
# ------------------------------------------------------------------ help desk
ABCD = "asapp-abcd-dialogues"; ABCDURL = "https://github.com/asappresearch/abcd"
FLOWS = {   # the shop's cases in the order of its guide, so that a case finds its procedure
    "product_defect": ["refund_initiate", "refund_update", "refund_status", "return_stain", "return_color", "return_size"],
    "order_issue": ["status_mystery_fee", "status_delivery_time", "status_payment_method", "status_quantity", "manage_upgrade", "manage_downgrade", "manage_create", "manage_cancel"],
    "account_access": ["recover_username", "recover_password", "reset_2fa"], "troubleshoot_site": ["credit_card", "shopping_cart", "search_results", "slow_speed"],
    "manage_account": ["status_service_added", "status_service_removed", "status_shipping_question", "status_credit_missing", "manage_change_address", "manage_change_name", "manage_change_phone", "manage_payment_method"],
    "purchase_dispute": ["bad_price_competitor", "bad_price_yesterday", "out_of_stock_general", "out_of_stock_one_item", "promo_code_invalid", "promo_code_out_of_date", "mistimed_billing_already_returned", "mistimed_billing_never_bought"],
    "shipping_issue": ["status", "manage", "missing", "cost"], "subscription_inquiry": ["status_active", "status_due_amount", "status_due_date", "manage_pay_bill", "manage_extension", "manage_dispute_bill"],
    "single_item_query": ["boots", "shirt", "jeans", "jacket"], "storewide_query": ["pricing", "membership", "timing", "policy"]}
def sub_of(x): return re.split(r"_(?:how|other)?_?\d+$|_\d+$", x["subflow"])[0]
def dialogues():
    """(record, [(speaker, text, button or None)], procedure of the case) for every dialogue."""
    G = {}
    for x in rows("select * from {%s} order by id" % ABCD):
        T = json.loads(x["turns"])
        if x["id"] == "guidelines":
            by = defaultdict(list)
            for (flow, _), v in T: by[flow.lower().replace(" ", "_").replace("-", "_")].append(v)
            G = {(f, s): v for f, ss in FLOWS.items() for s, v in zip(ss, by[f])}
    assert len(G) == 55
    for x in rows("select * from {%s} where id<>'guidelines' order by id" % ABCD): yield x, json.loads(x["turns"]), G.get((x["flow"], sub_of(x)))
BUTTON = {"pull-up-account": "Pull up Account", "verify-identity": "Verify Identity", "validate-purchase": "Validate Purchase", "enter-details": "Enter Details", "record-reason": "Record Reason", "ask-the-oracle": "Ask the Oracle (look up the state of the case in the system)", "update-order": "Update Order", "membership": "Membership Privileges (record the membership level)",
          "shipping-status": "Shipping Status", "log-out-in": "Log Out/In (have the customer log out and in again)", "offer-refund": "Offer Refund", "send-link": "Send Link", "update-account": "Update Account", "try-again": "Try Again", "subscription-status": "Subscription Status", "notify-team": "Notify Internal Team (hand the case to a manager or another team)", "promo-code": "Promo Code (create a code)",
          "make-purchase": "Make Purchase", "instructions": "Instructions (give the customer instructions)", "make-password": "Make Password", "search-faq": "Search FAQ (open the list of FAQ topics)", "select-faq": "Select FAQ Answer (pick the answer that fits)", "search-membership": "FAQ topic: membership", "search-pricing": "FAQ topic: pricing", "search-policy": "FAQ topic: store policy", "search-timing": "FAQ topic: opening times and timing",
          "search-boots": "FAQ topic: boots", "search-jeans": "FAQ topic: jeans", "search-jacket": "FAQ topic: jackets", "search-shirt": "FAQ topic: shirts"}
def played(x, T, P):
    """False where the buttons of the chat do not belong to the procedure of its case: the players then played another case."""
    b = {z for s, _x, z in T if s == "action" and z in BUTTON} - {"pull-up-account", "search-faq", "select-faq"}
    if x["flow"] in ("single_item_query", "storewide_query"): return b <= {"search-" + sub_of(x)}
    g = " ".join("[%s] %s %s" % (a["button"], a["text"], " ".join(a["more"])) for a in P).lower(); b = {BUTTON[z].split(" (")[0].lower() for z in b}
    return not b or sum(z in g for z in b) * 2 > len(b)
def steps(P):
    t = []
    for i, a in enumerate(P, 1): t.append("%d. [%s] %s %s" % (i, a["button"] or "no button", a["text"], " ".join(a["more"])))
    return clean("\n".join(t), 1900)
def talk(T, n): 
    t = "\n".join("(Agent pressed: %s)" % BUTTON[b].split(" (")[0] if s == "action" else "%s: %s" % (s.capitalize(), re.sub(r"<(\w+)>", lambda m: "[%s]" % m[1].replace("_", " "), scrub(x))) for s, x, b in T); return t if len(t) <= n else "[...]" + t[-n:].split("\n", 1)[-1]

@family("support_next_step", "help-desk", "choice", "publisher_field", "compute", "The agent works through the shop's procedure. Which button does the agent press next?", BUTTON,
        "The next button in the log of the chat tool. The chats are role plays: paid workers played the customer and the agent of a made-up shop, and the agents followed the procedure shown. The log after this point is withheld. Chats in which most buttons are not in the procedure of the case are left out.", [ABCD], decision="Take the next step under a written policy, or hand the case over")
def _():
    for x, T, P in dialogues():
        if not P or not played(x, T, P): continue
        for i, (s, t, b) in enumerate(T):
            if s != "action" or b not in BUTTON or not any(z[0] == "customer" for z in T[:i]): continue
            yield Cand("abcd:" + x["id"], "PROCEDURE FOR THIS KIND OF CASE\n%s\n\nCHAT SO FAR\n%s" % (steps(P), talk(T[:i], 1700)), b, None, "%s-%d" % (x["id"], i), ABCDURL, {"conversation": x["id"], "logged": t, "button": b, "case": x["subflow"]}, date="2021")

CASE = {"refund_initiate": "Wants a refund for a purchase", "refund_update": "Wants one more item added to a refund already started", "refund_status": "Asks how a refund already asked for is going", "return_stain": "Wants to return an item because it is stained", "return_color": "Wants to return an item because of its colour", "return_size": "Wants to return an item because of its size",
        "status_mystery_fee": "Does not recognise a fee on an order", "status_delivery_time": "Unsure of the delivery time of an order", "status_payment_method": "Asks about the payment method of an order", "status_quantity": "The number of items in an order looks wrong", "manage_upgrade": "Wants a faster or better shipping option for an order", "manage_downgrade": "Wants a cheaper, slower shipping option for an order", "manage_create": "Wants an item added to an order", "manage_cancel": "Wants an item or an order cancelled",
        "recover_username": "Forgot the username", "recover_password": "Forgot the password", "reset_2fa": "Lost the second sign-in factor or its code", "credit_card": "The site refuses the credit card", "shopping_cart": "The shopping cart does not update", "search_results": "The search on the site does not work", "slow_speed": "The site is slow",
        "status_service_added": "A service was added that the customer did not ask for", "status_service_removed": "A service was removed that the customer did not ask to remove", "status_shipping_question": "Asks to check or confirm the shipping details on the account", "status_credit_missing": "A promised credit is missing from the account", "manage_change_address": "Wants the address on the account changed", "manage_change_name": "Wants the name on the account changed", "manage_change_phone": "Wants the phone number on the account changed", "manage_payment_method": "Wants the payment method on the account changed",
        "bad_price_competitor": "Saw a lower price at another shop", "bad_price_yesterday": "The price was lower before", "out_of_stock_general": "Many items are out of stock", "out_of_stock_one_item": "One wanted item is out of stock", "promo_code_invalid": "A promo code is refused as invalid", "promo_code_out_of_date": "A promo code has expired", "mistimed_billing_already_returned": "Was billed for an item already returned", "mistimed_billing_never_bought": "Was billed for an item never bought",
        "missing": "Asks where an order or package is, or says it did not arrive", "manage": "Wants the date, address or items of a shipment changed", "cost": "The shipping cost looks wrong", "status_due_amount": "Asks how much is due on the subscription", "status_due_date": "Asks when the subscription payment is due", "manage_pay_bill": "Wants to pay the subscription bill", "manage_extension": "Wants more time to pay the subscription", "manage_dispute_bill": "Says the subscription bill is wrong",
        "boots": "Has a question about boots", "shirt": "Has a question about a shirt", "jeans": "Has a question about jeans", "jacket": "Has a question about a jacket", "pricing": "General question about prices", "membership": "General question about membership levels", "timing": "General question about when things happen (sales, opening, restocking)", "policy": "General question about the shop's policies"}
@family("support_case_type", "help-desk", "choice", "publisher_field", "classify", "What does this customer want? Choose the case under which the chat is filed.", CASE,
        "The case the customer's player was given before the chat (the scenario field). The chats are role plays: paid workers played the customer and the agent of a made-up shop. The agent's buttons are withheld. Chats in which most buttons are not in the procedure of the case are left out, because the players then played another case.", [ABCD], decision="Recognise what a customer wants")
def _():
    for x, T, P in dialogues():
        c = sub_of(x); c = "missing" if c in ("status", "status_questions") else c; t = []      # "where is it" and "it did not arrive" are one case to a reader
        for s, y, b in T:
            if s != "action": t.append((s, y, None))
        if c in CASE and P and played(x, T, P) and sum(z[0] == "customer" for z in t) >= 2: yield Cand("abcd:" + x["id"], clean(talk(t, 10 ** 6), 1300), c, None, x["id"], ABCDURL, {"flow": x["flow"], "subflow": x["subflow"]}, date="2021")

SE = "stack-exchange-dump-2024-04"; SEL = "The dump is under CC BY-SA 4.0; no open set of real help requests with recorded outcomes was found under a freer licence."
QUEUE = {"webapps": "Web apps: Gmail, Google Sheets, Facebook and other sites a person uses in the browser", "android": "Android phones and tablets", "apple": "Apple devices and software: Mac, iPhone, iPad", "sharepoint": "Microsoft SharePoint", "workplace": "Working life: bosses, colleagues, hiring, resigning", "travel": "Travel: visas, flights, trains, trips", "money": "Personal finance and money", "diy": "Home improvement and repair",
         "mechanics": "Car and motorcycle repair", "bicycles": "Bicycles", "cooking": "Cooking and food", "gardening": "Gardening and plants", "pets": "Pets", "parenting": "Raising children", "photo": "Photography and cameras", "graphicdesign": "Graphic design and design software", "webmasters": "Running a website: hosting, domains, search ranking", "law": "Legal questions", "softwarerecs": "Which software to choose for a purpose", "hardwarerecs": "Which hardware to choose for a purpose",
         "music": "Playing and writing music", "movies": "Films and television", "boardgames": "Board and card games", "fitness": "Exercise and training", "outdoors": "Hiking, camping and the outdoors", "genealogy": "Family history research", "ux": "Design of user interfaces", "networkengineering": "Business networks: routers, switches, protocols", "raspberrypi": "Raspberry Pi computers", "pm": "Project management", "expatriates": "Living abroad: residence, papers, taxes", "freelancing": "Freelance work: clients, contracts, rates",
         "writers": "Writing and publishing texts", "sound": "Sound recording and design", "ebooks": "E-books and e-readers", "homebrew": "Brewing beer and wine at home", "lifehacks": "Household tricks with things at hand", "crafts": "Arts and crafts", "interpersonal": "Getting along with other people", "wordpress": "Developing and running WordPress sites", "gaming": "Video games", "academia": "University life: papers, supervisors, applications"}
UNFIT = re.compile(r"(?i)\b(sex\w*|porn\w*|rap(?:e|es|ed|ing|ists?)|molest\w*|nud(?:e|es|ity)|erotic|suicid\w*|abus(?:e|ed|er|ive)|paedo\w*|pedo\w*|incest\w*|genital\w*|masturb\w*|prostitut\w*|escort)\b")
MARKS = re.compile(r"(?i)duplicate|migrated|\bclosed?\b[^.]{0,30}\bquestion|\b(?:stack ?(?:exchange|overflow)|super ?user|server ?fault|ask ?ubuntu|ask different|cross.?post\w*|off.?topic|on.?topic|(?:right|wrong|correct) (?:place|site|forum)|moderators?|down.?vot\w*|this (?:site|forum|stack|community))\b")
# Private people. named() finds a US census first name beside a census surname; people() also takes Mr, Mrs, Ms or Miss with a name, and a census first name before any capitalised word.
CAPS = re.compile(r"\b([A-Z][a-z]{2,})(?: [A-Z]\.)? ([A-Z][a-z'’-]{2,})\b"); MRS = re.compile(r"\b(?:Mr|Mrs|Ms|Miss)\.? (?!Speaker|Chair|President|Deputy|Vice|Secretary|Ambassador|Moderator|Coordinator|High|Under|Acting|Commissioner|Minister|Mayor|Justice)[A-Z][a-z'’-]+(?: [A-Z][a-z'’-]+)*")
PLAIN = set("alpha major spring summer nova prince royal alberta trent hong king queen lady junior forest may april june star sun long else era loan florida kenya china india".split())         # first names in the census list, but hardly ever in these texts
def people(t): return sorted({(a, c) for a, _b, c in named(t)} | {m.span() for m in MRS.finditer(t)} | {m.span() for m in CAPS.finditer(t) if m[1].lower() in lists()[0] - PLAIN and m[2].lower() not in AFTER})
KIN = r"(?:boss|manager|supervisor|advis[eo]r|co-?worker|colleague|teammate|employee|intern|client|customer|patient|friend|girlfriend|boyfriend|partner|wife|husband|son|daughter|kid|child|mother|father|mom|mum|dad|brother|sister|uncle|aunt|cousin|nephew|niece|grand\w+|neighbou?r|landlord|landlady|tenant|room-?mate|flat-?mate|teacher|professor|doctor|lawyer|ancestor|relative)"
OWN = re.compile(r"\b(?i:my|our|his|her|their)(?: [a-z-]+){0,2} (?i:" + KIN + r")s?,?(?: (?i:is|was|named|called|name is))* [A-Z][a-z]{2,}\b")          # "my colleague Name"
USER = re.compile(r"(?i)\b(?:thanks?|thank you|thx|credits?|kudos|answers?|answered|comment\w*|suggest\w*|mention\w*|pointed out|posted|poster|user|reply|replied|emailed|e-?mail|told me|talked to|spoke to|let's call|i am|i'm|" + KIN + r")\b")
KINSHIP = re.compile(r"(?i)\b(?:born|birth|baptis\w*|baptiz\w*|married|marriage|died|death|buried|burial|ancest\w*|grand\w+|(?:son|daughter|wife|husband|widow|child|children) of|surname|immigrat\w*|emigrat\w*|census)\b"); PAIR2 = re.compile(r"\b[A-Z][a-z]{2,} (?:[A-Z]\.? )?[A-Z][a-z]{2,}\b")
STAGE = {"movies", "music", "gaming", "boardgames", "writers"}           # here the people named are actors, characters, musicians and authors
QUOTED = re.compile(r"\b[Aa]s (?:[\w.]+ (?:and )?){0,2}~(?: and [\w.]+)?,? (?:\w+ )?(?:says|said|wrote|writes|notes|noted|states|stated|explain\w*|put)\b|~(?: and [\w.]+)? (?:is|are|was) (?:\w+ )?(?:right|correct|wrong)\b")          # "As Name says", "Name is right": often another user
OBSCURE = re.compile(r"(?i)\b(?:unpublished manuscript|contestants?|(?:not an?|never an?) (?:author|writer|public figure)|passed away|my late)\b")          # an amateur or a contestant is not a public figure
def private(x):
    """Does the post name someone who is not a public figure? Outside the five queues on films, music, games and writing, any likely full name is enough."""
    t = "\n".join((x["title"], x["body"], x["other_title"], x["other_body"])); M = named(t)
    if OWN.search(t) or x["site"] not in STAGE and (M or MRS.search(t)) or x["site"] == "genealogy" and (people(t) or KINSHIP.search(t) and PAIR2.search(t)): return True
    return any(USER.search(t[max(0, a - 45):a] + " ~ " + re.split(r"[.\n]", t[c:c + 30])[0]) or QUOTED.search(t[max(0, a - 25):a] + "~" + t[c:c + 40]) or OBSCURE.search(t[max(0, a - 120):c + 120]) for a, _b, c in M)
BYE = r"(?:thanks|thank you|thx|regards|cheers|sincerely|yours)"
SIGN = [re.compile(r"(?i)\n[^\n]{0,25}\b" + BYE + r"\b[^\n]{0,25}\n+(?!\[|[^\n]*:|edit|update)[^\n]{1,25}\s*$"), re.compile(r"(?i)\b" + BYE + r"[ a-z]{0,20}[,.!-]+ *\n?(?-i:[A-Z])[\w.]{0,14}(?: (?-i:[A-Z])\w{1,14})?[.!]?\s*$"),
        re.compile(r"(?i)\n[^\n]{0,25}\b" + BYE + r"\b[^\n]{0,12}\n+(?!edit|update)(?-i:[A-Z])\w{1,14}(?: (?-i:[A-Z])\w{1,14})?[.!]?(?=\n)")]
def unsigned(t):
    """The first name under a post, and the names of users it speaks to, are cut."""
    t = t or ""
    for s in SIGN: t = s.sub("", t)
    if len(re.findall(r"(?m)^ *[-~–—]", t)) == 1: t = re.sub(r"\n *[-~–—]+ ?[A-Z]\w{1,14}(?: [A-Z]\w+)?\s*$", "", t)       # "- Name", not the last point of a list
    return re.sub(r"(?<![\w.])@[A-Za-z][\w-]{1,25}", "[user]", t)
def se(kind):
    R = []
    for x in rows("select * from {%s} where kind='%s' order by site, id::bigint, other_id" % (SE, kind)):
        a = " ".join((x["title"], x["body"], x["other_title"], x["other_body"]))
        if not UNFIT.search(a) and not re.search(r"(?i)\bmy name is\b", a) and len(x["body"]) > 60:
            y = {**x, **{k: scrub(unsigned(x[k])) for k in ("title", "body", "other_title", "other_body")}}
            if not private(y): R.append(y)
    return R
def ask(x, n=1100): return "%s\n%s" % (x["title"], clean(x["body"], n))
def seurl(x): return "https://%s.stackexchange.com/questions/%s" % (x["site"], x["id"])
def posts(site, kind, o, P):
    """Option letter -> address of the post behind it. CC BY-SA asks for credit to every author shown. For the evidence only: the addresses give the answer away."""
    return {k: "https://%s.stackexchange.com/%s/%s" % (site, kind, P[v]) for k, v in o.items()}

@family("support_request_queue", "help-desk", "choice", "publisher_field", "classify", "Into which help queue does this request belong?", QUEUE,
        "The Stack Exchange site on which the request stands open with an accepted answer. " + SEL, [SE], natural={'academia': 0.0342, 'android': 0.0457, 'apple': 0.1008, 'bicycles': 0.0163, 'boardgames': 0.0108, 'cooking': 0.0213, 'crafts': 0.0018, 'diy': 0.066, 'ebooks': 0.0012, 'expatriates': 0.0061, 'fitness': 0.008, 'freelancing': 0.0016, 'gaming': 0.0787, 'gardening': 0.0139, 'genealogy': 0.0029, 'graphicdesign': 0.0284, 'hardwarerecs': 0.0034, 'homebrew': 0.0048, 'interpersonal': 0.0031, 'law': 0.0227, 'lifehacks': 0.0024, 'mechanics': 0.0213, 'money': 0.0303, 'movies': 0.0179, 'music': 0.0201, 'networkengineering': 0.013, 'outdoors': 0.0048, 'parenting': 0.0054, 'pets': 0.0065, 'photo': 0.021, 'pm': 0.005, 'raspberrypi': 0.0296, 'sharepoint': 0.08, 'softwarerecs': 0.0178, 'sound': 0.0078, 'travel': 0.0381, 'ux': 0.0255, 'webapps': 0.0265, 'webmasters': 0.0298, 'wordpress': 0.0904, 'workplace': 0.025, 'writers': 0.0099}, decision="Route a request to the right queue")
def _():
    for x in se("answered"):
        if not MARKS.search(ask(x)): yield Cand("%s:%s" % (x["site"], x["id"]), ask(x, 900), x["site"], None, "%s/%s" % (x["site"], x["id"]), seurl(x), {"site": x["site"], "tags": x["tags"], "accepted_answer": x["other_id"]}, date=str(x["settled"])[:10])

FROM = {**{k + ".stackexchange.com": v for k, v in QUEUE.items()}, "superuser.com": "Computer hardware and software for power users", "stackoverflow.com": "Programming", "serverfault.com": "Running servers and business IT", "askubuntu.com": "Ubuntu Linux", "programmers.stackexchange.com": "Software development methods", "softwareengineering.stackexchange.com": "Software development methods", "security.stackexchange.com": "Information security", "unix.stackexchange.com": "Unix and Linux", "electronics.stackexchange.com": "Electronics",
        "english.stackexchange.com": "The English language", "aviation.stackexchange.com": "Aviation", "politics.stackexchange.com": "Politics", "physics.stackexchange.com": "Physics", "gamedev.stackexchange.com": "Game development", "skeptics.stackexchange.com": "Checking doubtful claims", "arduino.stackexchange.com": "Arduino boards", "dba.stackexchange.com": "Databases", "history.stackexchange.com": "History", "math.stackexchange.com": "Mathematics", "biology.stackexchange.com": "Biology", "chemistry.stackexchange.com": "Chemistry", "philosophy.stackexchange.com": "Philosophy", "stats.stackexchange.com": "Statistics", "tex.stackexchange.com": "TeX and LaTeX"}
@family("support_request_moved", "help-desk", "choice", "later_record", "classify", "This request was posted in the wrong queue, and the staff moved it. To which queue did they move it?", {k: v for k, v in QUEUE.items() if k != "genealogy"},        # hardly any were moved there, and those tell of the poster's own family
        "The Stack Exchange site to which users with moderation rights moved the question, from the later migration record. Queue names are ours, one per site. " + SEL, [SE], balance=10.0, decision="Send a misrouted request to the right queue")
def _():
    for x in se("moved"):
        f = x["from_site"]
        if f in FROM and f != x["site"] + ".stackexchange.com" and not MARKS.search(ask(x)): yield Cand("%s:%s" % (x["site"], x["id"]), "Posted in the queue: %s\n\n%s" % (FROM[f], ask(x, 1000)), x["site"], None, "%s/%s" % (x["site"], x["id"]), seurl(x), {"moved_from": f, "moved_to": x["site"], "moved_on": x["settled"]}, date=str(x["settled"])[:10])

VERDICT = {"kept": "They kept it open, and the customer accepted an answer.", "rework": "They closed it until it is rewritten: it was unclear, or it asked too much at once.", "opinion": "They closed it as a matter of opinion: it cannot be settled by facts.", "off_topic": "They closed it as outside what this queue covers."}
WHY = {"102": "off_topic", "103": "rework", "104": "rework", "105": "opinion"}
@family("support_request_closed", "help-desk", "choice", "later_record", "forecast", "What did the experienced users who run this queue do with the request?", VERDICT,
        "The later closing record of the question on Stack Exchange, with its reason, or an accepted answer on a question that stayed open. The people who closed a question voted on it, so a different group could have decided otherwise. The text is the question as it stands in the dump, after any edits. " + SEL, [SE], natural={'kept': 0.9541, 'off_topic': 0.0261, 'rework': 0.0137, 'opinion': 0.0061}, decision="Answer a request as it stands, or send it back")
def _():
    for x in se("closed") + se("answered"):
        l = WHY[x["reason"]] if x["kind"] == "closed" else "kept"
        if not MARKS.search(ask(x)): yield Cand("%s:%s" % (x["site"], x["id"]), "Queue: %s\n\n%s" % (QUEUE[x["site"]], ask(x)), l, None, "%s/%s" % (x["site"], x["id"]), seurl(x), {"closing_reason": x["reason"] or "none", "settled": x["settled"]}, date=str(x["settled"])[:10])

def clusters(P):
    """Union-find over pairs -> group of each pair, so that no request sits in two splits."""
    up = {}
    def top(a):
        while up.setdefault(a, a) != a: up[a] = up[up[a]]; a = up[a]
        return a
    for a, b in P: up[max(top(a), top(b))] = min(top(a), top(b))
    return top
STOP = set("the a an and or of to in on for with is are was were be been i my me you your it its this that there have has had do does did can could would should will how what when where why which who not no if but so as at by from we our they their he she his her any some all more than then just also about into out up get got use using used one two like want need know".split())
def words(t): return {w for w in re.findall(r"[a-z][a-z0-9'-]{2,}", t.lower()) if w not in STOP}
@family("support_same_question", "help-desk", "choice", "later_record", "match", "The users who run this queue closed the new request as a duplicate of an earlier one. Which one?", {},
        "The later duplicate mark on Stack Exchange. The wrong options are earlier requests of the same queue to which other requests were closed as duplicates, chosen for the words they share with the new one. Requests linked to each other in any way are never offered together. " + SEL, [SE], decision="Find the earlier request that a new one repeats")
def _():
    D = se("duplicate"); top = clusters([((x["site"], x["id"]), (x["site"], x["other_id"])) for x in rows("select site, id, other_id from {%s} where kind in ('duplicate', 'related') order by site, id::bigint, other_id" % SE)]);        # all links, also those of posts that are left out
    O = defaultdict(dict)
    for x in D:
        if len(x["other_body"]) >= 60 and not MARKS.search(x["other_title"] + " " + x["other_body"]): O[x["site"]][x["other_id"]] = (x["other_title"], x["other_body"], words(x["other_title"] + " " + x["other_body"][:400]))
    cut = lambda o: clean(re.sub(r"\s+", " ", o[0] + " | " + o[1]), 260)
    for x in D:
        if x["other_id"] not in O[x["site"]] or MARKS.search(ask(x)) or re.search(r"(?i)\b(?:(?:this|other|similar|linked|related|previous|existing|my) (?:question|answer|post|thread)s?|already (?:asked|answered|read|seen))\b", x["body"]): continue
        g = top((x["site"], x["id"])); q = words(x["title"] + " " + x["body"]); near, seen = [], {g}
        for _s, i in sorted((-len(q & o[2]) / (8 + len(o[2])), i) for i, o in O[x["site"]].items()):
            if len(near) == 4: break
            if top((x["site"], i)) not in seen: seen.add(top((x["site"], i))); near.append(i)
        if len(near) < 4: continue
        P = {cut(O[x["site"]][i]): i for i in near + [x["other_id"]]}
        o, l = lettered(rng("same", x["site"], x["id"]), cut(O[x["site"]][x["other_id"]]), [cut(O[x["site"]][i]) for i in near])
        if len(o) == 5: yield Cand("%s:%s" % g, "New request in the queue: %s\n\n%s" % (QUEUE[x["site"]], ask(x, 900)), l, o, "%s/%s-%s" % (x["site"], x["id"], x["other_id"]), seurl(x), {"closed_as_duplicate_of": x["other_id"], "marked_on": x["settled"], "option_posts": posts(x["site"], "questions", o, P)}, date=str(x["settled"])[:10])

@family("support_reply_match", "help-desk", "choice", "later_record", "match", "Which of these stored replies answers the request?", {},
        "The answer that the person who asked marked as accepted. The wrong options are accepted answers to other requests on the same topic, chosen for the words they share with this one. " + SEL, [SE], decision="Pick the stored reply that answers a request")
def _():
    X = [x for x in se("answered") if len(x["other_body"]) > 120 and not MARKS.search(x["other_body"])]; by = defaultdict(list); W = {}
    cut = lambda t: clean(re.sub(r"\s+", " ", t), 330)
    for x in X:
        W[(x["site"], x["id"])] = (words(x["title"] + " " + x["body"]), words(x["other_body"][:330]))
        for t in x["tags"].split(): by[(x["site"], t)].append(x)
    for x in X:
        if MARKS.search(ask(x)): continue
        q = W[(x["site"], x["id"])][0]; pool = {y["id"]: y for t in x["tags"].split() for y in by[(x["site"], t)] if y["id"] != x["id"]}
        if len(pool) < 6: continue
        near = sorted(pool.values(), key=lambda y: (-len(q & W[(y["site"], y["id"])][1]) / (6 + len(W[(y["site"], y["id"])][1])), y["id"]))[:4]
        P = {cut(y["other_body"]): y["other_id"] for y in near + [x]}
        o, l = lettered(rng("reply", x["site"], x["id"]), cut(x["other_body"]), [cut(y["other_body"]) for y in near])
        if len(o) == 5: yield Cand("%s:%s" % (x["site"], x["id"]), ask(x, 900), l, o, "%s/%s" % (x["site"], x["id"]), seurl(x), {"accepted_answer": x["other_id"], "accepted_answer_written": x["settled"], "option_posts": posts(x["site"], "a", o, P)}, date=str(x["settled"])[:10])

# ------------------------------------------------------------------ registers and data entry
LEI = "gleif-lei-duplicates"; LEIURL = "https://search.gleif.org/#/record/"
PERSONAL = re.compile(r"(?i)settlement|will trust|famil|discretion|revocable|living trust|trust (?:dated|u|f)|estate|\b(?:mr|mrs|ms|miss|dr|sir|lady|lord|prof)\b|children|grantor|sipp|ssas|pension|retire|personal|\bgbr\b|erben|e\. ?k\.|testament|legacy|deceased|\bira\b|marital|bypass|nachlass|succession|individual|\bheirs?\b")
WILL = re.compile(r"(?i)\b(?:will|wills|testament\w*|deed|executors?|executrix|estate of|deceased|settlement|settlor|life policy|life interest|trustees? (?:of|for)|family trust|(?:revocable|irrevocable|living|discretionary|children'?s|grandchildren'?s|grantor|marital|bare|personal) (?:trust|pension|account)|superfund|sipp|nachlass|erven|h[ée]ritiers|herederos)\b")
def estate(n):
    """A will, a family trust or a bare personal name in the register. Firms, foundations and charities that carry a person's name are not meant."""
    return bool(WILL.search(n) or any(a <= 3 and len(n) - e <= 4 for a, _b, e in named(n)) or re.search(r"(?i)\btrust\b", n) and people(n.title()) and not re.search(r"(?i)charit|foundation|fund|portfolio|lifestyle|invest|lux|etf|bank", n))
def lei_rows(): return [x for x in rows("select * from {%s} order by lei, kind" % LEI) if not PERSONAL.search(x["name"] + " " + x["other_names"]) and not estate(x["name"])]
LEGAL = set("gmbh mbh ag kg co sa sas sarl srl spa sp zoo oo ltd limited llc llp lp plc inc incorporated corp corporation bv nv ab as aps oy oyj sl sicav fund funds fonds trust company the of and de la le du des et und partnership công ty tnhh ооо holding holdings investment investments".split())
flat = lambda s: re.sub(r"\W+", " ", s.lower()).strip()
def card(x): return "Name: %s\nPlace: %s %s, %s" % (x["name"], x["postcode"], x["city"], x["country"])
@family("merge_company_records", "registers-data-entry", "noul", "later_record", "match", "Are these two records of the same organisation, so that they should be merged?", {"yes": "Yes: same organisation, merge them.", "no": "No: two organisations, keep them apart."},
        "Yes: the issuer of legal entity identifiers later marked one of the two records as a duplicate and named the other as the one to keep. No: a record with a close name, nearly always in the same country, that has its own valid identifier and its own register number. Register numbers are withheld. Pairs whose names share no word are left out, because a change of name cannot be seen from the record. Records of family trusts and sole proprietors are left out, and most pairs with the same name on both sides are left out to keep the question open.", [LEI], balance=1.0, decision="Merge two records in a customer or supplier file, or keep them apart")
def _():
    R = lei_rows(); K = {x["lei"]: x for x in R if x["kind"] == "kept"}; O = {x["lei"]: x for x in R if x["kind"] in ("kept", "near") and x["status"] in ("ISSUED", "LAPSED") and x["number"]}; pairs = []; by = defaultdict(list)
    core = lambda x: {w for w in re.findall(r"[^\W_]{2,}", x["name"].lower()) if w not in LEGAL}; W = {k: core(x) for k, x in O.items()}; num_ = lambda x: re.sub(r"\W", "", x["number"].lower())
    for x in R:
        if x["kind"] == "duplicate" and x["successor"] in K: pairs.append((x, K[x["successor"]], "yes"))
        elif x["kind"] == "near" and x["near"] in K and x["lei"] in O: pairs.append((x, K[x["near"]], "no"))
    for k in sorted(O):
        for w in sorted(W[k]): by[O[k]["country"], w].append(k)
    for k in sorted(K):                                 # the closest other name among the valid records of the same country
        if k not in O: continue
        c = sorted({z for w in W[k] if len(by[O[k]["country"], w]) < 300 for z in by[O[k]["country"], w] if z > k}, key=lambda z: (-len(W[k] & W[z]) / len(W[k] | W[z]), z))[:1]
        if c and len(W[k] & W[c[0]]) * 2 > len(W[k] | W[c[0]]): pairs.append((O[c[0]], O[k], "no"))
    done = set()
    for a, b, l in pairs:
        if l == "no" and (not b["number"] or num_(a) == num_(b)) or (a["lei"], b["lei"]) in done or not core(a) & core(b): continue
        done.add((a["lei"], b["lei"]))
        if flat(a["name"]) == flat(b["name"]) and rng("same", a["lei"]).random() > .2: continue
        if min(len(flat(a["name"])), len(flat(b["name"]))) < 3: continue
        yield Cand("lei:" + b["lei"], "RECORD 1\n%s\n\nRECORD 2\n%s" % ((card(a), card(b)) if h("side", a["lei"]) % 2 else (card(b), card(a))), l, None, a["lei"] + "-" + b["lei"], LEIURL + a["lei"], {"record": a["lei"], "status": a["status"], "kept_record" if l == "yes" else "other_record": b["lei"], "register_numbers": [a["number"], b["number"]]}, date=str(a["updated"]))

def typo(r, v):
    """One typing slip in a field -> new value or None: two neighbours swapped, one key wrong, a character lost or typed twice."""
    ix = [i for i, c in enumerate(v) if c.isalnum()]
    if len(ix) < 4: return None
    for _ in range(20):
        i = r.choice(ix[1:]); c = v[i]; k = r.choice(["swap", "swap", "key", "key", "lost", "double"])
        if k == "swap" and i + 1 < len(v) and v[i + 1].isalnum() and v[i + 1] != c: n = v[:i] + v[i + 1] + c + v[i + 2:]
        elif k == "key" and c.isdigit(): n = v[:i] + r.choice([d for d in "0123456789" if d != c]) + v[i + 1:]
        elif k == "key" and c.isalpha() and c.isascii():
            m = {"a": "s", "s": "a", "e": "r", "r": "e", "i": "o", "o": "i", "n": "m", "m": "n", "t": "r", "l": "k", "u": "i", "c": "v", "d": "f", "g": "h", "h": "g", "b": "v", "p": "o", "v": "b", "k": "l", "f": "d"}.get(c.lower())
            if not m: continue
            n = v[:i] + (m.upper() if c.isupper() else m) + v[i + 1:]
        elif k == "lost" and not c.isdigit(): n = v[:i] + v[i + 1:]
        elif k == "double" and not c.isdigit(): n = v[:i] + c + v[i:]
        else: continue
        if n != v: return n
def day(d): y, m, z = d.split("-"); return "%d %s %s" % (int(z), MON[int(m) - 1], y)
@family("typed_record_check", "registers-data-entry", "noul", "injected_error", "verify", "Does the entry in the database hold the same facts as the source record? The order of the fields, capitals and the way dates are written do not matter.", {"yes": "Yes: every fact is the same.", "no": "No: at least one fact differs."},
        "A record of the legal entity identifier register. The database entry is made by code from the same record, with other field names, order, capitals and date style. In half of the items code then puts one typing slip into one field: two neighbours swapped, a wrong key, a character lost or doubled, or a date moved by a day, ten days or a month.", [LEI], numeric=True, balance=1.0, cap=16000, decision="Check a typed record against its source")
def _():
    for x in lei_rows():
        if not (x["number"] and x["postcode"] and x["city"] and str(x["renewal"]) and x["name"].isascii() and x["city"].isascii()) or len(x["name"]) > 90: continue
        r = rng("typed", x["lei"]); F = {"name": x["name"], "number": x["number"], "lei": x["lei"], "postcode": x["postcode"], "city": x["city"], "registered": str(x["first_registered"])[:10], "renewal": str(x["renewal"])[:10]}; G = dict(F); e = {}
        if r.random() < .5:
            for _try in range(12):
                k = r.choice(["name", "name", "number", "number", "lei", "postcode", "city", "renewal", "registered"])
                if k in ("renewal", "registered"):
                    d = datetime.date.fromisoformat(F[k]); n = r.choice([d + datetime.timedelta(r.choice([-10, -1, 1, 10])), d + datetime.timedelta(r.choice([-31, 31]))]).isoformat()
                else: n = typo(r, F[k])
                if n and flat(n) != flat(F[k]): break
            else: continue
            G[k] = n; e = {"field": k, "source": F[k], "typed": n}
        L = [("Company", G["name"].upper() if r.random() < .7 else G["name"]), ("Town", G["city"].upper() if r.random() < .5 else G["city"]), ("Post code", G["postcode"]), ("Reg. no.", G["number"]), ("LEI", G["lei"]), ("Renewal due", day(G["renewal"])), ("First registered", day(G["registered"]))]; r.shuffle(L)
        yield Cand("lei:" + x["lei"], "SOURCE RECORD\nLegal name: %s\nRegistration number: %s\nLEI: %s\nCity and postal code: %s, %s\nInitial registration date: %s\nNext renewal date: %s\n\nDATABASE ENTRY\n%s" % (F["name"], F["number"], F["lei"], F["city"], F["postcode"], F["registered"], F["renewal"], "\n".join("%s: %s" % z for z in L)), "no" if e else "yes", None, x["lei"], LEIURL + x["lei"], e or {"changed": "nothing"}, date=str(x["updated"]))

# ------------------------------------------------------------------ records, documents and forms
GOV = "gov-uk-publications"
KIND = {"news": "News: a press release or news story", "speech": "Speech or statement given outside Parliament by a minister, ambassador or official", "parliament": "Statement made to Parliament", "article": "Article or blog signed by a minister or official",
        "guidance": "Guidance: how to do something or keep to a rule", "form": "Form to fill in and send", "policy": "Policy paper: a plan, a strategy or the government's position on a matter", "consultation": "Consultation, with its outcome", "impact": "Impact assessment: the expected or measured effects of a law or project",
        "statistics": "Official statistics", "research": "Research or analysis report", "corporate": "Corporate report: the body's own annual report, accounts, plan or framework", "transparency": "Transparency data: the body's spending, staff, meetings, contracts or performance", "foi": "Answer to a freedom of information request",
        "correspondence": "Letter, circular or formal direction to named recipients", "decision": "Decision by a tribunal, regulator or inspector", "safety": "Safety alert about a medicine or medical device", "case_study": "Case study", "treaty": "International treaty", "service": "Assessment of a digital service against the service standard", "map": "Map"}
KIND_OF = {"press_release": "news", "news_story": "news", "speech": "speech", "written_statement": "parliament", "oral_statement": "parliament", "authored_article": "article", "guidance": "guidance", "form": "form", "policy_paper": "policy", "consultation_outcome": "consultation", "impact_assessment": "impact",
           "official_statistics": "statistics", "research": "research", "corporate_report": "corporate", "transparency": "transparency", "foi_release": "foi", "correspondence": "correspondence", "decision": "decision", "medical_safety_alert": "safety", "drug_safety_update": "safety", "case_study": "case_study", "international_treaty": "treaty", "service_standard_report": "service", "map": "map"}
KIND_COUNT = {'news_story': 51080, 'press_release': 46995, 'speech': 13658, 'written_statement': 2200, 'oral_statement': 961, 'authored_article': 573, 'guidance': 25537, 'form': 4886, 'policy_paper': 15480, 'consultation_outcome': 6428, 'impact_assessment': 1963, 'official_statistics': 23719, 'research': 18281, 'corporate_report': 15877, 'transparency': 22959, 'foi_release': 12371, 'correspondence': 7496, 'decision': 13320, 'medical_safety_alert': 1488, 'drug_safety_update': 872, 'case_study': 2064, 'international_treaty': 1752, 'service_standard_report': 509, 'map': 429}   # documents on GOV.UK by type, from its search API on 30 December 2026; the sample took 1,250 of each
KIND_SHARE = {k: round(sum(n for t, n in KIND_COUNT.items() if KIND_OF[t] == k) / sum(KIND_COUNT.values()), 4) for k in KIND}
def fit(t): return not UNFIT.search(t)
AGAINST = re.compile(r"(?i)misconduct panel|conduct panel|prohibition order|disqualified|bankruptcy restriction|insolvency practitioner sanction|public hearing decision|in the case of|\bsentenced|\bjailed|convicted|pleaded guilty|\bfined £|fraudster|inquest|employment tribunal|repatriat|obituar|forfeiture|sentence increase|director disqualification|banned (?:as|from acting|after)\b|found murdered|novichok|nerve agent|Salisbury (?:attack|poisoning)|authorised charges against|relating to the release of (?-i:[A-Z])|Lockerbie|(?-i:\b[A-Z][a-z]+-[A-Z][a-z]+) and update|dual national|(?:following the case|the family|the parents|the families|the detention|the imprisonment) of (?!(?:The|Lord|Lady|Sir|Dame|Highly|Military|Service|Armed|British|Northern|South|North)\b)(?-i:[A-Z][a-z'’-]+ [A-Z][a-z'’-]+)|(?-i:\bR v\.? [A-Z])|in memory of (?!the\b|those\b|all\b)|hostages? [^.]{0,30}(?-i:[A-Z][a-z]+ [A-Z][a-z]+)|child (?:abuse|trafficking)|Southport (?:attack|murder|inquiry)|(?-i:\bChild [A-Z]\b)|(?:murder|death|killing) of (?:(?:police )?constable |(?-i:[a-z]+) ){0,2}(?!(?:Her|His|HM|The|King|Queen|Prince|Jo Cox|Jamal|Osama|Colonel)\b)(?-i:[A-Z][a-z'’-]+ [A-Z][a-z'’-]+)|(?-i:(?<!Chief )\b(?:Rifleman|Fusilier|Corporal|Sapper|Trooper|Guardsman|Constable) [A-Z][a-z]+)|\b(?:\d\d?|two|three|four|five|six|seven|eight|nine|ten)[- ]year[- ]old (?:(?-i:[a-z]+) ){0,2}(?-i:[A-Z][a-z]+ [A-Z])|(?-i:\b[A-Z][a-z]+)(?: today)?, (?:the |an? )?\d\d?-year-old\b")
ROLE = re.compile(r"\b(?:(?i:minister\w*|secretary|chancellor|ambassador|commissioner\w*|chair\w*|chief|director\w*|president|governor|mayor|general|admiral|marshal|brigadier|inspector|envoy|representative|coordinator|professor|speech|statement|delivered|article|author\w*|written by|trustee\w*|board|appointed|reappointed|appointment\w*|adviser|consul|counsellor|head of|council\w*|committee|leader|premier|king|queen|prince|princess|judge|senator|foreword)|MPs?|MSP|MS|AM|Lord|Lady|Baroness|Sir|Dame|Rt Hon|KC|QC|Prof|HMA|CBE|OBE|MBE|CB|CMG|HM)\b")
HERO = re.compile(r"\b[Mm]eet [A-Z][a-z]+|\b[A-Z][a-z]+ [A-Z][a-z'’-]+,? (?:aged|says|who (?:is|was|has|lives|works)|explains|tells|shares|joined|lives|describes)\b|\b[A-Z][a-z]+, (?:the |a )?(?:co-?)?(?:founder|owner)|\b[A-Z][a-z]+[’']s story\b|\b(?:[Tt]he|[Aa]n?|it’s the) \d\d?-year-old\b")
HARM = re.compile(r"(?i)\b(?:forfeit\w*|criminal conviction|banned|barred|struck off|disciplin\w+|sanctioned|removed as|misappropriat\w*|misus\w+|arrested|charged with|offender|prosecut\w+|court|tribunal|fraud\w*|bankrupt\w*|liquidat\w+|wound up|disqualif\w*|penalt\w+|statutory inquiry|extradit\w+|dismiss\w+|unlawful\w*|breach\w*|died|killed|death|murder\w*|victim\w*|patient|prisoner|tribut\w+|widow\w*|injur\w+|accident|ill health|cancer)\b")
TOP = re.compile(r"\b(?:(?i:minister\w*|secretary|chancellor|ambassador|governor|commissioner|president|chief executive|chief inspector|professor|speech|statement|delivered|article by|foreword|written by|appointed|appointment|letter)|MPs?|MSP|Lord|Lady|Baroness|Sir|Dame|Rt Hon|HMA|QC|KC)\b")
def harmed(t, a, c):
    """A name near words of punishment, illness or death, without a clearly public title beside it. "Director" and "trustee" are not enough here."""
    return HARM.search(t[max(0, a - 130):a] + " ~ " + t[c:c + 130]) and not TOP.search(t[max(0, a - 70):a] + " ~ " + t[c:c + 50])
def official(t, kind):
    """False if the record is about one person's case, or names someone with no public role in the words around the name."""
    P = people(t); return not AGAINST.search(t) and not (kind == "case_study" and (P or HERO.search(t))) and all(ROLE.search(t[max(0, a - 90):a] + " ~ " + t[c:c + 90]) and not harmed(t, a, c) for a, c in P)
@family("document_kind", "records-documents", "choice", "publisher_field", "classify", "Under which document type should this document be filed?", KIND,
        "The content type under which the department filed the document on GOV.UK. Types that a reader cannot tell apart are merged (press release and news story; written and oral statement; medical safety alert and drug safety update) and six vague or self-evident types are left out.", [GOV], natural=KIND_SHARE, decision="File an incoming document under the right type")
def _():
    for x in rows("select * from {%s} order by id" % GOV):
        k = KIND_OF.get(x["type"])
        s = "Title: %s\nSummary: %s\nText: %s" % (x["title"], x["description"], clean(x["body"], 700))
        if k and len(x["description"] + x["body"]) > 80 and fit(x["title"] + x["description"] + x["body"]) and official(s, k): yield Cand("gov:" + x["id"], s, k, None, x["id"], "https://www.gov.uk" + x["id"], {"content_type": x["type"]}, date=str(x["date"])[:10])

TXS, WAS = "texas-retention-schedules", "washington-retention-schedules"
PLACE = {TXS: "Texas", WAS: "Washington State"}; RURL = {TXS: "https://www.tsl.texas.gov/slrm/rrs", WAS: "https://www.sos.wa.gov/archives/help-government-agencies/records-retention-schedules"}
def series():
    out = []
    for s in (TXS, WAS):
        for x in rows("select * from {%s} order by schedule, id, title" % s):
            x["place"], x["src"] = PLACE[s], s; x["key"] = "%s|%s|%s" % (s, x["schedule"], x["id"]); x["description"] = re.sub(r"\n?(?:Note|Excludes|Retention Note|Reference|See also)\b.*", "", x["description"], flags=re.S).strip()
            if not re.search(r"(?i)continued from|obsolete record", x["title"] + str(x["remarks"] if s == TXS else "")) and fit(x["title"] + x["description"]): out.append(x)
    return out
def desk(x): return "%s, schedule: %s%s" % (x["place"], x["schedule"], ", section: " + x["section"].capitalize() if x.get("section") else "")
SPAN = re.compile(r"(\d+) (year|month|week|day)s?\b", re.I)
@family("retention_period", "records-documents", "score", "publisher_field", "classify", "How long must the office keep these records before it may destroy them or hand them to the archives?", {"0": "1 year or less", "1": "2 or 3 years", "2": "4 or 5 years", "3": "6 to 8 years", "4": "9 to 20 years", "5": "More than 20 years", "6": "Permanently"},
        "The retention period in the published schedule of the state archives, sorted into bands by code. The period counts from the event in the schedule, such as the end of the year or the closing of the case. Series with two periods, with no fixed period or with a period tied to a person's age are left out.", [TXS, WAS], decision="Set how long a kind of record is kept")
def _():
    for x in series():
        m = set((int(n), u.lower()) for n, u in SPAN.findall(x["retention"])); perm = re.search(r"(?i)^permanent|retain permanently", x["retention"])
        if len(m) + bool(perm) != 1 or len(x["description"]) < 40 or SPAN.search(x["description"]) or re.search(r"(?i)of age|\bage\b|birth|majority", x["retention"]): continue
        if perm: k = 6
        else: n, u = m.pop(); y = n / {"year": 1, "month": 12, "week": 52, "day": 365}[u]; k = 0 if y <= 1 else 1 if y < 4 else 2 if y < 6 else 3 if y < 9 else 4 if y <= 20 else 5
        yield Cand("ser:%s" % NORM(x["title"]), "%s\nRecords series: %s\nWhat it holds: %s" % (desk(x), x["title"], clean(x["description"], 900)), str(k), None, x["key"], RURL[x["src"]], {"retention": x["retention"], "series": x["id"]})

RULE = re.compile(r"Retain for (\d+) (year|month)s? after ([^\n;,]+)\nthen\n(Destroy|Transfer to (?:Washington State )?Archives[^\n]*)\.?")
def later(d, n, u):
    m = d.month - 1 + n * (12 if u == "year" else 1); y = d.year + m // 12; m = m % 12 + 1
    return datetime.date(y, m, min(d.day, (datetime.date(y + m // 12, m % 12 + 1, 1) - datetime.timedelta(1)).day))
@family("record_disposal_due", "records-documents", "choice", "arithmetic", "compute", "The clerk goes through the storage room today. What does the retention rule say about this file?", {"keep": "Keep it: the retention period has not ended.", "destroy": "The period has ended: destroy it.", "archives": "The period has ended: send it to the State Archives."},
        "Worked out by code from a rule in the published schedules of the Washington State Archives. The dates of the file are made by code.", [WAS], numeric=True, cap=9000, decision="Destroy, transfer or keep a file")
def _():
    for x in series():
        m = RULE.fullmatch(x["retention"].strip()) if x["src"] == WAS else None
        if not m or re.search(r"(?i)\b(?:or|and|whichever|if|until|biennium|quarter|semester|academic|school|federal|life|no longer)\b|/", m[3]): continue
        n, u, ev = int(m[1]), m[2], m[3].strip()
        for i in range(3):
            r = rng("disposal", x["key"], i); today = datetime.date(2020, 1, 1) + datetime.timedelta(r.randrange(2500)); keep = r.random() < .42
            gap = datetime.timedelta(r.randrange(8, 150) if r.random() < .6 else r.randrange(150, 900)); due = today + gap if keep else today - gap
            e0 = later(due, -n, u); per = re.search(r"(?i)(calendar|fiscal) year|(month)$", ev); note = ""
            if per:
                e1 = e0; k = (per[1] or "month").lower(); end = datetime.date(e0.year, 12, 31) if k == "calendar" else datetime.date(e0.year + (e0.month > 6), 6, 30) if k == "fiscal" else later(e0.replace(day=1), 1, "month") - datetime.timedelta(1)
                due = later(end, n, u); keep = today <= due; F = [("Date of the last paper in the file", e1)]; note = "\nThe office's fiscal year ends on 30 June." if k == "fiscal" else ""
            else: F = [("File opened", e0 - datetime.timedelta(r.randrange(20, 900))), (ev[0].upper() + ev[1:], e0)]
            if abs((today - due).days) < 4 or e0 >= today: continue
            if (today - F[-1][1]).days > 90: F.append(("File last asked for", today - datetime.timedelta(r.randrange(10, min(700, (today - F[-1][1]).days - 1)))))
            yield Cand("ser:%s" % NORM(x["title"]), "Records series: %s\nRetention rule: %s\n%s%s\nToday: %s" % (x["title"], x["retention"].replace("\n", " ").rstrip(".") + ".", "\n".join("%s: %s" % (a, day(b.isoformat())) for a, b in F), note, day(today.isoformat())),
                       "keep" if keep else "destroy" if m[4] == "Destroy" else "archives", None, "%s#%d" % (x["key"], i), RURL[WAS], {"period_ends": due.isoformat(), "rule": x["retention"], "series": x["id"]})

CAD = "canada-dataset-descriptions"
def parts(t): return [s for s in re.split(r"(?<=[.!?])\s+(?=[A-ZÀ-Ý0-9«\"])", t) if s.strip()]
DIG = lambda t: Counter(re.findall(r"\d+", t))
INQUIRY = re.compile(r"(?i)lobb\w*ing act\b.{0,300}\bwhether\b|\binvestigat\w+ .{0,80}\bwhether M[rs]")
@family("translation_matches", "records-documents", "noul", "injected_error", "verify", "Is the French text a complete translation of the English text?", {"yes": "Yes: every sentence and every number has its counterpart.", "no": "No: a sentence is missing or comes from another text, or a number differs."},
        "English and French descriptions that Canadian federal departments published side by side. In half of the items code changed the French text: one sentence dropped, one sentence replaced by one from another description of the same department, or one number changed. Pairs whose sentence counts or numbers differ as published are left out; small differences in wording between the published texts remain.", [CAD], balance=1.0, decision="Check a translation before it is sent out")
def _():
    X = []; seen = Counter()
    for x in rows("select * from {%s} order by id" % CAD):
        if re.search(r"(?i)sexual|sex offen|\brape|child abuse|pornograph", x["en"]): continue
        x["id"] = str(x["id"]); x["en"], x["fr"] = (clean(re.sub(r"</?[a-z][^>]{0,80}>", " ", x[k])) for k in ("en", "fr")); e, f = parts(x["en"]), parts(x["fr"]); t = re.sub(r"\W+", " ", re.sub(r"\d+|\b[A-Z][\w'-]*", "", x["en"]))[:90]; seen[t] += 1
        if seen[t] <= 6 and len(e) == len(f) and 2 <= len(e) <= 10 and 120 < len(x["en"]) < 1400 and DIG(x["en"]) == DIG(x["fr"]) and .8 < len(x["fr"]) / len(x["en"]) < 1.7 and x["en"] != x["fr"] and len(words(x["en"]) & words(x["fr"])) < .5 * len(words(x["en"])) and all(.45 < len(b) / len(a) < 2.4 for a, b in zip(e, f)): X.append((x, e, f, t))
    org = defaultdict(list); alone = {x["id"] for x, _e, _f, _t in X if INQUIRY.search(x["en"]) or any(re.search(r"(?i)(?:contact:? |founders? )$", x["en"][max(0, a - 12):a]) or re.match(r" (?:is helping|started|founded|has an?)\b", x["en"][c:c + 14]) for a, c in people(x["en"]))}
    for x, e, f, t in X: org[x["org"]].append((x["id"], f))
    for x, e, f, t in X:
        r = rng("fr", x["id"]); g = list(f); ev = {}
        if r.random() < .5:
            k = r.choice(["drop", "swap", "number", "number"]); D = [i for i, s in enumerate(f) if NUM.search(s)]
            if k == "number" and not D: k = r.choice(["drop", "swap"])
            if k == "drop" and len(f) < 3: k = "swap"
            if k == "number":
                i = r.choice(D); z = swap_number(r, f[i], x["fr"])
                if not z: continue
                g[i] = z[0]; ev = {"change": k, "old": z[1], "new": z[2]}
            elif k == "drop": i = r.randrange(len(f)); ev = {"change": k, "old": g.pop(i)}
            else:
                i = r.randrange(len(f)); C = [(s, j) for j, F in r.sample(org[x["org"]], min(12, len(org[x["org"]]))) if j != x["id"] for s in F if .5 < len(s) / len(f[i]) < 2 and s not in f and len(words(s) & words(f[i])) < .4 * max(1, len(words(f[i])))]
                if not C: continue
                g[i], j = r.choice(C); ev = {"change": k, "old": f[i], "new": g[i], "new_from": "https://open.canada.ca/data/en/dataset/" + j}
        if x["id"] in alone or ev.get("new_from", "").rsplit("/", 1)[-1] in alone: continue        # names someone under investigation, a contact person or a founder
        yield Cand("tr:" + t, "ENGLISH\n%s\n\nFRENCH\n%s" % (" ".join(e), " ".join(g)), "no" if ev else "yes", None, x["id"], "https://open.canada.ca/data/en/dataset/" + x["id"], ev or {"changed": "nothing"}, date=str(x["date"])[:10])

TRAVEL = "canada-travel-expenses"; TURL = "https://open.canada.ca/data/en/dataset/009f9a49-c2d9-4d29-a6d4-1a228da335ce"
def trips(more=""):
    for x in rows("select * from {%s} where airfare is not null and other_transport is not null and lodging is not null and meals is not null and other_expenses is not null and total is not null %s order by owner_org, start_date, ref_number, title_en, total, destination_en" % (TRAVEL, more)):
        try: x["v"] = [round(float(x[k]), 2) for k in ("airfare", "other_transport", "lodging", "meals", "other_expenses", "total")]
        except ValueError: continue
        if min(x["v"]) >= 0: yield x
def formula(r, R):
    """A formula over the sheet, its value and typical wrong values, all worked out by code."""
    n = len(R) + 1; c = r.choice([0, 1, 2, 3]); C = "CDEF"[c]; V = lambda j: [x["v"][j] for x in R]; T = V(5); rg = lambda L: "%s2:%s%d" % (L, L, n); m2 = lambda v: "%.2f" % v; a = V(c); k = r.randrange(8)
    hit = [i for i in range(len(R)) if a[i] > 0]
    if k == 0: return '=SUMIF(%s,">0",%s)' % (rg(C), rg("H")), m2(sum(T[i] for i in hit)), [m2(sum(T)), m2(sum(a)), m2(sum(T[i] for i in hit[:-1])), m2(sum(T) - sum(T[i] for i in hit)), m2(sum(T[i] for i in hit[1:]))]
    if k == 1: q = r.choice([250, 500, 750, 1000, 1500, 2000]); z = sum(t > q for t in T); return '=COUNTIF(%s,">%d")' % (rg("H"), q), str(z), [str(v) for v in (z + 1, z - 1, len(R) - z, z + 2, z - 2, z + 3) if 0 <= v <= len(R)]
    if k == 2: return hit and ('=AVERAGEIF(%s,">0")' % rg(C), m2(sum(a) / len(hit)), [m2(sum(a) / len(R)), m2(sum(a)), m2(sum(T[i] for i in hit) / len(hit)), m2(sum(a) / (len(hit) + 1)), m2(sum(a) / max(1, len(hit) - 1))])
    if k == 3: b = max(range(len(R)), key=lambda i: T[i]); D = [x["place"] for x in R]; return T.count(T[b]) == 1 and ("=INDEX(%s,MATCH(MAX(%s),%s,0))" % (rg("B"), rg("H"), rg("H")), D[b], [D[i] for i in sorted(range(len(R)), key=lambda i: -T[i])[1:]])
    if k == 4:
        i = r.randrange(0, len(R) - 3); j = r.randrange(i + 2, len(R)); return "=SUM(H%d:H%d)" % (i + 2, j + 2), m2(sum(T[i:j + 1])), [m2(sum(T[i + 1:j + 1])), m2(sum(T[i:j])), m2(sum(T[i + 1:j + 2])), m2(sum(T[max(0, i - 1):j + 1])), m2(sum(T[max(0, i - 1):j]))]
    if k == 5: s = sorted(T, reverse=True); return len(set(s)) == len(s) and ("=LARGE(%s,2)" % rg("H"), m2(s[1]), [m2(s[0]), m2(s[2]), m2(s[-2]), m2(sorted(a)[-2]), m2(s[-1])])
    if k == 6: e = r.choice([z for z in range(4) if z != c]); E = "CDEF"[e]; b = V(e); z = sum(p > 0 and q == 0 for p, q in zip(a, b)); return '=COUNTIFS(%s,">0",%s,0)' % (rg(C), rg(E)), str(z), [str(v) for v in dict.fromkeys((sum(p > 0 for p in a), sum(q == 0 for q in b), sum(p == 0 and q > 0 for p, q in zip(a, b)), z + 1, z - 1, z + 2, z + 3)) if 0 <= v <= len(R)]
    w = Counter(x["place"] for x in R).most_common(1)[0]; D = [i for i, x in enumerate(R) if x["place"] == w[0]]
    return w[1] > 1 and w[1] < len(R) and ('=SUMIF(%s,"%s",%s)' % (rg("B"), w[0], rg("H")), m2(sum(T[i] for i in D)), [m2(sum(T[i] for i in D[:-1])), m2(sum(T[i] for i in D[1:])), m2(sum(T) - sum(T[i] for i in D)), m2(T[D[0]]), m2(sum(T)), m2(sum(a[i] for i in D))])
@family("spreadsheet_formula_result", "records-documents", "choice", "arithmetic", "compute", "What does the spreadsheet show in the cell with this formula?", {},
        "The formula and its result are worked out by code over real rows of the travel expenses that Canadian federal bodies publish. Wrong options are typical slips: a row too few or too many, the condition left out, or the wrong column.", [TRAVEL], numeric=True, cap=12000, decision="Check a formula in a sheet")
def _():
    B = []; H = "row | A: Start | B: Destination | C: Airfare | D: Other transport | E: Lodging | F: Meals | G: Other | H: Total"
    for x in itertools.chain(trips(), [None]):
        if x and (abs(sum(x["v"][:5]) - x["v"][5]) > .02 or not x["destination_en"] or not re.fullmatch(r"[A-Za-zÀ-ÿ .'-]{3,30}", x["destination_en"].split(",")[0].strip())): continue
        if x: x["place"] = x["destination_en"].split(",")[0].strip()
        n = 7 + rng("sheet", len(B) and B[0]["ref_number"] + B[0]["owner_org"] + str(B[0]["start_date"]) + str(B[0]["v"][5])).randrange(6)
        if B and (not x or len(B) >= n or B[0]["owner_org"] != x["owner_org"]):
            if len(B) >= 7:
                g = "%s|%s|%s|%s" % (B[0]["owner_org"], B[0]["ref_number"], str(B[0]["start_date"])[:10], B[0]["v"][5]); r = rng("formula", g); f = formula(r, B)
                if f and f[1] not in ("0", "0.00"):
                    w = [z for z in dict.fromkeys(f[2]) if z != f[1] and z != "0.00"][:4]
                    if len(w) >= 3: o, l = lettered(r, f[1], w); yield Cand("sheet:" + g, "%s\n%s\n\nCell J1: %s" % (H, "\n".join("%d | %s | %s | %s" % (i + 2, str(y["start_date"])[:10], y["place"], " | ".join("%.2f" % v for v in y["v"])) for i, y in enumerate(B)), f[0]), l, o, g, TURL, {"result": f[1]})
            B = []
        if x: B.append(x)

# ------------------------------------------------------------------ scheduling and travel
FRN = "federal-register-meeting-notices"
CLOCK = r"(?:\d{1,2}(?::\d\d)? ?(?:a\.?m\b\.?|p\.?m\b\.?)|(?:12(?::00)? )?noon\b)"
FULL = re.compile(r"\b(%s) (\d{1,2}), (\d{4})" % "|".join(MON)); RANGE = re.compile(r"(?i)(%s),?(?: \(?[A-Z]{2,3}T?\)?)? ?(?:to|until|through|till|-|–|—)(?: approximately| about)? ?(%s)" % (CLOCK, CLOCK)); WEEK = "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split()
PAIR = re.compile(r"\b(%s),? (%s) (\d{1,2}), (\d{4})" % ("|".join(WEEK), "|".join(MON)))
def minutes(t):
    if "noon" in t.lower(): return 720
    h_, m_ = re.match(r"(\d+)(?::(\d\d))?", t).groups(); return (int(h_) % 12 + (12 if "p" in t.lower() else 0)) * 60 + int(m_ or 0)
def hhmm(m): return "%d:%02d %s" % ((m // 60 - 1) % 12 + 1, m % 60, "p.m." if m // 60 % 24 >= 12 else "a.m.")
def notices(): return rows("select * from {%s} order by id" % FRN)
VENUE = r"(?i:\W+(?:[\w.]+ ){0,2}?(?:federal|building|bldg|center|centre|conference|campus|auditorium|hall|room|national|forest|memorial|house|hotel|old town|library|museum|courthouse|airport|state|space|laborator\w*|plaza|street|avenue|blvd|boulevard|road|drive)\b)"
HOST = re.compile(r"((?i:\b(?:host(?: name)?|leader(?:/host)?|contact(?:ing|ed)?(?: person)?|calling|e-?mail(?: to)?|register(?:ed|ing)? with|(?:sent|submitted|directed|addressed) to|manager|\(DFO\)|officer))[:,]? (?:(?:Mr|Ms|Mrs|Dr|Capt|CAPT)\.? )?)(?!(?:[A-Z][\w.]* )*(?:Coast|Guard|Council|Office|Committee|Department|Agency|Board|Staff|Service|Commission|Division|Bureau|Federal|Designated|Officer|Room)\b)((?:[A-Z][a-z'’-]+|[A-Z]\.)(?: (?:[A-Z]\.|de|la|del|van|von|[A-Z][A-Za-z'’-]+)){1,5})(?!" + VENUE + ")(?: or (?:[A-Z][a-z]+ [A-Z][A-Za-z'’-]+))?")
def when(x):
    """The date line of a notice, with [name] for contact people and hosts of calls. Buildings and forests keep their names."""
    t = HOST.sub(lambda m: m[1] + "[name]", clean(x["dates"] or ""))
    for a, _b, c in reversed(named(t)):
        if not re.match(VENUE, t[c:c + 45]) and not re.search(r"(?i)judges?:|\bthe $", t[max(0, a - 60):a]): t = t[:a] + "[name]" + t[c:]
    return t
def meeting(x):
    """A notice with one date and one time range, or one date and a start time only -> (date, start, end or None, text)."""
    t = when(x); D = FULL.findall(t)
    if len(D) != 1 or len(t) > 420: return None
    try: d = datetime.date(int(D[0][2]), MON.index(D[0][0]) + 1, int(D[0][1]))
    except ValueError: return None
    if any(WEEK[d.weekday()] != w for w in re.findall("|".join(WEEK), t)) or not 0 <= (d - datetime.date.fromisoformat(str(x["published"])[:10])).days < 400: return None
    C = re.findall("(?i)" + CLOCK, t); g = RANGE.search(t)
    if len(re.findall(r"\d{1,2}:\d\d", t)) > len(C) or re.search(r"\d{1,2}(?:-|–| to )\d{1,2}(?::\d\d)? ?[ap]\.?m", t): return None
    if len(C) == 2 and g:
        a, b = minutes(g[1]), minutes(g[2])
        return (d, a, b, t) if a < b else None
    if len(C) == 1 and not re.search(r"(?i)\b(?:until|till|by|before|no later|end\w*|adjourn\w*|conclu\w*|close\w*|approximately|about|hours?|minutes|noon to|deadline|comment\w*|submi\w*|received?|regist\w*|request\w*|nominat\w*|applica\w*|effective|rescheduled|cancel\w*|or earlier)\b", t): return d, minutes(C[0]), None, t
def longday(d): return "%s, %d %s %d" % (WEEK[d.weekday()], d.day, MON[d.month - 1], d.year)
def mtitle(x): return clean(x["title"], 220)
def clockface(k, m): return ("%d:%02d %s" % ((m // 60 - 1) % 12 + 1, m % 60, "PM" if m >= 720 else "AM"), "%02d:%02d" % (m // 60, m % 60), hhmm(m))[k]
@family("meeting_invite_check", "scheduling-travel", "choice", "injected_error", "verify", "Compare the calendar invitation with the meeting notice. Is the invitation right?", {"right": "All that the invitation says is in the notice.", "date": "The date in the invitation is wrong.", "start": "The start time in the invitation is wrong.", "end": "The end time or the length in the invitation is wrong.", "silent": "The invitation gives an end or a length that the notice does not state."},
        "Meeting notices of US federal agencies with one date and one start time, with or without an end time. Code wrote each invitation from the notice, in one of several layouts, and in most items changed one fact. Where the notice gives no end, code made one up in part of the items.", [FRN], cap=20000, balance=6.0, numeric=True, decision="Check a calendar entry against the notice")
def _():
    for x in notices():
        m = meeting(x)
        if not m or not re.search(r"(?i)meeting|hearing|workshop|conference|webinar|session", x["title"] + " " + m[3]) or MAIL.search(x["title"] + m[3]) or PHONE.search(x["title"] + " " + m[3]) or re.search(r"\d{3}-\d{4}\b|\[phone\]|://", m[3]): continue
        d, a, b, t = m; r = rng("invite", x["id"]); D = d; ev = {}
        if b is None:
            l = "silent" if r.random() < .15 else r.choice(["right", "date", "start"])        # few: words alone give this answer away
            if l == "silent": b = a + r.choice([60, 90, 120, 180, 240, 300, 360, 420, 480]); ev = {"made_up_end": hhmm(b)}
            if b and b >= 1320: continue
        else:
            l = "end" if r.random() < .2 else r.choice(["right", "date", "start"])
            if l != "end" and r.random() < .3: b = None
        if l == "date":                                    # never a weekend or, below, an odd hour that the notice does not have: that alone would give the error away
            z = [y for y in [d + datetime.timedelta(k) for k in (-7, -1, 1, 7, 10, -10)] + [later(d, k, "month") for k in (-1, 1)] if y.weekday() < 5 or d.weekday() > 4]
            D = r.choice(z); ev = {"right": d.isoformat(), "typed": D.isoformat()}
        elif l in ("start", "end"):
            o = a if l == "start" else b; z = [o + k for k in ([-60, 60] * 4 + [-120, 120] * 4 + [-30, 30] if o % 60 == 0 else [-60, 60, -120, 120, -30, 30]) if (480 <= o + k <= 1020 or not 480 <= o <= 1020) and (l == "end" and o + k > a or l == "start" and (b is None or o + k < b))]
            if not z: continue
            n = r.choice(z); ev = {"right": hhmm(o), "typed": hhmm(n)}        # half hours stay about as common as in the notices
            if l == "start": a = n
            else: b = n
        long = b - (o if l == "start" else a) if b else 0          # with a wrong start the length stays right, so that only one thing is wrong
        k = r.randrange(3); L = ["Date: " + (longday(D), D.isoformat(), "%s %d, %d" % (MON[D.month - 1][:3], D.day, D.year))[r.randrange(3)], "Start: " + clockface(k, a)]
        if b: L.append("End: " + clockface(k, b) if r.random() < .5 else "Length: %s" % " ".join(z for z in ("%d h" % (long // 60) if long >= 60 else "", "%d min" % (long % 60) if long % 60 else "") if z))
        else: L.append("End: not set")
        r.shuffle(L); N = "NOTICE (published %s)\n%s\nWhen: %s" % (day(str(x["published"])[:10]), mtitle(x), t); I = "CALENDAR INVITATION\nSubject: %s\n%s" % (mtitle(x)[:90], "\n".join(L))
        yield Cand("fr:" + x["id"], N + "\n\n" + I if r.random() < .5 else I + "\n\n" + N, l, None, x["id"], x["url"], ev or {"changed": "nothing"}, date=str(x["published"])[:10])

ZONES = [("E", "eastern", "America/New_York"), ("C", "central", "America/Chicago"), ("M", "mountain", "America/Denver"), ("P", "pacific", "America/Los_Angeles")]
CITY = {"London": "Europe/London", "Berlin": "Europe/Berlin", "Athens": "Europe/Athens", "Dubai": "Asia/Dubai", "New Delhi": "Asia/Kolkata", "Singapore": "Asia/Singapore", "Tokyo": "Asia/Tokyo", "Sydney": "Australia/Sydney", "Brisbane": "Australia/Brisbane", "Auckland": "Pacific/Auckland", "Johannesburg": "Africa/Johannesburg", "Nairobi": "Africa/Nairobi", "Phoenix": "America/Phoenix", "Honolulu": "Pacific/Honolulu", "Anchorage": "America/Anchorage", "Denver": "America/Denver", "Los Angeles": "America/Los_Angeles", "New York": "America/New_York"}
@family("meeting_local_time", "scheduling-travel", "choice", "arithmetic", "compute", "A colleague abroad or in another time zone joins this meeting by phone. When does it start on the colleague's clock?", {},
        "The date, start time and time zone in the notice of a US federal agency, converted by code with the time zone rules of the IANA database (Python zoneinfo). Wrong options are typical slips: one hour off, the wrong direction, the wrong day, or the end time. Notices that name standard time in summer, or daylight time in winter, are left out.", [FRN], numeric=True, cap=9000, decision="Put a meeting into a calendar in another time zone")
def _():
    for x in notices():
        m = meeting(x)
        if not m or m[2] is None: continue
        d, a, b, t = m; g = RANGE.search(t); s = t[g.end():g.end() + 30] if g else ""
        z = re.match(r"(?i)[ ,.;(]*(?:(eastern|central|mountain|pacific)( standard| daylight| daylight savings)?( time)?\b|([ECMP])\.?([SD])?\.?T\b)", s)
        if not z: continue
        k = (z[1] or z[4]).upper()[0]; tz = zoneinfo.ZoneInfo(next(c for q, _n, c in ZONES if q == k)); st = datetime.datetime(d.year, d.month, d.day, a // 60, a % 60, tzinfo=tz); dst = bool(st.dst()); said = (z[2] or "").strip().lower()[:1] or (z[5] or "").lower()
        if said and (said == "d") != dst: continue
        r = rng("clock", x["id"])
        for c in r.sample(sorted(c for c in CITY if CITY[c] != tz.key), 2):
            there = zoneinfo.ZoneInfo(CITY[c]); L = st.astimezone(there); off = L.utcoffset() - st.utcoffset(); base = L.replace(tzinfo=None); H = datetime.timedelta(hours=1); f = lambda q: "%s, %02d:%02d" % (longday(q.date()), q.hour, q.minute)
            if not off: continue
            w = [base + H, base - H, st.replace(tzinfo=None) - off, base + datetime.timedelta(1) * (1 if off < 0 * H or base.date() == d else -1), base + datetime.timedelta(minutes=b - a)]; r.shuffle(w)
            o, l = lettered(r, f(base), [q for q in dict.fromkeys(f(q) for q in w) if q != f(base)][:4])
            if len(o) == 5: yield Cand("fr:" + x["id"], "%s\nWhen: %s\nThe colleague is in: %s" % (mtitle(x), t, c), l, o, "%s#%s" % (x["id"], c), x["url"], {"start": st.isoformat(), "local": L.isoformat()}, date=str(x["published"])[:10])

@family("real_meeting_weekday", "scheduling-travel", "noul", "arithmetic", "verify", "Does every weekday in this published notice fit its date?", {"yes": "Yes: each weekday is right for its date.", "no": "No: at least one weekday does not fall on its date."},
        "Meeting notices as US federal agencies published them. Code compared each weekday with the calendar. The wrong pairs are the agencies' own slips, in the weekday, the day, the month or the year; each is paired with a notice that is right.", [FRN], numeric=True, balance=1.0, real=True, decision="Catch a wrong date before people travel")
def _():
    for x in notices():
        t = when(x); P = PAIR.findall(t); bad = []
        if not P or len(t) > 900 or len(P) != len(re.findall("|".join(WEEK), t)) or MAIL.search(t) or PHONE.search(t): continue
        for w, mo, d, y in P:
            try: z = WEEK[datetime.date(int(y), MON.index(mo) + 1, int(d)).weekday()]
            except ValueError: z = "no such date"
            if z != w: bad.append("%s, %s %s, %s is %s" % (w, mo, d, y, z))
        if bad or rng("weekday", x["id"]).random() < .025: yield Cand("fr:" + x["id"], "%s\nPublished: %s\nWhen: %s" % (mtitle(x), str(x["published"])[:10], t), "no" if bad else "yes", None, x["id"], x["url"], {"wrong": bad}, date=str(x["published"])[:10])

def unnamed(x):
    """True if a person's name stands where the post should be, or the purpose names someone without a public role beside the name."""
    a, b = x["title_en"].strip(), clean(x["purpose_en"] or "", 160); m = re.fullmatch(r"[A-Z][\w'-]+, ([A-Z][a-z]+)", a)
    return any(i == 0 for i, _j in people(a)) or bool(m and m[1].lower() in lists()[0]) or not all(ROLE.search(b[max(0, i - 60):i] + " ~ " + b[j:j + 60]) for i, j in people(b))
@family("real_travel_claim_total", "scheduling-travel", "noul", "arithmetic", "compute", "Do the parts of this published travel claim add up to its total?", {"yes": "Yes: the parts add up to the total.", "no": "No: the total differs from the sum of the parts."},
        "Travel expenses exactly as Canadian federal bodies published them. Code added the parts. The claims that are off by five dollars or more are the publishers' own errors; each is paired with a claim that adds up. Smaller gaps are left out, because many bodies round each part to whole dollars.", [TRAVEL], numeric=True, balance=1.0, real=True, decision="Accept or return an expense claim")
def _():
    for x in trips():
        gap = round(sum(x["v"][:5]) - x["v"][5], 2)
        if .02 < abs(gap) < 5 or not x["v"][5] or not x["title_en"] or unnamed(x): continue
        g = "%s|%s|%s|%s|%s" % (x["owner_org"], x["ref_number"], str(x["start_date"])[:10], x["title_en"], x["v"][5])
        if abs(gap) < 1 and rng("claim", g).random() > .01: continue
        yield Cand("claim:" + g, "%s, %s\nTraveller's post: %s\nPurpose: %s\nDates: %s to %s\nDestination: %s\n\nAirfare: %.2f\nOther transport: %.2f\nLodging: %.2f\nMeals and incidentals: %.2f\nOther expenses: %.2f\nTotal: %.2f" % (x["owner"], x["ref_number"], x["title_en"], clean(x["purpose_en"] or "", 160), str(x["start_date"])[:10], str(x["end_date"])[:10], x["destination_en"], *x["v"]), "no" if abs(gap) >= 5 else "yes", None, g, TURL, {"gap": gap}, date=str(x["end_date"])[:10] if re.match(r"20[012]\d", str(x["end_date"])) else None)

GSA = "gsa-per-diem-rates"
@family("per_diem_total", "scheduling-travel", "choice", "arithmetic", "compute", "What is the most that the traveller can claim for lodging, meals and incidentals on this trip?", {},
        "Worked out by code from the published rates of the US General Services Administration for the place and fiscal year, with 75 percent of the meals rate on the first and the last day. The trips are made by code. Wrong options are typical slips: full meals on travel days, one night too many or too few, or one season's rate for all nights.", [GSA], numeric=True, cap=9000, decision="Check a travel claim against the per diem rates")
def _():
    P = defaultdict(list)
    for x in rows("select * from {%s} order by fiscal_year, state, destination, county, begin" % GSA):
        if not x["standard"]: P[x["fiscal_year"], x["state"], x["destination"], x["county"]].append(x)
    for (fy, st, pl, co), S_ in P.items():
        y0, y1 = datetime.date(fy - 1, 10, 1), datetime.date(fy, 9, 30); T = [(datetime.date.fromisoformat(x["begin"]) if x["begin"] else y0, datetime.date.fromisoformat(x["end"]) if x["end"] else y1, float(x["lodging"]), float(x["mie"])) for x in S_]
        if T[0][0] != y0 or T[-1][1] < y1 or any(a[1] + datetime.timedelta(1) != b[0] and a[1] + datetime.timedelta(2) != b[0] for a, b in zip(T, T[1:])) or len({t[3] for t in T}) > 1: continue
        for i in range(4 if len(T) > 1 else 1):
            r = rng("perdiem", fy, st, pl, co, i); n = r.randrange(2, 9)
            if len(T) > 1 and r.random() < .7: a = r.choice(T[1:])[0] - datetime.timedelta(r.randrange(1, n))
            else: a = y0 + datetime.timedelta(r.randrange(350))
            rate = lambda d: next((t[2] for t in T if t[0] <= d <= t[1]), None); N = [a + datetime.timedelta(k) for k in range(n)]; L = [rate(d) for d in N]; b = a + datetime.timedelta(n); mie = T[0][3]
            if None in L or a < y0 or b > y1 or any(datetime.date(d.year, 2, 28) < d < datetime.date(d.year, 3, 1) for d in N): continue
            f = lambda lod, meals: "$%s" % format(round(lod + meals, 2), ",.2f"); ok = mie * (n - 1) + 1.5 * mie; right = f(sum(L), ok)
            w = [f(sum(L), mie * (n + 1)), f(sum(L) + L[-1], ok), f(sum(L[:-1]), ok), f(sum(L), mie * n), f(L[0] * n, ok), f(L[-1] * n, ok)]; r.shuffle(w)
            w = [z for z in dict.fromkeys(w) if z != right][:4]
            if len(w) < 4: continue
            o, l = lettered(r, right, w)
            yield Cand("gsa:%s|%s" % (st, pl), "Per diem rates, fiscal year %d: %s, %s (%s)\n%s\nMeals and incidentals: $%g a day\n\nRules: lodging is paid for each night up to the rate that applies on that night. On the first and the last day of travel, 75 percent of the meals and incidentals rate is paid.\n\nTrip: arrives %s, leaves %s. The hotel charged more than the maximum rate each night. Taxes are claimed apart." % (fy, pl, st, co, "\n".join("Lodging, %s to %s: $%g a night" % (day(t[0].isoformat()), day(t[1].isoformat()), t[2]) for t in T), mie, day(a.isoformat()), day(b.isoformat())),
                       l, o, "%s|%s|%s|%s#%d" % (fy, st, pl, co, i), "https://www.gsa.gov/travel/per-diem-rates/per-diem-rate-files", {"nights": L, "meals": ok})
