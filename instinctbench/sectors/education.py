"""Education: inspecting and planning schools, courses and qualifications, curriculum and marking, college finance and student aid.

Labels come from inspectorates, statistics offices, registers and the Open University's published records, or are computed by code. No pupil or
student is identifiable: school records are about schools, and the one set about learners was de-identified by its publisher, who also blurred
region, age and deprivation. Those fields, gender and disability are not even fetched here.

Fetching the school organisation decisions needs the program pdftotext (Poppler), and the US school files need unzip. Building needs neither."""
import csv, datetime as dt, html, io, json, math, os, re, subprocess, zipfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from ..core import *
from ..families.util import rows, YN
from ..private import lists, named
from ..sources import sector, source

sector("education", "Education", ["61"], "School inspection and planning, courses and qualifications, curriculum and marking, college finance and student aid.", {
    "school-oversight": "School inspection & planning",
    "courses-qualifications": "Courses & qualifications",
    "curriculum-assessment": "Curriculum & assessment",
    "college-finance-evidence": "College finance, student aid & evidence",
})

# ---------------------------------------------------------------- reading files

X = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
def xlsx(path, sheet):
    """Rows of one worksheet as {column letter: text}, read as a stream."""
    z = zipfile.ZipFile(path); ss = ["".join(t.text or "" for t in s.iter(X + "t")) for s in ET.fromstring(z.read("xl/sharedStrings.xml")).iter(X + "si")]
    for _, r in ET.iterparse(z.open("xl/worksheets/%s.xml" % sheet)):
        if r.tag != X + "row": continue
        out = {}
        for c in r:
            v = c.find(X + "v")
            if v is not None and v.text is not None: out[re.sub(r"\d", "", c.get("r"))] = ss[int(v.text)] if c.get("t") == "s" else v.text
        r.clear(); yield out
O = "{urn:oasis:names:tc:opendocument:xmlns:%s:1.0}"
def text_of(b):
    b = b.removeprefix(b"\xef\xbb\xbf")
    try: return b.decode("utf-8")
    except UnicodeDecodeError: return b.decode("cp1252", "replace")
def table(b): return [{(k or "").strip(): (v or "").strip() for k, v in r.items() if isinstance(v, str) or v is None} for r in csv.DictReader(io.StringIO(text_of(b)))]
def excel_day(x):
    try: return (dt.date(1899, 12, 30) + dt.timedelta(int(float(x)))).isoformat()
    except (TypeError, ValueError): return ""
def uk_day(s):
    m = re.match(r"(\d{1,2})[/-](\d{1,2})[/-](\d{4})", s or ""); return "%s-%02d-%02d" % (m.group(3), int(m.group(2)), int(m.group(1))) if m else ""

# ---------------------------------------------------------------- sources

OGL = "Open Government Licence v3.0"; OGLU = "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/"
OFS = "https://www.gov.uk/government/statistical-data-sets/monthly-management-information-ofsteds-school-inspections-outcomes"; GA = "https://assets.publishing.service.gov.uk/media/"
@source("uk-ofsted-school-inspections", "education", "Ofsted, England's schools inspectorate", OGL, OGLU, OFS, "State-funded schools, inspections from September 2005 to August 2024. School names are left out.")
def _(get):
    page = get.text(OFS); G = lambda x: x if x in ("1", "2", "3", "4") else ""
    p = get.file(GA + "5a757ca240f0b6397f35ece5/Management_information_-_schools_-_1_Sept_2005_to_31_August_2015.xlsx")
    for i, r in enumerate(xlsx(p, "sheet4")):
        if i < 2 or not r.get("B", "").isdigit(): continue
        yield {"urn": r["B"], "number": r.get("T", ""), "kind": r.get("U", ""), "start": excel_day(r.get("W")), "published": excel_day(r.get("Y")), "region": r.get("F", ""), "authority": r.get("H", ""), "school_type": r.get("J", ""), "phase": r.get("L", ""),
               "overall": G(r.get("AA")), "teaching": G(r.get("AI")), "achievement": G(r.get("AE")), "behaviour": G(r.get("AH")), "leadership": G(r.get("AJ")), "development": "", "file": "2005-2015"}
    os.remove(p)
    U = dict.fromkeys(re.findall(r'https://assets\.publishing\.service\.gov\.uk/media/[^"]+\.csv', page)); L = [u for u in U if re.search(r"2015_to_31_August_2019|(?i:year_to_date|all_inspections).*31_(?i:aug)\w*_20(?:20|21|22|23|24)", u)]
    assert len(L) == 6, L
    for u in L:
        t = text_of(open(get.file(u), "rb").read()); q = t[:t.index("URN")].count("\n"); D = list(csv.DictReader(io.StringIO("".join(t.splitlines(True)[q:]))))
        for r in D:
            r = {re.sub(r"\s+", " ", k or "").strip().lower(): (v or "").strip() for k, v in r.items() if not isinstance(v, list)}; g = lambda *ks: next((r[k] for k in ks if r.get(k)), "")
            yield {"urn": g("urn"), "number": g("inspection number"), "kind": g("inspection type"), "start": uk_day(g("inspection start date")), "published": uk_day(g("publication date", "first published date")), "region": g("ofsted region", "region"), "authority": g("local authority"),
                   "school_type": g("type of education"), "phase": g("ofsted phase", "phase of education"), "overall": G(g("overall effectiveness")), "teaching": G(g("quality of education", "quality of teaching, learning and assessment")), "achievement": G(g("outcomes for pupils", "outcomes for children and learners")),
                   "behaviour": G(g("behaviour and attitudes", "personal development, behaviour and welfare")), "leadership": G(g("effectiveness of leadership and management")), "development": G(g("personal development")), "file": u.split("/")[-1][-40:]}

@source("uk-schools-adjudicator", "education", "Office of the Schools Adjudicator (GOV.UK)", OGL, OGLU, "https://www.gov.uk/government/organisations/office-of-the-schools-adjudicator", "The adjudicator's name is cut. Objectors are already anonymous in the publisher's text.")
def _(get):
    from concurrent.futures import ThreadPoolExecutor
    n, L = 0, []
    while True:
        J = get.json("https://www.gov.uk/api/search.json?filter_organisations=office-of-the-schools-adjudicator&filter_format=decision&count=500&start=%d&fields=title,link,public_timestamp,indexable_content&order=-public_timestamp" % n)["results"]; L += J; n += 500
        if len(J) < 500: break
    def one(x):
        try: d = get.json("https://www.gov.uk/api/content" + x["link"])
        except Exception: return None
        t = []
        for i, a in enumerate(d.get("details", {}).get("attachments", [])):
            if not a.get("url", "").lower().endswith(".pdf"): continue
            try: p = get.file(a["url"], "%s-%d.pdf" % (x["link"].split("/")[-1][-90:], i), 40)
            except Exception: continue
            t.append(subprocess.run(["pdftotext", "-enc", "UTF-8", p, "-"], capture_output=True, timeout=120).stdout.decode("utf-8", "replace")); os.remove(p)
        return {"link": x["link"], "title": x["title"], "date": (d.get("first_published_at") or x["public_timestamp"] or "")[:10], "summary": x.get("indexable_content") or "", "files": len(t), "text": re.sub(r"(?im)^.*\badjudicator\s*:.*$", "", "\f".join(t))[:90000]}
    with ThreadPoolExecutor(4) as ex: yield from (x for x in ex.map(one, L) if x)       # GOV.UK allows 10 requests a second; this makes about 5

@source("uk-learning-aims", "education", "Department for Education, England (Learning Aims Reference Service)", OGL, OGLU, "https://submit-learner-data.service.gov.uk/find-a-learning-aim/DownloadData")
def _(get):
    z = zipfile.ZipFile(get.file("https://submit-learner-data.service.gov.uk/find-a-learning-aim/DownloadData/GetDownloadFileAsync?fileName=published%2F012%2FLearningDelivery_V012_CSV.Zip", "lars.zip")); f = lambda n: table(z.read(next(m for m in z.namelist() if m.lower().endswith("/" + n + ".csv") or m.lower() == n + ".csv")))
    k = lambda n, a, b: {r[a]: r[b] for r in f(n)}
    T1, T2 = k("sectorsubjectareatier1", "SectorSubjectAreaTier1", "SectorSubjectAreaTier1Desc"), k("sectorsubjectareatier2", "SectorSubjectAreaTier2", "SectorSubjectAreaTier2Desc"); A, K = k("awardorgcode", "AwardOrgCode", "AwardOrgName"), k("learnaimreftype", "LearnAimRefType", "LearnAimRefTypeDesc")
    for r in f("learningdelivery"):
        yield {"ref": r["LearnAimRef"], "start": uk_day(r["EffectiveFrom"]) or r["EffectiveFrom"][:10], "end": uk_day(r["OperationalEndDate"]) or r["OperationalEndDate"][:10], "title": r["LearnAimRefTitle"], "level": r["NotionalNVQLevelv2"], "body": A.get(r["AwardOrgCode"], ""), "aim_type": K.get(r["LearnAimRefType"], ""), "unit": r["UnitType"],
               "guided_hours": r["GuidedLearningHours"], "total_hours": r["TotalQualificationTime"], "credit": r["RegulatedCreditValue"], "area1": T1.get(r["SectorSubjectAreaTier1"], ""), "area2": T2.get(r["SectorSubjectAreaTier2"], ""), "area2_code": r["SectorSubjectAreaTier2"]}

USG = "Public domain (US government work)"; NC = "National Center for Education Statistics (US Department of Education)"; NCL = "https://nces.ed.gov/about/public-access-research"; IP = "https://nces.ed.gov/ipeds/datacenter/data/%s.zip"; IPH = "https://nces.ed.gov/ipeds/use-the-data"
def ipeds(get, t):
    """(first release, revised release or None) of one IPEDS survey file."""
    table = lambda b: [{k.upper(): v for k, v in r.items()} for r in globals()["table"](b)]       # older files have lower-case names
    p = get.file(IP % t); z = zipfile.ZipFile(p); N = [n for n in z.namelist() if n.lower().endswith(".csv")]; a, b = [n for n in N if "_rv" not in n.lower()], [n for n in N if "_rv" in n.lower()]; out = table(z.read(a[0])) if a else None, table(z.read(b[0])) if b else None; os.remove(p); return out
@source("nces-ipeds-colleges", "education", NC, USG, NCL, IPH, "One row per college and year: kind of college, state, whether it closed, and fall enrolment by level and load. No college names, no counts by sex or race.")
def _(get):
    for y in range(2009, 2025):
        a, b = ipeds(get, "HD%d" % y); E = defaultdict(dict)
        if y < 2024:
            e, f = ipeds(get, "EF%dA" % y)
            for r in f or e: E[r["UNITID"]][r["EFALEVEL"]] = int(r["EFTOTLT"] or 0)
        for r in b or a: yield {"unitid": r["UNITID"], "year": y, "state": r["STABBR"], "sector": r["SECTOR"], "control": r["CONTROL"], "level": r["ICLEVEL"], "degree": r.get("DEGGRANT", ""), "locale": r["LOCALE"], "act": r["ACT"], "closed": r["CLOSEDAT"], "new_id": r.get("NEWID", ""), "death": r.get("DEATHYR", ""), "multi": r.get("F1SYSTYP", ""), "enrolment": json.dumps(E.get(r["UNITID"], {}))}
@source("nces-ipeds-finance", "education", NC, USG, NCL, IPH, "Finance survey as first released and as revised a year later, fiscal years 2010 to 2023.")
def _(get):
    for y in range(2010, 2024):
        for f in ("F1A", "F2", "F3"):
            a, b = ipeds(get, "F%02d%02d_%s" % ((y - 1) % 100, y % 100, f)); K = [k for k in a[0] if re.match(r"F[123][ABCDE]\d", k)]; R = {r["UNITID"]: r for r in b or []}; v = lambda r: json.dumps({k: int(float(r[k])) for k in K if re.fullmatch(r"-?\d+(\.0+)?", r.get(k) or "")})
            for r in a: i, j = v(r), v(R[r["UNITID"]]) if r["UNITID"] in R else ""; yield {"unitid": r["UNITID"], "fy": y, "form": f, "first": i, "revised": j if j != i else "", "has_revision_file": bool(b)}
CCD = "https://nces.ed.gov/ccd/data/zip/%s.zip"
def ccd(p):
    """The CSV of a school file, as a stream. Some years hold a zip inside the zip, and some use a compression that only the unzip program reads."""
    N = zipfile.ZipFile(p).namelist(); n = next((n for n in N if n.lower().endswith(".csv")), None)
    if not n:
        m = next(n for n in N if n.lower().endswith("csv.zip")); q = p + ".inner.zip"; subprocess.run(["unzip", "-p", p, m], stdout=open(q, "wb"), check=True); os.replace(q, p); return ccd(p)
    return subprocess.Popen(["unzip", "-p", p, n], stdout=subprocess.PIPE).stdout
CCDF = {2022: ("ccd_sch_029_2122_w_1a_071722", "ccd_sch_052_2122_l_1a_071722", "ccd_sch_059_2122_l_1a_071722"), 2023: ("ccd_sch_029_2223_w_1a_083023", "ccd_sch_052_2223_l_1a_083023", "ccd_sch_059_2223_l_1a_083023"),
        2024: ("ccd_sch_029_2324_w_1a_073124", "ccd_sch_052_2324_l_1a_073124", "ccd_sch_059_2324_l_1a_073124"), 2025: ("ccd_sch_029_2425_w_1a_073025", "ccd_sch_052_2425_l_1a_073025", "ccd_sch_059_2425_l_1a_073025"), 2026: ("ccd_sch_029_2526_w_1a_072926", None, None)}
@source("nces-public-schools", "education", NC, USG, NCL, "https://nces.ed.gov/ccd/files.asp", "Public schools by school year (named by its spring): status, grades, pupils, teachers. No names or addresses.")
def _(get):
    for y, (d, m, s) in CCDF.items():
        M, T = {}, {}
        for name, D in ((m, M), (s, T)):
            if not name: continue
            p = get.file(CCD % name); f = io.TextIOWrapper(ccd(p), "latin-1", newline=""); r = csv.reader(f); H = {c: i for i, c in enumerate(next(r))}; i, v = H["NCESSCH"], H["STUDENT_COUNT" if D is M else "TEACHERS"]; t = H["TOTAL_INDICATOR"]
            for x in r:
                if x[t] == "Education Unit Total" and x[v]: D[x[i]] = float(x[v])
            f.close(); os.remove(p)
        p = get.file(CCD % d)
        for r in table(ccd(p).read()):
            i = r["NCESSCH"].zfill(12); yield {"school": i, "year": y, "state": r["ST"], "district": r["LEAID"], "status": r["SY_STATUS_TEXT"], "updated": r["UPDATED_STATUS_TEXT"], "effective": uk_day(re.sub(r"^(\d+)/(\d+)/", r"\2/\1/", r["EFFECTIVE_DATE"])), "type": r["SCH_TYPE_TEXT"], "charter": r["CHARTER_TEXT"], "low": r["GSLO"], "high": r["GSHI"], "level": r["LEVEL"], "pupils": M.get(i, M.get(r["NCESSCH"])), "teachers": T.get(i, T.get(r["NCESSCH"]))}
        os.remove(p)
@source("nces-program-codes", "education", NC, USG, NCL, "https://nces.ed.gov/ipeds/cipcode/", "Classification of Instructional Programs 2020, and School Courses for the Exchange of Data version 13.")
def _(get):
    q = lambda s: re.sub(r'^="?|"$', "", s or "").strip()
    for r in table(open(get.file("https://nces.ed.gov/ipeds/cipcode/Files/CIPCode2020.csv"), "rb").read()):
        if re.fullmatch(r"\d\d\.\d{4}", q(r["CIPCode"])): yield {"system": "college programs", "code": q(r["CIPCode"]), "title": q(r["CIPTitle"]).strip(". "), "description": q(r["CIPDefinition"]), "examples": q(r.get("Examples")), "family": q(r["CIPFamily"])}
    z = get.file("https://nces.ed.gov/sites/default/files/national-forum-education-statistics-nfes/document/2025/11/SCEDv13File_508.xlsx"); wb = ET.fromstring(zipfile.ZipFile(z).read("xl/workbook.xml")); i = [s.get("name") for s in wb.iter(X + "sheet")].index("SCED 13.0") + 1
    for r in xlsx(z, "sheet%d" % i):
        v = [r.get(c, "") for c in "ABC"]; c = next((x for x in v if re.fullmatch(r"\d{4,5}", x)), None)
        if c: yield {"system": "school courses", "code": c.zfill(5), "title": v[0].strip(), "description": v[2].strip(), "examples": "", "family": c.zfill(5)[:2]}

@source("wwc-study-findings", "education", "What Works Clearinghouse, Institute of Education Sciences (US Department of Education)", USG, "https://nces.ed.gov/about/public-access-research", "https://ies.ed.gov/ncee/wwc/StudyFindings", "Findings and the reviews they come from. Pupil background columns are left out.")
def _(get):
    q = json.dumps({k: "" for k in ("FWWFilterId", "RatingId", "ProtocolId", "InterventionId", "EssaRatingId", "StandardsVersionId", "OutcomedomainId")} | {"IndividualFilesDownload": "true"}).encode()
    z = zipfile.ZipFile(io.BytesIO(get.open("https://ies.ed.gov/ncee/WWC/StudyFindings/AllDataExport", data=q, headers={"Content-Type": "application/json", "Accept": "application/zip"}).read())); S = {r["ReviewID"]: r for r in table(z.read("Studies.csv"))}
    for r in table(z.read("Findings.csv")):
        s = S.get(r["ReviewID"], {}); yield {**{k: r.get(k, "") for k in r}, **{"study_" + k.lower(): s.get(k, "") for k in ("StudyID", "Study_Design", "Study_Rating", "Rating_Reason", "Ineligibility_Reason", "Multisite", "Study_Page_URL", "ReviewedDate", "Publication_Date", "Standards_Version", "Purpose_of_Review", "ESSA_Rating")},
            "states": sum(1 for k, v in s.items() if k.startswith("Region_State_") and v in ("1", "1.0", "True"))}

@source("no-curriculum-register", "education", "Norwegian Directorate for Education and Training (Grep)", "Norwegian Licence for Open Government Data (NLOD) 2.0", "https://data.norge.no/nlod/en/2.0", "https://www.udir.no/om-udir/data/")
def _(get):
    z = zipfile.ZipFile(get.file("https://data.udir.no/kl06/v201906/dump/json", "grep.zip")); T = lambda x: {t["spraak"]: t["verdi"] for t in (x or {}).get("tekst", [])} if isinstance(x, dict) else {"default": x or ""}
    J = lambda d: (json.loads(z.read(n)) for n in z.namelist() if n.startswith(d + "/") and n.endswith(".json")); st = lambda d: d.get("status", "").split("_")[-1]; P = {}
    for d in J("laereplaner-lk20"): P[d["kode"]] = d
    for d in J("kompetansemaal-lk20"):
        t = T(d["tittel"]); s, l = d.get("tilhoerer-kompetansemaalsett") or {}, d.get("tilhoerer-laereplan") or {}; ref = lambda k: [(x.get("referanse") or x).get("kode") for x in d.get(k) or []]
        yield {"code": d["kode"], "status": st(d), "changed": d.get("sist-endret", "")[:10], "text": t.get("nob") or t.get("default", ""), "text_en": t.get("eng", ""), "languages": ",".join(sorted(t)), "set_code": s.get("kode", ""), "set_title": s["tittel"] if isinstance(s.get("tittel"), str) else json.dumps(s.get("tittel"), ensure_ascii=False), "plan": l.get("kode", ""),
               "plan_title": l["tittel"] if isinstance(l.get("tittel"), str) else json.dumps(l.get("tittel"), ensure_ascii=False), "plan_status": st(P.get(l.get("kode"), {})), "plan_kind": json.dumps(P.get(l.get("kode"), {}).get("fagtype"), ensure_ascii=False)[:300], "builds_on": ",".join(x for x in ref("bygger-paa") if x), "themes": ",".join(x for x in ref("tilknyttede-tverrfaglige-temaer") if x), "after": ""}
    I, K = {d["kode"]: d for d in J("laereplaner")}, {d["kode"]: d for d in J("kompetansemaal")}; L = lambda x: {t["spraak"]: t["verdi"] for t in x or []}      # the curriculum of 2006, in force until 2020 to 2022
    for d in J("kompetansemaalsett"):
        l = d.get("tilhoerer-laereplan") or {}; a = [x["kode"] if isinstance(x, dict) else x for x in d.get("etter-aarstrinn") or []]
        for m in d.get("kompetansemaal") or []:
            k = K.get(m["kode"])
            if k: t = L(k["tittel"]); yield {"code": m["kode"], "status": "2006", "changed": (k.get("sist-endret") or "")[:10], "text": t.get("nob") or t.get("default", ""), "text_en": t.get("eng", ""), "languages": ",".join(sorted(t)), "set_code": d["kode"], "set_title": L(d["tittel"]).get("default", ""), "plan": l.get("kode", ""), "plan_title": l.get("tittel") or "", "plan_status": st(I.get(l.get("kode"), {})), "plan_kind": "", "builds_on": "", "themes": "", "after": ",".join(a)}

@source("open-university-learning-analytics", "education", "The Open University (UK), via the UCI Machine Learning Repository", "CC BY 4.0", "https://archive.ics.uci.edu/dataset/349/open+university+learning+analytics+dataset", "https://archive.ics.uci.edu/dataset/349/open+university+learning+analytics+dataset", "De-identified by the publisher. Gender, region, deprivation, age and disability are not kept, and the learner number is replaced by a hash.")
def _(get):
    z = zipfile.ZipFile(get.file("https://archive.ics.uci.edu/static/public/349/open+university+learning+analytics+dataset.zip", "oulad.zip")); z.extractall(get.dir, [n for n in z.namelist() if n.endswith(".csv")]); f = lambda n: "read_csv('%s/%s.csv', all_varchar=true, header=true, delim=',', quote='\"', escape='\"')" % (get.dir, n)
    return """with v as (select code_module m, code_presentation p, id_student s, list({'w': w, 'c': c} order by w) clicks from (select code_module, code_presentation, id_student, cast(floor(date::int/7.0) as int) w, sum(sum_click::int) c from %s where date::int < 140 group by all) group by all),
      a as (select t.code_module m, t.code_presentation p, x.id_student s, to_json(list({'type': t.assessment_type, 'due': try_cast(nullif(t.date, '?') as int), 'weight': t.weight::double, 'sent': try_cast(nullif(x.date_submitted, '?') as int), 'score': try_cast(nullif(x.score, '?') as double), 'banked': x.is_banked} order by try_cast(nullif(t.date, '?') as int), t.id_assessment)) work from %s x join %s t using (id_assessment) group by all),
      n as (select code_module m, code_presentation p, to_json(list({'type': assessment_type, 'due': try_cast(nullif(date, '?') as int), 'weight': weight::double} order by try_cast(nullif(date, '?') as int), id_assessment)) plan from %s group by all)
      select substr(md5('edu' || i.id_student), 1, 14) learner, i.code_module module, i.code_presentation presentation, c.module_presentation_length::int as run_days, i.num_of_prev_attempts::int as attempts, i.studied_credits::int as credits, i.final_result, try_cast(nullif(r.date_registration, '?') as int) as registered, try_cast(nullif(r.date_unregistration, '?') as int) as left_day, to_json(v.clicks) clicks, a.work, n.plan
      from %s i left join %s r using (code_module, code_presentation, id_student) left join %s c using (code_module, code_presentation) left join v on v.m=i.code_module and v.p=i.code_presentation and v.s=i.id_student left join a on a.m=i.code_module and a.p=i.code_presentation and a.s=i.id_student left join n on n.m=i.code_module and n.p=i.code_presentation
      order by 1, 2, 3""" % (f("studentVle"), f("studentAssessment"), f("assessments"), f("assessments"), f("studentInfo"), f("studentRegistration"), f("courses"))

@source("oregon-college-courses", "education", "Oregon Higher Education Coordinating Commission", "Public domain", "https://www.usa.gov/government-works", "https://data.oregon.gov/Education/Community-College-Course-Listing/4yhv-tzjd")
def _(get):
    p = get.file("https://data.oregon.gov/resource/4yhv-tzjd.csv?$limit=60000&$order=:id", "or.csv"); return "select * from read_csv('%s', all_varchar=true, header=true, delim=',', quote='\"', escape='\"', max_line_size=10000000)" % p

REPO = "https://github.com/naturalintell/instinctbench"; HERE = REPO + "/blob/main/instinctbench/sectors/education.py"
@source("instinctbench-education-cases", "education", "InstinctBench (cases generated by the code in this file)", "Apache-2.0", REPO + "/blob/main/LICENSE", HERE, "No outside data: case numbers from which seeded code writes sums with a known wrong method, and withdrawal cases for the federal aid rule.")
def _(get):
    for k, n in (("mistake", 14000), ("withdrawal", 7000)):
        for i in range(n): yield {"kind": k, "i": i}

months = lambda a, b: round((dt.date.fromisoformat(b) - dt.date.fromisoformat(a)).days / 30.44)
def day(s): d = dt.date.fromisoformat(str(s)[:10]); return "%d %s %d" % (d.day, MON[d.month - 1], d.year)
def month(s): d = dt.date.fromisoformat(str(s)[:10]); return "%s %d" % (MON[d.month - 1], d.year)

# ================================================================ school inspection and planning

GRADE = {"1": "Outstanding", "2": "Good", "3": "Requires improvement (called Satisfactory until August 2012)", "4": "Inadequate"}
@family("england_next_inspection_grade", "school-oversight", "score", "later_record", "forecast", "Which overall grade did this school in England get at its next full inspection?", GRADE,
        "The overall effectiveness grade in Ofsted's published record of the school's next graded inspection. The content holds only what was published before that inspection began.", ["uk-ofsted-school-inspections"], numeric=True, decision="Choose which schools to visit or support before their next inspection")
def _():
    g = lambda x, d: (lambda v: {"1": "Outstanding", "2": "Good", "3": "Satisfactory" if d < "2012-09-01" else "Requires improvement", "4": "Inadequate"}.get(v, ""))(x); S = defaultdict(dict)
    for x in rows("select * from {uk-ofsted-school-inspections} where start<>'' order by urn, start, number"): S[x["urn"]].setdefault((x["start"], x["number"]), x)
    for u, V in S.items():
        L = list(V.values()); F = [x for x in L if x["overall"]]
        for i in range(1, len(F)):
            n, p = F[i], [x for x in F[:i] if (x["published"] or x["start"]) < F[i]["start"]][-3:]
            if not p or months(p[-1]["start"], n["start"]) < 2: continue
            H = []
            for x in p:
                d = x["start"]; q = [(a, g(x[c], d)) for a, c in (("teaching" if d < "2019-09-01" else "quality of education", "teaching"), ("achievement", "achievement"), ("behaviour", "behaviour"), ("personal development", "development"), ("leadership", "leadership"))]; H.append("%s: %s%s" % (month(d), g(x["overall"], d), " (%s)" % "; ".join("%s %s" % (a, b) for a, b in q if b) if any(b for _, b in q) else ""))
            v = [x for x in L if not x["overall"] and p[-1]["start"] < x["start"] < n["start"]]; o = "\nVisits without a grade since then: %d, the last in %s" % (len(v), month(v[-1]["start"])) if v else ""
            yield Cand(u, "School: %s%s, %s\nEarlier full inspections:\n%s%s\nNext full inspection: %s, %d months after the last one" % (p[-1]["phase"] or "phase not given", ", " + p[-1]["school_type"] if p[-1]["school_type"] else "", p[-1]["region"] or "region not given", "\n".join(H), o, month(n["start"]), months(p[-1]["start"], n["start"])),
                       n["overall"], None, n["number"], OFS, {"urn": u, "next_inspection": n["number"], "started": n["start"], "overall": n["overall"]}, "", n["published"] or n["start"])

# ================================================================ courses and qualifications

LAH = "https://submit-learner-data.service.gov.uk/find-a-learning-aim"
key = lambda t: re.sub(r"[^a-z]+", " ", re.sub(r"\([^)]*\)", " ", t.lower())).strip()
SSA = ["Accounting and Finance", "Administration", "Agriculture", "Animal Care and Veterinary Science", "Anthropology", "Archaeology and Archaeological Sciences", "Architecture", "Building and Construction", "Business Management", "Child Development and Well Being", "Crafts, Creative Arts and Design", "Digital technology (practitioners)", "Digital technology (users)", "Direct Learning Support", "Economics",
       "Engineering", "Environmental Conservation", "Foundations for Learning and Life", "Geography", "Health and Social Care", "History", "Horticulture and Forestry", "Hospitality and Catering", "Languages, Literature and Culture of the British Isles", "Law and Legal Services", "Manufacturing Technologies", "Marketing and Sales", "Mathematics and Statistics", "Media and Communication", "Medicine and Dentistry",
       "Nursing and Subjects and Vocations Allied to Medicine", "Other Languages, Literature and Culture", "Performing Arts", "Philosophy", "Politics", "Preparation for Work", "Public Services", "Publishing and Information Services", "Retailing and Wholesaling", "Science", "Service Enterprises", "Sociology and Social Policy", "Sport, Leisure and Recreation", "Teaching and Lecturing", "Theology and Religious Studies", "Transportation Operations and Maintenance", "Travel and Tourism", "Urban, Rural and Regional Planning", "Warehousing and Distribution"]
SSK = {s: re.sub(r"[^a-z]+", "_", s.lower()).strip("_") for s in SSA}
LV = {"E": "Entry level", "1": "Level 1", "1.5": "Level 1/2", "2": "Level 2", "3": "Level 3", "4": "Level 4", "5": "Level 5", "6": "Level 6", "7": "Level 7", "8": "Level 8", "H": "Higher level"}
def listed(d):
    """The first day a unit is open for learners, which stands in for the day the register first held it. Placeholders are dropped, and days still to come become the month of the download."""
    d = str(d or "")[:10]; return "" if d < "1990" else min(d, "2026-12")
@family("qualification_subject_area", "courses-qualifications", "choice", "publisher_field", "classify", "Under which subject area is this unit or qualification registered in England?", {SSK[s]: s for s in SSA},
        "The sector subject area (tier 2) that England's Learning Aims Reference Service holds for the unit or qualification. Titles registered under two areas are left out.", ["uk-learning-aims"], decision="File a new unit or qualification under the right subject area for funding and reporting")
def _():
    T = defaultdict(list)
    for x in rows("select * from {uk-learning-aims} where unit<>'CLASS CODE' order by ref"):
        if len(key(x["title"])) >= 8: T[key(x["title"])].append(x)
    for k, L in T.items():
        a = {x["area2"] for x in L}
        if len(a) > 1 or not a & set(SSK): continue
        x = L[0]; st = "Title: %s\nKind: %s\nLevel: %s" % (clean(x["title"]), "unit" if x["unit"] == "UNIT" else "qualification (%s)" % x["aim_type"], LV.get(x["level"], "not given"))
        if x["guided_hours"] not in ("", "0", None): st += "\nGuided learning hours: %s" % x["guided_hours"]
        yield Cand(k, st, SSK[x["area2"]], None, x["ref"], LAH, {"reference": x["ref"], "area": x["area2"], "area_code": x["area2_code"]}, "", listed(x["start"]))

@family("real_qualification_credit_mismatch", "courses-qualifications", "noul", "arithmetic", "compute", "One credit stands for 10 hours of total qualification time. Does the registered credit value fit the registered time, allowing a difference of one credit?", YN,
        "Computed by code from two fields of England's Learning Aims Reference Service. The answer is no where the published credit is more than one away from the hours divided by ten. The entries are as published. Whether the hours or the credit is wrong is not known.", ["uk-learning-aims"], numeric=True, real=True, decision="Query a register entry before a course is funded on it")
def _():
    seen = set()
    for x in rows("select * from {uk-learning-aims} where try_cast(total_hours as double)>0 and try_cast(credit as double)>0 order by ref"):
        t, c = float(x["total_hours"]), float(x["credit"]); d = abs(c - t / 10); k = (key(x["title"]), t, c)
        if k in seen or .95 < d < 1.05: continue
        seen.add(k); yield Cand(key(x["title"]) or x["ref"], "Title: %s\nLevel: %s\nGuided learning hours: %s\nTotal qualification time: %s hours\nCredit value: %s" % (clean(x["title"]), LV.get(x["level"], "not given"), x["guided_hours"] or "not given", num(t), ("%g" % c)), "yes" if d <= 1 else "no", None, x["ref"], LAH, {"reference": x["ref"], "hours": t, "credit": c, "difference": round(c - t / 10, 2)}, "", listed(x["start"]))

def blank(text, title):
    """Take the title out of a description, whole and in its first clause."""
    t = clean(text); w = clean(title); t = re.sub(r"(?<!\w)" + re.escape(w) + r"(?!\w)", "[...]", t, flags=re.I); s = re.sub(r"[^A-Za-z ]+", " ", w).split(); return re.sub(r"(?i)\b" + r"\W+".join(map(re.escape, s)) + r"\b", "[...]", t) if len(s) > 1 else t
@family("program_code_for_description", "courses-qualifications", "choice", "publisher_field", "match", "Which program or course title in the national classification belongs to this description?", {},
        "The title printed with the description in the Classification of Instructional Programs 2020 or the School Courses for the Exchange of Data, both from the US National Center for Education Statistics. The title is blanked out of the description. Wrong options are titles from the same field.", ["nces-program-codes"], decision="Code a new program or course for state and federal reporting")
def _():
    F = defaultdict(list)
    for x in rows("select * from {nces-program-codes} order by system, code"):
        if len(x["description"] or "") > 60 and not re.search(r"(?i)\bother\b|general$|not listed|miscellaneous|independent study|workplace experience|aide$|^reserved$", x["title"]): F[(x["system"], x["family"])].append(x)
    for (sy, f), L in F.items():
        for x in L:
            r = rng("prog", sy, x["code"]); d = blank(x["description"], x["title"]); n = 5 if sy == "college programs" else 3; near = [y for y in L if y is not x and y["code"][:n] == x["code"][:n]]; far = [y for y in L if y is not x and y not in near]; r.shuffle(near); r.shuffle(far); W = [y["title"] for y in (near + far) if key(y["title"]) != key(x["title"])][:5]
            if len(W) < 4 or len(d) < 60 or d.count("[...]") > 1: continue        # a title that recurs in its own description leaves too little to go by
            o, l = lettered(r, x["title"], W); yield Cand(sy[:3] + x["code"][:n], "Classification: %s\nDescription: %s" % ("college programs" if n == 5 else "high school courses", clean(d, 900)), l, o, x["code"], "https://nces.ed.gov/ipeds/cipcode/" if n == 5 else "https://nces.ed.gov/forum/sced.asp", {"code": x["code"], "title": x["title"]}, "", "2020" if n == 5 else "2025")

ORU = "https://data.oregon.gov/Education/Community-College-Course-Listing/4yhv-tzjd"
CONTACT = re.compile(r"@[\w-]+\.\w|(?<!\d)\(?\d{3}\)?[-. ] ?\d{3}[-. ]\d{4}(?!\d)")
HOST = re.compile(r"\b(?:instructor|facilitator|trainer|presenter|leader|speaker|director|expert|join|contact|(?:taught|led|presented|hosted|facilitated) by|presentation from)\b[:,]?(?: is)?(?-i:(?: [a-z]+){0,3} ([A-Z][a-z]+)(?: [A-Z]\.)* [A-Z][\w'’-]+)|\bwith (?-i:[A-Z][a-z]+ [A-Z][a-z]+), an? ", re.I)
def private(t):
    """Does a course text name a likely person, or give a phone number or an e-mail address? Such a course is left out: it may be the teacher or the contact person. Authors and historical figures go with them."""
    return bool(CONTACT.search(t) or named(t) or any(not m.group(1) or m.group(1).lower() in lists()[0] or re.search(r" [A-Z]\. ", m.group(0)) for m in HOST.finditer(t)))
def oregon():
    for x in rows("select * from {oregon-college-courses} order by institution, course, title"):
        t = clean(x["title"]); d = re.sub(r"(?i)(?:addendum to )?course description\W*", "", clean(x["description"]))
        if private(t + ". " + d): continue
        if re.search(r"(?i)inactive|\bdelete|electives|- various", t) or len(d) < 80: continue
        d = re.sub(r"(?i)\b(?:pre-?req(?:uisite)?s?|co-?req(?:uisite)?s?|recommended|corequisite)\b.*", "", d); m = re.fullmatch(r"([A-Z]{2,5})\s?-?(\d{3})([A-Z]?)", (x["course"] or "").strip()); yield {**x, "t": t, "d": d.strip(), "prefix": m.group(1) if m else "", "n": int(m.group(2)) if m else 0, "num": "".join(m.groups()) if m else ""}
hours = lambda x: ", ".join("%s %s" % (("%g" % float(x[k])), w) for k, w in (("credits", "credits"), ("lecturehours", "lecture hours"), ("lecturelabhours", "lecture and lab hours"), ("labhours", "lab hours")) if float(x[k] or 0) > 0)
words = lambda s: set(re.findall(r"[a-z]{3,}|\b[ivx]+\b|\d+", s.lower())) - {"the", "and", "for", "introduction", "intro"}
@family("course_equivalent_at_other_college", "courses-qualifications", "choice", "publisher_field", "match", "A student took the first course at one Oregon college. Which course at the second college is the same course?", {},
        "Both colleges list the course under the same number in the state's list, and the two titles share most of their words. Oregon encourages its colleges to use one number for one course. Titles and numbers are withheld. Wrong options are other courses of the second college in the same subject.", ["oregon-college-courses"], decision="Give transfer credit for a course taken at another college")
def _():
    C, S = defaultdict(dict), defaultdict(list)
    for x in oregon():
        if x["num"] and len(x["d"]) >= 110: C[x["num"]].setdefault(x["institution"], x); S[(x["institution"], x["prefix"])].append(x)
    tw = lambda s: re.findall(r"[a-z]+|\d+", s.lower())
    for c, I in sorted(C.items()):
        P = [(a, b) for a in sorted(I) for b in sorted(I) if a != b]; r = rng("equiv", c); r.shuffle(P); n = 0
        for a, b in P:
            x, y = I[a], I[b]; u, v = words(x["t"]), words(y["t"])
            if not u or len(u & v) / len(u | v) < .6: continue
            wx, wy = set(tw(x["d"])), set(tw(y["d"])); sim = len(wx & wy) / len(wx | wy)
            if sim > .75: continue                       # one college copied the other's text
            num_ = lambda t: re.sub(r"\b[A-Z]{1,4}[ -]?\d{2,3}[A-Za-z]{0,2}\b", "[course]", t); cut = lambda z: clean(num_(blank(z["d"], z["t"])), 260); O = [z for z in sorted(S[(b, x["prefix"])], key=lambda z: (abs(z["n"] - x["n"]), z["num"])) if z["num"] != c and not words(z["t"]) == v and len(set(tw(z["d"])) & wy) / len(set(tw(z["d"])) | wy) < .55][:4]
            if len(O) < 3: continue
            o, l = lettered(r, cut(y), [cut(z) for z in O])
            if len(o) < 4: continue
            yield Cand(x["prefix"] + str(x["n"])[:2], "Course at the first college: %s\n%s" % (clean(num_(blank(x["d"], x["t"])), 700), hours(x)), l, o, "%s %s/%s" % (c, a, b), ORU, {"number": c, "first": [a, x["t"]], "second": [b, y["t"]]}); n += 1
            if n >= 14: break

ORC = {"100": "transfer", "210": "career", "211": "career", "220": "upgrade", "230": "apprentice", "310": "basic", "320": "basic", "330": "basic", "340": "basic", "350": "remedial", "351": "remedial", "352": "remedial", "360": "interest", "361": "interest", "362": "interest", "363": "interest"}
@family("course_funding_type", "courses-qualifications", "choice", "publisher_field", "classify", "Under which type is this Oregon community college course approved and funded?", {
        "transfer": "Lower division collegiate: counts towards a bachelor's degree at a university", "career": "Career and technical, preparing for entry to an occupation", "upgrade": "Career and technical supplement, for people already in the occupation", "apprentice": "Apprenticeship training",
        "basic": "Adult basic education: English for speakers of other languages, basic skills, GED or adult high school", "remedial": "Remedial: brings college students up to college level", "interest": "Self-improvement for adults: general interest, health, fitness, safety"},
        "The activity code the state's course list holds. The list gives numbers only. Their meaning follows Oregon Administrative Rule 589-006-0050 and the groups Portland Community College publishes; the state's own table of codes could not be opened. Codes for courses without state funding and for upper division courses are left out.", ["oregon-college-courses"], decision="Assign the course type that sets state approval and funding")
def _():
    T = defaultdict(list)
    for x in oregon():
        if x["activitycode"] in ORC: T[key(x["t"])].append(x)
    for k, L in sorted(T.items()):
        if len({ORC[x["activitycode"]] for x in L}) > 1 or not k: continue
        for x in L[:3]:
            nc = x["noncreditcontacthours"] or "0"; yield Cand(k, "Title: %s\nDescription: %s\nLength: %s" % (x["t"], clean(x["d"], 700), hours(x) or ("no credit, %g hours" % float(nc) if float(nc) > 0 else "no credit")), ORC[x["activitycode"]], None, "%s/%s" % (x["institution"], x["course"]), ORU, {"activity_code": x["activitycode"], "college": x["institution"], "course": x["course"]})

# ================================================================ curriculum and assessment

GRU = "https://www.udir.no/lk20/"; base = lambda p: p.split("-")[0]
YEAR = {"1": "Year 2 (age 8)", "2": "Year 4 (age 10)", "3": "Year 7 (age 13)", "4": "Year 10 (age 16)", "5": "First year of upper secondary school", "6": "Second year of upper secondary school", "7": "Third year of upper secondary school"}
def stage(t, after=""):
    if after: return {"aarstrinn2": "1", "aarstrinn4": "2", "aarstrinn7": "3", "aarstrinn10": "4", "vg1": "5", "vg2": "6", "vg3": "7"}.get(after, "")
    t = clean(t).lower(); m = re.search(r"(\d+)\. ?trinn", t)
    if m: return {"2": "1", "4": "2", "7": "3", "10": "4"}.get(m.group(1), "")
    m = re.search(r"\bvg ?([123])\b", t); return str(4 + int(m.group(1))) if m else ""
def grep(): return [x for x in rows("select * from {no-curriculum-register} order by all") if len(x["text"] or "") > 25 and not x["set_title"].startswith("{")]
subject = lambda t: re.sub(r"(?i)^læreplan i (?:valgfaget |fellesfaget )?", "", clean(t))
@family("curriculum_aim_year", "curriculum-assessment", "score", "publisher_field", "classify", "By the end of which school year does Norway's curriculum expect pupils to reach this aim? The aim is in Norwegian.", YEAR,
        "The set of aims the Norwegian curriculum register files the aim under. Only subjects whose plan covers more than one stage are used, and aims filed under two stages are left out.", ["no-curriculum-register"], decision="Place a learning aim or a teaching resource in the right school year")
def _():
    A, P = defaultdict(list), defaultdict(set)
    for x in grep():
        s = stage(x["set_title"], x["after"])
        if s and not re.search(r"(?i)\bvg ?\d|samisk som|finsk|bedrift|programfag", x["plan_title"]): P[base(x["plan"])].add(s); A[key(x["text"])].append((s, x))
    for k, L in A.items():
        L = [(s, x) for s, x in L if len(P[base(x["plan"])]) > 1]
        if not L or len({s for s, _ in L}) > 1 or re.search(r"(?i)\btrinn|\bvg\d", L[0][1]["text"]): continue
        s, x = L[0]; yield Cand(base(x["plan"]) + "/" + s, "Curriculum of %s\nSubject: %s\nAim: %s" % ("2006" if x["status"] == "2006" else "2020", re.sub(r"(?i),? ?\d.*trinn", "", subject(x["plan_title"])), clean(x["text"])), s, None, x["code"], GRU + x["plan"] if x["status"] != "2006" else "https://data.udir.no/kl06/v201906/laereplaner/" + x["plan"], {"code": x["code"], "set": x["set_title"], "after": x["after"], "plan": x["plan"], "status": x["status"]}, "", x["changed"])

@family("curriculum_aim_builds_on", "curriculum-assessment", "choice", "publisher_field", "match", "Which earlier aim does the first aim build on, according to Norway's curriculum? The aims are in Norwegian.", {},
        "The link 'builds on' that the Norwegian Directorate for Education and Training records between two aims in its curriculum register. Wrong options come from the same earlier set of aims and are not linked to the first aim.", ["no-curriculum-register"], cap=14000, decision="Check what pupils must already know before a topic is taught")
def _():
    G = grep(); D = {x["code"]: x for x in G}; S = defaultdict(list)
    for x in G: S[(x["set_code"], x["plan"])].append(x)
    for x in G:
        B = [b for b in x["builds_on"].split(",") if b in D]; r = rng("builds", x["code"])
        if x["status"] != "publisert" or not B: continue
        r.shuffle(B)
        for b in B[:2]:
            y = D[b]; O = [z["text"] for z in S[(y["set_code"], y["plan"])] if z["code"] not in x["builds_on"] and key(z["text"]) != key(y["text"])]; r.shuffle(O)
            if len(O) < 3 or key(y["text"]) == key(x["text"]): continue
            o, l = lettered(r, clean(y["text"]), [clean(z) for z in O[:4]]); yield Cand(base(x["plan"]), "Subject: %s\nAim: %s\nThe earlier aims come from: %s" % (subject(x["plan_title"]), clean(x["text"]), subject(y["plan_title"])), l, o, "%s<%s" % (x["code"], b), GRU + x["plan"], {"aim": x["code"], "builds_on": x["builds_on"], "right": b}, "", x["changed"])

from fractions import Fraction as Fr
from decimal import Decimal, ROUND_HALF_UP
def digits(n): return [int(c) for c in str(n)]
def cols(a, b):
    n = max(len(str(a)), len(str(b))); return list(zip(digits(str(a).zfill(n)), digits(str(b).zfill(n))))[::-1]
def no_lower(a, b): return int("".join(str(x - y if x >= y else x + 10 - y) for x, y in cols(a, b)[::-1]))
def no_carry(a, b): return int("".join(str((x + y) % 10) for x, y in cols(a, b)[::-1]))
def fr(n, d): return "%d/%d" % (n, d)
def dec(x): return format(Decimal(str(x)).normalize(), "f")
# topic: (how to draw a question, how it is printed, right answer, {what the pupil does: wrong method})
MIS = {
    "Column subtraction": (lambda r: (lambda a: (a, r.randint(101, a - 5)))(r.randint(310, 990)), lambda a, b: "%d - %d" % (a, b), lambda a, b: a - b, {
        "Takes the smaller digit from the larger one in every column": lambda a, b: int("".join(str(abs(x - y)) for x, y in cols(a, b)[::-1])), "Borrows ten, but forgets to lower the next column by one": no_lower,
        "Writes 0 in every column where the top digit is too small": lambda a, b: int("".join(str(max(0, x - y)) for x, y in cols(a, b)[::-1])), "Adds the two numbers": lambda a, b: a + b}),
    "Column addition": (lambda r: (r.randint(125, 890), r.randint(125, 890)), lambda a, b: "%d + %d" % (a, b), lambda a, b: a + b, {
        "Leaves out every carried ten": no_carry, "Writes the full sum of each column side by side": lambda a, b: int("".join(str(x + y) for x, y in cols(a, b)[::-1])), "Takes the second number away": lambda a, b: abs(a - b),
        "Carries ten one column too far to the left": lambda a, b: no_carry(a, b) + sum(10 ** (i + 2) for i, (x, y) in enumerate(cols(a, b)) if x + y > 9)}),
    "Multiplying a two-digit number by one digit": (lambda r: (r.randint(23, 98), r.randint(3, 9)), lambda a, b: "%d x %d" % (a, b), lambda a, b: a * b, {
        "Forgets to add the carried digit": lambda a, b: int("%d%d" % (a // 10 * b, a % 10 * b % 10)), "Adds the carried digit to the tens before multiplying them": lambda a, b: int("%d%d" % ((a // 10 + a % 10 * b // 10) * b, a % 10 * b % 10)),
        "Multiplies the units only and copies the tens": lambda a, b: a // 10 * 10 + a % 10 * b, "Writes both partial products side by side without carrying": lambda a, b: int("%d%d" % (a // 10 * b, a % 10 * b)), "Adds the two numbers": lambda a, b: a + b}),
    "Multiplying two two-digit numbers": (lambda r: (r.randint(12, 89), r.randint(12, 89)), lambda a, b: "%d x %d" % (a, b), lambda a, b: a * b, {
        "Does not shift the second partial product one place": lambda a, b: a * (b % 10) + a * (b // 10), "Multiplies tens by tens and units by units, and leaves out the rest": lambda a, b: (a // 10) * (b // 10) * 100 + (a % 10) * (b % 10),
        "Multiplies by the units digit only": lambda a, b: a * (b % 10), "Multiplies by the tens digit only": lambda a, b: a * (b // 10) * 10}),
    "Adding fractions": (lambda r: (r.randint(1, 5), r.randint(2, 9), r.randint(1, 5), r.randint(2, 9)), lambda a, b, c, d: "%d/%d + %d/%d" % (a, b, c, d), lambda a, b, c, d: Fr(a, b) + Fr(c, d), {
        "Adds the numerators and adds the denominators": lambda a, b, c, d: Fr(a + c, b + d), "Finds a common denominator, but leaves the numerators as they were": lambda a, b, c, d: Fr(a + c, b * d // math.gcd(b, d)), "Multiplies the fractions": lambda a, b, c, d: Fr(a * c, b * d),
        "Adds the numerators and keeps the larger denominator": lambda a, b, c, d: Fr(a + c, max(b, d))}),
    "Dividing fractions": (lambda r: (r.randint(1, 7), r.randint(2, 9), r.randint(1, 7), r.randint(2, 9)), lambda a, b, c, d: "%d/%d ÷ %d/%d" % (a, b, c, d), lambda a, b, c, d: Fr(a * d, b * c), {
        "Turns the first fraction upside down instead of the second": lambda a, b, c, d: Fr(b * c, a * d), "Multiplies without turning a fraction upside down": lambda a, b, c, d: Fr(a * c, b * d), "Turns both fractions upside down": lambda a, b, c, d: Fr(b * d, a * c)}),
    "Order of operations": (lambda r: (r.randint(2, 15), r.randint(2, 12), r.randint(2, 9), r.randint(1, 9)), lambda a, b, c, d: "%d + %d x %d - %d" % (a, b, c, d), lambda a, b, c, d: a + b * c - d, {
        "Works strictly from left to right": lambda a, b, c, d: (a + b) * c - d, "Adds and subtracts first, then multiplies": lambda a, b, c, d: (a + b) * (c - d), "Subtracts before multiplying, then adds": lambda a, b, c, d: a + b * (c - d)}),
    "Negative numbers": (lambda r: (-r.randint(2, 15), -r.randint(2, 15), r.randint(2, 12)), lambda a, b, c: "%d - (%d) + %d" % (a, b, c), lambda a, b, c: a - b + c, {
        "Reads 'minus a negative number' as taking it away": lambda a, b, c: a + b + c, "Ignores the sign of the first number": lambda a, b, c: -a - b + c, "Ignores every minus sign and adds": lambda a, b, c: -a - b + c + 0 if False else abs(a) + abs(b) + abs(c) + 0, "Takes the last number away instead of adding it": lambda a, b, c: a - b - c}),
    "Linear equations": (lambda r: (lambda a, x, b: (a, b, a * x + b))(r.randint(2, 9), r.randint(2, 12), r.randint(2, 20)), lambda a, b, c: "%dx + %d = %d, x = ?" % (a, b, c), lambda a, b, c: Fr(c - b, a), {
        "Adds the constant to the other side instead of taking it away": lambda a, b, c: Fr(c + b, a), "Subtracts the coefficient of x instead of dividing by it": lambda a, b, c: Fr(c - b - a), "Divides only the right-hand number by the coefficient, then takes away the constant": lambda a, b, c: Fr(c, a) - b, "Multiplies by the coefficient instead of dividing": lambda a, b, c: Fr((c - b) * a)}),
    "Expanding brackets (value for the x given)": (lambda r: (r.randint(2, 9), r.randint(2, 9), r.randint(2, 12), r.randint(2, 6)), lambda a, b, c, x: "%d(%dx + %d) with x = %d" % (a, b, c, x), lambda a, b, c, x: a * (b * x + c), {
        "Multiplies only the first term in the brackets": lambda a, b, c, x: a * b * x + c, "Multiplies only the last term in the brackets": lambda a, b, c, x: b * x + a * c, "Adds the number outside the brackets instead of multiplying": lambda a, b, c, x: a + b * x + c, "Reads bx as b followed by the digit of x": lambda a, b, c, x: a * (b * 10 + x + c)}),
    "Powers": (lambda r: (r.randint(2, 9), r.randint(3, 5), r.randint(2, 9)), lambda a, n, c: "%d^%d + %d" % (a, n, c), lambda a, n, c: a ** n + c, {
        "Multiplies the base by the exponent": lambda a, n, c: a * n + c, "Swaps base and exponent": lambda a, n, c: n ** a + c, "Adds before raising to the power": lambda a, n, c: (a + c) ** n, "Multiplies one time too few": lambda a, n, c: a ** (n - 1) + c}),
    "Percentage increase": (lambda r: (r.randrange(40, 900, 20), r.choice([5, 10, 15, 20, 25, 30, 35, 40, 60])), lambda a, p: "%d increased by %d%%" % (a, p), lambda a, p: Fr(a * (100 + p), 100), {
        "Gives only the increase, not the new amount": lambda a, p: Fr(a * p, 100), "Adds the percentage as if it were a plain number": lambda a, p: Fr(a + p), "Decreases instead of increasing": lambda a, p: Fr(a * (100 - p), 100), "Divides by the percentage and adds the result": lambda a, p: a + Fr(a, p)}),
    "Area of a triangle (cm)": (lambda r: (r.randint(3, 24), r.randint(3, 24), r.randint(25, 40)), lambda b, h, s: "base %d, height %d, longest side %d" % (b, h, s), lambda b, h, s: Fr(b * h, 2), {
        "Forgets to halve": lambda b, h, s: Fr(b * h), "Adds base, height and longest side": lambda b, h, s: Fr(b + h + s), "Multiplies the base by the longest side and halves": lambda b, h, s: Fr(b * s, 2), "Adds base and height and halves": lambda b, h, s: Fr(b + h, 2)}),
    "Median of a list": (lambda r: tuple(r.sample(range(2, 60), 7)), lambda *v: ", ".join(map(str, v)), lambda *v: sorted(v)[3], {
        "Takes the middle number without sorting": lambda *v: v[3], "Gives the mean, rounded to one decimal": lambda *v: Decimal(sum(v) / 7).quantize(Decimal("0.1"), ROUND_HALF_UP), "Takes the number halfway between the smallest and the largest": lambda *v: Fr(min(v) + max(v), 2), "Gives the difference between the largest and the smallest": lambda *v: max(v) - min(v)}),
    "Adding times (hours and minutes)": (lambda r: (r.randint(1, 6), r.randint(25, 58), r.randint(1, 5), r.randint(25, 58)), lambda a, b, c, d: "%d h %02d min + %d h %02d min" % (a, b, c, d), lambda a, b, c, d: (a + c) * 60 + b + d, {
        "Carries at 100 minutes instead of 60": lambda a, b, c, d: ("m", a + c + (b + d) // 100, (b + d) % 100), "Drops the full hour that the minutes make": lambda a, b, c, d: (a + c) * 60 + (b + d) % 60, "Adds the hours only and keeps the larger minutes": lambda a, b, c, d: (a + c) * 60 + max(b, d), "Adds one hour too many": lambda a, b, c, d: (a + c + 1) * 60 + b + d}),
}
def shown(topic, v):
    if topic.startswith("Adding times"): h, m = (v[1], v[2]) if isinstance(v, tuple) else divmod(v, 60); return "%d h %02d min" % (h, m)
    if isinstance(v, Fr):
        if v.denominator == 1: return str(v.numerator)
        return fr(v.numerator, v.denominator) if "fraction" in topic or topic == "Linear equations" else dec(round(float(v), 2))
    return str(v)
@family("pupil_mistake", "curriculum-assessment", "choice", "arithmetic", "compute", "What did this pupil do in all three answers?", {},
        "The pupil is code: it works out the answers with one wrong method, or correctly. Every other option gives another answer to at least one of the three questions.", ["instinctbench-education-cases"], numeric=True, cap=12000, decision="Find the misunderstanding behind a pupil's wrong answers before teaching it again")
def _():
    N = "Makes no mistake: all three answers are right"
    for i in range(14000):
        r = rng("mistake", i); T = r.choice(sorted(MIS)); draw, show, right, M = MIS[T]; Q = [draw(r) for _ in range(3)]; A = {N: right, **M}; names = sorted(M); w = N if r.random() < .16 else r.choice(names); res = {k: [shown(T, f(*q)) for q in Q] for k, f in A.items()}
        if len({tuple(v) for v in res.values()}) < len(res) or len({show(*q) for q in Q}) < 3 or (w != N and sum(a != b for a, b in zip(res[w], res[N])) < 2) or any(v.startswith("-") and T != "Negative numbers" and T != "Order of operations" for v in res[w]): continue
        o, l = lettered(r, w, [k for k in A if k != w]); yield Cand(str(i), "%s\n%s" % (T, "\n".join("%d) %s   Pupil's answer: %s" % (j + 1, show(*q), a) for j, (q, a) in enumerate(zip(Q, res[w])))), l, o, str(i), HERE, {"method": w, "right_answers": res[N]})

OUL = "https://archive.ics.uci.edu/dataset/349/open+university+learning+analytics+dataset"; ENDS = {"2013B": "2013-10", "2013J": "2014-06", "2014B": "2014-10", "2014J": "2015-06"}
def learners(): return rows("select * from {open-university-learning-analytics} order by learner, module, presentation")
@family("coursework_reaches_pass", "curriculum-assessment", "choice", "injected_error", "compute", "Does this learner's coursework average reach the pass mark shown? The average is the sum of weight times score, divided by 100. Work not handed in counts as 0. A score that is still missing from the record can be anything from 0 to 100.",
        {"yes": "Yes, whatever the missing score is, if one is missing", "no": "No, whatever the missing score is, if one is missing", "unknown": "The record does not say: it depends on a missing score"},
        "Computed by code from the weights and scores in the Open University's records. Code set the pass mark near the average, so it is not the university's own. In most items code also took out one score. The third answer is for records where that score decides. The work is listed in mixed order.", ["open-university-learning-analytics"], numeric=True, decision="Decide who has passed the coursework, and whose record is incomplete")
def _():
    for x in learners():
        P = [a for a in json.loads(x["plan"]) if a["type"] != "Exam" and a["weight"] > 0]; W = [dict(a) for a in json.loads(x["work"] or "[]") if a["type"] != "Exam" and a["weight"] > 0 and a["score"] is not None]
        if abs(sum(a["weight"] for a in P) - 100) > .01 or len(W) < 2 or len(P) > 12: continue
        L, U = [], W[:]
        for a in P:
            j = next((k for k, b in enumerate(U) if (b["type"], b["due"], b["weight"]) == (a["type"], a["due"], a["weight"])), None); L.append([a["type"], a["weight"], U.pop(j)["score"] if j is not None else None])
        if U: continue
        av = sum(w * (s or 0) for _, w, s in L) / 100; r = rng("pass", x["learner"], x["module"], x["presentation"]); H = [j for j, (_, w, s) in enumerate(L) if s is not None and 3 <= w <= 12.5]; hide = r.choice(H) if H and r.random() < .93 else None
        if not H or sum(s is not None for _, _, s in L) < 4: continue       # with little work handed in the answer is plain from the pass mark alone
        lo = av if hide is None else av - L[hide][1] * L[hide][2] / 100; hi = lo if hide is None else lo + L[hide][1]; lab = r.choice(["yes", "no"] if hide is None else ["yes", "no", "unknown", "unknown"]); gap = r.uniform(.3, 1.3)
        mark = round(lo - gap) if lab == "yes" else round(hi + gap) if lab == "no" else round(r.choice([lo + gap, hi - gap]))
        if not 15 <= mark <= 90 or min(abs(mark - lo), abs(mark - hi)) < .3 or lab != ("yes" if mark < lo else "no" if mark > hi else "unknown"): continue
        T = ["%s %d, weight %g%%: %s" % ("Assignment" if t == "TMA" else "Computer-marked test", sum(1 for u in L[:j + 1] if u[0] == t), w, "score missing from the record" if j == hide else ("not handed in" if s is None else "%g" % s)) for j, (t, w, s) in enumerate(L)]
        yield Cand(x["learner"], "Pass mark: %d\n" % mark + "\n".join(r.sample(T, len(T))), lab, None, "%s/%s/%s" % (x["module"], x["presentation"], x["learner"]), OUL, {"average": round(av, 2), "lowest": round(lo, 2), "highest": round(hi, 2), "taken_out": None if hide is None else T[hide].split(":")[0] + ": %g" % L[hide][2]}, "", ENDS[x["presentation"]])

RES = {"distinction": "Passes with distinction", "pass": "Passes", "fail": "Stays to the end and fails", "withdrawn": "Withdraws before the end"}
@family("learner_course_result", "curriculum-assessment", "choice", "later_record", "forecast", "Eight weeks into this distance course, how will it end for this learner?", RES,
        "The final result in the Open University's records. The content holds only what was on record on day 56, and learners who had already left are not included. The publisher de-identified the records. Age, gender, region, deprivation and disability are neither shown nor kept.", ["open-university-learning-analytics"], numeric=True, decision="Decide which adult learners a tutor calls first")
def _():
    for x in learners():
        if (x["left_day"] is not None and x["left_day"] <= 56) or x["registered"] is None or x["registered"] > 0: continue
        C = {c["w"]: c["c"] for c in json.loads(x["clicks"] or "[]")}; K = [C.get(w, 0) for w in range(8)]; P = [a for a in json.loads(x["plan"]) if a["type"] != "Exam" and a["due"] is not None and a["due"] <= 56]; U = [a for a in json.loads(x["work"] or "[]") if a["type"] != "Exam"]; T = []
        if not P: continue
        for a in P:
            j = next((k for k, b in enumerate(U) if (b["type"], b["due"], b["weight"]) == (a["type"], a["due"], a["weight"]) and b["sent"] is not None and b["sent"] <= 56), None); b = U.pop(j) if j is not None else None; late = b["sent"] - a["due"] if b else 0
            T.append("- %s due on day %d, weight %g%%: %s" % ("assignment" if a["type"] == "TMA" else "computer-marked test", a["due"], a["weight"], "not handed in" if not b else "%s%s" % ("score %g" % b["score"] if b["score"] is not None else "handed in, no score", ", carried over from an earlier attempt" if b["banked"] == "1" else ", %d day%s late" % (late, "" if late == 1 else "s") if late > 0 else "")))
        yield Cand(x["learner"], "Course: %d days, module %s\nStudying %d credits in all this year; earlier attempts at this course: %d\nRegistered %d days before the start\nClicks in the online course, weeks 1 to 8: %s\nWork due so far:\n%s" % (x["run_days"], x["module"], x["credits"], x["attempts"], -x["registered"], ", ".join(map(str, K)), "\n".join(T)),
                   x["final_result"].lower(), None, "%s/%s/%s" % (x["module"], x["presentation"], x["learner"]), OUL, {"final_result": x["final_result"], "left_on_day": x["left_day"]}, "", ENDS[x["presentation"]])

# ================================================================ college finance, student aid and evidence

SEC = {"1": "Public, four years or more", "2": "Private non-profit, four years or more", "3": "Private for-profit, four years or more", "4": "Public, two years", "5": "Private non-profit, two years", "6": "Private for-profit, two years", "7": "Public, under two years", "8": "Private non-profit, under two years", "9": "Private for-profit, under two years"}
LOC = {"1": "city", "2": "suburb", "3": "town", "4": "rural area"}
TOT = {"F1A": ("F1D01", "F1D02", "F1A06", "F1A13"), "F2": ("F2B01", "F2B02", "F2A02", "F2A03"), "F3": ("F3B01", "F3B02", "F3A01", "F3A02")}
def finance():
    """{(college, fiscal year): (form, first release, final figures)}"""
    return {(x["unitid"], x["fy"]): (x["form"], json.loads(x["first"]), json.loads(x["revised"] or x["first"])) for x in rows("select * from {nces-ipeds-finance} order by unitid, fy, form")}
@family("college_closes_within_three_years", "college-finance-evidence", "noul", "later_record", "forecast", "Will this US college close within the next three years?", {"yes": "Yes, it closes", "no": "No, it is still open three years later"},
        "Later yearly files of the federal college survey: whether the college is listed as closed or out of business in one of the next three. Colleges merged into another one are left out.", ["nces-ipeds-colleges", "nces-ipeds-finance"], numeric=True, natural={"yes": .066, "no": .934}, decision="Pick the colleges whose finances and teach-out plans a regulator reviews first")
def _():
    U, M = defaultdict(dict), finance()
    for x in rows("select * from {nces-ipeds-colleges} where sector between '1' and '9' order by unitid, year"): U[x["unitid"]][x["year"]] = x
    for u, V in U.items():
        r = rng("close", u); gone = min((y for y, x in V.items() if x["act"] in ("M", "D")), default=None); live = [y for y, x in V.items() if x["act"] in ("A", "N", "R") and x["enrolment"] != "{}"]
        if any(x["act"] == "C" for x in V.values()): continue
        Y = [y for y in live if y >= 2010 and (gone - 3 <= y < gone if gone else y + 3 in V and V[y + 3]["act"] in ("A", "N", "R") and y <= 2021)]; r.shuffle(Y)
        for y in Y[:2]:
            x = V[y]; E = [(t, json.loads(V[t]["enrolment"]).get("1")) for t in (y - 2, y - 1, y) if t in V]; E = [(t, e) for t, e in E if e is not None]
            if len(E) < 2: continue
            F = []
            for t in (y - 1, y):
                m = M.get((u, t))
                if m: a = [m[2].get(k) for k in TOT[m[0]]]; F.append("Fiscal year %d: revenue %s, expenses %s, assets %s, debts and other liabilities %s" % (t, *[money(v) if v is not None else "not given" for v in a]))
            if not F or all("revenue not given, expenses not given" in z for z in F): F = ["Money: no figures in the survey under this college's own name"]
            yield Cand(u, "%s%s, in a %s, state %s%s\nStudents each autumn: %s\n%s" % (SEC[x["sector"]], "" if x["degree"] != "2" else ", no degrees", LOC.get(x["locale"][:1], "place not given"), x["state"], "; part of a larger system or company" if x["multi"] == "1" else "", "; ".join("%d: %s" % (t, num(e)) for t, e in E), "\n".join(F)),
                       "yes" if gone else "no", None, "%s/%d" % (u, y), IPH, {"college": u, "listed_as_closed_in": gone, "closing_date": V[gone]["closed"] if gone else None, "active_in": None if gone else y + 3}, "", str(gone or y + 3))

LINES = [("First-time degree students", "4", "24", "44"), ("Transfer-in degree students", "19", "39", "59"), ("Continuing degree students", "20", "40", "60"), ("All degree-seeking undergraduates", "3", "23", "43"), ("Undergraduates not seeking a degree", "11", "31", "51"), ("All undergraduates", "2", "22", "42"), ("Graduate students", "12", "32", "52"), ("All students", "1", "21", "41")]
@family("enrolment_table_adds_up", "college-finance-evidence", "noul", "injected_error", "verify", "Do all rows and all totals of this enrolment table add up? Every row must be full-time plus part-time. The first three lines make up the degree-seeking undergraduates, those plus the students not seeking a degree make up all undergraduates, and those plus graduates make up all students.", {"yes": "Yes, everything adds up", "no": "No, one figure is wrong"},
        "Fall enrolment tables as US colleges reported them, checked by code. In half of them code changed one figure.", ["nces-ipeds-colleges"], numeric=True, decision="Accept or return an enrolment return before it is filed")
def _():
    for x in rows("select unitid, year, enrolment, state, sector from {nces-ipeds-colleges} where length(enrolment)>60 and hash(unitid || year) % 10 < 4 order by unitid, year"):
        e = json.loads(x["enrolment"]); T = [[n, *[int(e.get(c, 0)) for c in (f, p, t)]] for n, t, f, p in LINES]; D = {n: v for n, *v in T}; s = lambda a, b, c: all(D[a][i] + D[b][i] == D[c][i] for i in range(3)); r = rng("enrol", x["unitid"], x["year"])
        if D["All students"][2] < 150 or any(f + p != t for _, f, p, t in T) or not all(sum(T[k][i] for k in (0, 1, 2)) == T[3][i] for i in (1, 2, 3)) or not s("All degree-seeking undergraduates", "Undergraduates not seeking a degree", "All undergraduates") or not s("All undergraduates", "Graduate students", "All students"): continue
        T = [t for t in T if t[3]]; ev = {"changed": "nothing"}; lab = "yes"
        if len(T) < 5: continue
        if r.random() < .5:
            C = [(i, j) for i, t in enumerate(T) for j in (1, 2, 3) if t[j] >= 20]; i, j = r.choice(C); o = T[i][j]
            for _ in range(20):
                v, k = corrupt(r, o)
                if v > 0 and k in ("digit", "swap") and abs(v - o) >= 2: break
            else: continue
            T[i][j] = int(v); lab = "no"; ev = {"changed": "%s, %s" % (T[i][0], ("full-time", "part-time", "total")[j - 1]), "from": o, "to": int(v)}
        yield Cand(x["unitid"], "Autumn %d, %s\nStudents | full-time | part-time | total\n%s" % (x["year"], SEC.get(x["sector"], "college").lower(), "\n".join("%s | %s | %s | %s" % (n, num(a), num(b), num(c)) for n, a, b, c in T)), lab, None, "%s/%d" % (x["unitid"], x["year"]), IPH, {"college": x["unitid"], **ev}, "", str(x["year"] + 1))

PART = {"F1A": {"Expenses by purpose": [("Instruction", "F1C011"), ("Research", "F1C021"), ("Public service", "F1C031"), ("Academic support", "F1C051"), ("Student services", "F1C061"), ("Institutional support", "F1C071"), ("Scholarships, net", "F1C101"), ("Auxiliary enterprises", "F1C111"), ("Hospitals", "F1C121"), ("Independent operations", "F1C131"), ("Other", "F1C141"), ("Total", "F1C191")],
                "Revenue": [("Tuition and fees, net", "F1B01"), ("Federal operating grants", "F1B02"), ("State operating grants", "F1B03"), ("Local and private operating grants", "F1B04"), ("Auxiliary enterprises", "F1B05"), ("Hospitals", "F1B06"), ("Total operating revenue", "F1B09"), ("State appropriations", "F1B11"), ("Local appropriations and taxes", "F1B12"), ("Federal non-operating grants", "F1B13"), ("Gifts", "F1B16"), ("Investment income", "F1B17"), ("Total non-operating revenue", "F1B19")],
                "Assets and liabilities": [("Current assets", "F1A01"), ("Non-current assets", "F1A05"), ("Total assets", "F1A06"), ("Current liabilities", "F1A09"), ("Long-term debt", "F1A10"), ("Non-current liabilities", "F1A12"), ("Total liabilities", "F1A13"), ("Net position", "F1A18")]},
        "F2": {"Expenses by purpose": [("Instruction", "F2E011"), ("Research", "F2E021"), ("Public service", "F2E031"), ("Academic support", "F2E041"), ("Student services", "F2E051"), ("Institutional support", "F2E061"), ("Auxiliary enterprises", "F2E071"), ("Grant aid, net", "F2E081"), ("Hospitals", "F2E091"), ("Independent operations", "F2E101"), ("Other", "F2E121"), ("Total", "F2E131")],
               "Revenue": [("Tuition and fees", "F2D01"), ("Federal grants", "F2D05"), ("State grants", "F2D06"), ("Private gifts and grants", "F2D08"), ("Investment return", "F2D10"), ("Educational sales", "F2D11"), ("Auxiliary enterprises", "F2D12"), ("Hospitals", "F2D13"), ("Other", "F2D15"), ("Total", "F2D16")],
               "Assets and liabilities": [("Long-term investments", "F2A01"), ("Property and equipment, net", "F2A19"), ("Total assets", "F2A02"), ("Total liabilities", "F2A03"), ("Unrestricted net assets", "F2A04"), ("Restricted net assets", "F2A05"), ("Total net assets", "F2A06")]},
        "F3": {"Expenses by purpose": [("Instruction", "F3E011"), ("Academic support", "F3E03A1"), ("Student services", "F3E03B1"), ("Institutional support", "F3E03C1"), ("Auxiliary enterprises", "F3E041"), ("Grant aid, net", "F3E051"), ("Other", "F3E061"), ("Total", "F3E071")],
               "Revenue": [("Tuition and fees", "F3D01"), ("Federal grants", "F3D02"), ("State and local grants", "F3D03"), ("Private gifts and grants", "F3D04"), ("Investment income", "F3D05"), ("Educational sales", "F3D06"), ("Auxiliary enterprises", "F3D07"), ("Other", "F3D08"), ("Total", "F3D09")],
               "Assets and liabilities": [("Total assets", "F3A01"), ("Total liabilities", "F3A02"), ("Total equity", "F3A03")]}}
@family("real_college_figure_corrected", "college-finance-evidence", "noul", "later_record", "verify", "A US college filed the figures in the last column. Did it later correct any of them by more than 5%?", {"yes": "Yes, at least one figure was corrected", "no": "No, the figures stood"},
        "The first and the revised release of the federal finance survey for the same year, compared by code. The content shows the first release. A corrected figure differs by more than 5% and by more than $50,000 in the revised release.", ["nces-ipeds-finance"], numeric=True, balance=1.0, real=True, natural={"yes": .008, "no": .992}, decision="Send a finance return back with a question before it is published")
def _():
    M = finance(); n = Counter()
    for (u, y), (f, a, b) in M.items():
        q = M.get((u, y - 1))
        if y > 2022 or not q or q[0] != f: continue
        for part, L in PART[f].items():
            K = [(t, k) for t, k in L if a.get(k) or q[2].get(k)]; C = [(t, k) for t, k in K if k in a and k in b and abs(a[k] - b[k]) > max(50000, .05 * max(abs(a[k]), abs(b[k])))]; r = rng("fix", u, y, part)
            if len(K) < 4 - (f == "F3") or any(k not in a or k not in q[2] for _, k in K): continue
            if not C and a != b: continue
            n["yes" if C else "no"] += 1
            if not C and r.random() > .05: continue
            yield Cand(u, "%s, in dollars\nLine | fiscal year %d | fiscal year %d, as filed\n%s" % (part, y - 1, y, "\n".join("%s | %s | %s" % (t, num(q[2][k]), num(a[k])) for t, k in K)), "yes" if C else "no", None, "%s/%d/%s/%s" % (u, y, f, part.split()[0]), IPH, {"college": u, "corrected": {t: [a[k], b[k]] for t, k in C}}, "", str(y + 2))
    if os.environ.get("EDU_COUNT"): print("real_college_figure_corrected", n)

@family("aid_return_on_withdrawal", "college-finance-evidence", "choice", "arithmetic", "compute", "The student withdrew. How much federal aid must the college itself send back under the rule shown?", {},
        "Computed by code from a generated case under a short form of 34 CFR 668.22, printed in the content. Wrong options follow usual slips: using all the aid, counting the break, mixing up earned and unearned, or missing the 60% line.", ["instinctbench-education-cases"], numeric=True, cap=6000, decision="Work out the refund of federal aid when a student leaves mid-term")
def _():
    for i in range(7000):
        r = rng("r2t4", i); s = dt.date(r.choice([2024, 2025, 2026]), r.choice([1, 8, 9]), r.randint(5, 28)); n = r.randint(98, 118); e = s + dt.timedelta(n - 1); br = r.choice([0, 0, 7, 9, 5]); b0 = s + dt.timedelta(r.randint(35, 60)); last = s + dt.timedelta(r.randint(8, int(n * .75))); b1 = b0 + dt.timedelta(br - 1) if br else None
        if br and b0 <= last <= b1: continue
        days = n - br; done = (last - s).days + 1 - (br if br and last > b1 else 0); p = round(done / days * 100, 1)
        if abs(p - 60) < .4: continue
        grant, loan = r.randrange(800, 3700, 50), r.randrange(0, 5500, 250); aid = grant + loan; ch = r.randrange(1500, 12000, 25); u = 0 if p > 60 else round(100 - p, 1); f = lambda pct, base: round(pct / 100 * base + 1e-9, 2); right = min(f(u, aid), f(u, ch)); raw = round(100 - round(((last - s).days + 1) / n * 100, 1), 1); nat = round(100 - p, 1)
        W = [f(nat, aid), f(nat, ch), min(f(p, aid), f(p, ch)), min(f(raw, aid), f(raw, ch)), 0.0, max(f(nat, aid), f(nat, ch)), f(p, aid)]; O = []
        for w in W:
            if all(abs(w - o) > 2 for o in O + [right]): O.append(w)
        if len(O) < 3: continue
        o, l = lettered(r, money(right, 2), [money(w, 2) for w in O[:4]])
        yield Cand(str(i), "Term: %s to %s%s\nLast day attended: %s\nFederal aid paid out for the term: grants %s, loans %s\nTuition and fees charged for the term: %s\n\nRule: Percent completed is the days from the start to the last day attended, both counted, over all days of the term, rounded to one decimal. Days of a scheduled break are not counted in either. Above 60%%, all aid is earned and nothing goes back. Otherwise the rest up to 100%% is the unearned percent. The college returns the unearned percent of the aid or of the charges, whichever is less." % (
            day(s), day(e), ", with a break from %s to %s" % (day(b0), day(b1)) if br else ", no break", day(last), money(grant), money(loan), money(ch)), l, o, str(i), HERE, {"days_completed": done, "days_in_term": days, "percent_completed": p, "unearned_percent": u, "return": right})

WWC = "https://ies.ed.gov/ncee/wwc"; fl = lambda v: float(v) if v not in ("", None) else None
def findings():
    for x in rows("select * from {wwc-study-findings} order by cast(FindingID as int)"):
        x["rating"] = x["Finding_Rating"] or {"Meets WWC standards without reservations": "1", "Meets WWC standards with reservations": "2"}.get(x["study_study_rating"], ""); yield x
def about(x): return "Programme: %s\nCompared with: %s\nOutcome: %s, measured by %s" % (clean(x["Intervention_Name"], 120), clean(x["Comparison"] if (x["Comparison"] or "").lower() not in ("", "unknown") else "not stated", 80).lower(), clean(x["Outcome_Domain"]).lower(), clean(x["Outcome_Measure"], 120))
@family("study_evidence_tier", "college-finance-evidence", "choice", "arithmetic", "compute", "Which federal evidence tier does this finding reach? A tier needs a statistically significant (p below 0.05) positive effect in a study that meets the standards. With at least 350 students and more than one site it is tier 1 if the study meets the standards without reservations, and tier 2 if with reservations. Otherwise it is tier 3.",
        {"1": "Tier 1, strong evidence", "2": "Tier 2, moderate evidence", "3": "Tier 3, promising evidence", "none": "No tier"},
        "Computed by code from fields the What Works Clearinghouse published for the finding, under the rule in the question, a short form of the evidence tiers in federal education law. Where the Clearinghouse printed a tier itself and it differs, the finding is left out.", ["wwc-study-findings"], numeric=True, balance=2.0, decision="Decide whether a programme qualifies for money reserved for proven programmes")
def _():
    for x in findings():
        n, es, p = fl(x["Outcome_Sample_Size"]), fl(x["Effect_Size_WWC"]), fl(x["p_Value_WWC"])
        if None in (n, es, p) or x["rating"] not in ("1", "2") or x["study_multisite"] not in ("True", "False") or abs(p - .05) < .001 or es == 0 or (x["Is_Statistically_Significant"] == "True") != (p < .05): continue
        t = "none" if p >= .05 or es < 0 else x["rating"] if n >= 350 and x["study_multisite"] == "True" else "3"
        if x["ESSA_Rating"] and x["ESSA_Rating"][-1] != t: continue
        yield Cand(x["ReviewID"], "%s\nDesign: %s, meets the standards %s reservations\nStudents: %s, at %s\nEffect size: %.2f (positive favours the programme)\np-value: %s" % (about(x), clean(x["study_study_design"]).lower() or "not stated", "without" if x["rating"] == "1" else "with", num(n), "more than one site" if x["study_multisite"] == "True" else "one site", es, "below 0.001" if p < .001 else "%.3f" % p), t, None, x["FindingID"], WWC + (x["study_study_page_url"] or "/StudyFindings"),
                   {"finding": x["FindingID"], "rating": x["rating"], "published_tier": x["ESSA_Rating"], "multisite": x["study_multisite"], "p": p}, "", (lambda d: "%s-%02d-%02d" % (d[2][:4], int(d[0]), int(d[1])) if len(d) == 3 else "")((x["study_revieweddate"] or "").split(" ")[0].split("/")))

@family("effect_size_from_scores", "college-finance-evidence", "choice", "arithmetic", "compute", "What is the effect size of this programme: the difference between the two means, in pooled standard deviations, with a plus sign if the programme group scored higher?", {},
        "Hedges' g, computed by code from the published means, standard deviations and group sizes. Only findings where the What Works Clearinghouse printed the same effect size (within 0.01) are used. Wrong options follow usual slips.", ["wwc-study-findings"], numeric=True, decision="Read how large a tested programme's effect was before buying it")
def _():
    for x in findings():
        a = [fl(x[k]) for k in ("Intervention_Mean", "Comparison_Mean", "Intervention_Standard_Deviation", "Comparison_Standard_Deviation", "Outcome_Measure_Intervention_Sample_Size", "Outcome_Measure_Comparison_Sample_Size", "Effect_Size_WWC")]
        if None in a or min(a[2:6]) <= 0 or min(a[4:6]) < 3: continue
        m, c, s, t, n, k, es = a; sp = (((n - 1) * s * s + (k - 1) * t * t) / (n + k - 2)) ** .5; g = (m - c) / sp * (1 - 3 / (4 * (n + k) - 9))
        if abs(g - es) > .01 or abs(g) < .03 or abs(g) > 3: continue
        r = rng("es", x["FindingID"]); W = [-g, (m - c) / (sp * (1 / n + 1 / k) ** .5), (m - c) / (s + t), g * 2 + .05, g / 2, m - c, (m - c) / c if c else 9, -g / 2, g + .3, g - .3]; O = []
        for w in W:
            if abs(w) < 100 and abs(w - g) >= max(.05, .15 * abs(g)) and all(abs(w - o) >= .04 for o in O): O.append(w)
        O = O[:2] + r.sample(O[2:], min(2, len(O) - 2)) if len(O) > 2 else O
        if len(O) < 3: continue
        o, l = lettered(r, "%+.2f" % g, ["%+.2f" % w for w in O]); q = lambda v: ("%.3f" % v).rstrip("0").rstrip(".")
        yield Cand(x["ReviewID"], "%s\nProgramme group: mean %s, standard deviation %s, %s students\nComparison group: mean %s, standard deviation %s, %s students" % (about(x), q(m), q(s), num(n), q(c), q(t), num(k)), l, o, x["FindingID"], WWC + (x["study_study_page_url"] or "/StudyFindings"), {"finding": x["FindingID"], "g": round(g, 4), "published_effect_size": es}, "", "")

# ================================================================ schools: closures and disputes about places

@family("us_school_closes_next_year", "school-oversight", "noul", "later_record", "forecast", "Will this US public school be closed by the next school year?", {"yes": "Yes, it closes", "no": "No, it stays open"},
        "The next yearly directory of US public schools: whether it lists the school as closed or as open. A school that a district merges or replaces also counts as closed there.", ["nces-public-schools"], numeric=True, natural={"yes": .008, "no": .992}, decision="Warn families and staff early, and plan places when schools close")
def _():
    Y = defaultdict(dict)
    for x in rows("select * from {nces-public-schools} order by school, year"): Y[x["year"]][x["school"]] = x
    n = Counter()
    for y in sorted(Y)[:-1]:
        D = defaultdict(list)
        for x in Y[y].values():
            if x["status"] != "Closed" and x["pupils"]: D[x["district"]].append(x)
        P = {d: sum(x["pupils"] for x in v) for d, v in D.items()}; Q = defaultdict(float)
        for x in Y.get(y - 1, {}).values(): Q[x["district"]] += x["pupils"] or 0
        for s, x in Y[y].items():
            z = Y[y + 1].get(s)
            if not z or x["status"] in ("Closed", "Inactive", "Future") or not x["pupils"] or z["status"] not in ("Open", "Closed"): continue
            l = "yes" if z["status"] == "Closed" else "no"; n[l] += 1
            if l == "no" and rng("school", s, y).random() > .06: continue
            H = [(t, Y[t][s]["pupils"]) for t in (y - 2, y - 1, y) if t in Y and s in Y[t] and Y[t][s]["pupils"]]; o = [w for w in D[x["district"]] if w["school"] != s and w["level"] == x["level"]]; g = lambda v: {"PK": "pre-kindergarten", "KG": "kindergarten", "UG": "ungraded"}.get(v, "grade " + v.lstrip("0"))
            yield Cand(s, "School year ending in %d, state %s\n%s%s, %s\nPupils: %s\nTeachers: %s\nOther open schools of the same level in the district: %d%s\nPupils in the whole district: %s%s" % (y, x["state"], x["type"], ", charter school" if x["charter"] == "Yes" else "", g(x["low"]) if x["low"] == x["high"] else "%s to %s" % (g(x["low"]), g(x["high"])), "; ".join("%d: %s" % (t, num(int(v))) for t, v in H),
                       num(round(x["teachers"], 1)) if x["teachers"] else "not given", len(o), ", with %s pupils on average" % num(round(sum(w["pupils"] for w in o) / len(o))) if o else "", num(int(P[x["district"]])), " (%+.1f%% in a year)" % (100 * (P[x["district"]] / Q[x["district"]] - 1)) if Q.get(x["district"]) else ""),
                       l, None, "%s/%d" % (s, y), "https://nces.ed.gov/ccd/schoolsearch/school_detail.asp?ID=" + s, {"school": s, "status_next_year": z["status"], "effective": z["effective"]}, "", str(y + 1))
    if os.environ.get("EDU_COUNT"): print("us_school_closes_next_year", n)

HEAD = re.compile(r"(?i)^(determination|the referral|the objections?(?: and (?:background|referral))?|introduction|the proposed variations?|the request|background(?: and .{4,30})?|jurisdiction.*|procedure.*|consideration.*|summary.*|other matters.*|conclusions?|the arrangements)$"); TOLD = re.compile(r"(?i)\b(?:told|informed|advised|provided|sent) me\b|\bto me\b"); FIRST = re.compile(r"\b(?:I|[Mm]y|[Mm]e|[Tt]he adjudicator)\b|^(?:We|Our|Us)\b|\bour (?:normal|view|juris)|Determination [–-]"); RULES = re.compile(r"(?i)\b(?:conform|comply|complies|compliant|breach|justified|satisfied|unreasonable|reasonable|unfair|unclear|not clear|did not|does not meet)\b"); SAYS = re.compile(r"(?i)\b(?:objectors?|trust|school|local authority|LA|governing (?:board|body)|parish|diocese|council|it|they|he|she)\b[^.]{0,40}\b(?:says?|said|argue[sd]?|contend(?:s|ed)?|told me|explain(?:s|ed)|state[sd]?|claim(?:s|ed)?|believe[sd]?|considers|maintain(?:s|ed)?|respond(?:s|ed)|reasons?)\b")
def case_parts(t):
    """The sections of a decision that set out the case, as {section: [paragraphs]}, without the sentences in which the adjudicator speaks for himself or herself."""
    S, cur, buf = defaultdict(list), "", []
    def put():
        p = clean(" ".join(buf)); buf.clear(); p = " ".join(s for s in re.split(r"(?<=[.!?”])\s+(?=[A-Z“(])", p) if not FIRST.search(TOLD.sub("", s)))
        if len(p) > 25 and cur: S[cur].append(p)
    for l in t.split("\n"):
        l = l.strip()
        if re.fullmatch(r"(?:Page )?\d+", l): continue
        if HEAD.match(l): put(); cur = l.lower(); continue
        if re.fullmatch(r"\d{1,3}\.?", l) or re.match(r"\d{1,3}\. +[A-Z]", l): put(); l = re.sub(r"^\d{1,3}\. *", "", l)
        buf.append(l)
    put(); return S
def party(p):
    """What a side to the case is reported to say: from the sentence that names the speaker to the end of the paragraph, without unquoted sentences that weigh the case."""
    Z = re.split(r"(?<=[.!?”])\s+(?=[A-Z“(])", p); i = next((i for i, z in enumerate(Z) if SAYS.search(z)), len(Z)); o, q = [], False
    for z in Z[i:]:
        if q or SAYS.search(z) or "“" in z or not RULES.search(z): o.append(z)
        q = (q or "“" in z) and z.rfind("”") <= z.rfind("“")
    return o
PERSON = re.compile(r"\b(?:Mr|Mrs|Ms|Miss|Dr|Cllr|Councillor|Father|Fr|Rev|Reverend)\b\.? (?!Challoner|Justice)[A-Z][\w’'-]+(?: [A-Z][\w’'-]+)?|[\w.+-]+@[\w.-]+\w")
def cut(P, n):
    """Whole sentences of the paragraphs, up to n characters."""
    o = ""
    for s in re.split(r"(?<=[.!?”;:])\s+", " ".join(P)):
        if len(o) + len(s) > n: break
        o += " " + s
    return PERSON.sub("[name]", o.strip())
OUT = {"approved": "all", "upheld": "all", "partially upheld": "part", "partly upheld": "part", "part upheld": "part", "part approved": "part", "approved and not approved": "part", "not upheld": "none", "not approved": "none", "rejected": "none"}; RULED = re.compile(r"(?im)^(?:types? of decision: *)?(objections? to|variations? (?:to|of)|admissions? objections?|admissions? variations?)\b[^\n]*?[–:-]? *\b(%s)\W*$" % "|".join(sorted(OUT, key=len, reverse=True)))
@family("school_admissions_decision", "school-oversight", "choice", "publisher_field", "classify", "How did England's schools adjudicator decide this case?", {"all": "In full for the side that brought the case: the objection is upheld, or the change is approved", "part": "Partly for that side", "none": "Against that side: the objection is not upheld, or the change is not approved"},
        "The outcome printed on the decision's page on GOV.UK. The content comes from the parts of the same decision that set out the case. Code left out the ruling, the summary and every sentence in which the adjudicator speaks in the first person, but the adjudicator wrote the rest too.", ["uk-schools-adjudicator"], decision="Judge before a dispute over school places whether an objection or a change is likely to succeed")
def _():
    for x in rows("select * from {uk-schools-adjudicator} order by link"):
        L = RULED.findall(x["summary"]); m = L[0] if len(set((("obj" in a.lower()), OUT[b.lower()]) for a, b in L)) == 1 else None; k = m and ("obj" if "obj" in m[0].lower() else "var"); l = m and OUT[m[1].lower()]
        if not l or (k == "var") == ("upheld" in m[1].lower()): continue
        S = case_parts(x["text"]); get = lambda r: [p for h, v in S.items() if re.match(r, h) for p in v]
        A, B = cut(get("the referral|the objection|introduction|the proposed|the request"), 1000), cut(get("background|the arrangements"), 700); C = cut([z for p in get("consideration") for z in party(p)], 900)
        if len(A) < 120 or len(A + B + C) < 400: continue
        f = re.search(r"School type:\s*([^\n]+)", x["summary"]); g = re.search(r"School phase:\s*([^\n]+)", x["summary"])
        yield Cand(x["link"], "%s, %s\n\nThe case: %s%s%s" % ("Objection to a school's admission rules" if k == "obj" else "Request to change a school's admission rules after they were set", ", ".join(clean(v[1]).lower() for v in (g, f) if v) or "type of school not given", A, "\n\nBackground: " + B if B else "", "\n\nWhat the sides say: " + C if C else ""), l, None, x["link"], "https://www.gov.uk" + x["link"] if x["link"].startswith("/") else x["link"], {"outcome": m[1], "title": x["title"]}, "", x["date"])
