"""Agriculture, food safety and restaurants: recalls, kitchen inspections, pesticides and residues, grain and livestock. NAICS 11, 311 and 72."""
import csv, datetime, html, io, json, os, re, struct, unicodedata, zipfile
from collections import Counter, defaultdict
from ..core import *
from ..families.util import rows, YN
from ..private import named, titled
from ..sources import sector, source

sector("agriculture-food", "Agriculture, food & restaurants", ["11", "311", "72"], "Food recalls, kitchen inspections, pesticides and residues, grain grading and livestock prices.", {
    "food-recalls": "Food recalls & product safety",
    "kitchen-inspections": "Restaurant & kitchen inspections",
    "pesticides-residues": "Pesticides & residues",
    "grain-livestock": "Grain grading & livestock markets",
})
S = "agriculture-food"

# ------------------------------------------------------------------ sources
CC0 = ("CC0 1.0", "https://open.fda.gov/license/"); USGOV = ("US government work, public domain (17 U.S.C. 105)", "https://www.law.cornell.edu/uscode/text/17/105")
def unzipped(get, url):
    """The one member of a zip file, opened as a stream; the zip is deleted by the caller's fetch."""
    z = zipfile.ZipFile(get.file(url)); return z.open(z.namelist()[0])
iso = lambda d: "%s-%s-%s" % (d[:4], d[4:6], d[6:8]) if re.fullmatch(r"(19|20)\d{6}", d or "") else ""

@source("openfda-food-enforcement", S, "US Food and Drug Administration", *CC0, "https://open.fda.gov/apis/food/enforcement/")
def _(get):
    for x in json.load(unzipped(get, "https://download.open.fda.gov/food/enforcement/food-enforcement-0001-of-0001.json.zip"))["results"]:
        yield {k: x.get(k) or "" for k in ("recall_number", "event_id", "classification", "status", "product_description", "reason_for_recall", "code_info", "distribution_pattern", "voluntary_mandated", "recall_initiation_date", "center_classification_date", "report_date")}

@source("openfda-food-event-products", S, "US Food and Drug Administration", *CC0, "https://open.fda.gov/apis/food/event/", "Only the product fields are kept: nothing about the consumer or the reaction.")
def _(get):
    for x in json.load(unzipped(get, "https://download.open.fda.gov/food/event/food-event-0001-of-0001.json.zip"))["results"]:
        for p in x.get("products", []):
            if p.get("industry_code"): yield {"report": x["report_number"], "created": x.get("date_created") or "", "brand": p.get("name_brand") or "", "code": p["industry_code"], "industry": p.get("industry_name") or ""}

@source("rappelconso-food", S, "French Ministry of Economy (DGCCRF), RappelConso", "Licence Ouverte 2.0", "https://www.etalab.gouv.fr/wp-content/uploads/2017/04/ETALAB-Licence-Ouverte-v2.0.pdf", "https://data.economie.gouv.fr/explore/dataset/rappelconso-v2-gtin-trie/")
def _(get):
    p = get.file("https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/rappelconso-v2-gtin-trie/exports/csv?delimiter=%3B&where=categorie_produit%3D%22alimentation%22", "rc.csv")
    csv.field_size_limit(10 ** 8)
    for x in csv.DictReader(open(p, encoding="utf-8-sig"), delimiter=";"):
        yield {k: x.get(k) or "" for k in ("numero_fiche", "rappel_guid", "nature_juridique_rappel", "sous_categorie_produit", "marque_produit", "libelle", "modeles_ou_references", "conditionnements", "temperature_conservation", "motif_rappel", "risques_encourus", "date_publication", "lien_vers_la_fiche_rappel")}

def soda(get, host, ds, select, where="", order=":id"):
    import urllib.parse
    q = {"$select": select, "$order": order, "$limit": 2000000}
    if where: q["$where"] = where
    p = get.file("https://%s/resource/%s.csv?%s" % (host, ds, urllib.parse.urlencode(q)), ds + ".csv"); csv.field_size_limit(10 ** 8)
    yield from csv.DictReader(open(p, encoding="utf-8"))

@source("fulton-food-violation-comments", S, "Fulton County, Georgia", "CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/", "https://data.fultoncountyga.gov/d/eyfj-j5ac", "Names and addresses of the businesses are not fetched.")
def _(get): yield from soda(get, "data.fultoncountyga.gov", "eyfj-j5ac", "inspection_id,item_number,observations,date,permit_number,purpose")

@source("king-county-food-inspections", S, "Public Health - Seattle & King County", "Public domain", "https://data.kingcounty.gov/d/r878-4sxa", "https://data.kingcounty.gov/d/r878-4sxa", "Names and addresses of the businesses are not fetched.")
def _(get): yield from soda(get, "data.kingcounty.gov", "r878-4sxa", "business_id,inspection_serial_num,inspection_date,classification,inspection_type,inspection_score,inspection_result,inspection_closed_business,seating_range,risk_category,violation_type,violation_description,violation_points")

@source("nyc-restaurant-inspections", S, "New York City Department of Health and Mental Hygiene", "Open data without licence requirement or restriction on use (NYC Administrative Code 23-502(d))", "https://nycadmincode.readthedocs.io/t23/c05/index.html", "https://data.cityofnewyork.us/d/43nn-pn8j", "Names, addresses and telephone numbers of the businesses are not fetched.")
def _(get): yield from soda(get, "data.cityofnewyork.us", "43nn-pn8j", "camis,boro,cuisine_description,inspection_date,inspection_type,action,violation_code,violation_description,critical_flag,score,grade", "inspection_date>'1950-01-01'")

EPA = ("US government work, public domain (17 U.S.C. 105)", "https://edg.epa.gov/EPA_Data_License.html")
@source("epa-ppis", S, "US Environmental Protection Agency", *EPA, "https://www.epa.gov/ingredients-used-pesticide-products/ppis-download-product-information-data")
def _(get):
    L = lambda n: (l.decode("latin-1").rstrip("\r\n") for l in unzipped(get, "https://www3.epa.gov/pesticides/PPISdata/%s.zip" % n))
    chem = {}
    for l in L("chemname"):
        if l[296:297] == "Y" or l[:6] not in chem: chem[l[:6]] = l[26:296].strip()
    pest, site, form, typ = ({l[:n]: l[n:].strip() for l in L(f)} for f, n in (("pestname", 9), ("sitename", 9), ("formname", 2), ("typename", 2)))
    D = {k: defaultdict(list) for k in ("formula", "prodpest", "prodsite", "prodtype")}
    for l in L("formula"): D["formula"][l[:11]].append({"name": chem.get(l[11:17], ""), "pct": float(l[17:24]) if "." in l[17:24] else int(l[17:24] or 0) / 1e4})
    for f, v, n in (("prodpest", pest, 9), ("prodsite", site, 9), ("prodtype", typ, 2)):
        for l in L(f): D[f][l[:11]].append(v.get(l[11:11 + n], ""))
    for l in L("product"):
        r = l[:11]
        yield {"reg": "%d-%d" % (int(r[:6]), int(r[6:])), "form": form.get(l[11:13], ""), "signal": l[13:14], "approved": iso(l[14:22]), "cancelled": iso(l[22:30]), "name": l[32:102].strip(), "restricted": l[102:103], "ingredients": D["formula"][r], "pests": sorted(set(D["prodpest"][r]) - {""}), "sites": sorted(set(D["prodsite"][r]) - {""}), "types": sorted(set(D["prodtype"][r]) - {""})}

def xls_rows(b, sheet):
    """The cells of one sheet of an old Excel file (BIFF8 inside an OLE container) -> list of {column: value}."""
    u = lambda f, o: struct.unpack_from("<" + f, b, o); sec = lambda n: b[512 * (n + 1):512 * (n + 2)]; fat = []
    dif = [x for x in u("109I", 76) if x < 0xFFFFFFFA]; nx = u("I", 68)[0]
    while nx < 0xFFFFFFFA: v = struct.unpack("<128I", sec(nx)); dif += [x for x in v[:127] if x < 0xFFFFFFFA]; nx = v[127]
    for d in dif: fat += struct.unpack("<128I", sec(d))
    def chain(n):
        o = []
        while n < 0xFFFFFFFA: o.append(sec(n)); n = fat[n]
        return b"".join(o)
    dr = chain(u("I", 48)[0]); wb = None
    for i in range(0, len(dr), 128):
        n = struct.unpack_from("<H", dr, i + 64)[0]
        if dr[i:i + max(0, n - 2)].decode("utf-16le") in ("Workbook", "Book"): wb = chain(struct.unpack_from("<I", dr, i + 116)[0])
    R, p = [], 0
    while p + 4 <= len(wb): t, n = struct.unpack_from("<HH", wb, p); R.append((p, t, wb[p + 4:p + 4 + n])); p += 4 + n
    sst, start = [], None
    for i, (o, t, d) in enumerate(R):
        if t == 0x85 and d[8:8 + d[6] * (1 + d[7])].decode("utf-16le" if d[7] else "latin-1") == sheet: start = struct.unpack_from("<I", d)[0]
        if t == 0xFC:
            parts = [d[8:]]; j = i + 1
            while R[j][1] == 0x3C: parts.append(R[j][2]); j += 1
            k = q = 0; total = struct.unpack_from("<I", d, 4)[0]
            while len(sst) < total:
                if q >= len(parts[k]): k += 1; q = 0
                n, fl = struct.unpack_from("<HB", parts[k], q); q += 3; rt = ex = 0
                if fl & 8: rt = struct.unpack_from("<H", parts[k], q)[0]; q += 2
                if fl & 4: ex = struct.unpack_from("<I", parts[k], q)[0]; q += 4
                s, wide = "", fl & 1
                while n:
                    if q >= len(parts[k]): k += 1; wide = parts[k][0] & 1; q = 1
                    m = min(n, (len(parts[k]) - q) // (1 + wide)); s += parts[k][q:q + m * (1 + wide)].decode("utf-16le" if wide else "latin-1"); q += m * (1 + wide); n -= m
                sk = rt * 4 + ex
                while sk:
                    if q >= len(parts[k]): k += 1; q = 0
                    m = min(sk, len(parts[k]) - q); q += m; sk -= m
                sst.append(s)
    def rk(v): x = float(v >> 2 if v < 1 << 31 else (v >> 2) - (1 << 30)) if v & 2 else struct.unpack("<d", struct.pack("<Q", (v & 0xFFFFFFFC) << 32))[0]; return x / 100 if v & 1 else x
    C, on = defaultdict(dict), False
    for o, t, d in R:
        if o == start: on = True
        if not on: continue
        if t == 0x0A: break
        if t == 0xFD: a, c, _, v = struct.unpack("<HHHI", d); C[a][c] = sst[v]
        elif t == 0x203: a, c, _, v = struct.unpack("<HHHd", d); C[a][c] = v
        elif t == 0x27E: a, c, _, v = struct.unpack("<HHHI", d); C[a][c] = rk(v)
        elif t == 0xBD:
            a, c = struct.unpack_from("<HH", d)
            for i in range((len(d) - 6) // 6): C[a][c + i] = rk(struct.unpack_from("<I", d, 6 + 6 * i)[0])
    return [C[a] for a in sorted(C)]
def xlsx_rows(b, sheet):
    z = zipfile.ZipFile(io.BytesIO(b)); g = lambda s: html.unescape("".join(re.findall(r"(?s)<t(?: [^>]*)?>(.*?)</t>", s))); ss = [g(x) for x in re.findall(r"(?s)<si>(.*?)</si>", z.read("xl/sharedStrings.xml").decode())]
    i = [html.unescape(n) for n in re.findall(r'<sheet [^>]*?name="([^"]+)"', z.read("xl/workbook.xml").decode())].index(sheet) + 1; out = []
    for r in re.findall(r"(?s)<row [^>]*>(.*?)</row>", z.read("xl/worksheets/sheet%d.xml" % i).decode()):
        o = {}
        for c, a, v in re.findall(r'(?s)<c r="([A-Z]+)\d+"([^>]*?)(?:/>|>(.*?)</c>)', r):
            m = re.search(r"(?s)<v>(.*?)</v>", v or ""); o[ord(c) - 65 if len(c) == 1 else 99] = (ss[int(m.group(1))] if 't="s"' in a else m.group(1)) if m else g(v or "")
        out.append(o)
    return out

PDP = {y: "https://www.ams.usda.gov/sites/default/files/media/%dPDPDatabase.%s" % (y, "ZIP" if y in (2015, 2016, 2017) else "zip") for y in range(2014, 2026)}
@source("usda-pesticide-data-program", S, "USDA Agricultural Marketing Service", *USGOV, "https://www.ams.usda.gov/datasets/pdp/pdpdata", "Only residues that were found are kept, each with the EPA tolerance from the same year's reference tables.")
def _(get):
    for y, u in PDP.items():
        p = get.file(u); z = zipfile.ZipFile(p); N = z.namelist(); ref = next(n for n in N if re.search(r"Reference.*\.xlsx?$", n)); f = xlsx_rows if ref.endswith("x") else xls_rows; b = z.read(ref)
        t = lambda v: (str(int(v)) if v == int(v) else repr(v)) if isinstance(v, float) else str(v or "").strip()
        tab = lambda s: [[t(r.get(i)) for i in range(6)] for r in f(b, s)]
        com = {r[0]: r[1] for r in tab("Commodity")}; pes = {r[0].zfill(3): r[1] for r in tab("Pest Code")}; tol = {(r[0].zfill(3), r[1]): r[2:] for r in tab("Tolerance")}; cou = {r[0]: r[1] for r in tab("Country")}; typ = {r[0]: r[1] for r in tab("Commod Type")}
        sam = {}
        for l in z.open(next(n for n in N if "amples" in n)): r = l.decode("latin-1").rstrip("\r\n").split("|"); sam[r[0]] = r
        for l in z.open(next(n for n in N if "esults" in n)):
            r = l.decode("latin-1").rstrip("\r\n").split("|")
            if not r[6].strip(): continue
            s = sam.get(r[0]) or [""] * 16; x = tol.get((r[4].zfill(3), r[1])) or [""] * 4
            yield {"year": y, "sample": "%d-%s" % (y, r[0]), "sampled": "%d-%s" % (y, s[3]), "commodity": com.get(r[1], ""), "ctype": typ.get(r[2], ""), "origin": s[9], "country": cou.get(s[10], ""), "claim": s[13], "pesticide": pes.get(r[4].zfill(3), ""), "found": r[6].strip(), "unit": r[8].strip(), "note": r[11].strip(), "tolerance": x[0], "tol_unit": x[1], "tol_note": x[2], "tol_comment": x[3]}
        z.close(); os.remove(p)

GF = ["Serial No.", "Cert Date", "Grade", "Grain", "Class", "SubClass", "Spec Gr 1", "Spec Gr 2", "Pounds", "Destination", "Subl/Carrs", "Type Carrier", "Port", "MKT YR", "DKG AVG", "TW", "M AVG", "HT", "DKT", "FM", "SHBN", "DEF", "CCL", "WOCL", "P AVG", "SPL", "BNFM", "BCFM", "BB", "OCOL", "SUBL W INS", "INS IN LOT", "AFLA AVG PPB", "DON AVG PPM", "Metric Ton"]
@source("usda-fgis-export-grain", S, "USDA Agricultural Marketing Service, Federal Grain Inspection Service", *USGOV, "https://fgisonline.ams.usda.gov/ExportGrainReport/default.aspx", "Only corn, soybean, wheat and sorghum lots with printed grading factors.")
def _(get):
    for y in range(2000, 2027):
        p = get.file("https://fgisonline.ams.usda.gov/exportgrainreport/CY%d.csv" % y)
        for r in csv.DictReader(open(p, encoding="latin-1")):
            r = {(k or "").strip(): v.strip() for k, v in r.items() if isinstance(v, str)}
            if r.get("Grain") in ("CORN", "SOYBEANS", "WHEAT", "SORGHUM") and r.get("TW") and r.get("DKT"): yield {"year": y, **{re.sub(r"\W+", "_", k.lower()).strip("_"): r.get(k, "") for k in GF}}
        os.remove(p)

LMR = {2466: "5 Area Daily", 2477: "5 Area Weekly", 2483: "Texas-Oklahoma Weekly", 2484: "Kansas Weekly", 2485: "Nebraska Weekly", 2486: "Colorado Weekly", 2487: "Iowa-Minnesota Weekly"}
@source("usda-lmr-cattle", S, "USDA Agricultural Marketing Service, Livestock Mandatory Reporting", *USGOV, "https://mpr.datamart.ams.usda.gov/")
def _(get):
    for s, n in LMR.items():
        for y in range(2010, 2027):
            d = get.json("https://mpr.datamart.ams.usda.gov/services/v1.1/reports/%d/Detail?q=report_date=01/01/%d:12/31/%d" % (s, y, y))
            if d == "No Results Found. ": continue  # the Colorado report stops in 2023
            for x in d["results"]:
                if x.get("weighted_avg_price"): yield {"slug": s, "report": n, **{k: x.get(k) or "" for k in ("report_date", "class_description", "selling_basis_description", "grade_description", "head_count", "weight_range_low", "weight_range_high", "weight_range_avg", "price_range_low", "price_range_high", "weighted_avg_price")}}

# ------------------------------------------------------------------ food recalls & product safety
one = lambda s, n=None: clean(re.sub(r"\s+", " ", re.sub(r"[\w.+-]+ ?@ ?[\w-]+(?:\.\w+)+", "[email]", str(s or ""))), n)   # e-mail addresses on labels are withheld
FDA = "https://api.fda.gov/food/enforcement.json?search=recall_number:%s"
SEV = {"Class I": "Class I: a reasonable chance of serious harm to health or death", "Class II": "Class II: temporary or reversible harm, or a remote chance of serious harm", "Class III": "Class III: not likely to cause harm"}
@family("food_recall_severity", "food-recalls", "score", "later_record", "classify", "How severe did the FDA later judge this food recall to be?", SEV,
        "The class the FDA gave the recall after the firm had started it (classification field and classification date of the enforcement report).", ["openfda-food-enforcement"], decision="Rank an incoming food recall by urgency before the regulator has classified it")
def _():
    seen = Counter()
    for x in rows("select * from {openfda-food-enforcement} where classification in ('Class I','Class II','Class III') order by event_id, recall_number"):
        p, w = one(x["product_description"], 700), one(x["reason_for_recall"], 900)
        if len(w) < 12 or re.search(r"(?i)\bclass (?:1|2|3|i{1,3})\b", w) or seen[x["event_id"], w[:60]] >= 3: continue
        seen[x["event_id"], w[:60]] += 1
        yield Cand(x["event_id"], "Product: %s\nReason for recall: %s" % (p, w), x["classification"], None, x["recall_number"], FDA % x["recall_number"], {"classification": x["classification"], "classified_on": iso(x["center_classification_date"]), "recall_started": iso(x["recall_initiation_date"])}, "", iso(x["center_classification_date"]) or iso(x["report_date"]))

LOT = re.compile(r"(?<![\w/.-])(?=[A-Z0-9-]*\d[A-Z0-9-]*\d[A-Z0-9-]*\d)[A-Z0-9][A-Z0-9-]{3,13}[A-Z0-9](?![\w/-]|\.\d)")
@family("recalled_lot_match", "food-recalls", "noul", "injected_error", "match", "Is the lot code on this package one of the recalled lot codes?", {"yes": "Yes, this code is on the recall's list", "no": "No, this code is not on the list"},
        "The code on the package is either taken from the recall's own code list or changed by code in one or two characters so that it is not on the list. The change is recorded.", ["openfda-food-enforcement"], numeric=True, balance=1.5, decision="Check stock on the shelf against a recall notice")
def _():
    seen = Counter()
    for x in rows("select * from {openfda-food-enforcement} where length(code_info) between 20 and 2200 and regexp_matches(code_info, '(?i)\\blots?\\b') order by event_id, recall_number"):
        t = one(x["code_info"])
        if re.search(r"(?i)\b(?:through|thru|to|between|all|any|range|begin\w*|start\w*|prefix|suffix|ending|after|before|prior|up to|first|last|digits?|followed|includ\w*|product (?:#|description|name|number|code)|finished)\b|[…*]|\.\.\.|\bx{2,}\b|\d ?(?:-|–) \d", t) or seen[x["event_id"]] >= 8: continue
        k = re.search(r"(?i)\blots?\b", t)
        if not k: continue
        u = " ; ".join(re.findall(r"(?i)\blots?\b(.*?)(?=\blots?\b|\b(?:best|exp\w*|bb|use|sell|date\w*|mfg|manuf\w*|pack\w*|prod\w*|upc|sku|item|gtin|case|model|size|bol|orders?|po)\b|$)", t[k.start():]))
        C = list(dict.fromkeys(c for c in LOT.findall(u) if len(re.sub(r"\D", "", c)) < 11 and not re.fullmatch(r"(19|20)\d{2}|\d{1,2}-\d{1,2}(-\d{2,4})?|\d{4}-\d{2}(-\d{2})?|\d{1,2}[A-Z]{3}\d{2,4}|[A-Z]{3}-?\d{2,6}|(?:19|20)\d\d[A-Z]{2,3}\d\d", c)))
        if len(C) < 2: continue
        r = rng("lot", x["recall_number"]); c = r.choice(C); flat = re.sub(r"[^A-Z0-9]", "", t.upper()); no = r.random() < .5; v = c
        if no:
            for _i in range(20):
                i = r.choice([i for i, q in enumerate(c) if q.isdigit()]); v = c[:i] + r.choice([q for q in "0123456789" if q != c[i]]) + c[i + 1:]
                if r.random() < .4 and i + 1 < len(c) and c[i + 1].isdigit() and c[i] != c[i + 1]: v = c[:i] + c[i + 1] + c[i] + c[i + 2:]
                if re.sub(r"[^A-Z0-9]", "", v) not in flat: break
            else: continue
        seen[x["event_id"]] += 1
        yield Cand(x["event_id"], "Recalled product: %s\nRecalled codes: %s\nLot code on the package: %s" % (one(x["product_description"], 300), t, v), "no" if no else "yes", None, x["recall_number"], FDA % x["recall_number"], {"code_in_notice": c, "code_shown": v, "changed": no}, "", iso(x["report_date"]))

CATFR = {"viandes": "Viandes", "lait et produits laitiers": "Lait et produits laitiers", "plats préparés et snacks": "Plats préparés et snacks", "produits de la pêche et d'aquaculture": "Produits de la pêche et d'aquaculture", "céréales et produits de boulangerie": "Céréales et produits de boulangerie", "produits sucrés": "Produits sucrés", "aliments diététiques et nutrition": "Aliments diététiques et nutrition", "fruits et légumes": "Fruits et légumes", "herbes et épices": "Herbes et épices", "soupes, sauces et condiments": "Soupes, sauces et condiments", "noix et graines": "Noix et graines"}
kfr = lambda c: re.sub(r"\W+", "_", "".join(ch for ch in unicodedata.normalize("NFKD", c) if not unicodedata.combining(ch))).strip("_")
@family("france_recall_category", "food-recalls", "choice", "publisher_field", "classify", "Under which product category is this French food recall filed?", {kfr(k): v for k, v in CATFR.items()},
        "The product subcategory field of the recall notice on the French government's RappelConso site.", ["rappelconso-food"], decision="File a French recall notice under the right product category")
def _():
    for x in rows("select distinct on (numero_fiche) * from {rappelconso-food} order by numero_fiche, libelle"):
        c = x["sous_categorie_produit"].strip().lower(); t = one(x["libelle"], 300); m = one(x["motif_rappel"], 500)
        if c not in CATFR or len(t) < 8: continue
        d = re.match(r"\d{4}-\d\d-\d\d", str(x["date_publication"]))
        yield Cand(x["numero_fiche"], "Produit : %s\nConditionnement : %s\nConservation : %s\nMotif du rappel : %s" % (t, one(x["conditionnements"], 200) or "non précisé", one(x["temperature_conservation"], 100) or "non précisé", m), kfr(c), None, x["numero_fiche"], x["lien_vers_la_fiche_rappel"], {"sous_categorie_produit": x["sous_categorie_produit"]}, "", d.group() if d else "")

ST = dict(p.split(":") for p in "AL:Alabama|AZ:Arizona|AR:Arkansas|CA:California|CO:Colorado|CT:Connecticut|DE:Delaware|FL:Florida|GA:Georgia|ID:Idaho|IL:Illinois|IN:Indiana|IA:Iowa|KS:Kansas|KY:Kentucky|LA:Louisiana|ME:Maine|MD:Maryland|MA:Massachusetts|MI:Michigan|MN:Minnesota|MS:Mississippi|MO:Missouri|MT:Montana|NE:Nebraska|NV:Nevada|NH:New Hampshire|NJ:New Jersey|NM:New Mexico|NY:New York|NC:North Carolina|ND:North Dakota|OH:Ohio|OK:Oklahoma|OR:Oregon|PA:Pennsylvania|RI:Rhode Island|SC:South Carolina|SD:South Dakota|TN:Tennessee|TX:Texas|UT:Utah|VT:Vermont|VA:Virginia|WA:Washington|WV:West Virginia|WI:Wisconsin|WY:Wyoming".split("|"))
@family("recall_reached_state", "food-recalls", "noul", "arithmetic", "read", "Did this recalled product go to the state named at the end?", {"yes": "Yes, the distribution note names that state", "no": "No, the distribution note names other places only"},
        "Code looked up the state, by its name or postal code, in the distribution note of the FDA's enforcement report. Notes that speak of the whole country, of regions or of unnamed places are left out.", ["openfda-food-enforcement"], balance=1.3, cap=12000, decision="Tell a store chain whether a recall touches its states")
def _():
    seen = set()
    for x in rows("select * from {openfda-food-enforcement} where length(distribution_pattern) between 12 and 1500 order by event_id, recall_number"):
        t = one(x["distribution_pattern"])
        if (x["event_id"], t) in seen or re.search(r"(?i)nation|throughout|all (?:50|states|over)|u\.?s\.? ?wide|includ|other|region|coast|(?:north|south|mid|new) ?-?(?:east|west|atlantic|england)|midwest|area|online|internet|web|e-?commerce|amazon|further|may have|possib|unknown|except|surround|\bnot?\b", t): continue
        seen.add((x["event_id"], t)); named = {k for k, n in ST.items() if re.search(r"\b%s\b" % k, t) or re.search(r"(?i)\b%s\b" % n, t)}
        if not 3 <= len(named) <= 30 or t.upper() == t and named & {"IN", "OR", "ME", "OK", "LA", "DE", "CO", "MA", "PA", "ID"} or re.search(r"(?i)washington,? d\.?c", t): continue
        loose = {k for k, n in ST.items() if re.search(r"(?i)\b%s\b|%s" % (k, n), t)}; r = rng("state", x["recall_number"]); y = r.random() < .5
        for q in r.sample(sorted(named), 1) + r.sample(sorted(set(ST) - loose), 1) if r.random() < .8 else r.sample(sorted(named) if y else sorted(set(ST) - loose), 1):
            yield Cand(x["event_id"], "Product: %s\nDistribution: %s\nState: %s" % (one(x["product_description"], 300), t, ST[q]), "yes" if q in named else "no", None, x["recall_number"], FDA % x["recall_number"], {"states_named": sorted(named), "asked": q}, "", iso(x["report_date"]))

IND = {"Bakery Prod/Dough/Mix/Icing": "Bakery products, dough, mixes and icings", "Soft Drink/Water": "Soft drinks and water", "Vegetables/Vegetable Products": "Vegetables and vegetable products", "Mult Food Dinner/Grav/Sauce/Special": "Multiple-food dinners, gravies, sauces and specialties", "Nuts/Edible Seed": "Nuts and edible seeds", "Fishery/Seafood Prod": "Fish and seafood", "Dietary Conventional Foods/Meal Replacements": "Dietary foods and meal replacements", "Milk/Butter/Dried Milk Prod": "Milk, butter and dried milk products", "Snack Food Item": "Snack foods", "Fruit/Fruit Prod": "Fruit and fruit products", "Cereal Prep/Breakfast Food": "Cereal preparations and breakfast foods", "Candy W/O Choc/Special/Chew Gum": "Candy without chocolate, and chewing gum", "Baby Food Products": "Baby food, other than infant formula", "INFANT": "Infant formula", "Choc/Cocoa Prod": "Chocolate and cocoa products", "Ice Cream Prod": "Ice cream and related products", "Coffee/Tea": "Coffee and tea", "Prep Salad Prod": "Prepared salads", "Cheese/Cheese Prod": "Cheese and cheese products", "Whole Grain/Milled Grain Prod/Starch": "Whole grains, milled grain products and starch", "Dressing/Condiment": "Dressings and condiments", "Spices, Flavors And Salts": "Spices, flavors and salts", "Egg/Egg Prod": "Eggs and egg products", "Soup": "Soups", "Filled Milk/Imit Milk Prod": "Filled milk and imitation milk products", "Meat, Meat Products and Poultry": "Meat, meat products and poultry", "Food Sweeteners (Nutritive)": "Nutritive sweeteners such as sugar, honey and syrup", "Macaroni/Noodle Prod": "Pasta and noodles", "Beverage Bases/Conc/Nectar": "Beverage bases, concentrates and nectars", "Vegetable Oils": "Vegetable oils", "Vegetable Protein Prod": "Vegetable protein products", "Vit/Min/Prot/Unconv Diet(Human/Animal)": "Vitamins, minerals, proteins and unconventional dietary products", "Cosmetics": "Cosmetics"}
@family("food_product_industry_code", "food-recalls", "choice", "publisher_field", "classify", "Under which FDA industry category is this product filed?", {re.sub(r"\W+", "_", v.lower())[:40].strip("_"): v for v in IND.values()},
        "The industry code that FDA staff gave the product in an adverse event report. Only products whose reports all carry the same code are used.", ["openfda-food-event-products"], decision="Code a product by its name when an incident report comes in")
def _():
    B = {}
    for x in rows("select brand, industry, min(report) report, max(created) created from {openfda-food-event-products} group by 1, 2 order by 1, 2"):
        i = "INFANT" if "INFANT FORMULA" in x["industry"] else x["industry"]; B.setdefault(one(x["brand"]).upper(), []).append((i, x["report"], x["created"]))
    for b, v in B.items():
        if len({i for i, *_ in v}) != 1 or v[0][0] not in IND or len(b) < 8 or len(b.split()) < 2 or re.search(r"EXEMPTION|REDACT|UNKNOWN|UNSPECIFIED|UNIDENTIFIED", b): continue
        k = re.sub(r"\W+", "_", IND[v[0][0]].lower())[:40].strip("_")
        yield Cand(" ".join(b.split()[:2]), "Product name as reported: %s" % b, k, None, v[0][1], "https://api.fda.gov/food/event.json?search=report_number:%%22%s%%22" % v[0][1], {"industry_name": v[0][0]}, "", iso(v[0][2]))

# ------------------------------------------------------------------ restaurant & kitchen inspections
FUL = {"4-2B": "Food-contact surfaces: cleaned and sanitized", "15C": "Nonfood-contact surfaces clean", "15A": "Food and nonfood-contact surfaces cleanable, properly designed, constructed and used", "17C": "Physical facilities installed, maintained and clean", "6-1A": "Proper cold holding temperatures", "13A": "Posted: permit, inspection report, choking poster, handwashing sign", "6-2": "Proper date marking and disposition", "17D": "Adequate ventilation and lighting; designated areas used", "2-2D": "Adequate handwashing facilities supplied and accessible", "12A": "Contamination prevented during food preparation, storage, display", "12C": "Wiping cloths: properly used and stored", "10D": "Food properly labeled; original container", "18": "Insects, rodents and animals not present", "14A": "In-use utensils: properly stored", "15B": "Warewashing facilities: installed, maintained, used; test strips", "12B": "Personal cleanliness", "14C": "Single-use and single-service articles: properly stored, used", "14B": "Utensils, equipment and linens: properly stored, dried, handled", "4-2A": "Food stored covered", "11D": "Thermometers provided and accurate", "11A": "Proper cooling methods used: adequate equipment for temperature control", "8-2B": "Toxic substances properly identified, stored, used", "2-2B": "Proper eating, tasting, drinking or tobacco use", "4-1A": "Food separated and protected", "16B": "Plumbing installed; proper backflow devices", "1-2B": "Certified food protection manager", "11C": "Approved thawing methods used", "6-1B": "Proper hot holding temperatures", "16A": "Hot and cold water available; adequate pressure", "2-1B": "Hands clean and properly washed", "3-1C": "Food in good condition, safe and unadulterated", "1-2A": "Person in charge present, demonstrates knowledge, performs duties", "17A": "Toilet facilities: properly constructed, supplied, cleaned", "2-2A": "Management knowledge, responsibilities, reporting", "2-2E": "Response procedures for vomiting and diarrheal events", "6-1D": "Time as a public health control: procedures and records", "17B": "Garbage and refuse properly disposed; facilities maintained", "6-1C": "Proper cooling time and temperature", "14D": "Gloves used properly", "2-1C": "No bare hand contact with ready-to-eat foods", "5-2": "Consumer advisory provided for raw and undercooked foods"}
STAFF = re.compile(r"\b(?:[Mm]anager|[Cc]hef|[Oo]wner|[Oo]perator|[Ee]mployee|[Ii]nspector|PIC|CA|CFSM|Mr|Mrs|Ms|Miss)\b[.,:]? +[A-Z][a-z]{2,} +[A-Z][a-z]{2,}")      # a member of staff named in the note
@family("kitchen_inspection_item", "kitchen-inspections", "choice", "publisher_field", "classify", "Under which item of the inspection form did the inspector file this observation?", FUL,
        "The item number the Fulton County inspector filed the observation under. Section numbers are removed from the text.", ["fulton-food-violation-comments"], decision="Code an inspector's note to the right item of the food service form")
def _():
    for x in rows("select * from {fulton-food-violation-comments} order by inspection_id, item_number, observations"):
        if x["item_number"] not in FUL: continue
        t = one(re.sub(r"(?i)violation of code:? ?", "", x["observations"])); t = re.sub(r"[\[(]? ?(?:511|\.0\d)[-\d.()a-z, &]{3,}[\])]?|\b\d{1,2}-\d[A-E]?\b\.?", " ", t); t = re.sub(r"(?i)(?:corrected on-?site|new violation|repeat violation|correct by:? ?[\d/]*)\.?", " ", t).replace("Â", ""); t = re.sub(r"^[\W_]+", "", one(t))
        title = FUL[x["item_number"]].lower().split(":")[0].split(";")[0]
        if not 40 <= len(t) <= 1800 or title in t.lower() or len(re.findall(r"[A-Za-z]{3,}", t)) < 6 or re.search(r"\(?\b\d{3}[-.) ]+\d{3}[-. ]\d{4}\b|@", t) or named(t) or titled(t) or STAFF.search(t): continue
        d = x["date"][:10] if x["date"] else ""
        yield Cand(x["permit_number"].strip("() ") or x["inspection_id"], "Inspector's observation: %s" % t, x["item_number"], None, "%s/%s" % (x["inspection_id"], x["item_number"]), "https://data.fultoncountyga.gov/d/eyfj-j5ac", {"item_number": x["item_number"], "inspection": x["inspection_id"]}, "", d)

KCU = "https://data.kingcounty.gov/d/r878-4sxa"
def king():
    """One record per inspection of King County, with its violations."""
    I = {}
    for x in rows("select * from {king-county-food-inspections} order by business_id, inspection_date, inspection_serial_num, violation_type desc, violation_description"):
        i = I.setdefault(x["inspection_serial_num"], {**x, "v": []})
        if x["violation_type"]: i["v"].append((x["violation_type"], int(x["violation_points"] or 0), re.sub(r"^\d+ - ", "", one(x["violation_description"]))))
    return I.values()
pts = lambda n: "%d point%s" % (n, "" if n == 1 else "s")
@family("kitchen_score_check", "kitchen-inspections", "noul", "injected_error", "compute", "Do the violation points on this inspection sheet add up to the two totals printed at the bottom?", {"yes": "Yes, both totals agree with the points listed", "no": "No, one of the totals is wrong"},
        "King County's inspection sheets, where the listed points add up to the printed score. In about half of them code changed one of the two totals by 5 points; the change is recorded.", ["king-county-food-inspections"], numeric=True, balance=1.5, decision="Check the score on an inspection sheet before it is published")
def _():
    for x in king():
        v = x["v"]; s = x["inspection_score"]
        if len(v) < 4 or not s or int(float(s)) != sum(p for _, p, _ in v): continue
        r = rng("kc", x["inspection_serial_num"]); L = [p for _, p, _ in v]; R = [p for t, p, _ in v if t == "RED"]; T = [sum(L), sum(R)]; ev = {"score": T[0], "red": T[1], "changed": "nothing"}; no = r.random() < .5
        if no:
            j = len(R) > 1 and r.random() < .5; n = r.choice([T[j] + d for d in (-5, 5) if T[j] + d > 0 and (T[j] + d <= T[0] if j else T[0] + d >= T[1])])
            ev["changed"] = "%s from %d to %d" % ("red points" if j else "total", T[j], n); T[j] = n
        yield Cand(x["business_id"], "Inspection sheet, %s, %s\n%s\nPoints for red (critical) violations: %d\nTotal inspection score: %d" % (x["inspection_type"], x["inspection_date"][:10], "\n".join("%d. [%s] %s: %s" % (i + 1, t, d, pts(L[i])) for i, (t, _, d) in enumerate(v)), T[1], T[0]), "no" if no else "yes", None, x["inspection_serial_num"], KCU, ev, "", x["inspection_date"][:10])

@family("kitchen_next_inspection", "kitchen-inspections", "noul", "later_record", "forecast", "Did this kitchen fail its next routine inspection (result \"Unsatisfactory\")?", {"yes": "Yes, the next routine inspection was unsatisfactory", "no": "No, the next routine inspection was satisfactory"},
        "The result King County recorded at the next routine inspection of the same kitchen. That inspection is not shown.", ["king-county-food-inspections"], cap=20000, decision="Choose which kitchens to inspect first")
def _():
    B = defaultdict(list)
    for x in king():
        if x["inspection_type"].startswith("Routine") and x["inspection_result"] in ("Satisfactory", "Unsatisfactory") and x["inspection_date"]: B[x["business_id"]].append(x)
    for b, I in B.items():
        n = [i for i in range(2, len(I)) if I[i]["inspection_date"][:10] > I[i - 1]["inspection_date"][:10]]
        for i in rng("kn", b).sample(n, min(3, len(n))):
            H = ["%s: %s, score %s. %s" % (y["inspection_date"][:10], y["inspection_result"], str(y["inspection_score"]).removesuffix(".00"), "; ".join("[%s] %s (%s)" % (t, d, pts(p)) for t, p, d in y["v"]) or "No violations.") for y in I[max(0, i - 3):i]]; z = I[i]
            yield Cand(b, "Kitchen: %s, seating %s, risk category %s\nEarlier routine inspections (0 points is best):\n%s\nNext routine inspection: %s" % (z["classification"], z["seating_range"] or "not given", z["risk_category"] or "not given", "\n".join(H), z["inspection_date"][:7]), "yes" if z["inspection_result"] == "Unsatisfactory" else "no", None, z["inspection_serial_num"], KCU, {"result": z["inspection_result"], "score": z["inspection_score"], "date": z["inspection_date"][:10]}, "", z["inspection_date"][:10])

NYU = "https://data.cityofnewyork.us/d/43nn-pn8j"
def nyc():
    """One record per restaurant and inspection date in New York City."""
    I = {}
    for x in rows("select * from {nyc-restaurant-inspections} order by camis, inspection_date, inspection_type, violation_code, violation_description"):
        i = I.setdefault((x["camis"], x["inspection_date"][:10], x["inspection_type"]), {**x, "date": x["inspection_date"][:10], "v": []})
        if x["violation_code"]: i["v"].append("%s%s" % ("[critical] " if x["critical_flag"] == "Critical" else "", one(x["violation_description"], 420).replace("â€™", "'")))
    return I.values()
nycst = lambda x: "Restaurant: %s, %s\nInspection: %s, %s\nScore: %s violation points (0 is best)\nViolations:\n%s" % (x["cuisine_description"] or "cuisine not given", x["boro"], x["inspection_type"], x["date"], x["score"], "\n".join("%d. %s" % (i + 1, v) for i, v in enumerate(x["v"])))
@family("kitchen_closed_by_inspector", "kitchen-inspections", "noul", "publisher_field", "classify", "Did the inspector close this restaurant at this inspection?", {"yes": "Yes, it was closed on the spot", "no": "No, violations were cited but it stayed open"},
        "The action field of New York City's inspection record.", ["nyc-restaurant-inspections"], decision="Tell which inspection findings mean an immediate closure")
def _():
    for x in nyc():
        a = x["action"]
        if not re.match(r"(?:Cycle|Pre-permit)", x["inspection_type"]) or "eopening" in x["inspection_type"] or not x["score"] or not x["v"] or not a.startswith(("Establishment Closed", "Violations were cited")) or any(re.search(r"(?i)\bclos(?:ed|ure)\b", v) for v in x["v"]): continue
        yield Cand(x["camis"], nycst(x), "yes" if a.startswith("Establishment Closed") else "no", None, "%s/%s" % (x["camis"], x["date"]), NYU, {"action": a}, "", x["date"])

@family("kitchen_reinspection_grade", "kitchen-inspections", "noul", "later_record", "forecast", "Did this restaurant get an A at its re-inspection?", {"yes": "Yes, grade A", "no": "No, grade B or C"},
        "The grade New York City recorded at the re-inspection that followed. Re-inspections with a grade still pending are left out.", ["nyc-restaurant-inspections"], decision="Forecast which restaurants will not recover before the re-inspection")
def _():
    B = defaultdict(list)
    for x in nyc():
        if x["inspection_type"].startswith("Cycle Inspection / "): B[x["camis"]].append(x)
    for c, I in B.items():
        for x, z in zip(I, I[1:]):
            if not x["inspection_type"].endswith("Initial Inspection") or not x["score"] or int(x["score"]) < 14 or not x["v"] or not x["action"].startswith("Violations") or not z["inspection_type"].endswith("/ Re-inspection") or z["grade"] not in ("A", "B", "C"): continue
            n = (datetime.date.fromisoformat(z["date"]) - datetime.date.fromisoformat(x["date"])).days
            if not 5 <= n <= 270: continue
            yield Cand(c, nycst(x) + "\nRe-inspection: %d days later" % n, "yes" if z["grade"] == "A" else "no", None, "%s/%s" % (c, z["date"]), NYU, {"grade": z["grade"], "score": z["score"], "date": z["date"]}, "", z["date"])

# ------------------------------------------------------------------ pesticides & residues
def ppis(where=""):
    for x in rows("select * from {epa-ppis} %s order by reg" % where):
        g = sorted([(i["name"], i["pct"]) for i in x["ingredients"] or [] if i["name"]], key=lambda t: (-t[1], t[0]))
        if g and all(0 <= p <= 100 for _, p in g) and sum(p for _, p in g) > 0: yield x, g
pct = lambda p: ("%.4f" % p).rstrip("0").rstrip(".") + "%"
ingr = lambda g: "; ".join("%s %s" % (n, pct(p)) for n, p in g[:8])
ground = lambda g: "|".join(sorted(n for n, _ in g))
def used(x, n=6):
    """A few registered uses of the product, in the EPA's words, picked by code."""
    s = [i for i in x["sites"] or [] if not re.search(r"NO SITE|TANK MIX|AERIAL APP", i)]; return "; ".join(i.lower() for i in sorted(rng("site", x["reg"]).sample(s, min(n, len(s))))) or "none listed"
PPU = "https://www.epa.gov/ingredients-used-pesticide-products/ppis-download-product-information-data"
@family("pesticide_signal_word", "pesticides-residues", "score", "publisher_field", "classify", "Which signal word does the EPA register for this pesticide product?", {"danger": "Danger: highly toxic, or corrosive to skin or eyes", "warning": "Warning: moderately toxic", "caution": "Caution: slightly toxic"},
        "The signal word code in the EPA's Pesticide Product Information System.", ["epa-ppis"], cap=20000, decision="Set storage and protective equipment for a pesticide before the label is at hand")
def _():
    for x, g in ppis("where signal in ('1','2','3') and approved > '1970'"):
        yield Cand(ground(g), "Active ingredients: %s\nFormulation: %s\nKind of product: %s\nSome registered uses: %s" % (ingr(g), x["form"] or "not given", "; ".join(x["types"]).lower() or "not given", used(x)), {"1": "danger", "2": "warning", "3": "caution"}[x["signal"]], None, x["reg"], PPU, {"signal_word_code": x["signal"], "registration": x["reg"], "product": x["name"]}, "", x["approved"])

@family("pesticide_restricted_use", "pesticides-residues", "noul", "publisher_field", "classify", "Is this a restricted use pesticide, which only certified applicators may buy and use?", {"yes": "Yes, restricted use", "no": "No, general use"},
        "The restricted use flag in the EPA's Pesticide Product Information System, for products whose registration is active.", ["epa-ppis"], decision="Decide whether a farm supply counter may sell a product to a buyer without a licence")
def _():
    for x, g in ppis("where cancelled = '' and signal in ('1','2','3') and form not in ('Technical Chemical','Formulation Intermediate')"):
        yield Cand(ground(g), "Active ingredients: %s\nFormulation: %s\nKind of product: %s\nSome registered uses: %s" % (ingr(g), x["form"] or "not given", "; ".join(x["types"]).lower() or "not given", used(x, 10)), "yes" if x["restricted"] == "T" else "no", None, x["reg"], PPU, {"restricted_use_flag": x["restricted"], "registration": x["reg"], "product": x["name"]}, "", x["approved"])

KIND = {"insecticide": ("Insecticide or miticide: kills insects and mites", "INSECTICIDE|MITICIDE|TERMITICIDE"), "herbicide": ("Herbicide: kills weeds", "HERBICIDE|HERBICIDE TERRESTRIAL|HERBICIDE AQUATIC"), "fungicide": ("Fungicide: controls plant disease, rot or mildew", "FUNGICIDE|FUNGICIDE/FUNGISTAT|FUNGICIDE AND NEMATICIDE"), "disinfectant": ("Disinfectant or sanitizer: kills germs on surfaces or in water", "DISINFECTANT|SANITIZER|VIRUCIDE|TUBERCULOCIDE|STERILIZER|BACTERIOSTAT|BACTERIOCIDE|BACTERIOCIDE/BACTERIOSTAT|MICROBICIDE|MICROBICIDE/MICROBISTAT|MICROBICIDE/MICROBISTAT (SLIME-FORMING MICROORGANISMS)|ANTIMICROBIAL"), "algaecide": ("Algaecide: controls algae", "ALGAECIDE|ALGICIDE"), "rodenticide": ("Rodenticide: kills rats and mice", "RODENTICIDE"), "repellent": ("Repellent: drives pests away", "REPELLENT|REPELLENT OR FEEDING DEPRESSANT"), "growth_regulator": ("Plant growth regulator, defoliant or desiccant", "REGULATOR|PLANT GROWTH REGULATOR|DEFOLIANT|DESICCANT"), "attractant": ("Attractant or mating disruptant", "SEX ATTRACTANT OR FEEDING STIMULANT|MATING DISRUPTANT"), "antifouling": ("Antifouling agent for boat hulls", "ANTIFOULING"), "molluscicide": ("Molluscicide: kills slugs and snails", "MOLLUSCICIDE|MOLLUSCICIDE AND TADPOLE SHRIMP"), "fumigant": ("Fumigant: a gas for soil, grain or buildings", "FUMIGANT|SOIL FUMIGANT")}
KM = {t: k for k, (_, v) in KIND.items() for t in v.split("|")}
@family("pesticide_product_type", "pesticides-residues", "choice", "publisher_field", "classify", "What kind of pesticide is this product?", {k: v[0] for k, v in KIND.items()},
        "The product type codes in the EPA's Pesticide Product Information System, for products whose codes all fall in one kind.", ["epa-ppis"], decision="File a pesticide by its ingredients in a farm's chemical register")
def _():
    for x, g in ppis("where approved > '1970'"):
        # EPA's "poison" codes also cover fish and bird poisons: they say nothing about the kind, unless the EPA adds "rodenticide" itself.
        T = x["types"] or []; k = {KM.get(t, "other") for t in T if not (t.startswith("POISON") and "RODENTICIDE" in T)}
        if len(k) != 1 or "other" in k: continue
        yield Cand(ground(g), "Active ingredients: %s\nFormulation: %s" % (ingr(g), x["form"] or "not given"), k.pop(), None, x["reg"], PPU, {"types": x["types"], "registration": x["reg"], "product": x["name"]}, "", x["approved"])

PDPU = "https://www.ams.usda.gov/datasets/pdp/pdpdata"
food = lambda x: "%s (%s)" % (x["commodity"], x["ctype"].lower())
fromw = lambda x: {"1": "United States", "3": "unknown"}.get(x["origin"]) or x["country"] or "imported, country not given"
@family("residue_presumptive_violation", "pesticides-residues", "noul", "publisher_field", "classify", "Did the laboratory program mark this pesticide residue as a presumptive violation of US tolerances?", {"yes": "Yes: there is no EPA tolerance for this pesticide on this food, or the residue is above it", "no": "No: the residue is within an EPA tolerance"},
        "The annotation the USDA Pesticide Data Program gave the result (V: no tolerance, X: above the tolerance). The tolerance is not shown.", ["usda-pesticide-data-program"], numeric=True, decision="Pick out laboratory results that need a call to the regulator")
def _():
    P = defaultdict(list)
    for x in rows("select * from {usda-pesticide-data-program} where tolerance <> '' and pesticide <> '' and commodity <> '' order by sample, pesticide"): P[x["pesticide"], x["commodity"], x["note"].strip("Q") != ""].append(x)
    for (p, c, bad), L in P.items():
        for x in rng("pdp", p, c, bad).sample(L, min(8 if bad else 5, len(L))):
            yield Cand("%s|%s" % (p, c), "Food: %s\nOrigin: %s\nSampled: %s\nPesticide found: %s\nConcentration: %s ppm" % (food(x), fromw(x), x["sampled"], p, x["found"]), "yes" if bad else "no", None, "%s/%s" % (x["sample"], p), PDPU, {"annotation": x["note"], "tolerance": x["tolerance"], "sample": x["sample"]}, "", str(x["year"] + 1))

@family("organic_residue_limit", "pesticides-residues", "noul", "arithmetic", "compute", "US organic rules bar a product from sale as organic when a prohibited pesticide is found above 5 percent of its EPA tolerance. Does any residue in this sample exceed 5 percent of the tolerance listed for it?", {"yes": "Yes, at least one residue is above 5 percent of its tolerance", "no": "No, every residue is at or below 5 percent of its tolerance"},
        "Computed by code from the residues the USDA Pesticide Data Program measured in the sample and the EPA tolerances in its reference tables (rule: 7 CFR 205.671). Some values are shown in parts per billion.", ["usda-pesticide-data-program"], numeric=True, decision="Hold or release a lot offered as organic after a residue test")
def _():
    B = defaultdict(list)
    for x in rows("select * from {usda-pesticide-data-program} where pesticide <> '' and unit = 'M' and tol_unit = 'M' order by sample, pesticide"): B[x["sample"]].append(x)
    for s, L in B.items():
        try: V = [(x["pesticide"], float(x["found"]), float(x["tolerance"])) for x in L]
        except ValueError: continue
        q = [f / (t * .05) for _, f, t in V if t > 0]
        if not 2 <= len(V) <= 14 or len(q) < len(V) or any(.98 < i < 1.02 for i in q) or not .15 < max(q) < 8: continue
        r = rng("org", s); show = lambda v: ("%s ppb" % ("%.4f" % (v * 1000)).rstrip("0").rstrip(".")) if r.random() < .35 else "%s ppm" % ("%.6f" % v).rstrip("0").rstrip(".")
        yield Cand(s, "Food: %s\nOrigin: %s\nResidues found (tolerance on this food):\n%s\n1 ppm = 1,000 ppb" % (food(L[0]), fromw(L[0]), "\n".join("%s: %s (tolerance %s ppm)" % (p, show(f), ("%.4f" % t).rstrip("0").rstrip(".")) for p, f, t in V)), "yes" if max(q) > 1 else "no", None, s, PDPU, {"highest_share_of_limit": round(max(q), 3), "pesticide": V[q.index(max(q))][0]}, "", str(L[0]["year"] + 1))

# ------------------------------------------------------------------ grain grading & livestock markets
FAC = {"tw": "Test weight (lb per bushel)", "ht": "Heat-damaged kernels (%)", "dkt": "Total damaged kernels (%)", "bcfm": "Broken corn and foreign material (%)", "fm": "Foreign material (%)", "spl": "Splits (%)", "bnfm": "Broken kernels and foreign material (%)", "shbn": "Shrunken and broken kernels (%)", "def": "Total defects (%)", "ccl": "Contrasting classes (%)", "wocl": "Wheat of other classes, total (%)"}
# Grade limits: 7 CFR 810.404 (corn), 810.1404 (sorghum), 810.1604 (soybeans), 810.2204 (wheat). Test weight is a minimum, the others are maxima.
GT = {"CORN": (("tw", "ht", "dkt", "bcfm"), [(56, .1, 3, 2), (54, .2, 5, 3), (52, .5, 7, 4), (49, 1, 10, 5), (46, 3, 15, 7)]),
      "SOYBEANS": (("ht", "dkt", "fm", "spl"), [(.2, 2, 1, 10), (.5, 3, 2, 20), (1, 5, 3, 30), (3, 8, 5, 40)]),
      "SORGHUM": (("tw", "ht", "dkt", "fm", "bnfm"), [(57, .2, 2, 1, 3), (55, .5, 5, 2, 6), (53, 1, 10, 3, 8), (51, 3, 15, 4, 10)]),
      "WHEAT": (("tw", "ht", "dkt", "fm", "shbn", "def", "ccl", "wocl"), [(60, .2, 2, .4, 3, 3, 1, 3), (58, .2, 4, .7, 5, 5, 2, 5), (56, .5, 7, 1.3, 8, 8, 3, 10), (54, 1, 10, 3, 12, 12, 10, 10), (51, 3, 15, 5, 20, 20, 10, 10)])}
GN = {"CORN": "corn", "SOYBEANS": "soybeans", "SORGHUM": "sorghum", "WHEAT": "wheat"}; WCL = {"HRW": "Hard Red Winter wheat", "HRS": "Hard Red Spring wheat", "SRW": "Soft Red Winter wheat", "SWW": "Soft White wheat", "DUWH": "Durum wheat", "HDWH": "Hard White wheat"}
FGU = "https://fgisonline.ams.usda.gov/ExportGrainReport/default.aspx"
gname = lambda x: WCL.get(x["class"], "wheat") if x["grain"] == "WHEAT" else GN[x["grain"]]
def lots():
    """Export lots with all their grading factors, the limits that apply, and the grade the factors allow."""
    for x in rows("select * from {usda-fgis-export-grain} where try_cast(tw as double) > 20 and cert_date <> '' and (grain <> 'WHEAT' or class in ('HRW','HRS','SRW','SWW','DUWH','HDWH')) order by year, serial_no, cert_date, port, destination"):
        k, T = GT[x["grain"]]
        try: v = {f: float(x[f]) for f in k}
        except (TypeError, ValueError): continue
        if x["class"] == "HRS": T = [(w,) + t[1:] for w, t in zip((58, 57, 55, 53, 50), T)]
        ok = lambda t: all(v[f] >= l if f == "tw" else v[f] <= l for f, l in zip(k, t)); g = next((i for i, t in enumerate(T, 1) if ok(t)), len(T) + 1)
        yield x, k, T, v, g
fshow = lambda f, a: "%.1f" % a if f == "tw" and abs(a * 10 - round(a * 10)) < 1e-6 else "%g" % a if f != "tw" else "%.2f" % a
def table(k, T, n): return "\n".join("U.S. No. %d: %s" % (i, "; ".join("%s %s %g" % (FAC[f].split(" (")[0].lower(), "at least" if f == "tw" else "at most", l) for f, l in zip(k, t))) for i, t in enumerate(T[:n], 1))
gid = lambda x: "%s/%s/%s" % (x["year"], x["serial_no"], x["cert_date"])
def factors(k, v): return "\n".join("%s: %s" % (FAC[f], fshow(f, v[f])) for f in k)
@family("grain_lot_grade", "grain-livestock", "score", "arithmetic", "compute", "Which US grade do these grading factors allow for this export lot, by the limits listed?", {"1": "U.S. No. 1", "2": "U.S. No. 2", "3": "U.S. No. 3", "4": "U.S. No. 4 or lower"},
        "Computed by code from the lot's inspection factors and the grade limits in 7 CFR part 810. Lots whose printed grade disagrees with the factors are left out.", ["usda-fgis-export-grain"], numeric=True, cap=16000, decision="Grade a lot of grain from its inspection factors")
def _():
    for x, k, T, v, g in lots():
        p = x["grade"]; n = re.match(r"\d", p)
        if p.startswith("SG") and g <= len(T) or n and (g > int(n.group()) if "O/B" in p else g != int(n.group())) or not p: continue
        yield Cand(gid(x), "Grain: %s\nFactors of the lot:\n%s\nLimits (all must be met):\n%s" % (gname(x), factors(k, v), table(k, T, 3)), str(min(g, 4)), None, gid(x), FGU, {"printed_grade": p, "computed_grade": g}, "", iso(x["cert_date"]))

step = lambda a, b, d: [round(a + i * d, 2) for i in range(round((b - a) / d) + 1)]
CON = {"tw": step(50, 66, 1), "m_avg": step(7, 16, .5), "dkt": step(.5, 8, .5), "bcfm": step(.5, 6, .5), "fm": step(.5, 4, .5), "spl": step(5, 30, 5), "bnfm": step(1, 9, .5), "shbn": step(.5, 5, .5), "p_avg": step(7, 18, .5)}
CNA = {**{f: FAC[f] for f in ("tw", "dkt", "bcfm", "fm", "spl", "bnfm", "shbn")}, "m_avg": "Moisture (%)", "p_avg": "Protein (%)"}
CNT = {"tw": "bushel weight of %g lb or more", "m_avg": "water content of %g%% or less", "dkt": "damage of %g%% or less", "bcfm": "BCFM of %g%% or less", "fm": "FM of %g%% or less", "spl": "split beans of %g%% or less", "bnfm": "BNFM of %g%% or less", "shbn": "SHBN of %g%% or less", "p_avg": "PRO of %g%% or more"}   # the contract uses the trade's words, the record the inspector's
@family("grain_contract_spec", "grain-livestock", "choice", "injected_error", "verify", "Does this lot meet the buyer's contract, going by the inspection record?", {"yes": "Yes, every limit in the contract is met", "no": "No, at least one limit is missed", "not_stated": "The record does not say: a value the contract needs is missing and no limit is missed"},
        "The inspection values are the USDA's; code wrote the contract limits near them and compared the two. Code removed one line from every record; in about a third of the items the contract needs it and nothing else fails. The removed line is recorded.", ["usda-fgis-export-grain"], numeric=True, balance=1.3, cap=15000, decision="Accept, reject or query a grain shipment against the contract")
def _():
    cells = defaultdict(lambda: defaultdict(list))
    for x, k, T, v, g in lots():
        r = rng("con", gid(x)); w = {}
        for f in [i for i in k if i in CON] + ["m_avg"] + (["p_avg"] if x["grain"] == "WHEAT" else []):
            try: a = float(x[f])
            except (TypeError, ValueError): continue
            if a > 0 or f not in ("tw", "m_avg", "p_avg"): w[f] = a
        F = list(w); r.shuffle(F); lo = ("tw", "p_avg"); big = ("tw", "p_avg", "m_avg");   # these stand out by size, so they are never the missing line
        fits = lambda f, l: w[f] >= l if f in lo else w[f] <= l
        # every item has one limit close to the value, one line missing from the record and the same mix of other limits
        near = [(f, sorted(CON[f], key=lambda l: abs(l - w[f]))[:3]) for f in F]; near = [(f, [l for l in L if fits(f, l)], [l for l in L if not fits(f, l)]) for f, L in near]; near = [(f, a, b) for f, a, b in near if a and b and f != "tw"]
        if len(w) < 5 or not near: continue
        want = r.choice(["yes", "no", "not_stated"]); f, a, b = r.choice(near); C = {f: (b if want == "no" else a)[0]}   # the closest limit that fails, or the closest that holds
        for i in F:
            good = [l for l in CON[i] if fits(i, l)]
            if i != f and good and len(C) < 3 + (len(w) > 6): C[i] = r.choice(good)
        spare = [i for i in F if i not in C and i not in big and any(fits(i, l) for l in CON[i])]
        if len(C) < 3 or not spare: continue
        gone = r.choice(spare) if want == "yes" or want == "no" and r.random() < .5 else r.choice([i for i in C if i != f and i not in big] or [""])
        if not gone: continue
        o = list(C); r.shuffle(o); q = [i for i in w if i != gone]; r.shuffle(q)
        cells[x["grain"], f, C[f], gone][want].append(Cand(gid(x), "Contract: %s\n%s\nInspection record of the lot:\n%s" % (gname(x), "\n".join(CNT[i] % C[i] for i in o), "\n".join("%s: %s" % (CNA[i], fshow(i, w[i])) for i in q)), want, None, gid(x), FGU, {"limits": {f: C[f] for f in o}, "values": w, "removed": "%s: %s" % (CNA[gone], w[gone]) if gone else ""}, "", iso(x["cert_date"])))
    # the same limit and the same missing line come with each answer equally often, so that neither gives the answer away alone
    for c in cells.values():
        for w in ("yes", "no", "not_stated"): yield from c[w][:min(len(c[i]) for i in ("yes", "no", "not_stated"))]

@family("cattle_average_price_check", "grain-livestock", "noul", "injected_error", "compute", "Is the average price on the total line right? It should be the average of the prices above it, weighted by head count, to within $0.05.", {"yes": "Yes, the average price is right", "no": "No, the average price is wrong"},
        "USDA cattle price reports, where the total line equals the head-weighted average. In about half of them code changed the average price by at least $0.30; the change is recorded.", ["usda-lmr-cattle"], numeric=True, balance=1.5, cap=18000, decision="Check the average price in a cattle market report before a formula contract settles on it")
def _():
    B = defaultdict(list); f = lambda s: float(str(s).replace(",", ""))
    for x in rows("select * from {usda-lmr-cattle} order by slug, strptime(report_date, '%m/%d/%Y'), class_description, selling_basis_description, grade_description"): B[x["slug"], x["report_date"], x["class_description"], x["selling_basis_description"]].append(x)
    for (s, d, c, b), L in B.items():
        t = [x for x in L if x["grade_description"].startswith("Total")]; q = [x for x in L if not x["grade_description"].startswith("Total")]
        if len(t) != 1 or len(q) < 2: continue
        P = [f(x["weighted_avg_price"]) for x in q]; H = [f(x["head_count"]) for x in q]; T = f(t[0]["weighted_avg_price"]); w = sum(a * n for a, n in zip(P, H)) / sum(H)
        if sum(H) != f(t[0]["head_count"]) or abs(w - T) > .011 or max(P) - min(P) < .8: continue
        r = rng("cattle", s, d, c, b); no = r.random() < .5; v = T; plain = sum(P) / len(P)
        if no:
            v = round(plain if abs(plain - T) >= .3 and r.random() < .5 else r.uniform(min(P), max(P)), 2)
            if abs(v - T) < .3: v = round(T + r.choice([-1, 1]) * r.uniform(.3, .3 + (max(P) - min(P)) / 2), 2)
            if not min(P) <= v <= max(P): continue
        m, dd, y = d.split("/")
        yield Cand("%s/%s" % (s, d), "%s cattle report, %s-%s-%s: %s, %s\nQuality | head | average weight (lb) | average price ($ per cwt)\n%s\nTotal | %s | %s | %.2f" % (t[0]["report"], y, m, dd, c.lower(), b.lower(), "\n".join("%s | %s | %s | %s" % (x["grade_description"].strip(), x["head_count"], x["weight_range_avg"], x["weighted_avg_price"]) for x in q), t[0]["head_count"], t[0]["weight_range_avg"], v), "no" if no else "yes", None, "%s/%s/%s/%s" % (s, d, c, b), "https://mpr.datamart.ams.usda.gov/services/v1.1/reports/%s/Detail?q=report_date=%s" % (s, d), {"printed_average": T, "shown": v, "changed": no}, "", "%s-%s-%s" % (y, m, dd))
