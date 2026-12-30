"""Manufacturing and product safety: unsafe products and recalls, product rules, aircraft part defects, chemical hazard classes, quality control and production planning."""
import csv, datetime as dt, hashlib, html, io, json, math, os, re, urllib.parse, zipfile
from collections import Counter, defaultdict
from ..core import *
from ..families.util import rows, YN
from ..private import lists as name_lists, named
from ..sources import sector, source

sector("manufacturing", "Manufacturing & product safety", ["31-33 without 3254, 3391, 311 and 312"], "Unsafe products and recalls, product rules and energy labels, aircraft part defects, chemical hazard classes, quality control and production planning.", {
    "unsafe-products": "Unsafe products & recalls",
    "product-rules": "Product rules & labels",
    "aircraft-parts": "Aircraft part defects",
    "chemical-hazards": "Chemical hazard classes",
    "quality-control": "Quality control & testing",
    "production-planning": "Production & industry codes",
})
USG = "US government work"
def sentences(t):
    """As in core, but a number at the end of a sentence stays: core takes it for the number of a list."""
    return [re.sub(r"(?<=[.;:])\s+\(?\d{1,2}[.)]$", "", s.strip()) for s in re.split(r"(?<=[a-z0-9)%][.;])\s+(?=[A-Z(])", re.sub(r"\s+", " ", t)) if s.strip()]

# ------------------------------------------------------------------ sources
SDR = "https://sdrs.faa.gov/Query.aspx"; SDP = "ctl00$pageContentPlaceHolder$"
def sdr_form(page):
    """The fields of the public query form as a browser would send them back, and the record boxes of the aircraft in the sample."""
    F, box = {}, []
    for t in re.findall(r"<input[^>]*>", page):
        a = {k.lower(): html.unescape(v) for k, v in re.findall(r'([\w-]+)="([^"]*)"', t)}
        if a.get("name") and a.get("type") in ("hidden", "text"): F[a["name"]] = a.get("value", "")
    for z in re.findall(r"<tr[^>]*>(.*?)</tr>", page, re.S):
        n = re.search(r'name="([^"]*cbSelected)"', z); c = [bare_text(x) for x in re.findall(r"<td[^>]*>(.*?)</td>", z, re.S)]
        if n and len(c) > 4 and h("sdr-sample", c[4] or c[1]) % 100 < SDR_SHARE: box.append(html.unescape(n.group(1)))
    return F, box
def bare_text(s): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).replace("\xa0", " ").strip()
SDK = {"OperatorControlNumber": "id", "DifficultyDate": "date", "SubmissionDate": "submitted", "SDRType": "kind", "JASCCode": "jasc", "NatureOfConditionA": "nature", "PrecautionaryProcedureA": "precaution", "StageOfOperationCode": "stage", "HowDiscoveredCode": "found", "AircraftMake": "make", "AircraftModel": "model",
       "AircraftTotalTime": "hours", "AircraftTotalCycles": "cycles", "EngineMake": "engine_make", "EngineModel": "engine_model", "PartName": "part", "PartNumber": "part_number", "PartCondition": "condition", "PartLocation": "location", "ComponentName": "component", "CrackLength": "crack", "CorrosionLevel": "corrosion", "Discrepancy": "text"}
SDR_FROM, SDR_TO, SDR_SHARE = dt.date(2025, 1, 1), dt.date(2026, 12, 15), 40
@source("faa-service-difficulty-reports", "manufacturing", "US Federal Aviation Administration", USG, "https://sdrs.faa.gov/FAQ.aspx", "https://sdrs.faa.gov/", "One query per day of the public query page and its Download button, for a fixed random 40% of the aircraft. Registration numbers are not kept, and serial numbers are kept only as a hash that links reports on one aircraft.")
def _(get):
    get.pause = .25; r = get.open(SDR); ck = {"Cookie": "; ".join(c.split(";")[0] for c in r.headers.get_all("Set-Cookie") or [])}; F0, _b = sdr_form(r.read().decode("utf-8", "replace"))
    post = lambda F: get.open(SDR, data=urllib.parse.urlencode(F).encode(), headers=ck, timeout=60).read().decode("utf-8", "replace")
    def day(d):
        q = "%02d/%02d/%d" % (d.month, d.day, d.year); F, box = sdr_form(post({**F0, SDP + "tbDifficultyDateFrom": q, SDP + "tbDifficultyDateTo": q, SDP + "btnQuery": "Run Query"})); out = []
        for i in range(0, len(box), 60):                # small exports: the server needs about 0.1 second per record
            t = post({**F, **{b: "on" for b in box[i:i + 60]}, SDP + "btnDownload": "Download"}); H = [bare_text(x) for x in re.findall(r"<th[^>]*>(.*?)</th>", t, re.S)]
            for z in re.findall(r"<tr[^>]*>(.*?)</tr>", t, re.S):
                c = [bare_text(x) for x in re.findall(r"<td[^>]*>(.*?)</td>", z, re.S)]
                if len(c) != len(H): continue
                x = dict(zip(H, c)); sn = x.get("AircraftSerialNumber", "")
                out.append({**{v: x.get(k, "") for k, v in SDK.items()}, "aircraft": hashlib.sha256(("%s|%s" % (x.get("AircraftMake"), sn)).encode()).hexdigest()[:16] if sn else ""})
        return out
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(2) as ex:
        for out in ex.map(day, [SDR_FROM + dt.timedelta(i) for i in range((SDR_TO - SDR_FROM).days + 1)]): yield from out

@source("cpsc-recalls", "manufacturing", "US Consumer Product Safety Commission", USG, "https://www.saferproducts.gov/RestWebServices/Recall", "https://www.saferproducts.gov/RestWebServices/Recall?format=json&RecallNumber=24001", "The Commission's public recall service. Contact lines are not kept.")
def _(get):
    J = lambda x, k, f="Name": [clean(y.get(f)) for y in x.get(k) or [] if y.get(f)]
    for x in get.json("https://www.saferproducts.gov/RestWebServices/Recall?format=json&RecallDateStart=1970-01-01"):
        P = x["Products"] or [{}]
        yield {"id": str(x["RecallID"]), "number": x["RecallNumber"], "date": (x["RecallDate"] or "")[:10], "title": clean(x["Title"]), "url": x["URL"], "description": clean(x["Description"]), "product": "; ".join(J(x, "Products"))[:400], "type": P[0].get("Type") or "", "units": clean(P[0].get("NumberOfUnits")),
               "injuries": " ".join(J(x, "Injuries")), "sold": " ".join(J(x, "Retailers") or J(x, "Distributors")), "countries": J(x, "ManufacturerCountries", "Country"), "upcs": J(x, "ProductUPCs", "UPC"), "hazard": " ".join(J(x, "Hazards")), "remedy": " ".join(J(x, "Remedies")), "options": J(x, "RemedyOptions", "Option")}

SG = "https://ec.europa.eu/safety-gate-alerts/api/download/weeklyReport/list/xml/en"
@source("ec-safety-gate-alerts", "manufacturing", "European Commission, Directorate-General for Justice and Consumers", "CC BY 4.0, changes made", "https://commission.europa.eu/legal-notice_en", "https://ec.europa.eu/safety-gate-alerts/screen/webReport", "The weekly reports of Safety Gate, the EU's alert system for dangerous products other than food, as the Commission publishes them in XML: all reports from January 2018 on.")
def _(get):
    get.pause = 1; W = [re.search(r"<publicationDate>\d\d/\d\d/(\d{4})<.*?<URL>([^<]+)", x, re.S).groups() for x in re.findall(r"<weeklyReport>.*?</weeklyReport>", get.text(SG), re.S)]
    K = {"number": "caseNumber", "url": "reference", "date": "publicationDate", "level": "level", "users": "type", "country": "notifyingCountry", "origin": "countryOfOrigin", "risk": "riskType", "category": "category", "product": "product", "name": "name", "brand": "brand", "model": "type_numberOfModel", "barcode": "barcode", "description": "description", "defect": "danger", "measures": "measures"}
    def week(u):
        out = []
        for n in re.findall(r"<notifications .*?</notifications>", get.text(html.unescape(u)), re.S):
            F = {}
            for k, t in K.items():
                m = re.search(r"<%s>(?:<!\[CDATA\[(.*?)\]\]>|([^<]*))</%s>" % (t, t), n, re.S); F[k] = ((m.group(1) if m.group(1) is not None else html.unescape(m.group(2))) if m else "").strip()
            d = F["date"].split("-"); F["date"] = "-".join(reversed(d)) if len(d) == 3 else ""; out.append(F)
        return out
    from concurrent.futures import ThreadPoolExecutor
    seen = set()
    with ThreadPoolExecutor(2) as ex:
        for out in ex.map(week, [u for y, u in W if int(y) >= 2018]):
            for x in out:
                if x["number"] not in seen: seen.add(x["number"]); yield x

@source("uk-opss-product-safety", "manufacturing", "UK Office for Product Safety and Standards", "Open Government Licence v3.0", "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/", "https://www.gov.uk/product-safety-alerts-reports-recalls")
def _(get):
    s = 0
    while True:
        R = get.json("https://www.gov.uk/api/search.json?filter_format=product_safety_alert_report_recall&count=500&start=%d&order=public_timestamp&fields=title,link,public_timestamp,product_category,product_risk_level,product_alert_type,product_measure_type,indexable_content" % s)["results"]; s += 500
        for x in R: yield {"link": x["link"], "title": x["title"], "date": (x.get("public_timestamp") or "")[:10], "category": x.get("product_category") or "", "level": x.get("product_risk_level") or "", "kind": x.get("product_alert_type") or "", "measures": x.get("product_measure_type") or [], "text": clean(x.get("indexable_content"))[:6000]}
        if len(R) < 500: return

CLP_NEW = "02008R1272-20250201"
@source("eu-clp-annex-vi", "manufacturing", "Publications Office of the European Union (CELLAR)", "CC BY 4.0, changes made", "https://op.europa.eu/en/web/about-us/legal-notices/publications-office-of-the-european-union-copyright", "https://eur-lex.europa.eu/eli/reg/2008/1272/oj", "Table of harmonised classifications in Annex VI of Regulation (EC) No 1272/2008: as consolidated on 1 February 2025.")
def _(get):
    for v in (CLP_NEW,):
        b = get.text("https://publications.europa.eu/resource/celex/" + v, headers={"Accept": "application/xhtml+xml", "Accept-Language": "en"})
        i = b.find("Harmonised classification and labelling for certain hazardous substances"); seen = set()
        for z in re.findall(r"<tr[^>]*>(.*?)</tr>", b[i:], re.S):
            c = [bare_text(x) for x in re.findall(r"<td[^>]*>(.*?)</td>", z, re.S)]
            if len(c) == 11 and re.fullmatch(r"\d{3}-\d{3}-\d{2}-[\dX]", c[0]) and c[0] not in seen:       # the first table is the one with the new classes
                seen.add(c[0]); yield dict(zip(("index", "name", "ec", "cas", "classes", "statements", "label", "label_statements", "extra", "limits", "notes"), c), version=v)

def sheet(p):
    """The rows of the first sheet of a workbook, without an Excel library."""
    z = zipfile.ZipFile(p); ss = [html.unescape("".join(re.findall(r"<t[^>]*>([^<]*)</t>", x))) for x in re.findall(r"<si>(.*?)</si>", z.read("xl/sharedStrings.xml").decode(), re.S)]
    for r in re.findall(r"<row[^>]*>(.*?)</row>", z.read("xl/worksheets/sheet1.xml").decode(), re.S): yield [ss[int(v)] if 't="s"' in a else v for a, v in re.findall(r"<c ([^>]*)>(?:<f>.*?</f>)?<v>([^<]*)</v>", r)]
@source("census-naics-index", "manufacturing", "US Census Bureau", USG, "https://www.census.gov/about/policies/open-gov/open-data.html", "https://www.census.gov/naics/")
def _(get):
    get.pause = 3; T = {c[1].strip(): c[2].strip() for c in sheet(get.file("https://www.census.gov/naics/2022NAICS/2-6%20digit_2022_Codes.xlsx", "codes.xlsx")) if len(c) > 2}
    for r in sheet(get.file("https://www.census.gov/naics/2022NAICS/2022_NAICS_Index_File.xlsx", "index.xlsx")):
        if len(r) > 1 and r[0][:2] in ("31", "32", "33"): yield {"code": r[0], "entry": r[1].strip(), "title": T.get(r[0], ""), "group": T.get(r[0][:4], ""), "subsector": T.get(r[0][:3], "")}

@source("fed-industrial-production", "manufacturing", "Federal Reserve Board", USG, "https://www.federalreserve.gov/disclaimer.htm", "https://www.federalreserve.gov/releases/g17/", "Monthly series of the G.17 release, in the revised form of the release of December 2026.")
def _(get):
    z = zipfile.ZipFile(get.file("https://www.federalreserve.gov/datadownload/Output.aspx?rel=G17&filetype=zip", "g17.zip")); b = z.read("G17_data.xml").decode(); seen = set()
    for a, body in re.findall(r"<kf:Series ([^>]*)>(.*?)</kf:Series>", b, re.S):
        d = dict(re.findall(r'(\w+)="([^"]*)"', a)); k = d["SERIES_NAME"]
        if d["FREQ"] != "129" or k in seen or k.split(".")[0] not in ("IP", "CAP", "CAPUTL"): continue
        seen.add(k); o = re.findall(r'OBS_STATUS="A" OBS_VALUE="([-\d.]+)" TIME_PERIOD="(\d{4}-\d\d)', body); t = re.findall(r"<common:AnnotationText>([^<]*)", body); yield {"series": k, "name": html.unescape(html.unescape(t[-1])) if t else "", "months": [m for _v, m in o], "values": [float(v) for v, _m in o]}

@source("uci-secom", "manufacturing", "UCI Machine Learning Repository", "CC BY 4.0", "https://archive.ics.uci.edu/dataset/179/secom", "https://archive.ics.uci.edu/dataset/179/secom", "Sensor readings of a semiconductor production line, in production order. The pass or fail result is not used.")
def _(get):
    z = zipfile.ZipFile(get.file("https://archive.ics.uci.edu/static/public/179/secom.zip")); R = [l.split() for l in z.read("secom.data").decode().splitlines()]
    for i in range(len(R[0])):
        v = [None if r[i] == "NaN" else float(r[i]) for r in R]
        if len({x for x in v if x is not None}) > 100: yield {"sensor": i + 1, "values": v}

ES = "https://data.energystar.gov/resource/%s.csv?$limit=100000"
@source("epa-energy-star-refrigeration", "manufacturing", "US Environmental Protection Agency, ENERGY STAR", USG, "https://edg.epa.gov/EPA_Data_License.html", "https://data.energystar.gov/d/p5st-her9")
def _(get):
    get.pause = 1; a, b = get.file(ES % "p5st-her9", "fridges.csv"), get.file(ES % "8t9c-g3tn", "freezers.csv"); q = "select pd_id, brand_name brand, model_number model, type, product_class class, adjusted_volume_ft3 volume, annual_energy_use_kwh_yr energy, us_federal_standard_kwh_yr standard, date_qualified qualified, '%s' tbl from read_csv('%s', all_varchar=true, header=true, delim=',', quote='\"', escape='\"')"
    return q % ("p5st-her9", a) + " union all " + q % ("8t9c-g3tn", b)
@source("epa-energy-star-barcodes", "manufacturing", "US Environmental Protection Agency, ENERGY STAR", USG, "https://edg.epa.gov/EPA_Data_License.html", "https://data.energystar.gov/d/8edu-y555")
def _(get): return "select pd_id, product_program_category category, brand_name brand, model_number model, upc from read_csv('%s', all_varchar=true, header=true, delim=',', quote='\"', escape='\"')" % get.file(ES % "8edu-y555", "upc.csv")

@source("cfr-product-rules", "manufacturing", "Office of the Federal Register, GPO", USG, "https://www.govinfo.gov/about/policies", "https://www.govinfo.gov/app/collection/cfr", "Two tables from the yearly edition of the Code of Federal Regulations: the energy limits for refrigerators and freezers (10 CFR 430.32, 2026) and the sampling plans for engine audits (40 CFR 1068, appendix A to subpart E, 2024).")
def _(get):
    GP = "https://www.govinfo.gov/content/pkg/CFR-%s/xml/CFR-%s-%s.xml"
    T = lambda s: [[re.sub(r"\s+", " ", bare_text(html.unescape(x))).strip() for x in re.findall(r"<ENT(?:\s[^>]*)?>(.*?)</ENT>", re.sub(r"<ENT(\s[^>]*)?/>", "<ENT></ENT>", r), re.S)] for r in re.findall(r"<ROW.*?</ROW>", s, re.S)]
    b = get.text(GP % ("2026-title10-vol3", "2026-title10-vol3", "sec430-32"))
    for c in T(re.search(r"<GPOTABLE.*?</GPOTABLE>", b, re.S).group()):
        m = re.match(r"(\w+(?:-BI)?)\. (.+)", c[0]); f = re.match(r"([\d.]+)AV \+ ([\d.]+)", c[1]) if len(c) > 1 else None
        if m and f: yield {"rule": "10 CFR 430.32(a)(1)", "key": m.group(1), "text": m.group(2), "a": f.group(1), "b": f.group(2)}
    b = get.text(GP % ("2024-title40-vol37", "2024-title40-vol37", "part1068")); t = re.search(r"<GPOTABLE(?:(?!</GPOTABLE>).)*?Table A-2.*?</GPOTABLE>", b, re.S).group()
    for c in T(t):
        if c and c[0].isdigit():
            c += [""] * (11 - len(c))
            for i, k in enumerate(("AA", "A", "B", "C", "D")): yield {"rule": "40 CFR 1068 appendix A to subpart E", "key": k, "text": c[0], "a": c[1 + 2 * i], "b": c[2 + 2 * i]}

# ------------------------------------------------------------------ unsafe products and recalls
SGH = "https://ec.europa.eu/safety-gate-alerts/screen/webReport"
LAWTEXT = re.compile(r"(?i)compl(?:y|iance|ies|ying)|directive|regulation|standard|\bREACH\b|\bRoHS\b|\bEN \d|requirements of|national law|legislation|decision")
def sg_defect(x):
    """What is wrong with the product, in the publisher's words, without the sentences that name a law."""
    t = [s for p in re.split(r"[\r\n]+", x["defect"] or "") for s in sentences(clean(p))]; return " ".join(dict.fromkeys(s for s in t if not LAWTEXT.search(s)))
def sg_cat(x): return re.sub(r"^Other\s*-\s*(?=[\w])", "Other: ", re.sub(r"[\s-]+$", "", x["category"] or "")) or "not stated"
def sg_product(x):
    n = clean(x["product"], 120); d = clean(x["description"], 500); return "Product: %s%s" % (n, "" if not d or d.lower().rstrip(".") == n.lower() else "\nDescription: " + d)

EFFECT = re.compile(r"(?i)chok|strang|suffoc|asphyx|shock|electrocut|\bburn|\bfires?\b|ignit|injur|drown|\bsight|eyes?\b|blind|hearing|infect|environment|cancer|carcino|reproduct|irrit|allerg|sensiti|health|poison|death|\bdie\b|fatal|risk|hazard|danger|wound|\bcuts?\b|airway|toxic|harm")
RISKS = {"chemical": ("Chemical", "Chemical: a substance that harms the user"), "injuries": ("Injuries", "Injuries: a fall, a blow, a breaking or moving part"), "choking": ("Choking", "Choking on a small part"), "electric_shock": ("Electric shock", "Electric shock"), "environment": ("Environment", "Harm to the environment, as from lead in the solder of electrical goods or from long-lived pollutants"),
         "fire": ("Fire", "Fire"), "strangulation": ("Strangulation", "Strangulation by a cord or a loop"), "burns": ("Burns", "Burns from a hot surface, liquid or flame"), "sight": ("Damage to sight", "Damage to sight"), "microbes": ("Microbiological", "Infection by germs in the product"), "hearing": ("Damage to hearing", "Damage to hearing"), "drowning": ("Drowning", "Drowning")}
@family("unsafe_product_risk", "unsafe-products", "choice", "publisher_field", "classify", "Which kind of risk does this defect mainly cause?", {k: v[1] for k, v in RISKS.items()},
        "The risk type field of the alert in the EU's Safety Gate. Alerts with more than one type, and types that overlap (cuts, entrapment, suffocation, asphyxiation, other), are left out. Sentences that name the effect are removed from the text.",
        ["ec-safety-gate-alerts"], balance=8.0, decision="Name the hazard of a product defect in a risk assessment")
def _():
    inv = {v[0]: k for k, v in RISKS.items()}
    for x in rows("select * from {ec-safety-gate-alerts} where category<>'Motor vehicles' order by number"):
        d = " ".join(s for s in sentences(sg_defect(x)) if not EFFECT.search(s))
        if x["risk"] not in inv or len(d) < 40: continue
        yield Cand(x["number"], "%s\nDefect found: %s" % (sg_product(x), clean(d, 900)), inv[x["risk"]], None, x["number"], x["url"] or SGH, {"risk_type": x["risk"], "alert": x["number"], "full_text": clean(x["defect"], 500)}, date=str(x["date"])[:10])

SGCAT = {"cosmetics": "Cosmetics", "toys": "Toys", "electrical": "Electrical appliances and equipment", "vehicles": "Motor vehicles", "chemical": "Chemical products", "clothing": "Clothing, textiles and fashion items", "jewellery": "Jewellery", "hobby": "Hobby/sports equipment", "machinery": "Machinery", "childcare": "Childcare articles and children's equipment", "light_chains": "Lighting chains", "protective": "Protective equipment",
         "lighting": "Lighting equipment", "kitchen": "Kitchen/cooking accessories", "pyrotechnic": "Pyrotechnic articles", "decorative": "Decorative articles", "hand_tools": "Hand tools", "furniture": "Furniture", "lighters": "Lighters", "laser_pointers": "Laser pointers", "construction": "Construction products", "gas": "Gas appliances and components"}
@family("unsafe_product_category", "unsafe-products", "choice", "publisher_field", "classify", "Under which product category is this alert filed?", SGCAT,
        "The category field of the alert in the EU's Safety Gate. Left out: small categories with mixed content (gadgets, stationery, communication equipment, boats and others), and product names that the publisher files under more than one category.",
        ["ec-safety-gate-alerts"], balance=14.0, cap=14000, decision="File a reported product in the category list of a market surveillance office")
def _():
    inv = {v: k for k, v in SGCAT.items()}; X = [x for x in rows("select * from {ec-safety-gate-alerts} order by number") if x["product"]]; N = defaultdict(Counter)
    for x in X: N[clean(x["product"]).lower()][x["category"]] += 1
    for x in X:
        c = N[clean(x["product"]).lower()]; d = clean(x["description"], 500)
        if x["category"] not in inv or len(d) < 25 or c[x["category"]] < .8 * sum(c.values()): continue
        yield Cand(x["number"], sg_product(x), inv[x["category"]], None, x["number"], x["url"] or SGH, {"category": x["category"], "alert": x["number"]}, date=x["date"])

MEASURE = re.compile(r"Category of measure\(s\): (.*?)(?=Date of entry|Type of economic|$)", re.S)
@family("product_recalled_from_buyers", "unsafe-products", "noul", "publisher_field", "forecast", "Was this product also recalled from the people who had bought it?", {"yes": "Yes, it was recalled from end users", "no": "No, other measures were taken, but no recall from end users"},
        "The measures field of the alert in the EU's Safety Gate: yes if it lists 'Recall of the product from end users'. Left out: motor vehicles, goods stopped at the border, and alerts without a measure. The country's last 20 alerts are counted from the same data.",
        ["ec-safety-gate-alerts"], balance=1.0, cap=14000, decision="Decide whether a dangerous product must be recalled from buyers or only taken off the shelves")
def _():
    H = defaultdict(list); X = list(rows("select * from {ec-safety-gate-alerts} where category<>'Motor vehicles' and length(date)=10 order by date, number"))
    for x in X:
        M = [m.strip() for m in MEASURE.findall(x["measures"] or "")]; d = sg_defect(x)
        if not M or any("border" in m.lower() for m in M): continue
        yes = any(re.match(r"(?i)recall of the product from end users", m) for m in M)
        if not yes and any("recall" in m.lower() for m in M): continue
        P = [y for t, y in H[x["country"]] if t < x["date"]][-20:]; H[x["country"]].append((x["date"], yes))
        if len(d) < 40 or len(P) < 20 or re.search(r"(?i)recall", d + x["description"]): continue
        yield Cand(x["number"], "%s\nCategory: %s\nMade in: %s\nReported by: %s, %s\nRisk level: %s\nRisk: %s\nDefect found: %s\nThe last 20 alerts of this country before that day: %d with a recall from end users" % (sg_product(x), sg_cat(x), clean(x["origin"]) or "not stated", x["country"], x["date"][:7], x["level"], x["risk"] or "not stated", clean(d, 700), sum(P)),
                   "yes" if yes else "no", None, x["number"], x["url"] or SGH, {"measures": "; ".join(dict.fromkeys(M))[:400], "alert": x["number"]}, date=x["date"])

NOBRAND = re.compile(r"(?i)^\W*$|unknown|not known|no brand|unbranded|without brand|not stated|not specified|not indicated|not available|^n\W?a\W*$|^none|^no name|^generic$|various|several")
@family("brand_reported_again", "unsafe-products", "noul", "later_record", "forecast", "Will another alert about this brand follow, more than 30 days and at most 365 days after this one?", {"yes": "Yes, another alert about the brand follows", "no": "No other alert about the brand in that time"},
        "Later alerts in the EU's Safety Gate with the same brand name, compared without case and punctuation. One item for each brand and month. Motor vehicles are left out. Only alerts with a full year of later reports are used.",
        ["ec-safety-gate-alerts"], numeric=True, balance=1.5, cap=14000, decision="Decide which brands go on the watch list of a market surveillance office")
def _():
    B = defaultdict(list); D = lambda x: dt.date.fromisoformat(x["date"])
    for x in rows("select * from {ec-safety-gate-alerts} where category<>'Motor vehicles' and length(date)=10 order by date, number"):
        b = clean(x["brand"])
        if b and len(b) < 60 and not NOBRAND.search(b) and len(re.sub(r"\W", "", b)) > 1: B[re.sub(r"\W", "", b.lower())].append(x)
    end = max(D(x) for X in B.values() for x in X)
    for k, X in sorted(B.items()):
        seen = set()
        for x in X:
            d = D(x)
            if x["date"][:7] in seen or d + dt.timedelta(365) > end or d < dt.date(2019, 1, 1) or not x["product"]: continue
            seen.add(x["date"][:7]); L = [y for y in X if 30 < (D(y) - d).days <= 365]; E = [y for y in X if 0 < (d - D(y)).days <= 365]
            yield Cand(k, "Brand: %s\n%s\nCategory: %s\nMade in: %s\nReported by: %s, %s\nRisk: %s\nDefect found: %s\nEarlier alerts about this brand in the 365 days before: %s" % (clean(x["brand"]), sg_product(x), sg_cat(x), clean(x["origin"]) or "not stated", x["country"], x["date"], x["risk"] or "not stated", clean(x["defect"], 400) or "not stated",
                       "none" if not E else "%d (%s)" % (len(E), "; ".join("%s, %s" % (y["date"], clean(y["product"], 40)) for y in E[-4:]))),
                       "yes" if L else "no", None, x["number"], x["url"] or SGH, {"later_alerts": [y["number"] for y in L][:5], "alert": x["number"]}, date=(L[0]["date"] if L else (d + dt.timedelta(365)).isoformat()))

@family("uk_product_risk_level", "unsafe-products", "score", "publisher_field", "classify", "What risk level did the UK product safety office give this product?", {"0": "Low or medium risk", "1": "High risk", "2": "Serious risk"},
        "The risk level field of the report on GOV.UK. Words that name the level, and what was done about the product, are removed from the text.", ["uk-opss-product-safety"], decision="Set the risk level of an unsafe product")
def _():
    L = {"low": "0", "medium": "0", "high": "1", "serious": "2"}
    for x in rows("select * from {uk-opss-product-safety} order by link"):
        if x["level"] not in L: continue
        t = re.split(r"\n(?:Corrective action|Additional information)\n", x["text"])[0]; t = re.sub(r"^Summary\n", "", t); t = "\n".join(s for s in t.split("\n") if not re.match(r"(?i)corrective action|update ?:|update \d|link to|product report|risk level|summary$|type$|other$|other information$|.{0,60}images? and pdf", s))
        t = re.sub(r"(?i)\b(?:a |an )?(?:very )?(?:serious|high|medium|low|severe)[- ]+(?:level )?(?:of )?((?:\w+ ){0,2}?(?:risks?|hazards?))\b", r"a \1", t); t = re.sub(r"\ba ((?:\w+ ){0,2}?(?:risks|hazards))\b", r"\1", t)
        if re.search(r"(?i)\b(?:serious|high|medium|low) risk|risk (?:level|is|was|assessed)[^.]{0,30}(?:serious|high|medium|low)", t) or len(t) < 200: continue
        yield Cand(x["link"], clean(t, 2200), L[x["level"]], None, x["link"].split("/")[-1], "https://www.gov.uk" + x["link"], {"risk_level": x["level"], "title": x["title"]}, date=str(x["date"])[:10])

CHILD = re.compile(r"(?i)infant|child|baby|babies|toddler|year[- ]old|month[- ]old|\bboy|\bgirl|\bson\b|daughter|death|died|fatal|killed")
IDLIKE = re.compile(r"\S+@\S+|\b\d{3}-\d{2}-\d{4}\b")       # addresses, and style numbers that look like social security numbers
SAYS = re.compile(r"(?i)refund|repair|replac|remed|exchange|return the|credit|free of charge|new instructions|dispos|retrofit|correct(?:ed|ion)")
@family("recall_refund_or_fix", "unsafe-products", "noul", "publisher_field", "forecast", "Did this recall give the owners their money back?", {"yes": "Yes, the remedy was a refund", "no": "No, the remedy was a repair or a replacement of the product or a part"},
        "The remedy field of the US Consumer Product Safety Commission's recall record. Recalls that offered both a refund and something else are left out, as are sentences that mention a remedy.", ["cpsc-recalls"], decision="Choose the remedy of a recall")
def _():
    for x in rows("select * from {cpsc-recalls} where len(options)>0 order by id"):
        O = set(x["options"]); k = "yes" if O == {"Refund"} else "no" if O <= {"Repair", "Replace"} else None; cut = lambda s, n: clean(" ".join(z for z in sentences(s or "") if not SAYS.search(z) and not IDLIKE.search(z)), n); d, hz = cut(x["description"], 900), cut(x["hazard"], 400); inj = cut(x["injuries"], 400)
        if not k or len(d) < 60 or len(hz) < 25 or re.search(r"(?i)firearm|rifle|pistol|ammunition|shotgun", x["description"] + x["product"]): continue
        inj = "" if CHILD.search(inj) else inj
        st = "Recalled product: %s\nUnits: %s\nDescription: %s\nHazard: %s%s\nSold: %s\nRecall date: %s" % (clean(x["product"], 160), clean(x["units"], 100) or "not stated", d, hz, "\nIncidents: " + inj if inj else "", cut(x["sold"], 300) or "not stated", str(x["date"])[:7])
        yield Cand(x["id"], st, k, None, x["number"] or x["id"], x["url"], {"remedy_field": x["options"], "remedy_text": clean(x["remedy"], 400)}, date=str(x["date"])[:10])

MO = "|".join(MON); SPAN = re.compile(r"\bfrom (?:early |late |mid-)?(%s) (\d{4}) (?:through|to) (?:early |late |mid-)?(%s) (\d{4})" % (MO, MO)); PRICE = re.compile(r"for (?:between \$([\d,]+(?:\.\d\d)?) and \$([\d,]+(?:\.\d\d)?)|about \$([\d,]+(?:\.\d\d)?))")
@family("recall_unit_check", "unsafe-products", "choice", "injected_error", "read", "Does this fact about the customer's unit agree with the recall notice? A price agrees if it lies in the range of the notice, or within 10% of a price given with 'about'.", {"agrees": "It agrees with the notice", "conflicts": "It conflicts with the notice", "not_stated": "The notice does not say"},
        "Recall records of the US Consumer Product Safety Commission. The notice gives sale period, price and country of manufacture; code removes one of the three from every notice, and asks about one of the three. The fact about the unit is drawn by code.", ["cpsc-recalls"], balance=1.3, cap=16000, decision="Tell a customer whether their unit can belong to a recall")
def _():
    X = [x for x in rows("select * from {cpsc-recalls} order by id") if len(x["countries"]) == 1]; C = sorted({x["countries"][0] for x in X}); common = [c for c, n in Counter(x["countries"][0] for x in X).most_common(14)]
    for x in X:
        sp, pr = SPAN.findall(x["sold"]), PRICE.findall(x["sold"]); d = clean(" ".join(s for s in sentences(x["description"]) if not IDLIKE.search(s) and not re.search(r"(?i)\bsold\b|\$|made in|manufactur|import|\b(?:%s)\b|\b(?:%s)\b" % (MO, "|".join(re.escape(c) for c in C)), s)), 600)
        if len(sp) != 1 or len(pr) != 1 or len(d) < 60 or x["sold"].count("$") > 2: continue
        a, b = (int(sp[0][1]) * 12 + MON.index(sp[0][0]), int(sp[0][3]) * 12 + MON.index(sp[0][2])); lo, hi = (float(v.replace(",", "")) for v in ((pr[0][0], pr[0][1]) if pr[0][0] else (pr[0][2], pr[0][2]))); c = x["countries"][0]
        if b <= a or lo < 5: continue
        for ask in ("period", "price", "country"):
            r = rng("unit", x["id"], ask); gone = r.choice(["period", "price", "country"]); ok = r.random() < .5; M = lambda m: "%s %d" % (MON[m % 12], m // 12); P = lambda v: "$%s" % num(v, 0 if v >= 20 else 2)
            if ask == "period": m = r.randint(a, b) if ok else (a - r.randint(2, 20) if r.random() < .5 or b + 20 > 2026 * 12 + 11 else b + r.randint(2, 20)); fact = "It was bought in %s." % M(m)
            elif ask == "price": v = r.uniform(lo * (.95 if lo == hi else 1), hi * (1.05 if lo == hi else 1)) if ok else (lo * r.uniform(.4, .75) if r.random() < .5 else hi * r.uniform(1.35, 2.2)); v = round(v) if v >= 20 else round(v, 2); ok = (lo * .9 <= v <= hi * 1.1) if lo == hi else lo <= v <= hi; fact = "It cost %s." % P(v)
            else: k = c if ok else r.choice([z for z in common if z != c]); fact = "The label says it was made in %s." % ("the " + k if k.startswith(("United", "Philipp", "Czech", "Nether")) else k)
            L = {"period": "Sold: from %s through %s" % (M(a), M(b)), "price": "Price: %s" % ("between %s and %s" % (P(lo), P(hi)) if lo != hi else "about %s" % P(lo)), "country": "Made in: %s" % c}
            yield Cand(x["id"], "Recall notice\nProduct: %s\nDescription: %s\n%s\n\nThe customer's unit: %s" % (clean(x["product"], 160), d, "\n".join(v for k2, v in L.items() if k2 != gone), fact), "not_stated" if gone == ask else "agrees" if ok else "conflicts", None, "%s-%s" % (x["number"] or x["id"], ask), x["url"], {"removed_line": L[gone], "asked": ask, "notice": L[ask]}, date=str(x["date"])[:10])

# ------------------------------------------------------------------ product rules and labels
def check_digit(s): return str((10 - sum(int(c) * (3 if i % 2 == 0 else 1) for i, c in enumerate(reversed(s)))) % 10)
def barcodes():
    """(source, record, product, code, address, date) for every 12- or 13-digit barcode in the three registers."""
    for x in rows("select distinct category, brand, model, upc from {epa-energy-star-barcodes} order by all"):
        if re.fullmatch(r"\d{12,13}", x["upc"] or ""): yield "epa-energy-star-barcodes", "%s|%s" % (x["brand"], x["model"]), "%s, %s %s" % (x["category"], x["brand"], x["model"]), x["upc"], "https://data.energystar.gov/d/8edu-y555", ""
    for x in rows("select * from {ec-safety-gate-alerts} where barcode is not null order by number"):
        for c in dict.fromkeys(re.findall(r"(?<![\d-])\d{12,13}(?![\d-])", x["barcode"])): yield "ec-safety-gate-alerts", x["number"], clean("%s, %s" % (x["product"], x["brand"] or "brand not known"), 160), c, x["url"] or SGH, str(x["date"])[:10]
    for x in rows("select * from {cpsc-recalls} where len(upcs)>0 order by id"):
        for c in dict.fromkeys(re.sub(r"\D", "", u) for u in x["upcs"]):
            if len(c) in (12, 13): yield "cpsc-recalls", x["id"], clean(x["product"], 160), c, x["url"], str(x["date"])[:10]
BARQ = "Is the last digit of this barcode the right check digit? Rule: leave out the last digit; from right to left, multiply the other digits by 3, 1, 3, 1 and so on, and add them up; the check digit is what must be added to reach the next multiple of 10."
BARO = {"yes": "The check digit is right", "no": "The check digit is wrong"}
@family("real_barcode_error", "product-rules", "noul", "arithmetic", "compute", BARQ, BARO, "Barcodes exactly as printed in EU Safety Gate alerts, US recalls and the US ENERGY STAR list. The wrong ones are errors in the published record; each is paired with a right one from the same register. The check digit is computed.",
        ["ec-safety-gate-alerts", "cpsc-recalls", "epa-energy-star-barcodes"], numeric=True, real=True, balance=1.0, decision="Find wrong barcodes in a published register")
def _():
    B, G, seen = [], defaultdict(list), Counter()
    for z in barcodes():
        s, k, p, c, u, d = z
        if len(set(c)) < 4 or c.startswith("000"): continue
        if check_digit(c[:-1]) == c[-1]: G[s, len(c)].append(z)
        elif seen[s, k] < 1: seen[s, k] += 1; B.append(z)
    for z in B:
        s, k, p, c, u, d = z; g = G[s, len(c)]; w = g[h("pair", s, k, c) % len(g)]
        for lab, (s2, k2, p2, c2, u2, d2) in (("no", z), ("yes", w)): yield Cand("%s:%s" % (s2, k2), "Product: %s\nBarcode (%s): %s" % (p2, "UPC-A" if len(c2) == 12 else "EAN-13", c2), lab, None, c2, u2, {"published": c2, "computed_check_digit": check_digit(c2[:-1])}, date=d2)

@family("fridge_energy_limit_check", "product-rules", "noul", "injected_error", "compute", "Is the federal maximum energy use stated for this product right? Use the equation of its product class, with AV the adjusted volume in cubic feet. Differences of up to 2 kWh a year come from rounding and do not count.", {"yes": "It follows from the equation of the class", "no": "It does not follow"},
        "The ENERGY STAR product list gives class, adjusted volume and federal maximum; the equations stand in 10 CFR 430.32(a)(1). Only records whose published maximum follows from the equation are used. In half of them code put in the published maximum of another product of the same class.",
        ["epa-energy-star-refrigeration", "cfr-product-rules"], numeric=True, balance=1.0, decision="Check the figures on an energy label before release")
def _():
    E = {x["key"]: x for x in rows("select * from {cfr-product-rules} where rule like '10 CFR%'")}; K = list(E); f = lambda k, v: float(E[k]["a"]) * v + float(E[k]["b"])
    X = []; P = defaultdict(set)
    for x in rows("select distinct brand, model, type, class, volume, standard, qualified, tbl from {epa-energy-star-refrigeration} where class is not null and volume is not null order by all"):
        k = re.match(r"\w+(?:-BI)?", x["class"]).group(); v, s = float(x["volume"]), float(x["standard"] or 0)
        if k in E and "ooler" not in x["class"] and abs(f(k, v) - s) <= 1.2: X.append((x, k, v, s)); P[k].add(s)
    for x, k, v, s in X:
        r = rng("fridge", x["brand"], x["model"]); fam = lambda z: int(re.match(r"\d+", z).group()); near = [z for z in K if z != k and abs(fam(z) - fam(k)) <= 1]; near = r.sample(near, min(4, len(near))); shown, e = s, {}
        o = sorted(z for z in P[k] if 5 <= abs(z - s) <= 20)
        if r.random() < .5 and o: shown = r.choice(o); e = {"published": s, "shown": shown}
        t = "\n".join("Class %s, %s: %sAV + %s" % (z, E[z]["text"], E[z]["a"], E[z]["b"]) for z in sorted([k] + near, key=K.index))
        yield Cand("%s|%s" % (k, x["volume"]), "Maximum energy use in kWh per year, 10 CFR 430.32(a)(1), extract:\n%s\n\nProduct: %s %s, %s\nProduct class on file: %s\nAdjusted volume: %s cubic feet\nStated federal maximum: %s kWh per year" % (t, x["brand"], x["model"], (x["type"] or "").lower(), x["class"], x["volume"], num(shown)),
                   "no" if e else "yes", None, x["model"], "https://data.energystar.gov/d/" + x["tbl"], {**(e or {"published": s}), "class": k, "computed": round(f(k, v), 1)}, date=(x["qualified"] or "")[:10])

# ------------------------------------------------------------------ chemical hazard classes
CLPU = "https://eur-lex.europa.eu/eli/reg/2008/1272/oj"
ROUTE = {"H300": "oral", "H301": "oral", "H302": "oral", "H310": "skin contact", "H311": "skin contact", "H312": "skin contact", "H330": "inhalation", "H331": "inhalation", "H332": "inhalation"}
CLS = re.compile(r"(?:Unst\. Expl|Expl|Flam\. (?:Gas|Aerosol|Liq|Sol)|Aerosol|Ox\. (?:Gas|Liq|Sol)|Press\. Gas|Self-react|Self-heat|Pyr\. (?:Gas|Liq|Sol)|Water-react|Org\. Perox|Met\. Corr|Acute Tox|Skin Corr|Skin Irrit|Eye Dam|Eye Irrit|Resp\. Sens|Skin Sens|Muta|Carc|Repr|Lact|STOT SE|STOT RE|Asp\. Tox|Aquatic Acute|Aquatic Chronic|Ozone|ED HH|ED ENV)\.?(?: (?:\d(?:\.\d)?[A-G]?|[A-G](?=\s|$|\*)))?")
def classes(s): return [re.sub(r"\s+", " ", m.group()).strip() for m in CLS.finditer(re.sub(r"\*+", " ", s))]
HTEXT = {"H224": "Extremely flammable liquid and vapour", "H225": "Highly flammable liquid and vapour", "H226": "Flammable liquid and vapour", "H300": "Fatal if swallowed", "H301": "Toxic if swallowed", "H302": "Harmful if swallowed", "H304": "May be fatal if swallowed and enters airways", "H310": "Fatal in contact with skin", "H311": "Toxic in contact with skin", "H312": "Harmful in contact with skin", "H314": "Causes severe skin burns and eye damage",
         "H315": "Causes skin irritation", "H317": "May cause an allergic skin reaction", "H318": "Causes serious eye damage", "H319": "Causes serious eye irritation", "H330": "Fatal if inhaled", "H331": "Toxic if inhaled", "H332": "Harmful if inhaled", "H334": "May cause allergy or asthma symptoms or breathing difficulties if inhaled", "H335": "May cause respiratory irritation", "H336": "May cause drowsiness or dizziness", "H340": "May cause genetic defects", "H341": "Suspected of causing genetic defects",
         "H350": "May cause cancer", "H351": "Suspected of causing cancer", "H360": "May damage fertility or the unborn child", "H361": "Suspected of damaging fertility or the unborn child", "H362": "May cause harm to breast-fed children", "H370": "Causes damage to organs", "H371": "May cause damage to organs", "H372": "Causes damage to organs through prolonged or repeated exposure", "H373": "May cause damage to organs through prolonged or repeated exposure",
         "H400": "Very toxic to aquatic life", "H410": "Very toxic to aquatic life with long lasting effects", "H411": "Toxic to aquatic life with long lasting effects", "H412": "Harmful to aquatic life with long lasting effects", "H413": "May cause long lasting harmful effects to aquatic life"}
FITS = {"Flam. Liq. 1": "H224", "Flam. Liq. 2": "H225", "Flam. Liq. 3": "H226", "Acute Tox. 1": "H300 H310 H330", "Acute Tox. 2": "H300 H310 H330", "Acute Tox. 3": "H301 H311 H331", "Acute Tox. 4": "H302 H312 H332", "Skin Corr. 1": "H314", "Skin Corr. 1A": "H314", "Skin Corr. 1B": "H314", "Skin Corr. 1C": "H314", "Skin Irrit. 2": "H315", "Eye Dam. 1": "H318", "Eye Irrit. 2": "H319", "Skin Sens. 1": "H317", "Skin Sens. 1A": "H317", "Skin Sens. 1B": "H317",
        "Resp. Sens. 1": "H334", "Resp. Sens. 1A": "H334", "Resp. Sens. 1B": "H334", "STOT SE 1": "H370", "STOT SE 2": "H371", "STOT SE 3": "H335 H336", "STOT RE 1": "H372", "STOT RE 2": "H373", "Muta. 1A": "H340", "Muta. 1B": "H340", "Muta. 2": "H341", "Carc. 1A": "H350", "Carc. 1B": "H350", "Carc. 2": "H351", "Repr. 1A": "H360", "Repr. 1B": "H360", "Repr. 2": "H361", "Lact.": "H362", "Asp. Tox. 1": "H304",
        "Aquatic Acute 1": "H400", "Aquatic Chronic 1": "H410", "Aquatic Chronic 2": "H411", "Aquatic Chronic 3": "H412", "Aquatic Chronic 4": "H413"}
DANGER = re.compile(r"Flam\. Liq\. [12]|Acute Tox\. [123]|Skin Corr|Eye Dam|Resp\. Sens|STOT (?:SE|RE) 1|Muta\. 1|Carc\. 1|Repr\. 1|Asp\. Tox"); PICT = {"GHS02": "flame", "GHS05": "corrosion", "GHS06": "skull and crossbones", "GHS07": "exclamation mark", "GHS08": "health hazard", "GHS09": "environment"}
def pictograms(C):
    """The pictograms these classes need, with the order of precedence of Article 26 of the regulation."""
    has = lambda p: any(re.search(p, c) for c in C); P = {k for k, p in (("GHS02", r"Flam\. Liq\. [123]"), ("GHS05", r"Skin Corr|Eye Dam"), ("GHS06", r"Acute Tox\. [123]"), ("GHS08", r"Resp\. Sens|STOT (?:SE [12]|RE)|Muta|Carc|Repr|Asp\. Tox"), ("GHS09", r"Aquatic Acute|Aquatic Chronic [12]")) if has(p)}
    x7 = [c for c in C if re.search(r"Acute Tox\. 4|Skin Irrit|Eye Irrit|Skin Sens|STOT SE 3", c)]
    if "GHS06" in P: x7 = []
    if "GHS05" in P: x7 = [c for c in x7 if "Irrit" not in c]
    if has(r"Resp\. Sens"): x7 = [c for c in x7 if not re.search(r"Skin Sens|Irrit", c)]
    return P | ({"GHS07"} if x7 else set())
def substances(version):
    """Entries whose classes and hazard statements stand in the same order and fit each other."""
    for x in rows("select * from {eu-clp-annex-vi} where version='%s' order by index" % version):
        C, H = classes(x["classes"]), re.findall(r"\bH\d{3}", x["statements"])
        if C and len(C) == len(H) and all(c in FITS and s in FITS[c].split() for c, s in zip(C, H)): yield x, C, H
def with_route(C, H): return [c + (" (%s)" % ROUTE[s] if s in ROUTE else "") for c, s in zip(C, H)]
@family("hazard_label_check", "chemical-hazards", "noul", "injected_error", "verify", "Do the signal word, the pictograms and the hazard statements on this label fit the hazard classes, under the EU's CLP regulation?", {"yes": "The label fits the classes", "no": "One part of the label does not fit"},
        "Classes and label elements of the harmonised list in Annex VI of the CLP regulation. Only entries whose label also follows from the rules of the regulation are used. In half of them code changed the signal word, one pictogram or one hazard statement.",
        ["eu-clp-annex-vi"], numeric=True, balance=1.0, decision="Check a chemical label against the classification before printing")
def _():
    X = list(substances(CLP_NEW)); NH, NP = Counter(z for _x, _c, H in X for z in H), Counter(z for x, _c, _h in X for z in re.findall(r"GHS\d\d", x["label"]))
    draw = lambda r, Z, N: r.choices(Z, [N[z] + .1 for z in Z])[0]
    for x, C, H in X:
        L = list(dict.fromkeys(re.findall(r"\bH\d{3}", x["label_statements"]))); P = set(re.findall(r"GHS\d\d", x["label"])); w = "Danger" if "Dgr" in x["label"] else "Warning" if "Wng" in x["label"] else ""
        want = [s for s in dict.fromkeys(H) if not (s == "H400" and "H410" in H)]
        if not w or w != ("Danger" if any(DANGER.search(c) for c in C) else "Warning") or P != pictograms(C) or sorted(L) != sorted(want) or not P: continue
        r = rng("label", x["index"]); e = {}; W, Q, S = w, sorted(P), list(L)
        if r.random() < .5:
            k = r.choice(["word", "pictogram", "statement", "statement"])
            if k == "word": W = "Warning" if w == "Danger" else "Danger"; e = {"changed": k, "published": w, "shown": W}
            elif k == "pictogram":
                o = r.choice(Q); n = draw(r, [z for z in PICT if z not in P], NP); Q = sorted((P - {o}) | {n}); e = {"changed": k, "published": o, "shown": n}
            else:
                near = lambda s: [z for z in HTEXT if z not in H and z != s and z[:3] == s[:3]] or [z for z in HTEXT if z not in H and z[:2] == s[:2]]; o = r.choice(S); n = draw(r, [z for z in near(o) if not (z in ("H335", "H336") and "STOT SE 3" in C)], NH); S = [n if z == o else z for z in S]; e = {"changed": k, "published": o, "shown": n}
        st = "Substance: %s\nCAS number: %s\nHazard classes: %s\n\nLabel\nSignal word: %s\nPictograms: %s\nHazard statements: %s" % (clean(x["name"], 160), x["cas"], "; ".join(with_route(C, H)), W, ", ".join(PICT[z] for z in Q), "; ".join("%s %s" % (z, HTEXT[z]) for z in S))
        yield Cand(x["index"], st, "no" if e else "yes", None, x["index"], CLPU, e or {"label_as_published": x["label"], "statements": x["label_statements"]}, date="2025-02-01")

SKIN = {"corrosive": "Classified as corrosive to skin", "irritant": "Classified as irritating to skin", "neither": "Not classified for skin corrosion or irritation", "cannot_tell": "Cannot be told: the missing classification could change the result"}
def skin_result(parts):
    c, i = (sum(round(10 * p) for p, k in parts if k == g) for g in ("corr", "irr")); return "corrosive" if c >= 50 else "irritant" if c >= 10 or i >= 100 or 10 * c + i >= 100 else "neither"          # in tenths of a percent
@family("mixture_skin_hazard", "chemical-hazards", "choice", "arithmetic", "compute",
        "How is this mixture classified for skin effects? Rule (CLP, Annex I, table 3.2.3): 5% or more of ingredients in class Skin Corr. 1 in total makes it corrosive. It is irritating if that total is from 1% to below 5%, or if ingredients in class Skin Irrit. 2 reach 10% in total, or if ten times the Skin Corr. 1 total plus the Skin Irrit. 2 total reaches 10%. Other classes do not matter here.", SKIN,
        "Computed under the rule in the question. The ingredients and their classes are entries of Annex VI of the CLP regulation without special concentration limits; the percentages are drawn by code. In part of the items the classification of one ingredient is missing, and the answer is 'cannot be told' only if the classes it could have give different results.",
        ["eu-clp-annex-vi"], numeric=True, balance=1.2, cap=12000, decision="Classify a chemical product from its recipe sheet")
def _():
    pool = defaultdict(list)
    for x, C, H in substances(CLP_NEW):
        if x["limits"] or len(x["name"]) > 60 or any(re.search(r"Acute Tox\. [123]|STOT (?:SE [12]|RE 1)|Flam\. Liq\. 1|(?:Carc|Muta|Repr)\. 1", c) for c in C): continue
        k = "corr" if any(c.startswith("Skin Corr") for c in C) else "irr" if "Skin Irrit. 2" in C else "none"; pool[k].append((clean(re.sub(r"\s*\(ISO\)", "", x["name"])), "; ".join(with_route(C, H)), x["index"]))
    want = list(SKIN)
    for i in range(16000):
        r = rng("mix", i); ks = r.choices(["corr", "irr", "none"], [.35, .4, .25], k=r.choice([3, 4, 4, 5])); G = [(r.choice(pool[k]), k) for k in ks]; goal = want[i % 4]
        if len({g[0][2] for g in G}) < len(G): continue
        for _t in range(60):
            P = [round(r.choice([r.uniform(.2, 1.2), r.uniform(.8, 5.5), r.uniform(3, 9.8), r.uniform(8, 22)]), 1) for _k in ks]; miss = r.randrange(len(ks)) if goal == "cannot_tell" or r.random() < .3 else None
            opts = {skin_result([(p, z if j == miss else k) for j, (p, k) in enumerate(zip(P, ks))]) for z in (("corr", "irr", "none") if miss is not None else ("",))}; lab = "cannot_tell" if len(opts) > 1 else opts.pop()
            if lab == goal and sum(P) < 90: break
        else: continue
        L = ["%s: %.1f%%, %s" % (g[0], p, "classification not given by the supplier" if j == miss else g[1]) for j, ((g, k), p) in enumerate(zip(G, P))]
        yield Cand("mix-%s" % G[0][0][2], "Mixture in water, percent by weight\n" + "\n".join(L) + "\nWater: %.1f%%" % (100 - sum(P)), lab, None, "mix-%05d" % i, CLPU, {"skin_groups": ks, "percent": P, "missing": miss})

# ------------------------------------------------------------------ quality control and testing
SIGNAL = {"none": "No signal in these readings", "one_beyond_3": "One reading beyond 3 sigma", "two_of_three_beyond_2": "Two of three readings in a row beyond 2 sigma on the same side", "four_of_five_beyond_1": "Four of five readings in a row beyond 1 sigma on the same side", "eight_one_side": "Eight readings in a row on the same side of the centre line"}
def first_signal(z, full=0):
    """The rule or rules that signal first, reading from left to right. With full=1 a window must be complete."""
    for t in range(len(z)):
        S = set()
        for s in (1, -1):
            y = [s * v for v in z[:t + 1]]
            if y[-1] > 3: S.add("one_beyond_3")
            if y[-1] > 2 and len(y) >= 2 + full and sum(v > 2 for v in y[-3:]) >= 2: S.add("two_of_three_beyond_2")
            if y[-1] > 1 and len(y) >= 4 + full and sum(v > 1 for v in y[-5:]) >= 4: S.add("four_of_five_beyond_1")
            if len(y) >= 8 and all(v > 0 for v in y[-8:]): S.add("eight_one_side")
        if S: return S
    return {"none"}
@family("control_chart_signal", "quality-control", "choice", "arithmetic", "compute", "Reading the control chart from left to right, which rule gives the first signal? Use only the readings shown.", SIGNAL,
        "The Western Electric rules, applied by code to real sensor readings of a semiconductor line. Centre line and sigma are the mean and standard deviation of the 100 readings before. Windows in which two rules signal at the same reading, in which a reading lies on a line, or in which the answer depends on how the first readings are counted, are left out.",
        ["uci-secom"], numeric=True, balance=3.0, cap=16000, decision="Stop a line when a process goes out of control")
def _():
    for x in rows("select * from {uci-secom} order by sensor"):
        V = [v for v in x["values"] if v is not None]
        for i in range(100, len(V) - 12, 12):
            B, W = V[i - 100:i], V[i:i + 12]; m = sum(B) / 100; s = (sum((v - m) ** 2 for v in B) / 99) ** .5
            if s <= 0 or len(set(B)) < 40 or len(set(W)) < 8: continue
            d = max(0, 2 - int(math.floor(math.log10(s)))); f = lambda v: "%.*f" % (d, v); m, s, W = float(f(m)), float(f(s)), [float(f(v)) for v in W]; z = [(v - m) / s for v in W]
            if any(abs(abs(v) - k) < .02 for v in z for k in (0, 1, 2, 3)): continue
            S = first_signal(z)
            if len(S) > 1 or S != first_signal(z, 1): continue          # at the start of a chart the count of the window can be read in two ways
            L = "\n".join("%d sigma: %s and %s" % (k, f(m - k * s), f(m + k * s)) for k in (1, 2, 3))
            yield Cand("sensor-%d" % x["sensor"], "Process sensor %d\nCentre line: %s\nLines below and above\n%s\nReadings in time order: %s" % (x["sensor"], f(m), L, ", ".join(f(v) for v in W)), S.pop(), None, "sensor %d, reading %d" % (x["sensor"], i + 1), "https://archive.ics.uci.edu/dataset/179/secom", {"distance_from_centre_in_sigma": [round(v, 2) for v in z]})

SALES = {"A": (50, 99), "B": (100, 299), "C": (300, 499), "D": (500, 4000)}
@family("engine_audit_decision", "quality-control", "choice", "arithmetic", "compute", "What does the audit plan say after this engine? The family passes when the number of engines over the limit is at or below the pass number of the current stage, and fails when it is at or above the fail number. Otherwise testing goes on.",
        {"pass": "Stop: the engine family passes the audit", "fail": "Stop: the engine family fails the audit", "continue": "Test another engine"}, "Computed with the sampling plans for selective enforcement audits in 40 CFR part 1068, appendix A to subpart E. The tables are the published ones; the test results are drawn by code.", ["cfr-product-rules"], numeric=True, balance=1.2, cap=6000,
        decision="Apply a sequential sampling plan during a production audit")
def _():
    T = defaultdict(dict)
    for x in rows("select * from {cfr-product-rules} where rule like '40 CFR%' and a<>'' and b<>''"): T[x["key"]][int(x["text"])] = (int(x["a"]), int(x["b"]))
    for i in range(12000):
        r = rng("audit", i); k = r.choice("ABCD"); P = T[k]; goal = ("pass", "fail", "continue")[i % 3]; lim = r.choice([0.4, 1.5, 2.0, 3.5, 4.0, 4.7, 5.0, 7.5]); p = {"pass": r.uniform(.15, .4), "fail": r.uniform(.6, .9), "continue": r.uniform(.3, .7)}[goal]
        O = [r.random() < p for _j in range(27)]; res = lambda m: "pass" if sum(O[:m]) <= P[m][0] else "fail" if sum(O[:m]) >= P[m][1] else "continue"
        end = next((m for m in range(6, min(max(P), 26)) if res(m) != "continue"), None)          # stages 1 to 5 decide nothing here: the first four tests hold both results
        n = r.randrange(6, end or 26) if goal == "continue" and (end or 26) > 6 else end
        if len(set(O[:4])) < 2 or not n or not all(m in P for m in range(6, n + 1)) or res(n) != goal: continue
        O = O[:n]
        d = 2 if lim < 1 else 1; V = [round(lim * r.uniform(1.03, 1.35) if o else lim * r.uniform(.55, .97), d) for o in O]
        if any((v > lim) != o or v == lim for v, o in zip(V, O)): continue
        S = [m for m in range(max(6, n - 2), min(max(P), n + 2) + 1)]; t = "\n".join("Stage %d: %s" % (m, "; ".join("%s %d/%d" % (q, *T[q][m]) for q in "ABCD" if m in T[q])) for m in S)
        yield Cand("audit-%d" % i, "Audit of an engine family, 40 CFR part 1068\nProjected annual sales: %d engines\nPlan by annual sales: 50 to 99 A; 100 to 299 B; 300 to 499 C; 500 or more D\nThe stage is the number of engines tested.\nPass number/fail number by plan:\n%s\n\nLimit: %s g/kWh\nTest results so far, g/kWh: %s" % (r.randint(*SALES[k]), t, lim, ", ".join("%.*f" % (d, v) for v in V)),
                   goal, None, "plan %s, stage %d, draw %d" % (k, n, i), "https://www.ecfr.gov/current/title-40/part-1068/appendix-Appendix%20A%20to%20Subpart%20E%20of%20Part%201068", {"plan": k, "stage": n, "over_limit": sum(O), "pass_number": P[n][0], "fail_number": P[n][1]})

# ------------------------------------------------------------------ production and industry codes
SUBS = {"313": "Textile mills", "314": "Textile product mills", "315": "Apparel", "316": "Leather and allied products", "321": "Wood products", "322": "Paper", "323": "Printing and related support", "324": "Petroleum and coal products", "325": "Chemicals", "326": "Plastics and rubber products", "327": "Nonmetallic mineral products", "331": "Primary metals", "332": "Fabricated metal products",
        "333": "Machinery", "334": "Computer and electronic products", "335": "Electrical equipment, appliances and components", "336": "Transportation equipment", "337": "Furniture and related products", "339": "Miscellaneous manufacturing"}
NAICSU = "https://www.census.gov/naics/?input=%s&year=2022"
def index_entries():
    for x in rows("select * from {census-naics-index} order by code, entry"):
        if x["code"][:3] in SUBS and x["code"][:4] not in ("3254", "3391"): yield x, re.split(r"[,(]", x["entry"])[0].strip().lower().split()[-1 if x["entry"].lower().endswith("manufacturing") and "," not in x["entry"] and len(x["entry"].split()) < 2 else 0]
@family("industry_of_product", "production-planning", "choice", "publisher_field", "classify", "Which manufacturing subsector does this activity belong to?", {"n" + k: v for k, v in SUBS.items()}, "The first three digits of the industry code that the Census Bureau's index of the 2022 North American Industry Classification System gives to this entry. Food, drinks, medicines and medical devices are left out.",
        ["census-naics-index"], balance=8.0, decision="Sort a supplier or a plant into its industry")
def _():
    for x, g in index_entries(): yield Cand(g, "Index entry: " + x["entry"], "n" + x["code"][:3], None, x["code"], NAICSU % x["code"], {"code": x["code"], "title": x["title"]})
@family("industry_code_match", "production-planning", "choice", "publisher_field", "match", "Under which industry title does the classification index put this activity?", None, "The six-digit code that the Census Bureau's index of the 2022 North American Industry Classification System gives to this entry. The wrong answers are other titles of the same industry group or subsector.",
        ["census-naics-index"], decision="Give a plant its industry code")
def _():
    X = list(index_entries()); T = {x["code"]: x["title"] for x, _g in X}
    for x, g in X:
        r = rng("naics", x["code"], x["entry"]); c = x["code"]; near = sorted((k for k in T if k != c and T[k] != T[c]), key=lambda k: (-len(os.path.commonprefix([k, c])), r.random()))[:4]; o, l = lettered(r, "%s" % T[c], [T[k] for k in near])
        yield Cand(g, "Index entry: " + x["entry"], l, o, x["code"], NAICSU % x["code"], {"code": c, "title": x["title"]})

G17 = "https://www.federalreserve.gov/releases/g17/"
def g17(kind):
    for x in rows("select * from {fed-industrial-production} where series like '%s.%%' order by series" % kind):
        m = re.search(r"\(NAICS = ([^)]*)\)", x["name"]); c = re.findall(r"\d{3,}", m.group(1)) if m else []
        if c and all(z[0] == "3" and z[:3] not in ("311", "312") and z[:4] not in ("3254", "3391") for z in c): yield x, clean(re.split(r"\s*;", x["name"])[0])
MONTH = lambda m: "%s %s" % (MON.split("|")[int(m[5:]) - 1] if isinstance(MON, str) else MON[int(m[5:]) - 1], m[:4])
@family("factory_output_next_month", "production-planning", "noul", "later_record", "forecast", "Was this industry's output higher in the next month?", {"yes": "Higher than in the last month shown", "no": "Lower than in the last month shown"},
        "The next month's value in the same series of the Federal Reserve's index of industrial production, not adjusted for the season. Changes under 0.5% are left out. The values are the revised ones of the December 2026 release, not those known at the time.", ["fed-industrial-production"], numeric=True, balance=1.0, cap=20000, decision="Plan staff and materials for the next month")
def _():
    for x, n in g17("IP"):
        if not x["series"].endswith(".N"): continue
        M, V = x["months"], x["values"]
        for i in range(24, len(M) - 1):
            a, b = round(V[i], 1), round(V[i + 1], 1)
            if h("g17", x["series"], M[i]) % 3 or min(V[i - 24:i + 1]) < 10 or abs(b / a - 1) < .005: continue
            yield Cand(x["series"], "Industry: %s\nIndex of output, 2017 = 100, not seasonally adjusted\n%s" % (n, "\n".join("%s: %.1f" % (MONTH(M[j]), V[j]) for j in range(i - 24, i + 1))), "yes" if b > a else "no", None, "%s %s" % (x["series"], M[i]), G17, {"next_month": M[i + 1], "value": b}, date=M[i + 1] + "-01")
@family("capacity_use_check", "production-planning", "noul", "injected_error", "compute", "Is every capacity use rate in this table right? The rate is output divided by capacity, times 100. Differences of up to 0.3 points come from rounding and do not count.", {"yes": "All rates follow from output and capacity", "no": "One rate does not follow"},
        "Output, capacity and capacity use as the Federal Reserve publishes them in its G.17 release. Only months whose three figures agree are used. In half of the tables code changed one rate by one point or more.", ["fed-industrial-production"], numeric=True, balance=1.0, cap=10000, decision="Check the ratios in a production report")
def _():
    I, C = ({x["series"].split(".", 1)[1]: dict(zip(x["months"], x["values"])) for x, _n in g17(k)} for k in ("IP", "CAP"))
    for x, n in g17("CAPUTL"):
        k = x["series"].split(".", 1)[1]; U = dict(zip(x["months"], x["values"]))
        if k not in I or k not in C: continue
        M = [m for m in x["months"] if m in I[k] and m in C[k]]
        for i in range(0, len(M) - 3, 4):
            Q = M[i:i + 4]; r = rng("cap", k, Q[0]); R = [round(U[m], 1) for m in Q]
            if any(min(I[k][m], C[k][m]) < 10 or abs(round(I[k][m], 1) / round(C[k][m], 1) * 100 - u) > .2 for m, u in zip(Q, R)): continue
            e, S = {}, list(R)
            if r.random() < .5:
                j = r.randrange(4); t = "%.1f" % R[j]; o = [v for v in R if abs(v - R[j]) >= 1.2]
                S[j] = r.choice(o) if o and r.random() < .4 else round(R[j] + r.choice([-1, 1]) * r.choice([1, 1.8, 2, 3, 3.6, 5, 9, 10]), 1); e = {"month": Q[j], "published": R[j], "shown": S[j]}
            yield Cand("%s %s" % (k, Q[0][:3]), "Industry: %s\nOutput and capacity in percent of 2017 output\n%s" % (n, "\n".join("%s: output %.1f, capacity %.1f, capacity use %.1f%%" % (MONTH(m), I[k][m], C[k][m], s) for m, s in zip(Q, S))), "no" if e else "yes", None, "%s %s" % (k, Q[0]), G17, e or {"published": R}, date=Q[-1] + "-01")

# ------------------------------------------------------------------ defects of aircraft parts
SYSTEMS = {"21": "Air conditioning and pressurization", "22": "Auto flight", "23": "Communications", "24": "Electrical power", "25": "Cabin equipment, with escape slides and emergency beacons", "26": "Fire protection", "27": "Flight controls", "28": "Fuel", "29": "Hydraulic power", "30": "Ice and rain protection", "31": "Instruments and warning computers", "32": "Landing gear, wheels and brakes", "33": "Lights", "34": "Navigation", "35": "Oxygen",
           "36": "Pneumatic (bleed air)", "38": "Water and waste", "49": "Auxiliary power unit", "52": "Doors", "53": "Fuselage structure", "54": "Nacelles and pylons", "55": "Stabilizers", "56": "Windows", "57": "Wing structure", "61": "Propellers", "72": "Turbine engine, with its oil system", "73": "Engine fuel and control", "75": "Engine bleed air", "77": "Engine indicating", "78": "Engine exhaust and thrust reverser", "79": "Engine oil", "80": "Engine starting", "85": "Piston engine"}
SDR_CODED = {k: v for k, v in SYSTEMS.items() if k != "79"}          # engine oil has two places in the code table, 7261 and 79; the few reports under 79 are left out
def sdr_date(s): m, d, y = s.split()[0].split("/"); return "%s-%02d-%02d" % (y, int(m), int(d))
SDR_PRIVATE = re.compile(r"(?i)\S+@\S+\.\w|\b\d{3}\)?[-. ]\d{3}[-. ]\d{4}\b|\b(?:EMP|TECH|MECH|INSP|EID)\w*\.?\s*(?:ID|NO\.?)?\s*#?\s*:?\s*\d{5,}|\b(?:EMP|TECH|MECH|INSP|EID)\w*\.?\s*#\s*\d{3,}|\bBY:? (?:[A-Z]+\.? ){0,2}#? ?[A-Z]{0,2}\d{5,8}\b(?![-.]\d)|\(\s*[A-Z]{1,2}\d{5,7}\s*\)|\bDER-?[YT]\b|8110-3 (?:SIGNED )?BY\b|\bSIGNATURES?:|\bSIGNED (?:OFF )?BY [A-Z]|\((?:LEAD |SR |AVIONICS )?(?:TECHNICIAN|MECHANIC|INSPECTOR|SUPERVISOR)\)|\bINSPECTED (?:C/A )?\d\. [A-Z]")
SDR_SIGNED = re.compile(r"\b(?:BY|RII|QC|INSP(?:ECTOR)?|MECH|TECH|AMT)\b:? (?:(?:RII|QC|MECH|TECH|INSP) )?[A-Z]\. ?[A-Z'’-]{3,}|(?<![.\w])[A-Z]\. ?[A-Z]{4,} (?:QC )?#?\d{3,8}\b(?!-)|\b(?:RII|QC|INSP|STAMP|MECH|TECH|AMT)\b(?: (?:BY|QC|NO\.?|STAMP))*:? #?(?:[A-Z]{1,3}\d{2,6}(?:[A-Z]{1,3})?|\d{3,8})\b(?!-)")          # initial and surname, stamps
SDR_CUE = re.compile(r"(?i)(?:\b(?:BY:?|TECH\.?|MECH\.?|INSPECTOR|WITH|CAPT(?:AIN)?\.?|F/?O|F/?A|ATTENDANTS?|PASSENGER|PAX|DOM|AMT|CONTACTED|CALLED|MR\.?|MRS\.?|MS\.?|ENGINEER|PILOT|DISPATCHER|CONTROLLER|MANAGER|SUPERVISOR|NAME:?|SFOLM)\s+|\()([A-Z]{3,})\b(?:[ ,.]+(?:[A-Z]\.? )?([A-Z]{3,})\b)?")
NOT_NAMES = re.compile(r"(?i)\beddy[- ]cur\w*|\bMEL C\w+|\b(?:MIA|DALLAS|DENVER|LEA|MEG)\b")          # tests, lists and airports that look like first names
def names_staff(t):
    """Whether a report seems to name a mechanic, an inspector or another person, or gives their number. Such reports are left out, false alarms included."""
    if SDR_PRIVATE.search(t) or SDR_SIGNED.search(t.upper()): return True
    t = NOT_NAMES.sub("x", t); F, S, W = name_lists(); N = lambda w: bool(w) and w.lower() not in W and (w.lower() in F or w.lower() in S)
    return bool(named(t)) or any(N(m.group(1)) for m in SDR_CUE.finditer(t))
def sdr_text(x, n=1000):
    """The report without registration numbers, contact details and the manual references that give the system away."""
    t = re.sub(r"\ufffd+|\S+@\S+|\(?\b\d{3}\)?[-. ]\d{3}[-. ]\d{4}\b", "[removed]", clean(x["text"]).strip('"'))
    t = re.sub(r"(?i)\bN\d{3,5}[A-Z]{0,2}\b|\bN\d{1,2}[A-Z]{2}\b", "[registration]", t); t = re.sub(r"(?<![\d-])\d\d-\d\d[\dA-Z]?\b(?:-[\dA-Z]+)*", "[reference]", t)
    t = re.sub(r"(?i)\b(?:ATA|JASC)(?: (?:code|chapter|system))?:?[ -]*\d+(?:-\d+)*|\bchapter \d+", "[reference]", t); return clean(re.sub(r"\b%s\b" % re.escape(x["jasc"] or "?"), "[reference]", t), n)
def sdr_head(x): return "Aircraft: %s %s\nPart: %s" % (x["make"], x["model"], clean(x["part"], 60).lower() or "not named")
@family("aircraft_defect_system", "aircraft-parts", "choice", "publisher_field", "classify", "Under which aircraft system is this defect report filed?", {"s" + k: v for k, v in SDR_CODED.items()}, "The first two digits of the system code (JASC) that the operator put on the service difficulty report. References to manuals, which repeat the code, are masked in the text. Systems with few reports are left out, and so is chapter 79, engine oil, which overlaps with code 7261 in the engine chapter.",
        ["faa-service-difficulty-reports"], balance=8.0, cap=20000, decision="Code a defect report so that failures can be counted by system")
def _():
    for x in rows("select * from {faa-service-difficulty-reports} order by id, text"):
        k = (x["jasc"] or "")[:2]; t = sdr_text(x)
        if k in SDR_CODED and not names_staff(x["text"]) and len(re.sub(r"\[\w+\]", "", t)) >= 60: yield Cand(x["aircraft"] or x["id"], "%s\nReport: %s" % (sdr_head(x), t), "s" + k, None, x["id"], SDR, {"jasc_code": x["jasc"], "report": x["id"]}, date=sdr_date(x["date"]))
SDR_END = dt.date(2026, 10, 1)
@family("aircraft_defect_comes_back", "aircraft-parts", "noul", "later_record", "forecast", "Did the same aircraft have another defect report in the same subsystem within the next 60 days?", {"yes": "Another report followed after 2 to 60 days", "no": "No other report in that time"},
        "The later service difficulty reports of the same aircraft with the same four-digit system code (JASC). Only systems are used, not structure, and only reports from July 2025 to 1 October 2026, so that late reports had time to arrive. The earlier reports and the share on other aircraft come from the same data and were settled before the date of the report.", ["faa-service-difficulty-reports"], balance=1.5, cap=16000, decision="Pick the repairs that need a second look")
def _():
    G = defaultdict(dict); D = lambda x: dt.date.fromisoformat(sdr_date(x["date"]))
    for x in rows("select * from {faa-service-difficulty-reports} where aircraft<>'' and kind='A' order by id, text"):
        k = x["jasc"] or ""
        if k[:2] in SYSTEMS and (k[:2] < "50" or k[:2] > "70"): G[x["aircraft"], k].setdefault(D(x), x)
    past = defaultdict(list)          # for each code: day, aircraft, and whether another report followed within 2 to 60 days
    for (a, k), g in G.items():
        for d in g:
            n = min(((e - d).days for e in g if e > d), default=99)
            if n >= 2: past[k].append((d, a, n <= 60))
    for v in past.values(): v.sort()
    for (a, k), g in sorted(G.items()):
        days = sorted(g)
        for d in days:
            P = [b for e, c, b in past[k] if c != a and (d - e).days > 60][-40:]; x = g[d]; t = sdr_text(x, 900)
            if d > SDR_END or d < SDR_FROM + dt.timedelta(180) or len(t) < 60 or names_staff(x["text"]): continue
            before = [e for e in days if 0 < (d - e).days <= 180]; after = [e for e in days if 0 < (e - d).days <= 60]
            if after and (after[0] - d).days < 2: continue                    # a report on the next day is often the same event
            old = "\n".join("- %d days before: %s, %s" % ((d - e).days, clean(g[e]["part"], 40).lower() or "part not named", clean(g[e]["condition"], 40).lower() or "condition not given") for e in before[-6:])
            hrs = "\nFlight hours: %s" % num(float(x["hours"]), 0) if re.fullmatch(r"\d+(?:\.\d+)?", x["hours"] or "") and float(x["hours"]) > 0 else ""
            yield Cand(a, "%s%s\nDate: %s\nSystem: %s, code %s\nCondition: %s\nReport: %s\nOther aircraft with the same code: %s\nReports with the same code on this aircraft in the 180 days before%s" % (sdr_head(x), hrs, d.isoformat(), SYSTEMS[k[:2]], k, clean(x["condition"], 40).lower() or "not given", t, "in %d of the last %d cases another report followed within 60 days" % (sum(P), len(P)) if len(P) >= 10 else "too few earlier cases", ":\n" + old if old else ": none"),
                       "yes" if after else "no", None, x["id"], SDR, {"next_report": g[after[0]]["id"] if after else None, "days_later": (after[0] - d).days if after else None}, date=(d + dt.timedelta(60)).isoformat())
