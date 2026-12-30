"""Energy, utilities, mining and environment. Rules, records and outcomes only: nothing here describes a weak point of a named plant or grid.

Read docs/research/energy-environment.md for the sources, what was left out and what a reader of the items disagreed with."""
import csv, datetime, io, json, re, struct, zipfile, zlib
from collections import Counter
from ..core import *
from ..families.util import rows, YN
from ..private import AFTER, lists, named
from ..sources import sector, source

sector("energy-environment", "Energy, utilities, mining & environment", ["21", "22", "562"], "Discharge limits, drinking water, air quality, power plants and tariffs, mine penalties, spills, floods and project approvals.", {
    "water-discharge": "Discharges & drinking water",
    "air-climate": "Air quality & greenhouse gases",
    "power-supply": "Power plants, tariffs & outages",
    "mine-penalties": "Mine violations & penalties",
    "spills-violations": "Spills, complaints & violations",
    "land-flood": "Floods & project approval",
})
S = "energy-environment"
EPA = ("U.S. Environmental Protection Agency", "Public domain, U.S. Government work", "https://edg.epa.gov/EPA_Data_License.html")

# ---- sources ---------------------------------------------------------------------------------------------------------------------------
ECHO = "https://echo.epa.gov/files/echodownloads/"
def member(p, name):
    """Rows of one CSV file inside a zip file, without unpacking it."""
    with zipfile.ZipFile(p) as z, z.open(name) as f: yield from csv.DictReader(io.TextIOWrapper(f, "utf-8", "replace", newline=""))

@source("epa-sdwis", S, *EPA, "https://echo.epa.gov/tools/data-downloads/sdwa-download-summary", "Safe Drinking Water Information System: violations of a maximum contaminant level, with the water system's type, size and source. Names, addresses and contact persons are not kept.")
def _(get):
    get.pause = 10; p = get.file(ECHO + "SDWA_latest_downloads.zip", "SDWA_latest_downloads.zip", max_mb=700); seen = set()
    names = {r["VALUE_CODE"]: r["VALUE_DESCRIPTION"] for r in member(p, "SDWA_REF_CODE_VALUES.csv") if r["VALUE_TYPE"] == "CONTAMINANT_CODE"}
    pws = {r["PWSID"]: r for r in member(p, "SDWA_PUB_WATER_SYSTEMS.csv")}
    for r in member(p, "SDWA_VIOLATIONS_ENFORCEMENT.csv"):
        k = (r["PWSID"], r["VIOLATION_ID"])
        if r["VIOLATION_CATEGORY_CODE"] != "MCL" or k in seen: continue
        seen.add(k); w = pws.get(r["PWSID"], {})
        yield {"pwsid": r["PWSID"], "violation_id": r["VIOLATION_ID"], "begin": r["COMPL_PER_BEGIN_DATE"], "end": r["COMPL_PER_END_DATE"], "code": r["VIOLATION_CODE"], "contaminant": names.get(r["CONTAMINANT_CODE"], ""), "contaminant_code": r["CONTAMINANT_CODE"],
               "measure": r["VIOL_MEASURE"], "unit": r["UNIT_OF_MEASURE"], "federal_mcl": r["FEDERAL_MCL"], "state_mcl": r["STATE_MCL"], "status": r["VIOLATION_STATUS"], "first_reported": r["VIOL_FIRST_REPORTED_DATE"], "edition": r["SUBMISSIONYEARQUARTER"],
               "type": w.get("PWS_TYPE_CODE", ""), "population": w.get("POPULATION_SERVED_COUNT", ""), "water": w.get("PRIMARY_SOURCE_CODE", ""), "owner": w.get("OWNER_TYPE_CODE", ""), "state": w.get("STATE_CODE", ""), "activity": w.get("PWS_ACTIVITY_CODE", ""), "deactivated": w.get("PWS_DEACTIVATION_DATE", "") or r["PWS_DEACTIVATION_DATE"]}

def inflate(r):
    """Text of the single file inside a zip file, read from the network as it arrives, so that 9.5 GB never touch the disk."""
    b = r.read(65536); d = zlib.decompressobj(-15); b = b[30 + sum(struct.unpack("<HH", b[26:30])):]
    while b and not d.eof: yield d.decompress(b); b = r.read(1 << 20)
def lines(chunks):
    rest = b""
    for c in chunks:
        x = (rest + c).split(b"\n"); rest = x.pop(); yield from x
    if rest: yield rest

DMR = "EXTERNAL_PERMIT_NMBR PERM_FEATURE_NMBR PARAMETER_CODE PARAMETER_DESC MONITORING_LOCATION_CODE LIMIT_SET_DESIGNATOR LIMIT_VALUE_ID LIMIT_VALUE_TYPE_CODE LIMIT_VALUE_NMBR LIMIT_UNIT_DESC LIMIT_VALUE_STANDARD_UNITS STANDARD_UNIT_DESC STATISTICAL_BASE_CODE STATISTICAL_BASE_TYPE_CODE LIMIT_VALUE_QUALIFIER_CODE OPTIONAL_MONITORING_FLAG LIMIT_TYPE_CODE STAY_TYPE_CODE MONITORING_PERIOD_END_DATE DMR_VALUE_NMBR DMR_UNIT_DESC DMR_VALUE_STANDARD_UNITS DMR_VALUE_QUALIFIER_CODE VALUE_RECEIVED_DATE NODI_CODE EXCEEDENCE_PCT VIOLATION_CODE".split()
@source("epa-discharge-monitoring", S, *EPA, "https://echo.epa.gov/tools/data-downloads/icis-npdes-dmr-and-limit-data-set", "Discharge monitoring reports of fiscal year 2026, rows with a numeric limit: every row for one permit in nine, and the reported monthly averages for three more in nine, chosen by a hash of the permit number. Permit holders are not named in the file.")
def _(get):
    get.pause = 10; base = {r["STATISTICAL_BASE_CODE"]: r for r in csv.DictReader(io.StringIO(get.text(ECHO + "ref_tables/REF_STATISTICAL_BASE.csv")))}
    it = lines(inflate(get.open(ECHO + "npdes_dmrs_fy2026.zip", timeout=300))); head = next(csv.reader([next(it).decode("utf-8", "replace").strip()])); ix = [head.index(c) for c in DMR]; pi, li, bi, vi = [head.index(c) for c in ("EXTERNAL_PERMIT_NMBR", "LIMIT_VALUE_NMBR", "STATISTICAL_BASE_CODE", "DMR_VALUE_NMBR")]; keep = {}
    for ln in it:
        p = ln.split(b",", 2)[pi].strip(b'"')
        if p not in keep: keep[p] = h("dmr", p.decode("latin-1")) % 9
        if keep[p] > 3: continue
        r = next(csv.reader([ln.decode("utf-8", "replace").strip()]))
        if len(r) != len(head) or not r[li]: continue
        w = base.get(r[bi], {}); monthly = w.get("STATISTICAL_BASE_MONTHLY_AVG") == "A"
        if keep[p] and not (monthly and r[vi]): continue
        yield {**{c.lower(): r[i] for c, i in zip(DMR, ix)}, "base_name": w.get("STATISTICAL_BASE_LONG_DESC", ""), "monthly": monthly, "whole": keep[p] == 0}

def soda(get, dom, id, select, where, order, page=50000):
    """Every row of an open data portal's table, in pages."""
    import urllib.parse; get.pause = 1; n = 0
    while True:
        q = {"$select": select, "$order": order, "$limit": page, "$offset": n}; q.update({"$where": where} if where else {})
        R = get.json("https://%s/resource/%s.json?%s" % (dom, id, urllib.parse.urlencode(q)), timeout=180); yield from R; n += len(R)
        if len(R) < page: return
TCEQ = ("Texas Commission on Environmental Quality", "Public domain, unless otherwise noted", "https://www.tceq.texas.gov/help/policies/linking_policy.html")
@source("tx-environment-violations", S, *TCEQ, "https://data.texas.gov/d/gyd4-wuys", "Violations cited in notices of violation. The field that tells how each was resolved is not kept: it holds people's names.")
def _(get):
    for r in soda(get, "data.texas.gov", "gyd4-wuys", "viol_tracking_nbr,notice_of_violation_id,allegation_txt,class_cd,cat_cd,curr_viol_status,viol_status_dt,invstn_typ,investigation_approved_date,repeat_ind,tceq_region", "", ":id"):
        yield {k: r.get(k, "") for k in ("viol_tracking_nbr", "notice_of_violation_id", "allegation_txt", "class_cd", "cat_cd", "curr_viol_status", "viol_status_dt", "invstn_typ", "investigation_approved_date", "repeat_ind", "tceq_region")}
@source("tx-environment-complaints", S, *TCEQ, "https://data.texas.gov/d/tdzs-qqjn", "Complaints from the public. Comments and actions, which name staff and complainants, are not kept.")
def _(get):
    F = "incid_track_num,incid_rcvd_dt,pgm_name,lvl_num,desc_txt,incid_desc,notice_type,invest_status,invest_status_dt,naics_cd"
    for r in soda(get, "data.texas.gov", "tdzs-qqjn", F, "", ":id"): yield {k: r.get(k, "") for k in F.split(",")}

@source("ny-spill-incidents", S, "New York State Department of Environmental Conservation", "OPEN NY terms of use: free to use, copy and share for any lawful purpose", "https://data.ny.gov/dataset/OPEN-NY-Terms-Of-Use/77gx-ii52", "https://data.ny.gov/d/u44d-k5fk", "Spills since 2008. Facility names, streets and places are not kept.")
def _(get):
    F = "spill_number,county,spill_date,received_date,contributing_factor,source,close_date,material_name,material_family,quantity,units,recovered"
    for r in soda(get, "data.ny.gov", "u44d-k5fk", F, "received_date >= '2008-01-01T00:00:00'", ":id"): yield {k: r.get(k, "") for k in F.split(",")}

PUDL = ("U.S. Energy Information Administration, processed by Catalyst Cooperative (PUDL)", "CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/")
def pudl(get, name): u = "https://s3.us-west-2.amazonaws.com/pudl.catalyst.coop/stable/%s.parquet" % name; get.urls.append(u); return u
@source("eia-generators", S, *PUDL, "https://catalystcoop-pudl.readthedocs.io/", "EIA forms 860 and 923: one row per generator and report year. Plant and owner names are not kept.")
def _(get):
    return """select plant_id_eia, generator_id, year(report_date) y, state, technology_description, energy_source_code_1, fuel_type_code_pudl, prime_mover_code, capacity_mw, summer_capacity_mw, minimum_load_mw, time_cold_shutdown_full_load_code, capacity_factor, unit_heat_rate_mmbtu_per_mwh,
      operational_status_code, operational_status, generator_operating_date, planned_generator_retirement_date, generator_retirement_date, current_planned_generator_operating_date, original_planned_generator_operating_date, data_maturity
      from '%s' where report_date >= '2009-01-01'""" % pudl(get, "out_eia__yearly_generators")
@source("uk-renewable-planning", S, "UK Department for Energy Security and Net Zero", "Open Government Licence v3.0", "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/", "https://www.gov.uk/government/publications/renewable-energy-planning-database-monthly-extract", "Renewable projects of 150 kW and more in the planning system. Operators, addresses and coordinates are not kept.")
def _(get):
    drop = re.compile(r"(?i)operator|applicant|address|post ?code|coordinate|site name")
    with open(get.file("https://assets.publishing.service.gov.uk/media/6af42ff0a4004bdbe54e54a5/REPD_Publication_Q3_2026.csv"), encoding="cp1252", newline="") as f:
        for r in csv.DictReader(f): yield {re.sub(r"\W+", "_", k.strip().lower()).strip("_"): v.strip() for k, v in r.items() if k and k.strip() and not drop.search(k)}

@source("uk-flood-warnings", S, "Environment Agency (England)", "Open Government Licence v3.0", "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/", "https://environment.data.gov.uk/dataset/d4fb2591-f4dd-4e7f-9aaf-49af94437b36", "Every flood alert, flood warning and severe flood warning since 2006.")
def _(get):
    import xml.etree.ElementTree as E
    p = get.file("https://environment.data.gov.uk/api/file/download?fileDataSetId=766cb094-b392-4bd6-a02e-f60e143f3213&fileName=Historic_Flood_Warnings.zip", "floods.zip"); z = zipfile.ZipFile(p); o = next(n for n in z.namelist() if n.endswith(".ods"))
    T, TX = "{urn:oasis:names:tc:opendocument:xmlns:table:1.0}", "{urn:oasis:names:tc:opendocument:xmlns:text:1.0}"; O = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"; head = None
    for _, e in E.iterparse(zipfile.ZipFile(io.BytesIO(z.read(o))).open("content.xml")):
        if e.tag != T + "table-row": continue
        v = []
        for c in e:
            if c.tag != T + "table-cell": continue
            v += [c.get(O + "date-value") or "".join("".join(p.itertext()) for p in c.iter(TX + "p"))] * min(int(c.get(T + "number-columns-repeated", 1)), 20)
        e.clear(); v = v[:5]
        if head is None:
            if "CODE" in v: head = v
        elif len(v) == 5 and v[2]: yield dict(zip(("date", "area", "code", "name", "type"), v))

MS = "https://arlweb.msha.gov/OpenGovernmentData/DataSets/"
def msha(get, name):
    p = get.file(MS + name + ".zip", timeout=30); z = zipfile.ZipFile(p)
    with z.open(z.namelist()[0]) as f: yield from csv.DictReader(io.TextIOWrapper(f, "latin-1", newline=""), delimiter="|")
iso = lambda d: "%s-%s-%s" % (d[6:10], d[:2], d[3:5]) if d and len(d) >= 10 else ""
DOL = ("U.S. Mine Safety and Health Administration", "Public domain, U.S. Government work", "https://www.law.cornell.edu/uscode/text/17/105", "https://arlweb.msha.gov/OpenGovernmentData/OGIMSHA.asp")
@source("msha-assessed-penalties", S, *DOL, "Regular assessments billed since 15 January 2025, when the present penalty table came into force. Mines, operators and persons are not named.")
def _(get):
    K = "VIOLATION_NO MINE_ID VIOLATOR_TYPE_CD COAL_METAL_IND PRIMARY_ACTION_CD GOOD_FAITH_IND ISSUE_DT BILL_PRINT_DT PROPOSED_PENALTY_AMT PENALTY_POINTS GRAVITY_PERSONS_POINTS GRAVITY_INJURY_POINTS GRAVITY_LIKELIHOOD_POINTS NEGLIGENCE_POINTS CONTRACTOR_SIZE_POINTS VIOLATION_PER_INSP_DAY_POINTS VIOLATOR_REPEATED_VIOL_POINTS MINE_SIZE_POINTS CONTROLLER_SIZE_POINTS".split()
    for r in msha(get, "AssessedViolations"):
        if r["ASSESS_TYPE_CD"] == "Regular" and r["VIOLATOR_TYPE_CD"] in ("Operator", "Contractor") and iso(r["BILL_PRINT_DT"]) >= "2025-01-15": yield {k.lower(): iso(r[k]) if k.endswith("_DT") else r[k] for k in K}
@source("msha-contested-penalties", S, *DOL, "Violations whose penalty the operator contested, with the decision. The names of judges, mines and operators are not kept.")
def _(get):
    for r in msha(get, "ContestedViolations"):
        if r["DECISION_DT"]: yield {k.lower(): iso(v) if k.endswith("_DT") else v for k, v in r.items() if k and not re.search("JUDGE|MINE_NAME|REP_OFFICE|FIELD_OFFICE", k)}

AQ = "https://aqs.epa.gov/aqsweb/airdata/"
def unzip(get, url):      # a short time-out: the server has an IPv6 address that never answers, and Python tries it first
    p = get.file(url, timeout=12); z = zipfile.ZipFile(p); z.extractall(get.dir); return get.dir + "/" + z.namelist()[0]
@source("epa-daily-air-monitors", S, *EPA, "https://aqs.epa.gov/aqsweb/airdata/download_files.html", "Highest daily reading per county and pollutant, from the daily summaries of every monitor, 2024 to 2026.")
def _(get):
    q = [unzip(get, AQ + "daily_%s_%d.zip" % (c, y)) for y in (2024, 2025, 2026) for c in ("88101", "81102", "44201", "42101", "42401", "42602")]
    return """select "State Code" || "County Code" fips, "State Name" state, "County Name" county, "Date Local" as d, "Parameter Code" p, "Sample Duration" dur, max("Units of Measure") u, arg_max("Arithmetic Mean", "AQI"::int) mean, arg_max("1st Max Value", "AQI"::int) top, max("AQI"::int) aqi, count(distinct "Site Num") sites
      from read_csv([%s], all_varchar=true, union_by_name=true, quote='"') where "AQI" <> '' group by all""" % ",".join("'%s'" % p for p in q)
@source("epa-daily-county-aqi", S, *EPA, "https://aqs.epa.gov/aqsweb/airdata/download_files.html", "The Air Quality Index EPA published per county and day, 2022 to 2026.")
def _(get):
    q = [unzip(get, AQ + "daily_aqi_by_county_%d.zip" % y) for y in range(2022, 2027)]
    return """select "State Code" || "County Code" fips, "State Name" state, "county Name" county, "Date" as d, "AQI"::int aqi, "Category" category, "Defining Parameter" parameter, "Number of Sites Reporting"::int sites from read_csv([%s], all_varchar=true, quote='"')""" % ",".join("'%s'" % p for p in q)

@source("epa-greenhouse-facilities", S, *EPA, "https://www.epa.gov/ghgreporting/data-sets", "Greenhouse Gas Reporting Program: yearly direct emissions of large facilities, 2011 to 2023. Facility names and addresses are not kept.")
def _(get):
    import duckdb; z = zipfile.ZipFile(get.file("https://www.epa.gov/system/files/other-files/2024-10/2023_data_summary_spreadsheets.zip")); n = next(n for n in z.namelist() if n.endswith("ghgp_data_by_year_2023.xlsx")); p = z.extract(n, get.dir)
    c = duckdb.connect(); c.execute("load excel"); c.execute("select * from read_xlsx('%s', sheet='Direct Point Emitters', range='A4:Z12000', header=true, all_varchar=true, stop_at_empty=true)" % p); H = [d[0] for d in c.description]
    for r in c.fetchall():
        r = dict(zip(H, r)); yield {"facility_id": r["Facility Id"], "state": r["State"], "naics": r["Primary NAICS Code"], "sectors": r["Latest Reported Industry Type (sectors)"], **{"y%s" % k[:4]: v or "" for k, v in r.items() if k.endswith("Total reported direct emissions")}}

@source("openei-utility-rates", S, "OpenEI, National Laboratory of the Rockies (U.S. Department of Energy)", "CC0 1.0", "https://openei.org/wiki/Utility_Rate_Database", "https://apps.openei.org/USURDB/", "Electricity tariffs of U.S. utilities. Contributors are not kept.")
def _(get):
    import gzip
    with gzip.open(get.file("https://apps.openei.org/USURDB/download/usurdb.json.gz"), "rt") as f: D = json.load(f)
    for r in D if isinstance(D, list) else D["items"]:
        if not r.get("energyRateStrux"): continue
        yield {"id": str((r.get("_id") or {}).get("$oid", "")) if isinstance(r.get("_id"), dict) else str(r.get("_id", "")), **{k: (json.dumps(r[k]) if isinstance(r.get(k), (list, dict)) else str(r.get(k, ""))) for k in ("eiaId", "rateName", "sector", "effectiveDate", "energyRateStrux", "energyWeekdaySched", "energyWeekendSched", "fixedChargeFirstMeter", "fixedChargeUnits", "minCharge", "minChargeUnits", "demandRateStrux", "flatDemandStrux", "approved")}}

# ---- helpers ---------------------------------------------------------------------------------------------------------------------------
def day(s):
    """2026-03-31T00:00:00.000, 2026-03-31, 03/31/2026 or 31/03/2026 (British files, uk=True) -> date, or None."""
    s = str(s or ""); m = re.match(r"(\d{4})-(\d\d)-(\d\d)", s)
    try: return datetime.date(*map(int, m.groups())) if m else datetime.date(int(s[6:10]), int(s[:2]), int(s[3:5]))
    except ValueError: return None
def ukday(s):
    try: return datetime.date(int(s[6:10]), int(s[3:5]), int(s[:2]))
    except ValueError: return None
def later(d, months):
    y, m = divmod(d.year * 12 + d.month - 1 + months, 12); return datetime.date(y, m + 1, min(d.day, [31, 29 if y % 4 == 0 else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m]))
def flo(x):
    try: return float(x)
    except (TypeError, ValueError): return None
def g4(x): return ("%.4g" % float(x)) if abs(float(x)) < 1e4 else "{:,.0f}".format(float(x))
def say(d): return "%d %s %d" % (d.day, MON[d.month - 1], d.year)
def my(d): return "%s %d" % (MON[d.month - 1], d.year)
STATES = dict(zip("AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY PR GU VI AS MP NN".split(), "Alabama,Alaska,Arizona,Arkansas,California,Colorado,Connecticut,Delaware,District of Columbia,Florida,Georgia,Hawaii,Idaho,Illinois,Indiana,Iowa,Kansas,Kentucky,Louisiana,Maine,Maryland,Massachusetts,Michigan,Minnesota,Mississippi,Missouri,Montana,Nebraska,Nevada,New Hampshire,New Jersey,New Mexico,New York,North Carolina,North Dakota,Ohio,Oklahoma,Oregon,Pennsylvania,Rhode Island,South Carolina,South Dakota,Tennessee,Texas,Utah,Vermont,Virginia,Washington,West Virginia,Wisconsin,Wyoming,Puerto Rico,Guam,U.S. Virgin Islands,American Samoa,Northern Mariana Islands,Navajo Nation".split(",")))

# ---- water: drinking water ----------------------------------------------------------------------------------------------------------------
PWS = {"CWS": "community water system (same residents all year)", "NTNCWS": "system of a school, workplace or similar (same people, not residents)", "TNCWS": "system for passing users, such as a campground or petrol station"}
WAT = {"GW": "ground water", "GWP": "bought ground water", "SW": "surface water", "SWP": "bought surface water", "GU": "ground water under the influence of surface water", "GUP": "bought ground water under the influence of surface water"}
OWN = {"F": "federal government", "L": "local government", "M": "public and private together", "N": "tribal government", "P": "private", "S": "state government"}
SDW = "https://echo.epa.gov/detailed-facility-report?fid=%s&sys=SDWIS"
MCLU = {"MG/L": ("mg", 1), "UG/L": ("mg", 1e-3), "NG/L": ("mg", 1e-6), "PCI/L": ("pci", 1), "mg/L": ("mg", 1), "ug/L": ("mg", 1e-3), "pCi/L": ("pci", 1)}
SHOWU = {"MG/L": "mg/L", "UG/L": "µg/L", "NG/L": "ng/L", "PCI/L": "pCi/L", "mg/L": "mg/L", "ug/L": "µg/L", "pCi/L": "pCi/L"}
def mcl(r):
    """(value / federal limit, value as text, limit as text), when both have a unit of the same kind."""
    m = re.fullmatch(r"([\d.]+) (mg/L|ug/L|pCi/L)", (r["federal_mcl"] or "").strip()); v = flo(r["measure"])
    if not m or v is None or r["unit"] not in MCLU or MCLU[r["unit"]][0] != MCLU[m[2]][0]: return None
    x = str(r["measure"]).strip(); x = "0" + x if x.startswith(".") else x
    return v * MCLU[r["unit"]][1] / (float(m[1]) * MCLU[m[2]][1]), "%s %s" % (x, SHOWU[r["unit"]]), "%s %s" % (m[1], SHOWU[m[2]])
CHEM = {"TTHM": "Total trihalomethanes (TTHM)", "Gross Alpha, Excl. Radon and U": "Gross alpha, excluding radon and uranium"}
def chem(s): return CHEM.get(s) or (s if not s.isupper() or len(s) < 6 else s.capitalize())

@family("water_limit_exceeded_again", "water-discharge", "noul", "later_record", "forecast",
        "Will this water system be recorded for exceeding the limit for the same substance again, in a period that starts within the 12 months after this one ends?", {"yes": "Yes, another exceedance of the same limit follows within 12 months.", "no": "No, none follows within 12 months."},
        "Later violation records of the same system and substance in EPA's drinking water system, edition of the third quarter of 2026.", ["epa-sdwis"], numeric=True, decision="Decide which water systems need a closer look after a first exceedance")
def _():
    by = {}
    for r in rows("select * from {epa-sdwis} where code in ('01','02') and measure<>'' order by pwsid, contaminant, right(\"end\",4), \"end\", violation_id"):
        b, e = day(r["begin"]), day(r["end"])
        if b and e and b <= e: by.setdefault((r["pwsid"], r["contaminant"]), []).append((b, e, r))
    for (p, c), L in by.items():
        L.sort(key=lambda x: (x[1], x[0])); ok = [i for i, (b, e, r) in enumerate(L) if datetime.date(2000, 1, 1) <= e <= datetime.date(2025, 3, 31) and mcl(r) and 1 < mcl(r)[0] < 50 and r["type"] in PWS]
        if not ok: continue
        # a random exceedance, never "the last one": that would tell the answer
        R = rng("again", p, c); i = R.choice(ok); b, e, r = L[i]; end = later(e, 12); off = day(r["deactivated"])
        if off and off <= end: continue
        nxt = [x for x in L if e < x[0] <= end]; prev = [x for x in L[:i] if x[1] < b and x[0] >= later(b, -36) and mcl(x[2])]; q, v, lim = mcl(r)
        st = "Water system: %s, %s, %s, owner: %s, %s\nSubstance: %s\nFederal limit: %s, %s\nExceedance now: %s to %s, reported value %s\nEarlier exceedances of this limit in the 3 years before: %s" % (
            PWS[r["type"]], "%s people served" % num(r["population"]) if flo(r["population"]) else "number of people not stated", WAT.get(r["water"], "source not stated"), OWN.get(r["owner"], "not stated"), STATES.get(r["state"], r["state"]), chem(c), lim, "judged on an average of samples" if r["code"] == "02" else "judged on a single sample", my(b), my(e), v,
            "; ".join("%s to %s, %s" % (my(x[0]), my(x[1]), mcl(x[2])[1]) for x in prev[-12:]) or "none")
        yield Cand(p, st, "yes" if nxt else "no", None, "%s/%s" % (p, r["violation_id"]), SDW % p, {"next_violation": nxt[0][2]["violation_id"], "begins": str(nxt[0][0])} if nxt else {"next_violation": None, "looked_until": str(end)}, "", str((day(nxt[0][2]["first_reported"]) or nxt[0][1]) if nxt else end))

@family("real_water_violation_value", "water-discharge", "noul", "arithmetic", "verify",
        "A state recorded that this water system exceeded the federal limit. Is the recorded value, in the unit it was recorded in, above the limit shown?", {"yes": "Yes, the recorded value is above the limit.", "no": "No, the recorded value is at or below the limit, so the record contradicts itself."},
        "Arithmetic on the record as EPA published it: value times unit against the federal limit. Records with a stricter state limit are left out. Nothing was changed by us.", ["epa-sdwis"], real=True, numeric=True, decision="Send a violation record back to the state before it is published")
def _():
    n = {}
    for r in rows("select * from {epa-sdwis} where code in ('01','02') and measure<>'' and unit<>'' order by pwsid, violation_id"):
        m = mcl(r); e = day(r["end"])
        if not m or not e or flo(r["measure"]) == 0: continue
        q, v, lim = m; s = flo(r["state_mcl"]); f = flo((r["federal_mcl"] or "").split()[0])
        if s and not any(abs(s / (f * k) - 1) < .02 for k in (1, 1e3, 1e-3)): continue      # a state limit of its own
        if q > 40 or .97 < q <= 1.0001 or (r["code"] == "01" and .9 < q <= 1.0001): continue      # a likely unit slip upwards; rounding at the limit
        bad = q < 1; k = (r["pwsid"], bad); n[k] = n.get(k, 0) + 1
        if n[k] > 1 or (not bad and h("rv", r["pwsid"]) % 8): continue
        st = "Substance: %s\nPeriod: %s to %s\nRecorded value: %s\nFederal limit: %s\nRecorded as: %s" % (chem(r["contaminant"]), say(day(r["begin"])), say(e), v, lim, "average of samples above the limit" if r["code"] == "02" else "single sample above the limit")
        yield Cand(r["pwsid"], st, "no" if bad else "yes", None, "%s/%s" % (r["pwsid"], r["violation_id"]), SDW % r["pwsid"], {"value_over_limit": round(q, 4), "state_limit": r["state_mcl"], "violation": r["violation_id"]}, "", str(day(r["first_reported"]) or e))

# ---- power -------------------------------------------------------------------------------------------------------------------------------
GST = {"P": "planned, regulatory approvals not started", "L": "regulatory approvals pending, not under construction", "T": "regulatory approvals received, not under construction", "U": "under construction, at most half complete", "V": "under construction, more than half complete", "TS": "construction complete, not yet in commercial operation"}
EIA = "https://www.eia.gov/electricity/data/eia860/"
GENS = "select * from {eia-generators} where data_maturity<>'incremental_ytd' and technology_description is not null order by plant_id_eia, generator_id, y"
def released(y): return "2026" if y >= 2026 else "%d-09" % (y + 1)      # the final form of a year appears in the next September
@family("planned_generator_outcome", "power-supply", "choice", "later_record", "forecast",
        "A developer reported this planned generator to the U.S. Energy Information Administration. What does the later report named in the record say about it?",
        {"operating": "It is in operation.", "planned": "It is still planned or under construction.", "dropped": "It is cancelled or postponed indefinitely."},
        "The operating status of the same generator in the EIA-860 report of two years later; for 2026 in the monthly report of October 2026, and the record says so.", ["eia-generators"], numeric=True, decision="Judge which planned plants will be there in time")
def _():
    D, best = {}, {}
    for r in rows(GENS):
        k = (r["plant_id_eia"], r["generator_id"]); D[k + (r["y"],)] = r["operational_status_code"]
        if r["operational_status_code"] in GST and r["y"] <= 2024 and r["capacity_mw"] and r["current_planned_generator_operating_date"]:
            j = (r["plant_id_eia"], r["technology_description"], r["y"])
            if j not in best or r["capacity_mw"] > best[j]["capacity_mw"]: best[j] = r
    for (p, t, y), r in best.items():
        s = D.get((p, r["generator_id"], y + 2)); lab = "operating" if s in ("OP", "SB", "OS", "OA") else "planned" if s in GST or s == "OT" else "dropped" if s in ("CN", "IP") else None
        if not lab: continue
        now, first = r["current_planned_generator_operating_date"], r["original_planned_generator_operating_date"]
        if now.year < y: continue
        st = "Report year: %d\nState: %s\nTechnology: %s\nCapacity: %s MW\nStatus: %s\nPlanned start of operation: %s\nStart planned when first reported: %s\nLater report: %s" % (y, STATES.get(r["state"], r["state"]), t, g4(r["capacity_mw"]), GST[r["operational_status_code"]], my(now), my(first) if first else "not stated", "monthly report of October 2026" if y == 2024 else "state at the end of %d" % (y + 2))
        yield Cand("plant:%s" % p, st, lab, None, "%s/%s/%d" % (p, r["generator_id"], y), EIA, {"status_two_years_later": s, "report_year": y + 2}, "", released(y + 2))

@family("planned_retirement_kept", "power-supply", "noul", "later_record", "forecast",
        "The owner reported a date on which this generator is to retire. Was it retired by the end of that calendar year?", {"yes": "Yes, it was retired by then.", "no": "No, it was still not retired at the end of that year."},
        "The retirement date in later EIA-860 reports, up to the final report for 2025.", ["eia-generators"], numeric=True, decision="Decide whether to count on a plant that is planned to close")
def _():
    out, done, last = {}, {}, {}
    for r in rows(GENS):
        k = (r["plant_id_eia"], r["generator_id"])
        if r["operational_status"] == "retired" and r["generator_retirement_date"]: done.setdefault(k, r["generator_retirement_date"])
        if r["data_maturity"] == "final": last[k] = r["y"]
        d = r["planned_generator_retirement_date"]
        if r["operational_status"] == "existing" and d and r["y"] < d.year <= 2025 and r["capacity_mw"]: out.setdefault((r["plant_id_eia"], r["technology_description"], r["y"], d.year), r)
    for (p, t, y, dy), r in out.items():
        k = (p, r["generator_id"]); d = r["planned_generator_retirement_date"]; x = done.get(k)
        if x is None and last[k] < dy: continue      # left the survey without a retirement date
        lab = "yes" if x and x.year <= dy else "no"; o = r["generator_operating_date"]; cf = r["capacity_factor"]
        st = "Report year: %d\nState: %s\nTechnology: %s\nCapacity: %s MW\nIn operation since: %s\nStatus: %s\nCapacity factor in the report year: %s\nPlanned retirement: %s" % (y, STATES.get(r["state"], r["state"]), t, g4(r["capacity_mw"]), o.year if o else "not stated", {"OP": "operating", "SB": "standby", "OS": "out of service, not expected to return within the year", "OA": "out of service, expected to return within the year"}[r["operational_status_code"]], "%.0f%%" % (100 * cf) if cf is not None and 0 <= cf <= 1.1 else "not stated", my(d))
        yield Cand("plant:%s" % p, st, lab, None, "%s/%s/%d" % (p, r["generator_id"], y), EIA, {"retired": str(x) if x else None, "planned": str(d)}, "", released(dy))

def hours(H):
    """[0,1,2,17] -> '0:00-3:00 and 17:00-18:00'."""
    out, a = [], None
    for i in range(25):
        if i in H and a is None: a = i
        if i not in H and a is not None: out.append("%d:00-%d:00" % (a, i)); a = None
    return " and ".join(out)
def tariff(r):
    """The energy prices of one month: [(when, [(up to kWh or None, $ per kWh)])], or None if the tariff has parts we cannot show in full."""
    if r["demandRateStrux"] or r["flatDemandStrux"] or r["minCharge"] or r["fixedChargeUnits"] != "$/month": return None
    X, D, W = json.loads(r["energyRateStrux"]), json.loads(r["energyWeekdaySched"] or "[]"), json.loads(r["energyWeekendSched"] or "[]"); T = []
    for p in X:
        t = [(q.get("max"), round(q.get("rate", 0) + q.get("adj", 0), 5)) for q in p.get("energyRateTiers", []) if q.get("unit") == "kWh"]
        if len(t) != len(p.get("energyRateTiers", [])) or not t or len(t) > 5 or any(not .005 < x[1] < 1.2 for x in t) or any(not x[0] or x[0] < 10 for x in t[:-1]) or t[-1][0]: return None
        T.append(t)
    if len(D) != 12 or len(W) != 12 or any(len(x) != 24 for x in D + W) or max(max(x) for x in D + W) >= len(T): return None
    return T, D, W

@family("electricity_bill_amount", "power-supply", "choice", "arithmetic", "compute",
        "What does this customer owe for the month under the tariff shown, before taxes?", {}, "Computed by code from the tariff in the OpenEI rate database and a month's use drawn at random. The three wrong amounts are common mistakes on the same tariff.",
        ["openei-utility-rates"], numeric=True, decision="Check a customer's electricity bill")
def _():
    seen = set()
    for r in rows("select * from {openei-utility-rates} where sector in ('Residential','Commercial') and approved='True' order by id"):
        t = tariff(r); fx = flo(r["fixedChargeFirstMeter"]); fx = fx and round(fx, 2); y = re.search(r"\d{4}", r["effectiveDate"] or "")
        if not t or not fx or not 0 < fx < 500 or not y or not 1990 < int(y[0]) < 2027: continue
        T, D, W = t; k = (r["eiaId"], json.dumps(T), fx, r["energyWeekdaySched"])
        if k in seen or (len(T) == 1 and len(T[0]) == 1): continue      # one flat price is no decision
        seen.add(k); R = rng("bill", r["id"]); m = R.randrange(12); P = sorted(set(D[m]) | set(W[m]))
        if len(P) > 3 or len(T) > 6: continue
        season, use = {}, {}
        for q in range(12): season.setdefault((tuple(D[q]), tuple(W[q])), []).append(MON[q])
        if len(season) > 4: continue
        top = R.choice([600, 1200, 2500]) if r["sector"] == "Residential" else R.choice([1500, 5000, 12000])
        for p in P: use[p] = round(R.uniform(.15, 1) * top / len(P))
        def cost(pr, u):
            s, a = 0, 0
            for up, c in pr:
                b = min(u, up) if up else u; s += max(0, b - a) * c; a = max(a, b)
                if up and u <= up: break
            return s
        right = fx + sum(cost(T[p], use[p]) for p in P); alt = set()
        for p in range(len(T)): alt.add(fx + sum(cost(T[p], use[q]) for q in P))      # another season's or hour's price for everything
        for i in range(5): alt.add(fx + sum(use[q] * T[q][min(i, len(T[q]) - 1)][1] for q in P))      # one block's price for all use
        alt |= {right - fx, right + fx, fx + sum(cost(T[p], use[q]) for p, q in zip(P, reversed(P)))}
        w = pick4(R, right, {round(a, 2) for a in alt if a > 0}, max(.35, .004 * right))
        if not w: continue
        o, lab = lettered(R, money(right, 2), [money(x, 2) for x in w])
        if len(o) != 4: continue
        name = {p: "Price %d" % (p + 1) for p in range(len(T))}; L = []
        for (d, w), ms in season.items():
            when = "All year" if len(ms) == 12 else ", ".join(ms)
            for p in sorted(set(d) | set(w)):
                dh, wh = hours([i for i in range(24) if d[i] == p]), hours([i for i in range(24) if w[i] == p])
                L.append("- %s: %s applies %s" % (when, name[p], "at all hours" if dh == wh == "0:00-24:00" else "; ".join(x for x in ("weekdays " + dh if dh else "", "weekends " + wh if wh else "") if x)))
        pr = "\n".join("- %s: %s" % (name[p], "; ".join(("first %s kWh" % num(a) if i == 0 and a else "next, up to %s kWh" % num(a) if a else "all further use" if i else "all use") + " at $%s per kWh" % ("%.5f" % c).rstrip("0") for i, (a, c) in enumerate(T[p]))) for p in range(len(T)) if any(p in x or p in z for x, z in season))
        st = "Tariff: %s, %s service\nMonthly customer charge: %s\nEnergy prices (blocks count the use at that price in the month):\n%s\nWhen each price applies:\n%s\n\nMonth billed: %s\nUse: %s" % (clean(r["rateName"], 120), r["sector"].lower(), money(fx, 2), pr, "\n".join(L), MON[m], "; ".join("%s kWh %s" % (num(use[p]), "at the price for " + "; ".join(x for x in ("weekdays " + hours([i for i in range(24) if D[m][i] == p]) if p in D[m] else "", "weekends " + hours([i for i in range(24) if W[m][i] == p]) if p in W[m] else "") if x) if len(P) > 1 else "in total") for p in P))
        yield Cand("utility:%s" % r["eiaId"], st, lab, o, r["id"], "https://apps.openei.org/USURDB/rate/view/" + r["id"], {"amount": round(right, 2), "price_periods": P}, "", y[0])

# ---- water: discharge permits -----------------------------------------------------------------------------------------------------------
LOC = {"1": "effluent", "A": "after disinfection", "P": "stream or see permit notes", "EG": "effluent, gross", "K": "percent removal", "R": "upstream or intake", "E1": "effluent", "W": "see permit notes"}
UNITS = {"SU": "standard units", "MGD": "million gallons a day", "#/100mL": "per 100 mL", "MPN/100mL": "per 100 mL", "CFU/100mL": "per 100 mL", "deg F": "°F", "deg C": "°C"}
def pollutant(s): return re.sub(r"\s*\[(as [^\]]+)\]", r" (\1)", s).strip()
def over(q, v, l): return {"<=": v > l, "<": v >= l, ">=": v < l, ">": v <= l}.get(q)
def permit_url(p): return "https://echo.epa.gov/detailed-facility-report?fid=%s&sys=ICP" % p
def amount(x): x = str(x).strip(); return "0" + x if x.startswith(".") else x
@family("discharge_within_limit", "water-discharge", "choice", "injected_error", "read",
        "Going by this monthly discharge report, did the discharge asked about stay within its permit limit?", {"within": "Yes, the reported value is within the limit.", "over": "No, the reported value breaks the limit.", "not_stated": "The report does not say: it has no line for that substance, statistic and outfall together."},
        "Within or over: the reported value against the permit limit, and EPA's own exceedance code for the same line agrees. Not stated: code took the line asked about out of the report.", ["epa-discharge-monitoring"], numeric=True, cap=30000, decision="Screen discharge reports for exceedances before a person reads them")
def _():
    R0 = {}
    for r in rows("select * from {epa-discharge-monitoring} where whole and limit_type_code='ENF' and optional_monitoring_flag='N' and stay_type_code='' and dmr_value_nmbr<>'' and base_name<>'' and limit_value_qualifier_code in ('<=','<','>=','>') and dmr_value_qualifier_code in ('=','<') order by external_permit_nmbr, monitoring_period_end_date, perm_feature_nmbr, parameter_desc, limit_value_id"):
        R0.setdefault((r["external_permit_nmbr"], r["monitoring_period_end_date"]), []).append(r)
    for (p, m), L in R0.items():
        G = {}
        for r in L:
            v, l = flo(r["dmr_value_standard_units"]), flo(r["limit_value_standard_units"]); r["over"] = over(r["limit_value_qualifier_code"], v, l) if v is not None and l is not None else None; r["unit"] = UNITS.get(r["limit_unit_desc"], r["limit_unit_desc"])
            r["key"] = (r["perm_feature_nmbr"], r["parameter_desc"], r["base_name"], r["monitoring_location_code"], r["limit_value_type_code"][0]); G.setdefault(r["key"], []).append(r)
        L = [r for r in L if len(G[r["key"]]) == 1 and r["over"] is not None and r["dmr_unit_desc"] in (r["limit_unit_desc"], "") and r["unit"] and (r["over"] == (r["violation_code"] == "E90")) and not (r["dmr_value_qualifier_code"] == "<" and (r["over"] or r["limit_value_qualifier_code"][0] == ">"))]
        near = lambda r: [x for x in L if x is not r and x["parameter_desc"] == r["parameter_desc"] and (x["perm_feature_nmbr"], x["base_name"], x["unit"]) != (r["perm_feature_nmbr"], r["base_name"], r["unit"])]
        for j, r in enumerate([x for x in L if near(x)]):
            z = h("dmr-pick", p, m, r["key"]) % 1000
            if not (r["over"] or z < 60): continue
            R = rng("dmr", p, m, r["key"]); lab = "over" if r["over"] else "within"
            if R.random() < .33: lab = "not_stated"
            sib = near(r); X = R.sample(sib, min(3, len(sib))); rest = [x for x in L if x is not r and x not in X]; X += R.sample(rest, min(len(rest), R.randrange(3, 10)))
            if lab != "not_stated": X.append(r)
            loc = len({x["monitoring_location_code"] for x in X + [r]}) > 1; kind = lambda x: x["base_name"].lower() + (" load" if x["limit_value_type_code"][0] == "Q" and x["parameter_code"] != "50050" else "")
            X.sort(key=lambda x: (x["perm_feature_nmbr"], x["parameter_desc"], x["base_name"], x["limit_value_id"])); where = lambda x: "outfall %s%s, %s, %s" % (x["perm_feature_nmbr"], " (%s)" % LOC.get(x["monitoring_location_code"], "point " + x["monitoring_location_code"]) if loc else "", pollutant(x["parameter_desc"]), kind(x))
            if where(r) in [where(x) for x in X if x is not r]: continue
            line = lambda x: "- %s: limit %s %s %s; reported %s%s %s" % (where(x), "at most" if x["limit_value_qualifier_code"] == "<=" else "below" if x["limit_value_qualifier_code"] == "<" else "at least" if x["limit_value_qualifier_code"] == ">=" else "above", amount(x["limit_value_nmbr"]), x["unit"], "less than " if x["dmr_value_qualifier_code"] == "<" else "", amount(x["dmr_value_nmbr"]), x["unit"])
            st = "Discharge monitoring report for the period ending %s\n%s\n\nAsked about: %s" % (say(day(m)), "\n".join(map(line, X)), where(r))
            yield Cand(p, st, lab, None, "%s/%s/%s" % (p, r["limit_value_id"], m), permit_url(p), {"line": line(r), "epa_violation_code": r["violation_code"], "removed": lab == "not_stated"}, "", str(day(r["value_received_date"]) or day(m)))

GROUP2 = re.compile(r"(?i)chlorine, total residual|cyanide|\b(?:copper|zinc|lead|nickel|mercury|cadmium|chromium|selenium|arsenic|silver|manganese|antimony|thallium|beryllium|barium|boron|molybdenum|tin|titanium)\b")
GROUP1 = re.compile(r"(?i)\bBOD\b|oxygen demand|\bCOD\b|organic carbon|\[TOC\]|solids, (?:total )?(?:suspended|dissolved)|nitrogen|phosph|oil (?:&|and) grease|chloride|sulfate|fluoride|magnesium|sodium|potassium|calcium|\b(?:aluminum|cobalt|iron|vanadium)\b")
@family("discharge_reportable_noncompliance", "water-discharge", "noul", "arithmetic", "compute",
        "Under the rule shown, does this six-month series make a Category I violation of the monthly average limit?", {"yes": "Yes, one of the two tests is met.", "no": "No, neither test is met."},
        "Computed by code from the reported monthly averages under Appendix A to 40 CFR 123.45. A reported value above the limit always carries EPA's exceedance code. Series with a single exceedance, the easy ones, are thinned out.", ["epa-discharge-monitoring"], numeric=True, natural={"yes": .28, "no": .72}, decision="Decide which permit holders go on the quarterly noncompliance report")
def _():
    W = {}
    for r in rows("select * from {epa-discharge-monitoring} where monthly and limit_value_qualifier_code in ('<=','<') and dmr_value_standard_units<>'' and dmr_value_qualifier_code in ('=','<') and limit_type_code='ENF' and stay_type_code='' and limit_unit_desc=dmr_unit_desc order by external_permit_nmbr, limit_value_id"):
        d = day(r["monitoring_period_end_date"]); g = 2 if GROUP2.search(r["parameter_desc"]) else 1 if GROUP1.search(r["parameter_desc"]) and "removal" not in r["parameter_desc"] else 0
        if d and g: W.setdefault((r["external_permit_nmbr"], r["perm_feature_nmbr"], r["parameter_desc"], r["monitoring_location_code"], r["base_name"], r["limit_value_type_code"], r["limit_unit_desc"], g), {}).setdefault(d.year * 12 + d.month, []).append(r)
    for k, D in W.items():
        p, out, par, loc, bn, vt, unit, g = k; f = 1.4 if g == 1 else 1.2; done = -99
        ends = [e for e in sorted(D) if all(len(D.get(e - i, [])) == 1 for i in range(6))]
        for e in ends:
            X = [D[e - i][0] for i in range(5, -1, -1)]; v = [flo(x["dmr_value_nmbr"]) for x in X]; l = [flo(x["limit_value_nmbr"]) for x in X]
            if None in v + l or min(l) <= 0: continue
            v = [0 if x["dmr_value_qualifier_code"] == "<" else a for x, a in zip(X, v)]; hi = [a > b for a, b in zip(v, l)]; t = [a >= f * b - 1e-9 for a, b in zip(v, l)]
            if any(abs(a / b - f) < .002 for a, b in zip(v, l)) or any(o != (x["violation_code"] == "E90") for o, x in zip(hi, X)) or not any(hi) or e - done < 3: continue
            done = e; yes = sum(t) >= 2 or sum(hi) >= 4
            if sum(hi) == 1 and h("one", p, X[0]["limit_value_id"], e) % 5 > 1: continue      # a single exceedance is the easy case: keep two in five
            st = "Rule: a monthly average limit is violated in Category I if, within six months, (a) two or more monthly averages reach or pass the limit times the factor of the substance's group, or (b) four or more monthly averages are above the limit. Factor of group I, such as oxygen demand, solids, nutrients, oil and grease, minerals, aluminum, cobalt, iron and vanadium: 1.4. Factor of group II, such as all other metals, cyanide, residual chlorine and organic substances: 1.2.\n\nOutfall %s, %s%s, monthly average, %s\n%s" % (
                out, pollutant(par), " (load)" if vt[0] == "Q" else "", UNITS.get(unit, unit), "\n".join("- %s: limit %s, reported %s%s" % (my(day(x["monitoring_period_end_date"])), amount(x["limit_value_nmbr"]), "less than " if x["dmr_value_qualifier_code"] == "<" else "", amount(x["dmr_value_nmbr"])) for x in X))
            yield Cand(p, st, "yes" if yes else "no", None, "%s/%s/%d" % (p, X[0]["limit_value_id"], e), permit_url(p), {"over_factor": sum(t), "over_limit": sum(hi), "factor": f}, "", str(day(X[-1]["value_received_date"]) or day(X[-1]["monitoring_period_end_date"])))

# ---- air and climate ----------------------------------------------------------------------------------------------------------------------
@family("greenhouse_reporting_first_exit", "air-climate", "choice", "arithmetic", "compute", "Counting only the years shown, after which year's report could this facility first have stopped reporting?", {},
        "Computed by code from the yearly totals in EPA's Greenhouse Gas Reporting Program, under the rule of 40 CFR 98.2(i)(1) and (2) that is shown. The wrong years come from common misreadings of the rule.", ["epa-greenhouse-facilities"], numeric=True, decision="Tell a facility from when it no longer has to file a greenhouse gas report")
def _():
    NOT = "It could not stop after any year shown"
    for r in rows("select * from {epa-greenhouse-facilities} order by facility_id"):
        V = {y: flo(r["y%d" % y]) for y in range(2011, 2024) if flo(r.get("y%d" % y)) is not None}; R = rng("ghg", r["facility_id"]); used = set()
        for a in R.sample(sorted(V), len(V)):
            Y = [y for y in range(a, min(2023, a + R.choice([5, 6, 7, 8, 9, 10, 12])) + 1)]
            while Y and Y[-1] not in V: Y.pop()
            if len(Y) < 6 or len(used) == 3: continue
            run = lambda e, lim, k: e - k + 1 >= Y[0] and all(y in V and V[y] < lim for y in range(e - k + 1, e + 1)); first = lambda *C: next((y for y in Y if any(run(y, *c) for c in C)), None)
            hit = first((25000, 5), (15000, 3)); right = str(hit) if hit else NOT
            if right in used or any(abs(V[y] - c) < 1 for y in Y if y in V for c in (25000, 15000)): continue
            slips = [first((25000, 3)), first((15000, 5)), first((25000, 5)), first((15000, 3)), first((25000, 1)), first((15000, 1)), first((25000, 4), (15000, 2)), first((25000, 6), (15000, 4))]      # one limit or one count mixed up
            slips = list(dict.fromkeys(str(y) for y in slips if y and y != hit)); near = [str(y) for y in Y[2:] if y != hit and str(y) not in slips]; R.shuffle(slips); R.shuffle(near); w = slips[:2 if hit else 3]; w += near[:(2 if hit else 3) - len(w)]
            if len(w) < (2 if hit else 3) or (not hit and (not slips or R.random() > .12)): continue
            used.add(right); o, lab = lettered(R, right, w + ([NOT] if hit else []))
            if len(o) != 4: continue
            st = "Rule: a facility may stop reporting after five consecutive years in which it reported less than 25,000 metric tons of CO2 equivalent a year, or after three consecutive years in which it reported less than 15,000 metric tons a year. A year without a report breaks the run.\n\nIndustry: %s\nState: %s\nReported emissions, metric tons of CO2 equivalent\n%s" % (
                (r["sectors"] or "not stated").replace(",", ", "), STATES.get(r["state"], r["state"]), "\n".join("- %d: %s" % (y, num(V[y]) if y in V else "no report") for y in Y))
            yield Cand("ghg:%s" % r["facility_id"], st, lab, o, "%s/%d-%d" % (r["facility_id"], Y[0], Y[-1]), "https://www.epa.gov/ghgreporting/data-sets", {"first_exit": hit}, "", "2024-10")

# ---- complaints and violations (Texas) -------------------------------------------------------------------------------------------------------
FIRST = "john james robert bob michael mike william bill david dave richard rick joseph joe thomas tom charles chuck christopher chris daniel dan matthew matt anthony tony mark donald don steven steve paul andrew andy joshua josh kenneth ken kevin brian george timothy tim ronald ron edward ed jason jeffrey jeff ryan jacob gary nicholas nick eric jonathan stephen larry justin scott brandon benjamin ben samuel sam gregory greg patrick raymond ray dennis jerry tyler aaron jose adam nathan henry douglas doug zachary peter kyle walter keith roger terry sean carl jesse bryan billy bruce bobby johnny randy wayne ralph louis philip phillip juan carlos luis jesus manuel pedro miguel mary maria patricia jennifer linda elizabeth barbara susan jessica karen sarah lisa nancy sandra ashley kimberly kim donna michelle carol amanda melissa deborah debbie ruth betty helen sharon cynthia cindy kathleen kathy amy angela brenda pamela pam nicole samantha katherine christine debra rachel janet heather diane julie joyce victoria kelly christina joan laura cheryl rebecca stephanie martha teresa gloria janice jean alice judy judith rose beverly denise marilyn amber danielle theresa sara diana doris evelyn".split()
PRIVATE = re.compile(r"(?i)\b(?:mr|mrs|ms|miss|dr|officer|sgt|deputy|sheriff|captain|judge|constable|commissioner)\b\.? (?!complain)[a-z]+|\b(?:named|name is|names? (?:of|are)|called me|owner is|owned by|tenant|contact|spoke (?:to|with)|investigator)\b|\b(?:%s)\b(?:'s)? [a-z]{2,}|\d{3}[-. )]+\d{3}[-. ]\d{4}|\b\d{3}-\d{4}\b|@|https?:|\b\d{2,6} (?:[nsew]\.? |north |south |east |west )?(?:[\w.']+ ){0,3}(?:street|st|road|rd|drive|dr|lane|ln|avenue|ave|boulevard|blvd|court|ct|circle|cir|trail|trl|way|place|pl|parkway|pkwy|highway|hwy|loop|cove|cv|terrace|ter|run|pass|cr|county road|fm|f\.m\.|rr|ranch road|private road|pr|sh|ih|us)\b|\b(?:apt|unit|lot|suite|ste|space)\.? ?#? ?\d+|\bzip code|\b7[5-9]\d{3}\b|\blat(?:itude)?\b|gps" % "|".join(FIRST))
MORE = "thang willaim ann anna anne annie annette leticia adriana alejandro alejandra alicia araceli beatriz bertha blanca carmen claudia consuelo cristina delia dolores dora elena elsa emma esperanza estela francisca graciela hilda imelda irma isabel josefina laurie luz mariana marisol norma ofelia olga patty raquel rocio silvia socorro sofia susana velma yesenia adrian ahmed alan albert alberto alex alexander alfonso alfred alfredo ali allan allen alvin andres angel antonio armando arnold arthur arturo audrey austin barry bart belinda bennie bernard bernie bert blake bobbie bonnie brad bradley brady brent brett bridget brock bryce byron caleb calvin cameron carolyn cary cecil cecilia cesar chad charlie chester chris clarence claude claudio clay clayton cliff clifford clint clinton clyde cody colin connie conrad corey craig curt curtis dale dalton damian damon dana daniela danny daren darrell darren darryl daryl dean delbert derek derrick dewey diego don donnie drew duane duncan dustin dwayne dwight dylan earl earnest eddie eddy edgar edna eduardo edwardo edwin ella ellen elliott elmer elton emilio emma emmett enrique erica erin ernest ernesto ervin esteban esther ethan ethel eugene eva evan felipe felix fernando florence floyd forrest frances francis francisco frank fred frederick gail garrett gene geneva geoffrey george georgia gerald geraldine gerard gerardo gerry gilbert gilberto gina ginger glen glenda glenn gordon grace grady grant guadalupe guillermo gustavo guy gwen hal harold harry harvey hazel hector herbert herman holly homer horace howard hubert hugh ian ida ignacio ira irene irvin isaac isaiah ismael israel ivan jack jackie jacqueline jaime jake jamie jana jane jared jarvis javier jay jeanette jennifer jenny jeremiah jeremy jerome jessie jesus jill jim jimmie jimmy jo joann joanne joaquin jodi joel joey johnnie jon jordan jorge josephine juana juanita judy julia julian julio june kara karl karla katie katrina kay kelvin kendall kent kirk kris krista kristen kristin kurt lance laurence lawrence leigh leland lena leo leon leonard leonardo leroy les leslie lester lewis lillian lindsey lloyd logan lois lonnie loren lorenzo loretta lori lorraine louise lowell lucille lucy luke lyle lynn mack malcolm marcia marco marcos marcus margaret margarita margie marie mario marion marjorie marlene marshall martin marty marvin max melinda melody melvin merle micah miguel mildred milton misty mitchell mohammad mohammed moises molly monica morris murray myron nathaniel neal ned neil nelson nguyen nina noe noel nora norma norman olivia omar orlando oscar otis owen pablo pat patsy paula pauline peggy percy perry pete phyllis preston priscilla quentin rafael ramiro ramon ramona randall randolph raul regina reginald rene renee rex rhonda ricardo ricky rigoberto riley rita rob robby roberta roberto robin rod roderick rodney rodolfo rogelio roger roland roman ronnie rosa roscoe rosemary ross roxanne roy ruben ruby rudy rufus russ russell sal sally salvador sammy santiago saul sergio seth seymour shane shannon sharonda shawn sheila sheldon shelly sheri sherman sherry shirley sid sidney simon sonia sonny sonya spencer stacey stacy stan stanley stella stewart stuart sue sylvester sylvia tammy tanya tara ted terrance terrence terri theodore tina toby todd tom tomas tommy toni tonya tracy travis trent trevor troy tyrone valerie vance vanessa vera vernon veronica vicente vicki vickie vicky victor vincent virgil virginia vivian wade wallace walt walter wanda warren wendell wendy wesley wilbur wilfred will willard willie winston woodrow yolanda yvonne zachery".split()
PLACE = "County|Counties|Couonty|Creek|River|Springs?|Lakes?|Water|Bay|Branch|Ranch|Estates?|Valley|Park|Hills?|Ridge|Oaks?|Acres|Point|Verde|Rio|Texas|City|Airport|Landfill|Plant|Island|Heights|Bayou|Basin|Wells County|Homes|Energy|Oil|Gas|Construction|Services|Farms?|Dairy|Foods|Church|School|Elementary|High|Air|Reservoir|Junction|Region|Regional"
NAMED = re.compile(r"\b(?:%s) (?:[A-Z]\.? )?(?!(?:%s)\b)[A-Z][a-z]{2,}|\bby [A-Z][a-z]+ (?:[A-Z]\.? )?(?!(?:%s)\b)[A-Z][a-z]+(?:,? (?:Jr|Sr|II|III)\.?)?(?:,? to\b| [-\u2013\u2014])" % ("|".join(x.capitalize() for x in dict.fromkeys(FIRST + MORE)), PLACE, PLACE))
def private(t):
    """True when the text may name a private person or give an address. Such texts are dropped, not cleaned."""
    return bool(PRIVATE.search(t) or NAMED.search(t) or re.search(r"(?i)\b\d{2,6} ?(?:cr|fm|co\.? rd|county rd|hwy|sh|us)[ -]?\d+|\bowner of (?:the )?property\b", t))
# A second, stricter look at the original text, before any change of case. Ordinary words are learned from the texts themselves; what is left are proper names. A text is dropped when one of them
# is in the Census Bureau's lists, or follows a word such as "alleged that", "owner" or "by", and no word for a firm or a place comes after it. Names of firms and places are lost too; that is accepted.
TOWN = set("dallas houston austin tyler antonio angelo beaumont christi corpus worth paso amarillo lubbock midland odessa abilene waco laredo harlingen texas brownsville galveston denton killeen victoria january february march april may june july august september october november december monday tuesday wednesday thursday friday saturday sunday english spanish sabine trinity guadalupe colorado brazos bosque nueces neches rio grande bravo ike harvey maxim".split())
ORG = AFTER | set("""counties region regional basin water waste wastewater sewer utility utilities system systems wsc sud mud wcid pws wwtp plant landfill dairy feedyard feedlot feeders gin cotton crematory crematorium cannery subdivision addition estates estate acres ranch ranches village oaks springs spring lakes lakewood reservoir dam watershed watermaster aquifer bayou canal fork draw branch ridge heights point pointe woods forest grove meadows
city town office isd unit facility site quarry pit materials aggregates sand gravel concrete cement asphalt ready mix chemical chemicals refinery refining energy oil gas petroleum pipeline operating operations drilling resources exploration power steel metals recycling salvage auto truck trucking transport express mart stop shell exxon chevron valero texaco food foods meat packing poultry egg nursery landscape landscaping irrigation sprinkler sprinklers apartments apartment mobile rv park resort marina club country golf dealership
management environmental engineering testing laboratories laboratory lab labs development developers builders contractors contracting excavation demolition roofing plumbing septic tank tanks cleaners cleaning commission department agency authority board council district program division section permit unit tract loop fm hwy ih sh cr freeway expressway tollway interstate exit crossing landing cove dba lp llc inc ltd co""".split())
CUES = re.compile(r"(?i)(?:\b(?:alleg\w+|that|by|from|owners?|operators?|residents?|neighbou?rs?|mr|mrs|ms|miss|dr|named|irrigator|installer|contractor|landlord|tenant|manager|employee|driver|son|daughter|wife|husband|brother|friend|to|with|and|told|called|complainant|respondent|citizen|individual|man|woman|person|foreman|supervisor|president|judge|mayor|inspector|installed)\b[\s,.:(\"-]*)$")
PLACED = re.compile(r"(?i)\b(?:city|town|county|region|port|san|santa|fort|lake|el|north|south|east|west|near|in|(?:city|town|county|village) of|village)\s*$")
SHORT = re.compile(r"\b(?:Ty|Al|Ed|Jo|Bo|Cy|Lu|Vi|Oz|Di|Mo|Si|TY|AL|ED|JO|BO|CY) (?:[A-Z]\.? )?[A-Z][A-Za-z]{2,}")
HALF = re.compile(r"\b(?![NSEW]\. ?[A-Z][a-z]|U\. ?S\b)(?:[A-Z]\. ?){1,2}([A-Z][a-z]{2,})|\b[A-Z][a-z]+ ([A-Z][a-z]+)['’]s\b")          # initials and a surname; a full name with 's
HOUSE = re.compile(r"\b(?:at|near|address(?: is)?|location|located|residence|house|home)\b:? ?#?\d{1,6}[A-Z]? (?:[NSEWnsew]\.? ?)?(?!British|Btu)[A-Z][a-z]+|\b\d{2,6} [NSEW]\.? ?[A-Z][a-z]+")          # addresses without a word for street
HOUSE_BIG = re.compile(r"(?i)\b(?:at|address(?: is)?|located|residence|house|home|neighbou?rs?)\b:? ?(?:at )?#?\d{3,6} (?!parts|pounds|gallons|feet|ft|psi|ppm|mg|acres|yards|miles|hours|hrs|am\b|pm\b|a\.m|p\.m)[a-z]{3,}")
TOKEN = re.compile(r"[A-Za-z][A-Za-z'’\-]*")
def base(w): return re.sub(r"['’](?:s|S)?$", "", w).lower()
def loud(t): return sum(map(str.isupper, t)) > .5 * sum(map(str.isalpha, t))
def vocabulary(texts):
    """How often each word is written small, and how often with a capital inside a sentence."""
    low, cap = Counter(), Counter()
    for t in texts:
        if loud(t): continue
        for m in TOKEN.finditer(t):
            w = m.group()
            if w.islower(): low[base(w)] += 1
            elif w[0].isupper() and w[1:].islower() and t[max(0, m.start() - 2):m.start()] not in ("", ". ", "? ", "! ", ": "): cap[base(w)] += 1
    return low, cap
def person(t, V):
    """True when the original text may name a person or give an address."""
    low, cap = V; first, last, _ = lists(); big = loud(t) or sum(map(str.isupper, t)) < 4
    if named(t) or named(t.upper()) or SHORT.search(t) or HOUSE.search(t) or big and HOUSE_BIG.search(t): return True
    if any(low[w] < 3 and w not in ORG and w not in TOWN for m in HALF.finditer(t) for w in [base(m[1] or m[2])]): return True
    T = [(m.start(), m.end(), base(m.group()), m.group()) for m in TOKEN.finditer(t)]; i = 0
    while i < len(T):
        a, b, w, g = T[i]; i += 1
        if len(w) < 3 or low[w] >= 3 and 4 * low[w] >= cap[w] or low[w] >= 40 or w in TOWN or w in ORG or not big and not (g[0].isupper() and g[1:].islower()): continue
        j = i          # the capitalised words that follow, up to the end of the sentence
        while j < len(T) and j < i + (1 if big else 3) and re.fullmatch(r" |\. ?| ?& ?" if len(T[j - 1][3]) == 1 else r" | ?& ?", t[T[j - 1][1]:T[j][0]]) and (big or T[j][3][0].isupper()): j += 1
        if any(x[2] in ORG for x in T[i:j]): i = j; continue
        if re.match(r",? (?:TX|Tx|Texas|TEXAS|County|COUNTY)\b", t[b:]) or w not in first and PLACED.search(t[:a]): continue
        if w in first or w in last or CUES.search(t[:a]) and cap[w] <= 10: return True
    return False
PGM = {"air": ("Air quality", "AIR QUALITY"), "water": ("Water quality: discharges, wastewater and storm water", "WATER QUALITY"), "waste": ("Municipal solid waste and dumping", "MUNICIPAL SOLID WASTE"), "drinking": ("Public drinking water systems", "PUBLIC WATER SYSTEM"), "licence": ("Occupational licensing", "OCCUPATIONAL LICENSING"),
       "hazardous": ("Industrial and hazardous waste", "INDUSTRIAL AND HAZARDOUS WASTE"), "emergency": ("Emergency response", "EMERGENCY RESPONSE"), "tanks": ("Petroleum storage tanks", "PETROLEUM STORAGE TANK"), "rights": ("Water rights", "WATER RIGHTS"), "farm": ("Wastewater from animal feeding and other farming", "WASTEWATER AGRICULTURE"),
       "quarry": ("Aggregate production: quarries and rock crushers", "AGGREGATE PRODUCTION"), "utility": ("Water and sewer utilities: service and rates", "UTILITIES"), "floodplain": ("Floodplain management", "FLOODPLAIN")}
def complaints():
    """One record per complaint, with the text only when it names nobody, gives no address and is more than a formula."""
    L = {}
    for r in rows("select * from {tx-environment-complaints} order by all"): L.setdefault(r["incid_track_num"], []).append(r)
    A = [(k, X, re.sub(r"\s*\([A-Za-z]{2,3}(?:/[A-Za-z]{2,3})?\)\s*$", "", clean(X[0]["incid_desc"], 1500))) for k, X in L.items()]          # the initials of the staff at the end go too
    A = [(k, X, t) for k, X, t in A if len(t) >= 70 and not private(t)]; V = vocabulary(t for _, _, t in A)
    for k, X, t in A:
        if not person(t, V): yield k, X, t.capitalize() if t.isupper() else t
TXC = "https://data.texas.gov/d/tdzs-qqjn"
@family("complaint_program", "spills-violations", "choice", "publisher_field", "classify", "Which program of the state environmental agency was this complaint given to?", {k: v[0] for k, v in PGM.items()},
        "The program field of the complaint record of the Texas Commission on Environmental Quality.", ["tx-environment-complaints"], balance=4.0, decision="Route a complaint from the public to the right team")
def _():
    for k, X, t in complaints():
        P = {q for q, (_, s) in PGM.items() for x in X if (x["pgm_name"] or "").startswith(s)}; x = X[0]
        if len(P) != 1 or any(not y["pgm_name"] for y in X): continue
        p = P.pop(); w = PGM[p][1].split(" ")
        if re.search(r"(?i)\b(?:%s) (?:program|section|division|program area)\b" % re.escape(PGM[p][1]), t): continue
        yield Cand("tceq:%s" % k, t, p, None, k, TXC, {"program": x["pgm_name"]}, "", str(day(x["incid_rcvd_dt"])))

FOUND = re.compile(r"(?i)\b(?:the investigator|this investigator|the investigation (?:found|was|revealed|determined|confirmed)|during the investigation|no violations?|violations? (?:was|were|is|are) (?:found|noted|cited|alleged|documented)|notice of violation|\bNOV\b|\bNOE\b|was cited|were cited|issued a|no nuisance|nuisance (?:was|condition was)|confirmed|not confirmed|documented)\b")
@family("complaint_leads_to_notice", "spills-violations", "noul", "later_record", "forecast", "The agency investigated this complaint. Did the investigation end in a notice of violation or of enforcement?", {"yes": "Yes, a notice was issued.", "no": "No, no notice was issued."},
        "The notice type on the approved investigations of the complaint. Texts that already tell what an investigator found are left out.", ["tx-environment-complaints"], decision="Decide which complaints to inspect first")
def _():
    for k, X, t in complaints():
        if any(x["invest_status"] != "APPROVED" for x in X) or FOUND.search(t): continue
        p = next((v[0] for v in PGM.values() if (X[0]["pgm_name"] or "").startswith(v[1])), None); y = [x["notice_type"] for x in X if x["notice_type"]]; end = max(str(day(x["invest_status_dt"]) or "") for x in X)
        if not p or not end: continue
        yield Cand("tceq:%s" % k, "Program: %s\nPriority: %s\nReceived: %s\nComplaint: %s" % (p, re.sub(r"\s+", " ", X[0]["desc_txt"]).lower(), my(day(X[0]["incid_rcvd_dt"])), t), "yes" if y else "no", None, k, TXC, {"notice": sorted(set(y)) or None, "investigations": len(X)}, "", end)

@family("violation_severity_class", "spills-violations", "score", "publisher_field", "classify", "How serious did the Texas environmental agency class this violation?",
        {"minor": "Minor: most, but not all, of a monitoring, testing, record or reporting duty was done; or equipment was kept or run wrongly in a way that is not moderate.",
         "moderate": "Moderate: complete or substantial failure to monitor, inspect, report or keep records; no operator with an adequate licence; a release that is not major; or equipment kept or run so that it could cause an unauthorized release.",
         "major": "Major: breach of an enforcement or court order; operating without a required authorization; a release that harmed, or was enough to harm, health or the environment; or false data."},
        "The class field of the violation in the notices of violation of the Texas Commission on Environmental Quality. The options sum up the definitions in 30 Texas Administrative Code 60.2(d). Codes that give the class are taken out of the text, and texts where one may be left are dropped.", ["tx-environment-violations"], decision="Rank violations before deciding on enforcement")
def _():
    A = []
    for r in rows("select * from {tx-environment-violations} where class_cd in ('MINOR','MODERATE','MAJOR') order by viol_tracking_nbr"):
        t = clean(re.sub(r"(?i)\(?\b(?:eic|enforcement initiation criteri\w+)\b.*?(?=\. |$)|\bcat(?:egory)?\.? ?[abc]\d*\b[^.;]*|\b[abc]\d{1,2} ?,? ?(?:mod|min|maj)\w*\b[^.;]*|\b(?:mod|min|maj)\.? ?\(\d+\)(?: ?\([a-z]\))*|\bett point value ?= ?\d+;?|\b(?:minor|moderate|major)\b(?! (?:amend|modif|source|facilit|repair|discharge))[^.;]{0,30}", "", r["allegation_txt"]), 1500)
        t = re.sub(r"(?i)[\s.;,]*(?:\(|\[|according to the|per the)?[\s.;,]*$", "", t) + "."
        if len(t) < 60 or private(t) or t.endswith("[...]") or re.search(r"\b[ABC] ?-? ?\d|\b(?:Mod|Min|Maj|MOD|MIN|MAJ)\d*[a-z]?\b|\(\.\w|//", t): continue
        A.append((r, t))
    V = vocabulary(t for _, t in A)
    for r, t in A:
        if not person(t, V): yield Cand("nov:%s" % r["notice_of_violation_id"], t, r["class_cd"].lower(), None, r["viol_tracking_nbr"], "https://data.texas.gov/d/gyd4-wuys", {"class": r["class_cd"], "category": r["cat_cd"]}, "", str(day(r["investigation_approved_date"])))

@family("spill_case_open_after_year", "spills-violations", "noul", "later_record", "forecast", "Will the state still have this spill case open one year after it was reported?", {"yes": "Yes, the case is still open after a year.", "no": "No, the case is closed within a year."},
        "The closing date in the spill file of the New York State Department of Environmental Conservation, copy of December 2026.", ["ny-spill-incidents"], numeric=True, natural={"yes": .138, "no": .862}, decision="Plan staff for spill cases that will take long")
def _():
    L = {}
    for r in rows("select * from {ny-spill-incidents} order by all"): L.setdefault(r["spill_number"], []).append(r)
    for k, X in L.items():
        r = X[0]; a, s, c = day(r["received_date"]), day(r["spill_date"]), day(r["close_date"])
        if not a or a > datetime.date(2025, 12, 1) or (c and c < a): continue
        end = later(a, 12); yes = c is None or c > end
        if h("ny", k) % 100 >= (60 if yes else 12) * (1.6 if a >= datetime.date(2025, 7, 1) else 1): continue      # the same ratio at every date
        mat = "; ".join(dict.fromkeys("%s (%s)%s" % (x["material_name"], (x["material_family"] or "family not stated").lower(), ", %s %s, recovered %s" % (g4(x["quantity"]), x["units"].lower(), g4(x["recovered"] or 0)) if flo(x["quantity"]) and x["units"] else ", quantity not stated") for x in X[:4]))
        st = "Reported: %s\nSpill found or happened: %s\nCounty: %s\nMaterial: %s\nSource: %s\nCause: %s" % (say(a), say(s) if s and s <= a else "not stated", r["county"], mat, r["source"], r["contributing_factor"])
        yield Cand("ny:%s" % k, st, "yes" if yes else "no", None, k, "https://data.ny.gov/d/u44d-k5fk", {"closed": str(c) if c else None}, "", str(end if yes else c))

# ---- power: which plant is it, and will it be allowed ---------------------------------------------------------------------------------------
TECH = {"solar": ("Solar panels", "Solar Photovoltaic"), "wind": ("Onshore wind turbine", "Onshore Wind Turbine"), "hydro": ("Conventional hydroelectric", "Conventional Hydroelectric"), "pumped": ("Hydroelectric pumped storage", "Hydroelectric Pumped Storage"), "battery": ("Batteries", "Batteries"), "nuclear": ("Nuclear", "Nuclear"),
        "coal": ("Conventional steam coal", "Conventional Steam Coal"), "combined": ("Natural gas combined cycle", "Natural Gas Fired Combined Cycle"), "turbine": ("Natural gas combustion turbine", "Natural Gas Fired Combustion Turbine"), "engine": ("Natural gas internal combustion engine", "Natural Gas Internal Combustion Engine"), "steam": ("Natural gas steam turbine", "Natural Gas Steam Turbine"),
        "oil": ("Petroleum liquids, such as diesel", "Petroleum Liquids"), "landfill": ("Landfill gas", "Landfill Gas"), "wood": ("Wood and wood waste", "Wood/Wood Waste Biomass"), "waste": ("Municipal solid waste", "Municipal Solid Waste"), "biomass": ("Other waste biomass, such as digester gas", "Other Waste Biomass"), "geothermal": ("Geothermal", "Geothermal")}
COLD = {"10M": "within 10 minutes", "1H": "within an hour", "12H": "within 12 hours", "OVER": "more than 12 hours"}
@family("generator_technology", "power-supply", "choice", "publisher_field", "classify", "The technology is missing from this generator's record. Which one fits the rest of the record?", {k: v[0] for k, v in TECH.items()},
        "The technology description in the EIA-860 report of the same generator.", ["eia-generators"], numeric=True, balance=4.0, decision="Fill in or check the technology field of a generator record")
def _():
    inv = {v[1]: k for k, v in TECH.items()}; G = {}
    for r in rows(GENS):
        if r["operational_status_code"] == "OP" and r["technology_description"] in inv and r["capacity_mw"]: G.setdefault((r["plant_id_eia"], r["generator_id"]), []).append(r)
    n = {}
    for (p, g), L in sorted(G.items(), key=lambda x: h("tech", *x[0])):
        L = [r for r in L if r["technology_description"] == L[-1]["technology_description"]]; k = [i for i, r in enumerate(L) if r["capacity_factor"] is not None and -.2 <= r["capacity_factor"] <= 1.1]
        if not k: continue
        R = rng("tech", p, g); i = k[-1] if R.random() < .5 else R.choice(k); r = L[i]; t = inv[r["technology_description"]]; n[(p, t)] = n.get((p, t), 0) + 1
        if n[(p, t)] > 2: continue
        o = r["generator_operating_date"]; H = [x for x in L[max(0, i - 3):i + 1] if x["capacity_factor"] is not None and -.2 <= x["capacity_factor"] <= 1.1]
        st = "Report year: %d\nState: %s\nIn operation since: %s\nCapacity: %s MW; in summer %s\nMinimum load: %s\nTime from cold to full load: %s\nHeat rate: %s\nCapacity factor: %s" % (
            r["y"], STATES.get(r["state"], r["state"]), o.year if o else "not stated", g4(r["capacity_mw"]), "%s MW" % g4(r["summer_capacity_mw"]) if r["summer_capacity_mw"] else "not stated", "%s MW" % g4(r["minimum_load_mw"]) if r["minimum_load_mw"] else "not stated", COLD.get(r["time_cold_shutdown_full_load_code"], "not stated"),
            "%.1f million Btu per MWh" % r["unit_heat_rate_mmbtu_per_mwh"] if r["unit_heat_rate_mmbtu_per_mwh"] and 3 < r["unit_heat_rate_mmbtu_per_mwh"] < 40 else "not stated", "; ".join("%d: %.0f%%" % (x["y"], 100 * x["capacity_factor"]) for x in H))
        yield Cand("plant:%s" % p, st, t, None, "%s/%s/%d" % (p, g, r["y"]), EIA, {"technology": r["technology_description"], "energy_source": r["energy_source_code_1"], "prime_mover": r["prime_mover_code"]}, "", released(r["y"]))

REPD = "https://www.gov.uk/government/publications/renewable-energy-planning-database-monthly-extract"
@family("renewable_project_decision", "land-flood", "choice", "later_record", "forecast", "How did this planning application for a renewable energy project end, before any appeal?", {"granted": "Permission was granted.", "refused": "Permission was refused.", "withdrawn": "The applicant withdrew it."},
        "The first dated outcome after the submission date in the UK Renewable Energy Planning Database, third quarter of 2026. Appeals are left out of account.", ["uk-renewable-planning"], numeric=True, decision="Judge how likely a wind, solar or battery project is to get permission")
def _():
    for r in rows("select * from {uk-renewable-planning} order by ref_id"):
        s = ukday(r["planning_application_submitted"]); D = sorted((d, k) for d, k in ((ukday(r["planning_permission_granted"]), "granted"), (ukday(r["planning_permission_refused"]), "refused"), (ukday(r["planning_application_withdrawn"]), "withdrawn")) if d)
        if not s or s.year < 2000 or not D or (D[0][0] - s).days < 7 or r["technology_type"] in ("Unknown", ""): continue
        L = ["Technology: %s" % r["technology_type"], "Capacity: %s" % ("%s MW" % g4(r["installed_capacity_mwelec"]) if flo(r["installed_capacity_mwelec"]) else "not stated")]
        if flo(r["no_of_turbines"]): L.append("Turbines: %s%s" % (g4(r["no_of_turbines"]), ", %s m high" % g4(r["height_of_turbines_m"]) if flo(r["height_of_turbines_m"]) else ""))
        if r["mounting_type_for_solar"]: L.append("Mounting: %s" % r["mounting_type_for_solar"].lower())
        if r["storage_type"]: L.append("Storage: %s" % r["storage_type"].lower())
        L += ["Place: %s, %s, %s" % (r["county"] or "county not stated", r["region"], r["country"]) if r["region"] != r["country"] else "Place: %s, %s" % (r["county"] or "county not stated", r["country"]), "Decided by: %s" % (r["planning_authority"] or "not stated"), "Submitted: %s" % say(s)]
        yield Cand("repd:%s" % r["ref_id"], "\n".join(L), D[0][1], None, r["ref_id"], REPD, {"decided": str(D[0][0])}, "", str(D[0][0]))

# ---- mines ------------------------------------------------------------------------------------------------------------------------------------
PENALTY = dict(zip(range(60, 141), map(int, "168 184 197 215 233 252 273 297 320 348 374 407 443 480 517 561 610 658 714 775 839 909 982 1066 1153 1252 1355 1467 1590 1723 1866 2021 2187 2371 2569 2782 3014 3263 3538 3832 4152 4497 4871 5277 5716 6194 6708 7267 7872 8529 9239 10005 10842 11744 12723 13782 14929 16175 17521 18981 20560 22275 24126 26139 28316 30670 33227 35995 38992 42241 45760 49571 53698 58171 62812 67449 72092 76728 81369 86008 90649".split())))      # 30 CFR 100.3(g), as amended at 90 FR 1862, 10 January 2025
MINEDATA = "https://www.msha.gov/data-and-reports/mine-data-retrieval-system"
def pick4(R, right, alts, gap):
    """Three wrong amounts such that the right one is as often the lowest as the highest -> list, or None."""
    lo, hi = [sorted({a for a in alts if (a < right) == s and abs(a - right) > gap}) for s in (True, False)]; W = [w for w in range(4) if len(lo) >= w and len(hi) >= 3 - w]
    if not W: return None
    w = R.randrange(4); w = w if w in W else R.choice(W); return R.sample(lo, w) + R.sample(hi, 3 - w)
@family("mine_penalty_amount", "mine-penalties", "choice", "arithmetic", "compute", "Which penalty follows from the points and the table shown?", {}, "Computed by code from the published penalty points under 30 CFR 100.3; the penalty the Mine Safety and Health Administration proposed is the same to the dollar. The wrong amounts are common slips.",
        ["msha-assessed-penalties"], numeric=True, decision="Check a proposed mine safety penalty before paying or contesting it")
def _():
    PTS = [("size of the mine", "mine_size_points"), ("size of the controlling company", "controller_size_points"), ("size of the contractor", "contractor_size_points"), ("violations per inspection day", "violation_per_insp_day_points"), ("repeat violations of the same standard", "violator_repeated_viol_points"), ("negligence", "negligence_points"), ("likelihood of an injury", "gravity_likelihood_points"), ("severity of the injury", "gravity_injury_points"), ("number of persons affected", "gravity_persons_points")]
    table = "60 or fewer: $168; " + "; ".join("%d: %s" % (p, money(v)) for p, v in PENALTY.items() if 60 < p < 140) + "; 140 or more: $90,649"; seen = set(); T = lambda n: PENALTY[min(140, max(60, n))]
    for r in rows("select * from {msha-assessed-penalties} order by violation_no"):
        V = [(n, int(r[k])) for n, k in PTS if (r[k] or "").isdigit() and not (n == "size of the contractor" and r["violator_type_cd"] == "Operator") and not (n in ("size of the mine", "size of the controlling company") and r["violator_type_cd"] == "Contractor")]
        n = sum(v for _, v in V); off = r["good_faith_ind"] == "Y"; amt = lambda t, o: int(t * (.9 if o else 1) + 1e-9); right = amt(T(n), off); pub = flo(r["proposed_penalty_amt"])
        if pub is None or abs(pub - right) > .5 or str(n) != r["penalty_points"]: continue
        k = (tuple(V), off); R = rng("mine", r["violation_no"])
        if k in seen or (n <= 60 and R.random() > .15): continue
        seen.add(k); alt = {amt(T(n), not off)} | {amt(T(n + d), o) for d in (-10, -5, -2, -1, 1, 2, 5, 10) for o in (off,)} | {amt(T(n - v), off) for _, v in V if v} | {amt(T(n + v), off) for _, v in V if v}
        w = pick4(R, right, alt, 1)
        if not w: continue
        o, lab = lettered(R, money(right), [money(x) for x in w])
        if len(o) != 4: continue
        st = "Regular assessment, %s mine, %s\nPenalty points\n%s\nViolation corrected within the time set by the inspector: %s (if yes, 10%% off the amount in the table, cents dropped)\n\nPenalty table, total points: amount\n%s" % ("coal" if r["coal_metal_ind"] == "C" else "metal or nonmetal", r["violator_type_cd"].lower(), "\n".join("- %s: %d" % x for x in V), "yes" if off else "no", table)
        yield Cand("mine:%s" % r["mine_id"], st, lab, o, r["violation_no"], MINEDATA, {"total_points": n, "proposed_penalty": r["proposed_penalty_amt"]}, "", str(r["bill_print_dt"])[:10])

LIK = {"NoLikelihood": "no likelihood", "Unlikely": "unlikely", "Reasonably": "reasonably likely", "Highly": "highly likely", "Occurred": "has occurred"}
INJ = {"NoLostDays": "no lost workdays", "LostDays": "lost workdays or restricted duty", "Permanent": "permanently disabling", "Fatal": "fatal"}
NEG = {"NoNegligence": "none", "LowNegligence": "low", "ModNegligence": "moderate", "HighNegligence": "high", "Reckless": "reckless disregard"}
@family("mine_penalty_after_contest", "mine-penalties", "score", "later_record", "forecast", "The operator contested this penalty. How much of the proposed amount was left after the decision?", {"none": "Nothing", "under_half": "Less than half", "over_half": "Half or more, but not all", "all": "All of it, or more"},
        "The penalty after the decision, divided by the proposed penalty, in the contested violations file of the Mine Safety and Health Administration.", ["msha-contested-penalties"], numeric=True, decision="Decide whether a mine safety penalty is worth contesting")
def _():
    n = {}
    for r in rows("select * from {msha-contested-penalties} order by citation_no, docket_no, decision_dt, decision_penalty_amt, contest_dt"):
        a, b = flo(r["proposed_penalty_amt"]), flo(r["decision_penalty_amt"])
        if not a or a < 60 or b is None or r["original_gravity_likelihood"] not in LIK or r["original_gravity_injury"] not in INJ or r["original_negligence"] not in NEG or not day(r["contest_dt"]) or r["docket_decision_type_code"] in ("", "Withdrawal"): continue
        k = (r["docket_no"], round(b / a, 1)); n[k] = n.get(k, 0) + 1
        if n[k] > 3 or h("contest", r["citation_no"]) % 3: continue
        q = b / a; lab = "none" if b == 0 else "under_half" if q < .5 else "over_half" if q < .995 else "all"
        st = "Mine: %s\nStandard cited: 30 CFR %s\nType: %s under section %s of the Mine Act\nSignificant and substantial: %s\nLikelihood of injury: %s\nInjury that could be expected: %s\nPersons affected: %s\nNegligence: %s\nAssessment: %s\nIssued: %s\nContested: %s\nProposed penalty: %s" % (
            "coal" if r["issuing_program_area"].upper().startswith("COAL") else "metal or nonmetal", r["cfr_standard_code"] or r["mine_act_section_code"] or "not stated", r["original_citation_type_code"].lower(), r["original_primary_action_code"], "yes" if r["original_sig_sub_ind"] == "Y" else "no", LIK[r["original_gravity_likelihood"]], INJ[r["original_gravity_injury"]], r["original_gravity_persons"], NEG[r["original_negligence"]], r["assess_type_code"].lower(), my(day(r["citation_issue_dt"])), my(day(r["contest_dt"])), money(a))
        yield Cand("docket:%s" % r["docket_no"], st, lab, None, r["citation_no"], MINEDATA, {"penalty_after": b, "decision": r["docket_decision_type_code"], "decided": str(r["decision_dt"])[:10]}, "", str(r["decision_dt"])[:10])

# ---- floods --------------------------------------------------------------------------------------------------------------------------------------
@family("flood_alert_escalates", "land-flood", "noul", "later_record", "forecast", "Will a flood warning or severe flood warning be issued anywhere in the same Environment Agency area within 24 hours after this alert?", {"yes": "Yes, at least one within 24 hours.", "no": "No, none within 24 hours."},
        "Later entries for the same area in the Environment Agency's file of flood alerts and warnings.", ["uk-flood-warnings"], numeric=True, decision="Decide when to call in staff after a flood alert")
def _():
    A, seen = {}, set(); H = datetime.timedelta(hours=1)
    for r in rows("select distinct date, area, code, name, lower(trim(type)) t from {uk-flood-warnings} where date is not null order by date, code"): A.setdefault(r["area"], []).append(r)
    ALL = sorted(((r["date"], r["t"]) for L in A.values() for r in L)); import bisect; keys = [x[0] for x in ALL]; W = ("flood warning", "severe flood warning"); stop = max(keys)
    for a, L in A.items():
        end = max(r["date"] for r in L)
        for i, r in enumerate(L):
            d = r["date"]; k = (a, d.date())
            if r["t"] not in ("flood alert", "flood watch") or k in seen or d + 24 * H > min(end + 24 * 30 * H, stop): continue
            seen.add(k); nxt = [x for x in L[i + 1:i + 400] if x["t"] in W and d < x["date"] <= d + 24 * H]; prev = [x for x in L[max(0, i - 200):i] if d - 72 * H <= x["date"] <= d and x is not r]
            c = [t for _, t in ALL[bisect.bisect_left(keys, d - 24 * H):bisect.bisect_right(keys, d)]]
            st = "Alert: %s, %s, issued %s at %s\nEnvironment Agency area: %s\nMessages in this area in the 72 hours before: %s\nIssued in all of England in the 24 hours up to this alert: %d flood alerts or watches, %d flood warnings, %d severe flood warnings" % (
                r["name"], r["t"], say(d), d.strftime("%H:%M"), re.sub(r"^[A-Z]{2,4} - ", "", a), "; ".join("%s, %s, %d hours before" % (x["name"], x["t"], round((d - x["date"]).total_seconds() / 3600)) for x in prev[-10:]) + (" (and %d older)" % (len(prev) - 10) if len(prev) > 10 else "") or "none", sum(t in ("flood alert", "flood watch") for t in c), c.count(W[0]), c.count(W[1]))
            yield Cand("flood:%s:%s" % (a, d.strftime("%Y-%m")), st, "yes" if nxt else "no", None, "%s/%s" % (r["code"], d.isoformat()), "https://environment.data.gov.uk/dataset/d4fb2591-f4dd-4e7f-9aaf-49af94437b36", {"first_warning": "%s, %s" % (nxt[0]["code"], nxt[0]["date"]) if nxt else None}, "", str((nxt[0]["date"] if nxt else d + 24 * H).date()))

# ---- air quality -----------------------------------------------------------------------------------------------------------------------------------
AQL = {"good": "Good", "moderate": "Moderate", "sensitive": "Unhealthy for sensitive groups", "unhealthy": "Unhealthy", "very": "Very unhealthy or hazardous"}
AQP = {"44201": ("Ozone, 8-hour average", "ppm", 3, (.054, .070, .085, .105)), "88101": ("PM2.5, 24-hour average", "µg/m³", 1, (9.0, 35.4, 55.4, 125.4)), "81102": ("PM10, 24-hour average", "µg/m³", 0, (54, 154, 254, 354)),
       "42101": ("Carbon monoxide, 8-hour average", "ppm", 1, (4.4, 9.4, 12.4, 15.4)), "42401": ("Sulfur dioxide, 1-hour maximum", "ppb", 0, (35, 75, 185, 304)), "42602": ("Nitrogen dioxide, 1-hour maximum", "ppb", 0, (53, 100, 360, 649))}      # EPA breakpoints in force since 6 May 2024
AQC = {"Good": 0, "Moderate": 1, "Unhealthy for Sensitive Groups": 2, "Unhealthy": 3, "Very Unhealthy": 4, "Hazardous": 4}
AQU = "https://aqs.epa.gov/aqsweb/airdata/download_files.html"
@family("air_quality_category", "air-climate", "score", "arithmetic", "compute", "Which Air Quality Index category does this day get? The pollutant with the worst category decides.", AQL,
        "Computed by code from the readings and EPA's breakpoints; the category EPA published for the same county and day is the same.", ["epa-daily-air-monitors", "epa-daily-county-aqi"], numeric=True, cap=20000, decision="Turn monitor readings into the public air quality category")
def _():
    import math
    for x in rows("""select fips, d, any_value(state) state, any_value(county) county, list(p order by p) ps, list(mean order by p) ms, list(top order by p) ts, any_value(category) category, any_value(aqi) aqi from
          (select m.fips, m.d, m.state, m.county, m.p, (max({'a': m.aqi, 'm': m.mean::double, 't': m.top::double})).m mean, (max({'a': m.aqi, 'm': m.mean::double, 't': m.top::double})).t top, any_value(a.category) category, any_value(a.aqi) aqi from {epa-daily-air-monitors} m join {epa-daily-county-aqi} a on a.fips=m.fips and a.d=m.d where m.d>='2024-05-06' group by all)
          group by fips, d having count(*)>=2 order by fips, d"""):
        V = []; bad = False
        if x["aqi"] <= 100 and h("air", x["fips"], x["d"]) % 6: continue
        for p, m, t in zip(x["ps"], x["ms"], x["ts"]):
            n, u, k, B = AQP[p]; v = math.floor(float(m if p in ("88101", "81102") else t) * 10 ** k + 1e-6) / 10 ** k; bad |= v < 0; V.append((p, v, sum(v > b for b in B)))
        c = max(z for _, _, z in V); rng("air", x["fips"], x["d"]).shuffle(V)
        if bad or c != AQC.get(x["category"]): continue
        f = lambda p, v: "%.*f" % (AQP[p][2], v); step = lambda p, b: f(p, b + 10 ** -AQP[p][2])
        st = "%s County, %s, %s\nHighest reading in the county\n%s\n\nUpper end of each category\n%s" % (x["county"], x["state"], say(day(x["d"])), "\n".join("- %s: %s %s" % (AQP[p][0], f(p, v), AQP[p][1]) for p, v, _ in V),
            "\n".join("- %s: good to %s; moderate to %s; unhealthy for sensitive groups to %s; unhealthy to %s; above that very unhealthy or hazardous" % ((AQP[p][0].split(",")[0],) + tuple(f(p, b) for b in AQP[p][3])) for p, _, _ in V))
        yield Cand("air:%s" % x["fips"], st, list(AQL)[c], None, "%s/%s" % (x["fips"], x["d"]), AQU, {"epa_category": x["category"], "epa_index": x["aqi"]}, "", x["d"])

@family("unhealthy_air_next_day", "air-climate", "noul", "later_record", "forecast", "Will this county's Air Quality Index be above 100, unhealthy at least for sensitive groups, on the next day?", {"yes": "Yes, above 100.", "no": "No, 100 or lower."},
        "The index EPA published for the same county one day later. Days after a week of clean air are thinned out, so that the hard cases are not lost among them.", ["epa-daily-county-aqi"], numeric=True, natural={"yes": .012, "no": .988}, decision="Decide today whether to warn people about tomorrow's air")
def _():
    C = {}
    for r in rows("select * from {epa-daily-county-aqi} order by fips, d"): C.setdefault(r["fips"], []).append(r)
    PN = {"PM2.5": "PM2.5", "Ozone": "ozone", "PM10": "PM10", "NO2": "nitrogen dioxide", "CO": "carbon monoxide", "SO2": "sulfur dioxide"}
    for f, L in C.items():
        D = {day(r["d"]): r for r in L}; last = datetime.date(1, 1, 1)
        for d, r in D.items():
            n = D.get(d + datetime.timedelta(1)); H = [D.get(d - datetime.timedelta(i)) for i in range(6, -1, -1)]
            if not n or None in H or (d - last).days < 5: continue
            yes = n["aqi"] > 100; top = max(x["aqi"] for x in H)
            if h("aqi", f, d) % 1000 >= (700 if yes else 220 if top > 90 else 14): continue
            last = d; st = "%s County, %s, %d monitoring site%s\nIndex and pollutant that set it\n%s" % (r["county"], r["state"], r["sites"], "" if r["sites"] == 1 else "s", "\n".join("- %s: %d, %s" % (say(day(x["d"])), x["aqi"], PN.get(x["parameter"], x["parameter"])) for x in H))
            yield Cand("air:%s" % f, st, "yes" if yes else "no", None, "%s/%s" % (f, d), AQU, {"next_day_index": n["aqi"]}, "", str(d + datetime.timedelta(1)))
