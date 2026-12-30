"""Healthcare providers: coding, hospital payment, care inspections, emergency and hospital care, outbreaks.

The sector tests records and rules, not care. No family asks a model to advise a patient."""
import csv, datetime as dt, io, json, re, zipfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from ..core import *
from ..families.util import rows, YN
from ..sources import sector, source

sector("healthcare", "Healthcare", ["621", "622", "623"], "Medical coding, hospital payment, care inspections, emergency and hospital care, and outbreaks. Records and rules, not advice to patients.", {
    "medical-coding": "Medical coding",
    "hospital-payment": "Hospital payment & reports",
    "care-inspections": "Care homes & inspections",
    "acute-care": "Emergency & hospital care",
    "public-health": "Outbreaks & public health",
})

# ------------------------------------------------------------------ sources
S = "healthcare"; CMS = "Centers for Medicare & Medicaid Services"; GOV = "US government work"
CMS_T = "https://www.cms.gov/about-cms/web-policies-important-links/web-policies"; ICD_HOME = "https://www.cms.gov/medicare/coding-billing/icd-10-codes"
DRG_HOME = "https://www.cms.gov/medicare/payment/prospective-payment-systems/acute-inpatient-pps/ms-drg-classifications-and-software"
IPPS_HOME = "https://www.cms.gov/medicare/payment/prospective-payment-systems/acute-inpatient-pps"
Z = "https://www.cms.gov/files/zip/"; OGL = "Open Government Licence v3.0"; OGL_T = "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/"
ICD = GOV + " (ICD-10-CM: National Center for Health Statistics)"
dot = lambda c: c if len(c) < 4 else c[:3] + "." + c[3:]

def member(p, pat):
    """The one file of a zip whose name matches -> text."""
    z = zipfile.ZipFile(p); n = [i for i in z.namelist() if re.search(pat, i)]; assert n, (p, pat, z.namelist()[:9]); b = z.read(sorted(n)[0])
    try: return b.decode("utf-8-sig")
    except UnicodeDecodeError: return b.decode("cp1252", "replace")

@source("cms-icd-10-cm-codes", S, CMS, ICD, CMS_T, ICD_HOME, note="Fiscal year 2027 code list with the year each code took effect, from the conversion table.")
def _(get):
    eff = {}
    for r in csv.reader(io.StringIO(member(get.file(Z + "2027-conversion-table.zip"), r"\.csv$"))):
        if len(r) > 1 and re.fullmatch(r"[A-Z]\w\w(\.\w+)?", r[0].strip()) and r[1].strip()[:4].isdigit(): eff[r[0].strip().replace(".", "")] = max(eff.get(r[0].strip().replace(".", ""), 0), int(r[1].strip()[:4]))
    for l in member(get.file(Z + "2027-code-descriptions-tabular-order.zip"), r"icd10cm_order_2027\.txt$").splitlines():
        c = l[6:14].strip()
        if c: yield {"code": c, "billable": l[14:15] == "1", "short": l[16:77].strip(), "name": l[77:].strip(), "year": eff.get(c, 2016)}

@source("cms-icd-10-cm-notes", S, CMS, ICD, CMS_T, ICD_HOME, note="Instructional notes of the fiscal year 2027 tabular list.")
def _(get):
    t = ET.fromstring(member(get.file(Z + "2027-code-tables-tabular-index.zip"), r"tabular_2027\.xml$"))
    def walk(d, cat):
        c = d.findtext("name"); cat = cat or c
        for k in ("includes", "excludes1", "excludes2", "codeFirst", "useAdditionalCode", "codeAlso", "inclusionTerm"):
            for e in d.findall(k):
                for n in e.findall("note"): yield {"category": cat, "code": c, "name": d.findtext("desc"), "kind": k, "note": re.sub(r"\s+", " ", "".join(n.itertext())).strip()}
        for x in d.findall("diag"): yield from walk(x, cat)
    for s in t.iter("section"):
        for d in s.findall("diag"): yield from walk(d, None)

@source("cms-icd-10-cm-index", S, CMS, ICD, CMS_T, ICD_HOME, note="Alphabetical index of diseases and injuries, fiscal year 2027.")
def _(get):
    t = ET.fromstring(member(get.file(Z + "2027-code-tables-tabular-index.zip"), r"icd10cm_index_2027\.xml$"))
    def walk(e, path):
        ti = re.sub(r"\s+", " ", " ".join(x.strip() for x in e.find("title").itertext())).strip(); path = path + [ti]
        if e.findtext("code"): yield {"path": path, "code": e.findtext("code").strip(), "manif": e.findtext("manif") or ""}
        for x in e.findall("term"): yield from walk(x, path)
    for m in t.iter("mainTerm"): yield from walk(m, [])

@source("cms-medicare-code-edits", S, CMS, GOV, CMS_T, DRG_HOME, note="Definitions of Medicare Code Edits, version 44: the diagnosis lists for age, manifestation and unacceptable principal diagnosis.")
def _(get):
    part = None
    for l in member(get.file(Z + "fy2027-fr-definition-mce-v44.zip"), r"\.txt$").split("Chapter 1: Edit code lists")[-1].split("Chapter 2: Code list changes")[0].splitlines():
        if m := re.match(r"(\d+)\. [A-Z]", l): part = m[1]
        elif (m := re.match(r"([A-D])\. (Perinatal|Pediatric|Maternity|Adult)", l)): part = "4" + m[1]
        elif (m := re.match(r"([A-Z]\d\w{1,5})\t(.+)", l)) and part in ("4A", "4B", "4C", "4D", "6", "8", "9"): yield {"list": part, "code": m[1], "short": m[2].strip()}

@source("cms-ms-drg-diagnoses", S, CMS, GOV, CMS_T, DRG_HOME, note="MS-DRG definitions, version 44: major diagnostic category (appendix B) and complication level (appendix C) of each diagnosis code.")
def _(get):
    p = get.file(Z + "fy2027-fr-icd10-ms-drg-definitions-manual-files-v44.zip"); lev, alive = {}, set(); C = member(p, r"appendix_C\.txt$"); one, rest = C.split("Appendix C Part 1:")[-1].split("Appendix C Part 2:")[0], C.split("Appendix C Part 2:")[-1]
    for m in re.finditer(r"(?m)^ ([A-Z]\d\w{1,5}) +(CC|MCC)\b", one): lev[m[1]] = m[2]
    for m in re.finditer(r"(?m)^ +([A-Z]\d\w{1,5}) ", rest): alive.add(m[1])
    mdc = defaultdict(list); names = {}; c = None
    for m in re.finditer(r"MDC (\d\d) ((?:Diseases|Endocrine|Pregnancy|Newborns|Myelo|Infectious|Mental|Alcohol|Injur|Burns|Factors|Multiple|Human)[^|\n]+)", "\n".join(member(p, r"mdcs_%s\.txt$" % k) for k in ("00_07", "08_11", "12_21", "22_25"))): names.setdefault(m[1], m[2].strip())
    for l in member(p, r"appendix_B\.txt$").splitlines():
        if m := re.match(r" ([A-Z]\d\w{1,5}) +(\d\d) ", l): c = m[1]; mdc[c].append(m[2])
        elif c and (m := re.match(r" {8,10}(\d\d) ", l)): mdc[c].append(m[1])
    for c in sorted(set(mdc) | set(lev)): yield {"code": c, "mdc": mdc.get(c, []), "mdc_name": [names.get(x, "") for x in mdc.get(c, [])], "level": lev.get(c, "none"), "special": c in alive}

@source("cms-icd-10-pcs", S, CMS, GOV, CMS_T, ICD_HOME, note="Procedure code tables and code titles, fiscal year 2027.")
def _(get):
    t = ET.fromstring(member(get.file(Z + "2027-icd-10-pcs-code-tables-index.zip"), r"tables_2027\.xml$"))
    for tb in t.iter("pcsTable"):
        ax = [(a.findtext("title"), a.find("label")) for a in tb.findall("axis")]
        yield {"kind": "table", "id": "".join(l.get("code") for _, l in ax), "title": "; ".join("%s: %s" % (n, l.text) for n, l in ax), "body": json.dumps([[[a.findtext("title"), [[l.get("code"), l.text] for l in a.findall("label")]] for a in r.findall("axis")] for r in tb.findall("pcsRow")])}
    for l in member(get.file(Z + "2027-icd-10-pcs-order-file-long-abbreviated-titles.zip"), r"icd10pcs_order_2027\.txt$").splitlines():
        if l[14:15] == "1": yield {"kind": "code", "id": l[6:13], "title": l[77:].strip(), "body": ""}

T5 = {2025: "fy-2025-ipps-final-rule-table-5.zip", 2026: "fy2026-ipps-fr-table-5.zip", 2027: "fy2027-ipps-fr-table-5.zip"}
@source("cms-ms-drg-weights", S, CMS, GOV, CMS_T, IPPS_HOME, note="Table 5 of the hospital inpatient payment rules: relative weight and mean length of stay.")
def _(get):
    for y, u in T5.items():
        for r in csv.reader(io.StringIO(member(get.file(Z + u), r"(?i)table 5.*\.txt$")), delimiter="\t"):
            if len(r) > 9 and re.fullmatch(r"\d{3}", r[0].strip()): yield {"year": y, "drg": r[0].strip(), "post_acute": r[1].strip(), "special": r[2].strip(), "mdc": r[3].strip(), "type": r[4].strip(), "title": r[5].strip(), "weights": [x.strip() for x in r[6:-2]], "row": [x.strip() for x in r]}

HR = {2020: 0, 2021: 0, 2022: 0, 2023: 0, 2024: 0, 2025: "fy-2025-hospital-readmissions-reduction-program-supplemental-data-file.zip", 2026: "fy2026-hospital-readmissions-reduction-program-supplemental-data-file.zip", 2027: "fy-2027-hospital-readmissions-reduction-program-supplemental-data-file.zip"}
@source("cms-readmission-penalties", S, CMS, GOV, CMS_T, IPPS_HOME + "/hospital-readmissions-reduction-program-hrrp", note="Supplemental data files of the Hospital Readmissions Reduction Program, one per fiscal year.")
def _(get):
    for y, u in HR.items():
        z = zipfile.ZipFile(get.file(Z + (u or "fy-%d-ipps-final-rule-hospital-readmissions-reduction-program-supplemental-data-file.zip" % y))); n = 0
        for i in sorted(i for i in z.namelist() if i.lower().endswith((".txt", ".csv"))):
            H = None
            for r in csv.reader(io.StringIO(z.read(i).decode("cp1252", "replace")), delimiter="," if i.lower().endswith("csv") else "\t"):
                r = [re.sub(r"\s+", " ", x).strip() for x in r]
                if r and r[0].lower() == "hospital ccn" and any(x.lower() == "err for ami" for x in r): H = [x.lower() for x in r]
                elif H and re.fullmatch(r"\d{5,6}", r[0]): n += 1; yield {"year": y, "ccn": r[0].zfill(6), "cells": json.dumps({k: v for k, v in zip(H, r) if k and v not in ("", ".")})}
        assert n > 2000, (y, n)

API = "https://data.cms.gov/data-api/v1/dataset/"
PBJ = {"6e5d5e28-66fd-41bc-a36c-db54dcbffd3e": ["20260114", "20260221"], "7e0d53ba-8f02-4c66-98a5-14a1c997c50d": ["20260415", "20260613"]}
@source("cms-nursing-home-staffing", S, CMS, GOV, CMS_T, "https://data.cms.gov/quality-of-care/payroll-based-journal-daily-nurse-staffing", note="Payroll Based Journal, all homes on four days of 2026.")
def _(get):
    for d, days in PBJ.items():
        for day in days:
            for o in range(0, 20000, 5000):
                R = get.json(API + d + "/data?size=5000&offset=%d&filter[WorkDate]=%s" % (o, day))
                for x in R: yield {k: x[k] for k in ("PROVNUM", "STATE", "CY_Qtr", "WorkDate", "MDScensus", "Hrs_RNDON", "Hrs_RNadmin", "Hrs_RN", "Hrs_LPNadmin", "Hrs_LPN", "Hrs_CNA", "Hrs_NAtrn", "Hrs_MedAide")}
                if len(R) < 5000: break

CR = {2017: "2026-09/e708feb7-2645-4e94-8e97-7780f93d41a0", 2018: "2026-09/e26efb20-0229-4b2a-861f-0552d9260bab", 2019: "2026-09/93e2ef4e-7e38-41b8-b858-6434061194fb", 2020: "2026-09/3751e76b-c99e-48d0-b1e5-0706d9eeaf4d", 2021: "2026-10/8b21076c-309e-4eff-a3fe-bd11dff527ca", 2022: "2026-10/1be4ec08-6d9d-4e05-b871-c4d74fe81089", 2023: "2026-10/e48e1326-aeeb-4ad4-acf6-a506871b6d20", 2024: "2026-10/46b1f5a0-a9dd-4431-beee-2ee7194b4135"}
KEEP = re.compile(r"^(rpt_rec_num|Provider CCN|State Code|Rural Versus Urban|CCN Facility Type|Fiscal Year (Begin|End) Date|Total (Days|Bed Days|Discharges).*|Number of Beds.*|Hospital (Total|Number).*|Total .*(Assets|Liabilities|Fund Balances)|.*Total Charges|Total Patient Revenue|Net Patient Revenue|Inpatient Revenue|Outpatient Revenue|Less .*|Net Income.*|Total (Other )?(Income|Expenses|Other Expenses)|Total Other Income)$")
@source("cms-hospital-cost-reports", S, CMS, GOV, CMS_T, "https://data.cms.gov/provider-compliance/cost-report/hospital-provider-cost-report", note="Beds, days, discharges, balance sheet and income of hospitals as filed. Names and addresses are left out.")
def _(get):
    for y, u in CR.items():
        with open(get.file("https://data.cms.gov/sites/default/files/%s/CostReport_%d_Final.csv" % (u, y)), encoding="cp1252", errors="replace", newline="") as f:
            for r in csv.DictReader(f): yield {"file_year": y, **{k: v for k, v in r.items() if k and KEEP.match(k)}}

# California, UK, New York, Toronto and CDC
CHHS = "https://data.chhs.ca.gov/dataset/1e1e2904-1bfb-448c-97e1-cf3e228c9159/resource/"; CA_HOME = "https://data.ca.gov/dataset/adcfa79b-d17a-4a06-9597-76c0a1a89ba9"
CA = "California Department of Public Health"; CA_L = "CC BY (as listed in the state catalogue data.ca.gov)"; CA_T = "http://www.opendefinition.org/licenses/cc-by"
def xlsx(p, sheet=1):
    """Rows of a worksheet as lists of text. Dates stay serial numbers."""
    z = zipfile.ZipFile(p); N = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"; ss = []
    for _, e in ET.iterparse(z.open("xl/sharedStrings.xml")):
        if e.tag == N + "si": ss.append("".join(t.text or "" for t in e.iter(N + "t"))); e.clear()
    for _, e in ET.iterparse(z.open("xl/worksheets/sheet%d.xml" % sheet)):
        if e.tag != N + "row": continue
        d = {}
        for c in e.iter(N + "c"):
            v = c.find(N + "v"); i = 0
            for ch in re.sub(r"\d", "", c.get("r")): i = i * 26 + ord(ch) - 64
            if v is not None: d[i - 1] = ss[int(v.text)] if c.get("t") == "s" else v.text
        yield [d.get(i, "").strip() for i in range(max(d, default=-1) + 1)]; e.clear()
serial = lambda x: str(dt.date(1899, 12, 30) + dt.timedelta(int(float(x)))) if re.fullmatch(r"\d{5}(\.\d+)?", x or "") else ""
@source("cdph-enforcement-actions", S, CA, CA_L, CA_T, CA_HOME, note="Penalties and citations of health facilities, 1998 to 2024. Facility names are left out.")
def _(get):
    get.pause = 10; H = None
    for r in xlsx(get.file(CHHS + "7c885969-3349-427f-8696-fba4374cd7f8/download/sea_final_20240730.xlsx")):
        if H is None: H = r; continue
        d = dict(zip(H, r + [""] * len(H))); yield {k: serial(v) if k.endswith("_DATE") else v for k, v in d.items() if k not in ("FACILITY_NAME", "DISTRICT_OFFICE", "INTAKEID_ALL", "PRIORITY_ALL")}
@source("cdph-citation-narratives", S, CA, CA_L, CA_T, CA_HOME, note="Inspectors' narratives of citations of long-term care facilities, 2012 to 2017. The publisher names residents and staff by number or letter only. Narratives of sexual abuse are not kept.")
def _(get):
    get.pause = 10; csv.field_size_limit(10 ** 8)
    with open(get.file(CHHS + "cf865dab-bbf6-4cd7-b6bf-952669ace9fb/download/ltccitationnarratives19982017.csv"), encoding="cp1252", errors="replace", newline="") as f:
        for r in csv.DictReader(f):
            if not re.search(r"(?i)sexual|\brape|genital|molest|penis|vagina|breast", r["NARRATIVE"]): yield {"penalty": r["PENALTY_NUMBER"], "facility": r["FACID"], "class": r["CLASS_ASSESSED_INITIAL"].strip(), "issued": dt.datetime.strptime(r["PENALTY_ISSUE_DATE"], "%d-%b-%y").strftime("%Y-%m-%d"), "text": r["NARRATIVE"]}

CI_HOME = "https://www.careinspectorate.scot/resources-data/data-and-statistics/datastore"; CI = "https://ci-web-media-production-bucket.s3.eu-west-2.amazonaws.com/assets/"
@source("care-inspectorate-services", S, "Care Inspectorate (Scotland)", OGL, CI_HOME, CI_HOME, note="Yearly snapshots of care homes, care at home, housing support and nurse agencies. Childcare and children's services, and the names, addresses, managers and contact details of all services, are left out.")
def _(get):
    for d in ("180331", "190331", "200331", "210322", "220331", "230331", "240331", "250331", "260331", "261130"):
        with open(get.file(CI + ("" if d == "250331" else "resources/datastore/") + d + "datastoreexternal.csv"), encoding="cp1252", errors="replace", newline="") as f:
            for r in csv.DictReader(f):
                if r["CareService"] not in ("Care Home Service", "Support Service", "Housing Support Service", "Nurse Agency") or re.search(r"(?i)child|young", " ".join(r.get(k) or "" for k in ("Subtype", "Client_group", "CareHome_Main_Area_of_Care"))): continue
                g = {k: r.get(v[0]) or r.get(v[1]) or "" for k, v in {"care": ("Quality_of_Care_and_Support", "KQ_Support_Wellbeing"), "setting": ("Quality_of_Environment", "KQ_Setting"), "staff": ("Quality_of_Staffing", "KQ_Staff_Team"), "lead": ("Quality_of_Mgmt_and_Lship", "KQ_Leadership")}.items()}
                g["planning"] = r.get("KQ_Care_and_Support_Planning") or ""; num = lambda p: next(("%s" % r[k] for k in reversed(list(r)) if k and re.match(p, k)), "")
                yield {"snapshot": "20%s-%s-%s" % (d[:2], d[2:4], d[4:]), "id": r["CSNumber"], "service": r["CareService"], "subtype": r["Subtype"], "sector": r.get("ServiceType") or "", "council_run": r.get("Provided_by_Local_Authority") or "", "status": r["ServiceStatus"], "registered": r["Date_Reg"] or r["DateReg"], "beds": r["TotalBeds"], "places": r["Registered_Places"], "staff_count": r["NumberStaff"], "area_of_care": r["CareHome_Main_Area_of_Care"], "clients": r["Client_group"], "health_board": r["Health_Board_Name"],
                       "graded": r["Publication_of_Latest_Grading"], "min_grade": r["MinGrade"], "max_grade": r["MaxGrade"], **{"g_" + k: v for k, v in g.items()}, "complaints": num(r"(?i)compl.*upheld"), "enforcements": num(r"(?i)enforcements_issued"), "requirements": num(r"(?i)count any reqs"), "last_inspection": r["Last_inspection_Date"]}

EMS = "https://data.cityofnewyork.us/"; EMS_HOME = EMS + "Public-Safety/EMS-Incident-Dispatch-Data/76xm-jjuj"
@source("fdny-ambulance-calls", S, "Fire Department of the City of New York", "NYC Open Data: no licence requirement or restriction on use (NYC Administrative Code 23-502(d))", "https://opendata.cityofnewyork.us/overview/", EMS_HOME, note="All ambulance calls of one day in every second month, January 2022 to September 2026. Calls about sexual assault and child abuse are left out. The city publishes no patient data and no exact place.")
def _(get):
    get.pause = 1; names = {r[0]: r[1] for r in xlsx(get.file(EMS + "api/views/76xm-jjuj/files/1f3c87df-ffa3-4bda-a63c-45aeac003a26?download=true", "codes.xlsx"), 3) if len(r) > 1}
    cols = "incident_id,incident_datetime,initial_call_type,initial_severity_level_code,final_call_type,final_severity_level_code,dispatch_response_seconds_qy,first_on_scene_datetime,first_to_hosp_datetime,incident_close_datetime,held_indicator,incident_disposition_code,borough,special_event_indicator,standby_indicator,transfer_indicator,reopen_indicator"
    for i, (y, m) in enumerate((y, m) for y in range(2022, 2027) for m in range(1, 13, 2) if (y, m) <= (2026, 9)):
        a = dt.date(y, m, 3 + i % 25); b = a + dt.timedelta(1)
        for x in get.json(EMS + "resource/76xm-jjuj.json?$select=%s&$where=incident_datetime%%3E='%s'%%20and%%20incident_datetime%%3C'%s'&$order=incident_id&$limit=12000" % (cols, a, b)):
            if x.get("initial_call_type") in ("RAPE", "SAFE", "CHILDA") or x.get("final_call_type") in ("RAPE", "SAFE", "CHILDA"): continue
            yield {**{k: x.get(k, "") for k in cols.split(",")}, "initial_name": names.get(x.get("initial_call_type"), ""), "final_name": names.get(x.get("final_call_type"), "")}

NYS = "https://health.data.ny.gov/"; SP_HOME = NYS + "d/sf4k-39ay"
@source("nysdoh-hospital-discharges", S, "New York State Department of Health", "OPEN-NY terms of use: free reuse, no attribution required", "https://data.ny.gov/download/77gx-ii52/application/pdf", SP_HOME, note="SPARCS de-identified discharges of 2024, a spread sample of pages. The publisher removed all identifiers. Patients under 18, race, ethnicity, zip code and all classes made with the proprietary APR grouper are left out.")
def _(get):
    get.pause = 1; cols = "permanent_facility_id,health_service_area,age_group,gender,length_of_stay,type_of_admission,patient_disposition,discharge_year,ccsr_diagnosis_code,ccsr_diagnosis_description,ccsr_procedure_code,ccsr_procedure_description,payment_typology_1,emergency_department_indicator,total_charges"
    for i in range(48):
        for x in get.json(NYS + "resource/sf4k-39ay.json?$select=:*,%s&$order=:id&$limit=1500&$offset=%d" % (cols, i * 45000)):
            if x.get("permanent_facility_id") and not str(x.get("age_group") or "0").startswith("0"): yield {"row_id": x[":id"], **{k: x.get(k, "") for k in cols.split(",")}}

@source("cdc-outbreaks", S, "Centers for Disease Control and Prevention", "US public domain (US government work)", "https://www.usa.gov/government-works", "https://data.cdc.gov/d/5xkq-dg7x", note="National Outbreak Reporting System, all public records.")
def _(get):
    get.pause = 1
    for o in range(0, 200000, 50000):
        R = get.json("https://data.cdc.gov/resource/5xkq-dg7x.json?$select=:*,*&$order=:id&$limit=50000&$offset=%d" % o)
        for x in R: yield {"row_id": x[":id"], **{k: x.get(k, "") for k in "year month state primary_mode etiology etiology_status serotype_or_genotype setting illnesses hospitalizations info_on_hospitalizations deaths info_on_deaths food_vehicle food_contaminated_ingredient ifsac_category water_exposure water_type animal_type".split()}}
        if len(R) < 50000: break

TO = "https://ckan0.cf.opendata.inter.prod-toronto.ca/"; TO_HOME = "https://open.toronto.ca/dataset/outbreaks-in-toronto-healthcare-institutions/"
@source("toronto-institution-outbreaks", S, "Toronto Public Health", "Open Government Licence - Toronto", "https://open.toronto.ca/open-data-licence/", TO_HOME, note="Respiratory and gastrointestinal outbreaks in hospitals, long-term care and retirement homes. Names and addresses of institutions are left out.")
def _(get):
    for r in get.json(TO + "api/3/action/package_show?id=outbreaks-in-toronto-healthcare-institutions")["result"]["resources"]:
        if r["format"] != "CSV" or not re.search(r"20\d\d\.csv$", r["url"]): continue
        with open(get.file(r["url"]), encoding="utf-8-sig", errors="replace", newline="") as f:
            for i, x in enumerate(csv.DictReader(f)):
                x = {re.sub(r"[^a-z0-9]+", "_", (k or "").lower()).strip("_"): (v or "").strip() if isinstance(v, str) else "" for k, v in x.items()}; site = x.get("institution_name", "") + x.get("institution_address", "")
                yield {"file": r["url"].split("/")[-1], "row": i, "site": "%012x" % (h("site", re.sub(r"\W+", "", site.lower()[:24])) & 0xffffffffffff), **{k: v for k, v in x.items() if k not in ("institution_name", "institution_address")}}

# ------------------------------------------------------------------ medical coding
STOP = set("of the and or with without in due to by for unspecified other specified not elsewhere classified a an as nos nec on from at part site type initial subsequent encounter sequela".split())
toks = lambda s: {w for w in re.findall(r"[a-z]{3,}", s.lower()) if w not in STOP}
took = lambda y: "%d-10-01" % (y - 1)     # fiscal year -> the day its codes took effect
VAGUE = re.compile(r"(?i)\bunspecified\b|\bother\b|\bNOS\b|\bNEC\b")
def codes(billable=False): return {x["code"]: x for x in rows("select * from {cms-icd-10-cm-codes} %s order by code" % ("where billable" if billable else ""))}
def few(xs, key, n, tag):
    """At most n rows per key, chosen by hash, so that long runs of injury codes do not fill a family."""
    got = Counter()
    for x in sorted(xs, key=lambda x: h(tag, x["code"])):
        if got[key(x)] < n: got[key(x)] += 1; yield x

@family("diagnosis_code_lookup", "medical-coding", "choice", "publisher_field", "match", "Which diagnosis code does the official alphabetical index of ICD-10-CM give for this entry?", {},
        "The code printed next to the entry in the index. Wrong options are codes of the same category or codes with similar names. Codes that contain the right code, or are contained in it, are never offered.", ["cms-icd-10-cm-index", "cms-icd-10-cm-codes"], decision="Turn a documented diagnosis into a code")
def _():
    T = codes(); idx = defaultdict(list); cat = defaultdict(list)
    for c, x in T.items():
        if len(c) > 3: cat[c[:3]].append(c)
        for w in toks(x["name"]): idx[w].append(c)
    E = defaultdict(set); R = list(rows("select * from {cms-icd-10-cm-index} order by path, code"))
    for x in R: E[tuple(x["path"])].add(x["code"])
    for x in R:
        c = x["code"].rstrip("-").replace(".", ""); p = x["path"]
        if x["manif"] or c not in T or len(E[tuple(p)]) > 1 or T[c]["billable"] == x["code"].endswith("-"): continue
        r = rng("dx-index", *p); show = lambda k: "%s%s %s" % (dot(k), "" if T[k]["billable"] else "-", T[k]["name"]); kin = lambda k: k.startswith(c) or c.startswith(k)
        w = toks(" ".join(p)); ok = lambda k: not kin(k) and T[k]["billable"] == T[c]["billable"] and T[k]["name"] != T[c]["name"] and not (k[:3] == c[:3] and VAGUE.search(T[k]["name"]))
        near = sorted((k for k in cat[c[:3]] if ok(k)), key=lambda k: (-len(toks(T[k]["name"]) & w), abs(len(k) - len(c)), h(*p, k)))[:8]; far = set()
        for a in sorted((a for a in w if a in idx), key=lambda a: (len(idx[a]), a))[:4]: far |= set(idx[a] if len(idx[a]) < 60 else r.sample(idx[a], 60))
        far = sorted((k for k in far if ok(k) and k[:3] != c[:3]), key=lambda k: (-len(toks(T[k]["name"]) & w) / (len(toks(T[k]["name"]) | w) or 1), k))[:4]
        r.shuffle(near); k = near[:3 if len(far) > 1 else 4]; k += far[:4 - len(k)]
        if len(k) < 4: continue
        o, l = lettered(r, show(c), [show(a) for a in k])
        yield Cand("icd-index:" + p[0], "Index entry\n" + "\n".join("%s%s" % ("  " * i, t) for i, t in enumerate(p)), l, o, " > ".join(p), ICD_HOME, {"index_code": x["code"]}, date=took(T[c]["year"]))

@family("diagnosis_severity_level", "medical-coding", "score", "publisher_field", "classify", "Medicare pays hospitals more when a patient has a serious second diagnosis. Which level does Medicare give this diagnosis code when it is a secondary diagnosis?",
        {"none": "No complication or comorbidity", "CC": "Complication or comorbidity (CC)", "MCC": "Major complication or comorbidity (MCC)"},
        "The level in appendix C of the MS-DRG definitions, version 44. The level is not shown. Codes whose level depends on whether the patient died are left out.", ["cms-ms-drg-diagnoses", "cms-icd-10-cm-codes"], decision="Decide whether a second diagnosis raises the payment")
def _():
    T = codes(True); R = [x for x in rows("select * from {cms-ms-drg-diagnoses} order by code") if x["code"] in T and not x["special"]]
    for x in few(R, lambda x: x["code"][:3] + x["level"], 14, "level"):
        c = x["code"]; yield Cand("icd:" + c[:3], "%s %s" % (dot(c), T[c]["name"]), x["level"], None, c, DRG_HOME, {"level": x["level"]}, date=took(T[c]["year"]))

MDC = {"01": "nervous", "02": "eye", "03": "ear_nose_mouth", "04": "respiratory", "05": "circulatory", "06": "digestive", "07": "liver_pancreas", "08": "musculoskeletal", "09": "skin_breast", "10": "endocrine", "11": "kidney_urinary", "12": "male_reproductive", "13": "female_reproductive", "14": "pregnancy", "15": "newborn", "16": "blood_immune", "17": "blood_cancers", "18": "infectious", "19": "mental", "20": "substance_use", "21": "injury_poisoning", "22": "burns", "23": "health_status"}
MDC_T = {"nervous": "Nervous system", "eye": "Eye", "ear_nose_mouth": "Ear, nose, mouth and throat", "respiratory": "Respiratory system", "circulatory": "Circulatory system", "digestive": "Digestive system", "liver_pancreas": "Hepatobiliary system and pancreas", "musculoskeletal": "Musculoskeletal system and connective tissue", "skin_breast": "Skin, subcutaneous tissue and breast", "endocrine": "Endocrine, nutritional and metabolic diseases", "kidney_urinary": "Kidney and urinary tract", "male_reproductive": "Male reproductive system", "female_reproductive": "Female reproductive system", "pregnancy": "Pregnancy, childbirth and the puerperium", "newborn": "Newborns and other neonates with conditions originating in the perinatal period", "blood_immune": "Blood, blood-forming organs and immunological disorders", "blood_cancers": "Myeloproliferative diseases and poorly differentiated neoplasms", "infectious": "Infectious and parasitic diseases, systemic or unspecified sites", "mental": "Mental diseases and disorders", "substance_use": "Alcohol/drug use and alcohol/drug induced organic mental disorders", "injury_poisoning": "Injuries, poisonings and toxic effects of drugs", "burns": "Burns", "health_status": "Factors influencing health status and other contacts with health services"}
@family("diagnosis_payment_category", "medical-coding", "choice", "publisher_field", "classify", "Medicare sorts every hospital stay by its principal diagnosis into a major diagnostic category. Which category does this principal diagnosis belong to?", MDC_T,
        "The category in appendix B of the MS-DRG definitions, version 44. The code is not shown. The categories for multiple serious injuries and for HIV, which need more than one diagnosis, are not used, and codes with two other categories are left out.", ["cms-ms-drg-diagnoses", "cms-icd-10-cm-codes"], decision="Sort a hospital stay into its payment category")
def _():
    T = codes(True); R = []
    for x in rows("select * from {cms-ms-drg-diagnoses} order by code"):
        m = set(x["mdc"]) - {"24", "25"}
        if x["code"] in T and len(m) == 1 and (k := MDC.get(next(iter(m)))): R.append({**x, "k": k})
    for x in few(R, lambda x: x["code"][:3], 16, "mdc"):
        c = x["code"]; yield Cand("icd:" + c[:3], T[c]["name"], x["k"], None, c, DRG_HOME, {"code": c, "mdc": x["mdc"]}, date=took(T[c]["year"]))

def edits():
    L = defaultdict(set)
    for x in rows("select * from {cms-medicare-code-edits}"): L[x["code"]].add(x["list"])
    return L
@family("principal_diagnosis_edit", "medical-coding", "choice", "publisher_field", "classify", "A hospital puts this diagnosis first on a Medicare inpatient claim, as the principal diagnosis. What does Medicare's claim editor do?",
        {"accept": "Accepts it as principal diagnosis", "external_cause": "Rejects it: the code says what caused an injury, not the injury", "manifestation": "Rejects it: the code is a manifestation of an underlying disease, and the disease must come first", "unacceptable": "Rejects it: not a manifestation code, but it describes a circumstance or a status, or a condition whose cause must be coded first"},
        "The lists in the Definitions of Medicare Code Edits, version 44: manifestation codes, unacceptable principal diagnoses, and the external cause codes (V, W, X, Y). A code on none of the lists is accepted. Symptoms, statuses and other codes that are easy to mistake are taken more often than others. The code is not shown.", ["cms-medicare-code-edits", "cms-icd-10-cm-codes"], decision="Catch a claim that will be returned for its first diagnosis")
def _():
    T = codes(True); L = edits(); R = []; got = Counter()
    for c, x in T.items():
        k = "external_cause" if c[0] in "VWXY" else "manifestation" if "6" in L[c] else "unacceptable" if "9" in L[c] else None if "8" in L[c] else "accept"
        if k: R.append({**x, "k": k})
    for x in few(R, lambda x: (x["code"][:3], x["k"]), 60, "pdx"):
        c = x["code"]; g = {"accept": 60 if c[0] in "RZ" else 2, "external_cause": 3}.get(x["k"], 60); got[c[:3], x["k"]] += 1
        if got[c[:3], x["k"]] <= g: yield Cand("icd:" + c[:3], T[c]["name"], x["k"], None, c, DRG_HOME, {"code": c, "lists": sorted(L[c])}, date=took(x["year"]))

AGES = {"4A": (0, 0), "4B": (0, 17), "4C": (9, 64), "4D": (15, 124)}
@family("diagnosis_age_conflict", "medical-coding", "noul", "publisher_field", "classify", "Medicare's claim editor keeps four lists of diagnoses that fit only one age group: newborn (age 0 only), pediatric (0 to 17), maternity (9 to 64) and adult (15 to 124). All other diagnoses fit any age. Does the editor flag this pair of diagnosis and age as a conflict?", {"yes": "Yes, the age is outside the range of the diagnosis's list", "no": "No conflict"},
        "The age lists in the Definitions of Medicare Code Edits, version 44. The diagnoses and the lists are Medicare's; code chose the ages, and gave diagnoses on no list an age at which they are seen. The list a diagnosis is on is not shown.", ["cms-medicare-code-edits", "cms-icd-10-cm-codes"], decision="Catch a wrong age or a wrong diagnosis on a claim")
def _():
    T = codes(True); L = edits(); on = [T[c] for c in L if c in T and L[c] & set(AGES)]; w = re.compile(r"(?i)newborn|infan|child|juvenile|neonat|birth|congenital|pregnan|matern|adult|senile|age|menopaus|prostat|elder|perinat|fetal|fetus|puerper|obstetric|deliver")
    off = [x for c, x in T.items() if not L[c] & set(AGES) and c[0] not in "PQOVWXYZ" and not w.search(x["name"])]
    for x in [*few(on, lambda x: x["code"][:3], 40, "age"), *list(few(off, lambda x: x["code"][:3], 3, "age"))[:2600]]:
        c = x["code"]; k = sorted(L[c] & set(AGES)); r = rng("age", c)
        if len(k) > 1: continue
        lo, hi = AGES[k[0]] if k else (0, 124); bad = [a for a in range(0, 96) if not lo <= a <= hi]
        for j in range(3 if k and k[0] in ("4A", "4B") else 1):
            conflict = bool(k) and r.random() < .66; a = r.choice(bad) if conflict else r.choice([a for a in range(max(lo, 0), min(hi, 95) + 1)]) if k else r.choice([1, 3, 7, 11, 14, 16, 22, 35, 48, 61, 70, 82] if c[0] in "ABHJLRST" else [22, 29, 35, 41, 48, 56, 61, 70])
            yield Cand("icd:" + c[:3], "Diagnosis: %s\nAge of the patient: %d" % (x["name"], a), "yes" if conflict else "no", None, "%s@%d" % (c, a), DRG_HOME, {"code": c, "list": k, "age": a}, date=took(x["year"]))

REF = re.compile(r"\(([A-Z]\d\w(?:\.\w*)?-?(?:\s*(?:,|and|-|to)\s*[A-Z]\d\w(?:\.\w*)?-?)*)\)$")
def refs(note):
    """'(K35-K38, O00.1-)' -> [(K35, K38), (O001, O001)]; None when the codes cannot be read exactly."""
    m = REF.search(note)
    if not m or "(" in note[:m.start()] and re.search(r"[A-Z]\d\d", note[:m.start()]): return None
    return [((z := [y.strip().rstrip("-").replace(".", "") for y in re.split(r"(?<=[\w])-(?=[A-Z]\d)|\bto\b", p)])[0], z[-1]) for p in re.split(r",|\band\b", m[1]) if p.strip()]
within = lambda c, rs: any(a <= c[:len(a)] and c[:len(b)] <= b for a, b in rs)
@family("diagnosis_codes_together", "medical-coding", "choice", "injected_error", "read", "A coder wants to put both codes on one record. What do the notes shown say about the pair? An Excludes1 note means the two are not coded together (leave aside the exception for unrelated conditions). An Excludes2 note means the second is not part of the first, so both may be coded.",
        {"not_together": "An Excludes1 note covers the second code: do not code the two together", "both_allowed": "An Excludes2 note covers the second code: both may be coded", "not_stated": "The notes shown do not cover the second code"},
        "The notes of the fiscal year 2027 tabular list, as printed at the first code and at the codes above it. For 'do not cover', code removed the one line that covers the second code; in the other items code removed one line that has nothing to do with it.", ["cms-icd-10-cm-notes", "cms-icd-10-cm-codes"], decision="Check two codes against the notes before a claim goes out")
def _():
    T = codes(); B = [c for c, x in T.items() if x["billable"]]; N = defaultdict(list)
    for x in rows("select * from {cms-icd-10-cm-notes} where kind in ('excludes1','excludes2') order by code, kind, note"): N[x["code"].replace(".", "")].append((x["kind"], x["note"], refs(x["note"])))
    kids = defaultdict(list)
    for c in B:
        for n in range(3, len(c) + 1): kids[c[:n]].append(c)
    for c0, notes in N.items():
        for i, (kind, note, rs) in enumerate(notes):
            if not rs: continue
            r = rng("together", c0, i); A = kids[c0]; near = [b for a, z in rs for b in (B if len(a) != len(z) or a != z else kids[a]) if within(b, [(a, z)])]
            for j in range(3):
                if not A or not near: break
                a, b = r.choice(A), r.choice(near); L = [(k, n, s, a[:m]) for m in range(3, len(a) + 1) for k, n, s in N.get(a[:m], [])]
                hit = [x for x in L if x[2] and within(b, x[2])]
                if any(x[2] is None for x in L) or len(hit) != 1 or len(L) < 3 or a[:3] == b[:3]: continue
                lab = r.choice(["not_stated", "stated"]); gone = hit[0] if lab == "not_stated" else r.choice([x for x in L if x is not hit[0]]); L = [x for x in L if x is not gone]
                out = []
                for u in dict.fromkeys(x[3] for x in L):
                    out.append("Notes at %s %s" % (dot(u), T[u]["name"]))
                    for k in ("excludes1", "excludes2"):
                        g = [x[1] for x in L if x[3] == u and x[0] == k]
                        if g: out.append("%s:\n%s" % (k.capitalize(), "\n".join("- " + z for z in g)))
                s = "First code: %s %s\nSecond code: %s %s\n\n%s" % (dot(a), T[a]["name"], dot(b), T[b]["name"], "\n".join(out))
                if len(s) < 3500: yield Cand("icd:" + c0[:3], s, lab if lab == "not_stated" else {"excludes1": "not_together", "excludes2": "both_allowed"}[hit[0][0]], None, "%s+%s" % (a, b), ICD_HOME, {"note": hit[0][1], "kind": hit[0][0], "removed": gone[1]}, date=took(max(T[a]["year"], T[b]["year"])))

@family("procedure_code_from_table", "medical-coding", "choice", "publisher_field", "read", "Which code does this row of the ICD-10-PCS table build for the procedure named above it?", {},
        "The code whose official title is the procedure named. The wrong options are other valid codes from the same row of the table, which differ in one or two characters. Code shows one row of the table.", ["cms-icd-10-pcs"], decision="Build a procedure code from the operation performed")
def _():
    P = {x["id"]: x["title"] for x in rows("select id, title from {cms-icd-10-pcs} where kind='code'")}
    for t in rows("select * from {cms-icd-10-pcs} where kind='table' order by id"):
        for i, row in enumerate(json.loads(t["body"])):
            r = rng("pcs", t["id"], i); ax = [a for _, a in row]
            if len(ax) != 4: continue
            s = "%s\nCodes begin with %s\n%s" % (t["title"], t["id"], "\n".join("Character %d, %s: %s" % (4 + n, ti, "; ".join("%s = %s" % tuple(l) for l in a)) for n, (ti, a) in enumerate(row)))
            wide = [n for n in range(4) if len(ax[n]) > 1]
            if len(wide) < 2 or len(s) > 2600: continue
            for j in range(min(60, len(ax[0]) * len(ax[1]) * 2)):
                p, q = r.sample(wide, 2); base = [r.choice(a)[0] for a in ax]; u, v = [l[0] for l in r.sample(ax[p], 2)], [l[0] for l in r.sample(ax[q], min(len(ax[q]), r.choice([2, 3])))]
                C = []
                for a in u:
                    for b in v: z = list(base); z[p], z[q] = a, b; C.append(t["id"] + "".join(z))
                if any(c not in P for c in C) or len({P[c] for c in C}) < len(C): continue
                c = r.choice(C); o, l = lettered(r, c, [x for x in C if x != c]); yield Cand("pcs:" + t["id"], "Procedure: %s\n\n%s" % (P[c], s), l, o, c, ICD_HOME, {"code": c, "title": P[c]}, date="2026-10-01")

# ------------------------------------------------------------------ hospital payment and reports
@family("transfer_stay_payment", "hospital-payment", "choice", "arithmetic", "compute", "The full payment is the base rate times the weight of the payment group. The patient was transferred, so these rules apply. (1) Sent to another acute hospital: day rate = full payment / geometric mean stay; pay twice the day rate for the first day and once the day rate for every later day. (2) Sent to post-acute care: if the group is on the post-acute list, pay as in rule 1; if the group is also marked special pay, pay half the full payment plus one day rate for the first day, and half the day rate for every later day; if the group is not on the list, pay the full payment. No payment is higher than the full payment. What does Medicare pay, before any adjustment?", {},
        "Computed by code under the rule in the question, which is the transfer rule of 42 CFR 412.4(f). Groups, weights, mean stays and marks are from Table 5 of the yearly payment rule; code chose the base rate, the days and the destination. Wrong options are the amounts that result from a wrong branch of the rule, the other mean stay, or a first day that is not doubled.", ["cms-ms-drg-weights"], numeric=True, decision="Price a hospital stay that ended in a transfer")
def _():
    for x in rows("select * from {cms-ms-drg-weights} order by year, drg"):
        try: w, g, a = float(x["weights"][-1]), float(x["row"][-2]), float(x["row"][-1])
        except ValueError: continue
        if g < 2.2 or w <= 0: continue
        r = rng("transfer", x["year"], x["drg"]); pa, sp = x["post_acute"].lower() == "yes", x["special"].lower() == "yes"
        for d in r.sample(range(1, int(g) + 2), min(7, int(g) + 1)):
            base = r.randrange(5200, 9800, 5); full = base * w; post = r.random() < (.8 if sp else .6 if pa else .2); pd = lambda m: full / m
            normal = lambda m, first=2: min(full, pd(m) * (d - 1 + first)); special = lambda m: min(full, full / 2 + pd(m) + (d - 1) * pd(m) / 2)
            v = full if post and not pa else special(g) if post and sp else normal(g); W = [normal(g), special(g), full, normal(a), special(a), normal(g, 1), pd(g) * (d + 1) if pd(g) * (d + 1) > full else full / 2]; keep = [v]
            for z in r.sample(W, len(W)):
                if all(abs(z - k) > .012 * full for k in keep): keep.append(z)
            if len(keep) < 4: continue
            o, l = lettered(r, money(v), [money(z) for z in keep[1:5]])
            yield Cand("drg:" + x["drg"], "Payment group %s, %s\nWeight: %s\nBase rate of the hospital: %s\nGeometric mean stay: %s days; arithmetic mean stay: %s days\nOn the post-acute list: %s; special pay: %s\nDays in this hospital: %d\nSent to: %s" % (x["drg"], re.sub(r"\b(mcc|cc|ecmo|hiv|o\.r\.|cde|ptca|icd|copd|ami|tia)\b", lambda m: m[0].upper(), x["title"].capitalize()), x["weights"][-1], money(base), x["row"][-2], x["row"][-1], "yes" if pa else "no", "yes" if sp else "no", d, r.choice(["a skilled nursing facility", "a rehabilitation hospital", "home with home health care"]) + " (post-acute care)" if post else "another acute hospital"),
                       l, o, "%s:%s:%d" % (x["year"], x["drg"], d), IPPS_HOME, {"amount": round(v, 2), "full": round(full, 2)}, date="%d-08" % (x["year"] - 1))

MEAS = {"ami": "Heart attack", "copd": "Chronic lung disease (COPD)", "hf": "Heart failure", "pneumonia": "Pneumonia", "cabg": "Bypass surgery", "tha/tka": "Hip or knee replacement"}
def penalties():
    """Hospital -> year -> cells of the readmission file as numbers."""
    out = defaultdict(dict)
    for x in rows("select * from {cms-readmission-penalties} order by ccn, year"):
        c = json.loads(x["cells"]); n = lambda k: float(re.sub("[,%]", "", c[k])) if re.fullmatch(r"[\d.,]+%?", c.get(k) or "") else None; M = {}
        for m in MEAS:
            v = [n(k + m) for k in ("number of eligible discharges for ", "err for ", "peer group median err for ")]
            if None not in v: M[m] = (int(v[0]), v[1], v[2], c.get("penalty indicator for " + m))
        f = n("payment adjustment factor")
        if f and M: out[x["ccn"]][x["year"]] = {"cut": round(100 * (1 - f), 2), "m": M, "group": c.get("peer group assignment")}
    return out
@family("readmission_measures_counted", "hospital-payment", "score", "arithmetic", "compute", "A measure counts against the hospital when it has at least 25 eligible discharges and its readmission ratio is above the median of its peer group. How many measures count against this hospital?",
        {"0": "None", "1": "One", "2": "Two", "3": "Three", "4": "Four", "5": "Five", "6": "Six"},
        "Counted by code under the rule in the question, and equal to the number of penalty flags Medicare published for the hospital. The flags are not shown. The few hospitals where the two differ are left out.", ["cms-readmission-penalties"], numeric=True, decision="Check a hospital's readmission penalty")
def _():
    for ccn, Y in penalties().items():
        for y, d in Y.items():
            k = sum(a >= 25 and b > c for a, b, c, _ in d["m"].values()); p = sum(f == "Y" for *_, f in d["m"].values())
            if k != p or len(d["m"]) < 3: continue
            r = rng("measures", ccn, y); M = list(d["m"]); r.shuffle(M)
            yield Cand("ccn:" + ccn, "Hospital in peer group %s, fiscal year %d\n%s" % (d["group"], y, "\n".join("%s: %s eligible discharges, ratio %.4f, peer median %.4f" % (MEAS[m], num(d["m"][m][0]), *d["m"][m][1:3]) for m in M)), str(k), None, "%s:%d" % (ccn, y), IPPS_HOME + "/hospital-readmissions-reduction-program-hrrp", {"flags": {m: v[3] for m, v in d["m"].items()}}, date="%d-08" % (y - 1))

@family("readmission_penalty_next_year", "hospital-payment", "score", "later_record", "forecast", "Medicare cuts the payments of hospitals with many readmissions, by 0 to 3 percent. Compared with the latest year shown, what is the hospital's cut in the next fiscal year?",
        {"lower": "Lower by more than 0.10 percentage points", "same": "Within 0.10 percentage points", "higher": "Higher by more than 0.10 percentage points"},
        "The payment adjustment factor in Medicare's file for the next fiscal year. Cuts for 2023 and 2024 are not asked for, because Medicare left pneumonia out of the program for 2023 only.", ["cms-readmission-penalties"], numeric=True, decision="Plan a hospital's revenue for next year")
def _():
    for ccn, Y in penalties().items():
        for y in sorted(Y):
            if y - 1 not in Y or y + 1 not in Y or y + 1 in (2023, 2024): continue
            c = Y[y + 1]["cut"] - Y[y]["cut"]; line = lambda t: "Fiscal year %d: cut of %.2f%%\n%s" % (t, Y[t]["cut"], "\n".join("  %s: %s discharges, ratio %.4f, peer median %.4f" % (MEAS[m], num(v[0]), v[1], v[2]) for m, v in Y[t]["m"].items()) + ("\n  Pneumonia: not used for any hospital this year" if t == 2023 else ""))
            yield Cand("ccn:" + ccn, "A ratio above the peer median adds to the cut when the hospital has 25 or more discharges for the measure.\n\n%s\n\n%s" % (line(y - 1), line(y)), "same" if abs(c) < .105 else "higher" if c > 0 else "lower", None, "%s:%d" % (ccn, y), IPPS_HOME + "/hospital-readmissions-reduction-program-hrrp", {"next_year": Y[y + 1]["cut"], "this_year": Y[y]["cut"]}, date="%d-08" % y)

@family("real_hospital_report_error", "hospital-payment", "choice", "arithmetic", "verify", "A hospital filed these figures with Medicare. Three things must hold: total assets equal total liabilities and fund balances (a gap of up to $10 is rounding); inpatient days are not more than bed days available; discharges are not more than inpatient days. Which one is broken?",
        {"none": "None: all three hold", "assets": "The two balance sheet totals differ", "bed_days": "More inpatient days than bed days available", "discharges": "More discharges than inpatient days"},
        "Figures exactly as the hospital filed them in its yearly cost report. The contradictions are in the published file; code found them with the three checks in the question. Reports that break two checks are left out, and a sample of the reports that break none is added.", ["cms-hospital-cost-reports"], numeric=True, balance=4.0, real=True, decision="Accept or reject a filed cost report")
def _():
    K = {"Hospital Number of Beds For Adults & Peds": "Beds", "Hospital Total Bed Days Available For Adults & Peds": "Bed days available", "Hospital Total Days (V + XVIII + XIX + Unknown) For Adults & Peds": "Inpatient days", "Hospital Total Discharges (V + XVIII + XIX + Unknown) For Adults & Peds": "Discharges", "Total Current Assets": "Current assets", "Total Fixed Assets": "Fixed assets", "Total Other Assets": "Other assets", "Total Assets": "Total assets", "Total Liabilities": "Total liabilities", "Total Fund Balances": "Fund balances", "Total Liabilities and Fund Balances": "Total liabilities and fund balances"}
    for x in rows("select * from {cms-hospital-cost-reports}"):
        v = {n: float(x[k]) for k, n in K.items() if x[k] not in (None, "")}
        if not {"Total assets", "Total liabilities and fund balances", "Bed days available", "Inpatient days", "Discharges"} <= set(v) or min(v["Bed days available"], v["Inpatient days"], v["Discharges"]) <= 0: continue
        gap = abs(v["Total assets"] - v["Total liabilities and fund balances"]); bad = [k for k, b in (("assets", gap > 10), ("bed_days", v["Inpatient days"] > v["Bed days available"]), ("discharges", v["Discharges"] > v["Inpatient days"])) if b]
        if len(bad) > 1 or not bad and rng("cost", x["rpt_rec_num"]).random() > .012: continue
        yield Cand("ccn:" + x["Provider CCN"], "Cost report, %s to %s\n%s" % (x["Fiscal Year Begin Date"], x["Fiscal Year End Date"], "\n".join("%s: %s" % (n, money(z) if n[-5:] in ("ssets", "ities", "ances") else num(z)) for n, z in v.items())), bad[0] if bad else "none", None, x["rpt_rec_num"], "https://data.cms.gov/provider-compliance/cost-report/hospital-provider-cost-report", {"broken": bad, "gap": gap}, date="%s-%s-%s" % (x["Fiscal Year End Date"][6:], x["Fiscal Year End Date"][:2], x["Fiscal Year End Date"][3:5]))

# ------------------------------------------------------------------ care homes and inspections
WHO = re.compile(r"(?i)(resident|fm|member|sn|rna|aide|assistant|roommate|patient|client|staff|nurse|lvn|ln|rn|cna|employee|witness|sampled|physician|doctor|md|cn|tag|section|title|cfr|room|f|station)s? ?[#(]?(\d+[A-Z]?(,| and|, and|-|/) ?)*$|\bF\d{3} $|(?-i:\b[A-Z]{1,5}\)?) ?$")
GIVES = re.compile(r"(?i)imminent danger|substantial probability|proximate cause|direct(ly)? (or|and) immediate|direct (or immediate )?relationship|class ?[\"“']?(A|B)\b|citation|immediate jeopardy|serious (physical )?harm would|jointly, separately")
FACTS = re.compile(r"(?i)\b(facility|staff|licensee|it) (had |has )?(failed|violated|did not)|\bfailure\b|based on (an? )?(observation|interview|record|review)")
NAMED = re.compile(r"\b(Mr|Mrs|Ms|Miss|Dr)\.? [A-Z][a-z]+|\b\d{2,5} [A-Z][a-z]+ (Street|St\.|Avenue|Ave|Road|Blvd|Drive|Lane)\b|@")     # narratives with a name, an address or a mailbox are left out
CUTOFF = re.compile(r"The citation narrative for this penalty will not fully display.*?of this citation narrative\W*")
def narratives():
    for x in rows("select * from {cdph-citation-narratives} order by penalty"):
        t = re.sub(r"(?<=[a-z0-9)\"][.?])(?=[A-Z][a-z ])", " ", CUTOFF.sub("", clean(x["text"]).replace("\n", " ")))
        if not NAMED.search(t): yield {**x, "s": [s.strip() for s in re.split(r"(?<=[a-z0-9)%\"][.;?!])\s+(?=[A-Z(\"])", t) if s.strip()]}
@family("citation_class", "care-inspections", "score", "publisher_field", "classify", "California grades citations of nursing homes. Which class did the state give this one?",
        {"B": "Class B: a direct relationship to the health, safety or security of residents, but not class A", "A": "Class A: danger of death or serious harm, or a substantial probability of it", "AA": "Class AA: a class A violation that was a direct cause of a resident's death"},
        "The class the California Department of Public Health first gave the citation. The first 2,600 characters of the inspector's findings are shown, without the rule quoted before them. Every sentence that uses the legal words for a class is cut by code.", ["cdph-citation-narratives"], decision="Rank an inspection finding by how serious it is")
def _():
    for x in narratives():
        i = next((i for i, a in enumerate(x["s"]) if FACTS.search(a)), 0); s = [a for a in x["s"][i:] if not GIVES.search(a)]; t = clean(" ".join(s), 2600)
        if len(t) > 500: yield Cand("fac:" + x["facility"], t, x["class"], None, x["penalty"], CA_HOME, {"class": x["class"], "sentences_cut": len(x["s"]) - i - len(s)}, date=x["issued"])

def odd(s, old, new):
    """True when a changed number gives an impossible or absurd time or date, which would give the answer away without the text."""
    t = any(int(b) > 59 or int(a) > 24 for a, b in re.findall(r"\b(\d{1,2}):(\d\d)\b", s)) or bool(re.search(r"(?i)\b(0|00|1[3-9]|2\d):\d\d ?[ap]\.?m", s)) or any(not 0 < int(a) < 13 or not 0 < int(b) < 32 for a, b in re.findall(r"\b(\d{1,2})/(\d{1,2})/\d", s))
    if re.fullmatch(r"4\d\d\.\d+", old): return True     # a section of the federal rules
    if re.search(r"\b\d{1,2}:\d(?!\d)", s) or any(int(a) > 23 or int(b) > 59 for a, b in re.findall(r"\b(\d\d)(\d\d) ?(?:hours|hrs)", s)) or old[0] == "0" and len(old) > 2: return True
    y = [int(v) for v in re.findall(r"/(\d\d)\b(?!/)", s)] + [int(v) - 2000 for v in re.findall(r"\b(20\d\d)\b", s)]
    t = t or any("/" in w and not re.fullmatch(r"\d{1,2}/\d{1,2}(/(\d\d|\d{4}))?", w) for w in re.findall(r"[\d./]*\d", s)) or bool(re.search(r"(?i)\b(0|1[3-9]|[2-9]\d|\d{3,}) ?[ap]\.? ?m\b", s))
    return t or any(18 < v < 100 for v in y) or bool(re.search(r"\b0\d+(?![:/\d])", s)) or re.fullmatch(r"(19|20)\d\d", old) is not None and abs(VAL(new) - VAL(old)) > 6 or bool(re.search(r"(?:%s) (?:3[2-9]|[4-9]\d|0|\d{3})\b" % "|".join(MON), s))
@family("citation_statement_check", "care-inspections", "noul", "injected_error", "verify", "Does the statement agree with the inspector's text on every number, date and amount?", {"yes": "Every number in the statement has the value the text gives, whatever form it is printed in.", "no": "A number in the statement has a different value from the text."},
        "Half of the statements are a sentence of the state inspector's narrative; in the other half code replaced one number, often with another number from the same text. In both halves code may print numbers and dates in another form. Numbers that stand for a resident, a staff member or a rule are not changed.", ["cdph-citation-narratives"], balance=1.1, decision="Check a sentence of an inspection report against the findings")
def _():
    for x in narratives():
        S, W, n = x["s"], [], 0; cur = []
        for s in S:
            if n + len(s) > 1700 and len(cur) > 3: W.append(cur); cur, n = [], 0
            cur.append(s); n += len(s)
        r = rng("cit", x["penalty"]); r.shuffle(W)
        for i, w in enumerate(W[:7]):
            t = " ".join(w); ok = [s for s in w if 60 < len(s) < 420 and t.count(s[:40]) == 1 and any(not WHO.search(s[:m.start()]) for m in NUM.finditer(s))]
            if not ok or len(t) > 3000: continue
            s = re.sub(r"(?<=[.;:?\"]) ?\(?\w{1,2}[.)]$", "", r.choice(ok)); e = {}; c = s     # without the number of the next list entry
            if r.random() < .5:
                for _ in range(12):
                    z = swap_number(r, s, t)
                    if not z: break
                    k = next((j for j, (a, b) in enumerate(zip(s, z[0])) if a != b), len(s) - 1); m = next((m for m in NUM.finditer(s) if m.start() <= k < m.end()), None)
                    if m and not WHO.search(s[:m.start()]) and not odd(z[0], z[1], z[2]): c, e = z[0], {"published": z[1], "shown": z[2]}; break
                if not e: continue
            yield Cand("fac:" + x["facility"], "TEXT\n%s\n\nSTATEMENT\n%s" % (t, restate(r, c)), "no" if e else "yes", None, "%s#%d" % (x["penalty"], i), CA_HOME, {**e, "sentence": s}, date=x["issued"])

@family("citation_reduced_on_appeal", "care-inspections", "score", "later_record", "forecast", "The facility appealed this penalty. Compared with the amount first assessed, what did it owe in the end?",
        {"less": "Less, or nothing", "same": "The same amount", "more": "More"}, "The final amount due in the state's enforcement file, for closed cases. Why the amount changed is not in the file.", ["cdph-enforcement-actions"], numeric=True, decision="Decide whether an appeal of a penalty is worth it")
def _():
    R = list(rows("select * from {cdph-enforcement-actions} order by PENALTY_ISSUE_DATE, PENALTY_NUMBER")); past = defaultdict(list)
    for x in R:
        d = str(x["PENALTY_ISSUE_DATE"] or ""); a, b = x["TOTAL_AMOUNT_INITIAL"], x["TOTAL_AMOUNT_DUE_FINAL"]; P = [p for p in past[x["FACID"]] if d and p[0] >= str(int(d[:4]) - 3) + d[4:]]; past[x["FACID"]].append((d, x["CLASS_ASSESSED_INITIAL"]))
        if x["APPEALED"] != "Yes" or x["DISPOSITION"] != "Closed" or a in (None, "", "0") or b in (None, "") or not d: continue
        a, b = float(a), float(b); ks = Counter(k or "other" for _, k in P)
        yield Cand("fac:" + x["FACID"], "\n".join(z for z in ("Facility: %s, California" % x["FAC_FDR"], "Penalty: %s" % re.sub(r"\s*\((HSC[^)]*)\)", r" (\1)", x["PENALTY_DETAIL"]), "Subject: %s" % (x["PENALTY_CATEGORY_OTHER"] or x["PENALTY_CATEGORY"]), "Violation: %s to %s" % (x["VIOLATION_FROM_DATE"] or "?", x["VIOLATION_TO_DATE"] or "?"), "Issued: %s" % d, "Amount assessed: %s" % money(a), "Linked to a death: %s" % {"Y": "yes", "N": "no"}.get(x["DEATH_RELATED"], "not recorded"), "Appeal received: %s" % (x["APPEAL_RECEIVED_DATE"] or "not recorded"),
            "Penalties of this facility in the three years before: %s" % (", ".join("%d of class %s" % (n, k) for k, n in sorted(ks.items())) or "none"))), "same" if abs(a - b) < 1 else "more" if b > a else "less", None, x["PENALTY_NUMBER"], CA_HOME, {"final_amount": b, "final_class": x["CLASS_ASSESSED_FINAL"]}, date="2024-07-30")

GR = {"care": "Care and support", "setting": "Setting", "staff": "Staffing", "lead": "Leadership", "planning": "Care planning"}
@family("care_grade_next_inspection", "care-inspections", "score", "later_record", "forecast", "Scotland's inspectors grade care services from 1 (unsatisfactory) to 6 (excellent). Compare the lowest grade in the latest inspection shown with the lowest grade when new grades were next published. What happened?",
        {"lower": "The lowest grade went down", "same": "The lowest grade stayed the same", "higher": "The lowest grade went up"}, "The lowest grade in the first later yearly file of the Care Inspectorate that has a newer grading date. An inspection does not always grade the same themes.", ["care-inspectorate-services"], numeric=True, decision="Choose which care services to inspect first")
def _():
    B = defaultdict(list); g = lambda x: int(x) if x and x.isdigit() and x != "0" else None
    for x in rows("select * from {care-inspectorate-services} order by id, snapshot"):
        if g(x["min_grade"]) and x["graded"] and (not B[x["id"]] or B[x["id"]][-1]["graded"] != x["graded"]): B[x["id"]].append(x)
    when = lambda s: "%s-%s-%s" % (s[6:10], s[3:5], s[:2]) if re.match(r"\d\d/\d\d/\d{4}", s) else s; gs = lambda x: ", ".join("%s %s" % (n.lower(), x["g_" + k]) for k, n in GR.items() if g(x["g_" + k])) or "lowest %s, highest %s" % (x["min_grade"], x["max_grade"])
    for i, L in B.items():
        for j, (a, b) in enumerate(zip(L, L[1:])):
            if when(b["graded"]) <= when(a["graded"]): continue
            p, n = g(a["min_grade"]), g(b["min_grade"]); s = ["%s%s%s" % (a["service"], ", %s" % a["subtype"].lower() if a["subtype"] else "", ", %s" % a["sector"].lower() if a["sector"] else ""), "Places: %s" % a["places"] if a["places"] not in ("", "0") else "", "Staff: %s" % a["staff_count"] if float(a["staff_count"] or 0) >= 1 else "", "Area: %s" % a["health_board"], "Complaints upheld in the year: %s" % a["complaints"] if a["complaints"] else "", "Requirements made in the year: %s" % a["requirements"] if a["requirements"] else ""]
            s += ["Grades published %s: %s" % (when(x["graded"]), gs(x)) for x in L[max(0, j - 2):j + 1]]
            yield Cand("cs:" + i, "\n".join(z for z in s if z), "same" if n == p else "higher" if n > p else "lower", None, "%s:%s" % (i, a["snapshot"]), CI_HOME, {"next_lowest": n, "next_graded": when(b["graded"])}, date=when(b["graded"]))

HRS = {"Hrs_RNDON": "Director of nursing", "Hrs_RNadmin": "Registered nurses with administrative duties", "Hrs_RN": "Registered nurses", "Hrs_LPNadmin": "Licensed practical nurses with administrative duties", "Hrs_LPN": "Licensed practical nurses", "Hrs_CNA": "Certified nurse aides", "Hrs_NAtrn": "Nurse aides in training", "Hrs_MedAide": "Medication aides"}
@family("nursing_hours_standard", "care-inspections", "choice", "arithmetic", "compute", "The rule asks for at least 3.5 nursing hours per resident on the day, counting all staff listed, and at least 2.0 hours per resident from certified nurse aides alone. Does this nursing home meet the rule on this day?",
        {"both_met": "Meets both parts", "total_short": "Fails the total, meets the aide part", "aides_short": "Meets the total, fails the aide part", "both_short": "Fails both parts"},
        "Computed by code from the residents and paid hours the home reported to Medicare, under the rule in the question. Days within 0.01 hours of a limit are left out.", ["cms-nursing-home-staffing"], numeric=True, decision="Flag a nursing home that is short of staff")
def _():
    for x in rows("select * from {cms-nursing-home-staffing} order by PROVNUM, WorkDate"):
        n = int(float(x["MDScensus"] or 0)); v = {k: float(x[k] or 0) for k in HRS}
        if n < 10 or v["Hrs_CNA"] <= 0: continue
        a, c = sum(v.values()) / n, v["Hrs_CNA"] / n
        if abs(a - 3.5) < .01 or abs(c - 2.0) < .01 or not 1.5 < a < 8: continue
        d = str(x["WorkDate"]).replace("-", ""); yield Cand("ccn:" + x["PROVNUM"], "Nursing home in %s, %s\nResidents: %d\nPaid hours on the day\n%s" % (x["STATE"], "%s-%s-%s" % (d[:4], d[4:6], d[6:8]), n, "\n".join("  %s: %s" % (HRS[k], ("%.2f" % z).rstrip("0").rstrip(".")) for k, z in v.items() if z)), {(1, 1): "both_met", (0, 1): "total_short", (1, 0): "aides_short", (0, 0): "both_short"}[int(a > 3.5), int(c > 2.0)], None, "%s:%s" % (x["PROVNUM"], d), "https://data.cms.gov/quality-of-care/payroll-based-journal-daily-nurse-staffing", {"total": round(a, 3), "aides": round(c, 3)}, date="%s-%s-%s" % (d[:4], d[4:6], d[6:8]))

# ------------------------------------------------------------------ emergency and hospital care
OUT = {"82": "transported", "93": "refused", "90": "unfounded", "96": "gone", "91": "corrected", "87": "cancelled", "CANCEL": "cancelled", "83": "dead"}
PRI = "New York City gives every ambulance call a priority from 1 (most urgent) to 8."
def calls():
    for x in rows("select * from {fdny-ambulance-calls} order by incident_id"):
        t = dt.datetime.fromisoformat(str(x["incident_datetime"])[:19]); a, b = x["initial_severity_level_code"], x["final_severity_level_code"]
        if not x["initial_name"] or not a or not b or x["standby_indicator"] == "Y": continue
        yield x, "%s, %s\n%s\nCall type at the start: %s (code %s)\nPriority at the start: %s%s%s" % (t.strftime("%A"), t.strftime("%Y-%m-%d %H:%M"), x["borough"].title(), x["initial_name"], x["initial_call_type"], a, "\nHeld until an ambulance was free" if x["held_indicator"] == "Y" else "", "\nCase reopened" if x["reopen_indicator"] == "Y" else ""), int(a), int(b), str(t.date())
@family("ambulance_call_outcome", "acute-care", "choice", "later_record", "forecast", PRI + " This is what was known when the call came in. How did the call end?",
        {"transported": "Patient taken to hospital", "refused": "Patient refused medical aid", "unfounded": "Unfounded: no patient or no emergency", "gone": "Patient gone when the ambulance came", "corrected": "Condition corrected, no transport", "cancelled": "Call cancelled", "dead": "Patient pronounced dead"},
        "The disposition code the Fire Department recorded when the call was closed. The final call type, the final priority and all later times are not shown.", ["fdny-ambulance-calls"], numeric=True, decision="Estimate how many calls will need a hospital bed")
def _():
    for x, s, a, b, d in calls():
        if k := OUT.get(x["incident_disposition_code"]): yield Cand("call:" + x["incident_id"], s, k, None, x["incident_id"], EMS_HOME, {"disposition": x["incident_disposition_code"]}, date=d)
DEST = {"Home or Self Care": "home", "Home w/ Home Health Services": "home_care", "Skilled Nursing Home": "nursing_home", "Inpatient Rehabilitation Facility": "rehabilitation", "Short-term Hospital": "other_hospital", "Hospice - Medical Facility": "hospice", "Hospice - Home": "hospice", "Expired": "died", "Left Against Medical Advice": "left_against_advice"}
@family("hospital_discharge_destination", "acute-care", "choice", "publisher_field", "forecast", "How did this hospital stay end?",
        {"home": "Home, without services", "home_care": "Home, with home health services", "nursing_home": "Skilled nursing facility", "rehabilitation": "Inpatient rehabilitation facility", "other_hospital": "Another short-term hospital", "hospice": "Hospice, at home or in a facility", "died": "The patient died in hospital", "left_against_advice": "The patient left against medical advice"},
        "The patient disposition in New York State's de-identified discharge file. The other fields of the same record are shown, except the disposition.", ["nysdoh-hospital-discharges"], numeric=True, decision="Plan beds and services after a hospital stay")
def _():
    for x in rows("select * from {nysdoh-hospital-discharges} order by row_id"):
        if not (k := DEST.get(x["patient_disposition"])): continue
        c = lambda s: s.capitalize() if s and s.isupper() else s
        yield Cand("fac:" + x["permanent_facility_id"], "\n".join(z for z in ("Patient: %s, aged %s" % ({"F": "woman", "M": "man"}.get(x["gender"], "sex not recorded"), x["age_group"].lower().replace("-", " to ")), "Admission: %s%s" % (x["type_of_admission"].lower(), ", through the emergency department" if x["emergency_department_indicator"] == "Y" else ""), "Main diagnosis: %s" % c(x["ccsr_diagnosis_description"]), "Main procedure: %s" % c(x["ccsr_procedure_description"]) if x["ccsr_procedure_description"] else "No procedure recorded", "Days in hospital: %s" % x["length_of_stay"], "Total charges: %s" % money(x["total_charges"] or 0), "Main payer: %s" % x["payment_typology_1"], "Area: %s" % x["health_service_area"]) if z), k, None, x["row_id"], SP_HOME, {"disposition": x["patient_disposition"]}, date=str(x["discharge_year"]))

# ------------------------------------------------------------------ outbreaks
AG = [("norovirus", "Norovirus", "Norovirus"), ("salmonella", "Salmonella", "Salmonella"), ("stec", "Escherichia coli, Shiga", "Shiga toxin-producing E. coli"), ("shigella", "Shigella", "Shigella"), ("campylobacter", "Campylobacter", "Campylobacter"), ("cryptosporidium", "Cryptosporidium", "Cryptosporidium"), ("giardia", "Giardia", "Giardia"), ("cyclospora", "Cyclospora", "Cyclospora"), ("legionella", "Legionella", "Legionella"), ("pseudomonas", "Pseudomonas", "Pseudomonas"), ("clostridium_perfringens", "Clostridium perfringens", "Clostridium perfringens"), ("botulism", "Clostridium botulinum", "Clostridium botulinum (botulism)"), ("staphylococcus", "Staphylococcus aureus", "Staphylococcus aureus"), ("bacillus_cereus", "Bacillus cereus", "Bacillus cereus"), ("vibrio", "Vibrio", "Vibrio"), ("listeria", "Listeria", "Listeria"), ("hepatitis_a", "Hepatitis A", "Hepatitis A virus"), ("rotavirus", "Rotavirus", "Rotavirus"), ("scombroid", "Scombroid|Histamine", "Scombroid toxin (histamine)"), ("ciguatera", "Ciguatoxin", "Ciguatoxin")]
@family("outbreak_cause", "public-health", "choice", "publisher_field", "forecast", "Investigators confirmed one cause of this outbreak. Which one?", {k: t for k, _, t in AG},
        "The etiology that state health departments reported to the National Outbreak Reporting System, where it is marked as confirmed and is the only one. Only outbreaks with a known food, water or animal are used. The etiology and the subtype are not shown.", ["cdc-outbreaks"], numeric=True, decision="Choose what to test for first in an outbreak")
def _():
    for x in rows("select * from {cdc-outbreaks} order by row_id"):
        k = next((k for k, p, _ in AG if re.match(p, x["etiology"])), None)
        if not k or x["etiology_status"] != "Confirmed" or ";" in x["etiology"] or not any(x[f] for f in ("food_vehicle", "food_contaminated_ingredient", "water_exposure", "animal_type")): continue
        F = [("Spread", "primary_mode"), ("Setting", "setting"), ("Food", "food_vehicle"), ("Contaminated ingredient", "food_contaminated_ingredient"), ("Food category", "ifsac_category"), ("Water", "water_exposure"), ("Type of water", "water_type"), ("Animal", "animal_type")]; n = lambda a: str(x[a] or "not reported")
        yield Cand("nors:" + x["row_id"], "%s %s, %s\nIll: %s\nTaken to hospital: %s%s\nDied: %s\n%s" % (MON[int(x["month"]) - 1], x["year"], x["state"], n("illnesses"), "not reported" if n("info_on_hospitalizations") == "0" else n("hospitalizations"), " (known for %s of the ill)" % n("info_on_hospitalizations") if n("info_on_hospitalizations") not in ("not reported", "0") else "", n("deaths"), "\n".join("%s: %s" % (t, x[f]) for t, f in F if x[f])), k, None, x["row_id"], "https://data.cdc.gov/d/5xkq-dg7x", {"etiology": x["etiology"], "status": x["etiology_status"]}, date="%s-%02d" % (x["year"], int(x["month"])))

@family("outbreak_over_two_weeks", "public-health", "noul", "later_record", "forecast", "Will this outbreak last longer than two weeks (more than 14 days from its start until it is declared over)?", {"yes": "Yes, more than 14 days", "no": "No, 14 days or fewer"},
        "The date on which Toronto Public Health declared the outbreak over, minus the date it began. Outbreaks that began after September 2026 are left out, because the long ones among them are not over yet.", ["toronto-institution-outbreaks"], numeric=True, decision="Plan staff and visits while a home has an outbreak")
def _():
    SET = {"LTCH": "Long-term care home"}; past = defaultdict(list); R = []
    for x in rows("select * from {toronto-institution-outbreaks}"):
        a, b = str(x["date_outbreak_began"] or "")[:10], str(x["date_declared_over"] or "")[:10]
        if re.fullmatch(r"\d{4}-\d\d-\d\d", a) and re.fullmatch(r"\d{4}-\d\d-\d\d", b) and a <= b and a < "2026-10-01": R.append((a, b, x))
    for a, b, x in sorted(R, key=lambda z: (z[0], z[1], z[2]["file"], z[2]["row"])):
        n = (dt.date.fromisoformat(b) - dt.date.fromisoformat(a)).days; done = [p for p in past[x["site"]] if p[1] < a][-3:]; past[x["site"]].append((a, b, n, x["causative_agent_1"])); c = [z for z in (x["causative_agent_1"], x["causative_agent_2"]) if z and z not in ("Pending", "None", "Unable to identify")]
        yield Cand("site:" + x["site"], "%s, Toronto\nOutbreak began: %s\nKind: %s\nCause: %s\nEarlier outbreaks here: %s" % (SET.get(x["outbreak_setting"], x["outbreak_setting"].replace("Hospital-", "Hospital, ").capitalize()), a, x["type_of_outbreak"].lower(), "; ".join(c) or "not known", "; ".join("%s, %s, %d days" % (p[0], p[3] or "cause not known", p[2]) for p in done) or "none on file"), "yes" if n > 14 else "no", None, "%s:%s" % (x["file"], x["row"]), TO_HOME, {"over": b, "days": n}, date=b)
