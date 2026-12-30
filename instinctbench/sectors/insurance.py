"""Insurance: health claims, health plans, workers' compensation, property, motor, underwriting, policy wording and complaints."""
import json, re, zipfile
from collections import Counter, defaultdict
from functools import lru_cache
from ..core import *
from ..families.util import rows, YN
from ..private import lists, named
from ..sources import sector, source

sector("insurance", "Insurance", ["524"], "Claims, coverage, medical necessity, underwriting, pricing, policy wording and complaints.", {
    "health-claims": "Health claims & medical necessity",
    "health-plans": "Health plans & cost sharing",
    "workers-comp": "Workers' compensation",
    "property-claims": "Property & flood claims",
    "motor-claims": "Motor claims",
    "underwriting": "Underwriting & pricing",
    "policy-wording": "Policy wording",
    "insurance-conduct": "Complaints & market conduct",
})
GOV = "US government work"; CMS_T = "https://www.cms.gov/about-cms/web-policies-important-links/web-policies"; FEMA_T = "https://www.fema.gov/about/openfema/terms-conditions"

def member(get, url, pat, name=None):
    """The one file in a zip whose name matches -> path, taken out of the archive."""
    p = get.file(url, name); z = zipfile.ZipFile(p); n = [m for m in z.namelist() if re.search(pat, m)][0]; q = p + ".d"
    z.extract(n, q); return q + "/" + n
CSV = "read_csv('%s', all_varchar=true, ignore_errors=true, null_padding=true, parallel=false)"

# ------------------------------------------------------------------ sources: health
IMR = "https://data.chhs.ca.gov/dataset/b79b3447-4c10-4ae6-84e2-1076f83bb24e/resource/3340c5d7-4054-4d03-90e0-5f44290ed095/download/independent-medical-review-imr-determinations-trends.csv"
IMR_HOME = "https://data.ca.gov/dataset/independent-medical-review-imr-determinations-trend"
@source("ca-dmhc-independent-medical-review", "insurance", "California Department of Managed Health Care", "CC BY, changes made", IMR_HOME, IMR_HOME,
        note="The State's portal data.ca.gov lists this dataset under Creative Commons Attribution. The file itself is served by data.chhs.ca.gov.")
def _(get): return "select * from read_csv('%s', all_varchar=true, ignore_errors=true)" % get.file(IMR, "imr.csv")

CERT_HOME = "https://data.cms.gov/quality-of-care/medicare-fee-for-service-comprehensive-error-rate-testing"
@source("cms-cert-claim-reviews", "insurance", "Centers for Medicare & Medicaid Services", GOV, CMS_T, CERT_HOME, note="Only lines billed under HCPCS Level II codes are kept: the CPT and dental codes belong to the AMA and the ADA.")
def _(get):
    n = 0
    for d in get.json("https://data.cms.gov/data.json")["dataset"]:
        if "Comprehensive Error Rate Testing" not in d["title"]: continue
        y = int(re.search(r"(20\d\d)-", d["title"]).group(1)); u = [x["downloadURL"] for x in d.get("distribution", []) if x.get("downloadURL", "").endswith(".csv")]
        if y < 2014 or not u: continue
        import csv
        for r in csv.reader(open(get.file(u[0], "cert%d.csv" % y), encoding="utf-8", errors="replace")):
            if len(r) >= 8 and re.fullmatch(r"[A-CE-Z]\d{4}", r[3].strip()): n += 1; yield {"year": y, "claim": r[0].strip(), "part": r[1].strip(), "hcpcs": r[3].strip(), "provider": r[4].strip(), "bill": r[5].strip(), "decision": r[6].strip(), "error": r[7].strip()}

HC_HOME = "https://www.cms.gov/medicare/coding-billing/healthcare-common-procedure-system/quarterly-update"
@source("cms-hcpcs-level-ii", "insurance", "Centers for Medicare & Medicaid Services", GOV, CMS_T, HC_HOME, note="Level II alpha-numeric codes, which CMS maintains. No CPT and no dental (D) codes.")
def _(get):
    p = member(get, "https://www.cms.gov/files/zip/january-2027-alpha-numeric-hcpcs-file.zip", r"ANWEB\.txt$"); D = {}
    for l in open(p, encoding="latin-1"):
        c, t = l[:5], l[10]
        if not re.fullmatch(r"[A-CE-Z]\d{4}", c) or t not in "34": continue
        if t == "3": D[c] = {"code": c, "long": l[11:91], "short": l[91:119].strip(), "coverage": l[229:230], "betos": l[256:259].strip(), "raw": l[119:320]}
        elif c in D: D[c]["long"] += l[11:91]
    for x in D.values(): x["long"] = re.sub(r"\s+", " ", x["long"]).strip(); yield x

PUF = "https://download.cms.gov/marketplace-puf/%d/%s-puf.zip"; PUF_HOME = "https://www.cms.gov/marketplace/resources/data/public-use-files"
@source("cms-marketplace-plans", "insurance", "Centers for Medicare & Medicaid Services", GOV, CMS_T, PUF_HOME)
def _(get):
    C = "BusinessYear,StateCode,IssuerId,MarketCoverage,PlanType,MetalLevel,StandardComponentId,PlanId,PlanMarketingName,CSRVariationType,IssuerActuarialValue,AVCalculatorOutputNumber,MedicalDrugDeductiblesIntegrated,MedicalDrugMaximumOutofPocketIntegrated,IsHSAEligible,IsReferralRequiredForSpecialist,TEHBInnTier1IndividualMOOP,TEHBInnTier1FamilyPerGroupMOOP,TEHBDedInnTier1Individual,TEHBDedInnTier1FamilyPerGroup,TEHBDedInnTier1Coinsurance,MEHBInnTier1IndividualMOOP,MEHBDedInnTier1Individual,MEHBDedInnTier1Coinsurance,DEHBDedInnTier1Individual".split(",")
    return " union all by name ".join("select %s from %s where DentalOnlyPlan='No'" % (",".join(C), CSV % member(get, PUF % (y, "plan-attributes"), r"\.csv$", "plan%d.zip" % y)) for y in range(2021, 2028))

BEN = ["Primary Care Visit to Treat an Injury or Illness", "Specialist Visit", "Urgent Care Centers or Facilities", "Emergency Room Services", "Emergency Transportation/Ambulance", "Inpatient Hospital Services (e.g., Hospital Stay)", "Outpatient Facility Fee (e.g.,  Ambulatory Surgery Center)", "Outpatient Surgery Physician/Surgical Services", "Generic Drugs", "Preferred Brand Drugs", "Non-Preferred Brand Drugs", "Specialty Drugs", "Laboratory Outpatient and Professional Services", "X-rays and Diagnostic Imaging", "Imaging (CT/PET Scans, MRIs)", "Mental/Behavioral Health Outpatient Services", "Outpatient Rehabilitation Services", "Skilled Nursing Facility", "Home Health Care Services", "Durable Medical Equipment", "Chiropractic Care", "Hospice Services", "Delivery and All Inpatient Services for Maternity Care", "Prenatal and Postnatal Care"]
@source("cms-marketplace-benefits", "insurance", "Centers for Medicare & Medicaid Services", GOV, CMS_T, PUF_HOME, note="Core medical benefits of a fixed sample of plan variants.")
def _(get):
    q = "select BusinessYear,StateCode,IssuerId,PlanId,BenefitName,CopayInnTier1,CoinsInnTier1,CopayOutofNet,CoinsOutofNet,IsCovered,QuantLimitOnSvc,LimitQty,LimitUnit from %s where BenefitName in (" + ",".join("'%s'" % b.replace("'", "''") for b in BEN) + ") and regexp_matches(PlanId,'-0[01]$') and md5(PlanId||BusinessYear)<'%s'"
    return " union all by name ".join(q % (CSV % member(get, PUF % (y, "benefits-and-cost-sharing"), r"\.csv$", "ben%d.zip" % y), "9") for y in (2025, 2026, 2027))

@source("cms-marketplace-rates", "insurance", "Centers for Medicare & Medicaid Services", GOV, CMS_T, PUF_HOME, note="Monthly rates by age for a fixed sample of plan and rating area pairs. Dental plans are left out by their rate.")
def _(get):
    A = ["0-14"] + [str(a) for a in range(15, 64)] + ["64 and over"]
    piv = ",".join("max(IndividualRate) filter(Age='%s') a%s,max(IndividualTobaccoRate) filter(Age='%s') t%s" % (a, re.match(r"\d+", a).group(), a, re.match(r"\d+", a).group()) for a in A)
    return " union all by name ".join("select BusinessYear,StateCode,IssuerId,PlanId,RatingAreaId,%s from %s where md5(PlanId||RatingAreaId)<'%s' group by 1,2,3,4,5 having try_cast(a40 as double)>170" % (piv, CSV % member(get, PUF % (y, "rate"), r"\.csv$", "rate%d.zip" % y), "2") for y in (2025, 2026, 2027))

MLR_HOME = "https://www.cms.gov/marketplace/resources/data/medical-loss-ratio-data-systems-resources"
MLR = {2014: "/cciio/resources/data-resources/downloads/mlr_datafilespuf_20151118.zip", 2015: "/cciio/resources/data-resources/downloads/mlr_datafilespuf_20161019.zip", 2016: "/cciio/resources/data-resources/downloads/mlr_datafilespuf_20171019.zip", 2017: "/cciio/resources/data-resources/downloads/mlr_datafilespuf_20181205.zip", 2018: "/cciio/resources/data-resources/downloads/public-use-file-2018.zip", **{y: "/files/zip/mlr-public-use-file-%d.zip" % y for y in range(2019, 2025)}}
@source("cms-medical-loss-ratio-rebates", "insurance", "Centers for Medicare & Medicaid Services", GOV, CMS_T, MLR_HOME)
def _(get):
    import csv
    csv.field_size_limit(10 ** 9)
    for y, u in MLR.items():
        a = member(get, "https://www.cms.gov" + u, r"(?i)Header.*\.csv$", "mlr%d.zip" % y); b = member(get, "https://www.cms.gov" + u, r"(?i)Part3.*\.csv$", "mlr%d.zip" % y); H = {}
        for r in csv.DictReader(open(a, encoding="utf-8-sig", errors="replace")): r = {k.lower(): v for k, v in r.items() if k}; H[r["mr_submission_template_id"]] = r
        T = defaultdict(dict)
        for r in csv.DictReader(open(b, encoding="utf-8-sig", errors="replace")):
            r = {k.lower(): v for k, v in r.items() if k}
            for m in ("individual", "small_group", "large_group"):
                for s in ("total", "cy"):
                    v = r.get("cmm_%s_%s" % (m, s))
                    if v not in (None, ""): T[r["mr_submission_template_id"], m]["%s_%s" % (r["row_lookup_code"].lower(), s)] = v
        for (i, m), v in T.items():
            h_ = H.get(i, {}); yield {"year": y, "id": i, "market": m, "company": h_.get("company_name"), "state": h_.get("business_state"), "f": json.dumps(v)}

# ------------------------------------------------------------------ sources: workers' compensation
NY_HOME = "https://data.ny.gov/Government-Finance/Assembled-Workers-Compensation-Claims-Beginning-20/jshw-gkgu"
@source("ny-wcb-assembled-claims", "insurance", "New York State Workers' Compensation Board", "OPEN-NY terms of use: free reuse, no attribution required", "https://data.ny.gov/download/77gx-ii52/application/pdf", NY_HOME, note="Carrier name, county and zip code are left out.")
def _(get):
    import csv, io, urllib.parse
    C = "claim_identifier,accident_date,assembly_date,age_at_injury,gender,average_weekly_wage,carrier_type,claim_injury_type,controverted_date,current_claim_status,first_appeal_date,first_hearing_date,hearing_count,highest_process,attorney_representative,atty_rep_ind,ime4_count,industry_desc,medical_fee_region,occupational_disease_ind,covid_19_indicator,wcio_cause_of_injury_desc,wcio_nature_of_injury_desc,wcio_pob_desc,ppd_scheduled_loss_date,c2_date,c3_date,ancr_date"
    C = [c for c in C.split(",") if c != "attorney_representative"]
    S = {"2. NON-COMP": (25, 7), "3. MED ONLY": (5, 3), "4. TEMPORARY": (10, 7), "5. PPD SCH LOSS": (5, 3), "6. PPD NSL": (2, 1), "7. PTD": (1, 0), "8. DEATH": (1, 0)}
    for y in range(2015, 2027):
        for t, (m, k) in S.items():
            w = "accident_date between '%d-01-01' and '%d-12-31T23:59:59' and claim_injury_type='%s' and claim_identifier %% %d = %d" % (y, y, t, m, k)
            x = get.text("https://data.ny.gov/resource/jshw-gkgu.csv?" + urllib.parse.urlencode({"$select": ",".join(C), "$where": w, "$limit": 20000}))
            yield from csv.DictReader(io.StringIO(x))

@source("msha-mine-injury-reports", "insurance", "US Mine Safety and Health Administration", GOV, "https://www.dol.gov/general/aboutdol/copyright", "https://arlweb.msha.gov/OpenGovernmentData/OGIMSHA.asp", note="Operator, contractor and mine names are left out.")
def _(get):
    p = member(get, "https://arlweb.msha.gov/OpenGovernmentData/DataSets/Accidents.zip", r"(?i)accidents\.txt$")
    return "select DOCUMENT_NO,CAL_YR,strftime(try_strptime(ACCIDENT_DT,'%%m/%%d/%%Y'),'%%Y-%%m-%%d') as hurt_on,DEGREE_INJURY,CLASSIFICATION,ACCIDENT_TYPE,OCCUPATION,ACTIVITY,INJURY_SOURCE,NATURE_INJURY,INJ_BODY_PART,DAYS_RESTRICT,DAYS_LOST,COAL_METAL_IND,NARRATIVE from read_csv('%s', delim='|', quote='\"', escape='\"', header=true, all_varchar=true, ignore_errors=true, strict_mode=false, parallel=false, encoding='latin-1') where length(NARRATIVE)>70 and try_cast(CAL_YR as int)>=2004 and try_cast(NO_INJURIES as int)=1" % p

# ------------------------------------------------------------------ sources: property
NC_HOME = "https://www.fema.gov/openfema-data-page/nfip-redacted-claims-v3"; NP_HOME = "https://www.fema.gov/openfema-data-page/nfip-redacted-policies-v3"; CB_HOME = "https://www.fema.gov/openfema-data-page/nfip-community-status-book-v1"
def fema(get, ds, v, q):
    import http.client, time, urllib.parse
    for n in range(4):
        try: return get.json("https://www.fema.gov/api/open/v%d/%s?%s" % (v, ds, urllib.parse.urlencode(q)), timeout=180)
        except (http.client.IncompleteRead, ConnectionError):      # a long answer that broke off: ask for it again
            if n == 3: raise
            time.sleep(10 * (n + 1))
@source("openfema-nfip-claims", "insurance", "FEMA, OpenFEMA", "OpenFEMA terms: statistical use, no re-identification, FEMA does not endorse", FEMA_T, NC_HOME, note="City, zip code, census block and coordinates are left out. Records are shown as published and are never altered.")
def _(get):
    S = "id,dateOfLoss,openDate,state,nfipRatedCommunityNumber,causeOfDamage,floodEvent,ratedFloodZone,occupancyType,numberOfFloorsInTheInsuredBuilding,basementEnclosureCrawlspaceType,elevatedBuildingIndicator,foundationType,originalConstructionDate,originalNBDate,postFIRMConstructionIndicator,primaryResidenceIndicator,totalBuildingInsuranceCoverage,totalContentsInsuranceCoverage,buildingDeductibleCode,contentsDeductibleCode,buildingDamageAmount,contentsDamageAmount,buildingPropertyValue,contentsPropertyValue,buildingReplacementCost,replacementCostBasis,netBuildingPaymentAmount,netContentsPaymentAmount,amountPaidOnBuildingClaim,amountPaidOnContentsClaim,nonPaymentReasonBuilding,nonPaymentReasonContents,waterDepth,interiorWaterDepth,exteriorWaterDepth,floodWaterDuration,floodCharacteristicsIndicator,condominiumCoverageTypeCode,numberOfUnits,disasterAssistanceCoverageRequired"
    for y in range(2004, 2027):
        n = fema(get, "NfipClaims", 3, {"$filter": "yearOfLoss eq %d" % y, "$top": 1, "$count": "true", "$select": "id"})["metadata"]["count"]; k = 4 if n > 16000 else max(1, n // 4000)
        for i in range(k): yield from fema(get, "NfipClaims", 3, {"$filter": "yearOfLoss eq %d" % y, "$top": 4000, "$skip": i * (n // k), "$select": S})["NfipClaims"]
@source("openfema-nfip-policies", "insurance", "FEMA, OpenFEMA", "OpenFEMA terms: statistical use, no re-identification, FEMA does not endorse", FEMA_T, NP_HOME, note="A fixed sample of record blocks. City, zip code, census block and coordinates are left out. Records are never altered.")
def _(get):
    S = "id,propertyState,policyEffectiveDate,policyTerminationDate,originalNBDate,originalConstructionDate,ratedFloodZone,occupancyType,numberOfFloorsInInsuredBuilding,basementEnclosureCrawlspaceType,elevatedBuildingIndicator,elevationDifference,foundationType,postFIRMConstructionIndicator,primaryResidenceIndicator,rateMethod,totalBuildingInsuranceCoverage,totalContentsInsuranceCoverage,buildingDeductibleCode,contentsDeductibleCode,totalInsurancePremiumOfThePolicy,iccPremium,reserveFundAssessment,federalPolicyFee,hfiaaSurcharge,communityProbationSurcharge,policyCost,crsClassCode,mandatoryPurchaseFlag,waitingPeriodType,nfipRatedCommunityNumber,buildingReplacementCost,policyCount,cancellationDateOfFloodPolicy,condominiumCoverageTypeCode"
    lo, hi = 223300000, 298000000
    for i in range(48): yield from fema(get, "NfipPolicies", 3, {"$filter": "id gt %d" % (lo + (hi - lo) * i // 48), "$top": 1500, "$select": S})["NfipPolicies"]
@source("openfema-nfip-communities", "insurance", "FEMA, OpenFEMA", "OpenFEMA terms: statistical use, no re-identification, FEMA does not endorse", FEMA_T, CB_HOME)
def _(get):
    for i in range(0, 30000, 5000): yield from fema(get, "NfipCommunityStatusBook", 1, {"$top": 5000, "$skip": i})["NfipCommunityStatusBook"]

CISS_HOME = "https://static.nhtsa.gov/nhtsa/downloads/CISS/2022/CISS_2022_CSV_files.zip"
@source("nhtsa-crash-investigation-sampling", "insurance", "US National Highway Traffic Safety Administration", GOV, "https://www.nhtsa.gov/about-nhtsa/privacy-policy", CISS_HOME, note="Vehicle identification numbers, zip codes, race and ethnicity are left out.")
def _(get):
    import csv
    for y in range(2017, 2026):
        T = {}
        for t in ("CRASH", "GV", "EVENT", "OCC"):
            p = member(get, "https://static.nhtsa.gov/nhtsa/downloads/CISS/%d/CISS_%d_CSV_files.zip" % (y, y), r"(?i)(^|/)%s\.csv$" % t, "ciss%d.zip" % y); T[t] = [{k.upper(): v for k, v in r.items() if k} for r in csv.DictReader(open(p, encoding="utf-8-sig", errors="replace"))]
        G = {t: defaultdict(list) for t in T}
        for t in ("GV", "EVENT", "OCC"):
            for r in T[t]: G[t][r["CASEID"]].append(r)
        K = lambda r, ks: {k.lower(): r.get(k) for k in ks.split()}
        for c in T["CRASH"]:
            i = c["CASEID"]; yield {"year": y, "caseid": i, "casenumber": c.get("CASENUMBER"), "summary": c.get("SUMMARY"), **K(c, "CRASHMONTH DAYOFWEEK CRASHTIME EVENTS VEHICLES CAIS CINJURED CINJSEV CTREAT ALCINV DRGINV MANCOLL CASEWGT"),
                "veh": json.dumps([K(r, "VEHNO MODELYR BODYCAT DAMPLANE DAMSEV TOWED SPEEDLIMIT LIGHTCOND WEATHER SURFCOND PREMOVE CRITCAT CRITEVENT CRASHCAT CRASHCONF CRASHTYPE ROLLTURN RELTOJUNCT TRAFFLOW RDLANES VTREAT VAIS") for r in G["GV"][i]]),
                "ev": json.dumps([K(r, "EVENTNO VEHNUM CLASS1 GAD1 OBJCONT CLASS2 GAD2") for r in G["EVENT"][i]]), "occ": json.dumps([K(r, "VEHNO SEATLOC AGE BELTUSE TREATMENT MORTALITY HOSPSTAY MAIS PARINJSEV ENTRAP PARAIRBAG") for r in G["OCC"][i]])}

def register_day(t):
    """The last Federal Register day in a source note such as [81 FR 83643, Nov. 22, 2016] -> YYYY-MM-DD."""
    D = ["%s-%02d-%02d" % (y, "jan feb mar apr may jun jul aug sep oct nov dec".split().index(m[:3].lower()) + 1, int(d)) for m, d, y in re.findall(r"\b((?:Jan|Feb|Mar|Apr|May|June?|July?|Aug|Sept?|Oct|Nov|Dec)[a-z]*)\.? (\d{1,2}), ((?:19|20)\d\d)", t or "")]
    return max(D) if D else None
CFR = {44: ("59", "61", "62"), 45: ("144", "146", "147", "148", "149", "153", "155", "156", "158"), 42: ("411", "422", "423"), 5: ("890", "894"), 20: ("10", "702", "703")}
@source("govinfo-insurance-regulations", "insurance", "Office of the Federal Register and US Government Publishing Office", GOV, "https://www.govinfo.gov/about/policies", "https://www.govinfo.gov/bulkdata/CFR", note="Federal crop policy, flood policy, health insurance, Medicare plan and federal workers' compensation parts of the Code of Federal Regulations. The crop policy parts are read from the annual edition of 1 January 2025, because the current code marks them as reserved; the other parts are current.")
def _(get):
    import xml.etree.ElementTree as ET
    for t, ps in CFR.items():
        for _e, d in ET.iterparse(get.file("https://www.govinfo.gov/bulkdata/ECFR/title-%d/ECFR-title%d.xml" % (t, t))):
            if d.tag != "DIV5": continue
            if d.get("TYPE") == "PART" and d.get("N") in ps:
                note = {}      # a section without its own source note takes the note of its subpart or part
                for u in [d, *d.iter("DIV6")]:
                    for k in u.iter(): note[k] = register_day(" ".join("".join(z.itertext()) for z in u.findall("SOURCE"))) or note.get(k)
                for s in d.iter():
                    if s.tag not in ("DIV8", "DIV9"): continue
                    H = " ".join("".join((s.find("HEAD") if s.find("HEAD") is not None else s).itertext()).split()); P = [" ".join("".join(p.itertext()).split()) for p in s.iter() if p.tag in ("P", "FP", "HD1", "HD2", "HD3", "FP-1", "FP-2")]
                    if P: yield {"title": t, "part": d.get("N"), "section": s.get("N"), "head": H[:300], "changed": register_day(" ".join("".join(z.itertext()) for z in s.iter("CITA"))) or note.get(s), "text": "\n".join(p for p in P if p)}
            d.clear()
    flat = lambda e: " ".join("".join(e.itertext()).split()) if e is not None else ""
    for p in ET.parse(get.file("https://www.govinfo.gov/bulkdata/CFR/2025/title-7/CFR-2025-title7-vol6.xml")).getroot().iter("PART"):
        n = flat(p.find("EAR")).replace("Pt. ", "")
        if n not in ("400", "402", "407", "457"): continue
        part = register_day(" ".join(flat(z) for z in p.findall("SOURCE")))
        for s in p.iter("SECTION"):
            P = [flat(x) for x in s.iter() if x.tag in ("P", "FP", "HD")]
            if P: yield {"title": 7, "part": n, "section": flat(s.find("SECTNO")), "head": (flat(s.find("SECTNO")) + " " + flat(s.find("SUBJECT")))[:300], "changed": register_day(" ".join(flat(z) for z in s.iter("CITA"))) or part, "text": "\n".join(x for x in P if x)}

CT_HOME = "https://data.ct.gov/Business/Insurance-Company-Complaints-Resolutions-Status-an/t64r-mt64"
@source("ct-insurance-complaints", "insurance", "Connecticut Insurance Department", "Public domain", "https://data.ct.gov/api/views/t64r-mt64.json", CT_HOME)
def _(get): return "select * from " + CSV % get.file("https://data.ct.gov/resource/t64r-mt64.csv?$limit=200000", "ct.csv")

# ------------------------------------------------------------------ helpers
DAY = lambda c: "strftime(%s at time zone 'UTC', '%%Y-%%m-%%d')" % c      # FEMA stamps carry a time zone: read them in UTC, or dates move by a day
def day(s): y, m, d = str(s)[:10].split("-"); return "%s %d, %s" % (MON[int(m) - 1], int(d), y)
def cents(x): return "${:,.2f}".format(x)
def near(r, right, wrong, k=4):
    """Lettered amounts -> (options, label) or None. Wrong amounts are other readings of the same record, the likeliest misreading first."""
    w = []
    for x in wrong:
        if x > 0 and abs(x - right) > max(.02, .004 * abs(right)) and all(abs(x - y) > .004 * abs(x) for y in w): w.append(x)
    return (right, w[:k]) if len(w) >= 3 else None

def parts(t):
    """Sentences. Only a list number that follows a finished sentence is cut off; a year or an amount at the end of a sentence stays."""
    return [re.sub(r"(?<=[.;:])\s+\(?\d{1,2}[.)]$", "", s.strip()) for s in re.split(r"(?<=[a-z0-9)%][.;])\s+(?=[A-Z(])", re.sub(r"\s+", " ", t)) if s.strip()]

# ------------------------------------------------------------------ health claims
HARM_DONE = r"\brap(e|ed|ist)\b|sexual(ly)? (assault|abus|trauma|violen|exploit|offen|molest|harass)|molest|incest|traffick(ed|ing)|(child|physical|emotional|domestic|spousal|verbal)(ly)?[ -](and [a-z]+ )?(abus|violen)|abused (by|as a)|victim of|\bmurder|assaulted"       # texts on sexual offences or on abuse of a person are left out
IMRQ = "select distinct on (ReferenceID) * from {ca-dmhc-independent-medical-review} where length(Findings)>200 and not regexp_matches(lower(Findings), '" + HARM_DONE + "') order by ReferenceID"
GIVES = re.compile(r"(?i)medically (?:necessary|indicated|appropriate)|medical necessity|uph[oe]ld|overturn|den(?:ial|ied|y)|likely to be (?:more )?beneficial|sufficient support|support for the (?:service|request)|not (?:be )?(?:supported|warranted|indicated)|(?:is|are|was|were) (?:supported|warranted|indicated)|final result|credentials|therefore|reviewer (?:determined|found|concluded)|should (?:be|have been) (?:authorized|covered)")
PART = re.compile(r"(?i)\bportion\b|\bin part\b|\bpartial(?:ly)? (?:overturn|uph)|remainder|remaining (?:services|dates|days)")       # split decisions are filed as overturned: left out
NAMED = re.compile(r"\bM\.? ?D\b\.?|\bD\.O\.|\bDr\b|\bPh\.? ?D\b|,\s*(?:NP|PA|DC|DDS|DPM|RN|LCSW|MFT|LMFT|OD)\b|\b(?:by|with|from|at|of)\s+(?:the\s+)?(?:[A-Z][a-z]+\s+){1,}[A-Z][a-z]+|\b(?:provided|performed|rendered)\s+(?:by|at)\s+(?:the\s+)?[A-Z]")       # texts that name a doctor or a clinic
def request(t):
    """The sentence that says what was asked for, up to the reviewer's reasoning."""
    m = re.search(r"(?:The (?:patient|parent[^.]{0,60}|provider|enrollee)[^.]{0,80}(?:has )?requested|has requested)[^.]*(?:\.\d[^.]*)*\.", t); return re.sub(r"^has requested", "The patient has requested", clean(m.group(), 500)) if m else ""

@family("denied_claim_overturned", "health-claims", "noul", "later_record", "forecast",
        "Did the independent physician review overturn the health plan's denial of this treatment?", {"yes": "The denial was overturned: the plan had to cover the treatment.", "no": "The denial was upheld."},
        "The determination the California Department of Managed Health Care adopted after an independent physician reviewed the case. The reviewer's reasoning and conclusion are withheld. Split decisions are left out.",
        ["ca-dmhc-independent-medical-review"], balance=1.0, decision="Decide which denied claims to look at again before an appeal")
def _():
    for x in rows(IMRQ):
        q = request(re.sub(r"\s+", " ", x["Findings"]))
        if len(q) < 60 or "CPT" in q or GIVES.search(q) or NAMED.search(q) or PART.search(x["Findings"]): continue
        st = "Request: %s\nDiagnosis: %s, %s\nTreatment: %s, %s\nGround of the denial: %s\nPatient: %s, %s\nReview: %s, %s" % (q, x["DiagnosisCategory"], x["DiagnosisSubCategory"], x["TreatmentCategory"], x["TreatmentSubCategory"], x["Type"], x["AgeRange"], x["PatientGender"], x["IMRType"], x["ReportYear"])
        yield Cand(x["ReferenceID"], st, "yes" if x["Determination"].startswith("Overturned") else "no", None, x["ReferenceID"], IMR_HOME, {"determination": x["Determination"], "reference": x["ReferenceID"]}, date=x["ReportYear"])

TREAT = {"Pharmacy": "Pharmacy: a prescription drug", "Diag Imag & Screen": "A diagnostic test, scan or screening", "Mental Health": "Mental health or substance use treatment", "DME": "Medical equipment, device, brace or prosthesis for use at home", "Orthopedic Proc": "Bone, joint or spine surgery", "Reconstr/Plast Proc": "Reconstructive or plastic surgery", "Rehab/ Svc - Outpt": "Outpatient speech, physical or occupational therapy", "Gen Surg Proc": "General surgery, such as weight-loss, stomach or hernia surgery", "Emergency/Urg Care": "Emergency care, urgent care or ambulance"}
CROSS = {"Pharmacy": r"surg|device|equipment", "Diag Imag & Screen": r"surg", "Mental Health": r"autis|applied behavior|transcranial|\btms\b|speech", "DME": r"implant|surg|stimulat|defibrillat", "Orthopedic Proc": r"brace|stimulat", "Reconstr/Plast Proc": r"hernia|gastric|bariatric|dental|jaw", "Rehab/ Svc - Outpt": r"autis|behavior", "Gen Surg Proc": r"breast|skin|laser|hair|implant|panniculectomy|abdominoplasty|plast", "Emergency/Urg Care": r"psychiatr|residential"}
@family("denied_claim_treatment_type", "health-claims", "choice", "publisher_field", "classify",
        "Under which treatment category is this disputed claim filed?", TREAT, "The treatment category field of the California Department of Managed Health Care's review record. Categories that overlap (cancer care, pain management, autism) are left out, and so are requests that use the words of a second category.",
        ["ca-dmhc-independent-medical-review"], decision="Route an appealed claim to the right clinical reviewer")
def _():
    for x in rows(IMRQ):
        q = request(re.sub(r"\s+", " ", x["Findings"])); t = x["TreatmentCategory"]
        if t not in TREAT or len(q) < 60 or "CPT" in q or NAMED.search(q) or re.search(CROSS[t], q.lower()): continue
        yield Cand(x["ReferenceID"], "%s\nDiagnosis: %s, %s" % (q, x["DiagnosisCategory"], x["DiagnosisSubCategory"]), t, None, x["ReferenceID"], IMR_HOME, {"treatment_category": t, "sub_category": x["TreatmentSubCategory"]}, date=x["ReportYear"])

@family("appeal_reasoning_direction", "health-claims", "noul", "publisher_field", "read",
        "These are an independent physician's reasons in a dispute over a denied health claim, with the conclusion cut out. Did the physician side with the patient?", {"yes": "Yes: the denial was overturned.", "no": "No: the denial was upheld."},
        "The determination field of the review record. Code removed every sentence that states a conclusion. Split decisions are left out.",
        ["ca-dmhc-independent-medical-review"], balance=1.0, decision="Check that a decision letter's reasons support the recorded result")
def _():
    for x in rows(IMRQ):
        t = re.sub(r"\s+", " ", x["Findings"]); t = re.sub(r"^.{0,40}Case Summary:\s*", "", t); t = re.split(r"Final Result:|Credentials/Qualifications:", t)[0]
        if PART.search(x["Findings"]): continue
        s = [z for z in parts(t) if not GIVES.search(z)]; b = " ".join(s)
        if len(s) < 4 or not 400 <= len(b) <= 3200 or "CPT" in b or not re.search(r"(?i)\brequest", b[:400]) or NAMED.search(b): continue
        yield Cand(x["ReferenceID"], b, "yes" if x["Determination"].startswith("Overturned") else "no", None, x["ReferenceID"], IMR_HOME, {"determination": x["Determination"], "cut": len(parts(t)) - len(s)}, date=x["ReportYear"])

CERT_OUT = {**{y: "%d-11" % y for y in range(2014, 2018)}, **{y: str(y) for y in range(2018, 2021)}, 2021: "2022-01", 2022: "2022-12", 2023: "2023-12", 2024: "2024-11", 2025: "2026-01", 2026: "2026-11"}       # when each yearly file came out, from its address and the catalogue
@family("medicare_claim_improper", "health-claims", "noul", "later_record", "forecast",
        "Medicare drew this paid claim for a review of the medical records. Did the reviewers find an improper payment on it?", {"yes": "Yes, at least one line should not have been paid as billed.", "no": "No, every line was paid properly."},
        "The review decision in the Comprehensive Error Rate Testing file, reached after the claim was paid. Claims with a finding that was overturned on appeal are left out.",
        ["cms-cert-claim-reviews", "cms-hcpcs-level-ii"], balance=1.0, decision="Choose which claims to pull for a medical record review")
def _():
    q = """select e.claim, min(e.year) y, min(e.part) part, min(e.provider) provider, min(e.bill) bill, max((e.error not in ('-','Overturned'))::int) bad, max((e.error='Overturned')::int) undone, count(*) n, count(h.code) known,
           string_agg(distinct e.error, ', ' order by e.error) found, list(distinct {'c': e.hcpcs, 'd': h.long} order by {'c': e.hcpcs, 'd': h.long}) items, count(distinct e.hcpcs) k
           from {cms-cert-claim-reviews} e left join {cms-hcpcs-level-ii} h on h.code=e.hcpcs group by 1 order by 1"""
    for x in rows(q):
        if x["undone"] or x["known"] < x["n"] or x["k"] > 15: continue
        st = "Medicare fee-for-service claim, %s\nClaim type: %s\nProvider: %s%s\nBilled items (%d lines):\n%s" % (x["y"], re.sub(r"^\d+\. ", "", x["part"]), x["provider"], "\nType of bill: %s" % x["bill"] if x["bill"] else "", x["n"], "\n".join("- %s: %s" % (i["c"], clean(i["d"], 220)) for i in x["items"]))
        yield Cand("cert:%s" % x["claim"], st, "yes" if x["bad"] else "no", None, x["claim"], CERT_HOME, {"claim": x["claim"], "review_result": x["found"]}, date=CERT_OUT[x["y"]])

@family("billing_code_description", "health-claims", "choice", "publisher_field", "match",
        "Which full description belongs to the billing code with this short description?", {}, "The short and the full description that the Centers for Medicare & Medicaid Services give the same code. The wrong options are the closest full descriptions of neighbouring codes.",
        ["cms-hcpcs-level-ii"], decision="Match a billed item to the right procedure code")
def _():
    C = [x for x in rows("select code,long,short,substr(raw,150,8) added from {cms-hcpcs-level-ii} where length(long)>20 and length(short)>5 order by code")]; W = {x["code"]: set(re.findall(r"[a-z0-9.]+", x["long"].lower())) - {"the", "of", "or", "and", "for", "a", "with", "per", "each", "to", "in", "not"} for x in C}
    S = Counter(x["short"].lower() for x in C); by = defaultdict(list); [by[x["code"][0]].append(x) for x in C]
    for x in C:
        if S[x["short"].lower()] > 1 or clean(x["short"]).lower().rstrip(".") == clean(x["long"]).lower().rstrip("."): continue
        a = W[x["code"]]; r = rng("hcpcs", x["code"])
        o = sorted((y for y in by[x["code"][0]] if y["code"] != x["code"] and y["long"].lower() != x["long"].lower()), key=lambda y: (-len(a & W[y["code"]]) / (len(a | W[y["code"]]) or 1), y["code"]))[:9]
        if len(o) < 5: continue
        opt, l = lettered(r, clean(x["long"], 400), [clean(y["long"], 400) for y in r.sample(o, 4)])
        yield Cand("hcpcs:" + x["code"][:3], "Short description: %s" % clean(x["short"]), l, opt, x["code"], HC_HOME, {"code": x["code"], "long": x["long"]}, date="%s-%s-%s" % (x["added"][:4], x["added"][4:6], x["added"][6:]) if re.fullmatch(r"(?:19|20)\d{6}", x["added"] or "") else "")

# ------------------------------------------------------------------ health plans
filed = lambda y: "%d-11" % (int(y) - 1)        # plans of a year are public by November 1 of the year before, when open enrolment starts
usd = lambda s: float(re.sub(r"[^\d.]", "", s)) if s and re.match(r"\s*\$[\d,.]+", s) else None
PLANQ = """select distinct on (BusinessYear, StandardComponentId) * from {cms-marketplace-plans} where right(PlanId,2) in ('00','01') and MetalLevel is not null order by BusinessYear, StandardComponentId, PlanId desc"""
def capped(most):
    """About `most` items of one insurer at the most, chosen by hash: one insurer files a tenth of all marketplace plans."""
    def deco(fn):
        def g():
            L = list(fn()); n = Counter(c.group for c in L); return (c for c in L if h("capped", c.state) % n[c.group] < most)
        return g
    return deco
def cost(b, side):
    """How a plan record prints a member's share -> one phrase, or None."""
    co, ci = (b["CopayInnTier1"], b["CoinsInnTier1"]) if side == "in" else (b["CopayOutofNet"], b["CoinsOutofNet"]); v = list(dict.fromkeys(z for z in (co, ci) if z and z != "Not Applicable"))
    if side == "out" and v == ["100.00%"]: return "the member pays the full cost"
    v = [re.sub(r"\.00(?=\D|$)", "", z) for z in v]; v = [z + " copay" if re.fullmatch(r"\$[\d,.]+", z) else z + " coinsurance" if re.fullmatch(r"[\d.]+%", z) else z[0].lower() + z[1:] if z[0] not in "$" else z for z in v]
    return re.sub(r"\$(\d)(\d{3})\b", r"$\1,\2", " and ".join(v).replace("Copay", "copay").replace("Coinsurance", "coinsurance").replace("Charge", "charge").replace("per Stay", "per stay").replace("per Day", "per day")) or None

def means(s):
    """Two phrases that cost the member the same give one text: no charge, 0% coinsurance and a $0 copay; "$20 copay and no charge" is a $20 copay."""
    s = re.sub(r"(?<![\d.,])0% coinsurance|\$0 copay", "no charge", s or ""); return re.sub(r"^no charge(?: after deductible)? and | and no charge(?: after deductible)?$", "", s)
@family("member_cost_share", "health-plans", "choice", "arithmetic", "compute",
        "How much does the member pay of this new bill? The member first pays what is left of the deductible. Of the rest of the bill the member pays the coinsurance percentage. The member's payments in one year never go above the out-of-pocket maximum.", {},
        "Computed by code from the plan's published deductible, coinsurance and out-of-pocket maximum, under the rule in the question. The plans are real; the bill and the payments so far are made up by code.",
        ["cms-marketplace-plans"], numeric=True, decision="Tell a member, or a claims system, what the member owes")
@capped(1200)
def _():
    for x in rows(PLANQ):
        d, mo, c = usd(x["TEHBDedInnTier1Individual"]), usd(x["TEHBInnTier1IndividualMOOP"]), x["TEHBDedInnTier1Coinsurance"]
        if not d or not mo or not c or mo <= d: continue
        c = float(c.strip("%")) / 100; r = rng("share", x["BusinessYear"], x["StandardComponentId"])
        if not 0 < c < .9: continue
        k = r.choice(["none", "some", "some", "met"]); pd = 0 if k == "none" else r.randrange(50, int(d), 10) if k == "some" and d > 100 else d; pm = pd if k != "met" else min(mo, pd + r.randrange(0, max(20, int((mo - d) * .9)), 10)); bill = r.choice([r.randrange(120, 2000, 5), r.randrange(1500, 12000, 25), r.randrange(8000, 60000, 100)])
        left = d - pd; f = lambda left, room, b=bill: round(min(min(b, left) + max(0, b - left) * c, room), 2); right = f(left, mo - pm)
        wrong = [f(d, mo), f(left, 1e12), f(0, mo - pm), round(bill * c, 2), round(bill - right, 2), f(d, mo - pm), f(left, mo), round(max(0, bill - left) * c, 2), round(min(bill, left), 2), right * 1.1 + 7, right * .8 + 3, right * 1.25 + 11]
        if right <= 0 or not (z := near(r, right, wrong)): continue
        opt, l = lettered(r, cents(right), [cents(w) for w in z[1]])
        st = "Plan: %s %s, %s level, in-network care for one person\nDeductible: %s\nCoinsurance after the deductible: %s of the allowed amount\nOut-of-pocket maximum: %s\nPaid by the member so far this year: %s, of which %s counted toward the deductible\nNew bill, allowed amount: %s" % (x["BusinessYear"], x["PlanType"], x["MetalLevel"].lower(), money(d), "%g%%" % (c * 100), money(mo), money(pm), money(pd), money(bill))
        yield Cand("issuer:" + x["IssuerId"], st, l, opt, x["StandardComponentId"], PUF_HOME, {"plan": x["PlanId"], "year": x["BusinessYear"], "deductible_left": left, "room_to_maximum": mo - pm, "answer": right}, date=filed(x["BusinessYear"]))

SAY = [lambda b, c: "In network, %s costs the member %s." % (b, c), lambda b, c: "The member's in-network cost for %s is %s." % (b, c)]
@family("plan_benefit_statement", "health-plans", "noul", "injected_error", "verify",
        "Does the statement agree with the plan's schedule of benefits?", {"yes": "Yes, it agrees in every detail.", "no": "No, one detail differs."},
        "The statement was built by code from the published plan record. For half of the items code then replaced the cost of one service by that of another service in the same plan.",
        ["cms-marketplace-benefits"], numeric=True, balance=1.0, decision="Check what a member is told about cover before it is sent")
@capped(1200)
def _():
    P = defaultdict(list)
    for b in rows("select * from {cms-marketplace-benefits} where right(PlanId,2) in ('00','01') and IsCovered='Covered' order by BusinessYear, PlanId, BenefitName"): P[b["BusinessYear"], b["PlanId"][:14]].append(b)
    word = lambda s: re.sub(r"(\d)%", r"\1 percent", s).replace("after deductible", "once the deductible is met")
    for (y, p), bs in P.items():
        r = rng("benefit", y, p); bs = list({b["BenefitName"]: b for b in bs if cost(b, "in")}.values())
        if len(bs) < 12: continue
        bs = r.sample(bs, 11); st = "Plan year %s. Member's share of the cost:\n" % y + "\n".join("- %s: in network %s; out of network %s" % (b["BenefitName"], cost(b, "in"), cost(b, "out") or "not given") for b in bs)
        for i in range(2):
            a, b = r.sample(bs, 2); ca, cb = cost(a, "in"), cost(b, "in"); ev = {"changed": "nothing"}; lab = "yes"
            if r.random() < .5:
                o = sorted(c for c in {cost(z, "in") for z in bs} if means(c) != means(ca))
                if not o: continue
                n = r.choice(o); ev = {"service": a["BenefitName"], "record": ca, "statement": n}; ca = n; lab = "no"
            T = [r.choice(SAY)(a["BenefitName"].split(" (")[0].lower(), word(ca)), r.choice(SAY)(b["BenefitName"].split(" (")[0].lower(), word(cb))]; r.shuffle(T)
            yield Cand("issuer:" + p[:5], st + "\n\nStatement: " + " ".join(T), lab, None, p, PUF_HOME, ev, date=filed(y))

SILENT = "The summary does not say"
@family("plan_cost_lookup", "health-plans", "choice", "injected_error", "read",
        "A member asks what a service costs. Going only by this summary, what is the right answer?", {},
        "The member's share of the cost in the published plan record. In about four of ten items code removed the asked cost from the summary: the whole line, or only its in-network or out-of-network half. The right answer is then that the summary does not say. What was removed is kept as evidence. The wrong options are other costs that stand in the same summary.",
        ["cms-marketplace-benefits"], decision="Answer a member's question from the plan summary, or say that the summary is silent")
@capped(1200)
def _():
    P = defaultdict(list); NET = {"in": "in network", "out": "out of network"}
    for b in rows("select * from {cms-marketplace-benefits} where right(PlanId,2) in ('00','01') and IsCovered='Covered' order by BusinessYear, PlanId, BenefitName"): P[b["BusinessYear"], b["PlanId"][:14]].append(b)
    for (y, p), L in P.items():
        L = [(b["BenefitName"], {k: cost(b, k) for k in NET if cost(b, k)}) for b in {b["BenefitName"]: b for b in L}.values()]; L = [b for b in L if "in" in b[1]]
        if len(L) < 13: continue
        for i in range(2):
            r = rng("lookup", y, p, i); gone = r.choice(["line", "half"]) if r.random() < .42 else None; bs = r.sample(L, 11 if gone == "line" else 10); n, c = r.choice(bs); k = r.choice(["in", "in", "out"])       # ten lines are shown in every case
            if k not in c or (gone == "half" and len(c) < 2): continue
            o = next((v for j, v in c.items() if j != k and means(v) != means(c[k])), None)
            say = lambda n, c: "- %s: %s" % (n, "; ".join("%s %s" % (NET[j], v) for j, v in c.items())); left = [(m, {j: v for j, v in d.items() if j != k} if m == n and gone == "half" else d) for m, d in bs if not (m == n and gone == "line")]
            W = sorted({v for m, d in left if m != n for v in d.values() if means(v) != means(c[k])} - {o}); W = r.sample(W, min(4, len(W)))
            if o and gone != "line": W = [o] + W          # the cost on the other side of the network is the likeliest slip
            if len(W) < 4: continue
            opt, l = lettered(r, SILENT, W[:4]) if gone else lettered(r, c[k], W[:3] + [SILENT])
            yield Cand("issuer:" + p[:5], "Plan year %s. Member's share of the cost:\n%s\n\nQuestion: what does the member pay %s for this service: %s?" % (y, "\n".join(say(*b) for b in left), NET[k], n), l, opt, p, PUF_HOME, {"service": n, "network": NET[k], "cost": c[k], "removed": {"line": say(n, c), "half": "%s %s" % (NET[k], c[k])}.get(gone)}, date=filed(y))

# ------------------------------------------------------------------ workers' compensation
INJ = {"sprain": ("Sprain, strain or ruptured disc", ["SPRAIN,STRAIN RUPT DISC"]), "cut": ("Cut, laceration or puncture", ["CUT,LACER,PUNCT-OPN WOUND"]), "fracture": ("Fracture or chipped bone", ["FRACTURE,CHIP"]), "bruise": ("Bruise with the skin intact", ["CONTUSN,BRUISE,INTAC SKIN"]), "burn": ("Burn by heat, chemicals or electricity", ["BURN,CHEMICL-FUME,COMPOUN", "BURN OR SCALD (HEAT)", "ELECT.ARC BURN-NOT CONTAC", "ELECTRIC BURN-CNTACT BURN"]),
       "eye_dust": ("Dust or a particle in the eye", ["DUST IN EYES"]), "hernia": ("Hernia or rupture", ["HERNIA;RUPTURE"]), "amputation": ("Amputation or loss of an eye", ["AMPUTATION OR ENUCLEATION"]), "inflammation": ("Inflamed joint, tendon or muscle", ["JOINT,TENDON,MUSCL INFLAM"]), "dislocation": ("Dislocation", ["DISLOCATION"]), "concussion": ("Concussion", ["CONCUSSION-BRAIN,CEREBRAL"])}
HURT = re.compile(r"(?i)lacerat|\bcuts?\b|cutting (?:his|her|their|the) |gash|punctur|stitch|sutur|sprain|strain|twist\w* (?:his|her|their|the|an?|ee'?s?|left|right) |fractur|broken? |breaking|chipped|bruis|contus|swell|swollen|burn|scald|hernia|ruptur|bulg|\bdis[ck]s?\b|amputat|sever(?:ed|ing)|tend[oi]n|bursit|carpal|inflam|disloc|concuss|foreign|debris|particle|dust|in (?:his|her|their|the|ee'?s?) (?:left |right |l |r )?eye|pain|sore|discomfort|torn|\btear\b")       # reports that never say what was hurt are left out
EYES = re.compile(r"(?i)\beyes?\b"); BURNT = re.compile(r"(?i)burn|chemical|acid|caustic|\bhot\b|mist|fume|steam|splash|spray|\boil\b|fluid|cement|\blime\b|flash|\barc\b|weld|ash")       # an eye hurt by hot or chemical matter is filed as a burn or as dust: left out
GRIT = re.compile(r"(?i)dust|debris|particle|foreign|\bsand\b|\bdirt|\bgrit\b|\bash\b|speck|something|flake|chip|sliver|shaving|material")
REACH = r"\d\d\d\)?[-. /)]*\d\d\d[-. ]\d\d\d\d|\d\d\d-\d\d\d\d|@|e-?mail|\bssn\b|\bss ?#|\bsoc[a-z]*\.? sec|\bdob\b|birth ?date|date of birth|\bmr\b"       # telephone numbers, addresses for e-mail, social security numbers and dates of birth (no {n} here: rows() reads it as a table name)
MSHAQ = "select * from {msha-mine-injury-reports} where not regexp_matches(NARRATIVE, '\\b(Mr|Mrs|Ms|Miss)\\b\\.?') and not regexp_matches(lower(NARRATIVE), '" + REACH + "|" + HARM_DONE + "') order by DOCUMENT_NO"
CALENDAR = set("january february march april may june july august september october november december jan feb mar apr jun jul aug sep sept oct nov dec monday tuesday wednesday thursday friday saturday sunday mon tue tues wed thu thur thurs fri sat sun north south east west northern southern eastern western".split())
WORDS_OF = re.compile(r"[A-Za-z]+(?:['’][A-Za-z]+)?"); plain = lambda w: re.sub(r"['’].*", "", w.lower())
CUED = re.compile(r"(?i)\b(per|by|from|with|contacted|called|named|told|notified|dr|doctor|employees?|ees?|miner|operator|foreman|supervisor|inspector|co-?worker|manager|driver|electrician|mechanic|spoke to|call to|laborer|contractor)[.,:]* +$")
shouted = lambda t: sum(c.isupper() for c in t) > .6 * sum(c.isalpha() for c in t)
inside = lambda t, m: m[0][0].isupper() and m[0][1:].islower() and re.search(r"[a-z,;)] $", t[max(0, m.start() - 2):m.start()])       # a capital inside a sentence
@lru_cache(None)
def mine_words():
    """How the mine reports together write each word -> (times in lower case, words that are likely names: on the Census Bureau's lists and hardly ever in lower case)."""
    low = Counter(); cap = Counter()
    for x in rows("select NARRATIVE t from {msha-mine-injury-reports} where NARRATIVE is not null"):
        if shouted(x["t"]): continue
        for m in WORDS_OF.finditer(x["t"]):
            if m[0][0].islower(): low[plain(m[0])] += 1
            elif inside(x["t"], m): cap[plain(m[0])] += 1
    return low, {w for w in lists()[0] | lists()[1] if len(w) > 2 and w not in CALENDAR and (low[w] <= 2 or cap[w] > .25 * (cap[w] + low[w]))}
def may_name(t):
    """Whether a mine report may name a person. Strict on purpose: brands and towns go too, and so does every report in capitals, where a name looks like any other word."""
    if shouted(t) or named(t): return True
    low, names = mine_words(); first, last, _ = lists()
    for m in WORDS_OF.finditer(t):
        w = plain(m[0])
        if len(w) < 3 or w in CALENDAR: continue
        if w in names or (m[0][0].isupper() and w not in last and w not in first and low[w] <= 2 and (m[0][1].islower() or len(w) > 4)): return True       # a likely name, or a capitalised word that the reports never write in lower case
        if inside(t, m) and (w in first or (w in last and CUED.search(t[max(0, m.start() - 25):m.start()]))): return True       # Bill, Rusty; "per Hill", "employee Young"
    return False
@family("work_injury_nature", "workers-comp", "choice", "publisher_field", "classify",
        "Under which nature of injury is this work accident recorded?", {k: v[0] for k, v in INJ.items()}, "The nature of injury field of the accident report that the mine operator files with the US Mine Safety and Health Administration. Reports that name no injury are left out, and so are eye injuries by hot or chemical matter, which are filed under two headings. Reports that may name a person are left out.",
        ["msha-mine-injury-reports"], decision="Code a first report of injury")
def _():
    back = {c: k for k, v in INJ.items() for c in v[1]}
    for x in rows(MSHAQ):
        if x["NATURE_INJURY"] in back and HURT.search(x["NARRATIVE"]) and not (EYES.search(x["NARRATIVE"]) and BURNT.search(x["NARRATIVE"])) and not may_name(x["NARRATIVE"]): yield Cand("msha:%s" % x["DOCUMENT_NO"], clean(x["NARRATIVE"], 1200), back[x["NATURE_INJURY"]], None, x["DOCUMENT_NO"], "https://arlweb.msha.gov/OpenGovernmentData/OGIMSHA.asp", {"nature_injury": x["NATURE_INJURY"], "body_part": x["INJ_BODY_PART"]}, date=x["hurt_on"] or x["CAL_YR"])

HOW = {"fall_object": ("Struck by a falling, rolling or sliding object", "Struck by falling object|Struck by rolling or sliding object"), "fly_object": ("Struck by a flying object or particle", "Struck by flying object"), "moving_object": ("Struck by a powered moving object, such as a vehicle or a machine part", "Struck by powered moving object"),
       "against": ("Struck against an object: the person moved into it", "Struck against stationary object|Struck against a moving object"), "caught_between": ("Caught between a moving and a stationary object", "Caught in, under or between a moving and a stationary object"), "caught_machine": ("Caught in running or meshing objects", "Caught in, under or between running or meshing objects"),
       "lifting": ("Over-exertion in lifting", "Over-exertion in lifting objects"), "pulling": ("Over-exertion in pulling, pushing, throwing or using a tool", "Over-exertion in pulling or pushing objects|Over-exertion in wielding or throwing objects"),
       "fall_level": ("Fall to the walkway or floor, or onto an object", "Fall to the walkway or working surface|Fall onto or against objects"), "fall_machine": ("Fall from a machine or vehicle", "Fall from machine"), "fall_ladder": ("Fall from a ladder", "Fall from ladders"), "fall_stairs": ("Fall down stairs", "Fall down stairs"), "fall_platform": ("Fall from a scaffold, walkway or platform", "Fall from scaffolds, walkways, platforms"),
       "heat": ("Contact with heat or a hot object", "Contact with hot objects or substances|Contact with heat"), "current": ("Contact with electrical current", "Contact with electrical current"), "flash": ("Flash burn from welding or an electric arc", "Flash burns (welding)|Flash burns (electric)"), "substance": ("Harmful substance breathed in, on the skin or in the eyes", "Inhalation of radiations, caustics, toxic and noxious substances|Absorption of radiations, caustics, toxic and noxious substances")}
CLASH = {"fall_machine": r"ladder|stairs|steps\b", "fall_level": r"ladder|stairs|steps\b", "against": r"slip|trip|\bf[ea]ll|step(?:ped|ping) on|twist", "lifting": r"shovel|\bpull|\bpush", "pulling": r"\blift|\bcarr[yi]|slip", "fall_object": r"\bfl[eyi]", "fly_object": r"\bf[ea]ll", "moving_object": r"\bf[ea]ll|pinch|caught", "caught_between": r"\bf[ea]ll", "heat": r"flash|\barc"}
@family("work_injury_cause", "workers-comp", "choice", "publisher_field", "classify",
        "Under which cause is this work accident recorded?", {k: v[0] for k, v in HOW.items()}, "The accident type field of the accident report that the mine operator files with the US Mine Safety and Health Administration. The 'not elsewhere classified' codes are left out, and codes that differ only in detail are joined. Reports that use the words of a second cause are left out. Reports that name no injury are left out, and so is dust or debris in an eye, which is filed under three codes. Reports that may name a person are left out.",
        ["msha-mine-injury-reports"], decision="Code the cause on a first report of injury")
def _():
    back = {c: k for k, v in HOW.items() for c in v[1].split("|")}
    for x in rows(MSHAQ):
        if x["ACCIDENT_TYPE"] in back and HURT.search(x["NARRATIVE"]) and not (EYES.search(x["NARRATIVE"]) and GRIT.search(x["NARRATIVE"])) and not re.search(CLASH.get(back[x["ACCIDENT_TYPE"]], r"$^"), x["NARRATIVE"].lower()) and not may_name(x["NARRATIVE"]): yield Cand("msha:%s" % x["DOCUMENT_NO"], clean(x["NARRATIVE"], 1200), back[x["ACCIDENT_TYPE"]], None, x["DOCUMENT_NO"], "https://arlweb.msha.gov/OpenGovernmentData/OGIMSHA.asp", {"accident_type": x["ACCIDENT_TYPE"], "injury_source": x["INJURY_SOURCE"]}, date=x["hurt_on"] or x["CAL_YR"])

NYP = "https://data.ny.gov/Government-Finance/Assembled-Workers-Compensation-Claims-Beginning-20/jshw-gkgu"
NYMAX = [("2014-07-01", 808.65), ("2015-07-01", 844.29), ("2016-07-01", 864.32), ("2017-07-01", 870.61), ("2018-07-01", 904.74), ("2019-07-01", 934.11), ("2020-07-01", 966.78), ("2021-07-01", 1063.05), ("2022-07-01", 1125.46), ("2023-07-01", 1145.43), ("2024-07-01", 1171.46), ("2025-07-01", 1222.42), ("2026-07-01", 1281.50)]     # https://www.wcb.ny.gov/content/main/Workers/ScheduleMaxWeeklyBenefit.jsp
@family("comp_weekly_benefit", "workers-comp", "choice", "arithmetic", "compute",
        "What is the weekly cash benefit? It is two thirds of the average weekly wage, times the percentage of disability, but never more than the maximum for the date of the accident.", {},
        "Computed by code under the rule in the question. Wage and accident date are from a real claim, the maximums from the schedule of the New York State Workers' Compensation Board; the percentage of disability is set by code.",
        ["ny-wcb-assembled-claims"], numeric=True, decision="Set or check the weekly payment on a lost-time claim")
def _():
    for x in rows("select claim_identifier, accident_date, assembly_date, average_weekly_wage w from {ny-wcb-assembled-claims} where try_cast(average_weekly_wage as double) between 420 and 4500 order by claim_identifier"):
        r = rng("nybenefit", x["claim_identifier"]); w = float(x["w"]); p = r.choice([100, 100, 75, 66, 50, 50, 25]); a = x["accident_date"][:10]; i = max(j for j, z in enumerate(NYMAX) if z[0] <= a); f = lambda m, q=p: round(min(w * 2 / 3 * q / 100, m), 2); right = f(NYMAX[i][1])
        if right < 160: continue        # below this the Board's minimum benefit would matter
        z = near(r, right, r.sample([f(1e9), NYMAX[i][1], round(w * p / 100, 2), f(NYMAX[i][1], 100), round(NYMAX[i][1] * p / 100, 2)], 5) + [f(NYMAX[i - 1][1]) if i else 0, f(NYMAX[i + 1][1]) if i + 1 < len(NYMAX) else 0, round(w * .7 * p / 100, 2), round(right * .9, 2), round(right * 1.12, 2)])
        if not z: continue
        opt, l = lettered(r, cents(right), [cents(v) for v in z[1]]); lo = max(0, min(i - r.randrange(0, 4), len(NYMAX) - 4)); T = NYMAX[lo:lo + 4]
        st = "Date of accident: %s\nAverage weekly wage: %s\nDisability: %d%%\nMaximum weekly benefit by date of accident:\n%s" % (day(a), cents(w), p, "\n".join("- from %s to June 30, %d: %s" % (day(m[0]), int(m[0][:4]) + 1, cents(m[1])) for m in T))
        yield Cand("nywcb:" + x["claim_identifier"], st, l, opt, x["claim_identifier"], NYP, {"answer": right, "maximum": NYMAX[i][1], "uncapped": f(1e9), "schedule": "https://www.wcb.ny.gov/content/main/Workers/ScheduleMaxWeeklyBenefit.jsp"}, date=str(x["assembly_date"] or x["accident_date"])[:10])

# ------------------------------------------------------------------ flood claims
DEDUCT = {"0": 500, "1": 1000, "2": 2000, "3": 3000, "4": 4000, "5": 5000, "9": 750, "A": 10000, "B": 15000, "C": 20000, "D": 25000, "E": 50000, "F": 1250, "G": 1500, "H": 200}
OCC = {1: "single-family home", 11: "single-family home", 2: "building with 2 to 4 homes", 12: "building with 2 to 4 homes", 3: "building with 5 or more homes", 13: "building with 5 or more homes", 4: "non-residential building", 6: "non-residential building", 18: "non-residential building", 14: "mobile home", 15: "condominium building", 16: "condominium unit"}
CAUSE = {"1": "tidal water overflow", "2": "overflow of a stream, river or lake", "3": "alluvial fan overflow", "4": "accumulation of rainfall or snowmelt"}; BASE = {None: "none", 0: "none", 1: "finished basement or enclosure", 2: "unfinished basement or enclosure", 3: "crawlspace", 4: "subgrade crawlspace"}
WHY = {"01": "loss below the deductible", "02": "seepage", "03": "backed-up drains", "04": "shrubs not insured", "05": "sea wall", "06": "not a flood", "07": "loss already in progress", "08": "claim not pursued", "09": "debris removal only", "10": "fire", "11": "fence damage", "12": "hydrostatic pressure", "13": "clogged drainage", "14": "boat piers", "15": "damage before the policy", "16": "wind damage", "17": "erosion or earth movement", "18": "landslide", "19": "mudflow", "20": "no demonstrable damage"}
FEMAQ = lambda where: "select *, " + ", ".join("%s as %s" % (DAY(a), b) for a, b in (("dateOfLoss", "loss"), ("openDate", "opened"), ("originalConstructionDate", "built"), ("originalNBDate", "began"))) + " from {openfema-nfip-claims} %s order by id" % where
ded = lambda c: "%s deductible" % money(DEDUCT[c]) if c in DEDUCT else "deductible not given"

@family("flood_claim_paid", "property-claims", "noul", "later_record", "forecast",
        "Did this flood insurance claim end with a payment?", {"yes": "Yes, something was paid for the building or the contents.", "no": "No, it was closed without payment."},
        "The net payments and the reason for non-payment in the National Flood Insurance Program's claim file. Damage amounts are withheld. FEMA notes that some water depths were entered in feet. Claims closed as duplicates or entered by mistake are left out.",
        ["openfema-nfip-claims"], numeric=True, balance=1.0, decision="Sort new flood claims for a field inspection or a quick close")
def _():
    for x in rows(FEMAQ("where causeOfDamage in ('1','2','3','4') and coalesce(nonPaymentReasonBuilding,'') not in ('97','98','99') and coalesce(nonPaymentReasonContents,'') not in ('97','98','99') and occupancyType is not null")):
        paid = (x["netBuildingPaymentAmount"] or 0) + (x["netContentsPaymentAmount"] or 0); why = [WHY[k] for k in (x["nonPaymentReasonBuilding"], x["nonPaymentReasonContents"]) if k in WHY]
        if (not paid and not why) or x["occupancyType"] not in OCC: continue
        st = "Date of loss: %s\nClaim opened: %s\nState: %s\nEvent: %s\nCause recorded: %s\nFlood zone: %s\nBuilding: %s, %s floors, basement: %s, %s\nBuilt: %s\nMain home of the policyholder: %s\nBuilding cover: %s, %s\nContents cover: %s, %s\nWater depth recorded: %s" % (day(x["loss"]), day(x["opened"]), x["state"], x["floodEvent"] or "no named event", CAUSE[x["causeOfDamage"]], x["ratedFloodZone"] or "not given", OCC[x["occupancyType"]], x["numberOfFloorsInTheInsuredBuilding"] or "unknown", BASE.get(x["basementEnclosureCrawlspaceType"], "none"), "elevated" if x["elevatedBuildingIndicator"] else "not elevated", x["built"][:4] if x["built"] else "not given", "yes" if x["primaryResidenceIndicator"] else "no", money(x["totalBuildingInsuranceCoverage"] or 0), ded(x["buildingDeductibleCode"]), money(x["totalContentsInsuranceCoverage"] or 0), ded(x["contentsDeductibleCode"]), "unknown" if x["waterDepth"] is None else "%g inches (some entries are in feet)" % x["waterDepth"] if x["waterDepth"] else "0, or not measured")
        yield Cand("nfip:%s" % x["id"], st, "yes" if paid > 0 else "no", None, x["id"], NC_HOME, {"claim": x["id"], "net_payment": paid, "non_payment_reason": why}, date=x["opened"])

@family("flood_building_payment", "property-claims", "choice", "arithmetic", "compute",
        "How much does the building cover pay? The claim is settled at actual cash value: the building's damage at actual cash value minus the building deductible, but never more than the building cover, and nothing if the damage is below the deductible.", {},
        "Computed by code under the rule in the question. Only claims are kept where the net building payment that FEMA published is the same amount to within two dollars.",
        ["openfema-nfip-claims"], numeric=True, decision="Work out or check the payment on an adjusted claim")
def _():
    for x in rows(FEMAQ("where replacementCostBasis='A' and buildingDamageAmount>0 and netBuildingPaymentAmount is not null and totalBuildingInsuranceCoverage>0 and (nonPaymentReasonBuilding is null or nonPaymentReasonBuilding='01') and (netBuildingPaymentAmount>0 or nonPaymentReasonBuilding='01')")):
        if x["buildingDeductibleCode"] not in DEDUCT: continue
        d, g, c = DEDUCT[x["buildingDeductibleCode"]], x["buildingDamageAmount"], x["totalBuildingInsuranceCoverage"]; f = lambda g, d, c: max(0, min(g - d, c)); right = f(g, d, c)
        if abs(right - x["netBuildingPaymentAmount"]) > 2: continue
        r = rng("nfippay", x["id"]); cd = DEDUCT.get(x["contentsDeductibleCode"]) or 0; tc = x["totalContentsInsuranceCoverage"] or 0; cg = x["contentsDamageAmount"] or 0; rc = x["buildingReplacementCost"] or 0
        if right and right < c * .97 and r.random() < .55: continue      # more of the claims where the limit or the deductible decides
        W = [g, c, f(g, 0, c), g - d, g - 2 * d, c - d, f(g, 1000 if d != 1000 else 1250, c), g + d, f(g + cg, d, c), f(g, d, c + tc), cd and f(g, cd, c), right * .8 + 90, right * 1.2 + 130, right * 1.4 + 250]; w = []
        for v in W:
            if v > 0 and abs(v - right) > max(5, .004 * right) and all(abs(v - u) > 5 for u in w): w.append(v)
        opt, l = lettered(r, money(right), ([money(v) for v in w[:3]] + ["$0"]) if right else [money(v) for v in w[:4]])
        st = "Flood claim, loss of %s, %s\nBuilding damage at actual cash value: %s\nFull replacement cost of the building: %s\nBuilding cover: %s, deductible %s\nContents damage: %s\nContents cover: %s%s" % (day(x["loss"]), x["state"], money(g), money(rc) if rc else "not given", money(c), money(d), money(cg) if cg else "none recorded", money(tc) if tc else "none", ", deductible %s" % money(cd) if tc and cd else "")
        yield Cand("nfip:%s" % x["id"], st, l, opt, x["id"], NC_HOME, {"claim": x["id"], "rule": right, "net_building_payment": x["netBuildingPaymentAmount"]}, date=x["opened"])

@family("flood_claim_dates_conflict", "property-claims", "choice", "arithmetic", "compute",
        "Do the dates in this flood claim record contradict each other? A building cannot be flooded before it is built. A policy cannot answer for a loss before the policy first began. A claim cannot be opened before the loss.", {"none": "No, the dates fit together.", "built": "Yes: the loss is before the building was built.", "policy": "Yes: the loss is before the policy first began.", "opened": "Yes: the claim was opened before the loss."},
        "Dates exactly as published in the National Flood Insurance Program's claim file. The contradictions are in the published record, not made by us; code found them by comparing the dates. Why a record is wrong is not known.",
        ["openfema-nfip-claims"], numeric=True, balance=3.0, cap=3000, real=True, natural={"none": .9736, "built": .0035, "policy": .0226, "opened": .0003}, decision="Stop a claim record with impossible dates before it is paid")
def _():
    for x in rows(FEMAQ("where dateOfLoss is not null and openDate is not null and originalConstructionDate is not null and originalNBDate is not null and (originalNBDate>dateOfLoss or originalConstructionDate>dateOfLoss or openDate<dateOfLoss or id%400=0)")):
        L = x["loss"]; bad = [k for k, v in (("built", x["built"] > L), ("policy", x["began"] > L), ("opened", x["opened"] < L)) if v]
        if len(bad) > 1: continue
        r = rng("nfipdates", x["id"]); D = [("Building built", x["built"]), ("Policy first began", x["began"]), ("Date of loss", L), ("Claim opened", x["opened"])]; r.shuffle(D)
        yield Cand("nfip:%s" % x["id"], "\n".join("%s: %s" % (a, day(b)) for a, b in D), bad[0] if bad else "none", None, x["id"], NC_HOME, {"claim": x["id"], "loss": L, "built": x["built"], "policy_began": x["began"], "opened": x["opened"]}, date=x["opened"])

# ------------------------------------------------------------------ motor claims
CISS_OUT = lambda y: "2026-10" if int(y) == 2025 else str(int(y) + 1)         # the file of 2025 carries this month; for the others, the first year in which they can have come out
CISSQ = "select * from {nhtsa-crash-investigation-sampling} %s order by year, caseid"
SIDE = {"F": "front", "B": "back", "L": "left side", "R": "right side", "T": "top", "U": "undercarriage"}
MOVE = {"1": "going straight", "2": "slowing", "3": "speeding up", "4": "starting from a stop", "5": "stopped", "6": "passing", "7": "parked or disabled in the lane", "8": "leaving a parking position", "10": "turning right", "11": "turning left", "12": "making a U-turn", "13": "backing up", "14": "following a curve", "15": "changing lanes", "16": "merging", "17": "avoiding an earlier danger"}
MANNER = {"0": "Not a collision between two moving vehicles", "1": "Rear-end", "2": "Head-on", "4": "Angle", "5": "Sideswipe, same direction", "6": "Sideswipe, opposite directions"}
def crash(x): return clean(re.sub(r"\s+", " ", x["summary"] or ""), 1600)
def J(s): return json.loads(s) if s else []
TEXT = "where summary is not null and length(summary)>150"

TOLD = {"14": r"curv|bend|roundabout", "11": r"turn|left", "10": r"turn|right", "5": r"stop|wait|yield|stationary|standing|at rest|red light", "2": r"slow|decelerat|brak|stop", "15": r"chang|merg|lane line|into lane|entered lane|moved", "16": r"merg|enter|ramp|lane", "6": r"pass|overtak|around", "12": r"u-turn|u turn|turn", "13": r"back|revers", "4": r"start|stop|accelerat|proceed", "3": r"accelerat|speed", "7": r"park|disabled|stop", "8": r"park|leav|pull", "17": r"avoid|swerv|steer"}
def told(m, n, t):
    """Is the recorded movement told of vehicle n? A recorded straight drive is refused where the text says that the vehicle turned, slowed, stopped or changed lanes."""
    me = r"(?i)(?:\bV|\bvehicles? )\s?#?%s\b" % n; S = [z for z in re.split(r"(?<=[.;])\s+", t) if re.search(me + r"|\b(?:both|all)\b|\bvehicles\b", z)]
    if m == "1": return not re.search(me + r"(?:(?!\bV\s?#?\d|\bvehicle\b)[^.]){0,110}\b(?:turn(?:ed|ing)|(?:left|right|u)[- ](?:hand )?turn|slow(?:ed|ing)|stopped|came to a stop|decelerat|changed|changing|merg(?:ed|ing)|curve)", t)
    return m not in TOLD or any(re.search(TOLD[m], z.lower()) for z in S)
NEAR = {"front": r"front(?:al)?", "back": r"back|rear", "left side": r"left(?: side)?|driver'?s?'? side", "right side": r"right(?: side)?|passenger'?s?'? side"}
def sides(n, t):
    """The sides of vehicle n that the description says were hit, in any of its impacts."""
    v = r"(?:V\s?#?|vehicle\s?#?)%s\b" % n; return {k for k, w in NEAR.items() if re.search(r"(?i)\b(?:%s)(?: (?:end|corner|plane|bumper|door|surface|portion|area|fender|side))*(?: \w+)? of %s|\b%s(?:'s|s'|'|’s)? (?:\w+ )?(?:%s)\b(?! (?:turn|lane|curve|of|shoulder|road))" % (w, v, v, w), t)}
ACT = {"straight": ("Going straight", "1"), "curve": ("Following a curve", "14"), "left": ("Turning left", "11"), "right": ("Turning right", "10"), "stopped": ("Stopped or slowing in the road", "5 2"), "lane": ("Changing lanes, merging or passing", "15 16 6")}
@family("vehicle_movement_before_crash", "motor-claims", "choice", "publisher_field", "read",
        "What was the vehicle named at the end doing just before the danger arose?", {k: v[0] for k, v in ACT.items()}, "The pre-event movement field for that vehicle, coded by the crash investigators. Items are left out where the description never tells the recorded movement of that vehicle, or tells another one.",
        ["nhtsa-crash-investigation-sampling"], decision="Record what each driver was doing when liability is assessed")
def _():
    back = {c: k for k, v in ACT.items() for c in v[1].split()}
    for x in rows(CISSQ % TEXT):
        for v in J(x["veh"]):
            if v["premove"] in back and told(v["premove"], v["vehno"], x["summary"]) and re.search(r"(?i)\b(?:V|vehicle )\s?#?%s\b" % v["vehno"], x["summary"]): yield Cand("ciss:%s" % x["caseid"], "%s\n\nVehicle asked about: vehicle %s (V%s)" % (crash(x), v["vehno"], v["vehno"]), back[v["premove"]], None, "%s/%s" % (x["casenumber"] or x["caseid"], v["vehno"]), CISS_HOME, {"premove": v["premove"], "vehicle": v["vehno"]}, date=CISS_OUT(x["year"]))

@family("crash_form_check", "motor-claims", "noul", "injected_error", "verify",
        "Does the crash form agree with the description of the crash?", {"yes": "Yes, it agrees.", "no": "No, one entry is wrong."},
        "The form shows the investigators' own entries for the same crash. For half of the items code replaced one entry by the entry of another crash with the same number of vehicles.",
        ["nhtsa-crash-investigation-sampling"], balance=1.0, decision="Check a claim form against the driver's or the police description")
def _():
    F = defaultdict(list); X = []
    for x in rows(CISSQ % (TEXT + " and vehicles='2'")):
        V = {v["vehno"]: v for v in J(x["veh"])}; e = [z for z in J(x["ev"]) if z["eventno"] == "1"]
        if len(e) != 1 or set(V) != {"1", "2"} or e[0]["vehnum"] not in V or e[0]["objcont"] not in V or e[0]["objcont"] == e[0]["vehnum"] or e[0]["gad1"] not in "FBLR" or e[0]["gad2"] not in list("FBLR") or any(V[k]["premove"] not in MOVE or not told(V[k]["premove"], k, x["summary"]) for k in V): continue
        s = {e[0]["vehnum"]: SIDE[e[0]["gad1"]], e[0]["objcont"]: SIDE[e[0]["gad2"]]}; f = {"hit": "%s of vehicle 1 against %s of vehicle 2" % (s["1"], s["2"]), "move1": MOVE[V["1"]["premove"]], "move2": MOVE[V["2"]["premove"]]}
        told_of = {k: sides(k, crash(x)) for k in "12"}
        if any(told_of[k] and s[k] not in told_of[k] for k in "12"): continue                # the description names another side than the record
        X.append((x, f, s, told_of)); F["hit"].append(f["hit"]); F["move"] += [f["move1"], f["move2"]]
    for x, f, s, told_of in X:
        r = rng("cissform", x["caseid"]); g = dict(f); ev = {"changed": "nothing"}
        if r.random() < .55:
            k = r.choice(["hit", "hit", "move1", "move2"]); n = r.choice(F["hit" if k == "hit" else "move"])
            if n == g[k] or {n, g[k]} in ({"slowing", "stopped"}, {"going straight", "following a curve"}, {"going straight", "speeding up"}, {"going straight", "slowing"}, {"changing lanes", "merging"}, {"changing lanes", "passing"}, {"stopped", "starting from a stop"}): continue
            if k == "hit":                                  # the changed side must go against the description, not only against the record
                N = dict(zip("12", re.fullmatch(r"(.+) of vehicle 1 against (.+) of vehicle 2", n).groups()))
                if not any(told_of[z] and N[z] not in told_of[z] for z in "12"): continue
            elif n != "going straight" and told(next(c for c, w in MOVE.items() if w == n), k[-1], crash(x)): continue
            ev = {"entry": k, "record": g[k], "form": n}; g[k] = n
        yield Cand("ciss:%s" % x["caseid"], "Description: %s\n\nCrash form\nFirst contact: %s\nVehicle 1 before the crash: %s\nVehicle 2 before the crash: %s" % (crash(x), g["hit"], g["move1"], g["move2"]), "no" if "entry" in ev else "yes", None, x["casenumber"] or x["caseid"], CISS_HOME, ev, date=CISS_OUT(x["year"]))

BODY = {"1": "car", "2": "car-based vehicle", "3": "utility vehicle", "4": "van-based light truck", "5": "pickup truck", "6": "light truck", "7": "bus", "8": "medium or heavy truck", "9": "motorcycle", "11": "motor home"}; BELT = {"0": "no belt", "2": "shoulder belt", "3": "lap belt", "4": "lap and shoulder belt", "5": "belt, type unknown"}
POLICE = {"0": "no injury", "1": "possible injury", "2": "injury, not disabling", "3": "disabling injury", "5": "injury, severity unknown"}; STUCK = {"1": ", pinned in the vehicle", "2": ", could not get out through the doors"}; BAG = {"1": ", airbag deployed", "2": ", airbag did not deploy"}
def posted(v): return "unknown" if v in (None, "", "999") else "none" if v == "0" else "%s km/h" % v
LIGHT = {"1": "daylight", "2": "dark", "3": "dark but lit", "4": "dawn", "5": "dusk"}; SURF = {"1": "dry", "2": "wet", "3": "snow", "4": "slush", "5": "ice", "6": "standing water", "8": "mud, dirt or gravel"}; HARM = {"1": "light", "2": "moderate", "3": "severe"}
def thing(c): c = int(c or 99); return "another vehicle" if c <= 30 else "rollover" if c in (31, 32) else "tree" if c in (41, 42, 46) else "pole or post" if c in (45, 50, 51, 52, 53) else "guardrail or barrier" if c in (47, 48, 49, 54, 55, 56) else "ditch or embankment" if c in (44, 60) else "curb" if c == 63 else "wall, building or fence" if c in (57, 58, 59) else "ground" if c == 61 else "person or cyclist" if c in (72, 73, 74) else "animal" if c == 76 else "other object"
@family("crash_worst_injury", "motor-claims", "score", "later_record", "forecast",
        "How bad was the worst injury to anyone in the damaged vehicles?", {"0": "Nobody was injured", "1": "Minor", "2": "Moderate", "3": "Serious, severe, critical or fatal"},
        "The highest score on the Abbreviated Injury Scale, coded later from medical records and interviews. Treatment and hospital stays are withheld. The police officer's first impression is shown. Crashes in which the police recorded a death, or with an occupant under 18, are left out. The natural shares use the survey's case weights.",
        ["nhtsa-crash-investigation-sampling"], numeric=True, balance=1.5, natural={"0": .679, "1": .247, "2": .046, "3": .028}, decision="Set a first injury reserve and choose who handles the claim")
def _():
    for x in rows(CISSQ % ""):
        O = J(x["occ"]); V = J(x["veh"]); S = x["cais"]
        if S not in list("0123456") or not O or not V or any(not str(o["age"] or "").isdigit() or int(o["age"]) < 18 or int(o["age"]) > 110 or o["parinjsev"] == "4" for o in O): continue
        L = []
        for v in V:
            oc = [o for o in O if o["vehno"] == v["vehno"]]
            if v["bodycat"] not in BODY: continue
            L.append("Vehicle %s: %s %s, %s%s%s. %s" % (v["vehno"], v["modelyr"] or "", BODY[v["bodycat"]], MOVE.get(v["premove"], "movement unknown"), ", main damage to the %s" % SIDE[v["damplane"]] if v["damplane"] in SIDE else "", ", %s damage" % HARM[v["damsev"]] if v["damsev"] in HARM else "", "Occupants studied: " + "; ".join("age %s, %s%s%s, police report: %s" % (o["age"], BELT.get(o["beltuse"], "belt unknown"), BAG.get(o["parairbag"], ""), STUCK.get(o["entrap"], ""), POLICE.get(o["parinjsev"], "not known")) for o in oc) + "." if oc else "No occupant studied."))
        if len(L) != len(V): continue
        v = V[0]; hits = [thing(e["objcont"]) for e in sorted(J(x["ev"]), key=lambda e: int(e["eventno"] or 99))][:6]
        st = "Crash in %s, %s\nLight: %s. Road surface: %s. Speed limit: %s.\nImpacts in order: %s\n%s" % (x["year"], MANNER.get(x["mancoll"], "manner unknown").lower(), LIGHT.get(v["lightcond"], "unknown"), SURF.get(v["surfcond"], "other"), posted(v["speedlimit"]), ", ".join(hits) or "not given", "\n".join(L))
        if x["summary"]: st += "\nDescription: %s" % crash(x)
        yield Cand("ciss:%s" % x["caseid"], st, str(min(3, int(S))), None, x["casenumber"] or x["caseid"], CISS_HOME, {"highest_ais": S}, date=CISS_OUT(x["year"]))

# ------------------------------------------------------------------ underwriting
@family("household_premium", "underwriting", "choice", "arithmetic", "compute",
        "What is the household's monthly premium? Add the rate for each person at that person's age. A person who uses tobacco pays the tobacco rate. Of the children under 21, only the three oldest are counted.", {},
        "Computed by code from the insurer's published rate table under the rule in the question, which is the family rule of 45 CFR 147.102(c). The rate tables are real; the households are made up by code.",
        ["cms-marketplace-rates"], numeric=True, decision="Quote a family health premium")
def _():
    n = 0
    for x in rows("select * from {cms-marketplace-rates} order by BusinessYear, PlanId, RatingAreaId"):
        A = lambda a, t=False: float(x.get(("t" if t else "a") + str(0 if a < 15 else min(a, 64))) or 0)
        for j in range(2):
            r = rng("household", x["BusinessYear"], x["PlanId"], x["RatingAreaId"], j); ad = [r.randrange(24, 66) for _ in range(r.choice([1, 2, 2]))]; ad = ad if len(ad) == 1 or abs(ad[0] - ad[1]) < 15 else [ad[0], min(64, ad[0] + 3)]; ch = sorted((r.randrange(0, 21) for _ in range(r.choice([0, 1, 2, 3, 4, 4, 5]))), reverse=True); tb = [r.random() < .3 for _ in ad]
            if not all(A(a) and A(a, True) for a in ad) or not all(A(c) for c in ch) or len(ad) + len(ch) < 2: continue
            s = lambda ch, tb: round(sum(A(a, t) for a, t in zip(ad, tb)) + sum(A(c) for c in ch), 2); right = s(ch[:3], tb); no = [False] * len(ad)
            W = [s(ch, tb), s(ch[:3], no), s(ch[-3:], tb), s(ch[:2], tb), s([], tb), s(ch[:3], [not t for t in tb]), round(right + A(0), 2), round(right - A(0), 2), round(right * 1.06, 2), round(right * .93, 2)]
            z = near(r, right, W)
            if not z: continue
            opt, l = lettered(r, cents(right), [cents(v) for v in z[1]]); ages = sorted({(0 if c < 15 else c) for c in ch} | {min(a, 64) for a in ad} | set(r.sample(range(21, 64), 4)) | {0, r.randrange(15, 21)})
            nm = lambda a: "0 to 14" if a == 0 else "64 and over" if a == 64 else str(a)
            st = "Monthly rate per person, %s, %s:\n%s\n\nHousehold: %s" % (x["BusinessYear"], x["RatingAreaId"].lower(), "\n".join("- age %s: %s%s" % (nm(a), cents(A(a)), ", with tobacco %s" % cents(A(a, True)) if a >= 21 and A(a, True) != A(a) else "") for a in ages), "; ".join(["adult aged %d%s" % (a, ", uses tobacco" if t else "") for a, t in zip(ad, tb)] + ["child aged %d" % c for c in r.sample(ch, len(ch))]))
            yield Cand("issuer:" + x["IssuerId"], st, l, opt, "%s/%s/%s" % (x["BusinessYear"], x["PlanId"], x["RatingAreaId"]), PUF_HOME, {"answer": right, "children": len(ch), "tobacco": sum(tb)}, date=filed(x["BusinessYear"]))

@family("flood_building_rating_era", "underwriting", "noul", "arithmetic", "compute",
        "Is this a post-FIRM building for flood insurance? It is if it was built after December 31, 1974, or on or after the date of the community's first Flood Insurance Rate Map (FIRM), whichever of the two is later.", {"yes": "Yes, post-FIRM.", "no": "No, pre-FIRM."},
        "Computed by code from the construction date in the policy file and the community's first map date in the Community Status Book, under the rule in the question. Only policies are kept where FEMA's own indicator says the same.",
        ["openfema-nfip-policies", "openfema-nfip-communities"], numeric=True, balance=1.0, natural={"yes": .546, "no": .454}, decision="Put a building into the right rating group")
def _():
    q = "select p.id, p.propertyState st, " + ", ".join("%s as %s" % (DAY(a), b) for a, b in (("p.originalConstructionDate", "built"), ("p.originalNBDate", "began"), ("p.policyEffectiveDate", "eff"), ("b.initialFloodInsuranceRateMap", "firm"), ("b.initialFloodHazardBoundaryMap", "fhbm"))) + ", p.postFIRMConstructionIndicator ind, p.occupancyType occ, p.ratedFloodZone zone, b.communityName town from {openfema-nfip-policies} p join {openfema-nfip-communities} b on b.communityIdNumber=p.nfipRatedCommunityNumber where b.initialFloodInsuranceRateMap is not null and p.originalConstructionDate is not null and p.occupancyType is not null order by p.id"
    for x in rows(q):
        if x["occ"] not in OCC or not "1900" < x["built"] < "2027": continue
        cut = max("1975-01-01", x["firm"]); ok = x["built"] >= cut; gap = abs(int(x["built"][:4]) - int(cut[:4]))
        if ok != bool(x["ind"]) or gap > 25 or (gap > 9 and rng("era", x["id"]).random() < .6): continue
        L = [("Building built", x["built"]), ("Community's first flood insurance rate map", x["firm"]), ("Policy first began", x["began"]), ("Current policy term began", x["eff"])] + ([("Community's first flood hazard boundary map", x["fhbm"])] if x["fhbm"] else []); r = rng("era2", x["id"]); r.shuffle(L)
        yield Cand("nfip-policy:%s" % x["id"], "%s in %s, %s, flood zone %s\n%s" % (OCC[x["occ"]].capitalize(), x["town"].title(), x["st"], x["zone"] or "not given", "\n".join("%s: %s" % (a, day(b)) for a, b in L if b)), "yes" if ok else "no", None, x["id"], NP_HOME, {"policy": x["id"], "built": x["built"], "first_map": x["firm"], "fema_indicator": x["ind"]}, date=x["eff"])

# ------------------------------------------------------------------ policy wording
CFRT = {"400": "federal crop insurance rules", "402": "catastrophic crop cover endorsement", "407": "area crop insurance policy", "457": "federal crop insurance policy", "59": "flood insurance program", "61": "Standard Flood Insurance Policy and rules", "62": "flood insurance claims and sale", "411": "Medicare exclusions and other payers", "422": "Medicare Advantage plans", "423": "Medicare drug plans", "890": "federal employees' health benefits", "894": "federal employees' dental and vision cover", "10": "federal workers' compensation", "702": "longshore workers' compensation", "703": "longshore workers' compensation insurers"}
def cfr_url(x): return "https://www.ecfr.gov/current/title-%s/part-%s" % (x["title"], x["part"]) if str(x["title"]) != "7" else "https://www.govinfo.gov/content/pkg/CFR-2025-title7-vol6/xml/CFR-2025-title7-vol6-part%s.xml" % x["part"]
FLIP = [("will not", "will"), ("must not", "must"), ("may not", "may"), ("are not", "are"), ("is not", "is"), ("before", "after"), ("prior to", "after"), ("earlier", "later"), ("less than", "more than"), ("at least", "at most"), ("increased", "reduced"), ("greater", "lower"), ("you must", "we must"), ("we will", "you will"), ("insured", "uninsured"), ("covered", "excluded"), ("maximum", "minimum")]
def flips(s):
    """Every single swap that turns the meaning of a sentence round -> [(sentence, old, new)]. Each pair works in both directions."""
    out = []
    for a, b in FLIP:
        for m in re.finditer(r"(?i)\b(%s|%s)\b" % (re.escape(a), re.escape(b)), s):
            w = m.group().lower()
            if a.endswith(" not") and w == b and (re.match(r"\s+not\b", s[m.end():]) or re.search(r"(?i)\b(?:if|unless|whether|no|only|neither|nor)\b", s)): continue
            if b == "uninsured" and re.match(r"(?i)\s+(?:crop|unit|person|acre|under)", s[m.end():]): continue
            n = b if w == a else a; n = n[0].upper() + n[1:] if m.group()[0].isupper() else n; out.append((s[:m.start()] + n + s[m.end():], m.group(), n))
    return out
@family("policy_wording_meaning", "policy-wording", "noul", "injected_error", "verify",
        "Does the statement say the same as the policy or rule wording above it?", {"yes": "Yes, it says the same.", "no": "No, one word or phrase turns the meaning round."},
        "The statement is a sentence of the published wording, with numbers and dates printed another way. For half of the items code swapped one deciding word or phrase, such as will / will not, before / after, we / you, more than / less than.",
        ["govinfo-insurance-regulations"], balance=1.0, decision="Check a summary of cover against the policy wording")
def _():
    for x in rows("select * from {govinfo-insurance-regulations} order by title, part, section"):
        S = [s for l in x["text"].split("\n") for s in parts(l)]; i = 0; k = 0
        while i < len(S):
            w = []; j = i
            while j < len(S) and sum(map(len, w)) < 1100: w.append(S[j]); j += 1
            i = j; k += 1; r = rng("wording", x["title"], x["section"], k); C = [(s, f) for s in w if 70 <= len(s) <= 420 and s[-1] in ".;" and (f := flips(s))]
            if len(w) < 3 or not C or re.search(HARM_DONE + r"|[\w.]+@[\w-]+\.\w+|\d{3}-\d{4}\b", " ".join(w).lower()): continue
            s, f = r.choice(C); ev = {"changed": "nothing"}; t = s
            if r.random() < .5: t, old, new = r.choice(f); ev = {"sentence": s, "wording": old, "statement": new}
            t = restate(r, re.sub(r"^\(?\w{1,3}[.)]\s+", "", t))
            yield Cand("cfr:%s:%s" % (x["title"], x["section"]), "Wording (%s):\n%s\n\nStatement: %s" % (CFRT.get(x["part"], "health insurance market rules"), " ".join(w), t), "no" if "wording" in ev else "yes", None, "%s CFR %s" % (x["title"], x["section"]), cfr_url(x), ev, date=x["changed"] or "")

# ------------------------------------------------------------------ conduct of insurers
MOVED = {"Claim Settled": "yes", "Company Position Overturned": "yes", "Compromised Settlement/Resolution": "yes", "Company Position Substantiated": "no"}
@family("insurance_complaint_moved_insurer", "insurance-conduct", "noul", "later_record", "forecast",
        "Did this complaint to the state insurance department make the insurer change its position, settle or compromise?", {"yes": "Yes, the insurer moved.", "no": "No, the insurer's position was found justified."},
        "The disposition the Connecticut Insurance Department recorded when it closed the complaint.", ["ct-insurance-complaints"], numeric=True, balance=1.0, decision="Decide which complaints to look at again before the regulator does")
def _():
    for x in rows("select * from {ct-insurance-complaints} where status='Closed' and subreason is not null order by file_no"):
        if x["disposition"] in MOVED: yield Cand("ctid:" + str(x["file_no"]), "Insurer: %s\nLine: %s%s\nSubject: %s\nDetail: %s\nComplaint received: %s" % (clean(x["company"]), clean(x["coverage"] or "not given"), ", " + clean(x["subcoverage"]) if x["subcoverage"] else "", clean(x["reason"]), clean(x["subreason"]).capitalize(), day(x["opened"])), MOVED[x["disposition"]], None, x["file_no"], CT_HOME, {"disposition": x["disposition"], "conclusion": x["conclusion"], "closed": str(x["closed"])[:10]}, date=str(x["closed"])[:10])

@family("premium_rebate_owed", "insurance-conduct", "choice", "arithmetic", "compute",
        "What rebate does this insurer owe its policyholders? Medical loss ratio = numerator / denominator, plus the credibility adjustment, rounded to three decimals. If it is below the standard, the rebate is the shortfall times the adjusted earned premium. If not, no rebate is owed.", {},
        "Computed by code from the insurer's own filing under the rule in the question (45 CFR part 158). Only filings are kept where the insurer reported the same rebate.",
        ["cms-medical-loss-ratio-rebates"], numeric=True, decision="Check a premium rebate filing")
def _():
    MK = {"individual": "individual", "small_group": "small group", "large_group": "large group"}
    for x in rows("select * from {cms-medical-loss-ratio-rebates} order by year, id, market"):
        f = {k: float(v) for k, v in json.loads(x["f"]).items() if v not in (None, "")}; g = lambda k: f.get(k + "_total"); n, d, p, s, a, rep = g("mlr_numerator"), g("mlr_denominator"), g("adj_earned_premium_lic_reg_fee"), g("mlr_standard"), g("credibility_adjusted_mlr"), g("rebate_amt_credibility_adj_mlr")
        if not n or not d or n <= 0 or d < 1e5 or not p or p <= 0 or not s or not a or rep is None or x["company"] in (None, ""): continue
        c = round(g("credibility_adj_factor_ln3_5") or 0, 4); m = round(n / d + c + 1e-9, 3); R = lambda m, p: max(0, round((s - m) * p)); right = R(m, p)
        if abs(m - a) > .00051 or abs(right - rep) > max(3, .002 * rep): continue
        r = rng("mlr", x["year"], x["id"], x["market"])
        if not right and (m > s + .12 or r.random() < .83): continue
        W = [R(round(n / d, 3), p), R(m, d), R(round(n / d, 3), d), round(p * abs(s - m)), round(abs(s - m + .01) * p), round(abs(s - m - .02) * p), round(abs(s - m) * p * .5), round((1 - m) * p) if m < 1 else 0, round(abs(s - m + .03) * p)]; w = []
        for v in W:
            if v > 0 and abs(v - right) > .01 * max(right, 1000) and all(abs(v - u) > .01 * u for u in w): w.append(v)
        if len(w) < 4: continue
        opt, l = lettered(r, money(right) if right else "No rebate is owed", [money(v) for v in w[:3 if right else 4]] + (["No rebate is owed"] if right else []))
        yield Cand("mlr:" + re.sub(r"\W+", " ", x["company"].lower()).strip(), "%s, %s, %s market, reporting year %s\nNumerator (claims and quality improvement): %s\nDenominator (premium less taxes and fees): %s\nCredibility adjustment: %s\nMedical loss ratio standard: %g%%\nAdjusted earned premium for the rebate: %s" % (clean(x["company"]), x["state"], MK.get(x["market"], x["market"]), x["year"], money(n), money(d), "%.4f" % c, s * 100, money(p)), l, opt, x["id"], MLR_HOME, {"submission": x["id"], "ratio": m, "rule": right, "reported_rebate": rep}, date=str(int(x["year"]) + 1))
