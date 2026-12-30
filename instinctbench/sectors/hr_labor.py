"""Hiring, workplace and labour: occupation codes, vacancies, pay and hours, unions, and safety at work.

No family here ranks, scores or rejects a person for a job, and none uses or guesses a protected trait. There is no open record of real hiring
decisions that could label candidate screening without copying the bias of whoever decided, so that decision is left out on purpose."""
import csv, datetime as dt, io, json, os, re, uuid, zipfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from fractions import Fraction
from ..core import *
from ..private import lists, named
from ..families.util import rows, YN
from ..sources import sector, source

sector("hr-labor", "Hiring, workplace & labor", ["5613"], "Occupation codes, vacancies, pay and working time, unions, and safety at work.", {
    "jobs-skills": "Jobs, skills & occupation codes", "recruitment": "Vacancies & job adverts", "pay-hours": "Pay, hours & leave",
    "labour-relations": "Unions & labour disputes", "workplace-safety": "Safety at work"})

GOV = "US government work"; OGL = "Open Government Licence v3.0"; OGLU = "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/"
OGC = "Open Government Licence - Canada"; OGCU = "https://open.canada.ca/en/open-government-licence-canada"
# Contact details and web addresses are cut from every free text before it is stored.
CONTACT = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+|https?://\S+|www\.\S+|\+?1?[-. (]*\d{3}[-. )]+\d{3}[-. ]+\d{4}(?:\s*(?:x|ext\.?)\s*\d+)?")
BARE = re.compile(r"(?i)(?:VA Careers - [^:]{0,60}: ?)?\[contact removed\]|\b[\w-]+(?:\.[\w-]+)*\.(?:gov|mil|com|org|net|edu)\b(?:/\S*)?|\b[\w-]{8,}\.(?:pdf|docx?)\b:?")
def scrub(t, n): return clean(CONTACT.sub("[contact removed]", re.sub(r"<[^>]+>", " ", html_(t))), n)
def html_(t):
    import html
    return html.unescape(html.unescape(str(t or "")))
def flt(x):
    try: return float(str(x).replace(",", "").replace("$", ""))
    except ValueError: return None

# ---------------------------------------------------------------- sources
@source("onet-database", "hr-labor", "US Department of Labor, O*NET", "CC BY 4.0", "https://www.onetcenter.org/license_db.html", "https://www.onetcenter.org/database.html", note="O*NET 31.1. O*NET is a trademark of USDOL/ETA. Questions, options and wording around the records are ours.")
def _(get):
    z = zipfile.ZipFile(get.file("https://www.onetcenter.org/dl_files/database/db_31_1_text.zip")); T = {}
    for n in z.namelist():
        k = n.split("/")[-1][:-4]
        if k in ("Occupation Data", "Job Zones", "Task Statements", "Tasks to DWAs", "GWAs to IWAs to DWAs", "Content Model Reference"): T[k] = list(csv.DictReader(io.StringIO(z.read(n).decode("utf-8-sig")), delimiter="\t"))
    gwa = {x["DWA Element ID"]: x["GWA Element ID"] for x in T["GWAs to IWAs to DWAs"]}; name = {x["Element ID"]: x["Element Name"] for x in T["Content Model Reference"]}; zone = {x["O*NET-SOC Code"]: x["Job Zone"] for x in T["Job Zones"]}
    occ = {x["O*NET-SOC Code"]: x for x in T["Occupation Data"]}; acts = defaultdict(set)
    for x in T["Tasks to DWAs"]: acts[x["O*NET-SOC Code"], x["Task ID"]].add(gwa[x["DWA Element ID"]])
    for x in T["Task Statements"]:
        o = occ[x["O*NET-SOC Code"]]; a = sorted(acts.get((x["O*NET-SOC Code"], x["Task ID"]), ()))
        yield {"soc": x["O*NET-SOC Code"], "title": o["Title"], "about": o["Description"], "zone": zone.get(x["O*NET-SOC Code"], ""), "task_id": x["Task ID"], "task": x["Task"], "task_type": x.get("Task Type", ""), "activities": a, "activity_names": [name[k] for k in a], "date": x.get("Date", "")}

@source("esco-occupations", "hr-labor", "European Commission, ESCO", "CC BY 4.0", "https://commission.europa.eu/legal-notice_en", "https://esco.ec.europa.eu/en/classification", note="Read from the public API, in English. The API answers slowly because every record comes in 28 languages.")
def _(get):
    def page(limit, off, tries): return get.json("https://ec.europa.eu/esco/api/search?text=&type=occupation&language=en&limit=%d&offset=%d&full=true" % (limit, off), timeout=120, tries=tries)
    def pages():
        off, total = 0, 1
        while off * 10 < total:
            try: j = page(10, off, 3); total = j["total"]; yield j
            except OSError:                                   # some pages always answer with an error: read their ten occupations one by one and leave out the one that fails
                for i in range(off * 10, off * 10 + 10):
                    try: yield page(1, i, 1)
                    except OSError: print("no answer for occupation number", i, flush=True)
            off += 1
    for j in pages():
        for x in j["_embedded"]["results"]:
            for rel in ("hasEssentialSkill", "hasOptionalSkill"):
                for s in x["_links"].get(rel, []): yield {"uri": x["uri"], "title": x["title"], "code": x.get("code", ""), "about": clean((x.get("description", {}).get("en") or {}).get("literal", ""), 900), "relation": "essential" if rel == "hasEssentialSkill" else "optional", "skill_uri": s["uri"], "skill": s["title"], "skill_type": s.get("skillType", "").split("/")[-1]}

SOC = "https://www.ons.gov.uk/methodology/classificationsandstandards/standardoccupationalclassificationsoc/soc2020/soc2020volume2codingrulesandconventions"
@source("uk-soc2020-coding-index", "hr-labor", "UK Office for National Statistics", OGL, OGLU, SOC)
def _(get):
    import duckdb
    p = get.file("https://www.ons.gov.uk/file?uri=" + SOC[23:] + "/soc2020volume2thecodingindexexcel20260827v4.xlsx", "soc.xlsx"); c = duckdb.connect(); c.execute("install excel; load excel")
    q = c.execute("select * from read_xlsx('%s', sheet='SOC2020 coding index', all_varchar=true, header=true)" % p); n = [d[0] for d in q.description]
    for r in q.fetchall():
        x = dict(zip(n, r)); yield {"id": x["UNIQUE ID"], "default_code": x["D"] or "", "code": x["SOC_2020"], "unit": x["SOC2020_unit_group_title"], "title": x["INDEXOCC_-_natural_word_order"], "index_title": x["INDEXOCC"], "add_term": x["ADD"] or "", "industry": x["IND"] or "", "see": x["SEE"] or ""}

NOC = "https://www.statcan.gc.ca/en/subjects/standard/noc/2021/indexV1"
@source("canada-noc-2021", "hr-labor", "Statistics Canada and Employment and Social Development Canada", "Statistics Canada Open Licence", "https://www.statcan.gc.ca/en/reference/licence", NOC)
def _(get):
    for x in csv.reader(io.StringIO(get.text(NOC + "/noc-2021-v1.0-elements.csv").lstrip("\ufeff"))):
        if x[0] == "5": yield {"code": x[1], "unit": x[2], "kind": x[3], "text": x[4].strip()}

@source("skills-england-standards", "hr-labor", "Skills England", OGL, OGLU, "https://skillsengland.education.gov.uk/apprenticeship-standards", note="The site's footer states the licence for all content.")
def _(get):
    for x in get.json("https://skillsengland.education.gov.uk/api/apprenticeshipstandards", timeout=300):
        t = lambda k, i, d: [{"id": y.get(i, ""), "text": clean(re.sub(r"<[^>]+>", " ", html_(y.get(d, ""))), 700)} for y in (x.get(k) or [])]
        if x.get("level") and x.get("route"): yield {"ref": x["referenceNumber"], "lars": x["larsCode"], "version": str(x.get("version", "")), "title": x["title"], "status": x["status"], "level": x["level"], "route": x["route"], "pathway": x.get("pathway") or "", "overview": clean(x.get("overviewOfRole"), 500), "summary": clean(re.sub(r"<[^>]+>", " ", html_(x.get("occupationalSummary"))), 2500), "months": x.get("typicalDuration"), "duties": t("duties", "dutyID", "dutyDetail"), "skills": t("skills", "skillId", "detail"), "url": x.get("standardPageUrl") or "", "date": str(x.get("publishDate") or x.get("lastUpdated") or "")[:10]}

UJ = "https://huggingface.co/datasets/abigailhaddad/usajobs-scraping"
UM = "2018_03 2019_05 2020_09 2021_10 2022_06 2023_03 2024_04 2024_10 2025_04 2026_02 2026_06 2026_08".split()
@source("usajobs-announcements", "hr-labor", "US Office of Personnel Management, USAJOBS (from a public copy by A. Haddad)", "US government work, copy released under CC0 1.0", UJ, UJ, note="data.usajobs.gov asks automated clients to stay away in robots.txt, so the rows come from a CC0 copy on Hugging Face that joins the announcement pages to the official historical records. We did not compare the copy with the original.")
def _(get):
    import duckdb
    C = "usajobsControlNumber positionTitle hiringDepartmentName hiringAgencyName appointmentType workSchedule serviceType payScale salaryType minimumSalary maximumSalary minimumGrade maximumGrade promotionPotential supervisoryStatus totalOpenings positionOpeningStatus announcementClosingTypeDescription positionOpenDate positionCloseDate travelRequirement securityClearance drugTestRequired occupationalSeries jobCategories hiringPaths positionLocations".split()
    for m in UM:
        p = get.file("%s/resolve/main/data/%s.parquet" % (UJ, m)); c = duckdb.execute("select %s, jobSummary, majorDuties, qualificationSummary, conditionsOfEmployment from '%s' where length(majorDuties)>200 order by md5(usajobsControlNumber) limit 9000" % (",".join(C), p)); n = [d[0] for d in c.description]
        for r in c.fetchall():
            x = dict(zip(n, r)); L = json.loads(x.pop("positionLocations") or "[]"); H = json.loads(x.pop("hiringPaths") or "[]"); S = json.loads(x.pop("jobCategories") or "[]")
            yield {**x, "n_series": len(S), "n_locations": len(L), "location": ", ".join(v for v in ((L[0].get("positionLocationCity"), L[0].get("positionLocationState")) if L else ()) if v), "paths": [h_.get("hiringPath", "") for h_ in H], "jobSummary": scrub(x["jobSummary"], 700), "majorDuties": scrub(x["majorDuties"], 2200), "qualificationSummary": scrub(x["qualificationSummary"], 1500), "conditionsOfEmployment": scrub(x["conditionsOfEmployment"], 900)}
        os.remove(p)

JB = "https://open.canada.ca/data/en/dataset/ea639e28-c0fc-48bf-b5dd-b8899bd43072"
@source("canada-job-bank-postings", "hr-labor", "Employment and Social Development Canada, Job Bank", OGC, OGCU, JB)
def _(get):
    import duckdb
    get.pause = 20                                            # the crawl delay that open.canada.ca asks for
    R = [x["url"] for x in get.json("https://open.canada.ca/data/api/3/action/package_show?id=" + JB.split("/")[-1])["result"]["resources"]]
    for m in "nov2024 dec2024 jan2025 feb2025 march2025 april2025 may2025 june2025 july2025 aug2025 sept2025 dec2025 june2026".split():
        u = next((u for u in R if re.search("-en-" + m[:3] + r"[a-z]*" + m[-4:], u)), None)
        if not u: print("no file for", m); continue
        p = get.file(u); c = duckdb.execute("""select "WIC Job Location Snapshot ID" id, trim("Job Title") title, "NOC21 Code" noc, "NOC21 Code Name" noc_name, "External Indicator" external, "First Posting Date" posted, "Education LOS" education, "Experience Level" experience, NAICS industry, "Province/Territory" province, "Employment Type" type, "Employment Term" term, "Salary Condition Detail" pay, "Salary Per" per, "Salary Minimum" lo, "Salary Maximum" hi, "Hours Per" hours_per, "Hours Minimum" h_lo, "Hours Maximum" h_hi
          from read_csv('%s', all_varchar=true, header=true, encoding='utf-16', delim='\t') where "Salary Per"<>'NA' and "External Indicator"='0' order by md5("WIC Job Location Snapshot ID") limit 40000""" % p); n = [d[0] for d in c.description]
        for r in c.fetchall(): yield {**dict(zip(n, r)), "file": u.split("/")[-1]}
        os.remove(p)

MW = "https://open.canada.ca/data/en/dataset/390ee890-59bb-4f34-a37c-9732781ef8a0"
@source("canada-minimum-wages", "hr-labor", "Employment and Social Development Canada, Labour Program", OGC, OGCU, MW)
def _(get):
    for x in csv.DictReader(io.StringIO(get.text("https://open.canada.ca/data/dataset/390ee890-59bb-4f34-a37c-9732781ef8a0/resource/2ddfbfd4-8347-467d-b6d5-797c5421f4fb/download/wages_general-2.csv").lstrip("\ufeff"))): yield {k: (v or "") for k, v in x.items() if k}

OPM = "https://www.opm.gov/policy-data-oversight/pay-leave/salaries-wages/"
@source("opm-general-schedule", "hr-labor", "US Office of Personnel Management", GOV, "https://www.opm.gov/information-management/privacy-policy/", OPM, note="Four published tables of 2024 (Chicago, Davenport, Fresno, Sacramento) are files of zero bytes and are left out.")
def _(get):
    get.pause = .5
    for y in (2024, 2025, 2026):
        for u in sorted(set(re.findall(r'href="(/[^"]*salary-tables/xml/%d/[^"]+\.xml)"' % y, get.text(OPM + "%d/general-schedule" % y)))):
            b = get.open("https://www.opm.gov" + u).read()
            if not b.strip(b"\0"): print("empty file at the publisher:", u); continue
            r = ET.fromstring(b); ns = r.tag[:r.tag.index("}") + 1]; d = clean(r.findtext(ns + "Description"))
            for g in r.iter(ns + "Grade"):
                v = g.findtext(ns + "Value")
                for s in g.iter(ns + "Step"): yield {"year": y, "table": r.findtext(ns + "Abbreviation"), "about": d, "grade": v, "step": s.findtext(ns + "Value"), "annual": s.findtext(ns + "Annual"), "hourly": s.findtext(ns + "Hourly"), "overtime": s.findtext(ns + "Overtime"), "url": "https://www.opm.gov" + u}

GPG = "https://gender-pay-gap.service.gov.uk/viewing/download"
@source("uk-gender-pay-gap", "hr-labor", "UK Government Equalities Office, gender pay gap service", OGL, OGLU, GPG, note="The name of the person responsible, the postal address and the web link are not kept.")
def _(get):
    for y in range(2017, 2026):
        for x in csv.DictReader(io.StringIO(get.text("%s-data/%d" % (GPG, y)).lstrip("\ufeff"))): yield {"year": y, **{k: v for k, v in x.items() if k not in ("ResponsiblePerson", "Address", "PostCode", "CompanyLinkToGPGInfo")}}

SJ = "https://api.seasonaljobs.dol.gov/datahub-search/sjCaseData/zip/%s/%s"
def feed(get, kind, days):
    for d in days:
        p = get.file(SJ % (kind, d), "%s_%s.zip" % (kind, d)); z = zipfile.ZipFile(p)
        yield from ((d, x) for x in json.loads(z.read(z.namelist()[0]))); z.close(); os.remove(p)
@source("dol-h2a-job-orders", "hr-labor", "US Department of Labor, SeasonalJobs", GOV, "https://www.dol.gov/general/aboutdol/copyright", "https://seasonaljobs.dol.gov/feeds", note="Farm job orders. Names, addresses and contact details of employers and agents are not kept.")
def _(get):
    seen = set()
    for d, x in feed(get, "jo", "2024-03-01 2024-11-15 2025-01-10 2025-02-10 2025-03-10 2025-12-20 2026-01-20 2026-02-20 2026-04-10 2026-12-30".split()):
        if x["caseNumber"] in seen: continue
        seen.add(x["caseNumber"]); K = "caseNumber jobTitle jobWrksNeeded jobBeginDate jobEndDate jobIsOncall jobHoursTotal jobHoursSun jobHoursMon jobHoursTue jobHoursWed jobHoursThu jobHoursFri jobHoursSat jobHoursStart jobStartperiod jobHoursEnd jobEndperiod jobWageOffer jobWagePer jobPieceRate jobPayFrequency jobMinedu jobMinexpmonths jobMintrainingmonths jobIsCert jobIsDriver jobIsBackground jobIsDrugScreen jobIsLifting jobLiftingWeight jobIsSupervising jobState housingTotalOccupy mealIsCharged mealCharge dateSubmitted".split()
        yield {**{k: None if x.get(k) in (None, "None") else str(x[k]) for k in K}, "duties": scrub(x.get("jobDuties"), 900), "feed": d}

NL = "https://www.nlrb.gov"
def nlrb(get, page, a, b):
    """The site's own 'Download CSV' button: ask for the file, wait until it is ready, read it. For some ranges the site keeps a stale query and exports
    the whole list since 1935. So the export is compared with the number of results on the page, and a range that does not fit is asked for in two halves."""
    import time
    t = get.text("%s/reports/graphs-data/%s?date_start=%s&date_end=%s" % (NL, page, a.strftime("%m/%d/%Y"), b.strftime("%m/%d/%Y")), timeout=200)
    m = re.search(r'data-typeofreport="([^"]+)" data-cacheid="([^"]+)"', t); n = re.search(r"Displaying\s+\d+\s*-\s*\d+\s+of\s+([\d,]+)", re.sub(r"<[^>]+>", " ", t))
    if not m or not n: return []
    n = int(n.group(1).replace(",", "")); d = get.json("%s/nlrb-downloads/start-download/%s/%s/%s" % (NL, m.group(1), m.group(2), uuid.uuid4()), timeout=400)["data"]; k = d["id"]
    for _ in range(200):
        if d.get("finished") or int(d.get("total") or 0) != n: break
        time.sleep(2); d = get.json("%s/nlrb-downloads/progress/%s" % (NL, k), timeout=200)["data"]
    if d.get("finished") and int(d.get("total") or 0) == n:
        R = list(csv.DictReader(io.StringIO(get.text(NL + d["filename"], timeout=200).lstrip("\ufeff"))))
        if len(R) == n and all(a <= dt.datetime.strptime(x["Tally Date"], "%m/%d/%Y").date() <= b for x in R if x["Tally Date"]): return R
    if b - a < dt.timedelta(8): raise ValueError("no good file for %s to %s" % (a, b))
    c = a + (b - a) // 2; print("asking for", a, "to", b, "in two halves", flush=True); return nlrb(get, page, a, c) + nlrb(get, page, c + dt.timedelta(1), b)
def thirds(a, b):
    for y in range(a, b + 1):
        for m in (1, 5, 9): yield dt.date(y, m, 1), (dt.date(y, m + 4, 1) if m < 9 else dt.date(y + 1, 1, 1)) - dt.timedelta(1)
@source("nlrb-election-tallies", "hr-labor", "US National Labor Relations Board", GOV, "https://www.usa.gov/government-copyright", NL + "/reports/graphs-data/recent-election-results")
def _(get):
    for a, b in thirds(2012, 2026):
        for x in nlrb(get, "recent-election-results", a, b): yield {k: scrub(v, 900) for k, v in x.items()}

FRA = "https://data.transportation.gov/d/rash-pd2d"
@source("fra-employee-injuries", "hr-labor", "US Federal Railroad Administration", "Public domain", FRA, FRA, note="Injuries and illnesses of railroad employees on duty (Form 55A). Age, tests, place and report number are not kept.")
def _(get):
    K = "reportkey,date,employeejobdescription,injuryillness,fatality,actionsbeforeinjury,generallocationofperson,specificlocationofperson,event,tools,injurycause,daysawayfromwork,daysrestrictedactivity,narrative"
    for y in range(2012, 2027):
        for x in get.json("https://data.transportation.gov/resource/rash-pd2d.json?$select=%s&$where=typeofpersoncode='A'%%20and%%20date%%20between%%20'%d-01-01'%%20and%%20'%d-12-31T23:59:59'&$order=reportkey&$limit=20000" % (K, y, y), timeout=300): yield {**{k: x.get(k, "") for k in K.split(",")}, "narrative": scrub(x.get("narrative"), 900)}

# ---------------------------------------------------------------- jobs, skills and codes
@family("uk_occupation_code", "jobs-skills", "choice", "publisher_field", "match", "Under which UK occupation code (SOC 2020) should this job title be coded?", {},
        "The unit group that the Office for National Statistics gives this title in its coding index. Wrong options are the closest unit groups in the same branch of the classification. Titles that the index sends to more than one group without saying when are left out.",
        ["uk-soc2020-coding-index"], decision="Code job titles for a pay survey or a statistical return")
def _():
    R = [x for x in rows("select * from {uk-soc2020-coding-index} order by id") if re.fullmatch(r"\d{4}", x["code"] or "") and x["title"]]
    unit = {x["code"]: x["unit"] for x in R}; k = lambda x: (x["title"].lower(), x["add_term"].lower(), x["industry"].lower()); by, bare = defaultdict(set), defaultdict(set)
    for x in R: by[k(x)].add(x["code"]); bare[x["title"].lower()].add(x["code"])
    for x in R:
        if len(x["title"]) < 5 or "nos" in x["add_term"].lower().split() or len(by[k(x)]) > 1 or (not x["add_term"] and not x["industry"] and len(bare[x["title"].lower()]) > 1) or x["title"].lower() == x["unit"].lower(): continue
        r = rng("uksoc", x["id"]); c = x["code"]; near = sorted((u for u in unit if u != c), key=lambda u: (-sum(1 for i in range(4) if u[:i + 1] == c[:i + 1]), h("n", x["id"], u)))[:5]
        o, l = lettered(r, "%s %s" % (c, unit[c]), ["%s %s" % (u, unit[u]) for u in near])
        st = "Job title: %s" % x["title"] + ("\nMore about the job: %s" % x["add_term"] if x["add_term"] else "") + ("\nIndustry or setting: %s" % x["industry"] if x["industry"] else "")
        yield Cand(x["title"].lower(), st, l, o, x["id"], SOC, {"code": c, "unit_group": unit[c], "index_entry": x["index_title"]}, date="2026-08-27")

TEER = {"0": "Management job", "1": "Usually needs a university degree", "2": "Usually needs a college diploma or apprenticeship of two years or more, or is a supervisor's job", "3": "Usually needs a college diploma or apprenticeship of less than two years, or more than six months of training on the job",
        "4": "Usually needs secondary school, or several weeks of training on the job", "5": "Needs only a short demonstration at work and no formal education"}
@family("job_training_level", "jobs-skills", "choice", "publisher_field", "classify", "Which level of training does Canada's occupation classification (NOC 2021) give this job?", TEER,
        "The second digit of the job's NOC 2021 code, which Statistics Canada defines as the training, education, experience and responsibility (TEER) category. The option texts shorten its definitions.",
        ["canada-noc-2021"], decision="Check whether a job is at the skill level that a work permit or pay band asks for")
def _():
    U = defaultdict(lambda: defaultdict(list))
    for x in rows("select * from {canada-noc-2021}"): U[x["code"], x["unit"]][x["kind"]].append(x["text"])
    for (c, u), K in sorted(U.items()):
        T = [t for t in K["All examples"] or K["Illustrative example(s)"] if 4 < len(t) < 80]; D = [d for d in K["Main duties"] if 25 < len(d) < 400 and len(d.split()) > 5 and not d.rstrip().endswith(":")]
        if len(T) < 2 or len(D) < 2: continue
        r = rng("teer", c); r.shuffle(T)
        for i, t in enumerate(T[:14]):
            d = r.sample(D, 2); yield Cand(c, "Job title: %s\nTwo of the main duties of this group of jobs:\n- %s\n- %s" % (t, *d), c[1], None, "%s-%d" % (c, i), NOC, {"noc_code": c, "unit_group": u, "teer": c[1]}, date="2021")

def words(t): return set(re.findall(r"[a-z]{4,}", t.lower()))
@family("task_from_another_job", "jobs-skills", "choice", "injected_error", "verify", "One of these tasks was copied into the job description by mistake from another occupation. Which one?", {},
        "Five tasks are those the O*NET database lists for the occupation. Code adds one task that O*NET lists for an occupation in another branch of the same job family.",
        ["onet-database"], decision="Check a draft job description before it is posted")
def _():
    O, T = {}, defaultdict(list)
    for x in rows("select * from {onet-database} order by soc, task_id"):
        O[x["soc"]] = x["title"]
        if 45 < len(x["task"]) < 260: T[x["soc"]].append(x)
    for s in sorted(T):
        A = T[s]; r = rng("task", s); mine = set().union(*(words(x["task"]) for x in A)); near = [q for q in T if q[:2] == s[:2] and q[:4] != s[:4]] or [q for q in T if q[:1] == s[:1] and q[:2] != s[:2]]
        if len(A) < 5 or not near: continue
        for i in range(8):
            a = r.sample(A, 5); far = [y for q in r.sample(near, min(6, len(near))) for y in r.sample(T[q], min(4, len(T[q])))]
            far = [y for y in far if len(words(y["task"]) & mine) <= .5 * len(words(y["task"]))]                # a task whose words the occupation also uses could belong to it
            if not far: continue
            b = min(far, key=lambda y: abs(len(y["task"]) - sum(len(z["task"]) for z in a) / 5)); o, l = lettered(r, b["task"], [z["task"] for z in a])
            yield Cand(s, "Job description for: %s" % O[s], l, o, "%s-%d" % (s, i), "https://www.onetonline.org/link/summary/" + s, {"occupation": s, "copied_from": b["soc"], "copied_from_title": O[b["soc"]], "task_id": b["task_id"]}, date="2026")

@family("essential_skill", "jobs-skills", "choice", "publisher_field", "match", "Which of these does the European classification (ESCO) list as essential for this occupation?", {},
        "The 'essential' links between occupations and skills in ESCO, the European Commission's classification. The wrong options are essential for occupations in other groups of the same broad field, and ESCO links them to this occupation neither as essential nor as optional. No option shares a word with the name of the occupation.",
        ["esco-occupations"], decision="Write the requirements of a vacancy")
def _():
    O, E, A = {}, defaultdict(list), defaultdict(set); n = Counter()
    for x in rows("select * from {esco-occupations} order by uri, skill_uri"):
        O[x["uri"]] = x; A[x["uri"]].add(x["skill"])
        if x["relation"] == "essential": E[x["uri"]].append(x["skill"]); n[x["skill"]] += 1
    by = defaultdict(list)
    for u, x in O.items(): by[x["code"][:1]].append(u)
    for u in sorted(E):
        x = O[u]; r = rng("esco", u); far = [v for v in by[x["code"][:1]] if O[v]["code"][:2] != x["code"][:2] and E[v]]
        if len(x["about"]) < 60 or len(far) < 8: continue
        S = [s for s in E[u] if n[s] <= 60 and s.lower() not in x["about"].lower() and not words(s) & words(x["title"])]; r.shuffle(S)
        for s in S[:9]:
            w = []
            for v in r.sample(far, min(40, len(far))):
                c = [t for t in E[v] if t not in A[u] and n[t] <= 60 and not words(t) & words(x["title"])]
                if c: w.append(r.choice(c))
                if len(w) == 5: break
            if len(w) < 5: continue
            o, l = lettered(r, s, w); yield Cand(u, "Occupation: %s\n%s" % (x["title"], x["about"]), l, o, u.split("/")[-1], u, {"occupation": u, "isco_code": x["code"], "skill": s, "relation": "essential"})

@family("apprenticeship_for_duties", "jobs-skills", "choice", "publisher_field", "match", "Which English apprenticeship has these duties?", {},
        "The duties that Skills England publishes for each apprenticeship standard. Wrong options are standards of the same route, the nearest levels first.",
        ["skills-england-standards"], decision="Choose the apprenticeship that fits a job")
def _():
    R = list(rows("select * from {skills-england-standards} order by ref, version")); by = defaultdict(dict)
    for x in R: by[x["route"]].setdefault(x["title"].strip(), x["level"])
    for x in R:
        me = x["title"].strip(); D = [d["text"] for d in x["duties"] if 40 < len(d["text"]) < 420]; r = rng("appr", x["ref"], x["version"]); r.shuffle(D); w = words(me)
        pool = [t for t in by[x["route"]] if t != me and not (words(t) <= w or w <= words(t))]
        if len(D) < 2 or len(pool) < 5: continue
        for i in range(0, min(len(D) - 1, 12), 2):
            near = sorted(pool, key=lambda t: (abs((by[x["route"]][t] or 0) - (x["level"] or 0)), h("ap", x["ref"], i, t)))[:5]; o, l = lettered(r, me, near)
            st = "Route: %s\nDuties:\n- %s\n- %s" % (x["route"], D[i], D[i + 1])
            if me.lower() in st.lower(): continue
            yield Cand(re.sub(r"\D", "", x["ref"])[:4] or me, st, l, o, "%s-%d" % (x["ref"], i), x["url"] or "https://skillsengland.education.gov.uk/apprenticeship-standards", {"standard": me, "reference": x["ref"], "version": x["version"]}, date=str(x["date"] or ""))

# ---------------------------------------------------------------- vacancies
UA = "select * from {usajobs-announcements} where length(majorDuties)>250 order by usajobsControlNumber"
def bare(t): return clean(BARE.sub(" ", t))
# Private persons are named in some free texts. Common first names in the United States, to find such texts and leave them out. Place names like San Jose or Port Arthur are cut first.
FIRST = (
    "aaron adam alan albert alex alexander alexis alice alicia allison amanda amber amy andre andrea andrew andy angela anita ann anna anne annette annie anthony antonio arthur ashley barbara barry becky ben benjamin bernard beth betty beverly billy bob bobby bonnie brad bradley brandon brenda brent brett brian brittany bruce bryan "
    "caleb calvin carl carla carlos carmen carol caroline carolyn catherine cathy chad charlene charles charlie cheryl chris christina christine christopher cindy clarence claude clifford clinton cody colin connie connor corey cory craig crystal curtis cynthia dan dana daniel danielle danny darrell darren darryl daryl dave david dawn "
    "deanna debbie deborah debra denise dennis derek derrick devon diana diane dominic donald donna doris dorothy doug douglas duane dustin dwayne dwight dylan earl eddie edgar eduardo edward edwin eileen elaine eleanor elizabeth ellen emily emma eric erica erik erin ernest ethan eugene evan evelyn felicia fernando frances francis "
    "francisco fred frederick gabriel gail gary gene geoffrey george gerald gilbert gina gladys glenn gloria gordon greg gregory gwendolyn hannah harold harry harvey heather hector heidi helen henry herbert herman holly howard ian isaac jacob jacqueline jaime jake james jamie jane janet janice jared jasmine jason javier jay jean jeff "
    "jeffery jeffrey jenna jennifer jenny jeremiah jeremy jerome jerry jesse jessica jesus jill jim jimmy joan joann joanne joe joel john johnny jon jonathan jorge jose joseph josh joshua joy joyce juan juanita judith judy julia julian julie justin karen karl katherine kathleen kathryn kathy katie kayla keith kelly ken kendra kenneth "
    "kent kevin kim kimberly kirk kristen kristin kristina kurt kyle lance larry latoya laura lauren laurie lawrence leah lee leon leonard leroy leslie lillian linda lisa lloyd lois lori lorraine louis louise lucas lucy luis luke lynn manuel marc marcia marcus margaret maria marie marilyn mario marion marjorie marlene martha martin "
    "marvin mary mathew matt matthew maureen maurice max megan melanie melinda melissa melvin michael micheal michele michelle miguel mike mildred milton misty mitchell monica monique morris nancy natalie natasha nathan nathaniel neil nicholas nick nicole nina norma norman oscar pamela patricia patrick paul paula pedro peggy penny "
    "peter philip phillip phyllis rachel ralph ramon randall randy raul raymond rebecca regina renee ricardo richard rick ricky rita robert roberta roberto robin rodney roger roland ron ronald ronnie rosa rosemary ross roy ruben ruby russell ruth sally samantha samuel sandra sara sarah scott sean sergio seth shane shannon sharon "
    "shaun shawn sheila shelly sherry shirley sonia stacey stacy stanley stephan stephanie stephen steve steven stuart sue susan suzanne sylvia tamara tammy tanya tara ted teresa terrance terrence terry thelma theodore theresa thomas tiffany tim timothy tina todd tom tommy toni tony tracey tracy travis troy tyler tyrone valerie "
    "vanessa vernon veronica vicki vickie victor vincent vivian walter wanda warren wayne wendy wesley willard william willie yolanda yvonne zachary ").split()
PLACE = r"(?i)\b(san|santa|saint|st\.?|fort|ft\.?|port|pt\.?|lake|mount|mt\.?|camp|cape|point|new) \w+"
def no_place(col): return "regexp_replace(%s, '%s', ' ', 'g')" % (col, PLACE)
# Announcements that name a contact person are left out: a title before a name, or two capitalised words after "contact", "call" and the like, or just before a cut address.
ORG = r"(?!(?:The|This|Your|Our|Human|Resources?|HR|Office|Veterans?|Department|National|Center|Service|Services|Staffing|Civilian|Personnel|Federal|Agency|Customer|Help|Desk|Support|Applicant|Air|Army|Navy|Job|Employment|Recruitment|Specialist|Management|Medical|Health|Information|Point|Special|Selective|Placement|Program|Reasonable|Accommodation|United|States|US|USA|VA|For|If|To|At|Please|Phone|Email|Fax)\b)"
TITLED = re.compile(r"\b(?:Mr|Mrs|Ms|Miss|Dr|Prof|LTC|CPT|MAJ|COL|SGT|SFC|MSG|CMSgt|SMSgt|MSgt|TSgt|SSgt|CMSGT|SMSGT|MSGT|TSGT|SSG|1SG|CSM|SGM|1LT|2LT|1st Lt|2nd Lt|WO1|SCSI|Capt|Maj|Lt Col|Col|CDR|LCDR|CW\d)\b\.? *[A-Z][a-z]+")
ASKED = re.compile(r"(?:[Cc]ontact|[Cc]all|CONTACT|[Ee]-?mail|POC|[Aa]ttn|[Aa]ttention|[Ss]upervisor(?: for this \w+)?(?: is)?|SUPERVISOR(?: & DUTY LOCATION)?|[Oo]fficial(?: for this \w+)?(?: is)?|[Rr]each|[Qq]uestions? to)\b[\s:,-]*" + ORG + r"[A-Z][a-z]+(?: [A-Z]\.?)?,? " + ORG + r"[A-Z][a-z]*(?:[A-Z'][a-z]+)?\b")
BESIDE = re.compile(ORG + r"[A-Z][a-z]+(?: [A-Z]\.?)?,? " + ORG + r"[A-Z][a-z]*(?:[A-Z'][a-z]+)?[\s,;(]*(?:at |by |via |@ |email |e-mail )*[\s(]*\[contact removed\]")
def names_someone(t): return bool(TITLED.search(t) or ASKED.search(t) or any(BESIDE.search(t[max(0, m.start() - 90):m.end()]) for m in re.finditer(r"\[contact removed\]", t)))
# Phrases after which such a text gives a name: the last holder of the job, the selecting supervisor, a contact. The whole announcement goes, name or not.
CUES = (r"(?i:\bvice: |(supervisor|official)( for this \w+)? is:? |contact (the )?supervisor,? [a-z]+ [a-z]+ (at|@)|selecting (supervisor|official)( ?& ?duty location)?:|add.?l\.? info|(point of contact|poc)\b[^.\n]{0,60}( is|:))"
        r"|\b(CW[1-5]|W0[1-5]|WO1|CPT|MAJ|LTC|COL|1SG|SFC|SSG|SSF|SGT|MSG|SGM|CSM|1LT|2LT|SMSGT|MSGT|TSGT|SSGT|CMSGT|CAPT|LT COL|MR|MRS|MS|DR)\.? [A-Z]{3,} ([A-Z]\.? )?[A-Z]{3,}\b|(?i:contact|call)[: ]+([Ss]upervisor |SUPERVISOR )?[A-Z]{3,} ([A-Z]\.? )?[A-Z]{3,}\b|\b[A-Z]{3,} ([A-Z]\.? )?[A-Z]{3,}[\s,;(]*(at |by |via |@ ?|AT )+[\s(]*\[contact removed\]")
NEAR = re.compile(r"\b(?:[Cc]ontact|CONTACT|[Ss]upervisor|SUPERVISOR|[Oo]fficial|POC|[Vv]ice|VICE|[Ii]nfo(?:rmation)?|INFO|[Cc]all|CALL|[Qq]uestions|QUESTIONS|[Aa]ttn|ATTN|[Ee]-?mail|EMAIL)\b|\[contact removed\]")
def near(t):
    """The words after a cue word and before a cut address, where a name would stand."""
    for m in NEAR.finditer(t): yield t[max(0, m.start() - 60):m.start()] if m.group(0)[0] == "[" else t[m.end():m.end() + 60]
def vacancies():
    F = ("jobSummary", "majorDuties", "qualificationSummary", "conditionsOfEmployment")      # the database looks for the first words of a hit, and the exact rule runs on those rows only
    hint = r"\b(Mrs?|Ms|Miss|Dr|Prof|LTC|CPT|MAJ|COL|SGT|SFC|MSG|CMSgt|SMSgt|MSgt|TSgt|SSgt|CMSGT|SMSGT|MSGT|TSGT|SSG|1SG|CSM|SGM|1LT|2LT|1st Lt|2nd Lt|WO1|SCSI|Capt|Maj|Lt Col|Col|CDR|LCDR|CW[0-9])\.? *[A-Z][a-z]|([Cc]ontact|[Cc]all|CONTACT|[Mm]ail|POC|[Aa]ttn|[Aa]ttention| is|[Ss]upervisor|SUPERVISOR|LOCATION:|[Oo]fficial|[Rr]each|[Qq]uestions? to)[\s:,-]*[A-Z][a-z]+ ?[A-Z]?[.]?,? [A-Z][a-z]|\[contact removed\]"
    t = "concat_ws(chr(10), %s)" % ", ".join(F); pair = r"\b(%s)( [A-Z]\.?)? (Mc|Mac|De|La|O.)?[A-Z][a-z]+|\b(%s)( [A-Z]\.?)? [A-Z]{3,}" % ("|".join(n.title() for n in FIRST), "|".join(n.upper() for n in FIRST))
    for x in rows(UA.replace("select *", "select *, regexp_matches(%s, '%s') as maybe" % (t, hint)).replace("where ", "where not regexp_matches(%s, '%s') and not regexp_matches(%s, '%s') and " % (t, CUES, no_place(t), pair))):
        if not (x.pop("maybe") and any(names_someone(x[k] or "") or any(named(w) for w in near(x[k] or "")) for k in F)): yield x
def uj(x): return "https://www.usajobs.gov/job/%s" % x["usajobsControlNumber"]
SERIES = {"0018": "Safety and occupational health management", "0080": "Security administration", "0081": "Fire protection and prevention", "0083": "Police", "0132": "Intelligence", "0180": "Psychology", "0185": "Social work", "0201": "Human resources management", "0203": "Human resources assistance", "0318": "Secretary", "0343": "Management and program analysis",
          "0346": "Logistics management", "0501": "Financial administration and program", "0510": "Accounting", "0511": "Auditing", "0560": "Budget analysis", "0602": "Physician", "0610": "Nursing", "0620": "Practical nurse", "0621": "Nursing assistant", "0633": "Physical therapy", "0644": "Clinical laboratory science (medical technologist)", "0647": "Diagnostic radiologic technologist", "0649": "Medical instrument technician",
          "0660": "Pharmacy", "0661": "Pharmacy technician", "0675": "Medical records technician", "0679": "Medical support assistance", "0681": "Dental assistant", "0802": "Engineering technical", "0810": "Civil engineering", "0830": "Mechanical engineering", "0850": "Electrical engineering", "0905": "General attorney", "1035": "Public affairs", "1102": "Contracting", "1170": "Realty",
          "1702": "Education and training technician", "1811": "Criminal investigation", "1825": "Aviation safety", "1910": "Quality assurance", "2005": "Supply clerical and technician", "2010": "Inventory management", "2101": "Transportation specialist", "2152": "Air traffic control", "2210": "Information technology management"}
# The names of these jobs are cut from every text alike, whichever job it is. The duties stay.
ROLES = re.compile(r"(?i)\b(?:%s)(?:s|es)?\b" % "|".join([
    r"safety (?:and|&) occupational health (?:specialist|manager)", r"(?:physical )?security (?:specialist|administrator|administration)", r"fire ?fighter", r"fire (?:chief|captain|inspector|protection (?:specialist|inspector))",
    r"police officer", r"intelligence (?:specialist|officer|analyst)", r"psychologist", r"social[- ]worker", r"(?:human resources?|HR)(?: \(HR\))? (?:management )?(?:specialist|assistant|officer|manager)", r"secretary", r"secretaries",
    r"(?:management|program|management (?:and|&) program) analyst", r"logistics (?:management )?(?:specialist|officer)", r"financial (?:administrator|specialist|program specialist)", r"accountant", r"auditor", r"budget (?:analyst|officer)", r"physician", r"surgeon",
    r"(?:(?:registered|practical|vocational) )*nurse(?: practitioner| manager)?", r"RN", r"LPN", r"LVN", r"nursing assistant", r"physical therapist", r"(?:medical|clinical laboratory) (?:technologist|scientist)", r"(?:diagnostic )?(?:radiologic|radiology|x-ray) technologist",
    r"medical instrument technician", r"pharmacist", r"pharmacy technician", r"medical records? technician", r"(?:advanced )?medical support assistant", r"A?MSA", r"dental assistant", r"engineering technician", r"(?:civil|mechanical|electrical) engineer",
    r"attorney", r"public affairs (?:specialist|officer)", r"contract(?:ing)? (?:specialist|officer|administrator)", r"realty (?:specialist|officer)", r"(?:education|training) (?:and training )?technician", r"(?:criminal )?investigator", r"special agent",
    r"aviation safety (?:inspector|specialist)", r"quality assurance (?:specialist|inspector)", r"supply (?:clerk|technician)", r"inventory management specialist", r"(?:airway )?transportation (?:systems? )?specialist", r"air traffic (?:control )?(?:controller|specialist)",
    r"(?:information technology|IT)(?: \(IT\))? (?:management )?specialist"]))
def mask_title(t, x):
    """Cut the job's title and code out of the text, whole and word by word where the word is telling."""
    for p in sorted({x["positionTitle"], *re.split(r"[(),/;:–-]", x["positionTitle"])}, key=len, reverse=True):
        if len(p.strip()) > 3: t = re.sub(r"(?i)\b%s(?:s|es)?\b" % re.escape(p.strip()), "[job]", t)
    t = re.sub(r"(?i)\b%ss?\b" % re.escape(SERIES.get(x["occupationalSeries"], "#").split(" (")[0]), "[job]", t)
    t = re.sub(r"(?i)\b(?:GS|GG|GL|VN|VM|WG|NF|NH)?[-\s]{0,2}0{0,2}%s(?:[-/]\d{1,2})*\b" % re.escape(x["occupationalSeries"].lstrip("0")), " [code]", t)
    return clean(re.sub(r"(?:\[(?:job|code)\][\s(),/-]*){2,}", "[job] ", ROLES.sub("[job]", t)))
@family("federal_job_series", "recruitment", "choice", "publisher_field", "classify", "Under which federal occupational series was this job advertised?", {k: "%s %s" % (k, v) for k, v in SERIES.items()},
        "The occupational series on the USAJOBS announcement. The names are those of the US Office of Personnel Management's handbook. The job title, the series name, the code and the names of all these jobs are cut from the text shown. Catch-all series (such as 0301, miscellaneous administration) and announcements under several series are left out.",
        ["usajobs-announcements"], cap=20000, decision="Classify a new position")
def _():
    for x in vacancies():
        if x["occupationalSeries"] not in SERIES or x["n_series"] != 1: continue
        yield Cand(str(h("s", x["majorDuties"][:200])), "Duties: " + mask_title(clean(bare(x["majorDuties"]), 1300), x), x["occupationalSeries"], None, x["usajobsControlNumber"], uj(x), {"title": x["positionTitle"], "series": x["occupationalSeries"]}, date=str(x["positionOpenDate"]))

GRADE = {"4": "1", "5": "1", "6": "1", "7": "1", "8": "2", "9": "2", "10": "2", "11": "2", "12": "3", "13": "3", "14": "4", "15": "4"}
GRADES = re.compile(r"(?i)\b(?:GS|GG|GL)[-\s]*(?:\d{2,4}[-\s]+)?0?\d{1,2}(?:\s*(?:/|-|to|or|and)\s*(?:GS-?)?\d{1,2})*\b|\bgrade(?: level)?s?\s*(?:of\s*)?(?:GS-?)?\d{1,2}\b|\b(?:next|second)?\s*lower grade(?: level)?\b|\b\d{1,2}(?:th|st|nd|rd)? grade\b")
@family("federal_job_grade", "recruitment", "score", "publisher_field", "classify", "At which General Schedule grade was this US federal job advertised?", {"1": "GS-4 to GS-7", "2": "GS-8 to GS-11", "3": "GS-12 or GS-13", "4": "GS-14 or GS-15"},
        "The grade on the USAJOBS announcement. Only jobs advertised at one grade are used, and neighbouring grades are joined, because the text alone does not separate them. Grades named in the text are cut out, and pay is not shown.",
        ["usajobs-announcements"], cap=20000, balance=1.5, decision="Set the grade of a position")
def _():
    for x in vacancies():
        if x["payScale"] != "GS" or x["minimumGrade"] != x["maximumGrade"] or x["minimumGrade"] not in GRADE: continue
        q = x["qualificationSummary"]; m = re.search(r"(?i)speciali[sz]ed experience", q); q = clean(q[m.start():], 700) if m else "not given here"
        st = "Title: %s\nSupervisor: %s\nDuties: %s\nQualifications: %s" % (x["positionTitle"], "yes" if x["supervisoryStatus"] == "Y" else "no", clean(bare(x["majorDuties"]), 1100), q)
        yield Cand(str(h("g", x["majorDuties"][:200])), re.sub(r"\$\s?\d[\d,.]*", "[pay]", GRADES.sub("[grade]", st)), GRADE[x["minimumGrade"]], None, x["usajobsControlNumber"], uj(x), {"grade": x["minimumGrade"], "series": x["occupationalSeries"]}, date=str(x["positionOpenDate"]))

@family("vacancy_cancelled", "recruitment", "noul", "later_record", "forecast", "Was this federal vacancy later cancelled instead of filled?", {"yes": "The announcement was cancelled.", "no": "A candidate was selected."},
        "The status that USAJOBS recorded later. Announcements that were still under review, or closed without either result, are left out, so the rate is among settled ones.",
        ["usajobs-announcements"], balance=1.0, cap=20000, decision="Plan for vacancies that will not be filled")
def _():
    L = {"Job canceled": "yes", "Candidate selected": "no"}
    for x in vacancies():
        if x["positionOpeningStatus"] not in L or re.search(r"(?i)cancel", x["jobSummary"] + x["majorDuties"]): continue
        d = (dt.date.fromisoformat(str(x["positionCloseDate"])) - dt.date.fromisoformat(str(x["positionOpenDate"]))).days
        st = "Title: %s\nAgency: %s\nPay plan and grade: %s-%s%s\nAppointment: %s, %s\nPlaces of work: %s\nOpenings: %s\nOpen to: %s\nOpened %s for %d days\nSummary: %s" % (x["positionTitle"], x["hiringAgencyName"], x["payScale"], x["minimumGrade"], "" if x["minimumGrade"] == x["maximumGrade"] else " to " + str(x["maximumGrade"]),
            x["appointmentType"], x["workSchedule"], x["n_locations"], x["totalOpenings"] or "not stated", "; ".join(x["paths"][:5]) or "not stated", x["positionOpenDate"], d, clean(bare(x["jobSummary"]), 450))
        yield Cand(x["usajobsControlNumber"], st, L[x["positionOpeningStatus"]], None, x["usajobsControlNumber"], uj(x), {"status": x["positionOpeningStatus"]}, date=str(x["positionCloseDate"]))

FACT = {  # field -> (question, line in the announcement, words that would settle it elsewhere in the text, does the shown value come from a fixed list)
    "travelRequirement": ("How much travel does the job involve?", "Travel", r"(?i)travel|tdy|temporary duty|deploy", True),
    "securityClearance": ("What security clearance is needed?", "Security clearance", r"(?i)clearance|secret|\bSCI\b|public trust|background investigation|security", True),
    "workSchedule": ("What is the work schedule?", "Work schedule", r"(?i)full[- ]?time|part[- ]?time|intermittent|hours per|hours/|shift|schedule|tour of duty|on[- ]call|seasonal", True),
    "appointmentType": ("Is the appointment permanent, temporary or something else?", "Appointment type", r"(?i)permanent|temporary|\bterm\b|not to exceed|\bNTE\b|months|years?\b|intern|recent grad|seasonal|detail|appointment|probation", True),
    "supervisoryStatus": ("Is it a supervisory job?", "Supervisory", r"(?i)supervis|manage[rs]?\b|managing|chief|director|lead|foreman|subordinate|superintend|head\b|oversee", True),
    "totalOpenings": ("How many openings are there?", "Openings", r"(?i)opening|vacanc|positions\b|selections?\b", False),
    "positionCloseDate": ("Until when can people apply?", "Applications close", r"(?i)clos(?:e|es|ing)|deadline|cut-?off|until|no later than|apply by|20\d\d", False),
    "pay": ("What does it pay?", "Pay", r"(?i)\$|salary|per (?:hour|annum|year)|\bpay\b|wage|compensation", False)}
SAY = {"supervisoryStatus": {"Y": "Yes", "N": "No"}, "travelRequirement": {"Not required": "No travel required"}, "securityClearance": {"Not Required": "None", "Public Trust - Background Investigation": "Public trust, with a background investigation"}}
def day(d): d = dt.date.fromisoformat(str(d)[:10]); return "%d %s %d" % (d.day, d.strftime("%B"), d.year)
def usd(v): return "${:,.0f}".format(v) if v >= 1000 else "$%.2f" % v
def ad_value(x, f):
    if f == "pay": return "%s to %s %s" % (usd(x["minimumSalary"]), usd(x["maximumSalary"]), x["salaryType"].lower()) if x["minimumSalary"] and x["maximumSalary"] and x["maximumSalary"] > x["minimumSalary"] and x["salaryType"] in ("Per Year", "Per Hour") else None
    if f == "positionCloseDate": return day(x[f]) if x[f] else None
    if f == "totalOpenings": return x[f].lstrip("0") if re.fullmatch(r"0?[1-9]\d?", x[f] or "") else None
    if f == "securityClearance" and x[f] == "Other": return None
    v = x[f]; return SAY.get(f, {}).get(v, v)
def ad_wrong(r, x, f):
    if f == "pay":
        k = r.choice([.88, .92, .95, 1.06, 1.1, 1.14]); return "%s to %s %s" % (usd(x["minimumSalary"] * k), usd(x["maximumSalary"] * k), x["salaryType"].lower())
    if f == "positionCloseDate": return day(dt.date.fromisoformat(str(x[f])[:10]) + dt.timedelta(r.choice([-7, -5, -3, 3, 5, 7, 10, 14])))
    return str(max(1, int(x[f]) + r.choice([-2, -1, 1, 2, 3]))) if int(x[f]) > 1 else str(r.choice([2, 3, 4]))
@family("job_ad_answer_check", "recruitment", "choice", "injected_error", "read", "An applicant asked about this vacancy, and an assistant drafted an answer. Is the draft right, going only by the announcement below?",
        {"right": "Yes, the announcement says so", "wrong": "No, the announcement says something else", "not_stated": "The announcement does not say"},
        "Compared by code with the fields of the USAJOBS announcement. In a third of the items the draft answer is a wrong value put in by code. In another third code removes the line that settles the question. Announcements whose free text touches the subject anywhere are not used for that question.",
        ["usajobs-announcements"], cap=16000, balance=1.05, decision="Check an answer to an applicant before it is sent", natural={"right": 1 / 3, "wrong": 1 / 3, "not_stated": 1 / 3})
def _():
    B, by = defaultdict(list), defaultdict(lambda: defaultdict(list)); keep = []
    for i, x in enumerate(vacancies()):
        x["majorDuties"] = clean(bare(x["majorDuties"]), 650); x["jobSummary"] = clean(bare(x["jobSummary"]), 350); t = "%s\n%s\n%s" % (x["positionTitle"], x["jobSummary"], x["majorDuties"]); ok = [f for f in FACT if ad_value(x, f) and not re.search(FACT[f][2], t)]
        if not ok: continue
        f = rng("fact", x["usajobsControlNumber"]).choice(ok); v = ad_value(x, f)
        if FACT[f][3]: by[f][v].append(x)
        else: B[f].append(x)
    def item(x, f, draft, lab):
        r = rng("adq", x["usajobsControlNumber"], f); L = {g: ad_value(x, g) for g in FACT}; L = {g: v for g, v in L.items() if v and g != f}; gone = r.sample(sorted(L), min(len(L), 1 if lab == "not_stated" else 2))
        lines = ["%s: %s" % (FACT[g][1], v) for g, v in {**L, f: ad_value(x, f)}.items() if g not in gone and not (g == f and lab == "not_stated")]; r.shuffle(lines)
        st = "VACANCY\nTitle: %s\nAgency: %s\n%s\nSummary: %s\nDuties: %s\n\nQUESTION: %s\nDRAFT ANSWER: %s" % (x["positionTitle"], x["hiringAgencyName"], "\n".join(lines), x["jobSummary"], x["majorDuties"], FACT[f][0], draft)
        return Cand(x["usajobsControlNumber"], st, lab, None, x["usajobsControlNumber"], uj(x), {"field": f, "announcement_value": ad_value(x, f), "draft": draft, "line_removed": lab == "not_stated"}, date=str(x["positionOpenDate"]))
    for f in B:
        for x in B[f][:4200]:
            r = rng("adb", x["usajobsControlNumber"]); lab = r.choice(["right", "wrong", "not_stated"]); w = ad_wrong(r, x, f); yield item(x, f, ad_value(x, f) if lab == "right" or (lab == "not_stated" and r.random() < .5) else w, lab)
    for f in by:                                              # every listed value is the draft equally often in right, wrong and unanswerable items, so the draft alone tells nothing
        V = [v for v in by[f] if len(by[f][v]) >= 40]; n = min(600, *(len(by[f][v]) // 2 for v in V)) if len(V) > 1 else 0; pool = {v: iter(by[f][v]) for v in V}; take = {v: 0 for v in V}
        for k in range(n):
            for v in V:
                x = next(pool[v], None)
                if x: yield item(x, f, v, "right")
                r = rng("adv", f, v, k)
                for lab, u in (("wrong", r.choice([u for u in V if u != v])), ("not_stated", r.choice(V))):
                    x = next(pool[u], None)
                    if x: yield item(x, f, v, lab)

JO = "select * from {dol-h2a-job-orders} where jobWagePer='Hour' and jobTitle not like '%@%' and try_cast(jobHoursTotal as double) between 20 and 72 order by caseNumber"
# Job orders whose duties name a person, or open with a labour contractor's own name and a head count, are left out.
JO = JO.replace(" order by", " and not regexp_matches(left(coalesce(duties, ''), 200), '%s') and not regexp_matches(%s, '%s') order by" % (r"(?i)[0-9]+\)? temporary (farm ?workers|agricultural workers)", no_place("replace(coalesce(duties, ''), 'John Deere', '')"), r"\b(Mr|Mrs|Ms|Dr)\b\.? *[A-Z][a-z]|\b(%s)( [A-Z]\.?)? (Mc|Mac|De|La|O.)?[A-Z][a-z]+" % "|".join(n.title() for n in FIRST)))
def orders(): return (x for x in rows(JO) if not named((x["jobTitle"] or "") + ". " + (x["duties"] or "")))
MONS = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
def dmy(s):
    m = re.match(r"(\d\d)-([A-Z][a-z]{2})-(\d{4})", s or ""); return dt.date(int(m.group(3)), MONS[m.group(2)], int(m.group(1))) if m else None
TERMS = {"none": "Nothing: the notice agrees with the job order", "pay": "The pay", "hours": "The weekly hours", "dates": "The start or end date", "workers": "The number of workers", "experience": "The experience asked for"}
SJU = "https://seasonaljobs.dol.gov/feeds"
@family("job_notice_matches_order", "recruitment", "choice", "injected_error", "verify", "The notice must offer the same terms as the job order. Which term is different?", TERMS,
        "The job order is a record of the US Department of Labor. The notice is written by code from the same record, and in about half of the items code changes one term.",
        ["dol-h2a-job-orders"], cap=14000, balance=2.5, decision="Check a job notice against the approved job order", natural={"none": .5, "pay": .1, "hours": .1, "dates": .1, "workers": .1, "experience": .1})
def _():
    for x in orders():
        a, b, w, n, e = dmy(x["jobBeginDate"]), dmy(x["jobEndDate"]), flt(x["jobWageOffer"]), flt(x["jobWrksNeeded"]), flt(x["jobMinexpmonths"]); r = rng("notice", x["caseNumber"]); g = flt(x["jobHoursTotal"])
        if not (a and b and w and n and b > a) or e is None or len(x["duties"] or "") < 80: continue
        T = {"pay": w, "hours": g, "a": a, "b": b, "workers": int(n), "experience": int(e)}; kind = "none" if r.random() < .5 else r.choice(["pay", "hours", "dates", "workers", "experience"]); N = dict(T)
        if kind == "pay": N["pay"] = round(w + r.choice([-1, 1]) * r.choice([.1, .2, .25, .5, .54, 1.0, .9]), 2)
        if kind == "hours": N["hours"] = g + r.choice([-8, -5, -4, 4, 5, 8])
        if kind == "workers": N["workers"] = max(1, int(n) + r.choice([-3, -2, -1, 1, 2, 3, 5, 10])); N["workers"] += N["workers"] == int(n)
        if kind == "experience": N["experience"] = r.choice([v for v in (0, 1, 2, 3, 6, 12) if v != int(e)])
        if kind == "dates": k = r.choice("ab"); N[k] = T[k] + dt.timedelta(r.choice([-30, -14, -10, -7, 7, 10, 14, 30]))
        us = lambda d: "%s %d, %d" % (d.strftime("%B"), d.day, d.year); ex = lambda m: "no experience needed" if m == 0 else "%d month%s of experience needed" % (m, "" if m == 1 else "s")
        L = ["%d job%s from %s to %s" % (N["workers"], "" if N["workers"] == 1 else "s", us(N["a"]), us(N["b"])), "about %g hours a week" % N["hours"], "pay $%.2f an hour" % N["pay"], ex(N["experience"])]; r.shuffle(L)
        st = "JOB ORDER\nJob: %s (%s)\nWorkers needed: %d\nPeriod: %s to %s\nHours a week: %g\nWage offer: $%.2f per hour, paid %s\nExperience needed: %d months\nDuties: %s\n\nNOTICE\n%s, %s: %s." % (x["jobTitle"], x["jobState"], n, x["jobBeginDate"], x["jobEndDate"], g, w, (x["jobPayFrequency"] or "").lower(), e, clean(x["duties"], 350), x["jobTitle"], x["jobState"], "; ".join(L))
        yield Cand(x["caseNumber"], st, kind, None, x["caseNumber"], SJU, {"case": x["caseNumber"], "changed": kind, "order": {k: str(v) for k, v in T.items()}, "notice": {k: str(v) for k, v in N.items()}}, date=str(x["dateSubmitted"])[:10])

# ---------------------------------------------------------------- pay, hours and leave
@family("promotion_pay_rate", "pay-hours", "choice", "arithmetic", "compute",
        "What is the new annual rate on promotion? Rule: take the employee's present rate, move it up two steps in the present grade, then pay the lowest step of the new grade that is at least that much. If the present grade has fewer than two steps left, add the difference between steps 9 and 10 for each step that is missing.", {},
        "Computed by code from the pay tables of the US Office of Personnel Management under the rule in the question, which is a short form of 5 CFR 531.214. The employee is made up; the tables are real. Rates held down by the statutory cap are left out. Wrong options are the steps next to the right one and the results of moving up one or three steps.",
        ["opm-general-schedule"], cap=12000, numeric=True, decision="Set pay on a promotion")
def _():
    T = defaultdict(dict)
    for x in rows("select * from {opm-general-schedule}"): T[x["year"], x["table"], x["about"], x["url"], int(x["grade"])][int(x["step"])] = int(flt(x["annual"]))
    for (y, t, ab, u, g), S in sorted(T.items()):
        to = {5: 7, 7: 9, 9: 11}.get(g, g + 1); N = T.get((y, t, ab, u, to))
        if g < 3 or not N or len(S) < 10 or len(N) < 10 or len(set(N.values())) < 10 or len(set(S.values())) < 10: continue
        m = re.search(r"Locality Pay Area of ([^\n]+)", ab); place = m.group(1) if m else "base table, no locality pay"; sz = S[10] - S[9]
        up = lambda s, k: S[min(10, s + k)] + sz * max(0, s + k - 10); land = lambda v: next((i for i in range(1, 11) if N[i] >= v), None)
        for s in range(1, 11):
            i = land(up(s, 2))
            if not i or rng("prom", y, t, g, s).random() > .75: continue
            r = rng("prom2", y, t, g, s); w = [N[j] for j in (land(up(s, 1)), land(up(s, 3)), land(up(s, 0)), i - 1, i + 1, i + 2, i - 2) if j and 1 <= j <= 10]
            o, l = lettered(r, "${:,}".format(N[i]), ["${:,}".format(v) for v in dict.fromkeys(w)][:4]); row = lambda q: "  ".join("%d: %s" % (k, "{:,}".format(q[k])) for k in range(1, 11))
            if len(o) < 4: continue
            yield Cand("%s-%s" % (y, t), "Pay table %d, %s (annual rates by step)\nGS-%d  %s\nGS-%d  %s\nEmployee now: GS-%d step %d\nPromotion to: GS-%d" % (y, place, g, row(S), to, row(N), g, s, to), l, o, "%s-%s-%d-%d" % (y, t, g, s), u, {"from": [g, s, S[s]], "raised": up(s, 2), "to": [to, i, N[i]]}, date="%d-01" % y)

def mw_table():
    D = defaultdict(dict); bad = set()
    for x in rows("select * from {canada-minimum-wages}"):
        d, v = str(x.get("effective_date") or x.get("Effective Date"))[:10], flt(x.get("wage") or x.get("Minimum Wage")); j = x.get("jurisdiction") or x.get("Jurisdiction")
        if d in D[j] and D[j][d] != v: bad.add((j, d))
        D[j][d] = v
    return D, bad
@family("pay_falls_below_minimum", "pay-hours", "choice", "arithmetic", "compute",
        "If the pay in this offer never changes, from which date is its lowest rate under the general minimum wage? Use the table shown. Pay equal to the minimum is enough. If pay is not by the hour, divide by the hours; count 52 weeks in a year and two in a bi-weekly period.", {},
        "Computed by code from the posting on Canada's Job Bank and the federal government's table of minimum wages. The wrong options are other dates in the table shown. That table skips some rises before October 2024 (Ontario, October 2023, for one), so only later postings are used, and the rates before them are not shown.",
        ["canada-job-bank-postings", "canada-minimum-wages"], cap=16000, numeric=True, decision="Plan pay rises around the minimum wage")
def _():
    D, bad = mw_table(); BEFORE, NEVER = "It was already under the minimum when it was posted", "On no date in the table"
    for x in rows("select * from {canada-job-bank-postings} where external='0' and try_cast(lo as double)>0 order by id"):
        p = x["province"]; d0 = dt.datetime.strptime(x["posted"], "%Y/%m/%d").date(); r = rng("mw", x["id"]); W = {"Hour": 0, "Week": 1, "Bi-weekly": 2, "Year": 52}
        if d0 < dt.date(2024, 10, 1) or p not in D or x["per"] not in W or x["hours_per"] != "Week" or not flt(x["h_hi"]): continue
        if x["per"] != "Hour" and x["h_lo"] != x["h_hi"]: continue
        H = flt(x["h_hi"]); lo = flt(x["lo"]); pay = lo if x["per"] == "Hour" else lo / (W[x["per"]] * H)
        if not 8 < pay < 60 or not 15 <= H <= 60: continue
        S = sorted((dt.date.fromisoformat(k), v) for k, v in D[p].items() if k < "2027-06"); now = max((n for n, (a, v) in enumerate(S) if a <= d0), default=None)
        if now is None: continue
        show = S[now:now + 6]; later = [(a, v) for a, v in show if a > d0]
        if len(later) < 2 or any((p, str(a)) in bad for a, v in show) or any(abs(v - pay) < .005 for a, v in show) and x["per"] != "Hour": continue
        first = next((a for a, v in later if v > pay + 1e-9), None); under = S[now][1] > pay + 1e-9; right = BEFORE if under else str(first) if first else NEVER
        if right == NEVER and r.random() > (.6 if pay < show[-1][1] + .6 else .004): continue
        if right == str(later[0][0]) and r.random() > .45: continue      # pay at the very minimum is common, and then the next rise is the answer: keep fewer of these
        dates = [str(a) for a, v in show if str(a) != right]; r.shuffle(dates); o, l = lettered(r, right, [w for w in (BEFORE, NEVER) if w != right] + dates[:3 if right in (BEFORE, NEVER) else 2])
        if len(o) < 4: continue
        st = "Job: %s (%s)\nProvince or territory: %s\nPosted: %s\nPay: %s\nHours: %s a week\n\nGeneral minimum wage in %s, by date it took effect:\n%s" % (x["title"], x["industry"], p, d0, x["pay"], x["h_lo"] if x["h_lo"] == x["h_hi"] else "%s to %s" % (x["h_lo"], x["h_hi"]), p, "\n".join("%s: $%.2f" % (a, v) for a, v in show))
        yield Cand(x["id"], st, l, o, x["id"], JB, {"hourly": round(pay, 4), "answer": right, "minimum_when_posted": S[now][1]}, date=str(d0))

@family("work_guarantee_owed", "pay-hours", "choice", "arithmetic", "compute",
        "How much does the employer still owe under the three-fourths guarantee? Rule: over the whole contract the employer must offer at least three quarters of the hours in the job order, and must pay the hourly rate for every hour below that.", {},
        "Computed by code. The wage, the weekly hours and the dates are those of a job order filed with the US Department of Labor; the hours offered are made up. The rule is a short form of 20 CFR 655.122(i): it counts full weeks and leaves out holidays.",
        ["dol-h2a-job-orders"], cap=10000, numeric=True, decision="Settle a seasonal worker's contract at its end")
def _():
    for x in orders():
        a, b, w, g = dmy(x["jobBeginDate"]), dmy(x["jobEndDate"]), flt(x["jobWageOffer"]), flt(x["jobHoursTotal"]); r = rng("guar", x["caseNumber"])
        if not (a and b and w) or not 7 < w < 40: continue
        k = ((b - a).days + 1) // 7
        if not 6 <= k <= 46: continue
        T = k * g; off = round(T * (r.uniform(.45, .735) if r.random() < .8 else r.uniform(.76, .97))); c = lambda h_: "$%s" % "{:,.2f}".format(h_ * w); owed = .75 * T - off
        wrong = [c(T - off), c(.75 * (T - off)), c(.75 * (T + g) - off), c(max(0, .75 * T - off) + g), c(.8 * T - off), c(.75 * (T - g) - off)]; wrong = [v for v in wrong if not v.startswith("$-") and flt(v) > 1]; r.shuffle(wrong)
        o, l = lettered(r, c(owed) if owed > 0 else "Nothing", (["Nothing"] if owed > 0 else []) + wrong[:4])
        if len(o) < 4: continue
        st = "Job: %s, %s\nContract: %s to %s, %d full weeks\nHours in the job order: %g a week\nPay: $%.2f an hour\nHours the employer offered over the whole contract: %s" % (x["jobTitle"], x["jobState"], day(a), day(b), k, g, w, "{:,}".format(off))
        yield Cand(x["caseNumber"], st, l, o, x["caseNumber"], SJU, {"contract_hours": T, "guaranteed_hours": .75 * T, "offered": off, "owed": round(max(0, owed) * w, 2)}, date=str(x["dateSubmitted"])[:10])

@family("pay_gap_report_late", "pay-hours", "noul", "later_record", "forecast", "Did this employer send its next yearly gender pay gap report after the deadline?", {"yes": "Yes, it came in late", "no": "No, it was on time"},
        "The 'submitted after the deadline' field of the employer's next report on the UK government's gender pay gap service. Employers that sent no report at all are not in the data.",
        ["uk-gender-pay-gap"], balance=1.0, numeric=True, decision="Decide whom to remind before a reporting deadline")
def _():
    E = defaultdict(dict)
    for x in rows("select * from {uk-gender-pay-gap} order by EmployerId, year, DateSubmitted"): E[x["EmployerId"]][x["year"]] = x
    D = lambda s: dt.date.fromisoformat(s[:10].replace("/", "-"))
    for e in sorted(E):
        for y in range(2021, 2026):
            past = [E[e][k] for k in range(2017, y) if k in E[e]][-4:]; me = E[e].get(y)
            if not me or len(past) < 2 or past[-1]["year"] != y - 1 or not me["DateSubmitted"]: continue
            L = ["%d report: due before %s, sent %s (%s)" % (p["year"], day(D(p["DueDate"])), day(D(p["DateSubmitted"])), "late" if p["SubmittedAfterTheDeadline"] == "True" else "after the date, but no report of that year was counted as late" if D(p["DateSubmitted"]) > D(p["DueDate"]) else "on time") for p in past]
            st = "Employer size: %s staff\nIndustry codes (UK SIC 2007): %s\n%s\nNext report due before: %s" % (past[-1]["EmployerSize"], ", ".join(c for c in re.split(r"[\s,]+", clean(past[-1]["SicCodes"])) if len(c) > 1) or "not given (public body or unregistered)", "\n".join(L), day(D(me["DueDate"])))
            yield Cand(e, st, "yes" if me["SubmittedAfterTheDeadline"] == "True" else "no", None, "%s-%d" % (e, y), GPG + "-data/%d" % y, {"year": y, "submitted": me["DateSubmitted"][:10], "due": me["DueDate"][:10]}, date=str(D(me["DateSubmitted"])))

QU = ["Lower", "LowerMiddle", "UpperMiddle", "Top"]
@family("real_pay_gap_contradiction", "pay-hours", "noul", "arithmetic", "verify",
        "Can the stated median pay gap be right, given the quarters table? Each quarter holds the same number of employees, ranked by hourly pay. A positive gap means that the median man is paid more than the median woman.", {"yes": "Yes, the sign fits the table", "no": "No, the table shows the median woman and the median man the other way round"},
        "Computed by code from figures that the employer itself reported. If the table puts the median woman in a higher quarter than the median man, her pay cannot be lower, and the other way round. Only reports are used where the table settles the two quarters clearly and the stated gap is at least 2%.",
        ["uk-gender-pay-gap"], real=True, balance=1.0, numeric=True, decision="Check a pay gap report before it is published")
def _():
    def q(v):
        c, s = 0, sum(v)
        for i, k in enumerate(v):
            lo, c = c, c + k / s
            if lo < .46 and c > .54: return i
            if lo <= .5 <= c: return None
    for x in rows("select * from {uk-gender-pay-gap} order by EmployerId, year, DateSubmitted"):
        try: M = [float(x["Male%sQuartile" % k]) for k in QU]; F = [float(x["Female%sQuartile" % k]) for k in QU]; g = float(x["DiffMedianHourlyPercent"])
        except (TypeError, ValueError): continue
        if min(sum(M), sum(F)) < 20 or any(abs(a + b - 100) > .11 for a, b in zip(M, F)) or not 2 <= abs(g) <= 60: continue
        m, f = q(M), q(F)
        if m is None or f is None or m == f: continue
        names = ["Lowest-paid quarter", "Lower middle quarter", "Upper middle quarter", "Highest-paid quarter"]
        st = "Share of men and women in each quarter of the workforce by hourly pay\n%s\nStated median gender pay gap: %.1f%%" % ("\n".join("%s: men %.1f%%, women %.1f%%" % (n, a, b) for n, a, b in zip(names, M, F)), g)
        yield Cand(x["EmployerId"], st, "yes" if (g > 0) == (m > f) else "no", None, "%s-%s" % (x["EmployerId"], x["year"]), GPG + "-data/%s" % x["year"], {"median_man_quarter": m + 1, "median_woman_quarter": f + 1, "stated_gap": g, "year": x["year"]}, date=str(x["DateSubmitted"] or "")[:10].replace("/", "-"))

# ---------------------------------------------------------------- unions
# The Board's field for the union sometimes holds the person who asked for the vote, or a lawyer. Only entries that read like an organisation of workers are kept.
WORKERS = re.compile(r"(?i)union|\blocals?\b|worker|assoc|brotherhood|teamster|council|federat|\b(?:afl|cio|ibew|seiu|uaw|ufcw|iatse|iam|iamaw|iuoe|iupat|cwa|afscme|liuna|usw|unite|nurses?|guild|district|international|lodge|united|committee|alliance|labor|employees|guards?|security|police|trades|engineers|carpenters|laborers|staff|society|congress|conference|sag|aft|nea|ilwu|ila|spfpa|leosu|opeiu|nage|utu|smart|twu|atu|coalition|league|professionals?|independent|organi[sz]\w*|amalgamated|operators|electrical|sindicat\w*|unidad|trabajadores|steelworkers|musicians|physicians|actors|machinists|painters|plumbers|roofers|joint board)\b")
def is_union(t): return bool(WORKERS.search(t or "")) and not named(re.sub(r"(?i)\bof america\b", " ", t)) and not re.search(r"(?i)\b(?:esq|attorneys?|individual|law|llp|p\.? ?c)\b", t)
TALLY = {"union": "The union has won, whatever becomes of the challenged ballots", "no_union": "The union has not won, whatever becomes of the challenged ballots", "open": "It is still open: the challenged ballots could change the result"}
@family("union_election_tally", "labour-relations", "choice", "arithmetic", "compute", "What does this tally of ballots settle? The union needs more than half of the valid votes; a tie is not enough. Void ballots do not count. Challenged ballots have not been opened yet.", TALLY,
        "Computed by code from the numbers on the tally that the US National Labor Relations Board publishes. Only ballots with one union on them. Tallies are left out where the Board's own mark for decisive challenges disagrees with the sum.",
        ["nlrb-election-tallies"], cap=16000, balance=.5, numeric=True, decision="Read an election tally and see whether a hearing on challenges is needed")
def _():
    seen = set()
    for x in rows("select * from {nlrb-election-tallies} order by \"Case Number\", \"Unit ID\", \"Tally Date\""):
        v, a, n, c = (flt(x[i] or 0) for i in ("Votes for Labor Union1", "Votes Against", "Total Ballots Counted", "Challenged Ballots")); k = (x["Case Number"], x["Unit ID"], x["Tally Date"], v, a, c)
        if not x["Ballot Type"].endswith(("Single Labor Organization", "Single Labor Org")) or n not in (v + a, v + a + c) or n < 3 or k in seen or not x["Tally Date"]: continue
        seen.add(k); l = "union" if v > a + c else "no_union" if v + c <= a else "open"
        if x["Challenges are Determinative"] and (x["Challenges are Determinative"] == "Y") != (l == "open"): continue
        d = dt.datetime.strptime(x["Tally Date"], "%m/%d/%Y").date(); kind = {"RC": "to be represented by a union", "RD": "to end the union's representation", "RM": "asked for by the employer"}.get(x["Case Number"][3:5])
        if not kind: continue
        L = ["Eligible voters: %s" % (x["No of Eligible Voters"] or "not given"), "Void ballots: %s" % (x["Void Ballots"] or "0"), "Votes for the union: %d" % v, "Votes against: %d" % a, "Challenged ballots: %d" % c]
        if not is_union(x["Labor Union1"]) or re.search(r"(?i)\bindividual\b", x["Case Name"] or ""): continue
        yield Cand(x["Case Number"], "Election %s, tally of %s\nEmployer: %s, %s, %s\nUnion on the ballot: %s\n%s" % (kind, d, clean(x["Case Name"], 120), x["City"], x["States & Territories"], clean(x["Labor Union1"], 120), "\n".join(L)), l, None, "%s-%s" % (x["Case Number"], x["Unit ID"]), NL + "/case/" + x["Case Number"],
                   {"for": v, "against": a, "challenged": c, "board_says_decisive": x["Challenges are Determinative"]}, date=str(d))

@family("real_ballot_total_wrong", "labour-relations", "noul", "arithmetic", "verify", "Do the numbers on this tally of ballots agree with each other? The total may count the challenged ballots or leave them out.", {"yes": "Yes, the total fits the votes", "no": "No, the total fits neither way"},
        "Computed by code from the numbers that the US National Labor Relations Board published. The mistakes stood in the Board's own list; we did not change a number. Only ballots with one union on them, where every number is filled in.",
        ["nlrb-election-tallies"], real=True, balance=1.0, numeric=True, decision="Check a tally of ballots before it is certified")
def _():
    seen = set()
    for x in rows("select * from {nlrb-election-tallies} order by \"Case Number\", \"Unit ID\", \"Tally Date\""):
        K = ("Votes for Labor Union1", "Votes Against", "Total Ballots Counted"); v, a, n = (flt(x[i]) if x[i] else None for i in K); c = flt(x["Challenged Ballots"] or 0); w = flt(x["Void Ballots"] or 0); k = (x["Case Number"], x["Unit ID"], x["Tally Date"], v, a, n)
        if not x["Ballot Type"].endswith(("Single Labor Organization", "Single Labor Org")) or None in (v, a, n) or n < 3 or k in seen or not x["Tally Date"]: continue
        seen.add(k); ok = n in (v + a, v + a + c)
        if not ok and n in (v + a + w, v + a + c + w): continue      # the total also counts void ballots: a matter of definition, not a mistake
        d = dt.datetime.strptime(x["Tally Date"], "%m/%d/%Y").date()
        yield Cand(x["Case Number"], "Tally of %s, %s, %s\nEligible voters: %s\nVoid ballots: %d\nVotes for the union: %d\nVotes against: %d\nChallenged ballots: %d\nTotal ballots counted: %d" % (d, x["City"], x["States & Territories"], x["No of Eligible Voters"] or "not given", w, v, a, c, n), "yes" if ok else "no", None,
                   "%s-%s" % (x["Case Number"], x["Unit ID"]), NL + "/case/" + x["Case Number"], {"votes_for": v, "against": a, "challenged": c, "total_as_published": n}, date=str(d))

# ---------------------------------------------------------------- safety at work
EVENTS = {  # our class -> (option text, event codes of the railroad injury form that it joins)
    "overexertion": ("Overexertion: strain from lifting, pushing, pulling or carrying", ["Overexertion"]),
    "slip_weather": ("Slip or fall because of the weather: ice, snow, rain", ["Slipped, fell, stumbled, etc. due to climatic condition (rain, snow, ice, etc.)"]),
    "slip_ground": ("Trip, slip or fall because of the ground or something on it: a slope, a hole, ballast, a tool left lying", ["Slipped, fell, stumbled, etc. due to irregular surface, e.g., depression, slope, etc.", "Slipped, fell, stumbled, etc. due to object, e.g., ballast, spike, material, etc."]),
    "slip_grease": ("Slip or fall on oil, grease or another slippery substance", ["Slipped, fell, stumbled, etc. on oil, grease, other slippery substance"]),
    "struck": ("Struck by an object, or bumped against one", ["Struck by object", "Struck by falling object", "Struck by thrown or propelled object", "Struck against object", "Bumped", "Ran into object/equipment"]),
    "caught": ("Caught, crushed or pinched", ["Caught, crushed, pinched, other.", "Caught in or crushed by materials", "Caught Between Equipment", "Caught Between Material", "Caught in or compressed by hand tools", "Caught in or compressed by other machinery", "Caught in or compressed by powered hand tools", "Caught Between Machinery"]),
    "road_vehicle": ("Collision of a car, truck, bus or van", ["Collision/impact - auto, truck, bus, van, etc."]),
    "crossing": ("Train and road vehicle collided at a crossing", ["Highway-rail collision/impact"]),
    "train_collision": ("Collision between trains or other on-track equipment", ["Collision - between on track equipment", "Other impacts - on track equipment"]),
    "train_jolt": ("Sudden movement of a train: jolt, slack action", ["Sudden/unexpected movement of on-track equipment", "Slack action, draft, compressive buff/coupling", "Slack adjustment during switching operation"]),
    "derailment": ("Derailment", ["Derailment"]),
    "assault": ("Assaulted by another person", ["Assaulted by other", "Assaulted by coworker"]),
    "insect": ("Bitten or stung by an insect or spider", ["Bitten/stung by bee, spider, other insect"]),
    "animal": ("Bitten by an animal", ["Bitten by animal"]),
    "debris": ("Blowing or falling debris, such as dust in the eye", ["Blowing/falling debris"]),
    "fumes": ("Breathed in fumes", ["Exposure to fumes - inhalation"]),
    "chemical": ("Chemical on the skin or in the eyes", ["Exposure to chemicals - external"]),
    "noise": ("Exposure to noise", ["Exposure to noise over time", "Exposure to noise - single incident"]),
    "heat": ("Exposure to hot weather or a hot workplace", ["Climatic condition, exposure to environmental heat"]),
    "burn": ("Burned", ["Burned"]),
    "electric": ("Electric shock", ["Electrical shock, other", "Electrical shock due to contact with 3rd rail, catenary, pantograph", "Electrical shock from hand tool", "Electrical shock while operating welding equipment"]),
    "needle": ("Needle stick", ["Needle puncture/prick/stick"]),
    "repetitive": ("Repetitive motion", ["Repetitive motion - work processes", "Repetitive motion - tools", "Repetitive motion - other", "Repetitive motion - typing, keyboard, etc."])}
EV = {c: k for k, (_, L) in EVENTS.items() for c in L}
PRIVATE = re.compile(r"(?i)sexual|rape|groped|suicid|\bminor\b|juvenile|\bchild")
HAPPENED = re.compile(r"(?i)str[ui]ck|hit|slip|trip|fell|fall|caught|pinch|crush|smash|jam|strain|sprain|\bpain|\bpop|lift|pull|push|\bbit|stung|sting|smok|fume|inhal|odor|noise|loud|ring|hearing|shock|burn|heat|needle|collid|collision|rear|derail|jolt|slack|lurch|assault|punch|spit|debris|dust|\beyes?\b|cut|lacerat|twist|splash|repetitive")
# The deciding fact must be in the report: a fall is filed under weather only where the report speaks of weather, and so on.
NAMED = {"slip_weather": r"(?i)\bic[ey]\b|snow|rain\b|wet|slush|sleet|frost|weather|storm", "slip_grease": r"(?i)oil|greas|fluid|fuel|slipper|slick|wet|lube|soap|water|spill", "repetitive": r"(?i)repet|over time|continu|cumulat|years|carpal|gradual"}
# Reports that name the injured worker or someone else are left out: any common first name, any Mr or Dr, or a job and an initial before a word.
NAMES_WORKER = r"(?i)\b(%s|mark|bill|frank|ray|don|dean|rob|sam|jacobs?|mr|mrs|ms|dr)\b|\b(employee|ee|engineer|conductor|foreman|trackman|machinist|carman|brakeman|laborer|welder|electrician|supervisor|manager|trainmaster|trainee|tech)[ ,]+[a-z]\. ?[a-z]{3,}" % "|".join(FIRST)
# Reports that name someone by a surname alone, found by a search of the rest. Only their numbers stand here.
NAMED_REPORTS = "ATK1950072026081152202 BRC270812016041069434 BRC271052017081082452 BRC271352018081091855 DL2309012023091130360 FCRFCR2536872025091145682 FGLK102220132013101044727 KAW1801210012018011086438 LIE201701162017011076707 LIEQ201209022012091034686 LIW201707102017071081739 ME201506052015061061367 PATHPATH00164F2023061128405 PATHPSC0817032017081082599 PCJXPCJX00051F2024021133717 PHLPHL0144F2024111139535 SLCM0052019091101777 TXN1811090022018111094118 XTGSF2022012022021118381"
REPORTS = "select * from {fra-employee-injuries} where not regexp_matches(%s, '%s') and reportkey not in (%s) order by reportkey" % (no_place("coalesce(narrative, '')"), NAMES_WORKER, ", ".join("'%s'" % k for k in NAMED_REPORTS.split()))
AFTER_JOB = re.compile(r"(?i)\b(?:witness(?:es|ed by)?|named|name(?: is| was|:)|co-?worker|assisted by|supervisor|foreman|manager|trainmaster|conductor|engineer|carman|trackman|machinist|laborer|welder|electrician|operator|trainee|passenger|patron|ee|employee)[ ,:(#-]+([a-z][a-z'-]{3,})")
def reports():
    first, last, words = lists(); words = words | {"began", "heard", "dove"}      # surnames too, but every one of the 80 in these reports is the verb
    for x in rows(REPORTS):
        t = x["narrative"] or ""
        if not named(t) and not any((w := m.group(1).lower()) in last and w not in words for m in AFTER_JOB.finditer(t)): yield x
def story(t): return clean(re.sub(r"(?i)^per #\d+\s*", "", t or ""), 900)
FRAU = "https://data.transportation.gov/d/rash-pd2d"
@family("injury_event_code", "workplace-safety", "choice", "publisher_field", "classify", "Under which kind of event was this injury to a railroad worker recorded?", {k: v[0] for k, v in EVENTS.items()},
        "The event code that the railroad entered on the Federal Railroad Administration's injury form (55a). Codes that mean the same kind of event are joined. Vague codes ('other') and codes that a reader would take for a neighbour, such as a missed step, are left out, and so are reports that name no event.",
        ["fra-employee-injuries"], cap=16000, balance=4.0, decision="Code an incident report for the safety log")
def _():
    for x in reports():
        t = story(x["narrative"])
        if x["event"] in EV and len(t) > 60 and HAPPENED.search(t) and re.search(NAMED.get(EV[x["event"]], ""), t) and not PRIVATE.search(t): yield Cand(x["reportkey"], t, EV[x["event"]], None, x["reportkey"], FRAU, {"event": x["event"], "injury": x["injuryillness"]}, date=x["date"][:10])

PARTS = {  # our class -> (option text, body parts of the railroad injury form that it joins, words for it in a report)
    "head": ("Head", ["skull/scalp", "forehead", "head/face", "intracranial"], r"head|skull|scalp|forehead|temple|concussion"),
    "face": ("Face, nose, jaw, mouth or teeth", ["mouth/teeth", "cheek", "nose", "jaw/chin"], r"face|facial|cheek|nose|nasal|jaw|chin|mouth|lips?|tooth|teeth|tongue|eyebrow"),
    "eye": ("Eye", ["eye", "eye area (not eyeball), e.g., eye lid"], r"eyes?|eyelid|cornea|corneal"),
    "neck": ("Neck or throat", ["neck/throat"], r"neck|throat"), "shoulder": ("Shoulder", ["shoulder (includes rotator cuff)"], r"shoulders?|rotator"),
    "back_upper": ("Upper back", ["upper back"], r"(?:upper|mid|middle) back"), "back_lower": ("Lower back", ["lower back"], r"lower(?: \w+)? back|low back|lumbar"),
    "chest": ("Chest or ribs", ["ribs/sternum", "chest"], r"ribs?|rib cage|chest|sternum"), "belly": ("Belly", ["abdomen"], r"abdomen|abdominal|stomach|belly"),
    "hip": ("Hip, buttocks or pelvis", ["hips/buttocks/pelvis"], r"hips?|buttocks?|pelvis|tailbone"), "arm_upper": ("Upper arm", ["upper arm"], r"biceps?|triceps?|upper(?: \w+)? arm"),
    "elbow": ("Elbow", ["elbow"], r"elbows?"), "arm_lower": ("Forearm", ["lower arm"], r"forearms?|lower(?: \w+)? arm"), "wrist": ("Wrist", ["wrist"], r"wrists?"), "hand": ("Hand", ["hand"], r"hands?|palm|knuckles?"),
    "finger": ("Finger or thumb", ["thumb/finger", "finger/thumb nail"], r"fingers?|thumbs?|fingertip|pinky|pinkie"), "leg_upper": ("Thigh", ["upper leg"], r"thighs?|hamstrings?|quadriceps?|upper(?: \w+)? leg"),
    "knee": ("Knee", ["knee"], r"knees?|kneecap|meniscus"), "leg_lower": ("Lower leg: calf or shin", ["lower leg"], r"calf|calves|shins?|lower(?: \w+)? leg|achilles"), "ankle": ("Ankle", ["ankle"], r"ankles?"),
    "foot": ("Foot, heel or toes", ["foot (general)", "toes", "heel"], r"foot|feet|heels?|toes?")}
PART = {c: k for k, (_, L, _) in PARTS.items() for c in L}; WORD = {k: re.compile(r"(?i)\b(?:%s)\b" % v[2]) for k, v in PARTS.items()}
@family("injured_body_part", "workplace-safety", "choice", "publisher_field", "read", "Which part of the body should the injury log show for this report?", {k: v[0] for k, v in PARTS.items()},
        "The body part that the railroad entered on the Federal Railroad Administration's injury form (55a). A list of body words, the same for every report, picks the reports that name a single part. Injuries to several parts are left out. We did not compare the report with the form, so a slip by the railroad stays in.",
        ["fra-employee-injuries"], cap=16000, balance=3.0, decision="Fill in the injury log from an incident report")
def _():
    for x in reports():
        t = story(x["narrative"]); m = re.match(r"[^,]+,\s*(.+?)[.\s]*(?:\[Desc.*)?$", x["injuryillness"] or "")
        if not m or m.group(1) not in PART or len(t) < 50 or PRIVATE.search(t) or sum(bool(w.search(t)) for w in WORD.values()) != 1: continue
        yield Cand(x["reportkey"], t, PART[m.group(1)], None, x["reportkey"], FRAU, {"injury": x["injuryillness"], "event": x["event"]}, date=x["date"][:10])
