"""Construction, engineering and real estate: planning permission, building permits and inspections, building and housing violations,
rental buildings and house prices, building energy, bridges and dams, building specifications, and works tenders."""
import json, math, os, re, time, unicodedata, urllib.parse, zipfile
from collections import Counter, defaultdict
from ..core import *
from ..families.util import rows, YN
from ..private import AFTER, lists, named
from ..sources import TMP, sector, source

S = "construction-real-estate"
sector(S, "Construction, engineering & real estate", ["23", "53", "5413"], "Planning, permits, inspections, building and housing violations, rental buildings, energy, bridges, specifications and works tenders.", {
    "planning-zoning": "Planning permission & zoning",
    "building-permits": "Building permits & inspections",
    "building-violations": "Building & housing violations",
    "rental-buildings": "Rental buildings & property values",
    "building-energy": "Building energy",
    "bridges-dams": "Bridges & dams",
    "building-specs": "Building specifications",
    "works-tenders": "Construction tenders & bids",
})

CSV = "read_csv(%s, all_varchar=true, header=true, delim=',', quote='\"', escape='\"', union_by_name=true)"   # stated in full: with a guessed format DuckDB drops rows that have quoted text
def soda(get, host, id, select, wheres=("",), order=":id", limit=50000, pages=99):
    """Rows of a Socrata table as CSV pages -> a DuckDB table expression. `wheres` are separate filters, read one after the other."""
    fs = []
    for i, w in enumerate(wheres):
        for p in range(pages):
            q = {"$select": select, "$limit": limit, "$offset": p * limit, "$order": order}
            if w: q["$where"] = w
            f = get.file("https://%s/resource/%s.csv?%s" % (host, id, urllib.parse.urlencode(q)), "%s-%d-%d.csv" % (id, i, p), timeout=300)
            if os.path.getsize(f) < 400 and sum(1 for _ in open(f, encoding="utf-8")) < 2: break
            fs.append(f)
            if os.path.getsize(f) < limit * 8 or sum(1 for _ in open(f, encoding="utf-8", errors="replace")) < limit: break
    return CSV % json.dumps(fs).replace('"', "'")
# ------------------------------------------------------------------ sources: planning
IE = "https://services.arcgis.com/NzlPQPKn5QF9v2US/arcgis/rest/services/IrishPlanningApplications/FeatureServer/0/query?"
IEF = "OBJECTID,PlanningAuthority,ApplicationNumber,DevelopmentDescription,ApplicationType,Decision,AreaofSite,NumResidentialUnits,OneOffHouse,FloorArea,ReceivedDate,DecisionDate,AppealRefNumber,AppealDecision,AppealDecisionDate,AppealSubmittedDate,FIRequestDate"
@source("ie-planning-applications", S, "Department of Housing, Local Government and Heritage, Ireland, from the planning registers of the local authorities", "CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/", "https://data-housinggovie.opendata.arcgis.com/", "Applicants' names and addresses, and the address of the site, are not requested.")
def _(get):
    g = lambda **k: get.json(IE + urllib.parse.urlencode({"f": "json", "returnGeometry": "false", "outFields": IEF, "orderByFields": "OBJECTID", **k}))
    for w in ("AppealDecision LIKE '%GRANT%' OR AppealDecision LIKE '%REFUSE%' OR AppealDecision LIKE '%CONDITIONAL%' OR AppealDecision LIKE '%Granted%'", "Decision LIKE '%REFUSE%' AND (AppealDecision = '' OR AppealDecision IS NULL OR AppealDecision = 'n/a')", "Decision NOT LIKE '%REFUSE%' AND (AppealDecision = '' OR AppealDecision IS NULL OR AppealDecision = 'n/a') AND MOD(OBJECTID, 6) = 0"):
        last = -1
        while True:
            fs = g(where="(%s) AND OBJECTID > %d" % (w, last), resultRecordCount=2000).get("features", [])
            for x in fs: yield x["attributes"]
            if not fs: break
            last = fs[-1]["attributes"]["OBJECTID"]

@source("calgary-development-permits", S, "City of Calgary", "Open Government Licence - City of Calgary 2.1", "https://data.calgary.ca/stories/s/Open-Calgary-Terms-of-Use/u45n-7awa", "https://data.calgary.ca/d/6933-unw5", "Applicants and addresses are not requested.")
def _(get):
    return "select * from " + soda(get, "data.calgary.ca", "6933-unw5", "permitnum,category,description,proposedusedescription,permitteddiscretionary,landusedistrict,landusedistrictdescription,applieddate,decisiondate,decision,decisionby,sdabhearingdate,sdabdecision,sdabdecisiondate,communityname", ["applieddate>='2005-01-01'"])

TOR = "https://ckan0.cf.opendata.inter.prod-toronto.ca/api/3/action/package_show?id="
def toronto(get, pack, pat):
    return [get.file(r["url"], "%s.csv" % re.sub(r"\W+", "-", r["name"]), headers={"Accept": "*/*"}) for r in get.json(TOR + pack)["result"]["resources"] if r["format"] == "CSV" and r["url"].endswith(".csv") and re.search(pat, r["name"])]
# ------------------------------------------------------------------ sources: permits, inspections, violations
LA = "data.lacity.org"
@source("la-building-permits", S, "City of Los Angeles, Department of Building and Safety", "CC BY 4.0", "https://data.lacity.org/d/pi9x-tg5x", "https://data.lacity.org/d/pi9x-tg5x", "Addresses are not requested.")
def _(get):
    return "select * from " + soda(get, LA, "pi9x-tg5x", "permit_nbr,zone,permit_group,permit_type,permit_sub_type,use_desc,issue_date,status_desc,valuation,square_footage,work_desc", ["issue_date>='2020-01-01' and work_desc is not null"])

@source("la-building-inspections", S, "City of Los Angeles, Department of Building and Safety", "CC0 1.0", "https://data.lacity.org/d/9w5z-rg2h", "https://data.lacity.org/d/9w5z-rg2h", "All inspections of a sample of the permits in la-building-permits. Addresses are not requested.")
def _(get):
    import duckdb
    P = [x[0] for x in duckdb.execute("select permit_nbr from 'data/raw/la-building-permits.parquet' where permit_type in ('Bldg-Alter/Repair','Bldg-New','Bldg-Addition','Swimming-Pool/Spa','Nonbldg-New') and issue_date between '2021' and '2026-07' order by md5(permit_nbr) limit 30000").fetchall()]
    for i in range(0, len(P), 150):
        q = {"$select": "permit,inspection_date,inspection,inspection_result", "$where": "permit in(%s)" % ",".join("'%s'" % x.replace("-", " ") for x in P[i:i + 150]), "$limit": 50000, "$order": "permit,inspection_date"}
        yield from get.json("https://%s/resource/9w5z-rg2h.json?%s" % (LA, urllib.parse.urlencode(q)))

SF = "data.sfgov.org"
@source("sf-building-permits", S, "City and County of San Francisco, Department of Building Inspection", "Open Data Commons PDDL 1.0", "https://opendatacommons.org/licenses/pddl/1-0/", "https://data.sfgov.org/d/i98e-djp9", "Addresses are not requested.")
def _(get):
    w = "filed_date between '%d-01-01' and '%d-12-31' and description is not null and permit_type_definition%s'otc alterations permit' and status in('complete','expired','issued','withdrawn','cancelled')"
    return "select * from " + soda(get, SF, "i98e-djp9", "permit_number,permit_type_definition,filed_date,issued_date,completed_date,description,status,status_date,estimated_cost,existing_use,existing_units,proposed_use,proposed_units,number_of_existing_stories,number_of_proposed_stories,plansets", [w % (y, y, "!=") for y in range(2008, 2026)] + [(w % (y, y, "=")).replace("-12-31", "-02-28") for y in range(2010, 2024)], limit=50000)

NY = "data.cityofnewyork.us"; NYT = ("NYC Open Data terms: no restrictions on use", "https://opendata.cityofnewyork.us/faq/")

@source("nyc-dob-ecb-violations", S, "New York City Department of Buildings", *NYT, "https://data.cityofnewyork.us/d/6bgk-3dad", "Names and addresses of respondents are not requested.")
def _(get):
    return "select * from " + soda(get, NY, "6bgk-3dad", "ecb_violation_number,boro,issue_date,served_date,hearing_date,severity,violation_type,violation_description,section_law_description1,infraction_code1,aggravated_level,hearing_status,certification_status,penality_imposed", ["issue_date between '%d%02d01' and '%d%02d31' and violation_description is not null" % (y, m, y, m) for y in range(2010, 2027) for m in ((2, 9) if y < 2024 else (1, 3, 5, 7, 9, 10))])

@source("nyc-hpd-housing-violations", S, "New York City Department of Housing Preservation and Development", *NYT, "https://data.cityofnewyork.us/d/wvxf-dwi5", "Addresses and building numbers are not requested.")
def _(get):
    return "select * from " + soda(get, NY, "wvxf-dwi5", "violationid,novid,class,inspectiondate,novissueddate,originalcorrectbydate,ordernumber,novdescription,currentstatus,currentstatusdate,novtype,rentimpairing", ["inspectiondate between '%d-%02d-01' and '%d-%02d-10' and class in('A','B','C')" % (y, m, y, m) for y in range(2014, 2027) for m in (2, 10)])

# ------------------------------------------------------------------ sources: rental buildings, sales, energy
@source("toronto-rentsafe-evaluations", S, "City of Toronto", "Open Government Licence - Toronto", "https://open.toronto.ca/open-data-licence/", "https://open.toronto.ca/dataset/apartment-building-evaluation/", "Street addresses are left out.")
def _(get):
    a, b = [next(f for f in toronto(get, "apartment-building-evaluation", p)) for p in (r"^Pre-2023.*csv$", r"^Apartment Building Evaluations 2023.*csv$")]
    get.kinds = (a, b); return "select 'old' as form, to_json(t)::varchar as rec from %s t union all select 'new', to_json(t)::varchar from %s t" % (CSV % ("'%s'" % a), CSV % ("'%s'" % b))

@source("nyc-property-sales", S, "New York City Department of Finance", *NYT, "https://data.cityofnewyork.us/d/w2pb-icbu", "Addresses, apartment numbers and lot numbers are not requested.")
def _(get):
    return "select * from " + soda(get, NY, "w2pb-icbu", ":id as rid,borough,neighborhood,building_class_category,building_class_at_time_of,residential_units,commercial_units,land_square_feet,gross_square_feet,year_built,sale_price,sale_date", ["sale_date>='2019-01-01' and gross_square_feet>'0' and sale_price>100000 and borough in('2','3','4','5')"])

@source("nyc-ll84-energy", S, "New York City Mayor's Office of Climate and Environmental Justice", *NYT, "https://data.cityofnewyork.us/d/5zyy-y8am", "Names and addresses of buildings are not requested.")
def _(get):
    return "select * from " + soda(get, NY, "5zyy-y8am", "report_year,property_id,nyc_borough_block_and_lot as bbl,primary_property_type_self,largest_property_use_type,year_built,number_of_buildings,occupancy,energy_star_score,site_eui_kbtu_ft,weather_normalized_site_eui,national_median_site_eui,site_energy_use_kbtu,source_eui_kbtu_ft,percent_electricity,district_steam_use_kbtu,natural_gas_use_kbtu,electricity_use_grid_purchase,total_location_based_ghg,property_gfa_self_reported,property_gfa_calculated", limit=50000)

NBI = "https://www.fhwa.dot.gov/bridge/nbi/"
def nbi(get, year):
    """One bridge in four, as dicts. Read line by line: text fields stand in single quotes and hold unescaped ones, which DuckDB drops without a word."""
    import io
    z = zipfile.ZipFile(get.file(NBI + "%dhwybronefiledel.zip" % year, "nbi%d.zip" % year)); F = re.compile(r"(?:'((?:[^']|'(?!,|$))*)'|([^,]*))(?:,|$)"); H = None
    for l in io.TextIOWrapper(z.open(max(z.infolist(), key=lambda i: i.file_size).filename), encoding="latin-1"):
        if not H: H = l.strip().split(","); continue
        v = [(a or b).strip() for a, b in F.findall(l.rstrip("\r\n"))][:len(H)]
        if len(v) != len(H): raise ValueError("a line of the bridge file does not fit its header: " + l[:200])
        x = dict(zip(H, v))
        if h(x["STATE_CODE_001"], x["STRUCTURE_NUMBER_008"]) % 4 == 0 and x["RECORD_TYPE_005A"] == "1": yield {k: x.get(k) for k in NBC}
NBC = "STATE_CODE_001 STRUCTURE_NUMBER_008 FEATURES_DESC_006A YEAR_BUILT_027 TRAFFIC_LANES_ON_028A ADT_029 YEAR_ADT_030 DESIGN_LOAD_031 OPEN_CLOSED_POSTED_041 SERVICE_ON_042A SERVICE_UND_042B STRUCTURE_KIND_043A STRUCTURE_TYPE_043B MAIN_UNIT_SPANS_045 MAX_SPAN_LEN_MT_048 STRUCTURE_LEN_MT_049 DECK_WIDTH_MT_052 DECK_COND_058 SUPERSTRUCTURE_COND_059 SUBSTRUCTURE_COND_060 CHANNEL_COND_061 CULVERT_COND_062 OPERATING_RATING_064 INVENTORY_RATING_066 STRUCTURAL_EVAL_067 WATERWAY_EVAL_071 DATE_OF_INSPECT_090 INSPECT_FREQ_MONTHS_091 YEAR_RECONSTRUCTED_106 PERCENT_ADT_TRUCK_109 SCOUR_CRITICAL_113 BRIDGE_CONDITION LOWEST_RATING".split()
# ------------------------------------------------------------------ sources: bridges, dams, specifications, tenders
@source("fhwa-national-bridge-inventory-2025", S, "US Federal Highway Administration", "US government work", "https://www.fhwa.dot.gov/bridge/nbi/ascii.cfm", "https://www.fhwa.dot.gov/bridge/nbi/ascii2025.cfm", "One bridge in four. Under 23 USC 409 the data may not be used as evidence in a damages case.")
def _(get): yield from nbi(get, 2025)
@source("fhwa-national-bridge-inventory-2019", S, "US Federal Highway Administration", "US government work", "https://www.fhwa.dot.gov/bridge/nbi/ascii.cfm", "https://www.fhwa.dot.gov/bridge/nbi/ascii2019.cfm", "The same bridges, six years earlier.")
def _(get): yield from nbi(get, 2019)

@source("usace-national-inventory-of-dams", S, "US Army Corps of Engineers", "US government work", "https://nid.sec.usace.army.mil/nid/#/", "https://nid.sec.usace.army.mil/nid/#/", "Names of dams, owners and designers are left out.")
def _(get):
    p = get.file("https://nid.sec.usace.army.mil/api/nation/csv", "nid.csv")
    return "select * exclude (\"Dam Name\", \"Other Names\", \"Former Names\", \"Owner Names\", \"Designer Names\") from read_csv('%s', all_varchar=true, header=true, skip=1, delim=',', quote='\"', escape='\"')" % p

@source("ufgs-guide-specifications", S, "US Army Corps of Engineers, Naval Facilities Engineering Systems Command and Air Force Civil Engineer Center", "US government work", "https://www.wbdg.org/dod/ufgs", "https://www.wbdg.org/dod/ufgs", "The master of November 2026. The site that hosts the file is run by the National Institute of Building Sciences.")
def _(get):
    z = zipfile.ZipFile(get.file("https://www.wbdg.org/FFC/DOD/UFGS/UFGS_M.zip", "ufgs.zip"))
    for n in sorted(z.namelist()):
        if n.upper().endswith(".SEC"): yield {"file": n[:-4], "xml": z.read(n).decode("cp1252", "replace")}

CF = "https://www.contractsfinder.service.gov.uk/api/rest/2/search_notices/json"
@source("uk-contracts-finder-works", S, "UK Cabinet Office, Contracts Finder", "Open Government Licence v3.0", "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/", "https://www.contractsfinder.service.gov.uk/Search", "Notices with a construction works code (CPV 45). Contact details are not kept.")
def _(get):
    import datetime
    d = datetime.date(2016, 1, 1); seen = set()
    while d < datetime.date(2026, 12, 30):
        e = min(d + datetime.timedelta(days=21), datetime.date(2026, 12, 30)); b = {"searchCriteria": {"cpvCodes": ["45000000"], "types": ["Contract"], "statuses": ["Open", "Closed", "Awarded"], "publishedFrom": "%sT00:00:00" % d, "publishedTo": "%sT00:00:00" % e}, "size": 1000}
        for x in get.json(CF, data=json.dumps(b).encode(), headers={"Content-Type": "application/json"})["noticeList"]:
            x = x["item"]
            if x["id"] in seen: continue
            seen.add(x["id"]); yield {k: x.get(k) for k in ("id", "title", "description", "publishedDate", "awardedDate", "awardedValue", "valueLow", "valueHigh", "noticeStatus", "organisationName", "cpvCodes", "region", "start", "end")}
        d = e

# ================================================================== families: planning
def ms(x): return time.strftime("%Y-%m-%d", time.gmtime(x / 1000)) if x and 0 < x < 1.9e12 else ""
STREET = r"(?:Road|Rd|Street|St|Avenue|Ave|Lane|Ln|Drive|Dr|Terrace|Park|Place|Grove|Court|Close|Crescent|Square|Way|Boulevard|Blvd|Gardens|Row|Green|View|Heights|Quay|Hill|Estate|Manor|Lawns?|Villas|Cottages|Downs|Mews)"
CALL = re.compile(r"\(?\b\d{3}\)?[-. /]{0,3}\d{3}[-. ]{1,2}\d{4}\b|\b\d{3} \d{7}\b|\b08\d[ -]?\d{3}[ -]?\d{4}\b|\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+")      # telephone numbers and e-mail addresses
def place(s, low=False):
    """Hide street addresses, postcodes, number plates and persons in the free text of a register. `low`: the text has no capitals to go by."""
    s = CALL.sub("[contact]", s); s = re.sub(r"\b[AC-FHKNPRTV-Y]\d[\dW] ?[0-9AC-FHKNPRTV-Y]{4}\b", "[postcode]", s); s = re.sub(r"\b[A-Z]{1,2}\d[\dA-Z]? \d[A-Z]{2}\b", "[postcode]", s); s = re.sub(r"(?i)\b((?:license |lic\.? ?)?plates?(?: ?(?:no\.?|number|#))?[ :#]*)(?=[a-z -]{0,4}\d)[a-z0-9]{2,4}[ -]?[a-z0-9]{2,5}\b", r"\1[plate]", s)
    s = re.sub(r"\b(?:Mr|Mrs|Ms|Miss|Dr|Messrs)\.? (?:[A-Z][\w'’.-]*(?: (?:and|&) )?\s?){1,4}", "[name] ", s); n = r"\b(?:[Nn]o\.? ?|[Uu]nit |NO\.? ?)?\d+[A-Za-z]?(?: ?(?:[-–&,/]|and) ?\d+[A-Za-z]?)*,? "
    s = re.sub(n + r"(?:[A-Z][\w'’.]*,? ){1,3}?%s\b(?! ?(?:storey|bed))" % STREET, "[address]", s); s = re.sub(n + r"(?:[A-Z][A-Z'’.]+,? ){1,3}?%s\b" % STREET.upper(), "[address]", s)
    if low: s = re.sub(r"\b\d{1,5} ?- ?0?\d{1,2}(?:st|nd|rd|th) (?:street|st|avenue|ave)\b", "[address]", s)
    return re.sub(r"\b\d+(?:-\d+)? (?:[a-z0-9]+ ){1,2}?(?:street|avenue|ave|blvd|boulevard|terrace|st|ct)\b(?! ?(?:floor|fl))", "[address]", s) if low else s

# ------------------------------------------------------------------ private persons: a record that may name one is left out, not masked
GIVEN = frozenset("aidan ailbhe aine aisling aoife brendan brid cathal caoimhe ciaran ciara cillian clodagh cliona colm conor cormac daragh darragh declan deirdre dermot diarmuid donal donncha eamon eamonn eimear emer enda eoghan eoin fergal fergus finbarr fionn gearoid grainne liam lorcan maeve maire mairead micheal niall niamh oisin oonagh orla orlaith padraic padraig roisin ronan rory ruairi saoirse seamus sean sinead siobhan tadhg tomas una".split())      # given names common in Ireland: the shared check knows those common in the United States
NUMBERED = re.compile(r"(?i)\b(?:lic|licen[sc]ed?|registration|reg|cert|card|id|sst|osha)\b\.? ?(?:no\b\.?|num(?:ber)?|#|:|is)?[ #:._-]*[a-z]{0,2}-?\d{4,}|\b(?:ssm|sss|ssc|css?|superintendent|super|foreman|rigger|manager|coordinator|hmo)\b[ :(]{0,2}(?:#|no\b\.?) ?\d{3,}")
MISTER = re.compile(r"(?i)\b(?:mr|mrs|ms|messrs)\b\.? ?(?=[a-z]{3})")
APPLIES = re.compile(r"\b(?i:sought|applied for|lodged|submitted|requested) (?i:by|from|on behalf of):?\s+(?=[A-Z])|(?<![\w.])(?:I|We|WE)\b(?! *[.)&/-])[,:;]? +(?=[A-Z])|(?<!application )(?<!development )(?<!proposal )\b(?i:(?:intends?|wish(?:es)?)(?: to)? (?:apply|applying|seek)|(?:is|are|am)(?: hereby| also)? (?:applying|seeking))\b|\b(?i:on behalf of|applicants?:?|granted to|issued to) (?=[A-Z][A-Za-z'.]+ )|\bsought (?=[A-Z][a-z']+ [A-Z][A-Za-z']+ (?:for|to)\b)|\b(?:for|by|of|to) [A-Z]\. ?(?:[A-Z]\. ?)?[A-Z][a-z]{2,}")
CALLED = re.compile(r"(?i)\battn\b|\battention ?:|\be-?mailed\b|\b(?:(?:by|call|contact|senior|the|per|field) inspector:?|insp\.) ?(?!badge|observ|request|report|state|general|and\b|to\b|for\b|who\b|at\b|on\b|in\b)(?:[a-z]\. ?)?[a-z]{3,}")
ROLE = re.compile(r"(?i)\b(?:superintendent|super|foreman|foreperson|rigger|operator|manager|coordinator|cp|css|ssm|workers?|laborer|employee|tenants?|resident|occupant|respondent|owner|contractor|driver|mr|ms|mrs|named?|known as|observed|by|for|to|from|registered|boarders?|lodgers?|engineer|architect|inspector|applicant|designer)\b[ :;,(/.@-]{1,4}(?=([a-z']+)[ ,.]+(?:[a-z]\.? )?([a-z']+))")
SOLO = re.compile(r"(?i)\b(?:superintendent|super|foreman|foreperson|rigger|operator|manager|workers?|tenants?|occupied by|name|inspector|engineer|insp|by [a-z])\b[ :;,(/.@-]{1,4}([a-z']+)")
PAIR = re.compile(r"\b(?=([A-Z][A-Za-z']+) (?:(?:&|and|AND) [A-Z][A-Za-z']+ )?(?:[A-Z]\.? )?((?:O['’]? ?|Mc ?|Mac ?|MC ?|Ni |Nic |De |de )?[A-Z][A-Za-z'-]+)\b(?: (\w+))?)")
BLOCK = re.compile(r"(?:^|[.:;,]\s+)([A-Z][a-z]+) (?:Hills?|Fords?|Fields?|Hall|Law|Price|Lake|Banks) (?:[A-Z][a-z]+ ){2,}")      # an address block that opens with a person whose surname is a landscape word
NOBODY = re.compile(r"(?i)irish (?:water|sea)\b|con edison\b|terra cotta|ada (?:max|ramp|stall|van)|max\.? (?:h(?:igh|eight|t)?|below|wall|slope|width|w|b|s)\b")      # read as a name by the shared check, and none
SITE = re.compile(r"(?i)\s*(?:(?:&|and) (?:sons?|co|company)\b|(?:unit|wards?|wing|suite|project|phase|pond|grove|gardens?|pumping|community|c of e|sports|play|lodge|towers?|underbridge|building|passenger|entrance|lift|masonry|vc|academy|roofing|interiors|housing|level|leisure)\b)")
def private(texts, low=False, irish=False):
    """A test for the texts of one register: may this one name a private person, or show a telephone or personal licence number?
    The shared check knows US names only, so words that are rare in the register also count as names, after a given name or a word for a person. `low`: the register has no capitals. `irish`: applicants write their own notices, and "Reg." is the planning register."""
    first, last, words = lists(); flat = lambda s: unicodedata.normalize("NFKD", (s or "").replace("’", "'")).encode("ascii", "ignore").decode(); V = Counter(w for s in texts for w in set(re.findall(r"[a-z']+", flat(s).lower()))); lim = max(12, len(texts) // 8000)
    like = lambda w: len(w) > 2 and (w not in words and (w in first or w in last or w in GIVEN) and V[w] < 40 * lim or V[w] < lim); given = lambda w: w in GIVEN or w in first and w not in words and len(w) > 2
    pair = lambda a, b: (like(a) and like(b)) or (a in first or a in GIVEN) and len(a) > 2 and V[a] < 60 * lim and V[b] < 20 * lim and len(b) > 1 and (b in last or V[b] < lim)
    def f(s, title=None):
        site = lambda a, b: title is not None and (SITE.match(t, b) or t[a:b].lower() in flat(title).lower())      # tenders: buildings and firms that bear a person's name stay
        s = re.sub(r"'[sS]\b", "", flat(s)); t = s.title() if low else s
        if CALL.search(s) or CALLED.search(s) or low and re.search(r"\bc/o (?!nov)[a-z]{3,} [a-z]{3,}", s) or MISTER.search(s) or (APPLIES if irish else NUMBERED).search(s) or any(not NOBODY.match(t, a) and not site(a, b) for a, _, b in named(t)): return True
        if any(pair(m[1].lower(), m[2].lower()) for m in ROLE.finditer(s)) or any(m[1].lower() in last and m[1].lower() not in words and len(m[1]) > 1 and V[m[1].lower()] < 3 * lim for m in SOLO.finditer(s)): return True
        if any(given(m[1].lower()) for m in BLOCK.finditer(t)): return True
        for m in PAIR.finditer(t):
            a, b = m[1].lower(), re.split(r"[ ']", m[2].lower())[-1]
            if (given(a) and like(b) or a in first and len(a) > 2 and V[a] < 60 * lim and b in last and V[b] < 6 * lim) and (m[3] or "").lower() not in AFTER and m[2].lower() not in AFTER and not site(m.start(1), m.end(2)): return True
        return False
    return f

M2 = {"Dublin City Council", "South Dublin County Council", "Fingal County Council"}     # these registers give the site area in square metres, the others in hectares
def irish(where):
    bad = private([x["d"] for x in rows("select DevelopmentDescription as d from {ie-planning-applications}")], irish=True)
    for x in rows("select * from {ie-planning-applications} where %s order by OBJECTID" % where):
        x = {k: v.strip() if isinstance(v, str) else v for k, v in x.items()}; d = clean(re.split(r"(?i)[\s*(\[]*(?:significant )?further (?:information|details)|[\s*(]*revised (?:public |newspaper )?notice", x["DevelopmentDescription"] or "")[0], 1800); p = bad(d); d = place(d); p = p or "[name]" in d; t = (x["ApplicationType"] or "").lower(); a = x["PlanningAuthority"]
        kind = "Retention of work already done" if "retention" in t and "permission and" not in t else "Outline permission" if "outline" in t else "Permission" if t.startswith("permission") and "consequent" not in t else ""
        if not kind or p or len(d) < 60 or a in ("Dun Laoghaire Rathdown County Council", "Wexford County Council"): continue        # these two registers cut every description at 80 characters; notes on what came in later are cut off above
        s = x["AreaofSite"] or 0; ar = "Site area: %s m²" % num(s) if a in M2 and 40 < s < 1e6 else "Site area: %s ha" % ("%.3f" % s).rstrip("0") if a not in M2 and .005 < s < 40 else ""
        x["head"] = "\n".join(z for z in ("Planning authority: " + a, "Application for: " + kind, "Received: " + ms(x["ReceivedDate"])[:7], ar, "Homes: %d" % x["NumResidentialUnits"] if x["NumResidentialUnits"] else "", "Floor area: %s m²" % num(x["FloorArea"]) if 5 < (x["FloorArea"] or 0) < 1e6 else "", "Development: " + d) if z)
        yield x
def verdict(s):
    s = (s or "").lower(); g, r = bool(re.search(r"\bgrant|condition", s)), "refus" in s
    return None if g == r or "leave" in s or "exten" in s or "ext." in s else "refused" if r else "granted"
IEU = "https://data-housinggovie.opendata.arcgis.com/"
@family("irish_planning_refused", "planning-zoning", "noul", "later_record", "forecast", "Did the council refuse this planning application?", {"yes": "Refused.", "no": "Granted, with or without conditions."},
        "The council's later decision in the national register of planning applications. Applications that were invalid, withdrawn or partly granted are left out. The source query took every refusal and one grant in six.", ["ie-planning-applications"], decision="Judge the chance of refusal before an application is lodged or a site is bought", natural={"yes": .127, "no": .873})
def _():
    for x in irish("coalesce(trim(AppealDecision),'') in('','n/a') or OBJECTID%6=0 or lower(Decision) like '%refus%'"):
        v = verdict(x["Decision"]); d = ms(x["DecisionDate"])
        if v and d: yield Cand("%s %s" % (x["PlanningAuthority"], x["ApplicationNumber"]), x["head"], "yes" if v == "refused" else "no", None, x["ApplicationNumber"], IEU, {"decision": x["Decision"], "decided": d}, date=d)

@family("irish_planning_appeal", "planning-zoning", "noul", "later_record", "forecast", "The council's decision was appealed to the national planning board, which decides the application afresh. Did the board grant permission?", {"yes": "Granted, with or without conditions.", "no": "Refused."},
        "The board's later decision in the national register of planning applications. Appeals that were withdrawn, dismissed or partly granted are left out.", ["ie-planning-applications"], decision="Advise whether an appeal is worth its cost and delay")
def _():
    for x in irish("coalesce(trim(AppealDecision),'') not in('','n/a')"):
        c, v = verdict(x["Decision"]), verdict(x["AppealDecision"]); d = ms(x["AppealDecisionDate"]) or ms(x["AppealSubmittedDate"])
        if c and v: yield Cand("%s %s" % (x["PlanningAuthority"], x["ApplicationNumber"]), x["head"] + "\nDecision of the council: %s%s" % (c, ", " + ms(x["DecisionDate"])[:7] if x["DecisionDate"] else ""), "yes" if v == "granted" else "no", None, x["ApplicationNumber"], IEU, {"board": x["AppealDecision"], "date": d}, date=d)

@family("calgary_discretionary_use", "planning-zoning", "noul", "publisher_field", "classify", "Under Calgary's land use bylaw, is this proposal a discretionary use or development, or a permitted one?", {"yes": "Discretionary: the approving authority may refuse it.", "no": "Permitted: it must be approved if it follows the rules."},
        "The permitted or discretionary field of the city's register of development permits. The permit category is not shown. Applications that needed a relaxation of the rules, or mention one, are left out, since only the plans show that.", ["calgary-development-permits"], decision="Route an application at intake: discretionary ones need review and notice to neighbours")
def _():
    for x in rows("select * from {calgary-development-permits} where permitteddiscretionary in('Permitted','Discretionary') order by permitnum"):
        d = clean(x["description"])
        if len(d) < 25 or re.search(r"(?i)relax|discretion|permitted", d + (x["proposedusedescription"] or "")): continue
        yield Cand(x["permitnum"], "Applied: %s\nLand use district: %s (%s)\nProposal: %s\nUses: %s" % (x["applieddate"][:4], x["landusedistrict"], x["landusedistrictdescription"], place(d), clean(x["proposedusedescription"])), "yes" if x["permitteddiscretionary"] == "Discretionary" else "no", None, x["permitnum"], "https://data.calgary.ca/d/6933-unw5", {"permitteddiscretionary": x["permitteddiscretionary"], "category": x["category"]}, date=(x["applieddate"] or "")[:10])

# ================================================================== families: permits and inspections
LAT = {"Bldg-New": "New building", "Bldg-Addition": "Addition that makes a building larger", "Bldg-Alter/Repair": "Alteration or repair of a building", "Bldg-Demolition": "Demolition of a building", "Nonbldg-New": "New structure that is not a building, such as a fence, a retaining wall or a canopy", "Nonbldg-Alter/Repair": "Alteration or repair of a structure that is not a building", "Grading": "Grading: earthwork, fill and slope work", "Swimming-Pool/Spa": "Swimming pool or spa", "Sign": "Sign"}
@family("la_permit_type", "building-permits", "choice", "publisher_field", "classify", "Which type of building permit was this work filed under?", LAT, "The permit type on the record. The use, the sub-type and the permit number, whose digits show the type, are left out.", ["la-building-permits"], decision="Send an application to the right counter and fee schedule")
def _():
    bad = private([x["d"] for x in rows("select work_desc as d from {la-building-permits}")])
    for x in rows("select * from {la-building-permits} where length(work_desc)>=40 order by permit_nbr"):
        if x["permit_type"] not in LAT or re.search(r"(?i)sup+l[ei]?m|deferred submittal|revise|revision|department error|correct", x["work_desc"]) or bad(x["work_desc"]): continue        # notes on an earlier permit
        s = re.sub(r"\b\d{5}[- ]\d{5}[- ]\d{5}\b", "[permit number]", place(clean(x["work_desc"], 1200)))
        yield Cand(x["permit_nbr"], "Work: %s\nValuation: %s" % (s, money(x["valuation"] or 0)), x["permit_type"], None, x["permit_nbr"], "https://data.lacity.org/d/pi9x-tg5x", {"permit_type": x["permit_type"], "use": x["use_desc"]}, date=x["issue_date"][:10])

@family("sf_permit_expires", "building-permits", "noul", "later_record", "forecast", "Did this building permit expire before the work was signed off?", {"yes": "It expired.", "no": "The work was completed and signed off."},
        "The later status of the permit. Permits still open, withdrawn or cancelled are left out.", ["sf-building-permits"], decision="Pick the open permits to follow up before they lapse")
def _():
    bad = private([x["d"] for x in rows("select description as d from {sf-building-permits}")], low=True)
    for x in rows("select * from {sf-building-permits} where status in('complete','expired') and issued_date is not null and length(description)>=60 order by permit_number"):
        d = place(clean(x["description"], 1200), True); n = lambda v: num(float(v)) if v and float(v) else ""
        if re.search(r"(?i)expired|to complete|complete work|final inspection|renew|to obtain final", d) or bad(x["description"]): continue      # a permit taken out to finish an older one
        s = "\n".join(z for z in ("Permit: " + x["permit_type_definition"].replace("otc", "over-the-counter"), "Filed: %s, issued: %s" % (x["filed_date"][:10], x["issued_date"][:10]), "Estimated cost: " + ("$" + n(x["estimated_cost"]) if n(x["estimated_cost"]) else ""), "Existing use: %s" % (x["existing_use"] or ""), "Proposed use: %s" % (x["proposed_use"] or ""), "Homes before and after: %s, %s" % (n(x["existing_units"]) or 0, n(x["proposed_units"]) or 0) if n(x["proposed_units"]) else "", "Storeys: " + n(x["number_of_existing_stories"]), "Work: " + d) if z and not z.endswith(": "))
        yield Cand(x["permit_number"], s, "yes" if x["status"] == "expired" else "no", None, x["permit_number"], "https://data.sfgov.org/d/i98e-djp9", {"status": x["status"], "status_date": x["status_date"][:10]}, date=x["status_date"][:10])

PASS = {"Approved", "Permit Finaled", "OK to Issue CofO", "OK for CofO", "SGSOV Approved", "OK for CofC"}; FAIL = {"Corrections Issued", "Not Ready for Inspection", "SGSOV Not Ready"}
@family("la_inspection_result", "building-permits", "noul", "later_record", "forecast", "Did the work pass this next inspection?", {"yes": "Yes, it was approved in full.", "no": "No: corrections were ordered, or the work was not ready."},
        "The result the inspector then recorded. Inspections that ended in partial or conditional approval, or did not take place, are not asked about. Other inspections of the same day are not shown.", ["la-building-inspections", "la-building-permits"], decision="Plan the next trade, or a check of the site before the inspector comes")
def _():
    P = {x["permit_nbr"].replace("-", " "): x for x in rows("select permit_nbr, permit_type, work_desc, valuation, use_desc from {la-building-permits} where permit_nbr in (select replace(permit, ' ', '-') from {la-building-inspections})")}; I = defaultdict(list); bad = private([x["d"] for x in rows("select work_desc as d from {la-building-permits}")])
    for x in rows("select * from {la-building-inspections} order by permit, inspection_date, inspection"): I[x["permit"]].append((x["inspection_date"][:10], clean(x["inspection"]), x["inspection_result"] or ""))
    hide = ("Insp Scheduled", "CofO in Progress", "Insp Cancelled", "Cancelled", "Completed", "Not Applicable", "Off-Hour Fees Due", "")
    for p, L in I.items():
        x = P.get(p); r = rng("lai", p)
        if not x or bad(x["work_desc"]): continue
        c = [i for i, (d, _, v) in enumerate(L) if v in PASS | FAIL and d > L[0][0]]; r.shuffle(c)
        for i in c[:2]:
            d, n, v = L[i]; H = [z for z in L if z[0] < d and z[2] not in hide][-10:]
            if H: yield Cand(p, "Permit: %s, %s, valued at %s\nWork: %s\nInspections so far:\n%s\nNext inspection: %s, %s" % (LAT.get(x["permit_type"], x["permit_type"]).split(":")[0], (x["use_desc"] or "").lower(), money(x["valuation"] or 0), place(clean(x["work_desc"], 600)), "\n".join("- %s %s: %s" % z for z in H), d, n), "yes" if v in PASS else "no", None, p, "https://data.lacity.org/d/9w5z-rg2h", {"result": v, "date": d}, date=d)

# ================================================================== families: violations
@family("nyc_construction_violation_class", "building-violations", "score", "publisher_field", "classify", "How serious is this violation under New York City's building code classes?", {"0": "Class 3: lesser", "1": "Class 2: major", "2": "Class 1: immediately hazardous"},
        "The severity class on the summons. The infraction code, whose first digit is the class, is left out, words that name a class are masked, and each section is shown with its commonest title. The register cuts the note at about 210 characters. All lesser violations and one in nine of the others were used.", ["nyc-dob-ecb-violations"], balance=2.5, natural={"0": .04, "1": .53, "2": .43}, decision="Set the order of follow-up inspections and the penalty range")
def _():
    # the register spells the title of one section in several ways, and some spellings go with one class only: each section keeps its commonest title
    law = lambda s: [clean(z) for z in re.split(r"\s{2,}|(?<=\d)[: ]+(?=[A-Z]{3})", re.sub(r"^(?:AC|BC|FC|MC|PC)\s+(?=\d)", "", (s or "").strip()), maxsplit=1)] + [""]; T = defaultdict(Counter)
    for x in rows("select section_law_description1 as s, count(*) as n from {nyc-dob-ecb-violations} group by 1 order by 1"): k = law(x["s"]); T[k[0]][k[1]] += x["n"]
    bad = private([x["d"] for x in rows("select violation_description as d from {nyc-dob-ecb-violations}")]); T = {k: "%s: %s" % (k, max(sorted(v), key=v.get)) if max(sorted(v), key=v.get) else k for k, v in T.items()}
    for x in rows("select * from {nyc-dob-ecb-violations} where severity like 'CLASS - %' and length(violation_description)>=60 order by ecb_violation_number"):
        if x["severity"][-1] != "3" and h(x["ecb_violation_number"]) % 9 or bad(x["violation_description"]): continue
        d = re.sub(r"(?i)\bclass[ -]*(?:[123]|i{1,3}|one|two|three)\b|immediately haz\w*|\bmajor\b|\blesser\b", "[...]", clean(x["violation_description"])); w = T.get(law(x["section_law_description1"])[0], ""); c = x["severity"][-1]
        yield Cand(x["ecb_violation_number"], "Issued: %s\nEquipment or trade: %s\nSection cited: %s\nInspector's note: %s" % (x["issue_date"][:4], x["violation_type"], clean(re.sub(r"(?i)\bclass[ -]*[123]\b|immediately haz\w*", "[...]", w)) or "none", place(d) + (" [...]" if len(x["violation_description"]) > 200 else "")), str(3 - int(c)), None, x["ecb_violation_number"], "https://data.cityofnewyork.us/d/6bgk-3dad", {"severity": x["severity"], "infraction_code": x["infraction_code1"]}, date="%s-%s-%s" % (x["issue_date"][:4], x["issue_date"][4:6], x["issue_date"][6:8]))

@family("nyc_housing_violation_class", "building-violations", "score", "publisher_field", "classify", "Which hazard class does this housing violation fall in under New York City's housing maintenance code?", {"0": "Class A: non-hazardous", "1": "Class B: hazardous", "2": "Class C: immediately hazardous"},
        "The class on the notice of violation. The order number, which goes with the class, and the place in the building are left out. All notices written under one order number stay in one split.", ["nyc-hpd-housing-violations"], balance=2, decision="Set the deadline for a repair: 90 days, 30 days or 24 hours")
def _():
    n = Counter(); K = defaultdict(set); X = []
    for x in rows("select * from {nyc-hpd-housing-violations} order by md5(violationid)"):
        d = re.sub(r"(?i),? *(?:located )?(?:at|in) (?:apt|the entire apartment located).*$|,? *\d*(?:st|nd|rd|th) story.*$|located at.*$", "", CALL.sub("[contact]", clean(x["novdescription"]))).strip(" ,.-"); d = re.sub(r"(?i)\bclass \W?[abc]\W? |immediately hazardous", "", d)
        k = re.sub(r"[^a-z]+", " ", d.lower()); K[k].add(x["class"])
        if len(K[k]) == 1 and len(d) >= 45 and not n[k]: n[k] = 1; X.append((k, d, x))
    n = Counter(); bad = private([d for _, d, _ in X])
    for k, d, x in X:
        if len(K[k]) > 1 or n[x["ordernumber"]] >= 400 or bad(clean(x["novdescription"])): continue        # the same words with two classes: the class turned on something the note does not say
        n[x["ordernumber"]] += 1
        yield Cand("order " + x["ordernumber"], "Inspected: %s\nViolation: %s" % (x["inspectiondate"][:4], d), str("ABC".index(x["class"])), None, x["violationid"], "https://data.cityofnewyork.us/d/wvxf-dwi5", {"class": x["class"], "order_number": x["ordernumber"]}, date=(x["novissueddate"] or x["inspectiondate"])[:10])

# ================================================================== families: rental buildings and sales
AREAS = "ENTRANCE_LOBBY ENTRANCE_DOORS_WINDOWS SECURITY STAIRWELLS LAUNDRY_ROOMS INTERNAL_GUARDS_HANDRAILS GARBAGE_CHUTE_ROOMS GARBAGE_BIN_STORAGE_AREA ELEVATORS STORAGE_AREAS_LOCKERS INTERIOR_WALL_CEILING_FLOOR INTERIOR_LIGHTING_LEVELS GRAFFITI EXTERIOR_CLADDING EXTERIOR_GROUNDS EXTERIOR_WALKWAYS BALCONY_GUARDS WATER_PEN_EXT_BLDG_ELEMENTS PARKING_AREA OTHER_FACILITIES".split()
@family("rental_building_audit_tier", "rental-buildings", "score", "arithmetic", "compute", "What follows from this evaluation? The score is the sum of the area scores divided by the highest possible sum (5 for each area that was scored), as a whole percentage. Areas marked N/A do not count.",
        {"0": "50% or less: a full building audit", "1": "51% to 65%: evaluated again in one year", "2": "66% to 85%: evaluated again in two years", "3": "86% or more: evaluated again in three years"},
        "Worked out from the area scores under the rule in the question. The score equals the one the city published for every evaluation used. All evaluations within four points of a limit were used, and one in three of the others.", ["toronto-rentsafe-evaluations"], numeric=True, natural={"0": .013, "1": .288, "2": .525, "3": .174}, decision="Schedule the next inspection of an apartment building")
def _():
    for x in rows("select rec from {toronto-rentsafe-evaluations} where form='old' order by rec"):
        x = json.loads(x["rec"]); v = [(a, x.get(a)) for a in AREAS]; n = [int(b) for _, b in v if b and b.isdigit()]
        if len(n) < 8 or not (x["SCORE"] or "").isdigit() or "*" in (x["SITE_ADDRESS"] or ""): continue
        q = 100 * sum(n) / (5 * len(n)); s = int(q + .5)
        if s != int(x["SCORE"]) or min(abs(q - b) for b in (50.5, 65.5, 85.5)) < .1: continue
        if min(abs(q - b) for b in (50.5, 65.5, 85.5)) > 4 and h("rentsafe", x["RSN"], x["EVALUATION_COMPLETED_ON"]) % 3: continue
        yield Cand("RSN" + x["RSN"], "Apartment building, built %s, %s storeys, %s homes. Scores from 1 (worst) to 5 (best):\n%s" % (x["YEAR_BUILT"] or "in an unknown year", x["CONFIRMED_STOREYS"], x["CONFIRMED_UNITS"], "\n".join("%s: %s" % (a.replace("_", " ").replace("PEN EXT BLDG", "penetration, external building").capitalize(), b or "N/A") for a, b in v)), "0" if s <= 50 else "1" if s <= 65 else "2" if s <= 85 else "3", None, "%s/%s" % (x["RSN"], x["EVALUATION_COMPLETED_ON"]), "https://open.toronto.ca/dataset/apartment-building-evaluation/", {"published_score": x["SCORE"], "published_result": x["RESULTS_OF_SCORE"]}, date=(x["EVALUATION_COMPLETED_ON"] or "")[:10])

@family("house_sale_price_band", "rental-buildings", "choice", "later_record", "forecast", "In which band was this property's sale price?", {},
        "The price the property was then sold for, in the city's record of sales. The five bands are equally wide in proportion, and code drew at random which of them holds the price. Sales at less than 40% or more than 250% of the usual price per square foot of the area and year are left out, since many are not sales on the open market.", ["nyc-property-sales"], numeric=True, decision="Check an appraisal or an asking price against comparable sales")
def _():
    from statistics import median
    B = {"2": "Bronx", "3": "Brooklyn", "4": "Queens", "5": "Staten Island"}; G = defaultdict(list); f = lambda s: int(float(re.sub(r"[^\d.]", "", s or "") or 0))
    for x in rows("select * from {nyc-property-sales} where building_class_category in('01 ONE FAMILY DWELLINGS','02 TWO FAMILY DWELLINGS','03 THREE FAMILY DWELLINGS') order by sale_date, rid"):
        x["g"], x["l"], x["p"], x["d"] = f(x["gross_square_feet"]), f(x["land_square_feet"]), f(x["sale_price"]), x["sale_date"][:10]
        if x["g"] > 500 and x["l"] > 500: G[x["borough"], x["neighborhood"].strip(), x["building_class_category"][3:].strip()].append(x)
    say = lambda x: "built %s, %s sq ft on a lot of %s sq ft" % (x["year_built"] or "unknown", num(x["g"]), num(x["l"]))
    for (b, nb, c), X in sorted(G.items()):
        Y = defaultdict(list)
        for x in X: Y[x["d"][:4]].append(x["p"] / x["g"])
        m = {y: median(v) for y, v in Y.items() if len(v) >= 10}; X = [x for x in X if x["d"][:4] in m and .4 < x["p"] / x["g"] / m[x["d"][:4]] < 2.5]
        for i, x in enumerate(X):
            y = str(int(x["d"][:4]) - 1) + x["d"][4:]; C = [z for z in X[max(0, i - 400):i] if y <= z["d"] < x["d"]]
            if len(C) < 5: continue
            C = sorted(sorted(C, key=lambda z: abs(math.log(z["g"] / x["g"])) + .5 * abs(math.log(z["l"] / x["l"])) + abs(int(z["year_built"] or 1930) - int(x["year_built"] or 1930)) / 200)[:5], key=lambda z: z["d"]); r = rng("sale", x["rid"]); j = r.randrange(5); w = 1.3; lo = x["p"] / w ** (r.random() + j); e = [round(lo * w ** k, -3) for k in range(6)]
            if not e[j] <= x["p"] < e[j + 1]: continue
            yield Cand(x["rid"], "%s, %s, %s.\nThe property: %s. Sold in %s.\nEarlier sales of the same kind in the area:\n%s" % (nb.title(), B[b], c.lower().replace("dwellings", "dwelling"), say(x), x["d"][:7], "\n".join("- %s: %s, %s" % (z["d"][:7], money(z["p"]), say(z)) for z in C)), LET[j], {LET[k]: "%s to %s" % (money(e[k]), money(e[k + 1] - 1)) for k in range(5)}, x["rid"], "https://data.cityofnewyork.us/d/w2pb-icbu", {"sale_price": x["p"], "sale_date": x["d"]}, date=x["d"])

# ================================================================== families: building energy
fl = lambda s: float(s) if s and re.fullmatch(r"-?\d+(\.\d+)?(e[+-]?\d+)?", str(s).lower()) else None
@family("energy_report_adds_up", "building-energy", "noul", "injected_error", "compute", "Do these figures fit together to within 3%? The fuels should add up to the total, and the total divided by the floor area should equal the energy use intensity.", {"yes": "Yes, all of them fit.", "no": "No, at least one figure does not fit the others."},
        "Annual energy reports of buildings whose published fuels, total, floor area and intensity agree within 1%. In half of them code changed one figure, by 6% to 70%.", ["nyc-ll84-energy"], numeric=True, decision="Accept or send back a building's yearly energy report")
def _():
    for x in rows("select * from {nyc-ll84-energy} order by report_year, property_id"):
        v = {"Grid electricity": fl(x["electricity_use_grid_purchase"]), "Natural gas": fl(x["natural_gas_use_kbtu"]), "District steam": fl(x["district_steam_use_kbtu"])}; v = {k: a for k, a in v.items() if a}; T, A, E = fl(x["site_energy_use_kbtu"]), fl(x["property_gfa_self_reported"]), fl(x["site_eui_kbtu_ft"])
        if len(v) < 2 or not T or not A or not E or E < 10 or abs(sum(v.values()) / T - 1) > .01 or abs(T / A / E - 1) > .01 or min(v.values()) < .1 * T: continue
        r = rng("ll84", x["property_id"], x["report_year"]); F = {**v, "Total": T, "Floor area": A, "Energy use intensity": E}; e = {"property_id": x["property_id"], "report_year": x["report_year"]}
        if r.random() < .5:
            k = r.choice(list(F)); o = F[k]
            for _ in range(40):
                n = corrupt(r, o * 10 if k == "Energy use intensity" else o)[0] / (10 if k == "Energy use intensity" else 1)
                if n > 0 and .06 < abs(n / o - 1) and 1 / 1.7 < n / o < 1.7 and (k not in v or abs(n - o) > .06 * T): break
            else: continue
            F[k] = n; e.update(changed=k, published=o, shown=n)
        u = lambda k: "%.1f kBtu per sq ft" % F[k] if k == "Energy use intensity" else num(F[k]) + (" sq ft" if k == "Floor area" else " kBtu")
        yield Cand("nyc" + x["property_id"], "Building: %s, built %s\nReport year: %s\n%s" % (x["primary_property_type_self"], x["year_built"], x["report_year"], "\n".join("%s: %s" % (k, u(k)) for k in F)), "no" if "changed" in e else "yes", None, "%s/%s" % (x["property_id"], x["report_year"]), "https://data.cityofnewyork.us/d/5zyy-y8am", e, date=x["report_year"])

# ================================================================== families: bridges and dams
STATE = dict(zip("01 02 04 05 06 08 09 10 11 12 13 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 44 45 46 47 48 49 50 51 53 54 55 56 72 78 66".split(), "Alabama,Alaska,Arizona,Arkansas,California,Colorado,Connecticut,Delaware,District of Columbia,Florida,Georgia,Hawaii,Idaho,Illinois,Indiana,Iowa,Kansas,Kentucky,Louisiana,Maine,Maryland,Massachusetts,Michigan,Minnesota,Mississippi,Missouri,Montana,Nebraska,Nevada,New Hampshire,New Jersey,New Mexico,New York,North Carolina,North Dakota,Ohio,Oklahoma,Oregon,Pennsylvania,Rhode Island,South Carolina,South Dakota,Tennessee,Texas,Utah,Vermont,Virginia,Washington,West Virginia,Wisconsin,Wyoming,Puerto Rico,Virgin Islands,Guam".split(",")))
KIND = {"1": "concrete", "2": "continuous concrete", "3": "steel", "4": "continuous steel", "5": "prestressed concrete", "6": "continuous prestressed concrete", "7": "timber", "8": "masonry", "9": "aluminium or iron"}
SHAPE = {"01": "slab", "02": "stringer or multi-beam", "03": "girder and floorbeam", "04": "tee beam", "05": "box beam, multiple", "06": "box beam, single", "07": "frame", "09": "deck truss", "10": "through truss", "11": "deck arch", "12": "through arch", "19": "culvert", "21": "segmental box girder", "22": "channel beam"}
SCOUR = {"0": "failed and closed", "1": "failure imminent", "2": "scour critical, extensive scour seen", "3": "scour critical, foundations unstable for the calculated scour", "4": "stable, but exposed foundations need protection", "5": "stable for the calculated scour", "6": "not yet evaluated", "7": "countermeasures installed", "8": "stable, scour above the footing", "9": "foundations on dry land", "U": "unknown foundation", "T": "tidal, not evaluated", "N": "not over water"}
def bridge(x):
    k = KIND.get(x["STRUCTURE_KIND_043A"]); t = SHAPE.get(x["STRUCTURE_TYPE_043B"]); y = x["YEAR_RECONSTRUCTED_106"]
    if not k or not t or x["STATE_CODE_001"] not in STATE: return None
    return "Road bridge in %s, built %s%s: %s, %s\nMain spans: %s, longest %s m, total length %s m\nTraffic: %s vehicles a day (%s), %s%% trucks" % (STATE[x["STATE_CODE_001"]], x["YEAR_BUILT_027"], ", rebuilt " + y if y not in ("", "0", "0000") else "", k, t, x["MAIN_UNIT_SPANS_045"], x["MAX_SPAN_LEN_MT_048"], x["STRUCTURE_LEN_MT_049"], num(x["ADT_029"] or 0), x["YEAR_ADT_030"], x["PERCENT_ADT_TRUCK_109"] or "0")
def parts(x):
    c = [("Deck", x["DECK_COND_058"]), ("Superstructure", x["SUPERSTRUCTURE_COND_059"]), ("Substructure", x["SUBSTRUCTURE_COND_060"])]
    return [("Culvert", x["CULVERT_COND_062"])] if x["CULVERT_COND_062"].isdigit() else c if all(v.isdigit() for _, v in c) else None
def seen(x): d = x["DATE_OF_INSPECT_090"].zfill(4); return "20%s-%s" % (d[2:], d[:2]) if "01" <= d[:2] <= "12" else ""
NBU = "https://www.fhwa.dot.gov/bridge/nbi/ascii%d.cfm"
@family("bridge_summary_checks", "bridges-dams", "choice", "injected_error", "compute", "Does the condition class in the summary follow from the ratings? The class goes by the lowest of the deck, superstructure and substructure ratings, or for a culvert by the culvert rating alone. Good is 7 or more, fair is 5 or 6, poor is 4 or less. Other ratings do not count.",
        {"yes": "Yes, the ratings settle that class.", "no": "No, the ratings rule that class out.", "unknown": "The record does not say: a rating is missing, and those given fit more than one class."}, "The federal rule applied to the ratings in the inventory; without changes it gives the published class for every bridge in the file. In half of the items code put another class in the summary. From some code took out one rating, and then worked out which classes the ratings that are left allow.", ["fhwa-national-bridge-inventory-2025"],
        numeric=True, decision="Check the summary of a bridge inspection before it is filed, and notice when the record is incomplete")
def _():
    cls = lambda m: "good" if m > 6 else "fair" if m > 4 else "poor"
    for x in rows("select * from {fhwa-national-bridge-inventory-2025} order by STATE_CODE_001, STRUCTURE_NUMBER_008"):
        b = bridge(x); c = parts(x)
        if not b or not c: continue
        r = rng("nbi", x["STATE_CODE_001"], x["STRUCTURE_NUMBER_008"]); true = cls(min(int(v) for _, v in c))
        if true != "poor" and r.random() > .16: continue
        L = [("%s rating" % k, v) for k, v in c] + [(k, x[f]) for k, f in (("Channel rating", "CHANNEL_COND_061"), ("Waterway adequacy", "WATERWAY_EVAL_071")) if x[f].isdigit()]; e = {"structure": x["STRUCTURE_NUMBER_008"], "published_condition": x["BRIDGE_CONDITION"], "ratings": dict(c)}
        said = r.choice([k for k in ("good", "fair", "poor") if k != true]) if r.random() < .5 else true; e["class_in_summary"] = said; left = [int(v) for _, v in c]; can = {true}
        if len(c) > 1 and r.random() < {"good": .1, "fair": .2, "poor": .4}[true]:
            i = r.randrange(len(c)); e["removed"] = "%s: %s" % L.pop(i); left.pop(i); can = {cls(min(left + [k])) for k in range(10)}
        elif len(L) > len(c) and r.random() < .3: e["removed"] = "%s: %s" % L.pop(r.randrange(len(c), len(L)))
        yield Cand("%s/%s" % (x["STATE_CODE_001"], x["STRUCTURE_NUMBER_008"]), "%s\nInspected: %s\n%s\nSummary: the bridge is in %s condition." % (b, seen(x) or "date not given", "\n".join("%s: %s" % z for z in L), said), "no" if said not in can else "yes" if can == {said} else "unknown", None, x["STRUCTURE_NUMBER_008"], NBU % 2025, e, date="2025")

@family("bridge_falls_to_poor", "bridges-dams", "noul", "later_record", "forecast", "This bridge was in fair condition in the 2019 inventory. Was it in poor condition in the 2025 inventory?", {"yes": "Yes, at least one main component had dropped to 4 or less.", "no": "No, it was still fair or had become good."},
        "The condition of the same bridge in the federal inventory of 2025. Bridges that were replaced, or are no longer in the file, are left out.", ["fhwa-national-bridge-inventory-2019", "fhwa-national-bridge-inventory-2025"], numeric=True, decision="Choose which fair bridges to repair before they become poor")
def _():
    for x in rows("select a.*, b.BRIDGE_CONDITION as later, b.LOWEST_RATING as low, b.DATE_OF_INSPECT_090 as d2 from {fhwa-national-bridge-inventory-2019} a join {fhwa-national-bridge-inventory-2025} b on a.STATE_CODE_001=b.STATE_CODE_001 and a.STRUCTURE_NUMBER_008=b.STRUCTURE_NUMBER_008 and a.YEAR_BUILT_027=b.YEAR_BUILT_027 where a.BRIDGE_CONDITION='F' and b.DATE_OF_INSPECT_090<>a.DATE_OF_INSPECT_090 order by a.STATE_CODE_001, a.STRUCTURE_NUMBER_008"):
        b = bridge(x); c = parts(x)
        if not b or not c: continue
        L = c + [(k, x[f]) for k, f in (("Channel", "CHANNEL_COND_061"),) if x[f].isdigit()]
        yield Cand("%s/%s" % (x["STATE_CODE_001"], x["STRUCTURE_NUMBER_008"]), "%s\nInspected: %s, every %s months\nRatings from 0 (failed) to 9 (excellent): %s\nScour: %s\nInventory load rating: %s tonnes" % (b, seen(x) or "date not given", x["INSPECT_FREQ_MONTHS_091"], ", ".join("%s %s" % (k.lower(), v) for k, v in L), SCOUR.get(x["SCOUR_CRITICAL_113"], "not given"), x["INVENTORY_RATING_066"] or "not given"),
                   "yes" if x["later"] == "P" else "no", None, x["STRUCTURE_NUMBER_008"], NBU % 2025, {"condition_2025": x["later"], "lowest_rating_2025": x["low"], "inspected": seen({"DATE_OF_INSPECT_090": x["d2"]})}, date="2025")

@family("dam_hazard_class", "bridges-dams", "score", "publisher_field", "classify", "What is the hazard potential of this dam: how much harm would its failure do downstream?", {"0": "Low: no probable loss of life, and losses mostly on the owner's land", "1": "Significant: no probable loss of life, but economic or environmental damage", "2": "High: loss of life is probable"},
        "The hazard potential classification in the National Inventory of Dams. Fields that follow from it are left out: the emergency plan, the inspection interval, the condition assessment and who regulates the dam.", ["usace-national-inventory-of-dams"], numeric=True, balance=2, decision="Screen dams for the class that sets design, inspection and emergency plan duties")
def _():
    for x in rows("select * from {usace-national-inventory-of-dams} order by \"NID ID\""):
        l = {"Low": "0", "Significant": "1", "High": "2"}.get(x["Hazard Potential Classification"]); g = lambda k, u="": "%s: %s%s" % (k.split(" (")[0], ("%.2f" % fl(x[k]) if fl(x[k]) < 10 and fl(x[k]) % 1 else num(fl(x[k]))) if fl(x[k]) else x[k], u) if x[k] and x[k] != "0" else ""
        v = [z for z in (g("Primary Purpose"), g("Primary Dam Type"), g("NID Height (Ft)", " ft"), g("Dam Length (Ft)", " ft"), g("Max Storage (Acre-Ft)", " acre-ft"), g("Normal Storage (Acre-Ft)", " acre-ft"), g("Drainage Area (Sq Miles)", " sq miles"), g("Surface Area (Acres)", " acres"), g("Max Discharge (Cubic Ft/Second)", " cubic ft per second"), g("Spillway Type")) if z]
        if not l or not x["State"] or not x["Distance to Nearest City (Miles)"] or not fl(x["NID Height (Ft)"]) or not fl(x["Max Storage (Acre-Ft)"]) or len(v) < 7: continue
        yield Cand(x["NID ID"], "Dam in %s, %s, finished %s. Owner: %s.\n%s\nDistance to the nearest town downstream: %s miles" % (x["County"], x["State"], x["Year Completed"] or "in an unknown year", (x["Primary Owner Type"] or "not given").lower(), "\n".join(v).replace("NID Height", "Height"), x["Distance to Nearest City (Miles)"]), l, None, x["NID ID"], "https://nid.sec.usace.army.mil/nid/#/", {"hazard": x["Hazard Potential Classification"]}, date="%s-%s-%s" % (x["Data Last Updated"][6:10], x["Data Last Updated"][:2], x["Data Last Updated"][3:5]) if x["Data Last Updated"] else "")

# ================================================================== families: construction tenders
CPV = {"clear": ("Demolition, site clearance and excavation", "45110 45111 45112 45113"), "landscape": ("Landscaping, parks, sports grounds and playgrounds", "451127 45236"), "asbestos": ("Asbestos removal", "4526266"), "pipes": ("Water mains, sewers and drainage", "45231 45232"), "roads": ("Roads, pavements, car parks and cycle paths", "45233"), "water": ("Flood defences, harbours, canals and river works", "4524"), "bridges": ("Bridges, tunnels and subways", "45221"),
       "roof": ("Roof coverings, gutters and roof repairs", "45261"), "electric": ("Electrical installation, lighting, power supply and cabling", "45310 45311 45314 45315 45316 45317 4523220 4523221 4523222"), "fire": ("Fire alarms, security alarms and fire protection", "45312 45343"), "lifts": ("Lifts and escalators", "45313"), "heating": ("Heating, ventilation, air conditioning, plumbing and gas", "45330 45331 45332 45333 4523214"), "insulation": ("Insulation", "4532"),
       "fences": ("Fencing, railings and safety barriers", "45340 45341 45342"), "joinery": ("Doors, windows, kitchens and other joinery", "4542"), "floors": ("Floor and wall coverings", "4543"), "paint": ("Painting and decorating", "45440 45442"),
       None: ("", "4511124 4511129 4511245 4523329 4523247 45261215")}        # codes that sit in a group they do not describe
# sentences on whom to ask, how to apply and who won: they do not tell the trade, and many name a person
OFFICE = re.compile(r"(?i)\[(?:\.\.\.|contact|name)\]|\b(?:contact|enquir\w+|quer(?:y|ies)|directed to|obtained (?:from|by)|available from|apply to|tele(?:phone)?|e-?mail\w*|regist(?:er|ered|ration)|portal|arrange (?:this|an?)|subject title|cllr|councillor|procurement officer|(?:1st|2nd|3rd) place|opt(?:ed|ing)? (?:in|out)|submitted by|on behalf of|administrator|clerk|envelope|(?:returned|sent|awarded|made directly) (?:to|with)|directly with|agent)\b|\btel\b")
@family("works_tender_trade", "works-tenders", "choice", "publisher_field", "classify", "Which kind of construction work is this public tender for?", {k: v for k, (v, _) in CPV.items() if k},
        "The procurement classification codes (CPV) the buyer gave the notice. Only notices whose construction codes all fall in one of these trades are used. Notices coded as construction in general or by the kind of building (a school, a hospital), and those about fire doors, are left out, since the codes overlap there.", ["uk-contracts-finder-works"], balance=4, decision="Pick out the tenders a contractor should bid for")
def _():
    M = {c: k for k, (_, cs) in CPV.items() for c in cs.split()}; kind = lambda z: next((M[z[:n]] for n in (8, 7, 6, 5, 4) if z[:n] in M), None)
    B = Counter(clean(x["b"]) for x in rows("select organisationName as b from {uk-contracts-finder-works}")); who = lambda b: "not shown" if B[b] < 5 and re.fullmatch(r"[A-Za-z'-]+ (?:[A-Za-z]\.? )?[A-Za-z'-]+", b) else b        # a few buyers are single persons
    bad = private([x["d"] for x in rows("select concat_ws(' ', title, description) as d from {uk-contracts-finder-works}")])
    for x in rows("select * replace (strftime(publishedDate::timestamptz at time zone 'UTC', '%Y-%m-%d') as publishedDate) from {uk-contracts-finder-works} order by id"):
        c = [z for z in str(x["cpvCodes"]).split() if z.startswith("45") and z != "45000000"]; k = {kind(z) for z in c}
        if len(k) != 1 or None in k or re.search(r"(?i)fire (?:rated |resisting )?door", "%s %s" % (x["title"], x["description"])): continue
        d = clean(re.sub(r"\S+@\S+|https?://\S+|www\.\S+|\b0\d{2,4}[ -]?\d{3,4}[ -]?\d{3,4}\b|\b45\d{6}(?:-\d)?\b", "[...]", x["description"] or ""), 1200); d = re.sub(r"(?i)\b(?:contact(?: name| person| officer)?|attention of|c/o|speak (?:to|with)|e-?mail(?:ed)?(?: to)?|call|manager|officer|surveyor|buyer|lead)(?:[: ]+| is | - )(?-i:(?:[A-Z][a-z]+ ){1,2}[A-Z][a-z]+)", "[contact]", d)
        d = re.split(r"(?i)(?:how to express interest|to access (?:this|the) |please note the closing|suppliers interested in this|important information|not registered|please download all the documents|opting in and out|(?:kind(?:est)?|best|warm|many)? ?regards\b|yours (?:sincerely|faithfully)|many thanks|dear sir)", re.sub(r"(?i)^dear [^\n,]{3,40},?\s*", "", d))[0].strip()      # how to use the portal
        d = " ".join(z for z in re.split(r"(?<=[.!?;:])\s+|\n+", d) if not OFFICE.search(z)).strip()
        if len(d) < 60 or bad(d, x["title"] or ""): continue
        yield Cand(x["organisationName"] or str(x["id"]), "Buyer: %s\nTitle: %s\nDescription: %s" % (who(clean(x["organisationName"])), place(clean(x["title"], 250)), place(d)), k.pop(), None, x["id"], "https://www.contractsfinder.service.gov.uk/notice/%s" % x["id"], {"cpv": c[:8]}, date=str(x["publishedDate"] or "")[:10], doc=str(x["id"]))

# ================================================================== families: building specifications
def _specs():
    """Each specification section as plain paragraphs. Notes to the designer are left out; the paired units keep their tags."""
    for x in rows("select * from {ufgs-guide-specifications} order by file"):
        t = re.sub(r"(?s)<NTE>.*?</NTE>|<TAB\b.*?</TAB>|<THD>.*?</THD>", " ", x["xml"]); d = re.findall(r"(\d\d)/(\d\d)", (re.search(r"<DTE>(.*?)</DTE>", t, re.S) or [0, ""])[1])
        yield x["file"], clean(re.sub(r"<[^>]+>", " ", (re.search(r"(?s)<STL>(.*?)</STL>", t) or [0, ""])[1])), ("20%s-%s" % (d[-1][1], d[-1][0]) if d and int(d[-1][0]) < 13 else ""), t
def _plain(x):
    x = re.sub(r"(?s)(</MET>\s*)<ENG>(.*?)</ENG>", r"\1 (\2)", x)      # the inch-pound value stands in brackets after the metric one
    return re.sub(r"\s+([.,;:)])", r"\1", re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x)))).strip()
UFGS = "https://www.wbdg.org/dod/ufgs"

DIV = {"02": "Existing conditions: demolition, asbestos, lead, contaminated ground and tank removal", "03": "Concrete", "04": "Masonry", "05": "Metals", "06": "Wood, plastics and composites", "07": "Thermal and moisture protection: roofing, insulation, sealants, firestopping", "08": "Openings: doors, windows, hardware and glazing", "09": "Finishes: plaster, tile, ceilings, flooring, painting and coatings", "10": "Specialties: signs, partitions, lockers, extinguisher cabinets", "11": "Equipment installed in the building: kitchen, laboratory, loading dock, medical", "12": "Furnishings: furniture, casework and window treatment", "14": "Conveying equipment: elevators, hoists and cranes", "21": "Fire suppression", "22": "Plumbing", "23": "Heating, ventilating and air conditioning", "25": "Integrated automation: building control systems", "26": "Electrical power and lighting in and at buildings", "27": "Communications", "28": "Electronic safety and security: fire alarm, intrusion detection, video", "31": "Earthwork: excavation, piles, shoring and soil treatment", "32": "Exterior improvements: paving, fences, irrigation and planting", "33": "Utilities outside the building: water, sewer, gas, fuel and power lines", "34": "Transportation: rail track and airfield systems", "35": "Waterway and marine construction", "46": "Water and wastewater equipment", "48": "Electrical power generation"}
@family("spec_division", "building-specs", "choice", "publisher_field", "classify", "In which division of the project specifications does this text belong?", DIV,
        "The division number of the section of the Unified Facilities Guide Specifications the text was taken from. The section's number and title are left out, and references to other sections are masked.", ["ufgs-guide-specifications"], decision="File a clause, a submittal or a question under the right part of the specifications")
def _():
    for f, title, d, t in _specs():
        if f[:2] not in DIV: continue
        ps = [p for p in (_plain(x) for x in re.findall(r"(?s)<TXT>(.*?)</TXT>", re.sub(r"(?s)<SPT><TTL>(?:REFERENCES|SUBMITTALS|RELATED REQUIREMENTS|UNIT PRICES)</TTL>.*?(?=<SPT>)", "", t))) if len(p) > 90 and not named(p) and not p.startswith("The publications listed")]
        i = 0
        while i < len(ps):
            b = [ps[i]]; i += 1
            while i < len(ps) and sum(map(len, b)) < 600: b.append(ps[i]); i += 1
            s = "\n".join(b)
            if len(s) < 350: continue
            s = re.sub(r"(?i)\b(?:UFGS[- ]|sections? )?\d\d \d\d \d\d(?:\.\d\d)?(?: \d\d)?(?: [A-Z][A-Z,/\-&() ]{3,})?", "[another section]", s); s = re.sub(r"(?i)\bdivision \d+\b", "[a division]", s); s = re.sub(r"(\[another section\])(?:[\s,]*\[another section\])+", r"\1", s)
            if title.lower() in s.lower(): s = re.sub(re.escape(title), "[title of this section]", s, flags=re.I)
            s = re.sub(r"[\w.%+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}\b", "[email]", s)
            yield Cand(f, clean(s, 1500), f[:2], None, f, UFGS, {"section": "UFGS " + f, "title": title}, date=d)

LEN, PRES, MASS, FLOW, VOL, POW, AREA, CUB, DENS, FORCE, SPEED = range(11)
UNIT = {"mm": (LEN, .001), "millimeter": (LEN, .001), "millimeters": (LEN, .001), "m": (LEN, 1), "km": (LEN, 1000), "cm": (LEN, .01), "meters": (LEN, 1), "meter": (LEN, 1), "microns": (LEN, 1e-6), "inch": (LEN, .0254), "inches": (LEN, .0254), "in.": (LEN, .0254), "feet": (LEN, .3048), "foot": (LEN, .3048), "ft": (LEN, .3048), "mil": (LEN, 2.54e-5), "mils": (LEN, 2.54e-5), "yards": (LEN, .9144), "miles": (LEN, 1609.34),
        "Pa": (PRES, .001), "kPa": (PRES, 1), "MPa": (PRES, 1000), "psi": (PRES, 6.894757), "psig": (PRES, 6.894757), "psf": (PRES, .04788), "kg": (MASS, 1), "g": (MASS, .001), "lb": (MASS, .453592), "lbs": (MASS, .453592), "pounds": (MASS, .453592), "pound": (MASS, .453592), "ounces": (MASS, .0283495), "ounce": (MASS, .0283495),
        "L/s": (FLOW, 1), "gpm": (FLOW, .0630902), "cfm": (FLOW, .471947), "L": (VOL, 1), "liters": (VOL, 1), "liter": (VOL, 1), "gallons": (VOL, 3.78541), "gallon": (VOL, 3.78541), "kW": (POW, 1), "hp": (POW, .7457), "horsepower": (POW, .7457), "square meters": (AREA, 1), "square feet": (AREA, .092903), "square mm": (AREA, 1e-6), "square inches": (AREA, 6.4516e-4),
        "cubic meters": (CUB, 1), "cubic yards": (CUB, .764555), "cubic feet": (CUB, .0283168), "kg/cubic meter": (DENS, 1), "pcf": (DENS, 16.0185), "pounds per cubic foot": (DENS, 16.0185), "N": (FORCE, 1), "kN": (FORCE, 1000), "m/s": (SPEED, 1), "fpm": (SPEED, .00508), "mph": (SPEED, .44704), "km/h": (SPEED, .277778)}
QTY = re.compile(r"(\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d*\.\d+|\d+[ -]\d+/\d+|\d+/\d+|\d+)[ -]?([A-Za-z./ ]+)")
def qty(s):
    """'2 1/2-inch' -> (2.5, unit, printed number) or None when the text is more than one number and one known unit."""
    m = QTY.fullmatch(re.sub(r"\s+", " ", html.unescape(s)).strip())
    if not m or m.group(2) not in UNIT: return
    v = 0
    for p in re.sub(r"(?<=\d)-(?=\d)", " ", m.group(1).replace(",", "")).split():
        a, _, b = p.partition("/")
        if b and not float(b): return
        v += float(a) / float(b) if b else float(a)
    return (v, m.group(2), m.group(1)) if v else None
def dual():
    """Paragraphs in which every metric value has its inch-pound value beside it: (section, title, date, text with {k} marks, pairs)."""
    for f, title, d, t in _specs():
        for p in re.findall(r"(?s)<(?:TXT|OLI)>(.*?)</(?:TXT|OLI)>", t):
            P = []; bad = False
            def sub(m):
                nonlocal bad
                a, b = qty(m.group(1)), qty(m.group(2))
                if not a or not b or UNIT[a[1]][0] != UNIT[b[1]][0]: bad = True; return ""
                P.append((a, b, a[0] * UNIT[a[1]][1] / (b[0] * UNIT[b[1]][1]))); return " \x01%d\x01 " % (len(P) - 1)
            q = re.sub(r"(?s)<MET>(.*?)</MET>\s*<ENG>(.*?)</ENG>", sub, p)
            if bad or not P or len(P) > 6 or "<MET>" in q or "<ENG>" in q: continue
            q = _plain(q.replace("\r", " ").replace("\n", " "))
            if 60 < len(q) < 1000: yield f, title, d, q, P
def other_reading(a, b, k):
    """True when the pair fits in another reading: boiler horsepower (9.81 kW), or a mixed number printed without its space, as 13/4 for 1 3/4."""
    m = re.fullmatch(r"(\d+)(\d)/(\d+)", b[2]); return b[1] in ("hp", "horsepower") and abs(k * .7457 / 9.8095 - 1) < .06 or bool(m) and abs(k * b[0] / (int(m[1]) + int(m[2]) / int(m[3])) - 1) < .1
def pair(a, b): return "%s %s (%s %s)" % (a[2], a[1], b[2], b[1])
def fill(q, P): return re.sub(r"\x01(\d+)\x01", lambda m: pair(*P[int(m.group(1))][:2]), q)
AGREE = "Does each metric value agree with the inch-pound value in brackets beside it, to within 25%?"
DUAL = {"yes": "Every pair describes the same quantity, allowing for rounding.", "no": "In one pair the two values differ by more than 25%."}
@family("spec_dual_units_check", "building-specs", "noul", "injected_error", "compute", AGREE, DUAL,
        "Paragraphs of the Unified Facilities Guide Specifications whose published pairs all agree within 6%. In half of them code replaced one of the two values of one pair by another value printed with that unit elsewhere in the specifications.", ["ufgs-guide-specifications"], decision="Check a specification before it is issued: a wrong conversion ends up in the building")
def _():
    D = [x for x in dual() if all(abs(k - 1) <= .06 for _, _, k in x[4])]; pool = defaultdict(set)
    for *_, P in D:
        for a, b, _ in P: pool[a[1]].add(a); pool[b[1]].add(b)
    pool = {u: sorted(v) for u, v in pool.items()}
    for f, title, d, q, P in D:
        r = rng("dual", f, q); e = {"section": "UFGS " + f, "title": title}; P = list(P)
        if r.random() < .5:
            i = r.randrange(len(P)); a, b, _ = P[i]; side = r.random() < .5; old = a if side else b
            near = [x for x in pool[old[1]] if 1.35 < max(x[0] / old[0], old[0] / x[0]) < 12]
            if not near: continue
            new = r.choice(near); P[i] = (new, b, 0) if side else (a, new, 0); e.update(published=pair(a, b), shown=pair(*P[i][:2]))
        yield Cand(f, fill(q, P), "no" if "shown" in e else "yes", None, f, UFGS, e, date=d)

@family("real_spec_unit_mismatch", "building-specs", "noul", "arithmetic", "compute", AGREE, DUAL,
        "Paragraphs exactly as published in the Unified Facilities Guide Specifications. Code found the pairs that differ by more than 35%; each such paragraph is set beside one whose pairs all agree within 6%.", ["ufgs-guide-specifications"], decision="Find conversion errors in a published specification", real=True)
def _():
    D = list(dual()); seen = set(); bad = []; good = defaultdict(list)
    for x in D:
        if any(other_reading(*p) for p in x[4] if abs(p[2] - 1) > .06): continue
        w = [p for p in x[4] if max(p[2], 1 / p[2]) > 1.35]; k = tuple((a[2], a[1], b[2], b[1]) for a, b, _ in w)
        if w and k not in seen: seen.add(k); bad.append((x, w))
        elif not w and all(abs(k - 1) <= .06 for _, _, k in x[4]): good[len(x[4])].append(x)
    used = set()
    for (f, title, d, q, P), w in bad:
        yield Cand(f, fill(q, P), "no", None, f, UFGS, {"section": "UFGS " + f, "title": title, "pairs_that_differ": [pair(a, b) for a, b, _ in w]}, date=d)
        r = rng("rdu", f, q); c = [y for y in good[len(P)] if y[3] not in used]
        if c: y = r.choice(c); used.add(y[3]); yield Cand(y[0], fill(y[3], y[4]), "yes", None, y[0], UFGS, {"section": "UFGS " + y[0], "title": y[1]}, date=y[2])

@family("spec_cited_standard_listed", "building-specs", "noul", "injected_error", "verify", "Is every standard cited in this text in the reference list of its section? The designation has to be the same.", {"yes": "Yes, each one is listed.", "no": "No, one of them is not in the list."},
        "Paragraphs of the Unified Facilities Guide Specifications and the whole reference list of their section; the publisher marks each citation, and as published each cited standard is listed. In half of the items code took one cited standard out of the list or put a similar designation in its place. In the other half it did the same to a standard the text does not cite.", ["ufgs-guide-specifications"], decision="Check the references of a specification before it is issued")
def _():
    A = []; pool = defaultdict(set); rank = {}; ids = lambda x: [_plain(i) for i in re.findall(r"(?s)<RID>(.*?)</RID>", x)]; N = {}
    def norm(z):
        if z not in N: N[z] = re.sub(r"[^A-Z0-9.]", "", z.upper())
        return N[z]
    for f, title, d, t in _specs():
        L = sorted({i for b in re.findall(r"(?s)<REF>(.*?)</REF>", t) for i in ids(b)}); A.append((f, title, d, t, L))
        for i in L: pool[i.split()[0]].add(i)
    org = re.compile(r"\b(?:%s)[ -]+[A-Z]{0,4}[ -]?\d" % "|".join(re.escape(o) for o in sorted(pool) if re.fullmatch(r"[A-Z/&-]{2,}", o)))
    def num1(z): m = re.search(r"\d+", z.split(" ", 1)[-1]); return int(m[0]) if m else 0
    def near(i, L):
        """The most similar designations of the same publisher that are not in the list and do not cover, or fall under, one that is."""
        if i not in rank: rank[i] = sorted(pool[i.split()[0]] - {i}, key=lambda z: (-len(os.path.commonprefix([z, i])), abs(num1(z) - num1(i)), z))[:60]
        return [z for z in rank[i] if z not in L and not any(norm(z).startswith(norm(q)) or norm(q).startswith(norm(z)) for q in L + [i])][:5]
    for f, title, d, t, L in A:
        if not 8 <= len(L) <= 45 or any(re.search(r"\b\d{3}-\d{2}-\d{4}\b", i) for i in L): continue        # one tank standard has a number in the form of a social security number
        for p in re.findall(r"(?s)<(?:TXT|OLI|ITM)>(.*?)</(?:TXT|OLI|ITM)>", re.sub(r"(?s)<REF>.*?</REF>", " ", t)):
            c = sorted(set(ids(p))); q = _plain(re.sub(r"(?s)<MET>(.*?)</MET>\s*<ENG>(.*?)</ENG>", r"\1 (\2)", p))
            if not c or not set(c) <= set(L) or len(L) - len(c) < 3 or not 60 < len(q) < 1500 or org.search(_plain(re.sub(r"(?s)<RID>.*?</RID>", " ; ", p))): continue
            r = rng("cited", f, q)
            if len(c) == 1 and r.random() > .35: continue
            bad = r.random() < .5; o = r.choice(c if bad else [i for i in L if i not in c]); M = [i for i in L if i != o]; e = {"section": "UFGS " + f, "title": title}
            if bad and any(norm(z).startswith(norm(o)) or norm(o).startswith(norm(z)) for z in M): continue       # another edition or the whole code would still cover it
            n = near(o, L) if r.random() < .7 else []
            if n: n = r.choice(n); M = sorted(M + [n])
            e.update(taken_out=o, put_in=n or None); yield Cand(f, "Reference list: %s\nText: %s" % ("; ".join(M), q), "no" if bad else "yes", None, f, UFGS, e, date=d)

@family("standard_for_title", "building-specs", "choice", "publisher_field", "match", "Which standard has this title?", {},
        "The designation printed beside the title in the reference list of the Unified Facilities Guide Specifications. Wrong options are standards of the same organisation with the most similar titles.", ["ufgs-guide-specifications"], decision="Cite the right standard in a specification, or check that a cited one fits")
def _():
    R = {}; by = defaultdict(dict)
    for f, title, d, t in _specs():
        for o, b in re.findall(r"(?s)<REF><ORG>(.*?)</ORG>(.*?)</REF>", t):
            for i, n in re.findall(r"(?s)<RID>(.*?)</RID>\s*<RTL>(.*?)</RTL>", b):
                i, n = _plain(i), re.sub(r"^\([^)]*\)\s*", "", _plain(n)); o = _plain(o)
                if 25 < len(n) < 300 and i not in R and re.search("[A-Z]", i): R[i] = (n, o, f, d); by[o][i] = n
    ti = Counter(n.lower() for n, *_ in R.values()); W = lambda s: set(re.findall(r"[a-z]{4,}", s.lower())) - {"standard", "specification", "test", "method", "methods", "practice"}
    ws = {i: W(v[0]) for i, v in R.items()}; stem = lambda s: re.sub(r"[-/ ]?(?:\d{4}|M|a\d)$", "", s); st = {i: stem(i) for i in R}; low = {i: v[0].lower() for i, v in R.items()}
    for i, (n, o, f, d) in sorted(R.items()):
        if ti[n.lower()] > 1 or re.sub(r"\W", "", i.split()[-1]).lower() in re.sub(r"\W", "", n).lower(): continue
        w = ws[i]; near = sorted((j for j in by[o] if st[j] != st[i] and low[j] != low[i]), key=lambda j: (-len(w & ws[j]) / (len(w | ws[j]) or 1), j))[:5]
        if len(near) < 5: continue
        r = rng("std", i); op, l = lettered(r, i, near); yield Cand(i, "Publisher: %s\nTitle: %s" % (o, n), l, op, i, UFGS, {"designation": i, "first_seen_in": "UFGS " + f}, date=d)
