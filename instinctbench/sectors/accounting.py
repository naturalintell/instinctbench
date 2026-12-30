"""Accounting, audit, tax, bookkeeping and payroll. Ledgers and payments that governments publish line by line, single audits, tax guidance and tax rules.

Tax and audit rules are written out in code with their citation and year. `published_examples(folder)` runs them against the tables and
examples that the IRS prints, and against the thresholds in 414,764 filed audits; docs/research/accounting.md has the command and the result."""
import datetime as dt, json, os, re, shutil, subprocess, urllib.parse
from collections import Counter, defaultdict
from ..core import *
from ..families.util import rows, YN
from ..private import named as likely_name
from ..sources import sector, source

sector("accounting", "Accounting, audit & tax", ["5412"], "Bookkeeping, payables and receivables, audit, tax, government accounting and payroll.", {
    "bookkeeping-ledgers": "Bookkeeping & ledgers", "payables-receivables": "Payables & receivables", "audit-assurance": "Audit & assurance",
    "tax-compliance": "Tax", "government-accounting": "Government & nonprofit accounting", "payroll": "Payroll"})

# ------------------------------------------------------------------ sources
def soda(get, host, id, select, where, name, limit=400000, page=50000, order=":id"):
    """Pages of a Socrata dataset, only the columns and rows asked for -> path pattern of the CSV files."""
    for i, off in enumerate(range(0, limit, page)):
        p = get.file("https://%s/resource/%s.csv?%s" % (host, id, urllib.parse.urlencode({"$select": select, "$where": where, "$order": order, "$limit": page, "$offset": off})), "%s_%02d.csv" % (name, i))
        if os.path.getsize(p) < 400 or sum(1 for _ in open(p, "rb")) < 2: os.remove(p); break
    return "%s/%s_*.csv" % (get.dir, name)
DIALECT = "all_varchar=true, header=true, delim=',', quote='\"', escape='\"'"      # stated, never guessed: with a guessed format and ignore_errors DuckDB drops up to a quarter of the rows without a word
CSV = "select * from read_csv('%s', union_by_name=true, " + DIALECT + ")"
def veiled(path):
    """The CSV files, with a number in place of every payee whose name is not plainly that of a business."""
    return "select * replace (case when regexp_matches(upper(vendor_name), '%s') then vendor_name else 'payee ' || dense_rank() over (order by vendor_name) end as vendor_name) from (%s)" % (BIZ.pattern, CSV % path)

LA_FROM = "2025-07-01"
@source("la-checkbook-invoice-lines", "accounting", "Los Angeles City Controller", "CC BY 4.0", "http://creativecommons.org/licenses/by/4.0/legalcode", "https://controllerdata.lacity.org/Purchasing/Checkbook-L-A-Data/pggv-e4fn", "Every line paid since July 1, 2025 that has a quantity, a unit price and an item description. Payees that are not plainly businesses have a number in place of their name.")
def _(get):
    col = "fiscal_year,department_name,vendor_name,transaction_date,dollar_amount,fund_name,account_name,transaction_id,expenditure_type,payment_status,inv_num,inv_date,invoice_due_date,inv_line,inv_dist_line,po_num,po_date,po_line_number,description,detailed_item_description,unit_price,quantity,sales_tax_percent,sales_tax,discount,item_code,item_code_name"
    soda(get, "controllerdata.lacity.org", "pggv-e4fn", col, "transaction_date>='%s' and quantity is not null and unit_price is not null and detailed_item_description is not null" % LA_FROM, "la", 1200000)
    return veiled(get.dir + "/la*.csv")

@source("baton-rouge-checkbook", "accounting", "City of Baton Rouge and Parish of East Baton Rouge", "Public domain", "https://data.brla.gov/Government/Open-Checkbook-BR/7qhq-wwsg", "https://data.brla.gov/Government/Open-Checkbook-BR/7qhq-wwsg", "Payments to jurors are left out. Payees that are not plainly businesses have a number in place of their name.")
def _(get):
    col = "jrnl_entry_year,jrnl_entry_per,fund,department,function,division,check_number,check_date,invoice_number,line_number,invoice_date,line_item_amount,line_item_desc,source_doc_desc,object,object_desc,vendor_name,payment_type"
    return veiled(soda(get, "data.brla.gov", "7qhq-wwsg", col, "jrnl_entry_year>='2020' and object_desc!='JUROR COMPENSATION' and line_item_desc is not null", "br", 600000))

@source("baton-rouge-purchase-orders", "accounting", "City of Baton Rouge and Parish of East Baton Rouge", "Public domain", "https://data.brla.gov/Government/Legacy-Purchase-Orders/54bn-2sqf", "https://data.brla.gov/Government/Legacy-Purchase-Orders/54bn-2sqf", "Order lines to September 2017. Contact names, addresses and telephone numbers are not fetched.")
def _(get):
    return CSV % soda(get, "data.brla.gov", "54bn-2sqf", "po_num,po_in_date,total_amt,dept_desc,po_type_desc,vend_name_1,dt_seq,dt_stock_desc,dt_qty_ord,dt_um_desc,dt_unit_cost,dt_tot_cost", "dt_unit_cost>0", "po", 60000)

@source("baton-rouge-employee-pay", "accounting", "City of Baton Rouge and Parish of East Baton Rouge", "Public domain", "https://data.brla.gov/Government/City-Parish-Employee-Annual-Salaries/g9vh-zeiw", "https://data.brla.gov/Government/City-Parish-Employee-Annual-Salaries/g9vh-zeiw", "Names of employees are not fetched.")
def _(get):
    col = "year,department_name,pay_location_desc,job_code,job_title,employment_status,base_pay,gross_pay,tot_ot_hours,tot_ot,sevpay,shift_diff_pay,pay_adjustments,car_allowance,meal_allowance,state_supplemental_jp,education_pay,trans_comp_pay,special_assign,engineer_license,police_suit_allowance,workers_comp,emplee_reimburst,state_2_pct,prison_assgn,haz_pay,employee_refund,longevity,commdr_pay,field_train_pay,aviat_pay,uniqueid"
    return CSV % soda(get, "data.brla.gov", "g9vh-zeiw", col, "gross_pay>0", "pay", 60000)

@source("delaware-card-transactions", "accounting", "State of Delaware", "Public domain", "https://data.delaware.gov/Government-and-Finance/State-Employee-Credit-Card-Transactions/nurt-5rqw", "https://data.delaware.gov/Government-and-Finance/State-Employee-Credit-Card-Transactions/nurt-5rqw", "Fiscal years 2023 to 2027, the last one to November 2026. The dataset has no cardholder names.")
def _(get):
    for y in range(2023, 2028): soda(get, "data.delaware.gov", "nurt-5rqw", "fiscal_year,dept_name,div_name,merchant,cat_descr,trans_dt,merchandise_amt", "fiscal_year='%d'" % y, "de%d" % y, 250000)
    return CSV % (get.dir + "/de*.csv")

KC = {"2016": "4mdg-usvj", "2025": "u8bc-eqh2", "2026": "w3zd-mhbv"}
@source("kansas-city-vendor-payments", "accounting", "City of Kansas City, Missouri", "Public domain", "https://data.kcmo.org/Finance/Vendor-Payments-Calendar-Year-2026/w3zd-mhbv", "https://data.kcmo.org/Finance/Vendor-Payments-Calendar-Year-2026/w3zd-mhbv", "Calendar years 2016, 2025 and 2026: the years whose dataset states the licence, without 2017. Payees that are not plainly businesses have a number in place of their name.")
def _(get):
    for y, i in KC.items(): soda(get, "data.kcmo.org", i, "vendor_name,payment_no,payment_date,payment_amount,payment_method,voucher,sum_amount,fund_descr,deptid_descr,account_descr", "payment_no is not null", "kc%s" % y, 200000)
    return veiled(get.dir + "/kc*.csv")

FACU = "https://app.fac.gov/dissemination/public-data/gsa/full/%s.csv"; FACT = "https://www.fac.gov/data/"
FACC = "read_csv('%s', max_line_size=20000000, " + DIALECT + "%s)"
@source("fac-single-audits", "accounting", "US General Services Administration, Federal Audit Clearinghouse", "US government work, public domain", FACT, "https://www.fac.gov/data/download/current/", "One row per audit. Names, titles, telephone numbers and email addresses of people are not kept.")
def _(get):
    p = get.file(FACU % "general")
    return "select report_id,auditee_uei,auditee_ein,audit_year,auditee_name,auditee_city,auditee_state,auditor_firm_name,auditor_ein,auditor_state,fac_accepted_date,submitted_date,auditor_certified_date,fy_end_date,fy_start_date,audit_type,gaap_results,is_going_concern_included,is_internal_control_deficiency_disclosed,is_internal_control_material_weakness_disclosed,is_material_noncompliance_disclosed,dollar_threshold,is_low_risk_auditee,entity_type,audit_period_covered,total_amount_expended,data_source,resubmission_status from " + FACC % (p, "") + " where report_id is not null and coalesce(is_public,'t') not in ('f','false','No')"

@source("fac-audit-findings", "accounting", "US General Services Administration, Federal Audit Clearinghouse", "US government work, public domain", FACT, "https://www.fac.gov/data/download/current/", "Finding text cut at 3,500 characters (at 9,000 where the auditors marked questioned costs) and corrective action plans at 2,000.")
def _(get):
    f, t, c = [FACC % (get.file(FACU % k), "") for k in ("findings", "findings_text", "corrective_action_plans")]
    return """with f as (select report_id,reference_number ref,any_value(auditee_uei) uei,any_value(audit_year) audit_year,max(is_material_weakness) mw,max(is_significant_deficiency) sd,max(is_questioned_costs) qc,max(is_modified_opinion) mo,max(is_repeat_finding) repeat,any_value(prior_finding_ref_numbers) prior_refs,any_value(type_requirement) type_requirement,count(*) awards from %s group by all),
        t as (select report_id,finding_ref_number ref,left(any_value(finding_text),9000) long from %s where length(finding_text)>200 group by all), c as (select report_id,finding_ref_number ref,left(any_value(planned_action),2000) plan from %s where length(planned_action)>60 group by all)
        select f.*,left(t.long,3500) as text,case when f.qc='Y' and length(t.long)>3500 then t.long[3501:] end more,c.plan from f left join t using(report_id,ref) left join c using(report_id,ref)""" % (f, t, c)

@source("fac-federal-awards", "accounting", "US General Services Administration, Federal Audit Clearinghouse", "US government work, public domain", FACT, "https://www.fac.gov/data/download/current/", "The first 200 MB and the last 260 MB of the awards file, which is in order of year: audits of 2016 to 2017 and of 2024 to 2026.")
def _(get):
    p = get.file(FACU % "federal_awards", "head.csv", headers={"Range": "bytes=0-199999999"}); q = get.file(FACU % "federal_awards", "tail.csv", headers={"Range": "bytes=-260000000"})
    with open(p, "rb") as f: top = f.readline()
    with open(q, "rb") as f, open(get.dir + "/new.csv", "wb") as o: f.readline(); o.write(top); shutil.copyfileobj(f, o)      # the first row of the second part is cut
    return "select report_id,audit_year,fac_accepted_date accepted,award_reference,federal_agency_prefix agency,federal_award_extension ext,left(federal_program_name,90) program,try_cast(amount_expended as bigint) amount,left(cluster_name,60) cluster_name,try_cast(cluster_total as bigint) cluster_total,try_cast(federal_program_total as bigint) program_total,is_major,is_loan,is_direct from (select * from " + FACC % (p, ", ignore_errors=true") + " union all by name select * from " + FACC % (get.dir + "/new.csv", "") + ") where hash(report_id)%3=0"      # the last row of the first part is cut

@source("irs-exempt-organizations", "accounting", "US Internal Revenue Service", "US government work, public domain", "https://www.irs.gov/statistics/soi-tax-stats-statistics-of-income", "https://www.irs.gov/charities-non-profits/exempt-organizations-business-master-file-extract-eo-bmf", "A fixed sample of the extract for the mid-Atlantic, Great Lakes and south-eastern states. The names of contact persons ('in care of') and street addresses are not kept.")
def _(get):
    p = get.file("https://www.irs.gov/pub/irs-soi/eo2.csv")
    return "select EIN,NAME,STATE,SUBSECTION,FOUNDATION,RULING,TAX_PERIOD,ASSET_AMT,INCOME_AMT,REVENUE_AMT,FILING_REQ_CD,PF_FILING_REQ_CD,NTEE_CD,ORGANIZATION,GROUP_ from (select *,\"GROUP\" as GROUP_ from read_csv('%s'," % p + DIALECT + ")) where ASSET_AMT is not null and INCOME_AMT is not null and hash(EIN)%5=0"

HMRC = {"vat-input-tax": "vat", "vat-supply-and-consideration": "vat", "vat-registration-manual": "vat", "vat-land-and-property": "vat", "vat-construction": "vat", "vat-food": "vat", "vat-time-of-supply": "vat", "vat-partial-exemption-guidance": "vat", "vat-valuation": "vat", "vat-finance-manual": "vat", "vat-health": "vat", "vat-education-manual": "vat", "vat-place-of-supply-services": "vat", "vat-government-and-public-bodies": "vat",
        "employment-income-manual": "employment", "paye-manual": "paye", "national-insurance-manual": "ni", "national-minimum-wage-manual": "nmw", "capital-gains-manual": "cgt", "inheritance-tax-manual": "iht", "stamp-duty-land-tax-manual": "sdlt", "capital-allowances-manual": "ca", "business-income-manual": "bim", "property-income-manual": "pim", "company-taxation-manual": "ct", "pensions-tax-manual": "pensions", "employment-status-manual": "status", "construction-industry-scheme-reform": "cis", "partnership-manual": "partnership", "corporate-finance-manual": "cfm"}
@source("hmrc-internal-manuals", "accounting", "HM Revenue & Customs", "Open Government Licence v3.0", "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/", "https://www.gov.uk/government/collections/hmrc-manuals", "Sections of 30 manuals, text cut at 4,000 characters.")
def _(get):
    for m, k in HMRC.items():
        for st in range(0, 12000, 1000):
            r = get.json("https://www.gov.uk/api/search.json?" + urllib.parse.urlencode({"filter_format": "hmrc_manual_section", "filter_manual": "/hmrc-internal-manuals/" + m, "count": 1000, "start": st, "fields": "title,indexable_content,link,public_timestamp", "order": "public_timestamp"}))["results"]
            for x in r:
                if len(x.get("indexable_content") or "") > 200: yield {"manual": m, "tax": k, "title": x["title"], "link": x["link"], "updated": (x.get("public_timestamp") or "")[:10], "text": x["indexable_content"][:4000]}
            if len(r) < 1000: break

def pdftext(p):
    """Text of a PDF with its layout. Needs pdftotext (poppler)."""
    return subprocess.run(["pdftotext", "-layout", p, "-"], capture_output=True, check=True).stdout.decode("utf-8", "replace")
@source("treasury-ussgl-transactions", "accounting", "US Treasury, Bureau of the Fiscal Service", "US government work, public domain", "https://fiscal.treasury.gov/accounting/us-standard-general-ledger-ussgl", "https://tfx.treasury.gov/tfm/supplements/ussgl/ussgl-part-1", "US Standard General Ledger, Account Transactions, fiscal year 2027 reporting. Parsed from the PDF with pdftotext.")
def _(get):
    t = pdftext(get.file("https://tfx.treasury.gov/system/files/2026-12/p1sec3-transactions-2027.pdf"))
    drop = re.compile(r"^\s*(?:Bulletin No\.|Part 1\s|SUPPLEMENT\s|U\.S\. Standard General Ledger\s*$|Account Transactions\s*$)")
    cur = side = kind = acc = None
    def done(c): c["text"] = clean(" ".join(c["text"])); c["comment"] = clean(" ".join(c["comment"])); c["entries"] = json.dumps(c["entries"]); return c
    for l in t.replace("\f", "\n").split("\n"):
        if drop.match(l) or not l.strip(): continue
        if m := re.match(r"^([A-H]\d{3})\s+(\S.*)$", l):
            if cur: yield done(cur)
            cur = {"code": m.group(1), "text": [m.group(2)], "comment": [], "entries": []}; side = "text"; kind = None; continue
        if not cur: continue
        s = l.strip()
        if m := re.match(r"(Budgetary|Proprietary|Memorandum) Entry", s): kind = m.group(1).lower(); side = "entry"
        elif m := re.match(r"(Debit|Credit)\s+(\d{6})\s+(.*)$", s): acc = {"kind": kind, "side": m.group(1).lower(), "account": m.group(2), "title": m.group(3).strip()}; cur["entries"].append(acc); side = "entry"
        elif re.match(r"(Comment|Reference|Note):", s): side = "comment"; cur["comment"].append(s)
        elif s == "None" and side == "entry": acc = None
        elif side == "entry" and acc and len(l) - len(l.lstrip()) > 25: acc["title"] += " " + s
        elif side in ("text", "comment"): cur[side].append(s)
    if cur: yield done(cur)

@source("irs-written-determinations", "accounting", "US Internal Revenue Service", "US government work, public domain", "https://www.irs.gov/written-determinations", "https://www.irs.gov/written-determinations", "Private letter rulings and similar documents. The IRS removes names before release. Parsed with pdftotext.")
def _(get):
    L = defaultdict(list)
    for p in range(60):
        page = get.text("https://www.irs.gov/written-determinations?items_per_page=200&page=%d" % p)
        t = [[clean(re.sub(r"<[^>]+>", " ", c)) for c in re.findall(r"<td[^>]*>(.*?)</td>", r, re.S)] for r in re.findall(r"<tr[^>]*>(.*?)</tr>", page, re.S)]
        for r in t:
            if len(r) >= 4 and re.fullmatch(r"\d{9}", r[0]): L[r[0]].append((r[1], r[2], r[3]))
    n = 0
    for k in sorted(L, key=lambda k: h("plr", k)):
        if n >= 3200: break
        try: p = get.file("https://www.irs.gov/pub/irs-wd/%s.pdf" % k)
        except Exception: continue
        try: t = pdftext(p)
        except Exception: t = ""
        os.remove(p); t = clean(t)
        if len(t) < 800: continue
        n += 1; yield {"number": k, "codes": json.dumps(L[k]), "text": t[:9000]}

@source("tax-calculator-parameters", "accounting", "Policy Simulation Library (Tax-Calculator)", "Public domain (CC0)", "https://github.com/PSLmodels/Tax-Calculator/blob/master/LICENSE", "https://github.com/PSLmodels/Tax-Calculator", "Federal tax parameters by year, with their legal references. Checked against IRS tables in this file.")
def _(get):
    P = get.json("https://raw.githubusercontent.com/PSLmodels/Tax-Calculator/master/taxcalc/policy_current_law.json")
    for k, v in P.items():
        if isinstance(v, dict) and re.match(r"II_(?:brk|rt)\d$|STD|SS_Earnings_c$|FICA|AMEDT", k): yield {"name": k, "title": v.get("title", ""), "value": json.dumps(v["value"])}

@source("census-1990-names", "accounting", "US Census Bureau", "US government work, public domain", "https://www.census.gov/topics/population/genealogy/data/1990_census.html", "https://www.census.gov/topics/population/genealogy/data/1990_census.html", "Given names and surnames by frequency, 1990 census. Used only to find lines that name a person and leave them out.")
def _(get):
    for kind, k in (("given", "female.first"), ("given", "male.first"), ("surname", "all.last")):
        for i, l in enumerate(get.text("https://www2.census.gov/topics/genealogy/1990surnames/dist." + k).splitlines(), 1): yield {"kind": kind, "name": l.split()[0], "rank": i}

# ------------------------------------------------------------------ tax and audit rules, each with its source and year
STATUS = {"single": "single", "mjoint": "married filing jointly", "mseparate": "married filing separately", "headhh": "head of household"}
_P = {}
def param(name, year, status=None):
    """A federal parameter in force in a year (the file states a value for the first year it applies)."""
    if not _P:
        for x in rows("select name,value from {tax-calculator-parameters}"): _P[x["name"]] = json.loads(x["value"])
    v = [z for z in _P[name] if z["year"] <= year and z.get("MARS", status) == status]; return max(v, key=lambda z: z["year"])["value"]
def schedule(year, status):
    """Internal Revenue Code section 1(j), as indexed for the year -> [(from, to or None, rate)]."""
    top = [0.0] + [param("II_brk%d" % i, year, status) for i in range(1, 7)] + [None]; return [(top[i], top[i + 1], param("II_rt%d" % (i + 1), year)) for i in range(7)]
def bracket_tax(x, sched): return sum((min(x, b) if b else x) * r - a * r for a, b, r in sched if x > a)
def cents(x): return round(x + 1e-9, 2)

# Percentage method for automated payroll systems, standard schedules (Form W-4, Step 2 box not checked). IRS Publication 15-T for 2027.
W4 = {"married filing jointly": [0, 20300, 45900, 124350, 238550, 436950, 549400, 813950], "single or married filing separately": [0, 8000, 20800, 60025, 117125, 216325, 272550, 669375], "head of household": [0, 16325, 34575, 85975, 125425, 224625, 280875, 677675]}
W4R = [0, .10, .12, .22, .24, .32, .35, .37]; PERIODS = {"weekly": 52, "biweekly": 26, "semimonthly": 24, "monthly": 12}
def w4_sched(status): b = W4[status] + [None]; return [(b[i], b[i + 1], W4R[i]) for i in range(8)]
def withhold(wage, periods, status, credits=0.0):
    """Publication 15-T (2027), Worksheet 1A: annual wage less $12,900 (jointly) or $8,600 when the 2020 or later W-4 box is not checked; then the schedule; then credits."""
    adj = max(0.0, wage * periods - (12900 if status == "married filing jointly" else 8600)); return cents(max(0.0, bracket_tax(adj, w4_sched(status)) - credits) / periods)

SS_2027 = 192300.0      # IRS Publication 15 for 2027
def ss_base(year): return SS_2027 if year == 2027 else param("SS_Earnings_c", year)
def fica(wages, year):
    """Employee share: 6.2% up to the wage base, 1.45% on all wages, 0.9% above $200,000 (IRS Publication 15)."""
    return cents(.062 * min(wages, ss_base(year))), cents(.0145 * wages + .009 * max(0.0, wages - 200000))

# General Depreciation System, half-year convention, percentages. IRS Publication 946, Table A-1.
MACRS = {3: [33.33, 44.45, 14.81, 7.41], 5: [20, 32, 19.2, 11.52, 11.52, 5.76], 7: [14.29, 24.49, 17.49, 12.49, 8.93, 8.92, 8.93, 4.46], 10: [10, 18, 14.4, 11.52, 9.22, 7.37, 6.55, 6.55, 6.56, 6.55, 3.28], 15: [5, 9.5, 8.55, 7.7, 6.93, 6.23, 5.9, 5.9, 5.91, 5.9, 5.91, 5.9, 5.91, 5.9, 5.91, 2.95]}

def type_a(total, old=True):
    """2 CFR 200.518(b)(1): dollar threshold of Type A programs. `old`: fiscal years that began before October 1, 2024."""
    lo, top = (750000, 25e6) if old else (1000000, 34e6)
    return lo if total <= top else .03 * total if total <= 1e8 else 3e6 if total <= 1e9 else .003 * total if total <= 1e10 else 3e7 if total <= 2e10 else .0015 * total

# Gross income at which a return is due. IRS Publication 501 for 2025, Table 1 (under 65; one 65 or older; both).
FILE_2025 = {"single": (15750, 17750), "head of household": (23625, 25625), "married filing jointly": (31500, 33100, 34700), "married filing separately": (5, 5), "qualifying surviving spouse": (31500, 33100)}

def form_990(private, receipts, assets):
    """Which yearly return an exempt organization files. IRS chart "Form 990 series: which forms do exempt organizations file"."""
    return "990-PF" if private else "990-N" if receipts <= 50000 else "990-EZ" if receipts < 200000 and assets < 500000 else "990"

def published_examples(folder):
    """Compare the rules above with what the publishers print. folder holds the text (pdftotext -layout) of i1040tt, p15t, p946 and p501."""
    T = lambda n: open(os.path.join(folder, n + ".txt")).read(); out = []
    n = bad = 0                                     # 2026 Tax Table: tax on the middle of each $50 band, rounded to the dollar
    t = T("i1040tt"); t = t[:re.search(r"99,950\s+100,000[^\n]*", t).end()]      # the credit table that follows also has bands of $50
    for l in t.split("\n"):
        for m in re.finditer(r"(?<![\d,])(\d{1,3}(?:,\d{3})?)\s+(\d{1,3}(?:,\d{3})?)\s+(\d{1,3}(?:,\d{3})?)\s+(\d{1,3}(?:,\d{3})?)\s+(\d{1,3}(?:,\d{3})?)\s+(\d{1,3}(?:,\d{3})?)(?![\d,])", l):
            v = [int(x.replace(",", "")) for x in m.groups()]
            if v[1] - v[0] != 50 or v[0] < 3000 or v[1] > 100000: continue
            for s, p in zip(("single", "mjoint", "mseparate", "headhh"), v[2:]): n += 1; bad += abs(bracket_tax(v[0] + 25, schedule(2026, s)) - p) > .51
    out.append(("2026 Tax Table, cells", n, bad)); n = bad = 0
    per = None                                      # 2027 wage bracket tables: standard withholding on the middle of each band. The daily table is printed rounded down, the others to the nearest dollar
    for l in T("p15t").split("\n"):
        if m := re.search(r"(WEEKLY|BIWEEKLY|SEMIMONTHLY|MONTHLY|DAILY) Payroll Period", l): per = {"WEEKLY": 52, "BIWEEKLY": 26, "SEMIMONTHLY": 24, "MONTHLY": 12, "DAILY": 260}[m.group(1)]
        if re.search(r"^\s*(?:4\.|5\.) .*Method", l) or "2019 or Earlier" in l or "STANDARD Withholding Rate Schedules" in l: per = None
        v = [int(x.replace(",", "")) for x in re.findall(r"\$(\d[\d,]*)", l)]
        if not per or len(v) != 8 or not 0 < v[1] - v[0] <= 100: continue
        mid = (v[0] + v[1]) / 2 * per
        for s, p in (("married filing jointly", v[2]), ("head of household", v[4]), ("single or married filing separately", v[6])):
            x = bracket_tax(max(0, mid - (12900 if s == "married filing jointly" else 8600)), w4_sched(s)) / per; n += 1; bad += not -.01 < x - p < 1 if per == 260 else abs(x - p) > .51
    out.append(("2027 wage bracket tables, cells", n, bad))
    a1 = T("p946"); ok = [abs(10000 * MACRS[7][i] / 100 - v) < 1 for i, v in enumerate([1429, 2449, 1749, 1249, 893, 892, 893, 446])]; out.append(("Publication 946 example, office furniture, $10,000, 7-year: years", len(ok), ok.count(False)))
    t = a1[a1.index("Table A-1.    3-, 5-"):]; t = t[:t.index("Table A-2.")]; n = bad = 0    # every cell of Table A-1 (the 20-year column is not used)
    for l in t.split("\n"):
        v = re.findall(r"\d+\.\d+|\b\d+\b", l.replace("%", "")); y = int(v[0]) if v and v[0].isdigit() and 1 <= int(v[0]) <= 16 and all("." in x for x in v[1:]) else 0
        if y and len(v) > 1:
            for k, x in zip([c for c in (3, 5, 7, 10, 15) if len(MACRS[c]) >= y], v[1:]): n += 1; bad += abs(MACRS[k][y - 1] - float(x)) > .001
    out.append(("Publication 946 Table A-1, cells", n, bad))
    ok = [abs(sum(fica(1000, 2027)) - 76.5) < .001, ss_base(2027) - 2000 == 190300, ss_base(2026) == 184500, ss_base(2025) == 176100, abs(fica(225000, 2027)[1] - .0145 * 225000 - .009 * 25000) < .006]
    out.append(("Publication 15 (2027): $76.50 on $1,000; $190,300 of the base left after $2,000; bases of 2026 and 2025. IRS questions on Additional Medicare Tax, example 4: withheld on $25,000 of $225,000", len(ok), ok.count(False)))
    ok = [form_990(*x) == y for x, y in (((False, 50000, 9e6), "990-N"), ((False, 50001, 0), "990-EZ"), ((False, 199999, 499999), "990-EZ"), ((False, 200000, 0), "990"), ((False, 60000, 500000), "990"), ((True, 0, 0), "990-PF"))]; out.append(("IRS chart of the Form 990 series, limits of its four rows", len(ok), ok.count(False)))
    n = bad = 0                                     # the IRS's own filing requirement: 01 is Form 990 or 990-EZ, 02 is Form 990-N
    for x in rows("select ASSET_AMT a,INCOME_AMT g,FILING_REQ_CD c,FOUNDATION f from {irs-exempt-organizations} where GROUP_='0000' and TAX_PERIOD is not null and FILING_REQ_CD in ('01','02') and FOUNDATION not in ('02','03','04') and ASSET_AMT is not null and INCOME_AMT is not null"):
        if int(x["a"]) or int(x["g"]): n += 1; bad += (form_990(False, int(x["g"]), int(x["a"])) == "990-N") != (x["c"] == "02")
    out.append(("Form 990-N or a longer form, against the IRS filing requirement code", n, bad)); n = bad = 0
    for _, a, b, c in pairs():
        if a["is_low_risk_auditee"] in ("Yes", "No") and set(barred(b) + barred(c)) - {"late"}: n += 1; bad += a["is_low_risk_auditee"] == "Yes"
    out.append(("Low-risk status ruled out by an earlier audit, against the filed answer (the misses are filers' own answers)", n, bad))
    p5 = T("p501"); out.append(("Publication 501 Table 1 amounts printed", 9, sum(("$%s" % format(x, ",")) not in p5 for v in FILE_2025.values() for x in v if x > 5)))
    q = rows("select try_cast(total_amount_expended as double) t,try_cast(dollar_threshold as double) d,fy_start_date b from {fac-single-audits} where audit_type='single-audit'"); n = bad = 0
    for x in q:
        if x["t"] and x["d"] and x["d"] > 0 and x["b"] and x["t"] >= (750000 if x["b"] < "2024-10-01" else 1000000): n += 1; bad += abs(type_a(x["t"], x["b"] < "2024-10-01") - x["d"]) > 1
    out.append(("Type A threshold as filed in single audits (the misses are filers' own figures)", n, bad))
    return out

# ------------------------------------------------------------------ helpers for the families
F = lambda v: float(v) if v not in (None, "") else None
D8 = lambda s: dt.date.fromisoformat(s[:10])
iso = lambda s: s[:10] if s else ""      # date of the record that settles the answer
day = lambda s: "%s %d, %d" % (MON[s.month - 1], s.day, s.year)
BIZ = re.compile(r"\b(?:LLC|L\.L\.C|INC|INCORPORATED|CORP|CORPORATION|CO|COMPANY|LTD|LP|LLP|SERVICES?|SUPPLY|SUPPLIES|SYSTEMS?|SOLUTIONS|GROUP|ENTERPRISES?|INDUSTRIES|TECHNOLOG(?:Y|IES)|EQUIPMENT|PRODUCTS|ELECTRIC|CONSTRUCTION|CONTRACTORS?|INTERNATIONAL|AMERICA|USA|PRESS|STAPLES|ENTERGY|GRAINGER|COMMUNICATIONS|MEDICAL|PHARMACY|TRUCK|AUTO|PARTS|TIRES?|PAPER|WIRELESS|UNIFORMS?|ASSOCIATES|CONSULTING|ENGINEERING|ENGINEERS|PRINTING|RENTALS?|BANK|INSURANCE|UNIVERSITY|HARDWARE|LUMBER|MATERIALS|DISTRIBUTORS?|LABORATORIES)\b")
def firm(n):
    """A payee is named only when the name is plainly a business and holds no given name, not even in the name of a company."""
    return clean(n) if n and BIZ.search(n.upper()) and not person(n) else None
PERSON = re.compile(r"(?i)[\w.+-]+@[\w-]+\.\w{2,}|(?<!\d)\(?(?!8(?:00|33|44|55|66|77|88)\b)\d{3}\)?[-. /]{1,2}\d{3}[-. ]\d{4}(?!\d)|\battn\b|\battention\b|\bmark(?:ed)? for\b|\bc/o\s+[a-z]|\bcontact (?:person|name|is\b|:)|\b(?:per|by|for|to|with) (?:mr|ms|mrs|dr)\b|\brequested by\b|\bvendor contact|\bcall(?:ing)?\b[^|]{0,25}\b\d{3}-\d{4}\b")      # a line that carries a person's name, address or number is left out

# ------------------------------------------------------------------ private persons: a line that may name one, or that is about a payment to one, is left out
AID = re.compile(r"(?i)\btuition|\b(?:elevation|acquisition|demolition|demo|reconstruction|rehab(?:ilitation)?|repairs?|lifting|raising) (?:of|at|for) \d{3,5}\b|\b(?:fma|m?gp|hmgp|srl|swift current)\b[- ]*(?:sc )?\d|\d{3,5} (?:[nsew] )?[a-z ]{4,30}\bms ?-?\d\b|stipend|\bclaim(?:s|ants?)?\b|settle?ment|\brefund|\bwitness|\bjur(?:or|ors|y)\b|re-?imb|\bscholar|\bparticipants?\b|\btrainees?\b|\bstudents?\b|\bapprentice|\bclients?\b|\bpatients?\b|\binmates?\b|\bprisoners?\b|\bvictims?\b|\bdeceased\b|\bburial|\bfuneral|\bpauper|\bcremat|\bautops|\bindigent|\bbeneficiar|\brecipients?\b|\bgarnish|\bjudge?ments?\b|\bdamages\b|\bmileage\b|\bper diem\b|\btravel\b|\bairfare|\blodg|\bhonorari|\bentertainer|\brnt\b|\brent(?:al)? (?:for|payment|as+is?t|ast)|\brelocat|\bbuy-?out|\bhome-?owner|\bhousing (?:rehab|repair)|\bowner:|\bchild ?care\b|\bsupportive serv|\bwioa?\b|\bdeposition|\bsubpoena|\bcourt report|\binterpret|\bplaintiff|\bmed(?:ical)? ?rec|\bbail\b|\bpension|\bretire|\bpayment (?:for|to)\b|\b(?:paid|payable) to\b|\bfinger ?print|\bidentogo|\bbackground check|\bbkgrd|\bdrug (?:test|screen)|\bphysicals?\b|\bsane\b|\bevaluations?\b|psych|forensic|\bsanity\b|competenc|transcript|\batt(?:orne)?ys?\b|\bcoroner|\bexpert\b|\bcourt\b|\bcase (?:no|#|\d)|\b(?:dc|cr|jc|fm)-?\d\d-?\d{3}|\bcounsel|\btherap|\bhearing\b|\bbod(?:y|ies)\b|\brape\b|sexual|\bassault|\b[a-z]{2,} v(?:s|ersus)?\b\.? [a-z]{3,}|\b(?:mr|mrs|ms|miss|dr|rev|sgt|lt|capt|cpl|det|officer|judge|chief)\b\.? [a-z]{2,}|\b(?:dds|dmd|dvm|phd|lmt|lcsw|esq|cpa|md|m\.d)\b")
ADDRESS = re.compile(r"(?i)\b\d{2,5}\s+(?:[nsew]\.?\s+)?(?:[a-z'’]+\s+){1,3}(?:st|street|ave?|avenue|dr|drive|rd|road|blvd|ln|lane|ct|court|way|pl|place|cir|circle|pkwy|loop)\b|\bapt\b")
# A lawsuit (the lines carry a party's surname with a case or matter number), a housing case (a tenant's address and surname), a payee behind a payment app
CASE = re.compile(r"(?i)\d\d[-_ ]?(?:st|ve|sm|nw|ps|bb|ch|tr|gd|av|cm|lb|po)[-_ ]?(?:cv|cp|ud|lc|ro)[-_ ]?\d|\bcv[- _]?\d\d|\d\d?[-_: ]{0,2}cv\b|\bl\d\d ?- ?\d{5}|\b\d{4,6}[.-]\d{3,6}\b.*\b\d\d/\d\d\s*$|^[a-z]{2,3};|\d{2,5}[a-z0-9.]*(?:street|avenue|ave|blvd|place|drive|road|way|lane|court|terrace|st)[#,;.]|^(?:paypal|pypl|pp ?\*|venmo|cash ?app|zelle)")
# Given names that in these records are mostly months, places, goods or brands. They count as a name only beside a surname.
WORDS = set("""MAY JUNE JAN APRIL AUGUST JANUARY SEPTEMBER SUNDAY KIT BILL GRANT SEE SUMMER SPRING WINTER AUTUMN FLORIDA WILL LANE FOREST MIN MAX NUMBERS LONG DIA ROD MAC ADA ANGELES VAN ART ANGLE DIAMOND MARINE MANUAL STAR SUN KING ROYAL PAGE DOT DELL DELTA HILTON AVERY ECHO MAN VELVET CLAY SUNSHINE ALPHA PORTER PEARL CRYSTAL IVORY LAUREL ROSE WILLOW BELL WARD CARRY TINY CHERRY CHASE MAPLE CHINA SEASON GOLDEN YOUNG TEMPLE LAN PARIS DENVER HOUSTON DALLAS AUSTIN ORLANDO COLUMBUS LOAN MANY MAJOR JUNIOR LIBERTY AMERICA MARYLAND CAROLINA VIRGINIA GEORGIA CLEVELAND CHARLOTTE MARINA OLIVE NOBLE QUEEN LOVE SUNNY SIERRA CANDY EASTER BERRY GINGER SAGE HONEY VIOLET AMBER BLOSSOM FAIRY ELSE SON SONG SOON STERLING GENESIS HARMONY FAITH HOPE CHARITY SANDY STORMY VENICE VAL DEL SOL SANTA SAN ANTONIO DIEGO NOVA OMEGA ERA HERB IRISH GERMAN INDIA ASIA ISRAEL JERSEY SAVANNAH ALEXANDRIA RALEIGH FOSTER BROOK REED BEE RAVEN MOON GARNET JADE OPAL RUBY EMERALD CORAL TERRA MICA ISA NOLA CHANCE""".split())
MONTHS = set("JAN FEB MAR APR MAY JUN JUL AUG SEP SEPT OCT NOV DEC JANUARY FEBRUARY MARCH APRIL JUNE JULY AUGUST SEPTEMBER OCTOBER NOVEMBER DECEMBER".split())
# Words of the ledgers that are also surnames, but mean the thing here
THINGS = MONTHS | set("BATON ROUGE LOUISIANA AMERICAN SOUTHERN TRUNK MATE TONER CREEK HOSE TOW BRAKE CORP SPRAY MECH TOWELS TOWEL MOUNT BALL SENSOR PLAZA OAKS FAN VALLEY TEMP BAY SCREWS SCREW WASHER CAM POLE DRUM GROVE ELM BRASS POLO DRONE CORD PIN LEAK FLASH NAVY COIL BOLT BLADE BLADES FOUNTAIN BELTS CLAMP BREAKER FUSE RAIN MASK LASER WAX METRO ORD GAL OZ TIRE CART RAM ARCH HAMMERS MART FORD DODGE STAPLES AMAZON AMZN MKTP MKTPL XEROX KYOCERA WALMART LOWES GRAINGER SHERWIN TRANE ADOBE VERIZON HOMEDEPOT SAMS SAMSCLUB ATT NETWORKSOLUTIONS SUPERCENTER UPCHARGE CLUBBILL ASPHALTIC EXTERMINATION LITTER RECYCLE DVD VOIP LUBE TEXTILES GERMICIDES ELECTRICAL MAILROOM CLEANI".split())
_NAMES = []
def names():
    """Given names; surnames with their rank; words that the audit findings, the tax manuals and the rulings write in lower case; and those with the words of the city's commodity codes and of lines of many payees."""
    if not _NAMES:
        N = list(rows("select kind,name,rank::int as rank from {census-1990-names}")); given = {x["name"] for x in N if x["kind"] == "given" and len(x["name"]) > 2}; last = {x["name"]: x["rank"] for x in N if x["kind"] == "surname"}; q = "select w,count(distinct c) n from (select hash(%s) c,unnest(regexp_extract_all(%s,'%s')) w from {%s}) group by 1 having count(distinct c)>=%d"
        low = {x["w"].upper() for t, c in (("fac-audit-findings", "text"), ("hmrc-internal-manuals", "text"), ("irs-written-determinations", "text")) for x in rows(q % (c, c, r"\b[a-z]{2,}\b", t, 5))}
        trade = {x["w"] for t, c, e, n in (("la-checkbook-invoice-lines", "item_code_name", "item_code_name", 3), ("baton-rouge-checkbook", "vendor_name", "line_item_desc", 15)) for x in rows(q % (c, "upper(%s)" % e, "[A-Z]{2,}", t, n))}
        _NAMES.extend([given, last, low, low | THINGS | (given & WORDS) | {w for w in trade if w not in last and w not in given}])
    return _NAMES
def coded(n):
    """An invoice number that is a code. Some are words: the address of a house, or the name of a person."""
    return not re.search(r"[A-Za-z]{4,}", re.sub(r"(?i)invoice|[a-z]?inv[a-z]?", "", n or "")) and not re.search(r"(?i)\d\s+[a-z]{3,}\b", n or "")
def person(s, strict=False):
    """Why a line may name a private person, or None. Any given name is enough. strict: every word must also be a known ordinary word, so that no unlisted name gets through."""
    given, last, low, known = names(); s = s or ""
    if AID.search(s): return "payment to a person"
    if ADDRESS.search(s): return "address"
    if CASE.search(s): return "lawsuit, housing case or payment app"
    if (m := re.search(r"[-/:,;]\s*([A-Z]{3,})\W*$", s.upper())) and (m[1] in last or m[1] in given) and m[1] not in THINGS and (strict or m[1] not in known): return "a surname may stand at the end"
    common = lambda w: last.get(w, 10 ** 6) <= 5000 and w not in MONTHS or w in last and w not in known; rare = lambda w: len(w) > 2 and w in last and w not in known; odd = lambda w: len(w) > 2 and w not in known
    if len(only := re.findall(r"[A-Z]{3,}", s.upper())) == 1 and rare(only[0]): return "only a surname"
    for run in re.split(r"[^A-Za-z'’ .,/&()*-]+", s):
        W = [re.sub(r"['’]S$|['’]", "", w.upper()) for w in re.findall(r"[A-Za-z]+(?:['’][A-Za-z]+)?", run)]
        for i, w in enumerate(W):
            n = W[i + 1] if i + 1 < len(W) else ""; p = W[i - 1] if i else ""; n2 = W[i + 2] if len(n) == 1 and i + 2 < len(W) else n
            if w in given and w not in WORDS: return "given name"
            if (w in given or w in ("AL", "ED", "JO", "TY", "BO", "CJ", "DJ", "JJ", "TJ", "AJ")) and (common(n2) or rare(p)): return "word that is a given name, beside a surname"
            if len(w) == 1 and (common(n) if w != "A" else rare(n)) or common(w) and len(n) == 1 and n != "A": return "initial and surname"
            if rare(w) and (odd(n) or odd(p)): return "surname beside an unknown word"
            if odd(w) and w not in last and last.get(n2, 10 ** 6) <= 1000 and n2 not in THINGS and n2 not in WORDS: return "unknown word before a common surname"
            if rare(w) and p in ("FOR", "TO", "BY", "RE", "OF", "WITH", "FROM"): return "surname after for, to, by"
            if strict and odd(w): return "unknown word"
    return None
PAIR = re.compile(r"\b(?=([A-Z][a-z]{2,}|[A-Z]{3,}),?\s+(?:[A-Z]\.?\s+)?([A-Z][A-Za-z'’-]+))")
def named(t):
    """Does running text name a person? A given name (or a word unknown in lower case) with a capital, then a surname with a capital."""
    given, last, low, known = names()
    for a, b in PAIR.findall(t):
        a, b = a.upper(), re.sub(r"['’]S?$", "", b.upper())
        if a in given and a not in WORDS and (b in last or b not in low) or a in WORDS and a in given and b in last and b not in low and b not in THINGS: return True
    return False
def family_trust(n):
    """An organization that carries a private person's or a family's name: a given name, an initial beside a surname, or a trust or foundation of a family."""
    given, last, low, known = names(); W = [re.sub(r"['’]S$|['’]", "", w) for w in re.findall(r"[A-Z]+(?:['’][A-Z]+)?", (n or "").upper())]
    if any(w in given and w not in WORDS or w in ("FBO", "UW", "TUW", "UA", "TUA", "IRREV", "INTERV", "FAM", "FAMILY", "ESTATE", "DECEASED") for w in W) or likely_name(clean(n).title()): return True
    return any(len(a) == 1 and len(b) > 2 and b in last and b not in low or a in last and a not in known and b in ("TR", "TRUST", "MEMORIAL", "SCHOLARSHIP") or len(b) == 1 and len(a) > 2 and a in last and a not in known for a, b in zip(W, W[1:]))
def usd(c): return ("-" if c < 0 else "") + "${:,.2f}".format(abs(c) / 100)
def wrong_cents(r, c):
    """One clerical error in an amount in cents: a digit, two neighbouring digits, or a misplaced decimal point. Differs by $1 or more."""
    for _ in range(40):
        n = int(corrupt(r, abs(c))[0]) if r.random() < .85 else abs(c) + r.choice([-1, 1]) * r.choice([100, 1000, 10000])
        if n > 0 and abs(n - abs(c)) >= 100 and n != abs(c): return n
    return abs(c) + 1000

# ------------------------------------------------------------------ bookkeeping
BR = "https://data.brla.gov/Government/Open-Checkbook-BR/7qhq-wwsg"
OBJECTS = {"OFFICE SUPPLIES": 0, "ELECTRICITY & GAS": 0, "WATER/SEWER FEES": 0, "COMMUNICATIONS": 1, "WIRELESS COMMUNICATIONS": 1, "JANITORIAL/EXTERMINATION SRV": 2, "CLEANING/SANITATION SUPPLIES": 0, "REPAIR/MAINTENANCE-BUILDINGS": 0, "BUILDING MATERIALS": 0, "RENTALS-OFFICE EQUIPMENT": 0,
           "VEHICLE ACCESSORIES & PARTS": 3, "REPAIR/MAINTENANCE-MOTOR VEH": 3, "FOOD - HUMAN CONSUMPTION": 0, "WEARING APPAREL": 0, "MEDICINES/LABORATORY SUPPLIES": 0, "ADVERTISING-LEGAL/PUB NOTICES": 0, "LAUNDRY/OTHER SANITATION SRV": 2, "WASTE COLLECT/DISPOSAL/RECYCLE": 0, "REPAIR/MAINTENANCE-OFFICE EQP": 0,
           "REPAIR/MAINTENANCE-PLANT EQP": 4, "REPAIR/MAINTENANCE-COMM EQP": 0, "COMPUTER SOFTWARE/SUPPLIES": 0, "CONCRETE/AGGREGATE MATERIAL": 0, "LANDSCAPING SERVICES": 5, "LANDSCAPE MATERIALS": 5, "DUES & MEMBERSHIPS": 0, "CHEMICALS": 0, "GASOLINE/FUEL/OIL": 0, "MINOR APPARATUS & TOOLS": 4, "POSTAGE": 0, "SUBSCRIPTION SVCS MAPS/BKS/ETC": 0,
           "AUDITING & ACCOUNTING SERVICES": 0, "TRAFFIC SIGNAL MATERIAL": 6, "TRAFFIC & STREET SIGN MATERIAL": 6, "RECREATIONAL SUPPLIES": 0, "PUBLIC SAFETY SUPPLIES": 0, "TRAINING MATERIALS & SUPPLIES": 0, "RADIO/COMMUNICATION SUPPLIES": 1, "REPAIR/MAINTENANCE-STR/ROADS": 0, "RENTALS-MACHINERY EQUIPMENT": 0, "RENTALS-BUILDINGS": 0, "FOOD - ANIMAL FEED": 0, "PRINTING": 0, "MOTOR VEHICLES": 0, "COMPUTER HARDWARE": 0}
NOISE = re.compile(r"(?i)\b(?:x{3,}\w*|acct|account|cust(?:omer)?|payer|inv(?:oice)?|order|ord|no|num(?:ber)?|stock|ref|date|for|the|and|of|to|per|bill|misc|supplies|service|services|unit|item|po|id|jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec|january|february|march|april|june|july|august|september|october|november|december)\b")
def telling(d): return len(re.findall(r"[A-Za-z]{4,}", NOISE.sub(" ", d or "")))
def br_line(x, v, fund=True): return ("Fund: %s\n" % x["fund"] if fund else "") + "Department: %s, %s\nInvoice line: %s\n%sAmount: %s\nInvoice date: %s" % (x["department"], x["division"], clean(x["line_item_desc"]), "Vendor: %s\n" % v if v else "", money(x["line_item_amount"], 2), day(D8(x["invoice_date"])))

@family("payment_account_code", "bookkeeping-ledgers", "choice", "publisher_field", "match", "To which expense account did the city charge this invoice line?", {}, "The object account in the city's own ledger. The wrong options are other accounts of the same ledger, leaving out accounts that overlap with the right one.", ["baton-rouge-checkbook"], decision="Code a supplier invoice to the right expense account")
def _():
    names = sorted(OBJECTS); seen = Counter()
    for x in rows("select * from {baton-rouge-checkbook} where line_item_amount::double>0 and invoice_date is not null order by check_number,invoice_number,line_number,line_item_desc,line_item_amount"):
        o = x["object_desc"]; v = firm(x["vendor_name"])
        if o not in OBJECTS or telling(x["line_item_desc"]) < (1 if v else 2) or PERSON.search(x["line_item_desc"]) or person(x["line_item_desc"], True): continue
        k = (x["vendor_name"], o, re.sub(r"[^A-Z]", "", x["line_item_desc"].upper())[:24]); seen[k] += 1; seen[k[:2]] += 1
        if seen[k] > 2 or seen[k[:2]] > 60: continue
        r = rng("pac", x["check_number"], x["invoice_number"], x["line_number"], x["line_item_desc"]); g = OBJECTS[o]
        pool = [n for n in names if n != o and not (g and OBJECTS[n] == g)]; near = [n for n in pool if n.split("-")[0].split(" ")[0] == o.split("-")[0].split(" ")[0]]
        w = r.sample(near, min(2, len(near))); w += r.sample([n for n in pool if n not in w], 4 - len(w)); opt, l = lettered(r, o, w)
        yield Cand(x["vendor_name"], br_line(x, v), l, opt, x["check_number"], BR, {"object": x["object"], "object_desc": o}, date=iso(x["check_date"]))

@family("capital_or_operating", "bookkeeping-ledgers", "noul", "publisher_field", "classify", "Did the city charge this invoice line to a capital outlay account (buildings, infrastructure, vehicles, equipment) rather than to an operating expense account?", YN, "The object account in the city's own ledger: accounts 652000 to 654999 are capital outlay; the operating accounts used here are supplies, repairs, rentals and contracted services (631000 to 632999, 634000, 641000 to 643999, 646000 and 647000). Low-value equipment that the city only tracks (636000) is left out. The name of the fund is left out, because it often says capital projects.", ["baton-rouge-checkbook"], cap=16000, decision="Decide whether a purchase is capitalised or expensed")
def _():
    seen = Counter(); op = ("631", "632", "634", "641", "642", "643", "646", "647"); skip = {"UTILITY & RENT ASSISTANCE", "ASSISTANCE TO SUB RECIPIENTS", "RELOCATION ASSISTANCE PAYMENTS", "TRAVEL & TRAINING", "MILEAGE REIMBURSEMENT", "WIOA- SUPPORTIVE SERVICES"}
    for x in rows("select * from {baton-rouge-checkbook} where line_item_amount::double>=250 and invoice_date is not null order by check_number,invoice_number,line_number,line_item_desc,line_item_amount"):
        o = x["object"] or ""; cap = "652000" <= o < "655000"; v = firm(x["vendor_name"])
        if not cap and (o[:3] not in op or x["object_desc"] in skip) or telling(x["line_item_desc"]) < 2 or PERSON.search(x["line_item_desc"]) or person(x["line_item_desc"], True): continue
        k = (x["vendor_name"], cap, re.sub(r"[^A-Z]", "", x["line_item_desc"].upper())[:24]); seen[k] += 1; seen[k[:2]] += 1
        if seen[k] > 2 or seen[k[:2]] > 80: continue
        yield Cand(x["vendor_name"], br_line(x, v, False), "yes" if cap else "no", None, x["check_number"], BR, {"object": o, "object_desc": x["object_desc"]}, date=iso(x["check_date"]))

@family("journal_entry_account", "bookkeeping-ledgers", "choice", "publisher_field", "match", "Which account belongs in the blank of this journal entry?", {}, "The account in the US Standard General Ledger's published entry for the transaction. The wrong options are accounts that the same guide uses on the same side of other entries.", ["treasury-ussgl-transactions"], decision="Post a transaction to the right general ledger account")
def _():
    T = [dict(x, entries=json.loads(x["entries"])) for x in rows("select * from {treasury-ussgl-transactions} order by code")]; use = defaultdict(Counter)
    name = lambda e: "%s %s" % (e["account"], clean(e["title"]))
    for x in T:
        for e in x["entries"]: use[e["kind"], e["side"]][name(e)] += 1
    for x in T:
        for kind in ("proprietary", "budgetary"):
            E = [e for e in x["entries"] if e["kind"] == kind]
            if not (2 <= len(E) <= 9 and len({e["side"] for e in E}) == 2): continue
            for i, e in enumerate(E):
                r = rng("jea", x["code"], kind, i); here = {name(z) for z in x["entries"]}; pool = [n for n in sorted(use[kind, e["side"]]) if n not in here]
                near = [n for n in pool if n[:2] == e["account"][:2]]; mid = [n for n in pool if n[0] == e["account"][0] and n not in near]; w = r.sample(near, min(2, len(near))); w += r.sample(mid, min(4 - len(w), len(mid))); rest = [n for n in pool if n not in w]; w += r.sample(rest, 4 - len(w)); opt, l = lettered(r, name(e), w)
                s = "\n".join("%s  %s" % (z["side"].capitalize(), "________" if j == i else name(z)) for j, z in enumerate(E)); c = re.split(r"Reference:", x["comment"])[0].replace("Comment:", "").strip()
                yield Cand(x["code"], "US federal agency, %s entry.\nTransaction: %s%s\n\n%s" % (kind, x["text"], "\nNote: " + clean(c, 500) if len(c) > 20 else "", s), l, opt, x["code"], "https://tfx.treasury.gov/tfm/supplements/ussgl/ussgl-part-1", {"transaction": x["code"], "entry": kind, "side": e["side"], "account": name(e)})

# ------------------------------------------------------------------ payables and receivables
@family("po_invoice_mismatch", "payables-receivables", "choice", "injected_error", "verify", "Compare the supplier's invoice with the purchase order. What is wrong with the invoice?",
        {"match": "Nothing: it agrees with the order", "quantity": "A quantity differs from the order", "price": "A unit price differs from the order", "item": "An item billed was not ordered", "extension": "A line total is not quantity times unit price"},
        "The orders are real. Code wrote the invoice from the order and, in four of five cases, changed one thing; the evidence records which.", ["baton-rouge-purchase-orders"], decision="Match an invoice to its purchase order before paying it")
def _():
    P = defaultdict(list); url = "https://data.brla.gov/Government/Legacy-Purchase-Orders/54bn-2sqf"
    for x in rows("select * from {baton-rouge-purchase-orders} order by po_num,try_cast(dt_seq as int),dt_stock_desc,dt_unit_cost"):
        q, u, t = F(x["dt_qty_ord"]), F(x["dt_unit_cost"]), F(x["dt_tot_cost"]); d = clean(re.sub(r"\*{3,}", " ", x["dt_stock_desc"] or ""), 90)
        if q and u and t and q > 0 and abs(q * u - t) < .006 and round(u, 2) == u and len(re.findall("[A-Za-z]{3,}", d)) > 1 and not re.search(r"(?i)change order|contact", x["dt_stock_desc"]) and not PERSON.search(x["dt_stock_desc"]) and not person(d): P[x["po_num"]].append({"d": d, "q": q, "u": u, "unit": (x["dt_um_desc"] or "EACH").lower(), "dept": x["dept_desc"], "date": x["po_in_date"], "v": x["vend_name_1"]})
    D = defaultdict(list)
    for k in sorted(P):
        for z in P[k]: D[z["dept"]].append(z)
    n0 = lambda q: num(q, 0 if q == int(q) else 2)
    for k in sorted(P):
        L = P[k][:6]
        if len({z["d"] for z in L}) < len(L): continue
        if len(L) == 1 and L[0]["q"] < 2: continue
        for rep in range(4 if len(L) > 1 else 1):
            r = rng("poi", k, rep); kind = r.choice(["match", "quantity", "price", "item", "extension"]); I = [dict(z, t=round(z["q"] * z["u"], 2)) for z in L]; r.shuffle(I); z = r.choice(I); ev = {"kind": kind}
            if kind == "quantity":
                n = z["q"] + r.choice([1, 2, 5, 10, 12]) if r.random() < .5 or z["q"] < 2 else max(1, z["q"] - r.choice([1, 2, 3])); n = n if n != z["q"] else z["q"] + 1
                ev.update(line=z["d"], ordered=z["q"], billed=n); z["q"] = n; z["t"] = round(n * z["u"], 2)
            elif kind == "price":
                n = wrong_cents(r, round(z["u"] * 100)) / 100 if r.random() < .5 else round(z["u"] * r.choice([1.03, 1.05, 1.08, 1.1, 1.15, .95]), 2)
                if n == z["u"]: n = round(n + 1, 2)
                ev.update(line=z["d"], ordered=z["u"], billed=n); z["u"] = n; z["t"] = round(z["q"] * n, 2)
            elif kind == "item":
                c = [y for y in r.sample(D[z["dept"]], min(12, len(D[z["dept"]]))) if y["d"] not in {i["d"] for i in L}]
                if not c: continue
                ev.update(line=z["d"], billed=c[0]["d"]); z["d"] = c[0]["d"]
            elif kind == "extension": n = wrong_cents(r, round(z["t"] * 100)) / 100; ev.update(line=z["d"], right=z["t"], billed=n); z["t"] = n
            s = "PURCHASE ORDER %s, %s\n" % (k, L[0]["dept"]) + "\n".join("%d. %s | %s %s at %s" % (i, y["d"], n0(y["q"]), y["unit"], money(y["u"], 2)) for i, y in enumerate(L, 1)) + "\n\nINVOICE for order %s\n" % k + "\n".join("- %s | qty %s | unit price %s | %s" % (y["d"].lower(), n0(y["q"]), money(y["u"], 2), money(y["t"], 2)) for y in I) + "\nTotal %s" % money(sum(y["t"] for y in I), 2)
            yield Cand(k, s, kind, None, k, url, ev, date=iso(L[0]["date"]))

@family("duplicate_payment", "payables-receivables", "noul", "injected_error", "verify", "Was one invoice paid twice in this list? Two invoices for the same amount are not a duplicate.", YN, "Real payments to one supplier, with no invoice number that repeats. Code added one row to every list: either a second payment of an invoice in the list, its number written a little differently, or a further invoice for the same amount with its own number and date. The evidence records which.", ["baton-rouge-checkbook"], decision="Stop a duplicate supplier payment")
def _():
    V = defaultdict(dict); norm = lambda s: re.sub(r"[^A-Z0-9]", "", s.upper()).lstrip("0")
    for x in rows("select vendor_name,invoice_number,invoice_date,check_date,check_number,sum(line_item_amount::double) amt from {baton-rouge-checkbook} where invoice_number is not null and invoice_date is not null and check_date is not null group by all having amt>20 order by all"):
        if firm(x["vendor_name"]) and coded(x["invoice_number"]) and re.search(r"\d{3}", x["invoice_number"]) and "XX" not in x["invoice_number"].upper() and len(x["invoice_number"]) <= 16: V[x["vendor_name"]].setdefault(norm(x["invoice_number"]), []).append(x)
    for v in sorted(V):
        L = sorted((z[0] for z in V[v].values() if len(z) == 1), key=lambda x: (x["invoice_date"], x["invoice_number"]))
        for i in range(0, min(len(L) - 6, 480), 8):
            r = rng("dup", v, i); W = [dict(x) for x in L[i:i + r.randint(6, 9)]]; on = max(iso(y["check_date"]) for y in W); dup = r.random() < .5; b = r.choice(W); n = b["invoice_number"]; x = dict(b)
            pay = D8(b["check_date"]) + dt.timedelta(r.randint(6, 45)); x["check_date"] = pay.isoformat()
            if dup:
                f = [n]
                if re.search(r"[-/ .]", n): f += [re.sub(r"[-/ .]", "", n)] * 2
                elif len(n) > 5: f += [n[:-3] + "-" + n[-3:]]
                f += ["0" + n, "INV" + n if n[0].isdigit() else re.sub(r"^[A-Za-z]+[- ]?", "", n) or n]; x["invoice_number"] = r.choice(f)
            else:
                m = list(re.finditer(r"\d+", n))[-1]; d = m.group(); y = str(int(d) + r.choice([1, 2, 3, 7, 10, 11, 23, 40, 118])).zfill(len(d)); x["invoice_number"] = n[:m.start()] + y + n[m.end():]
                if norm(x["invoice_number"]) in V[v]: continue
                x["invoice_date"] = min(pay, D8(b["invoice_date"]) + dt.timedelta(r.randint(3, 30))).isoformat()
            W.append(x); W.sort(key=lambda x: (x["check_date"], x["invoice_number"]))
            s = "Payments to %s\nInvoice number | invoice date | paid | amount\n" % firm(v) + "\n".join("%s | %s | %s | %s" % (y["invoice_number"], y["invoice_date"][:10], y["check_date"][:10], money(y["amt"], 2)) for y in W)
            yield Cand(v, s, "yes" if dup else "no", None, b["check_number"], BR, {"row_added": x["invoice_number"], "copied_from": n, "amount": round(b["amt"], 2), "second_payment": dup}, date=on)

@family("split_purchase", "payables-receivables", "noul", "arithmetic", "compute", "The card policy sets the single-purchase limit shown. A split purchase is two or more purchases by one division from the same merchant on the same day, each at or under the limit, that together exceed it. Does this list hold a split purchase?", YN, "Computed by code from the rows shown, under the rule in the question. The purchases are real; the limit is set by code for each list and is not the state's own.", ["delaware-card-transactions"], numeric=True, cap=16000, decision="Review purchasing card activity for split purchases")
def _():
    W = defaultdict(list); url = "https://data.delaware.gov/Government-and-Finance/State-Employee-Credit-Card-Transactions/nurt-5rqw"
    for x in rows("select dept_name,div_name,merchant,cat_descr,trans_dt,merchandise_amt::double a from {delaware-card-transactions} where merchandise_amt::double>=20 and merchant is not null and div_name is not null and trans_dt is not null order by all"):
        if person(x["merchant"]): continue
        W[x["dept_name"], x["div_name"], D8(x["trans_dt"]).strftime("%G-%V")].append((x["trans_dt"][:10], clean(re.sub(r"\*\S+|\d{5,}", "", x["merchant"])), round(100 * x["a"])))
    for k in sorted(W):
        L = W[k]; r = rng("split", k)
        if not 6 <= len(L) <= 60: continue
        g = defaultdict(list)
        for d, m, a in L: g[d, m].append(a)
        multi = sorted(z for z in g if len(g[z]) > 1)
        if not multi: continue
        t = r.choice(multi); keep = [(t[0], t[1], a) for a in g[t]][:4]; rest = [z for z in L if (z[0], z[1]) != t]; r.shuffle(rest); T = keep + rest[:max(3, r.randint(7, 12) - len(keep))]; s = Counter()
        for d, m, a in T: s[d, m] += a
        lims = [z * 100 for z in (100, 150, 200, 250, 300, 400, 500, 750, 1000, 1500, 2000, 2500, 3000, 5000, 10000)]
        under = lambda z, q: [a for d, m, a in T if (d, m) == z and a <= q]; split = lambda z, q: len(under(z, q)) > 1 and sum(under(z, q)) > q; hit = lambda q: any(split(z, q) for z in s)
        near = sorted(lims, key=lambda q: abs(q - s[t[0], t[1]]))[:4]; y = [q for q in near if hit(q)]; n = [q for q in near if not hit(q)]; want = r.random() < .5; c = (y if want else n) or y or n; q = r.choice(c); T.sort()
        why = [z for z in sorted(s) if split(z, q)]
        yield Cand("%s %s" % k[:2], "%s, %s\nSingle-purchase limit: %s\nDate | merchant | amount\n" % (k[0], k[1], money(q / 100)) + "\n".join("%s | %s | %s" % (d, m, usd(a)) for d, m, a in T), "yes" if hit(q) else "no", None, "%s %s %s" % k, url, {"limit": q / 100, "split": [[z[0], z[1], sum(under(z, q)) / 100] for z in why], "largest_same_day_sum": max(s[z] for z in s) / 100}, date=T[-1][0])

CARD = {      # answer -> its text and the network's categories that it joins
    "meals": ("Restaurants and fast food", "Eating Places Restaurants|Fast Food Restaurants"), "lodging": ("Hotels and lodging", "Lodging"), "groceries": ("Grocery stores and supermarkets", "Grocery Stores Supermarkets"),
    "office": ("Stationery, office supplies and printing paper", "Stationery-Office Supplies-Printing Writing Pap|Office School Supply And Stationery Stores"), "auto": ("Automotive parts, tires and repair shops", "Automotive Parts Accessories Stores|Automotive Service Shops|Automotive Tire Stores|Motor Vehicle Supplies And New Parts"),
    "dealer": ("Car and truck dealers", "Auto Truck Dlrs-Sales Svc Reprs Prts Leasing"), "fuel": ("Fuel and service stations", "Fuel Dispenser Automated|Service Stations With Or Without Ancillary Service"), "parking": ("Parking lots and garages", "Automobile Parking Lots And Garages"),
    "airline": ("Airlines", "Airline"), "travel": ("Travel agencies, trains, buses and taxis", "Travel"), "car_rental": ("Car rental", "Car Rental"), "courier": ("Courier, freight and postal services", "Courier Svc-Air Ground Freight Forwarders|Postal Services-Government Only"),
    "software": ("Computers, software and online services", "Computers Computer Peripheral Equipment Software|Computer Software Stores|Computer Network-Information Services|Comp Programing Data Prcsng Intgrtd Sys Dsgn Srvs"), "telecom": ("Telephone, internet and cable television", "Telecommunication Equipment Incl Telephone Sales|Telecom Incl Prepaid-Recurring Phone Svcs|Cable Satellite Other Pay Television Radio Svcs"),
    "utilities": ("Utilities: electricity, gas, heating oil, sanitary and water", "Utlts-Elctrc Gas Heating Oil Sanitary Water"), "education": ("Schools, colleges and training", "Schools Educational Svc-Not Elsewhere Classified|Colleges Univ Pro Schools Junior Colleges|Schools Trade And Vocational|Schools Elementary And Secondary"),
    "membership": ("Charities and membership organizations", "Organizations Charitable And Social Services|Organizations Membership-Not Elsewhere Classified|Associations-Civic Social And Fraternal"), "government": ("Government services", "Government Services-Not Elsewhere Classified"),
    "medical": ("Medical, dental and laboratory supplies", "Dental-Lab-Med-Ophthalmic Hosp Equip Supplies"), "health": ("Doctors, dentists and other health practitioners", "Health Practitioners Medical Srvcs-Not Elsewhere|Doctors Not Elsewhere Classified|Dentists Orthodontists|Optometrists Ophthalmologists"), "pharmacy": ("Drug stores and pharmacies", "Drug Stores Pharmacies"),
    "trades": ("Electrical, plumbing and heating supplies", "Electrical Parts And Equipment|Plumbing And Heating Equipment"), "building": ("Hardware, lumber and building materials", "Hardware Stores|Hardware Equipment And Supplies|Construction Materials Not Elsewhere Classified|Building Materials Lumber Stores|Home Supply Warehouse Stores"),
    "rental": ("Equipment and tool rental", "Equipment RentalLeasing Svs Furnture-Tool Rental"), "furniture": ("Furniture", "Equip Furniture Home Furnshngs Strs Excpt Appl|Office And Commercial Furniture"), "garden": ("Garden supplies, landscaping and florists", "Lawn And Garden Supply Stores|Florists|Landscaping And Horticultural Services|Florist Supplies Nursery Stock Flowers"),
    "animals": ("Pet shops and veterinary services", "Pet Shops - Pet Foods And Supplies|Veterinary Services"), "clothing": ("Clothing, shoes and uniforms", "Mens And Womens Clothing Stores|Family Clothing Stores|Mens-Womens-Childrens Uniforms-Commercial Cloth|Accessory And Apparel Stores-Miscellaneous|Shoe Stores|Sports Apparel Riding Apparel Stores|Womens Ready To Wear Stores|Mens And Boys Clothing And Accessories Stores"),
    "sports": ("Sporting goods", "Sporting Goods Stores"), "toys": ("Toys, games, hobby and craft shops", "Game Toy And Hobby Shops|Artist Supply Stores Craft Shops"), "music": ("Musical instruments and sheet music", "Music Stores-Instruments Pianos Sheet Music"), "books": ("Books, newspapers and magazines", "Books Periodicals And Newspapers|News Dealers And Newsstands"),
    "printing": ("Printing, copying and publishing", "Miscellaneous Publishing And Printing|Quick Copy Reproduction And Blueprinting Services"), "advertising": ("Advertising", "Advertising Services"), "events": ("Tickets, shows, attractions and recreation", "Theatrical ProducersExcl Motion Pix Ticket Agncy|Tourist Attractions And Exhibits|Amusement Parks Carnivals Circus Fortune Tellers|Recreation Services Not Elsewhere Classified"),
    "insurance": ("Insurance", "Insurance Sales Underwriting And Premiums"), "general": ("Discount, department and variety stores, and wholesale clubs", "Discount Stores|Department Stores|Variety Stores|Wholesale Clubs")}
@family("card_merchant_category", "payables-receivables", "choice", "publisher_field", "classify", "What kind of merchant did the card network record for this purchase?", {k: v[0] for k, v in CARD.items()}, "The merchant category description in the state's card data, which comes from the card network. Categories that describe the same trade are joined, and vague ones ('not elsewhere classified' goods and services, direct marketing) are left out, as are purchases on Amazon and through a web shop service.", ["delaware-card-transactions"], cap=20000, decision="Categorise a card transaction for the expense ledger")
def _():
    m = {c: k for k, v in CARD.items() for c in v[1].split("|")}; seen = Counter()
    for x in rows("select dept_name,div_name,merchant,cat_descr,any_value(trans_dt order by trans_dt) trans_dt,any_value(merchandise_amt order by trans_dt,merchandise_amt) a,count(*) n from {delaware-card-transactions} where merchandise_amt::double>0 group by 1,2,3,4 order by 1,2,3,4"):
        n = clean(re.sub(r"\d{5,}", "", x["merchant"] or "")); k = m.get(x["cat_descr"]); u = n.upper(); b = re.sub(r"[^A-Z]", "", " ".join(w for w in re.split(r"[\s*#]+", u.split("*", 1)[-1] if re.match(r"SQ ?\*|TST|PAYPAL|IN ?\*|FSP ?\*|PY ?\*", u) else u) if not re.search(r"\d", w)))[:12]      # one merchant, whatever its order or shop number
        if not k or len(b) < 5 or re.search(r"AMZN|AMAZON|AMZ\*|INTERNAL TRANS|FRAUD|^SP ", u) or person(x["merchant"]): continue
        seen[b] += 1
        if seen[b] <= 3: yield Cand(b, "Merchant: %s\nAmount: %s\nDate: %s\nCardholder's office: %s, %s" % (n, money(x["a"], 2), day(D8(x["trans_dt"])), x["dept_name"], x["div_name"]), k, None, n, "https://data.delaware.gov/Government-and-Finance/State-Employee-Credit-Card-Transactions/nurt-5rqw", {"cat_descr": x["cat_descr"], "purchases_like_this": x["n"]}, date=iso(x["trans_dt"]))

@family("payment_application", "payables-receivables", "choice", "publisher_field", "compute", "The supplier's open vouchers are listed. Which of them does this one payment settle in full?", {}, "The vouchers that the city's record lists under the payment number; they add up to the payment to the cent. The other vouchers were settled by other payments to the same supplier. Every wrong option adds up to a different amount.", ["kansas-city-vendor-payments"], numeric=True, decision="Apply a payment to the invoices it covers")
def _():
    P = defaultdict(Counter); info = {}; V = defaultdict(list)
    part, whole = ["case when payment_date<'2017' then %s else %s end" % z for z in (("sum_amount", "payment_amount"), ("payment_amount", "sum_amount"))]      # the two amounts change places in the files of 2025 and 2026
    for x in rows("select vendor_name,payment_no,payment_date,(" + whole + ")::double p,voucher,sum(round(100*(" + part + ")::double)::bigint)::bigint c,min(fund_descr) fund from {kansas-city-vendor-payments} where voucher is not null group by all order by all"): k = x["payment_date"][:4] + " " + x["payment_no"]; P[k][x["voucher"]] += int(x["c"]); info[k] = (x["vendor_name"], x["payment_date"], round(100 * x["p"]))
    for k in sorted(P):
        if sum(P[k].values()) == info[k][2] and all(c > 0 for c in P[k].values()) and len(P[k]) <= 5: V[info[k][0]].append(k)
    for v in sorted(V):
        if not firm(v): continue
        for k in V[v][:150]:
            own = sorted(P[k])
            if len(own) == 1 and h("app", k) % 4: continue      # most payments settle one voucher, which is a look-up: a quarter of them is enough
            r = rng("app", k); others = [(o, c) for q in V[v] if q != k and abs((D8(info[q][1]) - D8(info[k][1])).days) <= 75 for o, c in sorted(P[q].items()) if o not in P[k]]
            if len({o for o, _ in others}) < 2: continue
            pay = info[k][2]; r.shuffle(others); L = {o: P[k][o] for o in own}
            for o, c in others:
                if len(L) >= max(5, len(own) + 2): break
                L[o] = c
            names = sorted(L); sets = [tuple(z for j, z in enumerate(names) if b >> j & 1) for b in range(1, 1 << len(names))]; good = [z for z in sets if sum(L[o] for o in z) == pay]
            if good != [tuple(own)] or len(names) < 3: continue
            w = sorted((z for z in sets if z != tuple(own) and abs(len(z) - len(own)) <= 1), key=lambda z: (abs(sum(L[o] for o in z) - pay), z))[:9]; w = w[:2] + r.sample(w[2:], min(2, len(w) - 2)); f = lambda z: ", ".join(z)
            if len(w) < 3: continue
            opt, l = lettered(r, f(own), [f(z) for z in w])
            yield Cand(v, "Payment %s to %s on %s: %s\n\nOpen vouchers\n" % (k[5:], firm(v), day(D8(info[k][1])), usd(pay)) + "\n".join("%s | %s" % (o, usd(L[o])) for o in names), l, opt, k, "https://data.kcmo.org/Finance/Vendor-Payments-Calendar-Year-%s/%s" % (k[:4], KC[k[:4]]), {"payment_no": k[5:], "vouchers": own, "amount": pay / 100}, date=iso(info[k][1]))

LA = "https://controllerdata.lacity.org/Purchasing/Checkbook-L-A-Data/pggv-e4fn"
def la_item(x): a, b = clean(x["detailed_item_description"], 90), clean(x["item_code_name"] or ""); return a.capitalize() + (" (%s)" % b.lower() if b and b.lower() not in a.lower() else "")
@family("invoice_line_check", "payables-receivables", "noul", "injected_error", "compute", "Is this invoice line worked out correctly? Quantity times unit price, plus sales tax at the rate shown, less any discount, must give the amount charged, to the cent.", YN, "Invoice lines whose published figures agree to the cent. In half of them code changed one figure; the evidence records which.", ["la-checkbook-invoice-lines"], numeric=True, cap=20000, decision="Check the arithmetic of a supplier invoice")
def _():
    seen = Counter()
    for x in rows("select * from {la-checkbook-invoice-lines} where department_name!='CITY ATTORNEY' and quantity::double>0 and unit_price::double>0 and quantity::double!=1 and dollar_amount::double>5 order by inv_num,inv_line,inv_dist_line,transaction_id,dollar_amount"):
        q, u, a, t, d, p = [F(x[c]) or 0 for c in ("quantity", "unit_price", "dollar_amount", "sales_tax", "discount", "sales_tax_percent")]; b = round(q * u, 2)
        if abs(b + t - d - a) > .0051 or abs(b * p / 100 - t) > .0051 and abs((b - d) * p / 100 - t) > .0051 or d < 0 or t < 0 or not firm(x["vendor_name"]) or PERSON.search(x["detailed_item_description"] or "") or person(x["detailed_item_description"]) or person(x["item_code_name"]) or not coded(x["inv_num"]): continue
        k = (x["vendor_name"], x["detailed_item_description"]); seen[k] += 1
        if seen[k] > 3 or h("la", x["inv_num"], x["inv_line"], x["inv_dist_line"]) % 2: continue
        r = rng("ilc", x["inv_num"], x["inv_line"], x["inv_dist_line"]); bad = r.random() < .5; V = {"quantity": q, "unit price": u, "sales tax": t, "amount charged": a}; ev = {"published": "agrees"}
        if bad:
            i = r.choice([z for z in V if V[z] >= (2 if z == "quantity" else .5)]); o = V[i]; c = round(o * 100); z = str(c)
            if i == "quantity": n = o + r.choice([-1, 1]) * max(1, round(o * r.choice([.02, .05, .08, .1]))); n = n if n > 0 else o + 1
            else: L = [int(z[:j] + e + z[j + 1:]) for j in range(len(z)) for e in "0123456789" if e != z[j]] + [int(z[:j] + z[j + 1] + z[j] + z[j + 2:]) for j in range(len(z) - 1)]; L = [n for n in L if 0 < abs(n - c) <= .12 * c and abs(n - c) >= 5]; n = r.choice(L) / 100 if L else None
            if not n or i == "unit price" and abs(q * (n - o)) < .05: continue
            V[i] = n; ev = {"changed": i, "published": o, "shown": n}
        n0 = lambda v: num(v, 0) if v == int(v) else ("%.4f" % v).rstrip("0"); pr = lambda v: money(v, 2) if round(v, 2) == v else "$" + ("%.6f" % v).rstrip("0")
        yield Cand(x["inv_num"], "Item: %s\nQuantity: %s\nUnit price: %s\nSales tax rate: %g%%\nSales tax: %s\nDiscount: %s\nAmount charged: %s" % (la_item(x), n0(V["quantity"]), pr(V["unit price"]), p, money(V["sales tax"], 2), money(d, 2), money(V["amount charged"], 2)), "no" if bad else "yes", None, "%s line %s" % (x["inv_num"], x["inv_line"]), LA, ev, date=iso(x["transaction_date"]))

def la_invoices():
    """One line of each invoice, the largest. A fixed order, so that a build repeats."""
    return (x for x in rows("select * from (select *,row_number() over (partition by inv_num,vendor_name order by dollar_amount::double desc,inv_line,inv_dist_line,transaction_id,detailed_item_description) k,sum(dollar_amount::double) over (partition by inv_num,vendor_name) total from {la-checkbook-invoice-lines} where department_name!='CITY ATTORNEY' and inv_num is not null and inv_date is not null and invoice_due_date>=inv_date and transaction_date is not null and dollar_amount::double>0) where k=1 order by inv_num,vendor_name") if coded(x["inv_num"]) and not PERSON.search(x["detailed_item_description"] or "") and not any(person(x[c]) for c in ("detailed_item_description", "item_code_name", "account_name", "fund_name")))      # an account can carry the name of a lawsuit
@family("invoice_paid_late", "payables-receivables", "noul", "later_record", "forecast", "Did the city pay this invoice after its due date?", YN, "The payment date in the city's own checkbook, dated after the invoice. The date itself is not shown.", ["la-checkbook-invoice-lines"], cap=16000, balance=1.0, decision="Flag invoices that are likely to be paid late")
def _():
    last = D8(next(iter(rows("select max(transaction_date) d from {la-checkbook-invoice-lines}")))["d"])
    for x in la_invoices():
        i, d, p = D8(x["inv_date"]), D8(x["invoice_due_date"]), D8(x["transaction_date"])
        if not 5 <= (d - i).days <= 120 or p < i or i < D8(LA_FROM) or (last - d).days < 90: continue      # near the ends of the record the dates alone would tell: an old invoice is there only if it was paid late, a new one only if it was paid soon
        v = firm(x["vendor_name"]); o = D8(x["po_date"]) if x["po_date"] else None
        yield Cand(x["inv_num"], "Department: %s\n%sInvoice date: %s\nDue date: %s\n%sLargest line: %s\nAmount of the lines on record: %s\nCharged to: %s, %s" % (x["department_name"].title(), "Supplier: %s\n" % v if v else "", day(i), day(d), "Purchase order date: %s\n" % day(o) if o and o <= i else "", la_item(x), money(x["total"], 2), clean(x["fund_name"]).lower(), clean(x["account_name"]).lower()), "yes" if p > d else "no", None, x["inv_num"], LA, {"due": d.isoformat(), "paid": p.isoformat(), "days_late": (p - d).days}, date=p.isoformat())

# ------------------------------------------------------------------ audit
FAC = "https://app.fac.gov/dissemination/summary/%s"
KIND = {"local": "local government", "state": "state government", "tribal": "tribal government", "higher-ed": "college or university", "non-profit": "nonprofit organization", "unknown": "not stated"}
REQ = dict(A="activities allowed", B="allowable costs", C="cash management", E="eligibility", F="equipment and real property", G="matching, level of effort, earmarking", H="period of performance", I="procurement, suspension and debarment", J="program income", L="reporting", M="subrecipient monitoring", N="special tests and provisions", P="other")
CONTACT = re.compile(r"[\w.+-]+@[\w-]+\.\w|\b\d{3}-\d{2}-\d{4}\b|\(?\b\d{3}\)?[-. ]\d{3}[-. ]\d{4}\b|\b(?:Mr|Mrs|Ms|Dr)\.? [A-Z]|(?i:contact person|responsible (?:person|individual|party)|name of)")
HEADS = [("criteria", r"criteria(?: or specific requirements?)?"), ("condition", r"(?:statement of )?condition(?: found)?"), ("cause", r"(?:possible |probable )?cause(?: of condition)?"), ("effect", r"(?:possible |potential )?(?:asserted )?effect(?: or potential effect)?(?: of condition)?"), ("recommendation", r"(?:auditors?['’]?s?['’]? )?recommendations?"),
         ("other", r"context|condition and context|cause and effect|questioned costs?|known questioned costs?|perspective information|(?:identification|indication) (?:of|as) (?:a )?repeat finding|repeat finding(?: from prior years?)?|views? of [a-z ,]*officials?[a-z ,]*|(?:management|auditee|grantee|agency|district|city|county|school)['’]?s?['’]? responses?|(?:planned )?corrective actions?(?: plan)?|federal program[a-z ()]*|type of finding|compliance requirements?|prior year finding|statistical[a-z ]*|sampling[a-z ]*|response|background|assistance listing[a-z ()]*|federal agency|pass-through entity|award (?:period|year|number)s?")]
HEADING = re.compile("(?:^|(?<=[\\n.;:?!)]))[ \\t\\d.•*-]*(?i:%s)\\s*(?:[:–—-]|\\.(?= )|\\n)" % "|".join("(?P<%s>%s)" % z for z in HEADS), re.M)
RUNON = re.compile(r"\s*(?:\b[Vv]iews? of (?:[Rr]esponsible|[Mm]anagement|[Aa]uditee)|\b(?:Management|Auditee|Grantee|Agency|Contractor|District|City|County|School|Client|Organization|Entity|University|College)['’?]?s?['’]? (?:[Rr]esponses?|[Vv]iews|[Cc]omments?|[Cc]orrective)\b|\bResponse and Corrective|\bAuditor['’?]{0,2}s?['’?]? (?:Summary|Comments?)\b|\bFinding Resolution Status|\b(?:See|Refer to|see) (?:the )?[?“\"]?Corrective Action|\bCorrective Action (?:Plan|Taken|Planned)?\s*[:–-]|\b(?:Identification of )?(?:Known )?Questioned [Cc]osts?(?: for [Ff]inding [\d-]+)?\s*:|\b(?:Anticipated |Expected |Planned )?[Cc]ompletion [Dd]ate|\bRepeat(?: [Ff]inding)?\s*:|\b(?:Criteria|Condition|Cause|Effect|Recommendation|Context|Perspective)s?\s*:|\bS3800-\d+).*", re.S)      # another part follows without a heading of its own line
def parts(t):
    """The parts of an audit finding under the auditor's own headings -> {name: text}. A heading used twice is left out."""
    t = re.sub(r"(?<=\w)\?(?=s\b)", "'", t); t = re.sub(r"(?<=[\s.:;,])\?(?=\s)", "-", t); m = list(HEADING.finditer(t)); out = defaultdict(list)
    for i, x in enumerate(m): out[x.lastgroup].append(RUNON.sub("", clean(t[x.end():m[i + 1].start() if i + 1 < len(m) else len(t)])).strip(" :-–—\n"))
    return {k: v[0] for k, v in out.items() if k != "other" and len(v) == 1}
def findings(cols="*"):
    for x in rows("select f.*,a.auditee_name,a.auditee_ein ein,a.entity_type,a.auditee_state st,a.audit_year ay,a.total_amount_expended total,a.fac_accepted_date accepted from {fac-audit-findings} f join {fac-single-audits} a using(report_id) where length(text)>400 and text!='GSA_MIGRATION' order by report_id,ref"): yield x
def unnamed(s, name):
    """The auditee's name (in full, or its first words) becomes 'the auditee'."""
    n = re.sub(r"[^\w ]", " ", name or "").split(); s = re.sub(r"(?i)\b" + r"\W+".join(map(re.escape, n)) + r"\b", "the auditee", s) if n else s; k = [w for w in n if w.lower() not in ("the", "of", "and", "inc", "city", "county", "town", "school", "district", "university", "college", "state", "for", "a", "public", "schools", "center", "health", "services", "community", "village", "housing", "authority", "department", "corporation", "foundation", "association", "education", "board", "development", "no", "llc")]
    for w in k:
        if len(w) > 3: s = re.sub(r"\b%s\b" % re.escape(w), "[name]", s, flags=re.I)
    return s

@family("audit_finding_part", "audit-assurance", "choice", "publisher_field", "classify", "Which part of an audit finding is this passage?", {"criteria": "Criteria: the rule or requirement that applies", "condition": "Condition: what the auditors found", "cause": "Cause: why it happened", "effect": "Effect: the result or the risk", "recommendation": "Recommendation: what the auditors advise"}, "The heading under which the auditors put the passage in the published single audit. The heading itself is removed.", ["fac-audit-findings", "fac-single-audits"], cap=20000, decision="Draft and check audit findings in the standard five parts")
def _():
    for x in findings():
        if h("part", x["report_id"], x["ref"]) % 3: continue
        P = parts(x["text"]); r = rng("part", x["report_id"], x["ref"])
        if len(P) < 4: continue
        for k in r.sample(sorted(P), min(2, len(P))):
            s = re.sub(r"\s+", " ", P[k])
            if not 90 <= len(s) <= 1200 or CONTACT.search(s) or named(s) or re.match(r"(?i)see |same as|refer to", s) or re.search(r"(?i)\b(?:criteria|condition|cause|effect|recommendation)\s*:", s): continue
            yield Cand(x["ein"] or x["report_id"], clean(s, 900), k, None, "%s %s" % (x["report_id"], x["ref"]), FAC % x["report_id"], {"heading": k, "finding": x["ref"]}, x["report_id"], iso(x["accepted"]))

@family("audit_finding_recommendation", "audit-assurance", "choice", "publisher_field", "match", "Which recommendation did the auditors make for this finding?", {}, "The recommendation in the same published finding. The wrong options were made for other auditees of the same kind, on the same compliance requirement. Names of auditees are replaced.", ["fac-audit-findings", "fac-single-audits"], cap=20000, decision="Match a recommendation to the finding it answers")
def _():
    pool = defaultdict(list); L = []
    for x in findings():
        P = parts(x["text"]); rec = re.sub(r"\s+", " ", unnamed(P.get("recommendation", ""), x["auditee_name"])); c = re.sub(r"\s+", " ", unnamed(P.get("condition", ""), x["auditee_name"]))
        if not (80 <= len(rec) <= 700 and 120 <= len(c) <= 1500) or CONTACT.search(rec + c) or named(rec) or named(c) or rec[-1] not in ".!)": continue      # a text that stops in mid-sentence was cut badly
        rec = clean(rec, 330); z = (x["type_requirement"], x["entity_type"], rec, x["ein"]); pool[z[:2]].append((rec, x["ein"])); L.append((x["report_id"], x["ref"], z, c, re.sub(r"\s+", " ", unnamed(P.get("cause", ""), x["auditee_name"])), iso(x["accepted"])))
    for rid, ref, z, c, cause, on in L:
        r = rng("rec", rid, ref); B = [a for a, e in r.sample(pool[z[:2]], min(14, len(pool[z[:2]]))) if e != z[3] and len(set(re.findall(r"[a-z]{4,}", a.lower())) & set(re.findall(r"[a-z]{4,}", z[2].lower()))) < .5 * len(set(re.findall(r"[a-z]{4,}", z[2].lower())))]
        B = sorted(dict.fromkeys(B), key=lambda a: abs(len(a) - len(z[2])))[:3]
        if len(B) < 3: continue
        opt, l = lettered(r, z[2], B)
        yield Cand(z[3] or rid, "Auditee: a %s\nCompliance requirement: %s\nWhat the auditors found: %s%s" % (KIND.get(z[1], z[1]), "; ".join(REQ.get(q, q) for q in z[0][:4]), clean(c, 1000), "\nCause: " + clean(cause, 350) if 20 < len(cause) < 900 and not CONTACT.search(cause) and not named(cause) else ""), l, opt, "%s %s" % (rid, ref), FAC % rid, {"finding": ref, "recommendation": z[2][:200]}, rid, on)

NOTSAY = "The record does not say"
DOLLARS = re.compile(r"\$ ?(\d[\d,]*(?:\.\d\d)?)(?![\d,]*\d|\.\d| ?(?:million|billion|thousand|[MBK]\b))")      # not the 2 of $2.7 million
QUESTIONED = [re.compile(r"(?i)questioned costs?[^.$\n]{0,140}\$ ?(\d[\d,]*(?:\.\d\d)?)"), re.compile(r"(?i)\$ ?(\d[\d,]*(?:\.\d\d)?)(?: (?:is|are|was|were|of|in|as|which|that|has|have|been|considered|deemed|identified|reported|total|known|the)){1,6} questioned")]
TWO = re.compile(r"(?i)likely questioned|project(?:ed|ion)|extrapolat|estimated questioned|questioned costs?[^.$\n]{0,140}\$ ?[\d,.]+[^$\n]{0,60}(?:\band\b|[;,&+]|\bplus\b)[^$\n]{0,40}\$|questioned costs?[^.$]{0,140}\$ ?[\d,.]+[^$]{0,60}\b(?:of which|including|attributable)\b")      # a second figure for questioned costs
def dollars(t): return re.sub(r"\.00$", "", t.rstrip(",").replace(",", "")).lstrip("0") or "0"
def adds_up(goal, others):
    """Can the goal be worked out from two to four of the other amounts, added or taken away?"""
    g = round(100 * float(goal)); v = [round(100 * float(z)) for z in others][:12]; S = {0: 0}
    for z in v:
        for a, n in list(S.items()):
            for b in (a + z, a - z):
                if n < 4 and S.get(b, 9) > n + 1: S[b] = n + 1
    return any(abs(abs(a) - g) <= max(100, g / 2000) for a, n in S.items() if n > 1)      # to $1 or 0.05%, because auditors round
@family("questioned_cost_amount", "audit-assurance", "choice", "injected_error", "read", "What amount of questioned costs does this extract from an audit finding state?", {}, "The one amount that the auditors call questioned costs in the published finding, on which the federal form also marks questioned costs. In about a quarter of the findings code removed every sentence with that amount, and the right answer is that the record does not say; the evidence holds the removed sentences. The wrong amounts all stand in the text shown.", ["fac-audit-findings", "fac-single-audits"], decision="Read the amount to recover from an audit finding, or ask for it because it is not stated")
def _():
    for x in findings():
        t = x["text"] + (x["more"] or "")
        if x["qc"] != "Y" or not re.search(r"(?i)questioned", t) or TWO.search(t): continue
        q = {dollars(z) for p in QUESTIONED for z in p.findall(t)} - {"0"}
        if len(q) != 1 or q == {"25000"}: continue      # $25,000 is the limit above which auditors must report
        right = q.pop(); t = unnamed(t, x["auditee_name"]); t = re.split(r"(?i)\b(?:views? of (?:the )?(?:responsible|management|auditee)|(?:management|auditee|grantee|agency|district|city|county|school)['’?]?s?['’]? (?:responses?|views|comments?)|(?:planned )?corrective action)", t)[0]
        t = re.sub(r"\s+([A-Z][\w/()'’?-]*(?: [\w/()'’?-]+){0,4}:)(?=\s)", r"\n\1", t); T = [re.sub(r"\s+", " ", z).strip() for z in re.split(r"(?<=[a-z\d)%][.;?!])\s+(?=[A-Z$(\d])|\n+", t)]; T = [z for z in T if z]
        if len(x["text"]) + len(x["more"] or "") >= 9000: T = T[:-1]      # the source text is cut there
        has = lambda z: right in {dollars(a) for a in DOLLARS.findall(z)}; at = [i for i, z in enumerate(T) if has(z) and re.search(r"(?i)questioned", z)] or [i for i, z in enumerate(T) if has(z)]
        if not at: continue
        a = b = at[0]; size = lambda i, j: sum(len(z) + 1 for z in T[i:j + 1])      # a window of whole sentences around the statement
        while True:
            c = [(i, j) for i, j in ((a - 1, b), (a, b + 1)) if i >= 0 and j < len(T) and size(i, j) <= 2300]
            if not c: break
            a, b = c[0]
        W = T[a:b + 1]; r = rng("qcost", x["report_id"], x["ref"]); keep = [z for z in W if not has(z) and not re.fullmatch(r"(?i)\W*(?:\w+ )?questioned costs?\W*", z)];      # a heading left without its text would give the answer away
        amounts = lambda L: list(dict.fromkeys(dollars(z) for y in L for z in DOLLARS.findall(y))); part = set(amounts([y for i, z in enumerate(W) if has(z) and re.search(r"(?i)questioned", z) for y in [z, *(n for n in W[i + 1:i + 2] if re.match(r"\W", n) or re.search(r"(?i)\b(?:share|portion|part|of which|of this|of the|remaining|relate[sd]?)\b", n))]])) - {right}      # amounts in the statement, or right after it, can be a part of the questioned costs
        A = [z for z in amounts(W) if z not in part | {right, "0"}]; K = [z for z in amounts(keep) if z not in part | {"0"}]; near = lambda z: abs(float(z) / float(right) - 1) < .002
        if CONTACT.search(" ".join(W)) or named(" ".join(W)) or any(near(z) for z in [*A, *part]) or len(A) < 2: continue
        show = lambda z: money(float(z), 2 if "." in z else 0); left = "\n".join(keep)
        gone = len(K) >= 3 and not part & set(amounts(keep)) and len(left) >= 300 and r.random() < .9 and not adds_up(right, K) and not re.search(r"(?<![\d,])%s(?![\d,]*\d)" % format(int(right.split(".")[0]), ","), left) and not any(abs(float(z.replace(",", "")) * (1e3 if u[0] in "Kkt" else 1e6) / float(right) - 1) < .02 for z, u in re.findall(r"\$ ?(\d[\d,]*(?:\.\d+)?) ?(K\b|k\b|thousand|million|M\b)", left))
        opt, l = lettered(r, NOTSAY, [show(z) for z in r.sample(K, 3)]) if gone else lettered(r, show(right), [show(z) for z in r.sample(A, 2)] + [NOTSAY])
        yield Cand(x["ein"] or x["report_id"], left if gone else "\n".join(W), l, opt, "%s %s" % (x["report_id"], x["ref"]), FAC % x["report_id"], {"questioned_costs": right, "removed": [z for z in W if has(z)] if gone else []}, x["report_id"], iso(x["accepted"]))

def audits():
    """(EIN, year) -> the audit, where there is exactly one."""
    A = {}; many = set()
    for x in rows("select * from {fac-single-audits} where auditee_ein is not null and length(auditee_ein)=9 and audit_type='single-audit' order by report_id"):
        k = (x["auditee_ein"], int(x["audit_year"])); many.update([k] if k in A else []); A[k] = x
    for k in many: del A[k]
    return A

@family("audit_finding_repeats", "audit-assurance", "noul", "later_record", "forecast", "Did the auditors report this finding again in the next year's audit?", YN, "The next year's single audit of the same auditee, which lists the earlier findings that each of its findings repeats. Findings are left out where that audit marks a repeat without saying which one.", ["fac-audit-findings", "fac-single-audits"], cap=20000, balance=1.2, decision="Judge whether a corrective action will hold")
def _():
    A = audits(); byid = {x["report_id"]: k for k, x in A.items()}; prior = defaultdict(set); vague = set(); REF = re.compile(r"\b20\d\d-\d{3}\b")
    for x in rows("select report_id,ref,repeat,prior_refs from {fac-audit-findings} order by report_id,ref"):
        k = byid.get(x["report_id"]); f = REF.findall(x["prior_refs"] or "")
        if k and f: prior[k].update(f)
        elif k and x["repeat"] == "Y": vague.add(k)
    for x in findings():
        k = byid.get(x["report_id"]); n = k and (k[0], k[1] + 1)
        if not k or n not in A or n in vague or not REF.fullmatch(x["ref"] or ""): continue
        own = {x["ref"]} | set(REF.findall(x["prior_refs"] or "")); hit = sorted(own & prior[n]); t = unnamed(x["text"], x["auditee_name"]); P = parts(t); b = [(a, re.sub(r"\s+", " ", P[a])) for a in ("condition", "cause", "recommendation") if a in P]
        if len(b) < 2 or any(CONTACT.search(v) or named(v) for _, v in b): continue
        yield Cand(k[0], "Auditee: a %s that spent %s of federal awards in the year\nAudit year: %d\nCompliance requirement: %s\nMaterial weakness: %s. Questioned costs: %s. Repeats a finding of an earlier year: %s.\n" % (KIND.get(x["entity_type"], ""), money(x["total"]), k[1], "; ".join(REQ.get(q, q) for q in x["type_requirement"][:4]), *["yes" if x[c] == "Y" else "no" for c in ("mw", "qc", "repeat")]) + "\n".join("%s: %s" % (a.capitalize(), clean(v, 600)) for a, v in b), "yes" if hit else "no", None, "%s %s" % (x["report_id"], x["ref"]), FAC % x["report_id"], {"next_audit": A[n]["report_id"], "earlier_findings_it_repeats": hit}, x["report_id"], iso(A[n]["fac_accepted_date"]))

GAAP = {"unmodified_opinion": "unmodified", "qualified_opinion": "qualified", "adverse_opinion": "adverse", "disclaimer_of_opinion": "disclaimer of opinion"}
def opinion(x): z = (x["gaap_results"] or "").split(","); return " and ".join(GAAP[a] for a in z) if all(a in GAAP for a in z) else None
def yes(v): return {"Yes": "yes", "No": "no"}.get(v)
def months(d, n): y, m = divmod(d.month - 1 + n, 12); y += d.year; m += 1; last = (dt.date(y + m // 12, m % 12 + 1, 1) - dt.timedelta(1)).day; return dt.date(y, m, last if (d + dt.timedelta(1)).day == 1 else min(d.day, last))
# ------------------------------------------------------------------ government accounting
RULE_A = {True: "Type A threshold, 2 CFR 200.518(b)(1), fiscal years that began before October 1, 2024, by total federal awards expended:\nup to $25 million: $750,000\nover $25 million to $100 million: 3% of the total\nover $100 million to $1 billion: $3 million\nover $1 billion to $10 billion: 0.3% of the total\nover $10 billion to $20 billion: $30 million\nover $20 billion: 0.15% of the total",
          False: "Type A threshold, 2 CFR 200.518(b)(1), fiscal years that began on or after October 1, 2024, by total federal awards expended:\nup to $34 million: $1,000,000\nover $34 million to $100 million: 3% of the total\nover $100 million to $1 billion: $3 million\nover $1 billion to $10 billion: 0.3% of the total\nover $10 billion to $20 billion: $30 million\nover $20 billion: 0.15% of the total"}
@family("type_a_program_count", "government-accounting", "score", "arithmetic", "compute", "How many Type A programs does this auditee have in this year's single audit?", {"0": "None", "1": "One", "2": "Two", "3": "Three", "4": "Four or more"}, "Computed by code from the total and the spending of each program, as filed, under 2 CFR 200.518(b)(1) in the version for the fiscal year, printed in the content. A cluster counts as one program. Audits with loan programs are left out, because the rule treats them differently.", ["fac-federal-awards", "fac-single-audits"], numeric=True, cap=12000, balance=1.5, decision="Pick the programs that a single audit must test")
def _():
    R = defaultdict(list); N = "cluster_name in ('GSA_MIGRATION','N/A','')"
    for x in rows("with l as (select report_id from {fac-federal-awards} group by 1 having max(is_loan)='N'), p as (select report_id,case when " + N + " then 'P '||agency||'.'||ext else 'C '||cluster_name end k,any_value(program order by award_reference) program,any_value(agency||'.'||ext order by award_reference) aln,max(case when " + N + " then program_total else cluster_total end) amt,sum(amount) s from {fac-federal-awards} semi join l using(report_id) group by 1,2) select p.*,a.total_amount_expended::double total,a.audit_year,a.entity_type,a.fy_start_date b,a.fac_accepted_date accepted from p join {fac-single-audits} a using(report_id) where a.audit_type='single-audit' order by report_id,s desc,k"): R[x["report_id"]].append(x)
    for k in sorted(R):
        L = R[k]; T = L[0]["total"]; old = (L[0]["b"] or "") < "2024-10-01"
        if not 3 <= len(L) <= 14 or not T or not L[0]["b"] or T < (750000 if old else 1000000) or any(x["amt"] != x["s"] or x["s"] <= 0 for x in L) or abs(sum(x["s"] for x in L) - T) > 1: continue
        t = type_a(T, old); n = sum(x["s"] >= t for x in L)
        if any(abs(x["s"] / t - 1) < .002 for x in L): continue
        r = rng("tac", k); r.shuffle(L); nm = lambda x: x["k"][2:].title() + " (cluster)" if x["k"][0] == "C" else "%s, %s" % (x["aln"], clean(x["program"], 70).title())
        yield Cand(k, "Auditee: a %s, audit year %s\nTotal federal awards expended: %s\nLoan programs: none\n\nPrograms and spending\n%s\n\n%s" % (KIND.get(L[0]["entity_type"], ""), L[0]["audit_year"], money(T), "\n".join("%s | %s" % (nm(x), money(x["s"])) for x in L), RULE_A[old]), str(min(n, 4)), None, k, FAC % k, {"threshold": round(t, 2), "type_a": n}, date=iso(L[0]["accepted"]))

@family("real_type_a_threshold", "government-accounting", "noul", "arithmetic", "verify", "The auditee's form states the dollar threshold that separates Type A from Type B programs. Is the stated threshold right under the rule for this fiscal year?", YN, "Forms as filed. The answer is no where the stated threshold differs from 2 CFR 200.518(b)(1), in the version for the fiscal year, by 1% or more. Smaller differences are left out, and so are thresholds between the rule's lowest figure and its figure for the auditee, because large loan programs can lower them.", ["fac-single-audits"], real=True, numeric=True, cap=5000, balance=1.0, natural={"yes": .9938, "no": .0062}, decision="Check the program threshold in a single audit before it is filed")
def _():
    for x in rows("select report_id,audit_year,entity_type,fy_start_date b,fy_end_date e,total_amount_expended::double t,dollar_threshold::double d,auditee_ein,fac_accepted_date accepted from {fac-single-audits} where audit_type='single-audit' and fy_start_date is not null and fy_end_date is not null order by report_id"):
        old = x["b"] < "2024-10-01"; lo = 750000 if old else 1000000
        if not x["t"] or not x["d"] or x["t"] < lo or x["d"] <= 0: continue
        r = type_a(x["t"], old); ok = abs(r - x["d"]) <= 1
        if not ok and (lo <= x["d"] < r or abs(x["d"] / r - 1) < .01): continue
        if ok and h("ta", x["report_id"]) % (9 if x["t"] > 25e6 else 60 if old else 24): continue
        yield Cand(x["auditee_ein"] or x["report_id"], "Auditee: a %s\nFiscal year: %s to %s\nTotal federal awards expended: %s\nDollar threshold stated for Type A programs: %s\n\n%s\n\n%s" % (KIND.get(x["entity_type"], ""), day(D8(x["b"])), day(D8(x["e"])), money(x["t"]), money(x["d"]), RULE_A[True], RULE_A[False]), "yes" if ok else "no", None, x["report_id"], FAC % x["report_id"], {"rule": round(r, 2), "stated": x["d"]}, date=iso(x["accepted"]))

def period(x, i): return "%s: audit period ended %s; submitted %s; opinion on the financial statements: %s; material weakness in internal control over financial reporting: %s; substantial doubt about going concern: %s" % (i, day(D8(x["fy_end_date"])), day(D8(x["fac_accepted_date"])), opinion(x), yes(x["is_internal_control_material_weakness_disclosed"]), yes(x["is_going_concern_included"]))
def barred(x):
    """Facts of one audit that rule out low-risk status in the two years that follow. 2 CFR 200.520(a) to (d), without the program findings of (e)."""
    late = D8(x["fac_accepted_date"]) > months(D8(x["fy_end_date"]), 9); return [w for w, b in (("late", late), ("opinion", opinion(x) != "unmodified"), ("material weakness", yes(x["is_internal_control_material_weakness_disclosed"]) == "yes"), ("going concern", yes(x["is_going_concern_included"]) == "yes")) if b]
RULE_L = "Rule (2 CFR 200.520): an auditee is low-risk only if, for each of the two audit periods before this one, the audit was submitted within nine months after the period ended, the opinion on the financial statements was unmodified, no material weakness in internal control over financial reporting was reported, and there was no substantial doubt about going concern."
def pairs():
    A = audits(); ok = lambda x: opinion(x) and yes(x["is_internal_control_material_weakness_disclosed"]) and yes(x["is_going_concern_included"]) and x["fac_accepted_date"] and x["fy_end_date"]
    for k in sorted(A):
        a, b, c = A[k], A.get((k[0], k[1] - 1)), A.get((k[0], k[1] - 2))
        if b and c and ok(b) and ok(c) and 300 < (D8(a["fy_end_date"]) - D8(b["fy_end_date"])).days < 430 and 300 < (D8(b["fy_end_date"]) - D8(c["fy_end_date"])).days < 430: yield k, a, b, c
@family("real_low_risk_claim", "government-accounting", "noul", "arithmetic", "verify", "This auditee's form says that it qualifies as a low-risk auditee. Do its two earlier audits allow that under the rule shown?", YN, "Forms as filed, all with the low-risk box answered yes. The answer is no where an earlier audit on record has a material weakness in financial reporting, an opinion that is not unmodified, or a doubt about going concern. Late submission alone is not used, because extensions are not on record.", ["fac-single-audits"], real=True, numeric=True, cap=5000, balance=1.0, natural={"yes": .9842, "no": .0158}, decision="Check a grantee's claim to low-risk status")
def _():
    for k, a, b, c in pairs():
        if a["is_low_risk_auditee"] != "Yes": continue
        w = barred(b) + barred(c); s = [z for z in w if z != "late"]
        if w and not s or not w and h("rl", a["report_id"]) % 40: continue
        yield Cand(k[0], "A %s, audit period ended %s\nForm: \"Did the auditee qualify as a low-risk auditee?\" Yes\n%s\n%s\n\n%s" % (KIND.get(a["entity_type"], ""), day(D8(a["fy_end_date"])), period(b, "One year earlier"), period(c, "Two years earlier"), RULE_L), "no" if s else "yes", None, a["report_id"], FAC % a["report_id"], {"ruled_out_by": w, "earlier_audits": [b["report_id"], c["report_id"]]}, date=iso(a["fac_accepted_date"]))

# ------------------------------------------------------------------ tax
@family("exempt_return_form", "tax-compliance", "choice", "arithmetic", "classify", "Which yearly return must this tax-exempt organization file with the IRS? Take gross receipts as its normal level.", {"990-N": "Form 990-N (e-Postcard)", "990-EZ": "Form 990-EZ (or the full Form 990)", "990": "Form 990 in full", "990-PF": "Form 990-PF"},
        "Computed by code from the fields shown, under the IRS rule on which Form 990 to file: private foundations file 990-PF; others file 990-N up to $50,000 of gross receipts, 990-EZ below $200,000 of gross receipts and $500,000 of assets, and otherwise 990. Churches, supporting organizations and group returns, which have rules of their own, are left out.", ["irs-exempt-organizations"], numeric=True, cap=16000, decision="Decide which return a client must file")
def _():
    SUB = {"03": "501(c)(3)", "04": "501(c)(4), social welfare", "05": "501(c)(5), labor or agricultural", "06": "501(c)(6), business league", "07": "501(c)(7), social club", "08": "501(c)(8), fraternal society", "10": "501(c)(10), fraternal society", "19": "501(c)(19), veterans"}
    FD = {"02": "private operating foundation", "03": "private operating foundation", "04": "private non-operating foundation", "11": "school", "12": "hospital or medical research organization", "13": "organization that supports a public college", "15": "publicly supported charity", "16": "publicly supported charity, mostly from fees and services"}
    for x in rows("select * from {irs-exempt-organizations} where GROUP_='0000' and TAX_PERIOD is not null order by EIN"):
        s, f, a, g = SUB.get(x["SUBSECTION"]), FD.get(x["FOUNDATION"]), int(x["ASSET_AMT"]), int(x["INCOME_AMT"])
        if not s or x["SUBSECTION"] == "03" and not f or a < 0 or g < 0 or a == g == 0 or family_trust(x["NAME"]): continue
        k = form_990(bool(f and "private" in f), g, a)
        yield Cand(x["EIN"], "%s, %s\nExempt under section %s%s\nGross receipts for the year: %s\nTotal assets at the end of the year: %s" % (clean(x["NAME"]).title(), x["STATE"], s, "\nStatus: " + f if f else "", money(g), money(a)), k, None, x["EIN"], "https://apps.irs.gov/app/eos/", {"subsection": x["SUBSECTION"], "foundation_code": x["FOUNDATION"], "gross_receipts": g, "assets": a, "filing_requirement_code": x["FILING_REQ_CD"]})

TAXES = {"vat": "VAT", "employment": "Tax on employment income", "ni": "National Insurance contributions", "cgt": "Capital gains tax", "iht": "Inheritance tax", "sdlt": "Stamp duty land tax", "ca": "Capital allowances on plant, machinery and buildings", "bim": "Income tax on trading profits", "ct": "Corporation tax", "cis": "Construction Industry Scheme", "nmw": "National minimum wage", "pensions": "Pension scheme tax rules"}
TNAME = re.compile(r"(?i)\b(?:VAT|value added tax|inheritance tax|IHT\w*|capital gains?(?: tax)?|CGT|TCGA ?\d*|stamp duty(?: land tax)?|SDLT\w*|national insurance|NICs?|corporation tax|CTA ?\d*|PAYE|CIS\w*|construction industry scheme|capital allowances?|CAA ?\d*|VATA ?\d*|national minimum wage|minimum wage|NMW\w*|ITEPA ?\d*|ITTOIA ?\d*|SSCBA ?\d*|IHTA ?\d*|FA ?\d{2,4})\b")
def hm(t): return clean(re.sub(r"\b(?:[A-Z]{2,8}M|[A-Z]{3,8})\s?\d{4,6}[A-Z]{0,2}\b", "[section]", re.sub(r"[|—_]{2,}[^\n]*|https?://\S+", " ", t)))
@family("uk_tax_topic", "tax-compliance", "choice", "publisher_field", "classify", "Which UK tax or scheme is this official guidance about?", TAXES, "The HMRC manual in which the section stands. The names of the taxes and their Acts are blanked, and so are section numbers.", ["hmrc-internal-manuals"], cap=20000, decision="Route a tax question to the right team")
def _():
    for x in rows("select * from {hmrc-internal-manuals} order by link"):
        t = TNAME.sub("[...]", hm(x["text"])); k = x["tax"]; z = clean(t, 800)
        if k in TAXES and len(t) > 250 and "withheld" not in t[:300] and t.count("[section]") < 12 and not CONTACT.search(t) and not named(z) and not likely_name(z): yield Cand(x["link"].rsplit("/", 1)[0] + re.sub(r"\d{2}$", "", x["link"].rsplit("/", 1)[1]), z, k, None, x["link"], "https://www.gov.uk" + x["link"], {"manual": x["manual"], "title": x["title"]}, date=x["updated"])

def pay_amounts(): return list(rows("select uniqueid,year,gross_pay::double g,base_pay::double b from {baton-rouge-employee-pay} where gross_pay::double>=12000 order by uniqueid,year"))
PAYURL = "https://data.brla.gov/Government/City-Parish-Employee-Annual-Salaries/g9vh-zeiw"
@family("income_tax_on_wages", "tax-compliance", "choice", "arithmetic", "compute", "Using the rate schedule shown, what is this person's federal income tax for the year, before credits, to the nearest dollar?", {}, "Computed by code from the standard deduction and the rate schedule of Internal Revenue Code section 1(j) for the year, both printed in the content. The code gives the same tax as every cell of the IRS 2026 Tax Table. Wages are yearly pay on a public payroll, without the person; the filing status is set by code. The wrong options come from usual mistakes.", ["tax-calculator-parameters", "baton-rouge-employee-pay"], numeric=True, cap=8000, decision="Check the tax line of a simple return")
def _():
    for x in pay_amounts():
        r = rng("tax", x["uniqueid"], x["year"]); y = int(x["year"])
        if h("t", x["uniqueid"], y) % 4: continue
        s = r.choice(sorted(STATUS)); w = round(x["g"] * r.choice([1, 1, 1, 1.5, 2.2, 3.4])); std = param("STD", y, s); S = schedule(y, s); ti = w - std
        if ti < 2000: continue
        right = round(bracket_tax(ti, S)); top = max(q for a, b, q in S if ti > a); o = [z for z in sorted(STATUS) if z != s]
        W = [round(bracket_tax(w, S)), round(ti * top), round(bracket_tax(ti, schedule(y, r.choice(o)))), round(sum((min(ti, b) if b else ti) * q - a * q for a, b, q in S[1:] if ti > a)), round(w * top), round(right * 1.1)]
        W = [z for z in dict.fromkeys(W) if abs(z - right) > max(5, .004 * right) and z > 0][:4]
        if len(W) < 3: continue
        opt, l = lettered(r, money(right), [money(z) for z in W]); n = [i for i, z in enumerate(S) if ti > z[0]][-1]
        yield Cand(x["uniqueid"], "Tax year %d. Filing status: %s. Under 65, no dependents, no other income or adjustments.\nWages: %s\nStandard deduction: %s\n\nRate schedule on taxable income\n%s" % (y, STATUS[s], money(w), money(std), "\n".join("%s %s: %g%%" % ("over " + money(a) if a else "from $0", "to " + money(b) if b else "", 100 * q) for a, b, q in S[:max(4, min(7, n + 2))])), l, opt, "wages %s" % w, "https://www.irs.gov/forms-pubs/about-form-1040", {"taxable_income": ti, "tax": right})

@family("depreciation_deduction", "tax-compliance", "choice", "arithmetic", "compute", "What is the depreciation deduction for this asset in the year asked about?", {}, "Computed by code: cost times the percentage in IRS Publication 946, Table A-1 (half-year convention), whose columns are printed in the content. The cost comes from a real order line for goods; the property class and the years are set by code. The code gives the figures of the publication's own example.", ["baton-rouge-purchase-orders"], numeric=True, cap=8000, decision="Compute yearly tax depreciation for the asset register")
def _():
    for x in rows("select po_num,dt_seq,dt_stock_desc,dt_tot_cost::double c,po_in_date from {baton-rouge-purchase-orders} where dt_tot_cost::double between 2500 and 900000 and dt_um_desc not in ('JOB','MONTH','YEAR') order by all"):
        r = rng("dep", x["po_num"], x["dt_seq"], x["dt_stock_desc"]); d = clean(re.sub(r"\*{3,}", " ", x["dt_stock_desc"] or ""), 80)
        if len(re.findall("[A-Za-z]{3,}", d)) < 2 or re.search(r"(?i)service|contract|labor|install|maint|rental|agreement|licen[sc]e|fee\b", d): continue
        for rep in range(2):
            k = r.choice([3, 5, 7, 10, 15]); y0 = int(x["po_in_date"][:4]); i = r.randrange(1, len(MACRS[k])) if r.random() < .85 else 0; c = x["c"]; f = lambda q: round(c * q / 100 + 1e-7, 2); right = f(MACRS[k][i]); show = sorted({k} | set(r.sample([z for z in MACRS if z != k], 2)))
            W = [f(MACRS[k][i - 1]) if i else f(MACRS[k][1]), f(MACRS[k][i + 1]) if i + 1 < len(MACRS[k]) else f(100 / k), round(c / k, 2), *[f(MACRS[z][i]) for z in show if z != k and i < len(MACRS[z])], f(sum(MACRS[k][:i + 1]))]; W = [z for z in dict.fromkeys(W) if abs(z - right) > max(1, .002 * right)]; W = W[:2] + r.sample(W[2:], min(2, len(W) - 2))
            if len(W) < 4: continue
            opt, l = lettered(r, money(right, 2), [money(z, 2) for z in W]); n = max(len(MACRS[z]) for z in show)
            t = "Year | " + " | ".join("%d-year" % z for z in show) + "\n" + "\n".join("%d | %s" % (j + 1, " | ".join("%.2f%%" % MACRS[z][j] if j < len(MACRS[z]) else "" for z in show)) for j in range(n))
            yield Cand(x["po_num"], "Cost of the asset: %s\nPlaced in service: %d\nProperty class: %d-year, half-year convention, no section 179 or bonus depreciation, used all year and not sold\nTax year asked about: %d\n\nPercentages of cost by recovery year (IRS Publication 946, Table A-1)\n%s" % (money(c, 2), y0, k, y0 + i, t), l, opt, "%s %s" % (x["po_num"], x["dt_seq"]), "https://www.irs.gov/publications/p946", {"recovery_year": i + 1, "percent": MACRS[k][i], "deduction": right})

DULL = re.compile(r"(?i)^(definitions?|other|general|extension of time.*|eligible v\. ineligible|exempt v\. not exempt|in general|miscellaneous|exceptions?|special rules?|late elections?|timeliness of election|time for making election|retroactive elections?|revised schedules?)$")
def subject(code, name):
    """An IRS index entry -> (Code section, subject without its section number), or None where the subject says nothing by itself."""
    n = name.split("(")[0].strip(" ;,."); m = re.match(r"(?:Section|Reg\.)\s*([\dA-Z]+)[^ ;]*;?\s*", n); sec = code.split(".")[0]
    if m: n = n[m.end():]; sec = "7701" if m[1] == "301" else m[1]
    return None if DULL.match(n.strip()) or not 8 <= len(n) <= 110 or sec == "9100" else (sec, n.strip())
@family("ruling_subject", "tax-compliance", "choice", "publisher_field", "match", "Under which subject does the IRS index this ruling?", {}, "The subject is one that the IRS gave the document in its own index of written determinations. The wrong subjects belong to other rulings, under Code sections that neither this document's index entries nor the text shown mention.", ["irs-written-determinations"], decision="Find the tax issue in a client's question and file it under the right Code section")
def _():
    D = []; pool = []
    for x in rows("select number,codes,text from {irs-written-determinations} order by number"):
        m = re.search(r"\nDear\b[^\n]*\n", x["text"]); t = x["text"][m.end():] if m else ""
        t = re.split(r"\n\s*(?:LAW|APPLICABLE LAW|LAW AND ANALYSIS|Law|Law and Analysis|LAW AND REGULATIONS)\s*\n", t)[0]; t = re.sub(r"\s*\b(?:PLR|TAM|CCA|SCAF|POSTF)[- ]*\d{6}-\d+(?: *\d{1,3}(?=\s*(?:\n|$)))?", "", t); t = re.sub(r"-{4,}", "[...]", t); t = clean(re.sub(r"\s*\n\s*", " ", t), 1900)
        S = [z for z in (subject(a, b) for a, b, _ in json.loads(x["codes"])) if z]
        if len(t) < 350 or not S or CONTACT.search(t) or named(t) or re.search(r"(?i)\bsincerely\b", t): continue      # a signed letter names the official
        D.append((x["number"], t, S, "%s-%s-%s" % (lambda z: (z[6:], z[:2], z[3:5]))(json.loads(x["codes"])[0][2]))); pool += sorted(set(S))
    for k, t, S, on in D:
        r = rng("ruling", k); sec, right = r.choice(sorted(set(S))); names = {n.lower() for _, n in S}; seen = {z for z, _ in S} | set(re.findall(r"\d{2,4}[A-Z]?", t))
        P = [z for z in pool if z[0] not in seen and z[1].lower() not in names]; v = lambda z: int(re.sub(r"\D", "", z) or 0); close = sorted({z[0] for z in P}, key=lambda z: (abs(v(z) - v(sec)), z))[:10]; near = [z for z in P if z[0] in close]; W = []
        for q in (near, near, P, P, P, P, P, P):
            if q and len(W) < 3:
                n = r.choice(q)[1]
                if n.lower() not in {w.lower() for w in W}: W.append(n)
        if len(W) < 3: continue
        opt, l = lettered(r, right, W)
        yield Cand(k, t, l, opt, k, "https://www.irs.gov/pub/irs-wd/%s.pdf" % k, {"index": ["%s %s" % z for z in S], "asked": "%s %s" % (sec, right)}, date=on)

# ------------------------------------------------------------------ payroll
@family("federal_withholding", "payroll", "choice", "arithmetic", "compute", "How much federal income tax should be withheld from this paycheck, by the percentage method?", {}, "Computed by code with Worksheet 1A of IRS Publication 15-T for 2027 (Form W-4 of 2020 or later, box in Step 2 not checked), whose steps and schedule are printed in the content. The code agrees with the publication's wage bracket tables. Pay is a yearly amount on a public payroll divided by the number of pay periods; the filing status is set by code.", ["baton-rouge-employee-pay"], numeric=True, cap=8000, decision="Compute the tax withheld in a payroll run")
def _():
    for x in pay_amounts():
        r = rng("wh", x["uniqueid"], x["year"])
        if h("w", x["uniqueid"], x["year"]) % 4: continue
        p, n = r.choice(sorted(PERIODS.items())); s = r.choice(sorted(W4)); w = cents(x["g"] * r.choice([1, 1, 1.4, 2, 3]) / n); cr = r.choice([0, 0, 0, 2200, 4400]); right = withhold(w, n, s, cr)
        if right < 5: continue
        S = w4_sched(s); less = 12900 if s == "married filing jointly" else 8600; adj = max(0, w * n - less); o = r.choice([z for z in sorted(W4) if z != s])
        W = [cents(max(0, bracket_tax(w * n, S) - cr) / n), withhold(w, n, o, cr), withhold(w, n, s, 0 if cr else 2200), cents(max(0, adj * max(q for a, b, q in S if adj > a) - cr) / n), withhold(w, {52: 26, 26: 24, 24: 26, 12: 24}[n], s, cr), cents(right * 1.12)]
        W = [z for z in dict.fromkeys(W) if abs(z - right) > max(1, .01 * right) and z > 0][:4]
        if len(W) < 3: continue
        opt, l = lettered(r, money(right, 2), [money(z, 2) for z in W])
        yield Cand(x["uniqueid"], "Pay date in 2027. Pay period: %s (%d a year). Filing status on Form W-4: %s. Step 2 box not checked. Credits claimed in Step 3: %s a year. No other entries.\nTaxable wages this period: %s\n\nMethod (IRS Publication 15-T, 2027, Worksheet 1A): multiply the wages by the number of periods; subtract %s; apply the yearly schedule; subtract the yearly credits; divide by the number of periods.\nYearly schedule, %s\n%s" % (p, n, s, money(cr), money(w, 2), money(less), s, "\n".join("over %s: %s" % (money(a), "%d%% of the excess" % round(100 * q) if q <= .1 else "%s plus %d%% of the excess" % (money(bracket_tax(a, S), 2), round(100 * q))) for a, b, q in S[1:])), l, opt, "wages %s %s" % (w, p), "https://www.irs.gov/publications/p15t", {"adjusted_annual_wage": round(adj, 2), "withholding": right})

@family("payroll_tax_check", "payroll", "noul", "injected_error", "compute", "Are the Social Security tax and the Medicare tax on this paycheck right, to the cent?", YN, "The right amounts are computed by code under the rates and the wage base of the year (IRS Publication 15), printed in the content. In half of the paychecks code put in one payroll mistake; the evidence records which. Pay is based on yearly amounts on a public payroll, some of them scaled up to reach the wage base.", ["baton-rouge-employee-pay", "tax-calculator-parameters"], numeric=True, cap=12000, decision="Check employee payroll taxes before a pay run")
def _():
    for x in pay_amounts():
        r = rng("fica", x["uniqueid"], x["year"]); y = r.choice(range(2019, 2028)); base = ss_base(y)
        if h("f", x["uniqueid"], x["year"]) % 3 > 1: continue
        w = cents(x["g"] / 26 * r.choice([1, 1, 2, 3, 4])); near = r.random()
        ytd = cents(w * r.randint(1, 24)) if near < .3 else cents(max(0, base - w * r.uniform(.06, .97))) if near < .8 else cents(max(0, 200000 - w * r.uniform(.06, .97)))
        ss = lambda t, b=base: .062 * min(t, b); me = lambda t: .0145 * t + .009 * max(0, t - 200000); S, M = cents(ss(ytd + w) - ss(ytd)), cents(me(ytd + w) - me(ytd)); T = dict(ss=S, me=M); bad = r.random() < .5; ev = {"social_security": S, "medicare": M}
        if bad:
            slip = lambda t: next((n for n in (round(int(z[:i] + d + z[i + 1:]) / 100, 2) for z in [str(round(t * 100))] for i in r.sample(range(1, len(z)), len(z) - 1) for d in r.sample("0123456789", 10) if d != z[i]) if .5 <= abs(n - t) <= .04 * t), None) if t else None
            c = [("one digit mistyped", "ss", slip(S)), ("one digit mistyped", "me", slip(M)), ("worked out on other wages", "ss", cents(S * r.choice([.96, .97, .98, 1.02, 1.03, 1.04])))]
            if ytd < base < ytd + w: c = [("wage base of the year before", "ss", cents(max(0, ss(ytd + w, ss_base(y - 1)) - ss(ytd, ss_base(y - 1))))), ("tax on the part above the wage base", "ss", cents(.062 * (ytd + w - base)))] * 2 + c
            if ytd < 200000 < ytd + w: c = [("additional Medicare tax left out", "me", cents(.0145 * w)), ("additional Medicare tax on all of the pay", "me", cents(.0235 * w))] + c
            c = [z for z in c if z[2] is not None and abs(z[2] - T[z[1]]) >= .5]
            if not c: continue
            z = r.choice(c); T[z[1]] = z[2]; ev.update(mistake=z[0], shown=z[2])
        yield Cand(x["uniqueid"], "Pay year %d. Employee share, %d rates (IRS Publication 15): Social Security 6.2%% of wages until the year's wages reach %s; Medicare 1.45%% of all wages, plus 0.9%% of the year's wages above $200,000.\n\nWages paid earlier this year: %s\nWages on this paycheck: %s\nSocial Security tax withheld: %s\nMedicare tax withheld: %s" % (y, y, money(base), money(ytd, 2), money(w, 2), money(T["ss"], 2), money(T["me"], 2)), "no" if bad else "yes", None, "wages %s" % w, "https://www.irs.gov/publications/p15", ev)

