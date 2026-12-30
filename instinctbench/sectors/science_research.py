"""Science and research: publishing, research integrity, indexing, funding, patents and scientific records (NAICS 5417)."""
import csv, io, itertools, json, math, os, re, threading, urllib.error, urllib.parse, zipfile
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from ..core import *
from ..families.util import rows, YN
from ..private import named, titled
from ..sources import sector, source, Get

sector("science-research", "Science & research", ["5417"], "Peer review, corrections and retractions, literature indexing, research funding, patents and scientific records.", {
    "research-publishing": "Peer review & corrections",
    "research-integrity": "Retractions & reported statistics",
    "research-indexing": "Literature indexing",
    "research-funding": "Research funding",
    "patent-filings": "Patent filings",
    "science-records": "Specimens, structures & registers",
})

# ------------------------------------------------------------------ fetching
EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%s&format=json&pageSize=%d&resultType=%s&cursorMark=%s"
CCBY = ' AND LICENSE:"cc by" AND OPEN_ACCESS:Y'
def epmc(get, query, n=1000, kind="lite", size=1000):
    """Records of a Europe PMC search. The host's robots.txt asks for 10 seconds between requests."""
    get.pause = 10; cur = "*"; got = 0
    while got < n:
        j = get.json(EPMC % (urllib.parse.quote(query + CCBY), min(size, n - got), kind, urllib.parse.quote(cur)), timeout=180); R = j["resultList"]["result"]
        yield from R
        got += len(R); nx = j.get("nextCursorMark")
        if not R or not nx or nx == cur: return
        cur = nx
def many(get, jobs, fn, n=8):
    """fn(client, job) over jobs with a few polite clients at once, for a public file store; results come in the order of the jobs."""
    loc = threading.local()
    def run(j):
        if not hasattr(loc, "g"): loc.g = Get(get.key, 0)
        r = fn(loc.g, j); get.urls.extend(loc.g.urls); loc.g.urls.clear(); return r
    with ThreadPoolExecutor(n) as ex:
        it = iter(jobs)
        while b := list(itertools.islice(it, 400)): yield from ex.map(run, b)
def pmc(g, pmcid, ext="xml", tail=None):
    """One article from PubMed Central's open bucket, or its last `tail` bytes."""
    try: return g.text("https://pmc-oa-opendata.s3.amazonaws.com/%s.1/%s.1.%s" % (pmcid, pmcid, ext), headers={"Range": "bytes=-%d" % tail} if tail else None)
    except urllib.error.HTTPError as e:
        if e.code in (403, 404, 416): return ""
        raise
def jats(x):
    """Article XML -> plain text, one line per paragraph, without formulas, tables, figures and notes."""
    x = re.sub(r"<(tex-math|table-wrap|fig|fn|disp-formula|label|supplementary-material|media|graphic)\b[^>]*/>", " ", x)
    x = re.sub(r"(?s)<(tex-math|table-wrap|fig|fn|disp-formula|label|supplementary-material|media)\b.*?</\1>", " ", x); x = re.sub(r"<su[bp]>\s*", "", x)
    return clean(re.sub(r"<[^>]+>", "", re.sub(r"</(?:p|title|list-item|sec)>|<break ?/>", "\n", x)))
def tag(x, t):
    m = re.search(r"(?s)<%s\b[^>]*>(.*?)</%s>" % (t, t), x); return m.group(1) if m else ""

F1K = ["F1000Res", "Wellcome Open Res", "Open Res Eur", "Gates Open Res", "HRB Open Res", "MedEdPublish"]
@source("open-peer-review-reports", "science-research", "F1000Research, Wellcome Open Research, Open Research Europe and sister platforms, through PubMed Central", "CC BY 4.0", "https://f1000research.com/about/legal/termsandconditions", "https://registry.opendata.aws/ncbi-pmc/", "The licence is read from each report.")
def _(get):
    A = [x for j in F1K for x in epmc(get, 'JOURNAL:"%s"' % j, 12000)]
    def one(g, a):
        t = pmc(g, a["pmcid"], tail=70000); out = []
        for m in re.finditer(r'(?s)<sub-article article-type="(?:peer-review|reviewer-report|referee-report)".*?</sub-article>', t):
            s = m.group(); v = re.search(r"<meta-name>recommendation</meta-name>\s*<meta-value>([^<]+)", s)
            if not v or "creativecommons.org/licenses/by/4.0" not in s: continue
            d = re.search(r"<article-id pub-id-type=\"doi\">([^<]+)", s); y = re.search(r"<pub-date.*?</pub-date>", s, re.S); y = y.group() if y else ""; b = jats(tag(s, "body"))
            if d and len(b) > 150: out.append({"doi": d.group(1), "pmcid": a["pmcid"], "title": clean(a.get("title") or ""), "platform": a.get("journalTitle"), "version": (re.search(r"version (\d+)", tag(s, "article-title")) or [0, ""])[1], "recommendation": v.group(1).strip(), "text": b[:6000], "date": "-".join(z.zfill(2) for z in (tag(y, "year"), tag(y, "month"), tag(y, "day")) if z)})
        return out
    for r in many(get, A, one): yield from r

@source("journal-correction-notices", "science-research", "Journals with CC BY notices, through PubMed Central", "CC BY 4.0", "https://pmc.ncbi.nlm.nih.gov/about/copyright/", "https://registry.opendata.aws/ncbi-pmc/", "Only notices whose own licence is CC BY.")
def _(get):
    A = {}
    for q, n in (('TITLE:"Author Correction" AND PUB_TYPE:"Published Erratum"', 10000), ('TITLE:"Publisher Correction" AND PUB_TYPE:"Published Erratum"', 4000), ('"now reads" AND PUB_TYPE:"Published Erratum"', 8000), ('"should read" AND PUB_TYPE:"Published Erratum"', 6000)):
        for x in epmc(get, q, n): A.setdefault(x.get("pmcid"), x)
    def one(g, a):
        t = pmc(g, a["pmcid"]); b = jats(tag(t, "body") or tag(t, "abstract")); r = re.search(r"<related-article [^>]*?(?:/>|>)", t); r = r.group() if r else ""
        if len(b) < 80 or "creativecommons.org/licenses/by/" not in t: return None
        return {"pmcid": a["pmcid"], "doi": a.get("doi"), "title": clean(re.sub(r"<[^>]+>", "", a.get("title") or "")), "journal": a.get("journalTitle"), "date": a.get("firstPublicationDate"), "corrects": (re.search(r'xlink:href="([^"]+)"', r) or [0, ""])[1], "text": b[:7000]}
    for r in many(get, [a for p, a in A.items() if p], one):
        if r: yield r

ABBREV = {"Biol", "Mol", "Neurochem", "Chem", "Sci", "Med", "Soc", "Nat", "Cell", "Clin", "Immunol", "Pharmacol", "Oncol", "Physiol", "Microbiol", "Genet", "Biochem", "Res", "Rep", "Acta", "Int", "Eur", "Am", "Br", "Copyright", "Date"}
NAMEISH = re.compile(r"(?:\b[A-Z]\.\s?-?){1,2}[A-Z][a-z]{1,14}\b|\b[A-Z][a-z]{1,14} [A-Z]{1,3}, |\b[A-Z][a-z]{1,14} [A-Z][a-z]{1,14}(?= et al)|\b[A-Z][a-z]{2,14} [A-Z]\.")
def person(t):
    """True when something in the text still reads like a person's name."""
    return any(m.group().rstrip(", ").split()[-1].strip(".") not in ABBREV | NOTNAME | OPENERS for m in NAMEISH.finditer(t))
OPENERS = {"The", "This", "That", "Another", "Furthermore", "Specifically", "However", "Therefore", "Additionally", "Moreover", "Thus", "Also", "In", "Upon", "During", "After", "Following", "While", "Since", "Although", "Both", "Because", "There", "These", "Those", "It", "We", "They", "Given", "When", "As", "At", "An", "A", "Of", "On", "For", "From", "Its", "If", "Their", "All", "No", "Not", "Now", "One", "Two", "Three", "Our", "She", "He"}
CITED = re.compile(r"\b([A-Z][a-z]{2,14}) [A-Z]{1,3}(?:-[A-Z])?,(?:\s*[A-Z][a-zA-Z.-]{1,16},?){0,8}")
NOTNAME = {"Fig", "Figure", "Figures", "Table", "Tables", "Panel", "Panels", "Lane", "Lanes", "Volume", "Issue", "Chapter", "Part", "Section", "Appendix", "Vol", "Supplementary", "Article", "Paper", "Journal", "Data"}
INITIAL = re.compile(r"\b(?:[A-Z]\.\s?-?\s?){1,3}[A-Z][a-z]{1,14}\b")
RWCSV = "https://gitlab.com/crossref/retraction-watch-data/-/raw/main/retraction_watch.csv"
@source("journal-retraction-notices", "science-research", "Journals with CC BY notices, through PubMed Central", "CC BY 4.0", "https://pmc.ncbi.nlm.nih.gov/about/copyright/", "https://registry.opendata.aws/ncbi-pmc/", "Only notices whose own licence is CC BY. Authors' names are masked before a notice is stored.")
def _(get):
    who = defaultdict(set)
    for x in csv.DictReader(open(get.file(RWCSV), encoding="utf-8", errors="replace", newline="")):
        for a in (x["Author"] or "").split(";"):
            w = a.split(); who[x["RetractionDOI"].lower()].update(v for v in w if len(v) > 2 and v[0].isupper())
    A = [x for x in epmc(get, 'PUB_TYPE:"Retraction of Publication"', 20000) if x.get("pmcid") and x.get("doi") and not x["doi"].startswith("10.1155/")]     # Hindawi printed one text thousands of times
    def one(g, a):
        t = pmc(g, a["pmcid"]); b = jats(tag(t, "body") or tag(t, "abstract")); names = who.get(a["doi"].lower())
        if len(b) < 80 or "creativecommons.org/licenses/by/" not in t or not names: return None
        n = "(?:%s)" % "|".join(sorted(map(re.escape, names), key=len, reverse=True)); b = re.sub(r"(?:\b[A-Z]\.\s?-?){0,3}\b%s\b(?:[\s-]+(?:%s\b|[A-Z]\.))*" % (n, n), "[author]", b)
        b = re.sub(r"(?is)^\s*(retraction|retraction of|retracted article)\s*:?\s*[^\u201c\u201d\"]{0,400}(?=[\u201c\"])", lambda m: m.group(1) + ": ", b)      # the author list in front of a quoted title
        b = re.sub(r"(?is)\s*\breferences?\b\s*:?\s*\n?\s*\[?\s*1\b[\s\S]*$", " ", b)             # the reference list at the end
        b = CITED.sub(lambda m: m.group() if m.group(1) in NOTNAME else "[authors] ", b)             # authors cited surname first, as in "Joshi RR, Sundararaj GD"
        b = re.sub(r"\b([A-Z][a-z]{2,14}) ([A-Z][a-z]{2,14}) (?=et al)", lambda m: m.group() if m.group(1) in NOTNAME else "[author] ", b)                        # the reference list at the end names the authors again
        b = re.sub(r"(?im)^\s*signed\s*:.*$|\bsigned\s*:[^\n]{0,120}$", " ", b)                 # the editor who signed the notice
        b = INITIAL.sub("[author]", b[:300]) + b[300:]                                              # the citation the notice opens with
        b = re.sub(r"[^.\n]{0,70}\[authors?\][^.\n]{0,70}", lambda m: INITIAL.sub("[author]", m.group()), b)   # and names left beside a masked one
        b = re.sub(r"(?:\[author\]\s*[,;]?\s*(?:and\s*|&\s*)?){2,}", "[authors] ", b)
        return {"pmcid": a["pmcid"], "doi": a["doi"].lower(), "journal": a.get("journalTitle"), "date": a.get("firstPublicationDate"), "text": b[:5000]}
    for r in many(get, A, one):
        if r: yield r

@source("retraction-watch-records", "science-research", "Crossref, Retraction Watch", "CC0 1.0", "https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/", "https://gitlab.com/crossref/retraction-watch-data", "Author names are left out.")
def _(get):
    p = get.file(RWCSV)
    return """select "Record ID" record_id, Title title, Subject subject, Journal journal, Publisher publisher, ArticleType article_type, RetractionDate notice_date, lower(RetractionDOI) notice_doi, OriginalPaperDate paper_date, lower(OriginalPaperDOI) paper_doi, RetractionNature nature, Reason reason
        from read_csv('%s', all_varchar=true, header=true, delim=',', quote='"', escape='"', strict_mode=false)""" % p

def paper(x):
    j = x.get("journalInfo") or {}
    return {"pmid": x.get("pmid"), "pmcid": x.get("pmcid"), "doi": (x.get("doi") or "").lower(), "title": clean(re.sub(r"<[^>]+>", "", x.get("title") or "")), "abstract": (x.get("abstractText") or "")[:4000], "journal": (j.get("journal") or {}).get("medlineAbbreviation"), "year": x.get("pubYear"), "date": x.get("firstPublicationDate"),
            "pub_types": (x.get("pubTypeList") or {}).get("pubType") or [], "mesh_major": [m["descriptorName"] for m in (x.get("meshHeadingList") or {}).get("meshHeading") or [] if m.get("majorTopic_YN") == "Y"], "mesh": [m["descriptorName"] for m in (x.get("meshHeadingList") or {}).get("meshHeading") or []]}
PT = {"rct": ("Randomized Controlled Trial", "Randomized controlled trial"), "observational": ("Observational Study", "Observational study: groups are followed or compared without assigning a treatment"), "meta": ("Meta-Analysis", "Meta-analysis: results of several studies are pooled"), "review": ("Review", "Review of the literature without pooled results"),
      "case": ("Case Reports", "Case report on one or a few patients"), "validation": ("Validation Study", "Validation study of a test, scale or method"), "protocol": ("Clinical Trial Protocol", "Protocol of a trial that has not reported results"), "guideline": ("Practice Guideline", "Practice guideline")}
@source("pubmed-records-cc-by", "science-research", "US National Library of Medicine (index fields) and CC BY journals (abstracts), through Europe PMC", "CC BY 4.0; index fields are US public domain", "https://www.nlm.nih.gov/databases/download/terms_and_conditions.html", "https://europepmc.org/", "Only articles that Europe PMC records as CC BY, published before 2018, when the library began its move to automatic indexing.")
def _(get):
    seen = set(); W = " AND FIRST_PDATE:[%d-01-01 TO %d-12-31] AND SRC:MED AND HAS_ABSTRACT:Y"
    for k, (t, _x) in PT.items():
        for a, b in ((2008, 2013), (2014, 2015), (2016, 2017)) if k != "protocol" else ((2008, 2021),):
            for x in epmc(get, 'PUB_TYPE:"%s"' % t + W % (a, b), 2000, "core"):
                p = paper(x)
                if p["pmid"] not in seen and p["abstract"]: seen.add(p["pmid"]); yield p
    for y in range(2009, 2018):
        for x in epmc(get, 'PUB_TYPE:"Journal Article" AND ABSTRACT:"conclusions"' + W % (y, y), 2000, "core"):
            p = paper(x)
            if p["pmid"] not in seen and p["abstract"]: seen.add(p["pmid"]); yield p

@source("retracted-and-control-papers", "science-research", "CC BY journals, through Europe PMC", "CC BY 4.0", "https://pmc.ncbi.nlm.nih.gov/about/copyright/", "https://europepmc.org/", "Papers that were later retracted, and papers of the same journals and years that were not.")
def _(get):
    R = [paper(x) for x in epmc(get, 'PUB_TYPE:"Retracted Publication" AND HAS_ABSTRACT:Y', 16000, "core")]; n = Counter((p["journal"], p["year"]) for p in R if p["journal"])
    for p in R: yield {**p, "retracted": True}
    for (j, y), k in n.most_common(150):
        if k < 12: break
        for x in epmc(get, 'JOURNAL:"%s" AND PUB_YEAR:%s AND HAS_ABSTRACT:Y NOT PUB_TYPE:"Retracted Publication" NOT PUB_TYPE:"Retraction of Publication" NOT PUB_TYPE:"Published Erratum"' % (j, y), min(1000, int(k * 1.6) + 5), "core"): yield {**paper(x), "retracted": False}

NUMP = r"([<>=≤≥])\s*(\d?\.\d+)"
STAT = re.compile(r"(?:\b(?P<t>t)\s?\(\s?(?P<tdf>\d+(?:\.\d+)?)\s?\)|\b(?P<F>F)\s?\(\s?(?P<d1>\d+)\s?[,;]\s?(?P<d2>\d+(?:\.\d+)?)\s?\)|(?P<c>[χX]\s?2|χ²|X²)\s?\(\s?(?P<cdf>\d+)(?:\s?[,;]\s?[Nn]\s?=\s?[\d,]+)?\s?\)|\b(?P<r>r)\s?\(\s?(?P<rdf>\d+)\s?\)|\b(?P<z>[zZ]))\s?=\s?(?P<v>[-−–]?\s?\d*\.?\d+)\s?[,;]\s?(?P<p>[pP]\s?(?P<rel>[<=>])\s?(?P<pv>0?\.\d+))")
@source("reported-test-statistics", "science-research", "Psychology and social science journals with CC BY articles, through PubMed Central", "CC BY 4.0", "https://pmc.ncbi.nlm.nih.gov/about/copyright/", "https://registry.opendata.aws/ncbi-pmc/", "Test statistics, degrees of freedom and p-values taken from article text by a fixed pattern.")
def _(get):
    A = [x for y in range(2012, 2027) for x in epmc(get, 'JOURNAL:("Front Psychol" OR "PLoS One" OR "Sci Rep" OR "Front Hum Neurosci" OR "BMC Psychol" OR "R Soc Open Sci") AND "ANOVA" AND "participants" AND PUB_YEAR:%d' % y, 420)]
    def one(g, a):
        t = pmc(g, a["pmcid"], "txt"); out = []
        t = re.sub(r"\s+", " ", t.split("==== Refs")[0])
        for m in list(STAT.finditer(t))[:24]:
            d = m.groupdict(); k = "t" if d["t"] else "F" if d["F"] else "chi2" if d["c"] else "r" if d["r"] else "z"
            out.append({"pmcid": a["pmcid"], "doi": a.get("doi"), "journal": a.get("journalTitle"), "date": a.get("firstPublicationDate"), "test": k, "df1": d["tdf"] or d["d1"] or d["cdf"] or d["rdf"], "df2": d["d2"], "value": re.sub(r"[\s]", "", d["v"]).replace("−", "-").replace("–", "-"), "rel": d["rel"], "p": d["pv"], "text": m.group(), "around": t[max(0, m.start() - 160):m.end() + 60]})
        return out
    for r in many(get, [a for a in A if a.get("pmcid")], one): yield from r

@source("arxiv-metadata", "science-research", "arXiv, Cornell University", "CC0 1.0 (metadata)", "https://info.arxiv.org/help/license/index.html", "https://info.arxiv.org/help/oa/index.html", "Author names are left out.")
def _(get):
    get.pause = 4; seen = set()
    for d in ["2026-12-%02d" % i for i in (1, 2, 3, 8, 9, 10, 15, 16, 17)] + ["2026-09-%02d" % i for i in (1, 2, 8, 9, 15)] + ["%d-%02d-%02d" % (y, m, d) for y in range(2012, 2026) for m, d in ((3, 12), (10, 8))]:
        t = get.text("https://oaipmh.arxiv.org/oai?verb=ListRecords&metadataPrefix=arXivRaw&from=%s&until=%s" % (d, d), timeout=180)
        for m in re.finditer(r"(?s)<record>.*?</record>", t):
            r = m.group(); i = tag(r, "id"); g = lambda k: clean(tag(r, k))
            if not i or i in seen or not g("abstract"): continue
            seen.add(i); V = re.findall(r"(?s)<version version=\"v\d+\">.*?<date>(.*?)</date>", r); yield {"id": i, "title": g("title"), "abstract": g("abstract")[:2500], "categories": g("categories").split(), "comments": g("comments")[:300], "first": V[0] if V else "", "versions": len(V)}

NIHU = "https://api.reporter.nih.gov/v2/projects/search"
@source("nih-reporter-projects", "science-research", "US National Institutes of Health", "US government work", "https://report.nih.gov/faqs", "https://reporter.nih.gov/", "Names of investigators and organisations are left out.")
def _(get):
    get.pause = 1.1; F = ["ApplId", "FiscalYear", "ProjectNum", "CoreProjectNum", "ActivityCode", "AgencyIcAdmin", "FullStudySection", "ProjectTitle", "AbstractText", "ProjectStartDate", "ProjectEndDate", "AwardAmount", "AwardNoticeDate", "AwardType"]
    def ask(c, fields, n=15000):
        for o in range(0, n, 500):
            j = get.json(NIHU, data=json.dumps({"criteria": c, "include_fields": fields, "offset": o, "limit": 500}).encode(), headers={"Content-Type": "application/json"}, timeout=180); yield from j["results"]
            if len(j["results"]) < 500: return
    again = defaultdict(list)
    for y in range(2010, 2027):
        for x in ask({"fiscal_years": [y], "activity_codes": ["R01", "R37"], "award_types": ["2"]}, ["CoreProjectNum", "FiscalYear", "AwardNoticeDate"]): again[re.sub(r"^R\d\d", "", x["core_project_num"] or "")].append((x["award_notice_date"] or str(x["fiscal_year"]))[:10])
    seen = set()
    for codes, years in ((["R01"], range(2010, 2027)), (["R21", "R03", "F31", "F32", "K01", "K08", "K23", "K99", "T32", "R13", "R25", "P30", "P50", "R43", "R44", "R41"], (2014, 2018, 2022, 2025))):
        for y in years:
            for x in ask({"fiscal_years": [y], "activity_codes": codes, "award_types": ["1"], "exclude_subprojects": True}, F, 3000 if codes == ["R01"] else 6000):
                a = clean(x.get("abstract_text"))
                if len(a) < 300 or x["core_project_num"] in seen: continue
                seen.add(x["core_project_num"]); s = x.get("full_study_section") or {}
                yield {"appl_id": x["appl_id"], "core": x["core_project_num"], "fy": x["fiscal_year"], "activity": x["activity_code"], "ic": (x["agency_ic_admin"] or {}).get("abbreviation"), "ic_name": (x["agency_ic_admin"] or {}).get("name"), "section": s.get("name"), "section_code": s.get("srg_code"), "title": clean(x["project_title"]), "abstract": a[:2300],
                       "start": (x["project_start_date"] or "")[:10], "end": (x["project_end_date"] or "")[:10], "amount": x["award_amount"], "notice": (x.get("award_notice_date") or "")[:10], "renewals": sorted(again.get(re.sub(r"^R\d\d", "", x["core_project_num"]), []))}

@source("nserc-awards", "science-research", "Natural Sciences and Engineering Research Council of Canada", "Open Government Licence - Canada 2.0", "https://open.canada.ca/en/open-government-licence-canada", "https://open.canada.ca/data/en/dataset/c1b0f627-8c29-427c-ab73-33968ad9176e", "Names of applicants and institutions are left out.")
def _(get):
    seen = set()
    for f, enc in (("NSERC_FY2025_Expenditures", "utf-8-sig"), ("NSERC_FY2022_Expenditures", "utf-8-sig"), ("nserc_grt_fyr2018_award", "latin-1"), ("nserc_grt_fyr2014_award", "latin-1")):
        p = get.file("https://www.nserc-crsng.gc.ca/opendata/%s.csv" % f); csv.field_size_limit(10 ** 8)
        for x in csv.DictReader(open(p, encoding=enc, errors="replace", newline="")):
            k = x.get("ApplicationID")
            if not k or k in seen or not (x.get("ApplicationSummary") or "").strip(): continue
            seen.add(k); yield {"id": k, "file": f, "fy": x.get("FiscalYear-Exercice financier"), "program": x.get("ProgramNameEN"), "program_id": x.get("ProgramID"), "committee": x.get("CommitteeNameEN"), "committee_code": x.get("CommitteeCode"), "subject_group": x.get("ResearchSubjectGroupEN"), "subject": x.get("ResearchSubjectEN"), "area": x.get("AreaOfApplicationGroupEN"), "title": clean(x.get("ApplicationTitle")), "summary": clean(x["ApplicationSummary"])[:2300]}

CIPO = "https://opic-cipo.ca/cipo/client_downloads/"; LO, HI = 2800000, 2900000
def cipo(get, name):
    """Rows of one zipped file of the Canadian patent data whose number lies in the chosen range."""
    csv.field_size_limit(10 ** 9); f = get.file(CIPO + name + ".zip"); z = zipfile.ZipFile(f)
    for n in z.namelist():
        R = csv.reader(io.TextIOWrapper(z.open(n), "utf-8", errors="replace", newline=""), delimiter="|"); H = [h.strip().strip('"') for h in next(R)]
        for r in R:
            if r and r[0].strip().isdigit() and LO <= int(r[0]) < HI: yield dict(zip(H, r))
    os.remove(f)          # these files are large: one at a time
CLAIMS = ("Patent_CSV_2024_05_22/PT_claim_2800001_to_2850000_2024-05-27", "Patent_CSV_2024_05_22/PT_claim_2850001_to_2900000_2024-05-27")
def dated(s): s = (s or "").strip(); return s if re.fullmatch(r"\d{4}-\d\d-\d\d", s) else None
def unbroken(t):
    """The office's files print a comma at every line break of the original page."""
    t = re.sub(r"(?<!\d)-\s?\d{1,3}\s?-\s?,?", " ", clean(t).replace("\n", " ")); t = re.sub(r"([:;.,])\s?,(?=\s)", r"\1", t); return re.sub(r"\s+", " ", re.sub(r"\s,(?=\s)", " ", t)).strip()
def claim_list(t):
    """A run-on claim set -> its numbered claims, in order, or nothing when the numbers do not run 1, 2, 3 ..."""
    t = unbroken(t); at = []; i = 0
    while m := re.compile(r"(?:(?<=\s)|^)%d\s?\.\s+(?=[A-Z])" % (len(at) + 1)).search(t, i): at.append(m); i = m.end()
    return [t[m.end():(at[k + 1].start() if k + 1 < len(at) else len(t))].strip() for k, m in enumerate(at)]
@source("cipo-patent-applications", "science-research", "Canadian Intellectual Property Office", "Open Government Licence - Canada 2.0", "https://open.canada.ca/en/open-government-licence-canada", "https://open.canada.ca/data/en/dataset/fe1dfbb9-0fc3-42ca-b2a9-6ca4c05dbac9", "Applications numbered 2,800,000 to 2,899,999; extract of October 2024. Names of applicants and inventors are left out.")
def _(get):
    A = {}
    for r in cipo(get, "Patent_CSV_2024_10_11/PT_main_2000001_to_4000000_2024-10-11"):
        v = [x.strip() for x in r.values()]; A[int(v[0])] = {"number": int(v[0]), "filed": dated(v[1]), "granted": dated(v[2]), "status": v[3], "kind": v[4], "title": clean(v[5])[:300], "exam_request": dated(v[10]), "language": v[12], "ipc": []}
    for r in cipo(get, "Patent_CSV_2024_10_11/PT_abstract_2000001_to_4000000_2024-10-11"):
        v = list(r.values()); a = A.get(int(v[0]))
        if a and v[3].strip() == "EN": a.setdefault("abstract", unbroken(v[4])[:2300])
    for r in cipo(get, "Patent_CSV_2024_10_11/PT_IPC_classification_2000001_to_4000000_2024-10-11"):
        v = [x.strip() for x in r.values()]; a = A.get(int(v[0]))
        if a and len(a["ipc"]) < 12: a["ipc"].append({"seq": int(v[1]), "version": v[2], "level": v[3], "status": v[4], "section": v[6], "class_code": v[6] + v[8], "class_name": v[9], "subclass": v[6] + v[8] + v[10], "subclass_name": v[11][:300], "group": v[12] + "/" + v[14]})
    for x in A.values():
        if x.get("abstract"): yield x

@source("cipo-patent-claims", "science-research", "Canadian Intellectual Property Office", "Open Government Licence - Canada 2.0", "https://open.canada.ca/en/open-government-licence-canada", "https://open.canada.ca/data/en/dataset/fe1dfbb9-0fc3-42ca-b2a9-6ca4c05dbac9", "Claim sets in English of 5 to 30 claims whose numbers run without a gap.")
def _(get):
    for f in CLAIMS:
        T = defaultdict(list)
        for r in cipo(get, f):
            v = list(r.values())
            if len(v) > 3 and v[2].strip() == "EN" and h("claims", v[0].strip()) % 2 == 0: T[v[0].strip()].append((int(v[1]), v[3]))
        for k, v in T.items():
            c = claim_list(" ".join(t for _i, t in sorted(v)))
            if 5 <= len(c) <= 30 and sum(map(len, c)) < 9000: yield {"number": int(k), "claims": c}

GB = "https://api.gbif.org/v1/occurrence/search?basisOfRecord=PRESERVED_SPECIMEN&license=CC0_1_0&limit=300&"
LAND = "US MX CA BR PE EC CO BO CL AR CR PA GT CU ZA KE TZ MG CM GH NG ET NA AU NZ PG ID MY PH TH VN IN NP CN JP TW KR RU SE NO FI DK DE ES FR IT GR TR IR".split()
def specimen(x, why):
    g = lambda k: x.get(k); keep = ("key", "datasetKey", "species", "acceptedScientificName", "family", "country", "stateProvince", "county", "locality", "decimalLatitude", "decimalLongitude", "elevation", "eventDate", "dateIdentified", "modified", "sex", "lifeStage", "preparations", "institutionCode", "collectionCode", "issues", "typeStatus", "habitat")
    return {"why": why, **{k: (clean(g(k), 300) if isinstance(g(k), str) else g(k)) for k in keep}}
@source("gbif-specimens", "science-research", "Natural history collections, through the Global Biodiversity Information Facility", "CC0 1.0 (only records under this waiver)", "https://creativecommons.org/publicdomain/zero/1.0/", "https://www.gbif.org/occurrence/search?basis_of_record=PRESERVED_SPECIMEN&license=CC0_1_0", "Records that GBIF has flagged for a suspect coordinate and records with no flag, from 48 countries. Names of collectors and identifiers are left out.")
def _(get):
    get.pause = .6; seen = set()
    J = [(i, "issue=%s&country=%s" % (i, c)) for i in ("PRESUMED_NEGATED_LONGITUDE", "PRESUMED_NEGATED_LATITUDE", "PRESUMED_SWAPPED_COORDINATE") for c in LAND]
    J += [("plain", "country=%s&hasCoordinate=true&hasGeospatialIssue=false&offset=%d" % (c, o)) for c in LAND for o in (0, 300)]       # records with no flag, to compare against
    for why, q in J:
        for x in get.json(GB + q).get("results", []):
            if x["key"] not in seen: seen.add(x["key"]); yield specimen(x, why)

@source("gbif-published-coordinates", "science-research", "Natural history collections, through the Global Biodiversity Information Facility", "CC0 1.0 (only records under this waiver)", "https://creativecommons.org/publicdomain/zero/1.0/", "https://techdocs.gbif.org/en/openapi/v1/occurrence", "The latitude and longitude as the museum published them, before GBIF's repairs, for part of the records in gbif-specimens.")
def _(get):
    R = [x for x in rows("select key,why,country,issues from {gbif-specimens} where decimalLatitude is not null order by key")]; K = ("PRESUMED_NEGATED_LONGITUDE", "PRESUMED_NEGATED_LATITUDE", "PRESUMED_SWAPPED_COORDINATE"); J = []; n = Counter()
    for k in K: J += sorted((x for x in R if k in x["issues"]), key=lambda x: h("coord", x["key"]))[:900]
    n = Counter(x["country"] for x in J); ok = sorted((x for x in R if not set(K) & set(x["issues"])), key=lambda x: h("coord", x["key"]))
    for x in ok:          # sound records in the same countries, so that the country says little
        if n[x["country"]] > 0: n[x["country"]] -= 3; J.append(x)
    def one(g, x):
        g.pause = .5
        try: v = {k.rsplit("/", 1)[-1]: z for k, z in g.json("https://api.gbif.org/v1/occurrence/%s/verbatim" % x["key"]).items()}
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            raise
        try: return {"key": x["key"], "latitude": float(v["decimalLatitude"]), "longitude": float(v["decimalLongitude"])}
        except (KeyError, TypeError, ValueError): return None
    for r in many(get, J, one, 3):
        if r: yield r

@source("gbif-point-countries", "science-research", "Natural history collections, through the Global Biodiversity Information Facility", "CC0 1.0 (only records under this waiver)", "https://creativecommons.org/publicdomain/zero/1.0/", "https://techdocs.gbif.org/en/openapi/v1/geocode", "The country that GBIF's own gazetteer gives for the published point and for the point GBIF reads it as, so that a flag can be checked.")
def _(get):
    R = [x for x in rows("""select p.key, p.latitude, p.longitude, s.decimalLatitude as lat2, s.decimalLongitude as lon2
                            from {gbif-published-coordinates} p join {gbif-specimens} s using (key) order by p.key""")]
    def one(g, x):
        g.pause = .5
        def land(a, b):
            if a is None or b is None or abs(float(a)) > 90 or abs(float(b)) > 180: return ""
            z = g.json("https://api.gbif.org/v1/geocode/reverse?lat=%s&lng=%s" % (a, b))
            return ",".join(sorted({v["isoCountryCode2Digit"] for v in z if (v.get("type") or "").startswith("GADM") and v.get("isoCountryCode2Digit")}))
        return {"key": x["key"], "published_in": land(x["latitude"], x["longitude"]), "read_as_in": land(x["lat2"], x["lon2"])}
    for r in many(get, R, one, 3):
        if r: yield r

@source("ror-organisations", "science-research", "Research Organization Registry", "CC0 1.0", "https://ror.readme.io/docs/data-dump", "https://zenodo.org/records/18985120")
def _(get):
    z = zipfile.ZipFile(get.file("https://zenodo.org/api/records/18985120/files/v2.4-2026-03-12-ror-data.zip/content", "ror.zip")); n = next(n for n in z.namelist() if n.endswith(".json"))
    for x in json.load(z.open(n)):
        if x["status"] != "active": continue
        l = (x["locations"] or [{}])[0].get("geonames_details") or {}; yield {"id": x["id"], "name": next((n["value"] for n in x["names"] if "ror_display" in n["types"]), None), "names": [{"value": n["value"], "types": n["types"], "lang": n.get("lang")} for n in x["names"]], "types": x["types"], "country": l.get("country_name"), "city": l.get("name"), "modified": x["admin"]["last_modified"]["date"]}

@source("pdb-entries", "science-research", "Worldwide Protein Data Bank", "CC0 1.0", "https://www.wwpdb.org/about/usage-policies", "https://files.wwpdb.org/pub/pdb/derived_data/index/", "Depositor names are left out.")
def _(get):
    for l in open(get.file("https://files.wwpdb.org/pub/pdb/derived_data/index/entries.idx"), encoding="utf-8", errors="replace"):
        v = l.rstrip("\n").split("\t")
        if len(v) >= 8 and re.fullmatch(r"\w{4}", v[0]): yield {"id": v[0], "header": v[1].strip(), "date": v[2], "title": clean(v[3])[:400], "source": v[4][:150], "resolution": v[6], "method": v[7]}

@source("percentage-sentences", "science-research", "CC BY journals, through PubMed Central", "CC BY 4.0", "https://pmc.ncbi.nlm.nih.gov/about/copyright/", "https://pmc.ncbi.nlm.nih.gov/tools/openftlist/", "Sentences of the results of open-access articles that print a count, a total and a percentage together. Taken from the articles already fetched for this sector.")
def _(get):
    A = [x["pmcid"] for x in rows("select pmcid from {pubmed-records-cc-by} where pmcid is not null order by pmcid")]
    A += [x["pmcid"] for x in rows("select pmcid from {retracted-and-control-papers} where pmcid is not null and not retracted order by pmcid")]
    A = sorted(set(A), key=lambda k: h("pct", k))[:17000]
    def one(g, k):
        t = pmc(g, k, "txt")
        if not t: return None
        S = [clean(z, 700) for z in re.split(r"(?<=[a-z0-9)%\]]\.)\s+(?=[A-Z])", t) if 60 < len(z) < 700 and pairs(z) and not re.search(r"(?i)\btable\b|\bfigure\b|^\s*\d+\.\s", z)]
        return {"pmcid": k, "sentences": S[:6]} if S else None
    for r in many(get, A, one, 3):
        if r: yield r

@source("mesh-tree-2016", "science-research", "US National Library of Medicine", "US government work", "https://www.nlm.nih.gov/databases/download/terms_and_conditions_mesh.html", "https://www.nlm.nih.gov/mesh/meshhome.html", "The 2016 version, which fits the years of the indexed articles.")
def _(get):
    for l in get.text("https://nlmpubs.nlm.nih.gov/projects/mesh/.meshtrees/mtrees2016.bin").split("\n"):
        if ";" in l: n, t = l.strip().rsplit(";", 1); yield {"heading": n, "tree": t}

# ------------------------------------------------------------------ peer review and corrections
VERDICT = {"reject": "Not approved: fundamental flaws undermine the findings", "approve-with-reservations": "Approved with reservations: the paper needs changes before it can be fully accepted", "approve": "Approved: at most small changes are suggested"}
TELLS = re.compile(r"(?i)approv|reservation|index(?:ed|ing|ation)|\baccept|reject|appropriate level of expertise|scientific standard|not suitable|suitable for|merits? publication|fit for publication|ready for publication|recommend")
@family("referee_verdict", "research-publishing", "score", "publisher_field", "classify", "Which verdict did the reviewer give together with this report?", VERDICT,
        "The recommendation field that the reviewer set on an F1000-type open review platform. Sentences of the report that name a verdict are cut, and the reviewer's name is withheld.",
        ["open-peer-review-reports"], decision="Turn a referee report into an editorial decision")
def _():
    for x in rows("select * from {open-peer-review-reports}"):
        if x["recommendation"] not in VERDICT: continue
        P = [" ".join(s for s in re.split(r"(?<=[.!?])\s+", p) if not TELLS.search(s)) for p in x["text"].split("\n")]; t = clean("\n".join(p for p in P if p.strip() and not re.match(r"(?i)(reviewer expertise|competing interests|references?\b)", p)))
        t = re.sub(r"\S+@\S+", "", t)
        if len(t) < 300 or not nobody(t, x["title"]): continue                     # a report that names the authors, the referee or a colleague is left out
        yield Cand(x["pmcid"], "Paper: %s\nReport on version %s\n%s" % (re.sub(r"(?i)\s*[\[(]\s*version \d.*$", "", x["title"]).strip(" ;,"), x["version"] or "1", clean(t, 2300)), x["recommendation"], None, x["doi"], "https://doi.org/" + x["doi"], {"recommendation": x["recommendation"], "report": x["doi"]}, date=x["date"] or "")

THANKS = re.compile(r"(?i)thank|acknowledg|support(?:ed|s)? (?:by|from)|funded by|\bgrants?\b|funding|fellowship|financial support|provided support|\b[A-Z]\.\s?[A-Z]?\.?\s?[A-Z][a-z]{2,14}\b")
NAMED = re.compile(r"(?i)author name|name of the (?:first |corresponding )?author|corresponding author|author list|incorrectly (?:listed|spelled|duplicated|written)|misspel|given name|surname")
def notice(t):
    t = re.sub(r"(?i)^\W*(?:(?:author|publisher)(?:['’]s)? )?correction(?: to)?\s*:[^\n]*\n?", "", t); return clean(re.sub(r"https?://\S+|\S+@\S+", "", re.sub(r"(?i)\b(author|publisher)(['’]s)? (correction|erratum|note)\b", "correction", t)))
@family("correction_by_publisher", "research-publishing", "noul", "publisher_field", "classify", "The journal files each notice either as an Author Correction (the authors' error) or as a Publisher Correction (an error the journal made in production). Is this a Publisher Correction?",
        {"yes": "Publisher Correction: the journal introduced the error.", "no": "Author Correction: the authors made the error."},
        "The type in the title of the notice, set by the journal. The title is withheld and the two terms are masked.", ["journal-correction-notices"], balance=1.0, decision="Decide who is responsible for an error before a correction is published")
def _():
    for x in rows("select * from {journal-correction-notices}"):
        k = re.match(r"(?i)\W*(?:erratum: )?(author|publisher) correction\b", x["title"])
        if not k: continue
        t = notice(x["text"])
        if NAMED.search(t): continue                                  # notices about a person's name are left out, so that no author is named
        if THANKS.search(t) and named(t): continue                    # and so are the people a notice thanks, who are not part of the record
        if len(t) > 90: yield Cand(x["corrects"] or x["pmcid"], "Notice about an article in %s\n%s" % (x["journal"], clean(t, 1500)), "yes" if k.group(1).lower() == "publisher" else "no", None, x["pmcid"], "https://pmc.ncbi.nlm.nih.gov/articles/%s/" % x["pmcid"], {"title": x["title"]}, date=x["date"] or "")

Q = r"[“\"‘']([^“”\"]{25,420}?)[”\"’']"
READS = [(re.compile(Q + r"\s*(?:,|\.)?\s*(?:now reads?|should (?:have )?(?:read|be)|has been (?:corrected|changed|replaced) (?:to|with|by)|is corrected to|was corrected to|should be (?:corrected|changed) to)(?: as(?: follows)?)?\s*[:,]?\s*" + Q, re.I), 0),
         (re.compile(r"(?i)(?:now reads?|should (?:have )?read|the correct(?:ed)? (?:sentence|text|statement|version) (?:is|reads|should (?:be|read)))(?: as(?: follows)?)?\s*[:,]?\s*" + Q + r"[\s.,;]*(?:rather than|instead of|and not|not)\s*[:,]?\s*" + Q), 1)]
@family("real_corrected_wording", "research-publishing", "choice", "later_record", "verify", "A published correction replaced one of these two wordings of the same passage with the other. Which one is the corrected wording?", {},
        "The correction notice that the journal published later, which quotes the old and the new wording. Both wordings are shown exactly as quoted, in random order. The errors are the published papers' own.",
        ["journal-correction-notices"], real=True, decision="Spot which of two versions of a sentence is wrong")
def _():
    for x in rows("select * from {journal-correction-notices}"):
        t = unmail(clean(x["text"]).replace("\n", " ")); paper = re.sub(r"(?i)^\W*(?:erratum: )?(?:author |publisher )?(?:correction|corrigendum|erratum)(?: to)?\s*:?\s*", "", x["title"]).strip(" “”\"")
        for rx, first_new in READS:
            for m in rx.finditer(t):
                old, new = (m.group(2), m.group(1)) if first_new else (m.group(1), m.group(2)); old, new = clean(old), clean(new); a, b = old.lower().split(), new.lower().split()
                if NAMED.search(t[max(0, m.start() - 160):m.end()]): continue       # not a correction to somebody's name
                if THANKS.search(m.group(0)) or len(re.findall(r"[A-Za-z]", m.group(1))) < 60 or len(re.findall(r"\b[a-z]{2,}\b", m.group(0))) < 10: continue
                if old == new or len(a) < 6 or len(b) < 6 or len(set(a) & set(b)) < .6 * min(len(set(a)), len(set(b))): continue
                r = rng("corr", x["pmcid"], old); o, l = lettered(r, new, [old]); yield Cand(x["corrects"] or x["pmcid"], "Paper: %s\nJournal: %s" % (paper, x["journal"]), l, o, x["pmcid"], "https://pmc.ncbi.nlm.nih.gov/articles/%s/" % x["pmcid"], {"original": old, "corrected": new}, date=x["date"] or "")

# ------------------------------------------------------------------ retractions and reported statistics
unmail = lambda s: re.sub(r"[\w.%+-]+@(?!Home)[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}\b", "[email]", s)      # LIVE@Home.Path is a trial, not an address
def body(a, n=1500):
    """An abstract as plain text, its headings kept as words."""
    a = re.sub(r"<h4>(.*?)</h4>", lambda m: "\n" + m.group(1).strip().rstrip(":") + ": ", a or ""); return clean(unmail(re.sub(r"<[^>]+>", "", a)), n)
@family("paper_later_retracted", "research-integrity", "noul", "later_record", "forecast", "Was this paper later retracted by the journal?", {"yes": "It was retracted after publication.", "no": "No retraction was on record at the end of 2026."},
        "PubMed's Retracted Publication mark, set after the notice appeared. Each retracted paper is matched by code with a paper of the same journal and year that carries no such mark, so journal and year say nothing. Authors are withheld. A retraction may be for an honest error.",
        ["retracted-and-control-papers", "retraction-watch-records"], balance=1.0, natural={"yes": .0028, "no": .9972},      # 14,280 of 5,030,547 CC BY articles with an abstract carry the mark (Europe PMC, December 2026)
        decision="Choose which papers to check again before relying on them")
def _():
    W = {x["paper_doi"]: x for x in rows("select paper_doi,max(notice_date) notice_date,any_value(reason) reason from {retraction-watch-records} where nature='Retraction' and paper_doi like '10.%' group by 1")}; S = defaultdict(lambda: ([], []))
    for x in rows("select * from {retracted-and-control-papers} order by pmid,pmcid"):
        t = re.sub(r"(?i)^\W*(?:retracted(?: article)?|expression of concern)\W*", "", x["title"]); a = body(x["abstract"])
        if len(a) < 400 or re.search(r"(?i)retract", t + a) or not x["doi"] or (x["retracted"] and x["doi"] not in W) or (not x["retracted"] and x["doi"] in W): continue
        S[x["journal"], x["year"]][not x["retracted"]].append((x, t, a))
    for k, (R, N) in sorted(S.items(), key=str):
        r = rng("retr", k); r.shuffle(R); r.shuffle(N)
        for (x, t, a), (y, u, b) in zip(R, N):
            w = W[x["doi"]]; m = re.match(r"(\d+)/(\d+)/(\d{4})", w["notice_date"] or ""); d = "%s-%02d-%02d" % (m.group(3), int(m.group(1)), int(m.group(2))) if m else ""
            if not nobody(t, a, u, b): continue                                      # neither the retracted paper nor its control may name a person
            for z, tt, aa, l in ((x, t, a, "yes"), (y, u, b, "no")):
                yield Cand(z["doi"], "Journal: %s, %s\nTitle: %s\nAbstract: %s" % (z["journal"], z["year"], tt, aa), l, None, z["doi"], "https://doi.org/" + z["doi"], {"retraction_notice": d, "recorded_reason": w["reason"]} if l == "yes" else {"no_retraction_found_on": "2026-12-30", "matched_with": x["doi"]}, date=d)

def tail_p(k, d1, d2, v):
    """Two-sided p-value of a t, z or correlation test; upper tail of F and chi-square."""
    from scipy import stats as S
    v = abs(v)
    if k == "t": return 2 * S.t.sf(v, d1)
    if k == "z": return 2 * S.norm.sf(v)
    if k == "F": return S.f.sf(v, d1, d2)
    if k == "chi2": return S.chi2.sf(v, d1)
    return 2 * S.t.sf(v * math.sqrt(d1 / max(1e-9, 1 - v * v)), d1) if v < 1 else 0.0
def places(s): return len(s.split(".")[1]) if "." in s else 0
def span(x):
    """Smallest and largest p-value that fit the statistic as rounded."""
    k, v = x["test"], abs(float(x["value"])); u = .5 * 10 ** -places(x["value"]); a = float(x["df1"]) if x["df1"] else 0; b = float(x["df2"]) if x["df2"] else 0
    if k != "z" and a < 1 or k == "F" and b < 1 or k == "r" and v >= 1: return None
    return tail_p(k, a, b, v + u), tail_p(k, a, b, max(0, v - u))
TESTN = {"t": "t test", "F": "F test (analysis of variance)", "chi2": "Chi-square test", "r": "Correlation test", "z": "z test"}
def shown(x):
    v = x["value"].replace("-", "-0") if re.match(r"-?\.", x["value"]) and x["value"][0] == "-" else ("0" + x["value"] if x["value"][0] == "." else x["value"])
    return "%s: %s = %s" % (TESTN[x["test"]], {"t": "t(%s)", "F": "F(%s, %s)", "chi2": "chi-square(%s)", "r": "r(%s)", "z": "z"}[x["test"]] % ((x["df1"], x["df2"]) if x["test"] == "F" else () if x["test"] == "z" else (x["df1"],)), v)
def pfmt(p): return "%.3f" % p if p >= .001 else "%.4f" % p if p >= .0001 else "%.5f" % p
def pset(p, W):
    """Every p-value of one item written with the same number of decimals."""
    n = min(5, max(3, 2 - math.floor(math.log10(min([p] + list(W))))))
    return ["%.*f" % (n, v) for v in [p] + list(W)]
STQ = "select * from {reported-test-statistics} order by pmcid,text"
@family("p_value_for_statistic", "research-integrity", "choice", "arithmetic", "compute", "Which p-value belongs to this test result? The t, z and correlation tests are two-sided.", {},
        "Computed by code from the test statistic and the degrees of freedom shown, which were printed in a published article. The wrong options are other p-values, among them the one-sided value.", ["reported-test-statistics"], numeric=True, decision="Check a reported p-value against its test statistic")
def _():
    seen = set()
    for x in rows(STQ):
        s = span(x); k = shown(x)
        if not s or k in seen or not .0004 < (s[0] + s[1]) / 2 < .9 or s[1] > 1.12 * s[0]: continue
        seen.add(k); a = float(x["df1"] or 0); p = tail_p(x["test"], a, float(x["df2"] or 0), float(x["value"])); r = rng("pv", k); W = [p / 2] if x["test"] != "F" and x["test"] != "chi2" else []
        W += [p * f for f in r.sample([.12, .2, .33, .5, 2.0, 3.1, 4.6, 7.5], 8)]; O = []
        for w in W:
            if .00005 < w < .97 and all(max(w, o) / min(w, o) > 1.45 for o in O + [p]): O.append(w)
        if len(O) < 3: continue
        F = pset(p, O[:3]); o, l = lettered(r, F[0], F[1:]); yield Cand(x["pmcid"], k, l, o, x["pmcid"], "https://pmc.ncbi.nlm.nih.gov/articles/%s/" % x["pmcid"], {"computed_p": p, "printed_in_article": x["text"]}, date=x["date"] or "")

@family("real_p_value_too_small", "research-integrity", "noul", "arithmetic", "compute", "An article prints this test result with this p-value. Is the printed p-value too small for the statistic, even if the test was one-sided? Allow for rounding.",
        {"yes": "The statistic cannot give so small a p-value.", "no": "The p-value fits the statistic."},
        "Computed by code from the numbers exactly as printed in published articles. An error is counted only when the printed value is below 40% of the value that fits, so one-sided tests and rounding do not count; larger values, which a correction for many tests can explain, are left out. The error may lie in any of the numbers.",
        ["reported-test-statistics"], numeric=True, real=True, balance=1.0, cap=3000,
        natural={"yes": .0082, "no": .9918},        # 422 of 51,197 printed test results in these journals, checked by the same code
        decision="Find p-values in a manuscript that do not fit the statistics")
def _():
    good, bad = defaultdict(list), []
    for x in rows(STQ):
        s = span(x)
        if not s or x["rel"] == ">" or (x["test"] == "F" and float(x["df2"]) < 3): continue
        pv = float(x["p"]); u = .5 * 10 ** -places(x["p"]); lo, hi = (pv - u, pv + u) if x["rel"] == "=" else (0, pv)
        if pv <= 0 or pv >= .6: continue
        c = Cand(x["pmcid"], "%s, p %s %s" % (shown(x), x["rel"], "0" + x["p"] if x["p"][0] == "." else x["p"]), "", None, x["pmcid"], "https://pmc.ncbi.nlm.nih.gov/articles/%s/" % x["pmcid"], {"p_values_that_fit": [round(s[0], 6), round(s[1], 6)], "as_printed": x["text"]}, date=x["date"] or "")
        if hi < .4 * s[0] and s[0] - hi > .01: c.label = "yes"; bad.append((x, c))
        elif lo <= s[1] and hi >= s[0] and s[1] < .7: c.label = "no"; good[x["test"], x["rel"]].append(c)
    r = rng("realp"); [r.shuffle(v) for v in good.values()]
    for x, c in bad:
        yield c
        if good[x["test"], x["rel"]]: yield good[x["test"], x["rel"]].pop()

CN = r"(\d{1,3}(?:,\d{3})+|\d+)"
PAIR = [re.compile(CN + r"\s?(?:/|of the|of|out of)\s?" + CN + r"(?: [a-z][a-z-]+){0,2}\s?[(\[,;:]\s?(\d{1,3}(?:\.\d+)?)\s?%"), re.compile(r"(\d{1,3}(?:\.\d+)?)\s?%\s?[(\[]\s?(?:n\s?=\s?)?" + CN + r"\s?(?:/|of|out of)\s?" + CN + r"\s?[)\],;]"),
        re.compile(r"(?i)\b(?:of|among|in|from)\s(?:the\s)?" + CN + r"(?:\s[a-z][a-z-]+){0,3},?\s" + CN + r"\s?[(\[]\s?(\d{1,3}(?:\.\d+)?)\s?%"),                 # Of 219 patients, 57 (26.0%)
        re.compile(CN + r"\s?[(\[]\s?(\d{1,3}(?:\.\d+)?)\s?%\s?[)\]]\s?(?:of|out of|among)\s(?:the\s)?" + CN)]                                                  # 57 (26.0%) of 219
LEVEL = re.compile(r"(?i)\s*\)?[- ]*(?:two-sided |simultaneous |bootstrap(?:ped)? |bayesian |highest )?(?:C\.? ?I\b|CIs?\b|CrI|confiden|credib|interval|UI\b|uncertain|predict|KI\b|HPD|LCI|CL\b)")
def pairs(t):
    """(start, end, count, total, percent) for every count, total and percentage printed together. The level of a confidence interval is not one."""
    out = []; N = lambda s: int(s.replace(",", ""))
    for i, rx in enumerate(PAIR):
        for m in rx.finditer(t):
            j, k, q = [(1, 2, 3), (2, 3, 1), (2, 1, 3), (1, 3, 2)][i]                  # which group holds the count, the total and the percentage
            a, b, p = N(m.group(j)), N(m.group(k)), float(m.group(q)); g = (j, q)
            if 0 < a <= b and b >= 8 and p <= 100 and not LEVEL.match(t, t.index("%", m.end(q)) + 1): out.append({"span": m.span(), "count": a, "total": b, "percent": p, "at_count": m.span(g[0]), "at_percent": m.span(g[1]), "text": m.group()})
    fits = {z["at_percent"] for z in out if abs(100 * z["count"] / z["total"] - z["percent"]) <= 1}      # "96% of the 1184 and 458 (25%) of the 1835": 458 belongs to 1835
    return sorted((z for z in out if z["at_percent"] not in fits or abs(100 * z["count"] / z["total"] - z["percent"]) <= 1), key=lambda z: z["span"])
PCQ = "select pmid,doi,title,abstract,journal,date from {pubmed-records-cc-by} union all select pmid,doi,title,abstract,journal,date from {retracted-and-control-papers} where not retracted order by 1,2"
FTQ = """select s.pmcid, p.doi, p.date, p.journal, s.sentences from {percentage-sentences} s
          join (select pmcid,doi,date,journal from {pubmed-records-cc-by} union all select pmcid,doi,date,journal from {retracted-and-control-papers} where not retracted) p using (pmcid)
          where p.doi <> '' order by s.pmcid, p.doi"""
def with_pairs():
    """Each article once: the sentences of its results that print a count, a total and a percentage."""
    seen = set()
    for x in rows(FTQ):
        if x["doi"] in seen: continue
        seen.add(x["doi"]); P = [z for z in x["sentences"] if pairs(z)]
        for i in (0, 3):
            S = P[i:i + 3]; t = " ".join(S)
            if S and len(t) < 1600: yield x, t, pairs(t)
    for x in rows(PCQ):
        if x["doi"] in seen or not x["doi"]: continue
        seen.add(x["doi"]); S = [s for s in re.split(r"(?<=[a-z0-9)%\]]\.)\s+(?=[A-Z])", body(x["abstract"], 3900)) if pairs(s)][:3]; t = " ".join(S)
        if S and len(t) < 1600: yield x, t, pairs(t)
off = lambda z: abs(100 * z["count"] / z["total"] - z["percent"])
def whole(t, Z):
    """True when no percentage stands outside the count-and-total pairs found."""
    return all(any(z["span"][0] <= m.start() <= z["span"][1] for z in Z) for m in re.finditer(r"\d\s?%", t))
ABOUT = re.compile(r"(?i)(?:[<>≥≤~≈±]|\b(?:almost|about|approx\w*|nearly|around|roughly|over|under|above|below|than|least|most|up to|to|close to|some))\s*$")
OTHER = re.compile(r"(?i)weighted|adjusted|standardi[sz]ed|cumulative|actuarial|kaplan|estimated|imputed|log-?rank|bootstrap|per.protocol|respective totals?")
def certain(t, z):
    """True when a pair that does not fit can only be the paper's own slip: no year, name, length of time, threshold or rounded word stands in it, its percentage is not that of the rest, and no percentage beside it fits."""
    a, b = z["span"]; i = min(z["at_count"][0], a + z["text"].find(re.search(r"\d", z["text"])[0])); c = 100 * z["count"] / z["total"]; p = z["at_percent"]
    if 1900 <= z["total"] <= 2100 or 1900 <= z["count"] <= 2100 or z["total"] < 10 or i and re.match(r"[\w/.\-<>≤≥+]", t[i - 1]) or p[0] and re.match(r"[\w/.,·\-]", t[p[0] - 1]) or abs(100 - c - z["percent"]) <= 1.5 or OTHER.search(t): return False
    if re.search(r"\d,\d{1,2}\s?%|\d\s\d{3}\b|:|\b(?:to|with|including|had|but|while)\b", z["text"] + t[b:b + 1]) or re.search(r"[,;]\s?[\d.]+\s?%$", z["text"]) and not re.search(r"[(\[](?:n\s?=\s?)?$", t[:i]) or re.search(r"(?i)\b(?:days?|weeks?|months?|years?|hours?|h|min\w*|mg|kg|ml|cm|mm)\b", z["text"]) or ABOUT.search(t[:p[0]]) or re.match(r"\s?%\s+(?:of|for|in|among|vs|versus|and|to|or)\b", t[p[1]:]): return False
    return not any(abs(float(m[1]) - c) <= 1 for m in re.finditer(r"(\d{1,3}(?:\.\d+)?)\s?%", t[max(0, a - 60):b + 60]) if max(0, a - 60) + m.start(1) != p[0])
PCY = {"yes": "Every percentage fits its count and total.", "no": "At least one percentage does not fit."}
PCU = dict(PCY, unknown="One percentage is printed without the count or the total it needs, so it cannot be checked.")
@family("percent_total_missing", "research-integrity", "choice", "injected_error", "read", "Each sentence prints percentages together with the counts they come from. Does every percentage agree with its count and total, to within one percentage point?", PCU,
        "Sentences of the results of CC BY articles, and of their abstracts, in which all such figures agree as published. In a third of the items code changed one count or one percentage by at least three points; in another third it removed the total of one pair, so that percentage can no longer be checked and the figure removed is nowhere else in the sentence.",
        ["percentage-sentences", "pubmed-records-cc-by", "retracted-and-control-papers"], balance=1.0, decision="Check the figures of a paper before it is printed")
def _():
    for x, t, Z in with_pairs():
        if any(off(z) > 1 for z in Z) or not whole(t, Z): continue        # every percentage in the sentence must come with its count and total
        r = rng("pct", x["doi"]); e = {}; k = r.random(); lab = "yes"
        if k < .34:                                                                            # one figure changed
            z = r.choice(Z); ok = False
            for _try in range(40):
                if r.random() < .5:
                    i, j = z["at_percent"]; old = t[i:j]; c = r.choice([c for c, ch in enumerate(old) if ch.isdigit()][:2]); new = old[:c] + r.choice([d for d in "123456789" if d != old[c]]) + old[c + 1:]
                    if len(old) > 3 and old[0] != old[1] and r.random() < .3: new = old[1] + old[0] + old[2:]
                    ok = float(new) <= 100 and abs(100 * z["count"] / z["total"] - float(new)) >= 3 and new[0] != "0"
                else:
                    i, j = z["at_count"]; old = t[i:j]; c = r.choice([c for c, ch in enumerate(old) if ch.isdigit()]); new = old[:c] + r.choice([d for d in "123456789" if d != old[c]]) + old[c + 1:]; n = int(new.replace(",", "")); ok = 0 < n <= z["total"] and abs(100 * n / z["total"] - z["percent"]) >= 3
                if ok: break
            if not ok: continue
            e = {"printed": old, "changed_to": new, "in": z["text"]}; t = t[:i] + new + t[j:]; lab = "no"
        elif k < .67:                                                                          # the total of one pair taken out
            P = [z for z in Z if t.count(str(z["total"])) == 1]
            if not P: continue
            z = r.choice(P); i, j = z["span"]; short = re.sub(r"\s?(?:/|of the|of|out of)\s?%d\b" % z["total"], "", t[i:j], count=1)
            if short == t[i:j] or re.search(r"\b%d\b" % z["total"], short): continue
            e = {"printed": z["text"], "left_as": short, "removed_total": z["total"]}; t = t[:i] + short + t[j:]; lab = "unknown"
        yield Cand(x["doi"], t, lab, None, x["doi"], "https://doi.org/" + x["doi"], e or {"checked": [z["text"] for z in Z]}, date=x["date"] or "")

@family("real_percent_error", "research-integrity", "noul", "arithmetic", "compute", "Does every percentage that is printed with a count and a total agree with them, to within one percentage point?", PCY,
        "Computed by code from sentences of the results and abstracts of articles exactly as published. The mismatches are the published papers' own; each is paired with sentences that agree. Code leaves out a pair that can be read in another way: a year or a length of time as the total, a rounded or weighted figure, the share of the rest, or a second percentage beside it that does fit.", ["percentage-sentences", "pubmed-records-cc-by", "retracted-and-control-papers"], real=True, balance=1.0, decision="Check the figures of a paper before it is printed")
def _():
    good, bad = [], []
    for x, t, Z in with_pairs():
        w = [z for z in Z if off(z) > 1.5]; c = Cand(x["doi"], t, "no" if w else "yes", None, x["doi"], "https://doi.org/" + x["doi"], {"mismatch": [{**{k: z[k] for k in ("text", "count", "total", "percent")}, "computed": round(100 * z["count"] / z["total"], 1)} for z in w]} if w else {"checked": [z["text"] for z in Z]}, date=x["date"] or "")
        if w: bad.append(c) if all(certain(t, z) for z in w) else None
        elif all(off(z) <= .6 for z in Z): good.append(c)
    r = rng("realpct"); r.shuffle(good); yield from bad; yield from good[:len(bad)]

CAUSE = {"image": ("Image problems: figures were duplicated or manipulated", ["Duplication of/in Image", "Manipulation of Images", "Concerns/Issues about Image", "Falsification/Fabrication of Image", "Unreliable Image", "Error in Image", "Plagiarism of Image"]),
         "peer_review": ("Compromised peer review or paper mill", ["Compromised Peer Review", "Concerns/Issues about Peer Review", "Paper Mill", "Rogue Editor"]),
         "duplicate": ("Duplicate publication: the authors had published the same article elsewhere", ["Duplication of/in Article", "Euphemisms for Duplication", "Duplication of Text", "Taken from Dissertation/Thesis", "Withdrawn to Publish in Different Journal"]),
         "plagiarism": ("Plagiarism of text or data from other authors", ["Plagiarism of/in Article", "Plagiarism of Text", "Plagiarism of Data", "Euphemisms for Plagiarism", "Concerns/Issues about Referencing/Attributions", "Copyright Claims"]),
         "ethics": ("Missing ethics approval or patient consent", ["Lack of IRB/IACUC Approval and/or Compliance", "Informed/Patient Consent - None/Withdrawn", "Concerns/Issues about Human Subject Welfare", "Ethical Violations by Author"]),
         "authorship": ("Authorship: a person was listed without agreement, or authorship was false or disputed", ["Concerns/Issues about Authorship/Affiliation", "False/Forged Authorship", "Lack of Approval from Author", "False/Forged Affiliation", "Objections by Author(s)"]),
         "error": ("Error in the data, methods, analysis or results", ["Error in Data", "Error in Analyses", "Error in Methods", "Error in Results and/or Conclusions", "Error in Text", "Results Not Reproducible", "Falsification/Fabrication of Data", "Contamination of Materials (General)", "Contamination of Cell Lines/Tissues", "Error in Materials", "Withdrawn as Out of Date"])}
# a notice must say what the codes say: a notice that gives no cause cannot be answered from its text
SAYS = {"image": r"(?i)image|figure|\bfig\b|blot|micrograph|panel|\bgel\b|\bbands?\b|photo|microscop|cytometr|spectra",
        "peer_review": r"(?i)peer.?review|reviewer|referee|paper mill|fake|forged|false identit|fabricated details|editor(ial)? (misconduct|fraud)|rogue",
        "duplicate": r"(?i)previously published|published previously|already (been )?published|republish|duplicate publication|redundant publication|duplicat\w+ (of|with) (an|the|their) (earlier|previous|other|another)|thesis|dissertation|same (article|paper|study|manuscript)|another journal|second (publication|journal)|overlap with (the|their) own",
        "plagiarism": r"(?i)plagiar|unattributed|attribution|copyright|text overlap|overlap with (a number of|other|several)|copied|without (citing|citation|crediting|acknowledg)",
        "ethics": r"(?i)ethic|consent|\bIRB\b|IACUC|institutional review|animal (welfare|care|ethic)|Helsinki|prisoner|approval (from|was|had|for)|patient",
        "authorship": r"(?i)authorship|affiliation|identit|listed as (an|a co-?)author|without (the )?(knowledge|consent|approval|agreement) of|did not (agree|consent|approve)|contribution",
        "error": r"(?i)\berrors?\b|incorrect|mistake|not (be )?reproduc|irreproducib|reanaly|miscalculat|inconsisten|invalid|flawed|wrong|not consistent with|calculation"}
# codes that name no cause: they say who looked, what followed, or that the record is thin
SAYS_NOTHING = {"Investigation by Journal/Publisher", "Investigation by Third Party", "Investigation by Company/Institution", "Investigation by ORI", "Notice - Limited or No Information", "Notice - Lack of", "Date of Article and/or Notice Unknown", "Upgrade/Update of Prior Notice(s)", "Retract and Replace", "Removed", "Author Unresponsive", "Original Data and/or Images not Provided and/or not Available", "Unreliable Results and/or Conclusions", "Unreliable Data", "Concerns/Issues about Data", "Concerns/Issues about Results and/or Conclusions", "Concerns/Issues about Article", "Concerns/Issues about Methods", "Breach of Policy by Author", "Objections by Third Party", "Concerns/Issues about Third Party Involvement", "Lack of Approval from Third Party", "Lack of Approval from Company/Institution", "Cites Retracted Work", "Duplication of Data", "Computer-Aided Content or Computer-Generated Content", "Conflict of Interest", "Error by Third Party", "Concerns/Issues About Authorship"}
@family("retraction_reason", "research-integrity", "choice", "publisher_field", "classify", "For which reason was this article retracted?", {k: v[0] for k, v in CAUSE.items()},
        "The reason codes that Retraction Watch staff entered for the retraction, grouped by a fixed list of codes. Image problems are the commonest reason on this record and stay the commonest here. A notice is used only when every code of the record either falls in one group or names no cause at all, so that no second cause is on the record, and only when the notice itself writes about the matter the codes name. The names of the article's authors are masked, sentences on who agreed or responded are cut, and notices whose record reports a finding of misconduct against a person are left out.",
        ["journal-retraction-notices", "retraction-watch-records"], balance=8.0, decision="Record why a paper was withdrawn")
def _():
    inv = {c: k for k, v in CAUSE.items() for c in v[1]}; W = {x["notice_doi"]: x for x in rows("select * from {retraction-watch-records} where nature='Retraction' and notice_doi like '10.%' qualify count(*) over (partition by notice_doi)=1")}
    for x in rows("select * from {journal-retraction-notices}"):
        w = W.get(x["doi"])
        if not w: continue
        C = [c.strip() for c in (w["reason"] or "").split(";") if c.strip()]; k = {inv[c] for c in C if c in inv}
        if len(k) != 1 or any(c not in inv and c not in SAYS_NOTHING for c in C) or {"Notice - Limited or No Information", "Notice - Lack of", "Misconduct - Official Investigation(s) and/or Finding(s)", "Misconduct by Author", "Investigation by ORI"} & set(C): continue
        t = " ".join(s for s in re.split(r"(?<=[.!?])\s+", x["text"].replace("\n", " ")) if not re.search(r"(?i)\bagree|respon(?:d|se)|correspond|\bDr\b|\bProf|contacted|apologi|declin|https?:|doi\.org|@", s)); t = clean(t, 1500)
        if len(t) > 120 and not person(t) and nobody(t) and re.search(SAYS[next(iter(k))], t): yield Cand(x["doi"], "Notice in %s\n%s" % (x["journal"], t), k.pop(), None, x["doi"], "https://doi.org/" + x["doi"], {"retraction_watch_reasons": w["reason"], "record": w["record_id"]}, date=x["date"] or "")

# ------------------------------------------------------------------ indexing
ARX = {"cs.CV": "Computer vision and pattern recognition", "cs.LG": "Machine learning", "cs.CL": "Computation and language", "cs.RO": "Robotics", "cs.CR": "Cryptography and security", "cs.HC": "Human-computer interaction", "cs.SE": "Software engineering", "cs.IT": "Information theory", "cs.DC": "Distributed, parallel and cluster computing", "cs.DS": "Data structures and algorithms", "cs.NI": "Networking and internet architecture", "cs.IR": "Information retrieval", "cs.SD": "Sound",
       "eess.SY": "Systems and control", "eess.SP": "Signal processing", "stat.ME": "Statistical methodology", "math.ST": "Statistics theory", "math.AP": "Analysis of partial differential equations", "math.CO": "Combinatorics", "math.OC": "Optimization and control", "math.NT": "Number theory", "math.PR": "Probability", "math.AG": "Algebraic geometry", "math.NA": "Numerical analysis", "math.DG": "Differential geometry", "math.FA": "Functional analysis", "math.DS": "Dynamical systems", "math.GT": "Geometric topology", "math.RT": "Representation theory", "math.GR": "Group theory",
       "quant-ph": "Quantum physics", "hep-ph": "High energy physics: phenomenology", "hep-th": "High energy physics: theory", "gr-qc": "General relativity and quantum cosmology", "nucl-th": "Nuclear theory", "cond-mat.mtrl-sci": "Materials science", "cond-mat.mes-hall": "Mesoscale and nanoscale physics", "cond-mat.str-el": "Strongly correlated electrons", "cond-mat.soft": "Soft condensed matter", "cond-mat.stat-mech": "Statistical mechanics", "cond-mat.supr-con": "Superconductivity", "physics.optics": "Optics", "physics.flu-dyn": "Fluid dynamics", "physics.chem-ph": "Chemical physics",
       "astro-ph.GA": "Astrophysics of galaxies", "astro-ph.HE": "High energy astrophysical phenomena", "astro-ph.CO": "Cosmology and nongalactic astrophysics", "astro-ph.SR": "Solar and stellar astrophysics", "astro-ph.EP": "Earth and planetary astrophysics", "astro-ph.IM": "Instrumentation and methods for astrophysics"}
@family("preprint_subject", "research-indexing", "choice", "publisher_field", "classify", "Which is the primary arXiv category of this preprint?", ARX,
        "The primary category on the arXiv record: chosen by the authors and checked by arXiv's moderators, who may change it. Categories that overlap strongly with a listed one are left out.", ["arxiv-metadata"], decision="File a new manuscript under the right subject")
def _():
    for x in rows("select * from {arxiv-metadata}"):
        if x["categories"] and x["categories"][0] in ARX:
            d = re.search(r"(\d{1,2}) (\w{3}) (\d{4})", x["first"]); M = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
            yield Cand(x["id"], "%s\n%s" % (x["title"], clean(x["abstract"], 1300)), x["categories"][0], None, x["id"], "https://arxiv.org/abs/" + x["id"], {"categories": x["categories"]}, date="%s-%02d-%02d" % (d.group(3), M.index(d.group(2)) + 1, int(d.group(1))) if d else "")

HUMAN = " Until 2018 people at the library assigned these fields with the help of a program's suggestions; for some journals they only reviewed the program's choice, and the record does not say which."
NAMES = re.compile(r"(?i)randomi[sz]|meta-?\s?analy|systematic(?:ally)? review|observational|case[- ](?:report|series)|validat|guideline|protocol|\breview")
@family("study_type", "research-indexing", "choice", "publisher_field", "classify", "Which type of study does this abstract report?", {k: v[1] for k, v in PT.items()},
        "The publication type on the PubMed record. Titles are withheld, sentences that name one of the types are cut, and articles with more than one of these types are left out." + HUMAN, ["pubmed-records-cc-by"], decision="Screen abstracts for an evidence review")
def _():
    inv = {v[0]: k for k, v in PT.items()}
    for x in rows("select * from {pubmed-records-cc-by}"):
        k = {inv[t] for t in x["pub_types"] if t in inv}
        if len(k) != 1 or "Systematic Review" in x["pub_types"]: continue
        k = k.pop(); a = " ".join(s for s in re.split(r"(?<=[.!?:])\s+", body(x["abstract"], 3900)) if not NAMES.search(s)); a = clean(a, 1500)
        if len(a) > 350: yield Cand(x["pmid"], a, k, None, x["pmid"], "https://pubmed.ncbi.nlm.nih.gov/%s/" % x["pmid"], {"publication_types": x["pub_types"]}, date=x["date"] or "")

@family("main_mesh_heading", "research-indexing", "choice", "publisher_field", "match", "Under which subject heading did the National Library of Medicine index this article as a main topic?", {},
        "A Medical Subject Heading marked as a major topic on the PubMed record. Wrong options stand next to it in the same branch of the heading tree and were not assigned to the article; headings above or below an assigned one are left out." + HUMAN, ["pubmed-records-cc-by", "mesh-tree-2016"], decision="Index an article with the right subject heading")
def _():
    T = defaultdict(list); K = defaultdict(list)
    for x in rows("select * from {mesh-tree-2016} order by tree"): T[x["heading"]].append(x["tree"]); K[x["tree"].rpartition(".")[0]].append(x["heading"])
    for x in rows("select * from {pubmed-records-cc-by}"):
        a = body(x["abstract"], 1200); low = (x["title"] + " " + a).lower(); r = rng("mesh", x["pmid"]); M = sorted({m for m in x["mesh_major"] if m in T and len(T[m][0]) > 7 and m.lower() not in low}); mine = [t for m in x["mesh"] for t in T.get(m, [])]; r.shuffle(M)
        for m in M:
            pool = sorted({s for t in T[m] if "." in t for s in K[t.rpartition(".")[0]]} - set(x["mesh"]) - {m}); pool = [p for p in pool if p.lower() not in low and not any(q.startswith(t + ".") or t.startswith(q + ".") for q in T[p] for t in mine)]
            if len(pool) >= 4: break
        else: continue
        if len(a) < 300: continue
        o, l = lettered(r, m, r.sample(pool, min(5, len(pool)))); yield Cand(x["pmid"], "%s\n%s" % (x["title"], a), l, o, x["pmid"], "https://pubmed.ncbi.nlm.nih.gov/%s/" % x["pmid"], {"major_topics": x["mesh_major"], "tree_numbers": T[m]}, date=x["date"] or "")

FLIP = [("increased", "decreased"), ("increases", "decreases"), ("increase", "decrease"), ("higher", "lower"), ("greater", "lower"), ("improved", "worsened"), ("improves", "worsens"), ("improve", "worsen"), ("longer", "shorter"), ("positively", "negatively"), ("positive", "negative"), ("superior", "inferior"), ("common", "rare"), ("high", "low"), ("reduced", "increased"), ("reduces", "increases"), ("reduce", "increase"), ("reduction", "increase"), ("effective", "ineffective"), ("was associated", "was not associated"), ("were associated", "were not associated"), ("is associated", "is not associated"), ("significant", "non-significant")]
MAP = defaultdict(list)
for _a, _b in FLIP: MAP[_a].append(_b); MAP[_b].append(_a)
FRX = re.compile(r"(?<![\w-])(%s)(?![\w-])" % "|".join(sorted(MAP, key=len, reverse=True)))
BE = re.compile(r"(?i)\b(?:is|are|was|were|be|been|being|remains?|remained|proved|appears?|appeared|seems?|seemed)(?: to be)?(?: (?:not|also|more|less|very|most|much|both|as|quite|even|still|only|\w+ly))* $")
def turns(s, m):
    """True when the word is what the sentence says was found, so that its opposite turns the finding around: not a name (lower extremity), an aim (to reduce bias) or a term (harm reduction)."""
    w, a, b = m.group(), s[:m.start()], s[m.end():]
    if "associated" in w: return True
    if re.match(r"[-/]|\s+(?:extremit|limb|back|respiratory|urinary|gastro|abdom|lip|jaw|education|bound|quality|income|resolution|throughput|charged|bile|hepatic|carotid|cause)", b) or re.search(r"(?i)\b(?:no|non|without|whether|if|how|by|any) (?:\w+ly )?$", a): return False
    if w in ("common", "rare", "effective", "ineffective", "superior", "inferior"): return bool(BE.search(a))
    if w in ("high", "low"): return bool(BE.search(a)) and not re.match(r"\s+[a-z]+ed\b", b)
    if w in ("positive", "negative"): return bool(re.match(r"\s+(?:association|correlation|effect|impact|influence|relationship|relation|predictor)s?\b", b))
    if w in ("positively", "negatively"): return bool(re.search(r"(?:associat|correlat|affect|influenc|impact|relat)\w*[^.;]{0,40}$", a) or re.match(r"\s+(?:associat|correlat|affect|influenc|impact|relat)", b))
    if w in ("higher", "lower", "greater", "longer", "shorter"): return bool(BE.search(a) or re.search(r"(?i)\b(?:significantly|markedly|slightly|had|have|has|showed|with) (?:a |an )?$", a) and re.search(r"\bthan\b|\bcompared\b", b[:120]))
    if w in ("significant", "non-significant"): return bool(BE.search(a) or re.match(r"\s+(?:association|correlation|difference|effect|increase|decrease|reduction|improvement|relationship|predictor)s?\b", b))
    if w == "reduction" or w in ("increase", "decrease") and re.match(r"\s+(?:in|of)\b", b): return bool(re.search(r"(?i)\b(?:a|an|the|significant|marked|substantial|further|small|large|dose-dependent|observed) $", a) and re.match(r"\s+(?:in|of)\b", b))
    if re.search(r"\bto $", a): return bool(re.search(r"(?i)\b(?:appears?|appeared|seems?|seemed|tend(?:s|ed)?|found|shown|likely|known|demonstrated|proved|led|leads?) to $", a))      # any other "to reduce" is an aim
    return True
@family("conclusion_agrees", "research-indexing", "noul", "injected_error", "verify", "Is this the conclusion that fits the results in the abstract, or has its direction been turned around?", {"yes": "It fits the reported results.", "no": "It says the opposite of what was found in at least one point."},
        "Structured CC BY abstracts, shown without their conclusions section. The statement is a sentence of that section. In half of the items code replaced one word by its opposite, such as higher by lower, at a place where the word states the finding.", ["pubmed-records-cc-by"], balance=1.0, decision="Check that a summary of a study states the direction of its result correctly")
def _():
    for x in rows("select * from {pubmed-records-cc-by}"):
        m = re.search(r"(?is)<h4>\s*(?:conclusions?|interpretation|discussion)[^<]*</h4>(.*)", x["abstract"]); a = x["abstract"][:m.start()] if m else ""
        if not m or not re.search(r"(?i)<h4>[^<]*(?:results|findings)", a): continue
        a = body(a, 3900); S = [s for s in re.split(r"(?<=[a-z0-9)]\.)\s+(?=[A-Z])", body(re.split(r"<h4>", m.group(1))[0])) if 60 < len(s) < 400 and FRX.search(s) and not re.search(r"(?i)should|must|could|further|future|need|may be useful|limit|understanding|awareness|whether|not support|negligible|strateg|potential|hypothes", s)]
        if not S or len(a) < 400 or len(a) > 2400: continue
        r = rng("conc", x["pmid"]); s = r.choice(S); e = {}; P = [w for w in FRX.finditer(s) if not re.match(r"\s+(?:[a-z]+e|understand|know|predict|explain|see|determine|assess)\b", s[w.end():]) and turns(s, w)]
        if not P: continue
        if r.random() < .5:
            w = r.choice(P); new = r.choice(MAP[w.group()]); e = {"original": s, "word": w.group(), "changed_to": new}; s = s[:w.start()] + new + s[w.end():]
        yield Cand(x["pmid"], "ABSTRACT\n%s\n\nCONCLUSION TO CHECK\n%s" % (a, s), "no" if e else "yes", None, x["pmid"], "https://pubmed.ncbi.nlm.nih.gov/%s/" % x["pmid"], e or {"conclusion_as_published": s}, date=x["date"] or "")

# ------------------------------------------------------------------ funding
IC = {"NCI": "National Cancer Institute", "NIAID": "National Institute of Allergy and Infectious Diseases", "NHLBI": "National Heart, Lung, and Blood Institute", "NINDS": "National Institute of Neurological Disorders and Stroke", "NIGMS": "National Institute of General Medical Sciences", "NIDDK": "National Institute of Diabetes and Digestive and Kidney Diseases", "NIA": "National Institute on Aging", "NIMH": "National Institute of Mental Health", "NICHD": "National Institute of Child Health and Human Development", "NIDA": "National Institute on Drug Abuse", "NEI": "National Eye Institute",
      "NIAMS": "National Institute of Arthritis and Musculoskeletal and Skin Diseases", "NIDCD": "National Institute on Deafness and Other Communication Disorders", "NIBIB": "National Institute of Biomedical Imaging and Bioengineering", "NIEHS": "National Institute of Environmental Health Sciences", "NIAAA": "National Institute on Alcohol Abuse and Alcoholism", "NIDCR": "National Institute of Dental and Craniofacial Research", "NIMHD": "National Institute on Minority Health and Health Disparities", "NINR": "National Institute of Nursing Research", "NHGRI": "National Human Genome Research Institute", "NCCIH": "National Center for Complementary and Integrative Health", "NLM": "National Library of Medicine"}
ICX = re.compile(r"\b(?:%s|NCCAM|NIH)\b|National (?:Institutes?|Center|Library|Cancer|Eye|Human|Heart)\b[^.;,)]{0,90}" % "|".join(IC))
def grant(x, n=1500):
    a = re.sub(r"(?i)^\W*(?:description\s*\(provided by applicant\)|project summary(?:\s*/\s*abstract)?|project summary|abstract|summary)\W*", "", x["abstract"]); return "%s\n%s" % (ICX.sub("[agency]", x["title"]), clean(ICX.sub("[agency]", a), n))
@family("nih_institute", "research-funding", "choice", "publisher_field", "classify", "Which NIH institute or centre administers this grant?", IC,
        "The administering institute on the NIH RePORTER record. Names and acronyms of the institutes are masked. Many projects would fit two institutes.", ["nih-reporter-projects"], decision="Refer a grant application to the right institute")
def _():
    for x in rows("select * from {nih-reporter-projects}"):
        g = grant(x)
        if x["ic"] in IC and (x["activity"] == "R01" or x["ic"] in ("NINR", "NLM", "NCCIH", "NHGRI", "NIMHD", "NIBIB")) and nobody(g): yield Cand(x["core"], g, x["ic"], None, x["core"], "https://reporter.nih.gov/project-details/%s" % x["appl_id"], {"administering_ic": x["ic_name"], "project": x["core"]}, date=x["notice"] or str(x["fy"]))

SECT = lambda s: clean(re.sub(r"\s*\[[^\]]*\]\s*$", "", (s or "").replace("\r", " ").replace("\n", " ")))
def plain(s):
    """A panel name without its code and without a letter that only splits one panel in two."""
    return re.sub(r"(?i)\s+[A-Z]$", "", re.sub(r"(?i)\s*study section\s*$", "", clean(SECT(s).replace("\r", " "))))
def alike(a, b):
    """Two panel names that a reader cannot tell apart from an abstract."""
    A, B = set(head(a)), set(head(b)); return a == b or a in b or b in a or len(A & B) >= .6 * min(len(A), len(B))
EG = {"1501": "Genes, cells and molecules", "1502": "Biological systems and functions", "1503": "Evolution and ecology", "1504": "Chemistry", "1505": "Physics", "1506": "Geosciences", "1507": "Computer science", "1508": "Mathematics and statistics", "1509": "Civil, industrial and systems engineering", "1510": "Electrical and computer engineering", "1511": "Materials and chemical engineering", "1512": "Mechanical engineering"}
@family("nserc_evaluation_group", "research-funding", "choice", "publisher_field", "classify", "Which evaluation group of the Canadian research council NSERC reviewed this proposal for a Discovery Grant?", EG,
        "The committee code on the council's award record. The applicant proposes the group and the council decides.", ["nserc-awards"], decision="Route a proposal to a review committee")
def _():
    for x in rows("select * from {nserc-awards} where program_id='RGPIN'"):
        if x["committee_code"] in EG and len(x["summary"]) > 400 and nobody(x["title"], clean(x["summary"], 1300)): yield Cand(x["id"], "%s\n%s" % (x["title"], clean(x["summary"], 1300)), x["committee_code"], None, x["id"], "https://open.canada.ca/data/en/dataset/c1b0f627-8c29-427c-ab73-33968ad9176e", {"committee": x["committee"], "application": x["id"]}, date=(re.search(r"-(\d{4})$", x["id"]) or [0, ""])[1])

# ------------------------------------------------------------------ patents
IPC = {"A01": "Agriculture, forestry, animal husbandry, hunting, fishing", "A23": "Foods and their treatment", "A47": "Furniture, domestic articles and appliances", "A61": "Medical or veterinary science, hygiene", "A63": "Sports, games, amusements",
       "B01": "Physical or chemical processes or apparatus in general (separating, mixing, catalysis)", "B23": "Machine tools, metal-working", "B29": "Working of plastics", "B60": "Vehicles in general", "B61": "Railways", "B62": "Land vehicles that do not run on rails (cycles, motor vehicle bodies, trailers)", "B64": "Aircraft, aviation, space vehicles", "B65": "Conveying, packing, storing", "B66": "Hoisting, lifting, hauling",
       "C02": "Treatment of water, waste water or sewage", "C07": "Organic chemistry", "C08": "Organic macromolecular compounds (polymers)", "C09": "Dyes, paints, adhesives, miscellaneous compositions", "C10": "Petroleum, gas, fuels, lubricants", "C11": "Animal or vegetable oils and fats, detergents, candles", "C12": "Biochemistry, microbiology, enzymes, genetic engineering, beer, wine and spirits", "C22": "Metallurgy, alloys", "D21": "Paper-making, cellulose",
       "E01": "Construction of roads, railways or bridges", "E02": "Hydraulic engineering, foundations, soil shifting", "E04": "Building", "E05": "Locks, keys, window or door fittings, safes", "E06": "Doors, windows, shutters, roller blinds, ladders", "E21": "Earth or rock drilling, mining",
       "F01": "Machines or engines in general, steam engines, engine lubrication, valves and exhaust", "F02": "Combustion engines, gas-turbine plants", "F03": "Machines or engines for liquids, wind motors", "F04": "Pumps, compressors, positive-displacement machines for liquids", "F16": "Engineering elements (fasteners, bearings, gears, valves, pipes), insulation", "F21": "Lighting", "F23": "Combustion apparatus and processes", "F24": "Heating, ranges, ventilating",
       "G01": "Measuring, testing", "G02": "Optics", "G06": "Computing, calculating, counting", "G10": "Musical instruments, acoustics, speech", "H01": "Basic electric elements", "H02": "Generation, conversion or distribution of electric power", "H04": "Electric communication technique"}
def cipo_url(n): return "https://www.ic.gc.ca/opic-cipo/cpd/eng/patent/%s/summary.html" % n
@family("patent_ipc_class", "patent-filings", "choice", "publisher_field", "classify", "In which class of the International Patent Classification was this application filed?", IPC,
        "The classification symbols on the Canadian Patent Database record, given by patent offices. Only applications whose symbols all lie in one class are used. Class names are shortened from the official ones.", ["cipo-patent-applications"], decision="Route a patent application to the right examining unit")
def _():
    for x in rows("select * from {cipo-patent-applications}"):
        k = {i["class_code"] for i in x["ipc"]}
        if len(k) == 1 and (c := next(iter(k))) in IPC and len(x["abstract"]) > 150: yield Cand(str(x["number"]), "%s\n%s" % (x["title"], clean(x["abstract"], 1300)), c, None, "CA%s" % x["number"], cipo_url(x["number"]), {"symbols": sorted({i["subclass"] + " " + i["group"] for i in x["ipc"]})}, date=x["filed"] or "")

DEP = re.compile(r"^(The|An?) ([^,;:]{2,110}?),? ((?:according to|as claimed in|as defined in|as recited in|as set forth in|as described in|in accordance with|as in|defined in|recited in|of|in) [Cc]laim )(\d+)\b")
STOPW = set("the a an of for and or to in with which wherein comprising said one at least more improved new used using having".split())
def head(s): return [w for w in re.findall(r"[a-z]+", s.lower()) if w not in STOPW]
def refs(c): return [int(n) for m in re.finditer(r"(?i)\bclaims?\s+((?:\d+(?:\s*(?:,|or|and|to|-|through)\s*)*)+)", c) for n in re.findall(r"\d+", m.group(1))]
MULTI = re.compile(r"^(The|An?) ([^,;:]{2,110}?),? (?:according to|as claimed in|as defined in|as recited in|of|in) (?:any (?:one )?of |either of |one of )?[Cc]laims? (\d+)\b")
def names(c):
    """What a claim is about: the last word before the first preposition, participle or comma. "A method for modulating a light source" is about a method."""
    s = re.split(r"(?i)\b(?:for|of|to|in|with|having|has|that|which|where\w*|compris\w+|consist\w*|contain\w*|includ\w+|using|used|according|as|by|on|at|from|adapted|configured|suitable|capable|characteri[sz]ed|formed|made|obtain\w+|operable|is|are|being|when)\b|[,:;(]", c)[0]
    w = [z for z in re.findall(r"[a-z]+", s.lower()) if z not in ("a", "an", "the")]; return re.sub(r"(?<=[a-z]{3})s$", "", w[-1]) if w else None
def kin(c, parent):
    """Does a dependent claim name the same thing as the claim it refers to?"""
    a, b = names(c), names(parent); return bool(a and b) and a == b
@family("patent_claim_reference", "patent-filings", "noul", "injected_error", "verify", "Every dependent claim must refer to an earlier claim of this set, and must be about the same kind of thing as that claim. Does one of the claims break this rule?", {"yes": "One claim refers to a wrong claim.", "no": "Every reference is in order."},
        "Claim sets of Canadian patent applications as laid open or granted, cut to the start of each claim. Code checked that the original references all follow the rule. Sets with a use claim are left out, because a use claim is a kind of its own. Code then pointed one dependent claim at a different earlier claim: in half of the items at one about another kind of thing, in the other half at one about the same kind. Both halves therefore have a reference rewritten, and no rule about claim numbers alone can tell them apart.",
        ["cipo-patent-claims", "cipo-patent-applications"], numeric=True, balance=1.0, decision="Check the formalities of a claim set before filing")
def _():
    T = {x["number"]: x for x in rows("select number,title,filed from {cipo-patent-applications}")}
    for x in rows("select * from {cipo-patent-claims}"):
        C = [re.sub(r"(?<=[a-z;])[,;] \d{1,3},(?= [a-z])", "", c) for c in x["claims"]]; n = len(C); D = []; ok = n <= 22
        for i, c in enumerate(C, 1):
            R = refs(c); m = DEP.match(c)
            if any(k >= i or k < 1 for k in R) or re.search(r"(?i)\b(?:preceding|previous|foregoing|above) claims|any of the claims|\bclaims?\s+(?:\d+ (?:to|or|and) )?(?=[a-z])", c): ok = False; break
            m = m or MULTI.match(c)
            if m and m.group(1) == "The":
                if not kin(c, C[min(R) - 1]): ok = False; break
                if len(R) == 1 and DEP.match(c): D.append(i)
            elif R and not re.match(r"(?i)(a|an|use|process|method)\b", c): ok = False; break
        if not ok or len(D) < 3 or x["number"] not in T: continue
        if any(re.match(r"(?i)\s*(?:a |the )?use\b|when used\b", c) for c in C): continue                 # a use claim is a kind of its own, which the test below cannot see
        r = rng("claim", x["number"]); S = list(C); e = {}
        # every item has one reference rewritten: in half of them to a claim about another kind of thing, in the other half to one about the same kind
        M = {}
        for i in D:
            o = int(DEP.match(C[i - 1]).group(4)); near = lambda K: min(K, key=lambda k: (abs(k - o), k)) if K else None
            W = near([k for k in range(1, i) if k != o and names(C[k - 1]) and not kin(C[i - 1], C[k - 1])]); G = near([k for k in range(1, i) if k != o and kin(C[i - 1], C[k - 1])])
            if W and G: M[i] = (o, W, G)
        if not M: continue
        i = r.choice(sorted(M)); o, W, G = M[i]; wrong = r.random() < .5; new = W if wrong else G
        m = DEP.match(C[i - 1]); S[i - 1] = C[i - 1][:m.start(4)] + str(new) + C[i - 1][m.end(4):]
        e = {"claim": i, "refers_to": new, "original": o, "names": clean(m.group(2), 60), "claim_%d_names" % new: clean(re.split(r"(?i)\bcomprising|\bwherein|,", C[new - 1])[0], 60), "another_kind": wrong}
        w = max(90, min(190, 2300 // n)); t = "\n".join("%d. %s" % (i, c if len(c) <= w else c[:w].rsplit(" ", 1)[0] + " ...") for i, c in enumerate(S, 1))
        yield Cand(str(x["number"]), "Title: %s\nThe set has %d claims. Long claims are cut.\n%s" % (T[x["number"]]["title"], n, t), "yes" if wrong else "no", None, "CA%s" % x["number"], cipo_url(x["number"]), e, date=T[x["number"]]["filed"] or "")

# ------------------------------------------------------------------ specimens, structures, registers
def day(s):
    """Day, month or year precision as given -> (first possible day, last possible day)."""
    P = [p for p in str(s or "").split("/") if re.match(r"\d{4}", p)]
    if not P: return None
    a, b = P[0][:10], P[-1][:10]; return a + {4: "-01-01", 7: "-01"}.get(len(a), ""), b + {4: "-12-31", 7: "-31"}.get(len(b), "")
def label_lines(x, *skip):
    N = [("Name", x["acceptedScientificName"]), ("Family", x["family"]), ("Country", x["country"]), ("State or province", x["stateProvince"]), ("County", x["county"]), ("Locality", x["locality"]), ("Habitat", x["habitat"]), ("Elevation", "%s m" % num(x["elevation"]) if x["elevation"] else None), ("Type status", x["typeStatus"]), ("Preparation", x["preparations"]), ("Collection", " ".join(v for v in (x["institutionCode"], x["collectionCode"]) if v) or None)]
    return [(k, v) for k, v in N if v and k not in skip]
CUT = "2014-10-12"
ISO2 = {"Argentina": "AR", "Australia": "AU", "Bolivia (Plurinational State of)": "BO", "Brazil": "BR", "Cameroon": "CM", "Canada": "CA", "Chile": "CL", "China": "CN", "Chinese Taipei": "TW", "Colombia": "CO", "Costa Rica": "CR", "Cuba": "CU", "Denmark": "DK", "Ecuador": "EC", "Ethiopia": "ET", "Finland": "FI", "France": "FR", "Germany": "DE", "Ghana": "GH", "Greece": "GR", "Guatemala": "GT", "India": "IN", "Indonesia": "ID", "Iran (Islamic Republic of)": "IR", "Italy": "IT", "Japan": "JP", "Kenya": "KE", "Korea, Republic of": "KR", "Madagascar": "MG", "Malaysia": "MY", "Mexico": "MX", "Namibia": "NA", "Nepal": "NP", "New Zealand": "NZ", "Nigeria": "NG", "Norway": "NO", "Panama": "PA", "Papua New Guinea": "PG", "Peru": "PE", "Philippines": "PH", "Russian Federation": "RU", "South Africa": "ZA", "Spain": "ES", "Sweden": "SE", "Tanzania, United Republic of": "TZ", "Thailand": "TH", "T\u00fcrkiye": "TR", "United States of America": "US", "Viet Nam": "VN"}    # the facility's own list of country codes
def nobody(*t):
    """True when the shared name check finds no private person in any of these texts. Used wherever naming someone would set them beside a verdict, a retraction or a funder's choice."""
    return not any(named(z) or titled(z) for z in t)
def ninety(d):
    """The date the specimen was collected, kept only from 1900 on, as older ones fall outside what the benchmark records."""
    return d if d[:2] in ("19", "20") else ""
def deg(v): return ("%.5f" % v).rstrip("0").rstrip(".")
@family("real_specimen_coordinate_error", "science-records", "choice", "arithmetic", "verify", "Do the coordinates of this museum specimen fit the place on its label? Positive latitude is north and positive longitude is east.", {"fits": "They fit.", "longitude_sign": "The longitude has the wrong sign (east instead of west, or the reverse).", "latitude_sign": "The latitude has the wrong sign (north instead of south, or the reverse).", "swapped": "Latitude and longitude are swapped."},
        "An automatic check of the Global Biodiversity Information Facility, kept only where the facility's own gazetteer agrees with it: the published point does not fall in the country on the label, and the repaired point does. Records whose points fall in no country at all, at sea for instance, are left out, because the check cannot be confirmed for them. The coordinates are shown as the museum published them. The errors are the museums' own.",
        ["gbif-specimens", "gbif-published-coordinates", "gbif-point-countries"], real=True, balance=1.0, cap=3000,
        # of 43,583,496 CC0 preserved specimens with coordinates, GBIF flags 92,473 negated longitudes, 43,534 negated latitudes and 4,359 swapped pairs (December 2026)
        natural={"fits": .99678, "longitude_sign": .00212, "latitude_sign": .001, "swapped": .0001}, decision="Repair specimen coordinates before a map or a model uses them")
def _():
    V = {x["key"]: x for x in rows("select * from {gbif-published-coordinates}")}; G = {x["key"]: x for x in rows("select * from {gbif-point-countries}")}; F = {"PRESUMED_NEGATED_LONGITUDE": "longitude_sign", "PRESUMED_NEGATED_LATITUDE": "latitude_sign", "PRESUMED_SWAPPED_COORDINATE": "swapped"}
    for x in rows("select * from {gbif-specimens}"):
        v = V.get(x["key"]); k = [F[i] for i in x["issues"] if i in F]
        if not v or len(k) > 1 or any(i in x["issues"] for i in ("COUNTRY_COORDINATE_MISMATCH", "ZERO_COORDINATE", "COUNTRY_DERIVED_FROM_COORDINATES", "COORDINATE_INVALID")): continue
        a, b = v["latitude"], v["longitude"]; c = (x["decimalLatitude"], x["decimalLongitude"]); k = k[0] if k else "fits"
        want = {"fits": (a, b), "longitude_sign": (a, -b), "latitude_sign": (-a, b), "swapped": (b, a)}[k]
        if abs(want[0] - c[0]) > .001 or abs(want[1] - c[1]) > .001 or min(abs(a), abs(b)) < 1: continue
        if k == "swapped" and abs(a - b) < 10: continue                                                       # the two readings lie close together, so the place may just be across a border
        g = G.get(x["key"]); land = lambda f: (g[f] or "").split(",") if g and g[f] else []                   # the countries the facility's gazetteer gives for a point
        iso = ISO2.get(x["country"] or "")
        if not g or not iso: continue
        if k == "fits" and iso not in land("published_in"): continue                                          # the point must really fall in the country on the label
        if k != "fits" and (iso in land("published_in") or iso not in land("read_as_in")): continue
        yield Cand(str(x["key"]), "\n".join("%s: %s" % z for z in label_lines(x, "Type status", "Preparation", "Habitat")) + "\nLatitude: %s\nLongitude: %s" % (deg(a), deg(b)), k, None, str(x["key"]), "https://www.gbif.org/occurrence/%s" % x["key"], {"flags": x["issues"], "corrected": c}, date=ninety((day(x["eventDate"]) or ("", ""))[0]))

HDR = {"HYDROLASE": "Hydrolase", "TRANSFERASE": "Transferase", "OXIDOREDUCTASE": "Oxidoreductase", "LYASE": "Lyase", "LIGASE": "Ligase", "ISOMERASE": "Isomerase", "MEMBRANE PROTEIN": "Membrane protein", "VIRAL PROTEIN": "Viral protein", "IMMUNE SYSTEM": "Immune system", "TRANSPORT PROTEIN": "Transport protein", "TRANSCRIPTION": "Transcription", "TRANSLATION": "Translation", "SIGNALING PROTEIN": "Signaling protein", "RIBOSOME": "Ribosome", "DNA": "DNA", "RNA": "RNA", "SUGAR BINDING PROTEIN": "Sugar-binding protein", "CELL ADHESION": "Cell adhesion", "CHAPERONE": "Chaperone",
       "ELECTRON TRANSPORT": "Electron transport", "DE NOVO PROTEIN": "De novo designed protein", "MOTOR PROTEIN": "Motor protein", "PHOTOSYNTHESIS": "Photosynthesis", "HORMONE": "Hormone", "TOXIN": "Toxin", "STRUCTURAL PROTEIN": "Structural protein", "OXYGEN STORAGE/TRANSPORT": "Oxygen storage or transport", "LUMINESCENT PROTEIN": "Luminescent or fluorescent protein", "CELL CYCLE": "Cell cycle", "APOPTOSIS": "Apoptosis", "BLOOD CLOTTING": "Blood clotting", "ANTIBIOTIC": "Antibiotic", "METAL BINDING PROTEIN": "Metal-binding protein", "LIPID BINDING PROTEIN": "Lipid-binding protein"}
@family("protein_structure_class", "science-records", "choice", "publisher_field", "classify", "Under which class is this structure filed in the Protein Data Bank?", HDR,
        "The classification in the entry's header, proposed by the depositors and set by the archive's staff. Titles that contain the class name are left out, and each title is used once.", ["pdb-entries"], decision="File a new structure under the right class")
def _():
    seen = set()
    for x in rows("select * from {pdb-entries} order by id"):
        t = re.sub(r"(?i)\b(?:crystal|solution|nmr|cryo-?em|x-ray|high[- ]resolution|structures?|of|the|in complex with|complex(?:ed)?|at|resolution|\d+(?:\.\d+)?|a|angstroms?|and|mutant|form)\b|\W", "", x["title"]).lower()[:28]
        if x["header"] not in HDR or len(x["title"]) < 25 or t in seen or x["header"].lower() in x["title"].lower() or "group deposition" in x["title"].lower(): continue
        seen.add(t); m = re.match(r"(\d\d)/(\d\d)/(\d\d)", x["date"]); y = int(m.group(3)) if m else 0
        yield Cand(t, "Title: %s\nSource organism: %s\nMethod: %s" % (x["title"], x["source"].title() if x["source"].isupper() else x["source"], x["method"].capitalize()), x["header"], None, x["id"], "https://www.rcsb.org/structure/" + x["id"], {"header": x["header"]}, date="%d-%s-%s" % (y + (1900 if y > 60 else 2000), m.group(1), m.group(2)) if m else "")

EC = {"1.1": "Oxidoreductase acting on the CH-OH group of donors", "1.2": "Oxidoreductase acting on the aldehyde or oxo group of donors", "1.3": "Oxidoreductase acting on the CH-CH group of donors", "1.4": "Oxidoreductase acting on the CH-NH2 group of donors", "1.5": "Oxidoreductase acting on the CH-NH group of donors", "1.8": "Oxidoreductase acting on a sulfur group of donors", "1.11": "Oxidoreductase acting on a peroxide as acceptor", "1.13": "Oxygenase acting on a single donor, with incorporation of molecular oxygen", "1.14": "Oxygenase acting on paired donors, with incorporation or reduction of molecular oxygen", "1.17": "Oxidoreductase acting on CH or CH2 groups",
      "2.1": "Transferase of one-carbon groups", "2.3": "Acyltransferase", "2.4": "Glycosyltransferase", "2.5": "Transferase of alkyl or aryl groups other than methyl groups", "2.6": "Transferase of nitrogenous groups", "2.7": "Transferase of phosphorus-containing groups", "2.8": "Transferase of sulfur-containing groups",
      "3.1": "Hydrolase acting on ester bonds", "3.2": "Glycosylase (hydrolase of glycosyl compounds)", "3.4": "Peptidase (hydrolase of peptide bonds)", "3.5": "Hydrolase acting on carbon-nitrogen bonds other than peptide bonds", "3.6": "Hydrolase acting on acid anhydrides", "4.1": "Carbon-carbon lyase", "4.2": "Carbon-oxygen lyase", "4.3": "Carbon-nitrogen lyase", "4.4": "Carbon-sulfur lyase",
      "5.1": "Racemase or epimerase", "5.3": "Intramolecular oxidoreductase", "5.4": "Intramolecular transferase (mutase)", "5.5": "Intramolecular lyase", "6.2": "Ligase forming carbon-sulfur bonds", "6.3": "Ligase forming carbon-nitrogen bonds", "7.2": "Translocase of inorganic cations"}
@family("organisation_name_match", "science-records", "choice", "publisher_field", "match", "An author's affiliation gives this name. Which registered organisation is meant?", {},
        "The other names on the organisation's record in the Research Organization Registry, kept by the registry's curators. Wrong options are the registered organisations in the same country whose names look most alike. Names that several organisations share are left out.", ["ror-organisations"], decision="Link an affiliation to an organisation identifier")
def _():
    norm = lambda s: re.sub(r"\W+", " ", s.lower()).strip(); R = [x for x in rows("select * from {ror-organisations} order by id") if x["name"]]; own = defaultdict(set); W = defaultdict(lambda: defaultdict(list)); G = set("of the and for de la del des et du und der di e y in at center centre institute university hospital college school national research association society foundation department".split())
    tok = lambda s: {w for w in norm(s).split() if len(w) > 2}
    for i, x in enumerate(R):
        for n in x["names"]: own[norm(n["value"])].add(x["id"])
        for w in tok(x["name"]): W[x["country"]][w].append(i)
    for i, x in enumerate(R):
        A = sorted({n["value"] for n in x["names"] if "ror_display" not in n["types"] and "acronym" not in n["types"] and len(n["value"]) > 8 and re.search(r"[A-Za-z]{4}", n["value"]) and len(own[norm(n["value"])]) == 1}); me = tok(x["name"]); r = rng("ror", x["id"]); r.shuffle(A)
        A = [a for a in A if norm(a) not in norm(x["name"]) and norm(x["name"]) not in norm(a) and len(tok(a) & me) <= .67 * len(me)]
        if not A or not x["city"]: continue
        a = A[0]; q = Counter()
        for w in sorted(tok(a) | me):
            c = W[x["country"]].get(w, ())
            if len(c) < 3000:
                for j in c: q[j] += (1 if w in G else 3) / (1 + math.log(1 + len(c)) / 4) + (.6 if R[j]["city"] == x["city"] else 0)
        P = [R[j]["name"] for j, _s in sorted(q.items(), key=lambda z: (-z[1], z[0]))[:12] if j != i and not (tok(a) and tok(a) == tok(R[j]["name"]))][:5]
        if len(P) < 4: continue
        o, l = lettered(r, x["name"], P); yield Cand(x["id"], "Name in the affiliation: %s\nCity: %s\nCountry: %s" % (a, x["city"], x["country"]), l, o, x["id"], x["id"], {"registered_names": [n["value"] for n in x["names"]][:12]}, date=str(x["modified"]))
