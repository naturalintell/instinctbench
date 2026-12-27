"""Pull column-limited samples of the source tables into data/raw/.

Source: huggingface.co/datasets/naturalinc/open-financial-data, pinned to one revision.
Each entry: key -> (table, columns, where, sample rows, max files). Existing files are skipped,
so an interrupted run resumes.
"""
import json, os, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
import duckdb

REPO = "naturalinc/open-financial-data"
REV = open(os.path.join(os.path.dirname(__file__), "REVISION")).read().strip()
BASE = "https://huggingface.co/datasets/%s/resolve/%s/" % (REPO, REV)
RAW = "data/raw"
TXT = "id,title,date,url,substr(text,1,{n}) as text"

S = {
 # banking
 "mdrm": ("fed-mdrm-data-dictionary", "mdrm,item_code,item_name,reporting_forms,series_glossary,substr(description,1,900) as description", "length(description)>60", 0, 9),
 "cra": ("fdic-cra-performance-evaluations.ratings", "*", "rating_points is not null", 0, 9),
 "failed": ("fdic-failed-banks", "*", None, 0, 9),
 "bankfin": ("fdic-bankfind-financials", "ID,CERT,REPDTE,NAME,STALP,ASSET,DEP,EQ,EQR,NETINC,ROA,ROE,LIAB,LNLSNET,NCLNLSR,NIMY,EEFFR,LNLSDEPR,BRO", "ASSET>0 and month(cast(REPDTE as date))=12", 90000, 999),
 # central banks
 "fomc": ("fomc-documents", "id,doc_type,title,date,url,substr(text,4000,24000) as text", "length(text)>6000", 0, 9),
 "discount": ("fed-crisis-facility-transactions.discount-window", '"Loan date","Maturity date","Term","Repayment date","Borrower","Type of credit","Interest rate","Loan amount","Total outstanding credit","Total collateral"', None, 40000, 9),
 "fedpr": ("fed-board-press-releases", "id,doc_type,title,date,url,substr(text,1,3000) as text", None, 0, 9),
 # filings
 "pre": ("sec-financial-statement-data-sets.presentation", "adsh,stmt,tag,version,plabel", "version like 'us-gaap%' and stmt in ('BS','IS','CF','EQ','CI') and hash(adsh)%40=0", None, 9),
 "tags": ("sec-financial-statement-data-sets.tags", "tag,version,datatype,iord,crdr,tlabel,doc", "version in ('us-gaap/2024','us-gaap/2025') and abstract=0 and length(doc)>40", 0, 9),
 "facts": ("sec-financial-statement-data-sets.facts", "adsh,tag,ddate,qtrs,value", "segments is null and coreg is null and uom='USD' and tag in ('Assets','Liabilities','StockholdersEquity','LiabilitiesAndStockholdersEquity','AssetsCurrent','AssetsNoncurrent','LiabilitiesCurrent','LiabilitiesNoncurrent','Revenues','CostOfRevenue','GrossProfit','OperatingExpenses','OperatingIncomeLoss','NetIncomeLoss','NetCashProvidedByUsedInOperatingActivities','NetCashProvidedByUsedInInvestingActivities','NetCashProvidedByUsedInFinancingActivities','CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect','IncomeTaxExpenseBenefit','IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest')", 0, 5),
 "filings": ("sec-financial-statement-data-sets.filings", "adsh,name,form,period,filed,sic", None, 0, 9),
 "insider": ("sec-insider-transactions-data-sets.transactions", "ACCESSION_NUMBER,SECURITY_TITLE,SECURITY_TITLE_FN,TRANS_DATE,TRANS_CODE,TRANS_SHARES,TRANS_PRICEPERSHARE,TRANS_ACQUIRED_DISP_CD,SHRS_OWND_FOLWNG_TRANS,DIRECT_INDIRECT_OWNERSHIP", "hash(ACCESSION_NUMBER)%25=0", 0, 9),
 "insfoot": ("sec-insider-transactions-data-sets.footnotes", "ACCESSION_NUMBER,FOOTNOTE_ID,substr(FOOTNOTE_TXT,1,900) as FOOTNOTE_TXT", "hash(ACCESSION_NUMBER)%25=0", 0, 9),
 # credit
 "cfpb": ("cfpb-consumer-complaints", '"Date received","Product","Sub-product","Issue","Sub-issue","Complaint ID"', '"Sub-issue" is not null and "Date received">=\'2023-09-01\'', 150000, 9),
 "sba": ("sba-7a-504-loans.7a", "LocationID,GrossApproval,SBAGuaranteedApproval,ApprovalDate,TermInMonths,BusinessType,BusinessAge,ProcessingMethod,LoanStatus,RevolverStatus,JobsSupported,GrossChargeOffAmount,ChargeOffDate,PaidInFullDate,NAICSDescription", "ApprovalFY between 2010 and 2020 and LoanStatus in ('P I F','CHGOFF')", 90000, 9),
 # crypto
 "gov": ("cosmos-chain-governance-proposals", "chain,proposal_id,title,substr(summary,1,2500) as summary,message_types,status,yes,no,abstain,no_with_veto,submit_time", None, 0, 9),
 # derivatives
 "cot": ("cftc-commitments-of-traders.legacy-futures", '"Market and Exchange Names" as market,"As of Date in Form YYYY-MM-DD" as d,"Open Interest (All)" as oi,"Noncommercial Positions-Long (All)" as ncl,"Noncommercial Positions-Short (All)" as ncs,"Noncommercial Positions-Spreading (All)" as ncsp,"Commercial Positions-Long (All)" as cl,"Commercial Positions-Short (All)" as cs,"Nonreportable Positions-Long (All)" as nrl,"Nonreportable Positions-Short (All)" as nrs', None, 70000, 9),
 "fcm": ("cftc-fcm-financial-data", "report_month,firm,as_of_date,adjusted_net_capital,net_capital_requirement,excess_net_capital,customer_assets_in_seg,customer_seg_required,excess_funds_in_seg,target_residual_interest_seg", None, 0, 9),
 # regulation
 "frrule": ("federal-register.rules", "id,title,date,author,citation,url,substr(text,1,7000) as text", None, 60000, 9),
 "frnotice": ("federal-register.notices", "id,title,date,author,citation,url,substr(text,1,5000) as text", None, 60000, 9),
 "ecfr": ("ecfr", "id,title,date,author,citation,url,substr(text,1,9000) as text", "length(text)>300", 0, 9),
 "bills": ("congress-gov-bills.bills", "*", "policy_area is not null", 0, 9),
 "billsum": ("congress-gov-bills.summaries", "id,title,date,citation,url,substr(text,1,2500) as text", "length(text)>150", 0, 9),
 # enforcement
 "occ": ("occ-enforcement-actions", "id,title,date,citation,url,substr(text,1,6000) as text", None, 0, 9),
 "ofac": ("ofac-sdn.entries", "*", None, 0, 9), "ofacaka": ("ofac-sdn.aliases", "*", None, 0, 9),
 "doj": ("doj-press-releases", "id,doc_type,title,citation,url,substr(text,1,3500) as text", None, 0, 9),
 "lit": ("sec-litigation-releases", "id,doc_type,title,date,citation,url,substr(text,1,6000) as text", None, 0, 9),
 # entities
 "lei": ("gleif-lei", '"LEI" as lei,"Entity.LegalName" as name,"Entity.LegalName.xmllang" as lang,"Entity.OtherEntityNames.OtherEntityName.1" as other,"Entity.OtherEntityNames.OtherEntityName.1.type" as othertype,"Entity.LegalAddress.Country" as country,"Entity.LegalAddress.City" as city,"Entity.EntityCategory" as category', None, 150000, 2),
 "ch": ("uk-companies-house-bulk", '"CompanyNumber" as num,"CompanyName" as name,"CompanyCategory" as category,"SICCode.SicText_1" as sic,"IncorporationDate" as inc,"PreviousName_1.CompanyName" as prev', "\"SICCode.SicText_1\" not like '%None%'", 120000, 2),
 # fixed income
 "auction": ("treasury-fiscal-data.auctions", "cusip,security_type,security_term,auction_date,issue_date,maturity_date,offering_amt,total_accepted,total_tendered,bid_to_cover_ratio,high_yield,int_rate,reopening,original_security_term", None, 0, 9),
 "yc": ("treasury-yield-curves.par-yields", "*", None, 0, 9),
 # funds
 "nport": ("sec-nport-data-sets.holdings", "ACCESSION_NUMBER,HOLDING_ID,ISSUER_NAME,ISSUER_TITLE,ASSET_CAT,ISSUER_TYPE,CURRENCY_VALUE,PERCENTAGE", "ISSUER_TITLE is not null and hash(HOLDING_ID)%12=0", 0, 1),
 "nmfp": ("sec-nmfp-data-sets.holdings", "ACCESSION_NUMBER,SECURITY_ID,NAMEOFISSUER,TITLEOFISSUER,INVESTMENTCATEGORY", "hash(CUSIP_NUMBER)%14=0", 0, 1),
 "prosp": ("sec-mutual-fund-prospectus-data.narratives", "adsh,tag,series,ddate,substr(value,1,3000) as text", "hash(adsh||series)%8=0 and length(value)>200", 0, 2),
 "fees": ("sec-mutual-fund-prospectus-data.facts", "adsh,tag,ddate,series,otherdims,value", "tag in ('ManagementFeesOverAssets','DistributionAndService12b1FeesOverAssets','OtherExpensesOverAssets','AcquiredFundFeesAndExpensesOverAssets','ExpensesOverAssets','FeeWaiverOrReimbursementOverAssets','NetExpensesOverAssets')", 0, 1),
 # households
 "soc": ("dol-oflc-prevailing-wage-data.occupations", "*", None, 0, 9),
 "wages": ("dol-oflc-prevailing-wage-data.wages", "wage_year,area,soc_code,level1,level2,level3,level4", "level1 is not null and level4 is not null", 60000, 1),
 # insurance
 "storm": ("noaa-storm-events.details", 'EVENT_ID,EPISODE_ID,STATE,YEAR,EVENT_TYPE,INJURIES_DIRECT,INJURIES_INDIRECT,DEATHS_DIRECT,DEATHS_INDIRECT,DAMAGE_PROPERTY,substr(EVENT_NARRATIVE,1,1500) as EVENT_NARRATIVE', "length(EVENT_NARRATIVE)>60", 180000, 2),
 "fema": ("openfema-public-assistance-projects.project-details", "disasterNumber,incidentType,pwNumber,applicationTitle,damageCategoryDescrip,projectAmount,federalShareObligated,stateAbbreviation", "length(applicationTitle)>8", 120000, 9),
 # macro
 "wdiser": ("world-bank-wdi.series", "*", None, 0, 9), "wdi": ("world-bank-wdi.data", "*", None, 0, 9), "wdicty": ("world-bank-wdi.countries", "*", None, 0, 9),
 # pensions
 "schh": ("dol-form-5500-schedules.sch-h", "ACK_ID,TOT_ASSETS_EOY_AMT,TOT_LIABILITIES_EOY_AMT,NET_ASSETS_EOY_AMT,NET_ASSETS_BOY_AMT,TOT_INCOME_AMT,TOT_EXPENSES_AMT,NET_INCOME_AMT", "TOT_ASSETS_EOY_AMT>0 and TOT_LIABILITIES_EOY_AMT>0 and TOT_INCOME_AMT is not null and TOT_EXPENSES_AMT>0", 60000, 1),
 "ppd": ("public-plans-database.plan-years", "ppd_id,plan_name,fy,ActAssets_GASB,ActLiabilities_GASB,ActFundedRatio_GASB,UAAL_GASB,RequiredContribution,PercentReqContPaid,InvestmentReturnAssumption_GASB,InvestmentReturn_1yr", None, 0, 9),
 "proxy": ("nyc-comptroller-pension-holdings.proxy-votes", "company_name,meeting_type,meeting_date,proponent,proposal_number,proposal_text,vote_instruction,vote_against_management", "hash(company_name||meeting_date)%20=0 and length(proposal_text)>12", 0, 9),
 # politics
 "roll": ("house-clerk-roll-call-votes.votes", "*", None, 0, 9),
 "ukint": ("uk-parliament-register-of-interests", "id,mnis_id,category,summary,description,registered,link", None, 0, 9),
 # private markets
 "formd": ("sec-form-d-data-sets.offerings", "ACCESSIONNUMBER,INDUSTRYGROUPTYPE,INVESTMENTFUNDTYPE,TOTALOFFERINGAMOUNT,TOTALAMOUNTSOLD,TOTALREMAINING,MINIMUMINVESTMENTACCEPTED,TOTALNUMBERALREADYINVESTED,SALE_DATE,FEDERALEXEMPTIONS_ITEMS_LIST", None, 0, 9),
 "formdiss": ("sec-form-d-data-sets.issuers", "*", "hash(ACCESSIONNUMBER)%6=0", 0, 9),
 "bdc": ("sec-bdc-data-sets.investments", 'adsh,cik,name,ddate,"Investment, Identifier Axis" as ident,"Investment Owned, Cost" as cost,"Investment Owned, Fair Value" as fv,"Investment Owned, Balance, Principal Amount" as par,"Investment Interest Rate" as rate,"Investment, Basis Spread, Variable Rate" as spread', "\"Investment Owned, Fair Value\" is not null and \"Investment Owned, Cost\">0", 90000, 9),
 # public finance
 "facf": ("federal-audit-clearinghouse.findings", "*", "audit_year>=2019", 0, 9),
 "fact": ("federal-audit-clearinghouse.findings-text", "report_id,audit_year,finding_ref_number,substr(finding_text,1,4000) as finding_text", "length(finding_text)>300", 0, 9),
 "grants": ("grants-gov-opportunities", "OpportunityID,OpportunityTitle,CategoryOfFundingActivity,FundingInstrumentType,CostSharingOrMatchingRequirement,AgencyName,PostDate,AwardCeiling,AwardFloor,substr(Description,1,2500) as Description", "length(Description)>200", 0, 9),
 "ukcf": ("uk-contracts-finder-find-a-tender.releases", "ocid,title,substr(description,1,1500) as description,cpv,cpv_description,main_category,url", "main_category is not null and length(description)>80", 80000, 9),
 "charity": ("uk-charity-commission-register.purposes", "organisation_number,registered_charity_number,linked_charity_number,substr(charitable_objects,1,1500) as charitable_objects", "linked_charity_number=0 and length(charitable_objects)>80", 0, 9),
 "charcls": ("uk-charity-commission-register.classifications", "registered_charity_number,linked_charity_number,classification_type,classification_description", "linked_charity_number=0", 0, 9),
 "f990": ("irs-form-990.returns", "object_id,name,return_type,tax_year,subsection,total_revenue,total_expenses,revenue_less_expenses,total_assets_eoy,total_liabilities_eoy,net_assets_eoy,contributions,program_service_revenue,investment_income,other_revenue", "hash(object_id)%40=0 and total_revenue is not null", 0, 9),
 # public markets
 "asic": ("asic-short-position-reports", '"Date" as d,"Product" as product,"Product Code" as code,"Reported Short Positions" as short,"Total Product in Issue" as issued,"% of Total Product in Issue Reported as Short Positions" as pct', None, 60000, 9),
 "ftd": ("sec-fails-to-deliver", "*", "price is not null", 70000, 1),
 # real estate
 "cll": ("fhfa-conforming-loan-limits", "*", None, 0, 9),
 "ct": ("connecticut-real-estate-sales", "*", "saleamount>20000 and assessedvalue>10000", 90000, 9),
 # research
 "retract": ("retraction-watch-database", '"Record ID" as rid,"Title" as title,"Subject" as subject,"Journal" as journal,"ArticleType" as atype,"RetractionNature" as nature,"Reason" as reason,"RetractionDate" as rdate,"OriginalPaperDate" as odate', None, 0, 9),
 "feds": ("fed-board-feds-working-papers", "id,title,date,url,substr(text,1,9000) as text", None, 0, 9),
 # trade
 "hts": ("usitc-hts-schedule.schedule", "*", None, 0, 9),
 "sched": ("census-trade-code-schedules.import-codes", "*", None, 0, 9),
 # venture
 "nsf": ("nsf-awards", "id,title,dirAbbr,orgLongName,date,transType,substr(abstractText,1,2200) as abstractText", "length(abstractText)>300", 70000, 9),
 "sbir": ("sbir-sttr-awards", '"Award Title" as title,"Agency" as agency,"Phase" as phase,"Program" as program,"Award Year" as year,"Agency Tracking Number" as num,substr("Abstract",1,2000) as abstract', 'length("Abstract")>300', 60000, 9),
 "fdadev": ("openfda-device-bulk.enforcement", "recall_number,event_id,classification,recalling_firm,substr(product_description,1,500) as product_description,substr(reason_for_recall,1,900) as reason_for_recall,recall_initiation_date,center_classification_date", None, 0, 9),
 "fdadrug": ("openfda-drug-bulk.recalls", "recall_number,event_id,classification,recalling_firm,substr(product_description,1,500) as product_description,substr(reason_for_recall,1,900) as reason_for_recall,recall_initiation_date,center_classification_date", None, 0, 9),
 # esg
 "msha": ("msha-open-government-data.accidents", "document_no,mine_id,cal_yr,degree_injury,classification,injury_source,nature_injury,inj_body_part,days_lost,narrative", "length(narrative)>60", 120000, 9),
 "nhtsa": ("nhtsa-complaints-recalls.complaints", "CMPLID,ODINO,MAKETXT,MODELTXT,YEARTXT,CRASH,FIRE,INJURED,COMPDESC,substr(CDESCR,1,1600) as CDESCR", "length(CDESCR)>120 and PROD_TYPE='V'", 120000, 1),
 "nhtsarec": ("nhtsa-complaints-recalls.recalls", "CAMPNO,MAKETXT,COMPNAME,ODATE,NOTES,substr(DESC_DEFECT,1,1200) as DESC_DEFECT,substr(CONEQUENCE_DEFECT,1,600) as CONSEQ", None, 0, 9),
 "ets": ("eu-ets-eutl.compliance", "installation_identifier,registry_code,installation_name,period_year,verified_emissions,allocation,surr_all", "verified_emissions>0 and surr_all is not null", 0, 9),
 "cpsc": ("cpsc-saferproducts-recalls", '"RecallID","RecallDate","Title","Description","URL","Hazards","Products"', None, 0, 9),
}

def files():
    tree = json.loads(urllib.request.urlopen("https://huggingface.co/api/datasets/%s/revision/%s" % (REPO, REV)).read())["siblings"]
    out = {}
    for s in tree:
        p = s["rfilename"].split("/")
        if p[0] == "data" and s["rfilename"].endswith(".parquet"):
            out.setdefault(p[2], []).append(s["rfilename"])
    return out

def pull(key, F):
    out = "%s/%s.parquet" % (RAW, key)
    if os.path.exists(out): return key, "have"
    table, cols, where, n, mx = S[key]
    fs = sorted(F[table]); step = max(1, len(fs) // mx) if mx < len(fs) else 1
    fs = fs[::-1][::step][:mx] if len(fs) > mx else fs
    c = duckdb.connect(); c.sql("install httpfs; load httpfs; set enable_progress_bar=false; set threads=6; set http_retries=6; set http_timeout=120000")
    q = "select %s from read_parquet(%s, union_by_name=true)%s" % (cols, [BASE + f for f in fs], " where " + where if where else "")
    if n: q = "select * from (%s) using sample reservoir(%d rows) repeatable (7)" % (q, n)
    t = time.time()
    c.execute("copy (%s) to '%s.tmp' (format parquet, compression zstd)" % (q, out)); os.rename(out + ".tmp", out)
    return key, "%d rows %.0fs" % (duckdb.execute("select count(*) from '%s'" % out).fetchone()[0], time.time() - t)

def main(keys):
    os.makedirs(RAW, exist_ok=True); F = files()
    def run(k):
        try: return pull(k, F)
        except Exception as e: return k, "ERR " + str(e)[:300]
    with ThreadPoolExecutor(6) as ex:
        for k, r in ex.map(run, keys): print(k, r, flush=True)

if __name__ == "__main__": main(sys.argv[1:] or list(S))
