"""Medicines and medical devices: approval, recalls, incident reports, labels and packs. Products and their regulation, not patient care."""
import csv, datetime, io, json, os, re, zipfile
from collections import Counter, defaultdict
from ..core import *
from ..families.util import rows, YN
from ..private import named
from ..sources import sector, source

sector("pharma-devices", "Medicines & medical devices", ["3254", "3391"], "Regulatory affairs, quality and safety of medicines and medical devices.", {
    "device-approval": "Device classification & clearance",
    "device-vigilance": "Device recalls & incident reports",
    "medicine-approval": "Medicine approval & development plans",
    "medicine-labels-packs": "Medicine labels, packs & alerts",
})

# ------------------------------------------------------------------ sources
CC0 = ("US Food and Drug Administration", "CC0 1.0 (openFDA)", "https://open.fda.gov/license/")
OF = "https://download.open.fda.gov/"
API = "https://api.fda.gov/"
def stream(p):
    """Records of a zipped openFDA file, one at a time, without holding the whole file in memory."""
    f = io.TextIOWrapper(zipfile.ZipFile(p).open(zipfile.ZipFile(p).namelist()[0]), "utf8"); D = json.JSONDecoder(); b = ""; mark = '"results": ['
    while mark not in b:
        t = f.read(1 << 16)
        if not t: raise ValueError("no results in %s" % p)
        b += t
    b = b[b.rindex(mark) + len(mark):]
    while True:
        b = b.lstrip(" \n\r\t,")
        if b[:1] == "]": return
        try: x, i = D.raw_decode(b)
        except json.JSONDecodeError:
            t = f.read(1 << 20)
            if not t: raise ValueError("%s ends early" % p)
            b += t; continue
        yield x; b = b[i:]
def openfda(get, path):
    p = get.file(OF + path); yield from stream(p); os.remove(p)
take = lambda x, ks: {k: x.get(k) for k in ks.split()}

@source("fda-device-classification", "pharma-devices", *CC0, "https://open.fda.gov/apis/device/classification/")
def _(get):
    for x in openfda(get, "device/classification/device-classification-0001-of-0001.json.zip"):
        yield take(x, "product_code device_name definition device_class medical_specialty_description review_panel regulation_number implant_flag life_sustain_support_flag submission_type_id")

@source("fda-510k", "pharma-devices", *CC0, "https://open.fda.gov/apis/device/510k/", note="Contact persons and addresses are not kept.")
def _(get):
    for x in openfda(get, "device/510k/device-510k-0001-of-0001.json.zip"):
        yield {**take(x, "k_number device_name applicant product_code advisory_committee_description clearance_type third_party_flag expedited_review_flag statement_or_summary country_code date_received decision_date decision_code"), **{k: x["openfda"].get(j) for k, j in (("type_name", "device_name"), ("device_class", "device_class"), ("regulation_number", "regulation_number"))}}

@source("fda-device-recalls", "pharma-devices", *CC0, "https://open.fda.gov/apis/device/recall/", note="Contact details are not kept.")
def _(get):
    for x in openfda(get, "device/recall/device-recall-0001-of-0001.json.zip"):
        r = take(x, "product_res_number res_event_number product_code k_numbers event_date_initiated event_date_posted event_date_terminated recalling_firm product_description reason_for_recall root_cause_description action product_quantity distribution_pattern code_info")
        r["k_numbers"] = ",".join(r["k_numbers"] or []); r["code_info"] = (r["code_info"] or "")[:3000]; r["type_name"] = x.get("openfda", {}).get("device_name"); yield r

MINOR = re.compile(r"(?i)\b(child|children|infants?|bab(?:y|ies)|neonat\w*|newborn|p(?:a)?ediatric\w*|toddler|teen\w*|adolescen\w*|minor patient|boy|girl|school|fetus|fetal|foetal|\d+[- ](?:day|week|month)s?[- ]old|(?:[1-9]|1[0-7])[- ]years?[- ]old|sexual\w*|suicid\w*)\b")
MAUDE = ["2016q2/device-event-0002-of-0003", "2019q2/device-event-0002-of-0003", "2022q3/device-event-0004-of-0008", "2025q2/device-event-0003-of-0007", "2026q1/device-event-0005-of-0009", "2026q3/device-event-0002-of-0013", "2026q3/device-event-0009-of-0013"]
@source("fda-device-incident-reports", "pharma-devices", *CC0, "https://open.fda.gov/apis/device/event/", note="Seven parts of the MAUDE file. The FDA removes names from the narratives. Reports that mention a minor are not kept, and at most 60 reports for one brand and part are, except deaths. Contact persons are not kept.")
def _(get):
    parts = [p["file"] for p in get.json(API + "download.json")["results"]["device"]["event"]["partitions"]]
    for part in MAUDE:
        q, n = part.split("/"); no = int(n.split("-")[2]); ps = sorted(p for p in parts if "/%s/" % q in p); p = ps[min(no, len(ps)) - 1]; seen = Counter()
        for x in openfda(get, p[len(OF):]):
            t = " ".join(m.get("text") or "" for m in x.get("mdr_text") or [] if m.get("text_type_code") == "Description of Event or Problem"); d = (x.get("device") or [{}])[0]; w = (x.get("patient") or [{}])[0]; a = str(w.get("patient_age") or "")
            if x.get("event_type") not in ("Malfunction", "Injury", "Death") or not 100 < len(t) < 2500 or MINOR.search(t) or MINOR.search(d.get("generic_name") or ""): continue
            if re.search(r"MO|DA|WK|HR", a) or (re.match(r"\d+", a) and int(re.match(r"\d+", a).group()) < 18): continue
            k = (d.get("brand_name") or "").lower()[:14]; seen[k] += 1
            if x["event_type"] != "Death" and seen[k] > 60: continue
            yield {**take(x, "mdr_report_key event_type date_received date_manufacturer_received date_of_event report_source_code"), "report_type": ",".join(filter(None, x.get("type_of_report") or [])), "problems": "|".join(filter(None, x.get("product_problems") or [])), "patient_problems": "|".join(filter(None, w.get("patient_problems") or [])),
                   "brand": d.get("brand_name"), "generic": d.get("generic_name"), "product_code": d.get("device_report_product_code"), "type_name": (d.get("openfda") or {}).get("device_name"), "text": t}

@source("fda-drug-approvals", "pharma-devices", *CC0, "https://open.fda.gov/apis/drug/drugsfda/")
def _(get):
    for x in openfda(get, "drug/drugsfda/drug-drugsfda-0001-of-0001.json.zip"):
        o = [s for s in x.get("submissions", []) if s["submission_type"] == "ORIG" and s.get("submission_status") == "AP"]
        yield {"application": x["application_number"], "sponsor": x.get("sponsor_name"), "originals": json.dumps([take(s, "submission_number submission_status_date submission_class_code_description review_priority") for s in o]), "products": json.dumps([{**take(p, "brand_name dosage_form route marketing_status"), "ingredients": [[i.get("name"), i.get("strength")] for i in p.get("active_ingredients") or []]} for p in x.get("products", [])])}

@source("fda-orange-book", "pharma-devices", *CC0, "https://open.fda.gov/apis/drug/orangebook/", note="Only products with a listed patent or exclusivity.")
def _(get):
    for x in openfda(get, "drug/orangebook/drug-orangebook-0001-of-0001.json.zip"):
        if x.get("patents") or x.get("exclusivity"):
            p = x["products"][0]; yield {**take(p, "brand_name application_type application_number dosage_form route"), "product_number": x["product_number"], "approval_date": x.get("approval_date"), "ingredients": json.dumps([[i["name"], i.get("strength")] for i in p["active_ingredients"]]), "patents": json.dumps([[q["patent_number"], q["expiration_date"], bool(q.get("patent_delist_flag"))] for q in x.get("patents", [])]), "exclusivity": json.dumps([[q["exclusivity_code"], q["exclusivity_expiration_date"]] for q in x.get("exclusivity", [])])}

@source("fda-ndc-directory", "pharma-devices", *CC0, "https://open.fda.gov/apis/drug/ndc/")
def _(get):
    for x in openfda(get, "drug/ndc/drug-ndc-0001-of-0001.json.zip"):
        yield {**take(x, "product_ndc brand_name generic_name labeler_name dosage_form marketing_category marketing_start_date product_type"), "route": ", ".join(x.get("route") or []), "ingredients": json.dumps([[i["name"], i.get("strength")] for i in x.get("active_ingredients") or []]), "packages": json.dumps([[p["package_ndc"], p.get("description"), p.get("marketing_start_date")] for p in x.get("packaging") or []]), "rxcui": ",".join((x.get("openfda") or {}).get("rxcui") or []), "set_id": ((x.get("openfda") or {}).get("spl_set_id") or [""])[0]}

SECTION = {"indications_and_usage": "Indications and usage", "dosage_and_administration": "Dosage and administration", "contraindications": "Contraindications", "warnings_and_cautions": "Warnings and precautions", "adverse_reactions": "Adverse reactions", "drug_interactions": "Drug interactions", "pregnancy": "Pregnancy", "pediatric_use": "Pediatric use", "geriatric_use": "Geriatric use", "drug_abuse_and_dependence": "Drug abuse and dependence", "overdosage": "Overdosage", "description": "Description", "mechanism_of_action": "Mechanism of action", "pharmacokinetics": "Pharmacokinetics", "carcinogenesis_and_mutagenesis_and_impairment_of_fertility": "Carcinogenesis, mutagenesis, impairment of fertility", "clinical_studies": "Clinical studies", "how_supplied": "How supplied", "information_for_patients": "Patient counseling information"}
@source("fda-drug-labels", "pharma-devices", *CC0, "https://open.fda.gov/apis/drug/label/", note="Four of the fourteen parts. Prescription labels with at least ten of the numbered sections, at most three labels for one generic name.")
def _(get):
    seen = Counter()
    for i in (2, 6, 10, 13):
        for x in openfda(get, "drug/label/drug-label-%04d-of-0014.json.zip" % i):
            o = x.get("openfda") or {}; g = ((o.get("generic_name") or [""])[0]).lower(); s = [k for k in SECTION if x.get(k)]
            if not g or len(s) < 10 or "HUMAN PRESCRIPTION DRUG" not in (o.get("product_type") or []): continue
            seen[g] += 1
            if seen[g] > 3: continue
            for k in s: yield {"set_id": x["set_id"], "effective": x["effective_time"], "generic": g, "brand": (o.get("brand_name") or [""])[0], "section": k, "text": " ".join(x[k])[:4000]}

EMA = ("European Medicines Agency", "EMA legal notice: may be reproduced and distributed for any purpose, commercial use included, with acknowledgement", "https://www.ema.europa.eu/en/about-us/about-website/legal-notice"); EMAR = "https://www.ema.europa.eu/en/documents/report/"
@source("ema-paediatric-plans", "pharma-devices", *EMA, "https://www.ema.europa.eu/en/medicines/download-medicine-data", note="Contact details are not kept.")
def _(get):
    for x in get.json(EMAR + "medicines-output-paediatric_investigation_plans-output-json-report_en.json")["data"]: yield {k: v for k, v in x.items() if k != "contact_for_public_enquiries"}
@source("ema-orphan-designations", "pharma-devices", *EMA, "https://www.ema.europa.eu/en/medicines/download-medicine-data")
def _(get): yield from get.json(EMAR + "medicines-output-orphan_designations-json-report_en.json")["data"]

@source("mhra-safety-alerts", "pharma-devices", "Medicines and Healthcare products Regulatory Agency (UK)", "Open Government Licence v3.0", "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/", "https://www.gov.uk/drug-device-alerts", note="Alerts, recalls and Drug Safety Update articles. The weekly lists of field safety notices are left out.")
def _(get):
    import urllib.error
    for f in ("medical_safety_alert", "drug_safety_update"):
        for s in range(0, 3000, 500):
            R = get.json("https://www.gov.uk/api/search.json?filter_format=%s&count=500&start=%d&order=public_timestamp&fields=title,alert_type" % (f, s))["results"]
            for x in R:
                if "field-safety-notices" in (x.get("alert_type") or []): continue
                try: d = get.json("https://www.gov.uk/api/content" + x["_id"])
                except urllib.error.HTTPError: continue
                b = (d.get("details") or {}).get("body") or ""; b = re.sub(r"(?s)<table.*?</table>", "\n", b); b = re.sub(r"</(p|li|h\d|tr)>", "\n", b); b = html.unescape(re.sub(r"<[^>]+>", "", b)); m = d["details"].get("metadata") or {}
                yield {"id": x["_id"], "title": d["title"], "kind": f, "alert_type": m.get("alert_type"), "date": m.get("issued_date") or m.get("first_published_at") or (d.get("first_published_at") or "")[:10], "text": b}
            if len(R) < 500: break

@source("nlm-rxnorm-prescribable", "pharma-devices", "US National Library of Medicine", "US public domain: RxNorm Current Prescribable Content, no licence required", "https://www.nlm.nih.gov/research/umls/rxnorm/docs/prescribe.html", "https://lhncbc.nlm.nih.gov/RxNav/APIs/PrescribableAPIs.html")
def _(get):
    for t in ("SCD", "SBD"):
        for x in get.json("https://rxnav.nlm.nih.gov/REST/Prescribe/allconcepts.json?tty=" + t)["minConceptGroup"]["minConcept"]: yield x

@source("health-canada-drug-products", "pharma-devices", "Health Canada", "Open Government Licence - Canada", "https://open.canada.ca/en/open-government-licence-canada", "https://open.canada.ca/data/en/dataset/bf55e42a-63cb-4556-bfd8-44f26e5a36fe")
def _(get):
    z = zipfile.ZipFile(get.file("https://open.canada.ca/data/dataset/bf55e42a-63cb-4556-bfd8-44f26e5a36fe/resource/b05ae610-0366-478f-993f-b4afbdaadbc6/download/allfiles.zip"))
    T = lambda n: list(csv.reader(io.TextIOWrapper(z.open(n + ".txt"), "utf8"))); by = defaultdict(lambda: defaultdict(list))
    for n, f in (("form", lambda r: r[2]), ("route", lambda r: r[2]), ("schedule", lambda r: r[1]), ("ther", lambda r: "%s %s" % (r[1], r[2])), ("status", lambda r: "%s %s" % (r[2], r[3]) if r[1] == "Y" else ""), ("ingred", lambda r: ("%s %s %s%s" % (r[2], r[4], r[5], " / %s %s" % (r[7], r[9]) if r[9] and r[9] != "%" else "")).strip())):
        for r in T(n):
            if f(r): by[r[0]][n].append(f(r))
    for r in T("drug"): yield {"code": r[0], "category": r[2], "din": r[3], "brand": r[4], "descriptor": r[5], "ai_group": r[10], **{k: "|".join(dict.fromkeys(by[r[0]][k])) for k in ("form", "route", "schedule", "ther", "status", "ingred")}}

# ------------------------------------------------------------------ helpers
def day(s):
    """2024-07-03, 20240703, 03/07/2024 (day first) or a date -> date, else None."""
    s = str(s or "").strip()[:10]; m = re.fullmatch(r"(\d{4})-?(\d\d)-?(\d\d)", s) or re.fullmatch(r"(\d\d)/(\d\d)/(\d{4})", s)
    if not m: return None
    a, b, c = map(int, m.groups())
    try: return datetime.date(a, b, c) if a > 31 else datetime.date(c, b, a)
    except ValueError: return None
long = lambda d: "%d %s %d" % (d.day, MON[d.month - 1], d.year)
link = lambda path, field, v: '%s%s.json?search=%s:"%s"' % (API, path, field, v)
caps = lambda s: s.capitalize() if s and s.upper() == s else (s or "")
STOP = set("system device devices kit set for and with the use other than not non clinical medical type unit test tests instrument instruments accessories accessory component components general purpose single multi reagent assay analyzer model series product products new surgery surgical plastic hospital".split())
stems = lambda s: {w[:7] for w in re.findall(r"[a-z]{4,}", (s or "").lower()) if w not in STOP}

CONTACT = re.compile(r"[\w.+-]+@[\w-]+\.\w|(?<![\d-])\(?\d{3}\)?[-. ]{1,2}\d{3}[-. ]\d{4}(?![\d-])")      # e-mail addresses and phone numbers: such records are left out

# ------------------------------------------------------------------ device approval
DCL = {"1": "Class I: low risk, general controls are enough", "2": "Class II: moderate risk, special controls", "3": "Class III: high risk, premarket approval as the rule"}
NOCLASS = re.compile(r"(?i)\bclass(?:ified|ification)?\b|premarket|510\s*\(k\)|\bPMA\b|exempt|special controls?|\bCFR\b|de novo|product code|https?:|guidance (?:entitled|document)")
def devices():
    for x in rows("select * from {fda-device-classification} order by product_code"):
        d = clean(x["definition"], 900); d = " ".join(s for s in re.split(r"(?<=[.;])\s+", d) if not NOCLASS.search(s)); yield x, d
@family("device_risk_class", "device-approval", "score", "publisher_field", "classify", "In which risk class does the FDA place this type of device?", DCL,
        "The device class in the FDA's product classification database. Sentences that name a class or a premarket route are removed from the description.", ["fda-device-classification"], cap=9000, decision="Set the risk class of a device before choosing the route to market")
def _():
    for x, d in devices():
        if x["device_class"] not in DCL or len(x["device_name"]) < 8: continue
        s = "Type of device: %s%s%s" % (x["device_name"], "\nDescription: " + d if len(d) > 40 else "", "\nIt is an implant." if x["implant_flag"] == "Y" else "")
        yield Cand("reg:" + (x["regulation_number"] or x["product_code"]), s, x["device_class"], None, x["product_code"], link("device/classification", "product_code", x["product_code"]), {"device_class": x["device_class"], "regulation": x["regulation_number"]})

PANEL = ["Anesthesiology", "Cardiovascular", "Clinical Chemistry", "Clinical Toxicology", "Dental", "Ear, Nose, Throat", "Gastroenterology, Urology", "General Hospital", "General, Plastic Surgery", "Hematology", "Immunology", "Microbiology", "Neurology", "Obstetrics/Gynecology", "Ophthalmic", "Orthopedic", "Pathology", "Physical Medicine", "Radiology"]
key = lambda s: re.sub(r"\W+", "_", s.lower()).strip("_")
@family("device_review_panel", "device-approval", "choice", "publisher_field", "classify", "Under which medical specialty does the FDA's classification list this type of device?", {key(p): p for p in PANEL},
        "The medical specialty field of the FDA's product classification database.", ["fda-device-classification"], decision="Send a device file to the right review panel")
def _():
    for x, d in devices():
        if x["medical_specialty_description"] in PANEL and len(x["device_name"]) >= 8:
            yield Cand("reg:" + (x["regulation_number"] or x["product_code"]), "Type of device: %s%s" % (x["device_name"], "\nDescription: " + d if len(d) > 40 else ""), key(x["medical_specialty_description"]), None, x["product_code"], link("device/classification", "product_code", x["product_code"]), {"medical_specialty": x["medical_specialty_description"], "regulation": x["regulation_number"]})

@family("device_type_for_clearance", "device-approval", "choice", "publisher_field", "match", "Under which of these device types did the FDA clear this product?", {},
        "The product code the FDA assigned to the 510(k) clearance, by its name in the classification database. Wrong options are types from the same medical specialty, under other regulations, that share words with the product's name or with the right type. Types with nearly the same name as the right one are left out, and so are products whose name shares no word with their type.", ["fda-510k", "fda-device-classification"], decision="Choose the product code for a new device")
def _():
    C = {x["product_code"]: x for x in rows("select * from {fda-device-classification}")}; V = Counter(w for x in C.values() for w in stems(x["device_name"])); by = defaultdict(list)
    for c, x in sorted(C.items()): by[x["review_panel"]].append((x["regulation_number"] or c, x["device_name"], stems(x["device_name"])))
    for x in rows("select * from {fda-510k} where decision_date>='1995-01-01' order by k_number"):
        c = C.get(x["product_code"]); n = clean(x["device_name"], 220); w = {s for s in stems(n) if s in V}
        if not c or len(w) < 2: continue
        me = stems(c["device_name"]); r = rng("dtype", x["k_number"])
        if not me & w or c["device_name"].lower() in n.lower() or n.lower() in c["device_name"].lower(): continue
        near = sorted((( -len(s & w) - .6 * len(s & me), r.random(), d) for g, d, s in by[c["review_panel"]] if g != (c["regulation_number"] or x["product_code"]) and s and len(s & me) < .6 * len(s | me) and (s & (w | me))))[:14]
        if len(near) < 5: continue
        o, l = lettered(r, c["device_name"], [z[2] for z in r.sample(near, 5)])
        if len(o) < 6: continue
        yield Cand(x["k_number"], "Product: %s\nSpecialty: %s" % (n, x["advisory_committee_description"]), l, o, x["k_number"], link("device/510k", "k_number", x["k_number"]), {"product_code": x["product_code"], "regulation": x["regulation_number"]}, date=str(x["decision_date"])[:10])

def clearances(since):
    for x in rows("select * from {fda-510k} where decision_date>='%s-01-01' and date_received is not null and type_name is not null and clearance_type in ('Traditional','Special','Abbreviated') order by k_number" % since):
        a, b = day(x["date_received"]), day(x["decision_date"])
        if a and b and 0 < (b - a).days < 1500: yield x, a, b
def about(x, a): return "Product: %s\nType: %s\nSpecialty: %s\nSubmission: %s 510(k)%s, received %s %d%s" % (clean(x["device_name"], 160), x["type_name"], x["advisory_committee_description"], x["clearance_type"].lower(), ", reviewed by an accredited third party" if x["third_party_flag"] == "Y" else "", MON[a.month - 1], a.year, "" if x["country_code"] == "US" else ", applicant outside the US")
@family("device_cleared_within_90_days", "device-approval", "noul", "later_record", "forecast", "Did the FDA clear this device within 90 calendar days of receiving the submission?", {"yes": "Yes, within 90 days", "no": "No, it took longer"},
        "The decision date in the FDA's 510(k) database, compared with the date received. Only submissions that were cleared are in the database. The decision date is withheld.", ["fda-510k"], cap=16000, balance=1.0, decision="Plan a launch date around a premarket review")
def _():
    typ = defaultdict(list)
    for x, a, b in sorted(clearances("2004"), key=lambda z: (z[1], z[0]["k_number"])):
        h_ = [d for d0, d in typ[x["product_code"]] if d0 < a and (a - d0).days < 1826]; n = (b - a).days
        if a.year >= 2010: yield Cand(x["k_number"], about(x, a) + "\nEarlier clearances of this type, last five years: %d%s" % (len(h_), ", median review %d days" % sorted(h_)[len(h_) // 2] if len(h_) > 2 else ""), "yes" if n <= 90 else "no", None, x["k_number"], link("device/510k", "k_number", x["k_number"]), {"received": str(a), "decided": str(b), "days": n}, date=str(b))
        typ[x["product_code"]].append((b, n))

@family("cleared_device_later_recalled", "device-approval", "noul", "later_record", "forecast", "Was this device recalled within five years of its clearance?", {"yes": "Yes, a recall names this clearance", "no": "No recall within five years"},
        "The FDA's device recall database, joined by the 510(k) number that the recall names. A device without a match had no recall on record that names its clearance; a recall that names no clearance number would be missed.", ["fda-510k", "fda-device-recalls"], balance=1.0, decision="Decide which newly cleared devices to watch more closely")
def _():
    F = {}; T = defaultdict(list); seen = set()
    for x in rows("select * from {fda-device-recalls} where event_date_initiated is not null order by event_date_initiated,product_res_number"):
        d = day(x["event_date_initiated"])
        if (x["res_event_number"], x["product_code"]) not in seen: seen.add((x["res_event_number"], x["product_code"])); T[x["product_code"]].append(d)
        for k in (x["k_numbers"] or "").split(","): F.setdefault(k, (d, x["product_res_number"]))
    A = defaultdict(list); K = Counter(); P = []
    for x, a, b in clearances("2003"):
        if b.year <= 2021: P.append((x, a, b))
    for x, a, b in P: K[x["product_code"], b.year] += 1
    for x, a, b in P:
        f = F.get(x["k_number"])
        if f and not 0 <= (f[0] - b).days <= 1826: continue      # recalled before the decision date or after five years: left out
        n = sum(0 < (b - d).days <= 1826 for d in T[x["product_code"]])
        yield Cand(x["k_number"], about(x, a).replace("received", "cleared in %d, received" % b.year) + "\nRecalls of this type of device in the five years before: %d\nClearances of this type in the same year: %d" % (n, K[x["product_code"], b.year]), "yes" if f else "no", None, x["k_number"], link("device/510k", "k_number", x["k_number"]), {"cleared": str(b), "recall_started": str(f[0]) if f else None, "recall": f[1] if f else None}, date=str(f[0] if f else b.replace(year=b.year + 5, day=min(b.day, 28))))

# ------------------------------------------------------------------ device recalls and incident reports
RC = {"device": ("The device itself: its design, material, components or the way it is made", ["Device Design", "Component design/selection", "Nonconforming Material/Component", "Material/Component Contamination", "Mixed-up of materials/components", "Process control", "Process design", "Process change control", "Component change control", "Equipment maintenance"]),
      "software": ("The software: its design, change or installation", ["Software design", "Software change control", "Software Design Change", "Software Manufacturing/Software Deployment", "Software design (manufacturing process)", "Software in the Use Environment"]),
      "packaging": ("The packaging: its design, process or change", ["Packaging", "Packaging process control", "Package design/selection", "Packaging change control"]), "labeling": ("The labeling: content, design, mix-up or expiration date", ["Error in labeling", "Labeling design", "Labeling Change Control", "Labeling mix-ups", "Labeling False and Misleading", "Incorrect or no expiration date"]), "no_authorization": ("Missing marketing authorization", ["No Marketing Application", "PMA"])}
RCX = {"device": r"software|firmware|algorithm|label|packag|pouch|tray|instructions for use|\bIFU\b|expir|510\(k\)|clearance|premarket", "software": r"label|packag", "packaging": r"software|label", "labeling": r"software|firmware"}
@family("device_recall_cause", "device-vigilance", "choice", "publisher_field", "classify", "Where did the cause of this device recall lie, by the root cause that was recorded?", {k: v[0] for k, v in RC.items()},
        "The root cause that the FDA recorded for the recall, in 28 of its categories put into five groups. Recalls coded 'other', 'unknown', 'employee error' or 'under investigation' are left out, and so are events with more than one group and reasons that also use words of another group.", ["fda-device-recalls"], decision="Send a recall to the team that has to fix the cause")
def _():
    inv = {c: k for k, v in RC.items() for c in v[1]}; E = defaultdict(set); S = set(); R = list(rows("select * from {fda-device-recalls} where length(reason_for_recall)>50 order by product_res_number"))
    for x in R: E[x["res_event_number"]].add(inv.get(x["root_cause_description"]))
    for x in R:
        k = inv.get(x["root_cause_description"]); q = (x["res_event_number"], x["reason_for_recall"])
        if not k or CONTACT.search(x["product_description"] + x["reason_for_recall"]) or len(E[x["res_event_number"]]) > 1 or q in S or (k in RCX and re.search("(?i)" + RCX[k], x["reason_for_recall"])): continue
        S.add(q); yield Cand("event:%s" % x["res_event_number"], "Product: %s\nType of device: %s\nReason for the recall: %s" % (clean(x["product_description"], 300), x["type_name"] or "not stated", clean(x["reason_for_recall"], 1100)), k, None, x["product_res_number"], link("device/recall", "product_res_number", x["product_res_number"]), {"root_cause": x["root_cause_description"], "event": x["res_event_number"]}, date=str(x["event_date_posted"] or x["event_date_initiated"])[:10])

NOTSAY = "The record does not say"
PRIVATE = re.compile(r"(?i)@|\d{3}[-.) ]+\d{3}[-. ]\d{4}|\b(?:contact|attention|attn|call(?:ing)?|e-?mail|phone|fax|address|mr|ms|dr)\b")
ANYDAY = re.compile(r"(?i)\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b|\b(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.? \d{1,2}\b|\b\d{1,2}(?:st|nd|rd|th)?[ -](?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)")
def forms(d): return [str(d), long(d), "%s %d, %d" % (MON[d.month - 1], d.day, d.year), "%d/%d/%d" % (d.month, d.day, d.year), "%d/%d/%02d" % (d.month, d.day, d.year % 100), "%02d/%02d/%d" % (d.month, d.day, d.year), "%02d/%02d/%02d" % (d.month, d.day, d.year % 100), "%s %d" % (MON[d.month - 1], d.day), "%s %d" % (MON[d.month - 1][:3], d.day)]
@family("recall_record_answer", "device-vigilance", "choice", "injected_error", "read", "Which answer to the question at the end is right, going only by this recall record?", {},
        "A field of the FDA's recall record: units covered, day the recall began, day it ended, or premarket number. In about four of ten items code removed the line that holds the field, and then the right answer is that the record does not say. Records that repeat the value elsewhere are left out, and so are questions about the first day when the text gives other dates. Sentences with contact details are removed. Wrong options are other values from the record or changed values.", ["fda-device-recalls"], cap=20000, decision="Answer a question about a recall from its record, or say that the record is silent")
def _():
    seen = set()
    for x in rows("select * from {fda-device-recalls} where event_date_posted is not null and length(action)>80 order by product_res_number"):
        if x["res_event_number"] in seen: continue
        r = rng("rra", x["product_res_number"]); D = {k: day(x["event_date_" + k]) for k in ("initiated", "posted", "terminated")}; q = re.fullmatch(r"([\d,]{2,11})( [A-Za-z ]{3,25})?\.?", (x["product_quantity"] or "").strip()); ks = [k for k in (x["k_numbers"] or "").split(",") if re.fullmatch(r"K\d{6}", k)]
        F = {"units": ("Units covered", q.group() if q else None), "initiated": ("Recall started by the firm", long(D["initiated"]) if D["initiated"] else None), "terminated": ("Recall terminated", long(D["terminated"]) if D["terminated"] else None), "premarket": ("Premarket clearance", ks[0] if len(ks) == 1 else None)}
        can = [k for k, v in F.items() if v[1]]
        if len(can) < 2: continue
        k = r.choice(can); right = F[k][1]; did = " ".join(z for z in re.split(r"(?<=[.!?:])\s+|\n", x["action"]) if not PRIVATE.search(z) and not named(z)); body = [("Product", clean(x["product_description"], 350)), ("Reason", clean(x["reason_for_recall"], 500)), ("What the firm did", clean(did, 900)), ("Codes", clean(x["code_info"], 200)), ("Distribution", clean(x["distribution_pattern"], 200)), ("Posted by the FDA", long(D["posted"]))] + [v for v in F.values() if v[1]]
        rest = "\n".join(v for n, v in body if n != F[k][0]).lower()
        if k == "units":
            if re.sub(r"\D", "", right) in re.sub(r"(?<=\d),(?=\d)", "", rest) or re.search(r"\b(?:units?|pieces|devices|kits|boxes) (?:were|was|have been)? ?(?:distributed|sold|shipped)|\d units", rest): continue
            n = re.sub(r"\D", "", right); u = q.group(2) or ""; w = set()
            while len(w) < 3:
                i = r.randrange(len(n)); m = n[:i] + r.choice([c for c in "123456789" if c != n[i]]) + n[i + 1:] + ("0" if r.random() < .15 else ""); w.add(("{:,}".format(int(m)) if "," in q.group(1) or int(m) > 9999 and "," in right else m) + u)
        elif k == "premarket":
            if right.lower() in rest or "510(k)" in rest or "510k" in rest: continue
            w = set()
            while len(w) < 3: i = r.randrange(2, 7); w.add(right[:i] + r.choice([c for c in "0123456789" if c != right[i]]) + right[i + 1:])
        else:
            d = D[k]
            if any(f.lower() in rest for f in forms(d)) or (k == "initiated" and ANYDAY.search(rest.replace(long(D["posted"]).lower(), "").replace((F["terminated"][1] or "-").lower(), ""))): continue
            w = {long(o) for j, o in D.items() if j != k and o and o != d}
            while len(w) < 3: w.add(long(d + datetime.timedelta(days=r.choice([-30, -14, -7, -3, 1, 5, 10, 21, 31, 60]))))
        w.discard(right); gone = r.random() < .42; r.shuffle(body); lines = [(n, v) for n, v in body if v and not (gone and n == F[k][0])]
        if any(CONTACT.search(v) for _, v in lines): continue
        ask = {"units": "How many units does the recall cover?", "initiated": "On what day did the firm start the recall?", "terminated": "On what day was the recall terminated?", "premarket": "What is the number of the device's premarket clearance?"}[k]
        o, l = lettered(r, NOTSAY if gone else right, sorted(w)[:3] + [right if gone else NOTSAY]); seen.add(x["res_event_number"])
        yield Cand("event:%s" % x["res_event_number"], "RECALL RECORD %s\n%s\n\nQUESTION\n%s" % (x["product_res_number"], "\n".join("%s: %s" % z for z in lines), ask), l, o, x["product_res_number"], link("device/recall", "product_res_number", x["product_res_number"]), {"field": F[k][0], "value": right, "removed": "%s: %s" % (F[k][0], right) if gone else None}, date=str(D["posted"]))

EV = {"Malfunction": "Malfunction: the device failed or did not work as intended, without serious injury", "Injury": "Serious injury to a patient or user", "Death": "Death of a patient"}
def incident(x): return "Device: %s (%s)\nReport: %s" % (caps(clean(x["brand"], 80)) or "not named", caps(clean(x["generic"] or x["type_name"], 90)).lower() or "type not stated", caps(clean(x["text"], 1500)))
@family("device_incident_outcome", "device-vigilance", "choice", "publisher_field", "classify", "As what type of event was this device incident reported to the FDA?", EV,
        "The event type box of the FDA's incident report form, filled in by the reporter. The FDA removed names from the narrative.", ["fda-device-incident-reports"], balance=2.5, cap=16000, decision="Decide what kind of report an incident needs, and how fast")
def _():
    n = Counter()
    for x in rows("select * from {fda-device-incident-reports} order by md5(mdr_report_key)"):
        k = ((x["brand"] or "")[:12].lower(), x["event_type"]); n[k] += 1
        if n[k] <= 25 and not CONTACT.search(x["text"]): yield Cand("mdr:" + x["mdr_report_key"], incident(x), x["event_type"], None, x["mdr_report_key"], link("device/event", "mdr_report_key", x["mdr_report_key"]), {"event_type": x["event_type"], "patient_problems": x["patient_problems"]}, date=str(day(x["date_received"]) or ""))

# Problem terms that a careful reader could take for one another share a group, and never stand together among the options.
PROBLEM = {"broken": "Break|Fracture|Crack|Material Fragmentation|Material Integrity Problem|Material Deformation|Material Twisted/Bent|Material Split, Cut or Torn|Material Rupture|Material Puncture/Hole|Degraded|Material Frayed|Bent|Naturally Worn|Peeled/Delaminated|Corroded|Detachment of Device or Device Component|Detachment Of Device Component|Material Separation|Disconnection|Loose or Intermittent Connection|Connection Problem|Component Missing|Mechanical Problem|Tear, Rip or Hole in Device Packaging",
    "leak": "Fluid/Blood Leak|Leak/Splash|Gas/Air Leak|Air Leak|Material Puncture/Hole|Material Rupture|Material Split, Cut or Torn|Crack|Air/Gas in Device", "power": "Failure to Power Up|Premature Discharge of Battery|Battery Problem|Power Problem|Loss of Power|Charging Problem|Failure to Charge|Unexpected Shutdown|Failure to Run on Battery|Electrical /Electronic Property Problem|Circuit Failure",
    "display": "No Display/Image|Display or Visual Feedback Problem|Erratic or Intermittent Display|Device Displays Incorrect Message|Poor Quality Image|Computer Software Problem|Failure to Power Up|Electrical /Electronic Property Problem", "link": "Wireless Communication Problem|Communication or Transmission Problem|Failure to Interrogate|Computer Software Problem|Application Program Problem|Computer Operating System Problem|Device Displays Incorrect Message",
    "reading": "Incorrect, Inadequate or Imprecise Result or Readings|High Test Results|Low Test Results|Incorrect Measurement|False Positive Result|False Negative Result|Imprecision|Low Readings|High Readings|Unable to Obtain Readings|Device Displays Incorrect Message|Device Sensing Problem", "flow": "Obstruction of Flow|Insufficient Flow or Under Infusion|No Flow|Complete Blockage|Partial Blockage|Improper Flow or Infusion|Failure to Infuse|Failure to Deliver|Excess Flow or Over-Infusion|Infusion or Flow Problem|Pumping Stopped|Suction Problem|Decrease in Suction",
    "pacing": "Over-Sensing|Under-Sensing|Failure to Capture|High Capture Threshold|High impedance|Low impedance|Pacing Problem|Inappropriate/Inadequate Shock/Stimulation|Failure to Sense|Signal Artifact/Noise|Impedance Problem|Device Sensing Problem|Premature Discharge of Battery", "heat": "Overheating of Device|Thermal Decomposition of Device|Temperature Problem", "alarm": "Device Alarm System|No Audible Alarm|Defective Alarm|Device Displays Incorrect Message",
    "place": "Device Dislodged or Dislocated|Migration|Malposition of Device|Positioning Failure|Device Slipped|Migration or Expulsion of Device|Positioning Problem|Unintended Movement|Loosening of Implant Not Related to Bone-Ingrowth|Failure to Osseointegrate|Loss of Osseointegration|Osseointegration Problem", "handling": "Difficult to Insert|Difficult to Remove|Failure to Advance|Physical Resistance/Sticking|Retraction Problem|Entrapment of Device|Mechanical Jam|Difficult to Open or Close|Positioning Failure|Activation Failure|Premature Activation|Failure to Fire|Failure to Form Staple|Misfire|Failure to Cut|Mechanical Problem|Break|Detachment of Device or Device Component",
    "dirt": "Contamination|Device Contamination with Chemical or Other Material|Delivered as Unsterile Product|Failure to Clean Adequately|Residue After Decontamination|Contamination /Decontamination Problem|Tear, Rip or Hole in Device Packaging|Device Reprocessing Problem"}
@family("device_problem_code", "device-vigilance", "choice", "publisher_field", "match", "Which device problem term was this incident report coded with?", {},
        "The device problem term on the FDA incident report. Only reports with exactly one term are used. Terms that mean nearly the same never stand together among the options. Wrong options are terms from other groups, first those used for the same type of device.", ["fda-device-incident-reports"], cap=20000, decision="Code an incident so that trends can be counted")
def _():
    G = defaultdict(set); [G[t].add(g) for g, v in PROBLEM.items() for t in v.split("|")]; R = [x for x in rows("select * from {fda-device-incident-reports} where problems<>'' and problems not like '%|%' order by md5(mdr_report_key)") if x["problems"] in G]
    use = defaultdict(Counter); allu = Counter(); n = Counter()
    for x in R: use[x["product_code"]][x["problems"]] += 1; allu[x["problems"]] += 1
    for x in R:
        me = x["problems"]; k = ((x["brand"] or "")[:12].lower(), me); n[k] += 1
        if n[k] > 12 or CONTACT.search(x["text"]) or named(x["text"]) or me.lower() in x["text"].lower(): continue
        r = rng("prob", x["mdr_report_key"]); w = []; used = set(G[me]); pool = [t for t, _ in use[x["product_code"]].most_common(20)]; r.shuffle(pool); far = [t for t, c in sorted(allu.items()) if c > 80]; r.shuffle(far)
        for t in pool + far:
            if len(w) < 4 and not G[t] & used: w.append(t); used |= G[t]
        if len(w) < 4: continue
        o, l = lettered(r, me, w); yield Cand("mdr:" + x["mdr_report_key"], incident(x), l, o, x["mdr_report_key"], link("device/event", "mdr_report_key", x["mdr_report_key"]), {"device_problem": me}, date=str(day(x["date_received"]) or ""))

@family("incident_report_on_time", "device-vigilance", "noul", "arithmetic", "compute", "A manufacturer has 30 calendar days to report, counted from the day after it became aware of the event. Did the FDA receive this report in time?", {"yes": "Yes, received by day 30", "no": "No, received after day 30"},
        "Day count between two dates of the FDA incident report as filed. Reports near the limit are taken more often than others.", ["fda-device-incident-reports"], numeric=True, balance=1.0, cap=16000, decision="Check that an incident report met its deadline")
def _():
    N = Counter(); C = []
    for x in rows("select * from {fda-device-incident-reports} where report_type='Initial submission' and report_source_code like 'Manu%' order by mdr_report_key"):
        a, b, e = day(x["date_manufacturer_received"]), day(x["date_received"]), day(x["date_of_event"])
        if not a or not b or a > b or (e and e > a): continue
        n = (b - a).days; y = "yes" if n <= 30 else "no"; N[y] += 1; r = rng("ontime", x["mdr_report_key"])
        if r.random() > (1 if 24 <= n <= 45 else .1 if n < 24 else .5 if n <= 90 else .1): continue
        L = [("Event", x["event_type"].lower()), ("Date of the event", long(e) if e else "not given"), ("Manufacturer became aware", long(a)), ("Report received by the FDA", long(b))]; C.append(Cand("mdr:" + x["mdr_report_key"], "Device: %s\n%s" % (caps(clean(x["brand"] or x["generic"], 80)), "\n".join("%s: %s" % z for z in L)), y, None, x["mdr_report_key"], link("device/event", "mdr_report_key", x["mdr_report_key"]), {"days": n}, date=str(b)))
    FAMILIES["incident_report_on_time"].natural = {k: round(v / sum(N.values()), 4) for k, v in N.items()}; yield from C

gs1 = lambda u: (10 - sum(int(c) * (3 if i % 2 == 0 else 1) for i, c in enumerate(u[::-1][1:])) % 10) % 10
UDI = re.compile(r"(\(01\)|UDI(?:[-/]DI)?(?: ?(?:Numbers?|Codes?|No\.?|#))?s?\s*:\s*(?:\(01\))?)\s*(\d{14})(?!\d)")
@family("real_recall_device_identifier", "device-vigilance", "noul", "arithmetic", "compute", "Is the last digit of this 14-digit device identifier the right check digit? Leave out the last digit, multiply the other 13 digits by 3, 1, 3, 1, ... 3 from the left, and add. The check digit is what must be added to reach the next multiple of ten.", {"yes": "Yes, the check digit is right", "no": "No, the check digit is wrong"},
        "Device identifiers exactly as printed in FDA recall records, after the marker (01) or 'UDI'. The wrong ones are errors in the published record, each with a valid identifier from another recall for company. The GS1 rule is computed by code.", ["fda-device-recalls"], numeric=True, balance=1.0, real=True, decision="Accept or query a device identifier in a recall notice")
def _():
    S = set()
    for x in rows("select product_res_number n,res_event_number e,product_description p,code_info c,event_date_posted d from {fda-device-recalls} where code_info like '%0%' order by product_res_number"):
        for m in UDI.finditer(x["c"] or ""):
            u = m.group(2); ok = gs1(u) == int(u[-1])
            if u in S or (ok and rng("udi", u).random() > .02): continue
            S.add(u); yield Cand("event:%s" % x["e"], "Recall %s\nProduct: %s\nDevice identifier as printed: %s" % (x["n"], clean(x["p"], 160), u), "yes" if ok else "no", None, x["n"], link("device/recall", "product_res_number", x["n"]), {"printed": m.group(), "check_digit_should_be": gs1(u)}, date=str(x["d"] or "")[:10])

# ------------------------------------------------------------------ medicine approval
ND = {"Type 1 - New Molecular Entity": ("new_molecule", "New molecular entity: no approved product has this active moiety"), "Type 2 - New Active Ingredient": ("new_salt", "New active ingredient: a new salt, ester or other form of a moiety already approved"), "Type 3 - New Dosage Form": ("new_form", "New dosage form of an approved active ingredient"), "Type 4 - New Combination": ("new_combination", "New combination of active ingredients"), "Type 5 - New Formulation or New Manufacturer": ("new_formulation", "New formulation, or a new manufacturer, of an approved ingredient and dosage form")}
SALT = set("hydrochloride sodium potassium calcium sulfate phosphate acetate maleate tartrate citrate mesylate fumarate succinate besylate bromide chloride nitrate magnesium monohydrate dihydrate anhydrous hydrobromide lactate gluconate tosylate disodium trihydrate zinc iodide acid insulin human recombinant hemihydrate dihydrochloride".split())
def moiety(n): w = [t for t in re.findall(r"[a-z]{4,}", n.lower()) if t not in SALT]; return w[0] if w else n.lower()
@family("new_drug_application_type", "medicine-approval", "choice", "publisher_field", "classify", "How did the FDA classify this new drug application when it was approved?", {v[0]: v[1] for v in ND.values()},
        "The submission class code on the original application in Drugs@FDA. The earlier approvals shown were found by code: new drug applications in the same file that share the first ingredient word and were approved before. Applications whose class does not fit this list are left out, such as a new dosage form when the same form was approved before.", ["fda-drug-approvals"], decision="Predict the review class of a planned application")
def _():
    A = []; idx = defaultdict(list)
    for x in rows("select * from {fda-drug-approvals} where application like 'NDA%' or application like 'BLA%' order by application"):
        o = sorted(json.loads(x["originals"]), key=lambda s: s["submission_status_date"] or "9"); p = json.loads(x["products"])
        if not o or not p or not p[0]["ingredients"]: continue
        d = day(o[0]["submission_status_date"]); ing = p[0]["ingredients"]
        if d: A.append((d, x, o, p, ing)); [idx[m].append(len(A) - 1) for m in sorted({moiety(i[0]) for i in ing})]
    show = lambda z: "%s; %s, %s; %s" % (" + ".join(i[0].lower() for i in z[4]), z[3][0]["dosage_form"].lower(), (z[3][0]["route"] or "").lower(), " or ".join(list(dict.fromkeys(" + ".join(re.sub(r"\s*\*\*.*?(?:\*\*|$)", "", str(i[1])).lower() for i in q["ingredients"]) for q in z[3]))[:4]))
    for d, x, o, p, ing in A:
        k = ND.get(o[0]["submission_class_code_description"])
        if not k or len(o) > 1 or not x["application"].startswith("NDA"): continue
        E = sorted({j for i in ing for j in idx[moiety(i[0])] if A[j][0] < d}, key=lambda j: (A[j][0], j))
        kind = lambda z: {(frozenset(moiety(i[0]) for i in q["ingredients"]), q["dosage_form"], q["route"]) for q in z[3]}
        same = any(kind((d, x, o, p, ing)) & kind(A[j]) for j in E)
        if (k[0] == "new_form" and same) or (k[0] == "new_formulation" and not same) or (k[0] == "new_molecule" and E) or (k[0] == "new_salt" and not E) or (k[0] == "new_combination") != (len(ing) > 1): continue
        S = E if len(E) <= 8 else E[:4] + E[-4:]
        s = "New application, approved %s, sponsor %s\n%s\n\nEarlier approvals with a shared ingredient: %s" % (long(d), x["sponsor"].title(), show((d, x, o, p, ing)), "%d%s\n%s" % (len(E), "" if len(E) <= 8 else ", first four and last four shown", "\n".join("- %d: %s; %s" % (A[j][0].year, show(A[j]), A[j][1]["sponsor"].title()) for j in S)) if E else "none in the file")
        yield Cand("moiety:" + min(moiety(i[0]) for i in ing), s, k[0], None, x["application"], link("drug/drugsfda", "application_number", x["application"]), {"submission_class": o[0]["submission_class_code_description"]}, doc=x["application"], date=str(d))

@family("drug_protection_in_force", "medicine-approval", "choice", "arithmetic", "compute", "How many of the listed patents and exclusivity periods are still in force on the date given? One that expires on a later day is still in force.", {},
        "Count by code over the expiry dates that the FDA's Orange Book lists for the product. The date asked about is chosen by code.", ["fda-orange-book"], numeric=True, decision="Check when a generic medicine could be launched")
def _():
    for x in rows("select * from {fda-orange-book} order by application_number,product_number"):
        P = {a: day(b) for a, b, z in json.loads(x["patents"]) if not z}; X = [("patent " + a, d) for a, d in sorted(P.items()) if d] + [("exclusivity " + a, day(d)) for a, d in json.loads(x["exclusivity"]) if day(d)]; X = list(dict.fromkeys(X))
        if any(z for _, _, z in json.loads(x["patents"])) or not 3 <= len(X) <= 16: continue
        g = "app:" + x["application_number"]; ds = sorted(d for _, d in X)
        for j in range(3):
            r = rng("ob", x["application_number"], x["product_number"], j); u = sorted(set(ds)); i = r.randrange(len(u) - 1) if len(u) > 1 and r.random() < .85 else -1; a = u[i] + datetime.timedelta(days=r.randint(1, max(1, (u[i + 1] - u[i]).days - 1))) if i >= 0 else ds[0] - datetime.timedelta(days=r.randint(2, 200)); L = list(X); r.shuffle(L)
            if a in ds: continue
            n = sum(d > a for d in ds); w = [v for v in range(max(0, n - 3), n + 4) if v != n and v <= len(ds)]
            if len(w) < 3: continue
            o, l = lettered(r, n, r.sample(w, min(4, len(w)))); yield Cand(g, "Product: %s, %s\nDate: %s\n%s" % (x["brand_name"].title(), x["dosage_form"].lower(), long(a), "\n".join("- %s expires %s" % (t, long(d)) for t, d in L)), l, o, "%s/%s" % (x["application_number"], x["product_number"]), link("drug/orangebook", "products.application_number", x["application_number"]), {"in_force": n, "listed": len(ds)})

EMAH = "https://www.ema.europa.eu/en/medicines/download-medicine-data"
def plans(): yield from rows("select * from {ema-paediatric-plans} where length(condition_indication)>12 and active_substance<>'' order by decision_number,pip_number")
pip = lambda x: "Active substance: %s\nPharmaceutical form: %s\nCondition: %s" % (clean(x["active_substance"], 250), clean(x["pharmaceutical_forms"], 120).lower() or "not stated", clean(x["condition_indication"], 500).replace(";", "; "))
@family("paediatric_study_waived", "medicine-approval", "noul", "publisher_field", "forecast", "Did the European Medicines Agency waive studies in children of all ages for this medicine and condition?", {"yes": "Yes, a full waiver: no paediatric studies are needed", "no": "No, a paediatric investigation plan was agreed"},
        "The decision type in the EMA's table of paediatric investigation plans. Modifications and refusals are left out.", ["ema-paediatric-plans"], balance=1.5, decision="Decide whether to ask for a waiver or to plan paediatric studies")
def _():
    for x in plans():
        k = {"W:": "yes", "P:": "no"}.get(x["decision_type"][:2])
        if k: yield Cand("sub:" + x["active_substance"].lower()[:40], pip(x) + "\nYear of the decision: %s" % x["decision_date"][-4:], k, None, x["decision_number"], x["pip_url"], {"decision": x["decision_type"], "number": x["decision_number"]}, doc=x["pip_number"], date=str(day(x["decision_date"]) or ""))

@family("orphan_designation_dropped", "medicine-approval", "noul", "later_record", "forecast", "Was this EU orphan designation later withdrawn or allowed to expire?", {"yes": "Yes, it was withdrawn or it expired", "no": "No, it still stands"},
        "The status in the EMA's table of orphan designations on the day of the download, for designations made before 2022. Refused designations are left out.", ["ema-orphan-designations"], balance=1.5, decision="Judge whether a rare-disease programme will be kept going")
def _():
    for x in rows("select * from {ema-orphan-designations} where status<>'Negative' and length(intended_use)>12 order by eu_designation_number"):
        d = day(x["date_of_designation_or_refusal"])
        if d and d.year < 2022: yield Cand("sub:" + x["active_substance"].lower()[:40], "Active substance: %s\nIntended use: %s\nDesignated: %s %d" % (clean(x["active_substance"], 400), clean(x["intended_use"], 300), MON[d.month - 1], d.year), "no" if x["status"] == "Positive" else "yes", None, x["eu_designation_number"], x["orphan_designation_url"], {"status": x["status"], "page_updated": x["last_updated_date"]}, doc=x["eu_designation_number"], date="2026-12")      # the month of the table that settles both answers

# ------------------------------------------------------------------ medicine labels, packs and alerts
HEAD = re.compile(r"(?i)\b(?:%s|warnings|precautions|information for patients|how supplied/storage and handling|storage and handling|clinical pharmacology|use in specific populations|risk summary)\b:?" % "|".join(sorted(map(re.escape, SECTION.values()), key=len, reverse=True)))
@family("drug_label_section", "medicine-labels-packs", "choice", "publisher_field", "classify", "From which section of the prescribing information does this passage come?", {k: v for k, v in SECTION.items()},
        "The section of the FDA structured product label that holds the passage. Headings, section numbers and cross-references are removed, and the passage is taken from inside the section.", ["fda-drug-labels"], cap=20000, decision="Put a statement in the right section of a label")
def _():
    n = Counter()
    for x in rows("select * replace (set_id::varchar as set_id) from {fda-drug-labels} order by md5(set_id::varchar||section)"):
        t = re.sub(r"\[\s*see[^\]]*\]|\(\s*see[^)]*\)|\bsection \d+(?:\.\d+)*|\(\s*\d+(?:\.\d+)*(?:\s*,\s*\d+(?:\.\d+)*)*\s*\)", "", re.sub(r"\s+", " ", x["text"]), flags=re.I); s = [re.sub(r"^\d+(?:\.\d+)*\s+", "", z) for z in re.split(r"(?<=[a-z)%][.;])\s+(?=[A-Z0-9])", t)]
        s = [z for z in s[1:] if len(z) > 40]; r = rng("lab", x["set_id"], x["section"])
        if not s: continue
        i = r.randrange(max(1, len(s) - 3)); p = ""
        while i < len(s) and len(p) < 420: p += s[i] + " "; i += 1
        p = clean(HEAD.sub("[...]", p), 800); k = (x["generic"].split(",")[0][:20], x["section"]); n[k] += 1
        if len(p) > 120 and not CONTACT.search(p) and p.count("[...]") < 5 and n[k] <= 3: yield Cand("drug:" + x["generic"].split()[0], p, x["section"], None, "%s/%s" % (x["set_id"], x["section"]), "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=" + x["set_id"], {"section": SECTION[x["section"]], "drug": x["generic"][:80]}, doc=x["set_id"], date=str(day(x["effective"]) or ""))

@family("claim_vs_medicines_alert", "medicine-labels-packs", "noul", "injected_error", "verify", "Does the statement agree with the passage on every number, date and amount?", {"yes": "The statement agrees with the passage.", "no": "A number, date or amount in the statement differs from the passage."},
        "Alerts, recalls and Drug Safety Update articles of the UK medicines regulator. Half of the statements are a sentence of the passage; in the other half code replaced one number, often with another number from the same passage. In both halves code may print numbers and dates in another form.", ["mhra-safety-alerts"], decision="Check a safety message to customers against the regulator's alert")
def _():
    for x in rows("select * from {mhra-safety-alerts} where length(text)>400 order by id"):
        P = [p for p in clean(x["text"]).split("\n") if len(p) > 50 and not re.search(r"@|↩|\bdoi\b|et al\b|(?i:tel(?:ephone)?\b|e-?mail|citation|\bphone|https?:|www\.)|\d{5} ?\d{5,6}|\b0\d{2,4} \d{3,4} \d{3,4}\b|(?i:\bcontact|enquir)", p) and not named(p)]; blocks = [""]
        for p in P:
            if len(blocks[-1]) + len(p) > 1700: blocks.append("")
            blocks[-1] += ("\n" if blocks[-1] else "") + p[:1700]
        for ci, c in enumerate(blocks[:8]):
            ss = [s for s in sentences(c) if 60 < len(s) < 420 and s[-1] in '.)' and NUM.search(s) and re.sub(r"\s+", " ", c).count(s[:40]) == 1]; r = rng("mhra", x["id"], ci); r.shuffle(ss)
            for j, s in enumerate(ss[:3]):
                q = rng("mhra", x["id"], ci, s); e = {}; t = s
                if q.random() < .5:
                    z = swap_number(q, s, c)
                    if not z: continue
                    t, old, new = z; e = {"published": old, "shown": new}
                yield Cand(x["id"], "PASSAGE\n%s\n\nSTATEMENT\n%s" % (c, restate(q, t)), "no" if e else "yes", None, "%s#%d.%d" % (x["id"].split("/")[-1][:80], ci, j), "https://www.gov.uk" + x["id"], {**e, "sentence": s}, date=str(x["date"] or "")[:10])

LEVEL = re.compile(r"^([\d.]+) (.+?) in ([\d.]+) (.+?)$")
def levels(desc):
    """'2 BLISTER PACK in 1 CARTON (0363-1106-67)  / 10 CAPSULE in 1 BLISTER PACK' -> [(2, blister pack, carton), (10, capsule, blister pack)]"""
    out = []
    for p in re.split(r"\s+/ ", re.sub(r"\s*\([\d-]+\)", "", desc or "")):
        m = LEVEL.match(p.strip())
        if not m or float(m.group(3)) != 1 or (out and out[-1][1] != m.group(4)): return []
        out.append((float(m.group(1)), m.group(2), m.group(4)))
    return out
fmt = lambda v: "{:,.10g}".format(round(v, 2)) if v < 1e6 else "{:,.0f}".format(v)
@family("pack_total_active_ingredient", "medicine-labels-packs", "choice", "arithmetic", "compute", "How much active ingredient does one whole outer pack hold?", {},
        "Product by code of the pack description and the strength in the FDA's National Drug Code directory. Wrong options leave out a level of the pack, misread the strength or slip a digit.", ["fda-ndc-directory"], numeric=True, cap=16000, decision="Work out the quantity of a controlled or costly substance in a shipment")
def _():
    n = Counter()
    for x in rows("select * from {fda-ndc-directory} order by md5(product_ndc)"):
        I = json.loads(x["ingredients"]); m = re.fullmatch(r"([\d.]+) (mg|ug|g|\[iU\])/([\d.]*)\s*(1|mL|g)?", I[0][1] or "") if len(I) == 1 else None
        if not m: continue
        a, u = float(m.group(1)), {"ug": "mcg", "[iU]": "units"}.get(m.group(2), m.group(2)); per = float(m.group(3)) if m.group(4) != "1" and m.group(3) else 1.0; liquid = m.group(4) in ("mL", "g")
        if m.group(4) is None and m.group(3) not in ("1", ""): continue
        r = rng("pack", x["product_ndc"]); C = [(L, p[0]) for p in json.loads(x["packages"]) for L in [levels(p[1])] if L and (L[-1][1] == (m.group(4) if liquid else L[-1][1])) and liquid == (L[-1][1] in ("mL", "g", "L")) and sum(z[0] > 1 for z in L) >= (1 if liquid and per != 1 else 2)]
        if not C or a <= 0: continue
        L, code = r.choice(C); q = 1.0
        if L[-1][0] == a > 1 and re.search("INJECT|POWDER|SOLUTION|SUSPENSION|LIQUID", L[-1][1]): continue         # "54 injection in 1 vial" at 54 mg: the record gives the strength twice
        for z in L: q *= z[0]
        tot = q * a / per; w = {q / z[0] * a / per for z in L if z[0] > 1} | {tot * 10, tot / 10, tot * 2, tot / 2, tot * 1.5} | ({q * a} if per != 1 else set()); w = sorted({fmt(v) for v in w if v > 0 and abs(v - tot) > .02 * tot} - {fmt(tot), "0"})
        k = (moiety(x["generic_name"] or ""), fmt(tot)); n[k] += 1
        if len(w) < 4 or n[k] > 3 or tot != round(tot, 2): continue
        first = [fmt(q / z[0] * a / per) for z in L if z[0] > 1] + ([fmt(q * a)] if per != 1 else []); first = [v for v in dict.fromkeys(first) if v in w][:2]; rest = [v for v in w if v not in first]; r.shuffle(rest)
        o, l = lettered(r, "%s %s" % (fmt(tot), u), ["%s %s" % (v, u) for v in (first + rest)[:4]]); unit = L[-1][1].lower() if not liquid else L[-1][1]
        yield Cand("ing:" + moiety(I[0][0]), "Product: %s, %s\nStrength: %s %s per %s\nPack: %s" % (caps(clean(x["brand_name"] or x["generic_name"], 80)), x["dosage_form"].lower(), m.group(1), u, unit if not liquid else ("%s %s" % (fmt(per), m.group(4)) if per != 1 else m.group(4)), "; ".join("%s %s in 1 %s" % (fmt(z[0]), z[1].lower() if z[1] not in ("mL", "g", "L") else z[1], z[2].lower()) for z in L)), l, o, x["product_ndc"], link("drug/ndc", "product_ndc", x["product_ndc"]), {"units": q, "total": tot, "package_ndc": code}, doc=x["product_ndc"])

def fits(I, name):
    """Does every strength of the listing stand in the standard name, as mg, mg/mL or mg/mg?"""
    N = [float(v) for v in re.findall(r"(?<![\w.])(\d*\.?\d+) (?:MG|UNT|MEQ|%|ACTUAT)", name)]
    for _, t in I:
        m = re.fullmatch(r"([\d.]+) (mg|g|ug|\[iU\]|\[USP'U\]|meq|mL|kg)/([\d.]*)\s*(1|mL|g|L)?", t or "")
        if not m: return False
        v = float(m.group(1)) * {"g": 1000, "ug": .001, "kg": 1e6}.get(m.group(2), 1) / float(m.group(3) or 1)
        if not any(abs(n - w) <= .02 * w for n in N for w in ([v / 10] if m.group(2) == "mL" else [v, v / 1000] if m.group(4) == "g" else [v])): return False
    return True
@family("standard_drug_name_match", "medicine-labels-packs", "choice", "publisher_field", "match", "Which standard clinical drug name (RxNorm) describes this product?", {},
        "The RxNorm concept that openFDA links to the product's label. Only labels with one product and one clinical drug concept are used, and only if the strengths of the listing agree with the concept to within 2%. Wrong options are current RxNorm drugs with the same ingredient in another strength, volume or form.", ["fda-ndc-directory", "nlm-rxnorm-prescribable"], decision="Map a product to the standard drug list before ordering or billing")
def _():
    X = {x["rxcui"]: x["name"] for x in rows("select * from {nlm-rxnorm-prescribable} where tty='SCD' order by rxcui")}; ing = lambda s: " / ".join(sorted(moiety(re.sub(r"^[\d.]+ (?:ML|HR|MG|ACTUAT) ", "", p)) for p in s.split(" / "))); by = defaultdict(list); [by[ing(n)].append(n) for n in X.values()]; tok = lambda s: set(re.findall(r"[\w.]+", s.lower())); n = Counter()
    for x in rows("select * from {fda-ndc-directory} qualify count(*) over (partition by set_id)=1 and set_id<>'' order by md5(product_ndc)"):
        c = [k for k in x["rxcui"].split(",") if k in X]; I = json.loads(x["ingredients"])
        if len(c) != 1 or not I or len(I) > 3 or not all(i[1] for i in I): continue
        if not fits(I, X[c[0]]): continue
        me = X[c[0]]; k = re.sub(r"\W+", "", me.lower()); n[k] += 1; pool = [v for v in by[ing(me)] if v != me]; r = rng("rx", x["product_ndc"])
        if len(pool) < 3 or n[k] > 6: continue
        near = sorted(pool, key=lambda v: (-len(tok(v) & tok(me)) / len(tok(v) | tok(me)), v))[:7]; o, l = lettered(r, me, r.sample(near, min(5, len(near)))); P = json.loads(x["packages"])
        yield Cand("ing:" + ing(me), "Product: %s\nActive ingredient: %s\nForm and route: %s, %s\nPack: %s" % (caps(clean(x["brand_name"] or x["generic_name"], 80)), "; ".join("%s %s" % (i[0].lower(), re.sub(r"/1$", " per unit", i[1])) for i in I), x["dosage_form"].lower(), x["route"].lower(), re.sub(r"\s*\([\d-]+\)", "", P[0][1]).lower().replace("  /", ",") if P and P[0][1] else "not stated"), l, o, x["product_ndc"], link("drug/ndc", "product_ndc", x["product_ndc"]), {"rxcui": c[0], "name": me}, doc=x["product_ndc"])

SCH = {"prescription": "Prescription drug", "otc": "Over the counter: no prescription needed", "ethical": "Ethical: no prescription needed, but generally used under professional supervision, as in hospitals", "biologic": "Schedule D: biological product", "controlled": "Controlled drug, narcotic or targeted substance under the Controlled Drugs and Substances Act"}
@family("canada_drug_schedule", "medicine-labels-packs", "choice", "publisher_field", "classify", "Under which schedule does Health Canada list this medicine?", SCH,
        "The schedule field of Health Canada's Drug Product Database. Products with two schedules are left out, except biological products that are also on prescription. The three groups of controlled drugs are merged.", ["health-canada-drug-products"], balance=4.0, decision="Decide how a medicine may be sold")
def _():
    M = {"Prescription": "prescription", "OTC": "otc", "Ethical": "ethical", "Schedule D": "biologic", "Schedule D|Prescription": "biologic", "Prescription|Schedule D": "biologic"}
    for x in rows("select * from {health-canada-drug-products} where category='Human' and ingred<>'' order by code"):
        k = M.get(x["schedule"]) or ("controlled" if re.fullmatch(r"(?:Narcotic|Targeted|Schedule G) \(CDSA [IV]+\)", x["schedule"] or "") else None); g = [i.replace(" /  ", " per ").replace(" % per W/W", " %").strip() for i in x["ingred"].split("|")]
        if k: yield Cand("ai:" + (x["ai_group"] or x["code"])[:7], "Product: %s\nActive ingredients: %s%s\nForm: %s\nRoute: %s" % (x["brand"].title(), "; ".join(caps(i) for i in g[:8]), "; and %d more" % (len(g) - 8) if len(g) > 8 else "", x["form"].lower().replace("|", ", "), x["route"].lower().replace("|", ", ")), k, None, "DIN " + x["din"], "https://health-products.canada.ca/dpd-bdpp/info?lang=eng&code=" + x["code"], {"schedule": x["schedule"], "din": x["din"]}, doc=x["din"])
