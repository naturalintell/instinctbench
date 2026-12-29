"""The real_errors config: published records that do not add up or misstate a rule, as published, with correct records paired with some of them."""
import json, os, re
from ..core import *
from .util import rows
from .money_side import HOLD, table, edgar, ST
CORE = os.path.join(os.path.dirname(__file__), "..", "..", "core")
def lines(n): return [json.loads(l) for l in open(os.path.join(CORE, n))]

@family("real_nonprofit_return_error", "public-finance", "noul", "arithmetic", "compute", "Do both relations hold: revenue less expenses = total revenue - total expenses, and net assets = total assets - total liabilities?", HOLD,
        "IRS Form 990 figures exactly as filed. The returns that do not add up are the filers' own errors; each is paired with a return that does.", ["irs-form-990"], numeric=True, balance=1.0, real=True, decision="Accept or reject a filed return")
def _():
    N = {"total_revenue": "Total revenue", "total_expenses": "Total expenses", "revenue_less_expenses": "Revenue less expenses", "total_assets_eoy": "Total assets, end of year", "total_liabilities_eoy": "Total liabilities, end of year", "net_assets_eoy": "Net assets, end of year"}
    for x in rows("select * from {f990} where total_liabilities_eoy>500 and total_expenses>1000"):
        if any(x[k] is None for k in N): continue
        z = [float(x[k]) for k in N]; bad = [abs(z[0] - z[1] - z[2]), abs(z[3] - z[4] - z[5])]
        if max(bad) > 1 and max(bad) < 10: continue     # rounding, not an error
        if max(bad) <= 1 and rng("r990", x["object_id"]).random() > .03: continue
        yield Cand("990:%s" % x["object_id"], table("Form %s, tax year %s" % (x["return_type"], x["tax_year"]), [(N[k], float(x[k])) for k in N]), "no" if max(bad) > 1 else "yes", None, str(x["object_id"]), "https://www.irs.gov/charities-non-profits/form-990-series-downloads", {"revenue_gap": z[0] - z[1] - z[2], "net_assets_gap": z[3] - z[4] - z[5]})

@family("real_balance_sheet_mismatch", "company-filings", "noul", "arithmetic", "read", "Do the two totals of this balance sheet agree, as they must?", {"yes": "Total assets equal total liabilities and equity.", "no": "The two totals differ."},
        "Values exactly as the company tagged them in XBRL. The mismatches are the companies' own errors; each is paired with a filing that agrees.", ["sec-financial-statement-data-sets"], numeric=True, balance=1.0, real=True, decision="Accept or reject a filed statement")
def _():
    for x in rows("""with t as (select adsh,ddate,qtrs,max(value) filter(where tag='Assets') a,max(value) filter(where tag='LiabilitiesAndStockholdersEquity') l,count(distinct value) filter(where tag='Assets') na,count(distinct value) filter(where tag='LiabilitiesAndStockholdersEquity') nl
        from {facts} group by 1,2,3) select t.*,f.name,f.form from t left join {filings} f using(adsh) where a>1000 and na=1 and nl=1"""):
        g = abs(x["a"] - x["l"])
        if 0 < g < 10 or (g == 0 and rng("rbs", x["adsh"], x["ddate"]).random() > .01): continue
        yield Cand("adsh:" + x["adsh"], "%s, %s, balance sheet at %s\nTotal assets: %s\nTotal liabilities and equity: %s" % (x["name"], x["form"], x["ddate"], money(x["a"]), money(x["l"])), "no" if g else "yes", None, x["adsh"], edgar(x["adsh"]), {"gap": x["a"] - x["l"]})

@family("real_filing_error_term", "company-filings", "choice", "later_record", "compute", "The accounting identity should hold for the listed terms of this filing, but the signed sum is not zero beyond rounding. One reported value is wrong. Which term carries the error?", {},
        "The one term for which a later filing by the same company reports a different value that makes the identity hold. This shows which term the company changed, not why it changed it.", ["sec-financial-statement-data-sets"], numeric=True, real=True, decision="Pick the figure to check against the filing")
def _():
    for x in lines("filing_error_term.jsonl"): yield Cand("adsh:" + x["accn"], x["state"], x["label"], x["options"], x["accn"], "https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=%s" % x["cik"], {"cause": x["cause"], **x["proof"]})

@family("real_cfr_amendment_error", "regulation", "noul", "arithmetic", "verify", "Is the candidate text exactly what the section should say after the Federal Register instruction is applied to the text before the amendment?", {},
        "Errors found in the published Code of Federal Regulations, each paired with the corrected text. Code found them by applying the Federal Register instruction and comparing. Of the 190 cases, the agency later corrected 74, and 113 were still in the published text when checked. Reviewed by AI systems, including the agent that built the set, not by lawyers.", ["ecfr", "federal-register"], numeric=True, real=True, decision="Check a consolidated legal text")
def _():
    for x in lines("cfr_amendment.jsonl"): yield Cand("fr:" + x["doc"], x["state"], x["label"], x["options"], x["id"], "https://www.federalregister.gov/d/" + x["doc"], {k: x[k] for k in ("pair", "error_class", "citation", "fixed_on", "still_live")})
