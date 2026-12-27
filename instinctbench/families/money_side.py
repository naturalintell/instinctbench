"""Families from banking, filings, funds, markets and other financial tables."""
import datetime as dt, re
from collections import defaultdict
from ..core import *
from .util import rows, YN

HOLD = {"yes": "Every stated relation holds within rounding.", "no": "At least one shown number breaks a stated relation."}

def table(title, pairs, d=0, cur="$"):
    f = (lambda x: money(x, d)) if cur else (lambda x: num(x, d))
    return title + "\n" + "\n".join("%s: %s" % (k, f(v) if isinstance(v, (int, float)) else v) for k, v in pairs)

def inject(key, vals, p=.5):
    """vals: dict name -> number. Returns (new dict, changed name or None, record)."""
    r = rng("inject", key); vals = {k: float(v) for k, v in vals.items()}
    if r.random() > p: return vals, None, {}
    k = r.choice([k for k in vals if abs(vals[k]) >= 100] or list(vals))
    for _ in range(20):                                 # a minus sign on an amount that cannot be negative would give the answer away
        n, kind = corrupt(r, vals[k], [v for a, v in vals.items() if a != k and v != vals[k]])
        if n >= 0 or re.search(r"(?i)net |income|excess|revenue less|equity", k): break
    out = dict(vals); out[k] = n
    return out, k, {"changed": k, "published": vals[k], "shown": n, "kind": kind}

# ------------------------------------------------------------------ banking
@family("bank_item_for_definition", "banking", "choice", "publisher_field", "match",
        "Which regulatory report item does this definition describe?", {},
        "The item name the Federal Reserve's data dictionary (MDRM) gives for the definition. Wrong options are items of the same report form.",
        ["fed-mdrm-data-dictionary"], decision="Map a bank's data field to the regulatory report item")
def _():
    by = defaultdict(list); R = []; D = defaultdict(set)
    for x in rows("select distinct item_code,item_name,reporting_forms,description,series_glossary from {mdrm} where length(item_name) between 8 and 160"):
        by[x["reporting_forms"]].append(x["item_name"]); R.append(x); D[x["item_name"]].add(clean(x["description"], 700))
    for x in R:
        pool = sorted(set(by[x["reporting_forms"]]) - {x["item_name"]}); me = D[x["item_name"]]; pool = [p for p in pool if not D[p] & me]   # items that share a definition cannot be told apart
        if len(pool) < 8: continue
        d = clean(x["description"], 700)
        if x["item_name"].lower() in d.lower(): continue
        r = rng("mdrm", x["item_code"], x["reporting_forms"], x["item_name"]); w = set(re.findall(r"[A-Z]{4,}", x["item_name"]))
        near = sorted(r.sample(pool, min(60, len(pool))), key=lambda p: -len(w & set(re.findall(r"[A-Z]{4,}", p))))[:5]
        o, l = lettered(r, x["item_name"], near)
        yield Cand("mdrm:" + x["item_code"], "Report form: %s\nDefinition: %s" % (x["reporting_forms"], d), l, o, x["item_code"], "https://www.federalreserve.gov/apps/mdrm/", {"item_name": x["item_name"]})

@family("bank_balance_sheet_check", "banking", "noul", "injected_error", "compute",
        "Do total assets equal total liabilities plus total equity capital in this bank call report extract?", HOLD,
        "FDIC BankFind year-end figures. Half are shown as published; in the other half code changed one figure. Only reports whose published figures balance are used.",
        ["fdic-bankfind-financials"], numeric=True, decision="Accept or reject an extracted balance sheet")
def _():
    for x in rows("select * from {bankfin} where LIAB>0 and EQ>0 and abs(ASSET-LIAB-EQ)<=1"):
        v, k, e = inject(x["ID"], {"Total assets": x["ASSET"], "Total liabilities": x["LIAB"], "Total equity capital": x["EQ"]})
        yield Cand("fdic:%s" % x["CERT"], table("%s, %s. Call report at %s, thousands of dollars" % (x["NAME"], x["STALP"], x["REPDTE"]), list(v.items()) + [("Total deposits", float(x["DEP"] or 0))]),
                   "no" if k else "yes", None, x["ID"], "https://banks.data.fdic.gov/", e)

@family("bank_fails_within_two_years", "banking", "noul", "later_record", "forecast",
        "Did this bank fail within two years after the report date?", {"yes": "The FDIC lists it as a failure or assistance case within 24 months.", "no": "It is not on the FDIC failure list in that window."},
        "The FDIC list of failed banks, joined by certificate number. The bank's name is withheld so the answer cannot be recalled.",
        ["fdic-bankfind-financials", "fdic-failed-banks"], numeric=True, balance=1.5, decision="Flag counterparties for credit review")
def _():
    for x in rows("""select f.*, min(cast(b.FAILDATE as date)) fd from {bankfin} f left join {failed} b on try_cast(b.CERT as bigint)=f.CERT and cast(b.FAILDATE as date)>cast(f.REPDTE as date)
        and cast(b.FAILDATE as date)<=cast(f.REPDTE as date)+interval 24 month where year(cast(f.REPDTE as date)) between 1984 and 2023 and f.EQR is not null and f.ROA is not null group by all"""):
        yr = str(x["REPDTE"])[:4]
        if x["fd"] is None and rng("bf", x["ID"]).random() > .12: continue
        p = [("Total assets, thousands", money(x["ASSET"])), ("Equity capital to assets", "%.2f%%" % x["EQR"]), ("Return on assets", "%.2f%%" % x["ROA"])]
        for lab, c in (("Noncurrent loans to loans", "NCLNLSR"), ("Net interest margin", "NIMY"), ("Efficiency ratio", "EEFFR"), ("Net loans to deposits", "LNLSDEPR")):
            if x[c] is not None: p.append((lab, "%.2f%%" % x[c]))
        p.append(("Net income, thousands", money(x["NETINC"] or 0)))
        yield Cand("fdic:%s" % x["CERT"], table("US bank in %s, year-end %s" % (x["STALP"], yr), p), "yes" if x["fd"] else "no", None, x["ID"], "https://banks.data.fdic.gov/", {"failed_on": str(x["fd"]) if x["fd"] else None, "bank": x["NAME"]})

@family("bank_highest_capital_ratio", "banking", "choice", "arithmetic", "compute",
        "Which bank has the highest ratio of equity capital to total assets?", {},
        "Equity divided by assets, computed from the FDIC figures shown.", ["fdic-bankfind-financials"], numeric=True, cap=16000, decision="Rank institutions on a ratio not in the data")
def _():
    buf = defaultdict(list)
    for x in rows("select ID,CERT,REPDTE,ASSET,EQ from {bankfin} where EQ>0 and ASSET>20000"):
        k = (x["REPDTE"], split_of("fdic:%s" % x["CERT"])); buf[k].append(x)
        if len(buf[k]) == 4:
            b = buf.pop(k); q = [y["EQ"] / y["ASSET"] for y in b]; s = sorted(q)
            if s[-1] - s[-2] < .004: continue
            st = "Year-end %s, thousands of dollars\n" % str(x["REPDTE"])[:4] + "\n".join("Bank %s: total assets %s, equity capital %s" % (LET[i], num(y["ASSET"]), num(y["EQ"])) for i, y in enumerate(b))
            yield Cand("fdic:%s" % b[0]["CERT"], st, LET[q.index(s[-1])], {LET[i]: "Bank " + LET[i] for i in range(4)}, ",".join(str(y["ID"]) for y in b), "https://banks.data.fdic.gov/", {"ratios": [round(z, 5) for z in q], "same_split_checked": True})

# ------------------------------------------------------------------ central banks
FOMC = {"transcript": "Verbatim transcript of a Federal Open Market Committee meeting", "greenbook": "Greenbook or Tealbook: staff economic forecast and analysis", "bluebook": "Bluebook: staff monetary policy alternatives",
        "minutes": "Minutes or record of policy actions", "beige-book": "Beige Book or Redbook: regional reports on business conditions", "memorandum": "Memorandum of discussion (summarised who-said-what, 1967 to 1976)"}
FM = {"transcript": "transcript", "conference-call": "transcript", "greenbook": "greenbook", "tealbook": "greenbook", "greenbook-supplement": "greenbook", "bluebook": "bluebook", "minutes": "minutes", "historical-minutes": "minutes",
      "record-of-policy-actions": "minutes", "beige-book": "beige-book", "redbook": "beige-book", "memorandum-of-discussion": "memorandum"}
def chunks(t, n, k, key):
    t = clean(t); r = rng("chunk", key); out = []
    if len(t) < n: return [t] if len(t) > 400 else []
    pos = list(range(0, len(t) - n + 1, n)); r.shuffle(pos)
    for p in pos[:k]:
        c = t[p:p + n]; c = c[c.find(" ") + 1:c.rfind(" ")]
        if sum(ch.isalpha() for ch in c) > .6 * len(c): out.append(c)
    return out

@family("fed_document_type", "central-banks", "choice", "publisher_field", "classify",
        "Which kind of Federal Reserve policy document does this passage come from?", FOMC,
        "The document series under which the Board of Governors published the file.", ["fomc-documents"], decision="Route an archive page to the right collection")
def _():
    for x in rows("select * from {fomc}"):
        if x["doc_type"] in FM:
            for i, c in enumerate(chunks(x["text"], 1100, 8, x["id"])):
                c = re.sub(r"(?i)green ?book|blue ?book|teal ?book|beige ?book|red ?book|transcript|minutes|memorandum of discussion|class (i|ii) fomc|record of policy actions", "[...]", c)
                yield Cand(x["id"], c, FM[x["doc_type"]], None, x["id"], x["url"], {"doc_type": x["doc_type"], "title": x["title"]})

@family("fed_release_topic", "central-banks", "choice", "publisher_field", "classify", "Under which heading did the Federal Reserve Board publish this press release?",
        {"banking-regulation": "Banking and consumer regulatory policy", "enforcement": "Enforcement actions", "orders": "Orders on banking applications", "monetary-policy": "Monetary policy", "other": "Other announcements"},
        "The press release category on federalreserve.gov.", ["fed-board-press-releases"], decision="Route a regulator's release to a desk")
def _():
    for x in rows("select * from {fedpr}"):
        yield Cand(x["id"], clean(x["title"] + "\n" + x["text"], 1200), x["doc_type"].split("/")[1], None, x["id"], x["url"], {"doc_type": x["doc_type"]})

@family("discount_window_record_check", "central-banks", "noul", "injected_error", "compute",
        "Is the maturity date equal to the loan date plus the stated term in calendar days?", {"yes": "The dates and the term agree.", "no": "The dates and the term do not agree."},
        "Federal Reserve discount window loan records. In half of them code moved one date or changed the term.", ["fed-crisis-facility-transactions"], numeric=True, decision="Validate a loan tape")
def _():
    for i, x in enumerate(rows('select distinct * from {discount}')):
        try: a, b, t = dt.date.fromisoformat(str(x["Loan date"])[:10]), dt.date.fromisoformat(str(x["Maturity date"])[:10]), int(x["Term"])
        except Exception: continue
        if (b - a).days != t: continue
        key = "%s|%s|%s|%s" % (x["Borrower"], a, b, x["Loan amount"]); r = rng("dw", key); e = {}; A, B, T = a, b, t
        if r.random() < .5:
            w = r.choice("abt"); s = r.choice([-7, -3, -2, -1, 1, 2, 3, 7, 30])
            if w == "a": A = a - dt.timedelta(abs(s))
            elif w == "b": B = b + dt.timedelta(abs(s))
            else: T = t + abs(s)
            e = {"changed": {"a": "loan date", "b": "maturity date", "t": "term"}[w], "published": [str(a), str(b), t]}
        st = "Borrower: %s\nCredit: %s at %s%%\nLoan amount, thousands: %s\nLoan date: %s\nMaturity date: %s\nTerm: %d days" % (x["Borrower"], x["Type of credit"], x["Interest rate"], money(x["Loan amount"] or 0), A.strftime("%B %d, %Y"), B.strftime("%B %d, %Y"), T)
        yield Cand("dw:" + str(x["Borrower"]), st, "no" if e else "yes", None, key, "https://www.federalreserve.gov/regreform/discount-window.htm", e)

# ------------------------------------------------------------------ claim against source passage (several publishers)
CLAIM = {"yes": "Every number in the statement has the value the passage gives, whatever form it is printed in.", "no": "A number in the statement has a different value from the passage."}
def claims(q, idk, n, k, urlk="url", grp=None):
    for x in rows(q):
        gid = grp(x) if grp else x[idk]
        for ci, c in enumerate(chunks(x["text"], n, k, x[idk])):
            ss = [s for s in sentences(c)[1:-1] if 60 < len(s) < 420 and len(NUM.findall(s)) >= 1 and c.count(s[:40]) == 1 or 0]
            if not ss: continue
            r = rng("claim", x[idk], ci); s = r.choice(ss); e = {}; claim = s; back = {}
            if r.random() < .5:
                z = swap_number(r, s, c)
                if not z: continue
                claim, old, new = z; e = {"published": old, "shown": new}
            claim = restate(r, claim); back = {"sentence": s}
            yield Cand(gid, "PASSAGE\n%s\n\nSTATEMENT\n%s" % (c, claim), "no" if e else "yes", None, "%s#%d" % (x[idk], ci), x.get(urlk) or "", {**e, **back})
CQ = "Does the statement agree with the passage on every number, date and amount?"
CL = "%s Half of the statements are a sentence of the passage; in the other half code replaced one number, often with another number from the same passage. In both halves code may print numbers and dates in another form ($2 million for $2,000,000)."
for nm, vert, q, idk, n, k, src, what in [
    ("claim_vs_fed_document", "central-banks", "select * from {fomc}", "id", 2200, 6, "fomc-documents", "Federal Open Market Committee documents."),
    ("claim_vs_sec_complaint", "enforcement-legal", "select * from {lit}", "id", 1900, 3, "sec-litigation-releases", "SEC complaints, orders and judgments."),
    ("claim_vs_doj_release", "enforcement-legal", "select * from {doj}", "id", 1900, 1, "doj-press-releases", "US Department of Justice press releases."),
    ("claim_vs_regulation", "regulation", "select * from {ecfr}", "id", 2200, 2, "ecfr", "Sections of the Code of Federal Regulations."),
    ("claim_vs_prospectus", "funds", "select adsh||':'||series||':'||tag as id, 'https://www.sec.gov/Archives/edgar/data/' as url, * from {prosp}", "id", 1700, 1, "sec-mutual-fund-prospectus-data", "Mutual fund prospectus text filed with the SEC."),
    ("claim_vs_fed_paper", "research-text", "select * from {feds}", "id", 2200, 4, "fed-board-feds-working-papers", "Federal Reserve Board working papers.")]:
    family(nm, vert, "noul", "injected_error", "verify", CQ, CLAIM, CL % what, [src], decision="Check a generated sentence against its source before it is used")(lambda q=q, idk=idk, n=n, k=k: claims(q, idk, n, k))

# ------------------------------------------------------------------ company filings
@family("xbrl_tag_for_definition", "company-filings", "choice", "publisher_field", "match", "Which US GAAP element does this definition describe?", {},
        "The element whose documentation text this is in the FASB US GAAP taxonomy. Wrong options are elements with overlapping names.", ["sec-financial-statement-data-sets"], decision="Tag a reported figure")
def _():
    T = {x["tag"]: x for x in rows("select * from {tags} order by version")}
    tok = {t: set(re.findall(r"[A-Z][a-z]+", t)) for t in T}; idx = defaultdict(list)
    for t, w in tok.items():
        for a in w: idx[a].append(t)
    for t, x in T.items():
        r = rng("tag", t); c = set()
        for a in sorted(tok[t], key=lambda a: len(idx[a]))[:5]: c |= set(r.sample(idx[a], min(40, len(idx[a]))))
        c = {b for b in c - {t} if T[b]["doc"] != x["doc"]}; near = sorted(c, key=lambda b: (-len(tok[b] & tok[t]) / len(tok[b] | tok[t]), b))[:5]
        if len(near) < 5: continue
        o, l = lettered(r, t, near)
        yield Cand("gaap:" + t, clean(x["doc"], 900), l, o, t, "https://xbrl.fasb.org/", {"version": x["version"], "label": x["tlabel"]})

@family("xbrl_debit_or_credit", "company-filings", "choice", "publisher_field", "classify", "What is the normal balance of this monetary accounting element?", {"debit": "Debit balance", "credit": "Credit balance"},
        "The balance attribute in the FASB US GAAP taxonomy.", ["sec-financial-statement-data-sets"], decision="Set the sign of an extracted figure")
def _():
    for t, x in {x["tag"]: x for x in rows("select * from {tags} where crdr in ('D','C') order by version")}.items():
        yield Cand("gaap:" + t, "%s\n%s" % (x["tlabel"], clean(x["doc"], 700)), {"D": "debit", "C": "credit"}[x["crdr"]], None, t, "https://xbrl.fasb.org/", {"tag": t})

ST = {"BS": "Balance sheet", "IS": "Income statement", "CF": "Cash flow statement", "EQ": "Statement of changes in equity", "CI": "Statement of comprehensive income"}
@family("line_item_statement", "company-filings", "choice", "publisher_field", "classify", "On which primary financial statement did the company present this line?", ST,
        "The statement code of the line in the company's own XBRL presentation. Labels that companies place on more than one statement are left out.", ["sec-financial-statement-data-sets"], cap=20000, decision="Place an extracted line item")
def _():
    seen = defaultdict(set); keep = {}
    for x in rows("select plabel,stmt,min(adsh) adsh,min(tag) tag from {pre} where length(plabel) between 12 and 160 group by all"):
        seen[x["plabel"].lower()].add(x["stmt"]); keep[x["plabel"].lower()] = x
    for k, x in sorted(keep.items()):
        if len(seen[k]) == 1: yield Cand("adsh:" + x["adsh"], x["plabel"], x["stmt"], None, x["adsh"], "", {"tag": x["tag"]})

@family("line_item_tag", "company-filings", "choice", "publisher_field", "match", "Which US GAAP element did the company use for this line?", {},
        "The company's own XBRL tag for the line. Wrong options are other tags on the same statement of the same filing.", ["sec-financial-statement-data-sets"], decision="Tag a reported figure")
def _():
    by = defaultdict(dict)
    for x in rows("select adsh,stmt,tag,plabel from {pre} where length(plabel)>6 order by adsh,stmt,tag"): by[x["adsh"], x["stmt"]][x["tag"]] = x["plabel"]
    for (a, s), d in by.items():
        if len(d) < 6: continue
        r = rng("lit", a, s)
        for t in r.sample(sorted(d), min(2, len(d))):
            if sum(1 for v in d.values() if v.lower() == d[t].lower()) > 1: continue
            w = set(re.findall(r"[A-Z][a-z]+", t)); near = sorted((b for b in d if b != t), key=lambda b: (-len(w & set(re.findall(r"[A-Z][a-z]+", b))), b))[:5]
            o, l = lettered(r, t, near)
            yield Cand("adsh:" + a, "%s line: %s" % (ST[s], d[t]), l, o, a, "", {"tag": t})

EQS = [("bs", ["LiabilitiesAndStockholdersEquity", "Assets"], lambda v: abs(v["LiabilitiesAndStockholdersEquity"] - v["Assets"])),]
L3 = {"Assets": "Total assets", "Liabilities": "Total liabilities", "StockholdersEquity": "Stockholders' equity", "AssetsCurrent": "Total current assets", "Revenues": "Revenues", "CostOfRevenue": "Cost of revenue", "GrossProfit": "Gross profit",
      "OperatingExpenses": "Operating expenses", "OperatingIncomeLoss": "Operating income (loss)", "NetCashProvidedByUsedInOperatingActivities": "Net cash from operating activities", "NetCashProvidedByUsedInInvestingActivities": "Net cash from investing activities",
      "NetCashProvidedByUsedInFinancingActivities": "Net cash from financing activities", "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect": "Net change in cash"}
A3 = ("Assets", "Liabilities", "StockholdersEquity"); G5 = ("Revenues", "CostOfRevenue", "GrossProfit", "OperatingExpenses", "OperatingIncomeLoss")
C4 = tuple(k for k in L3 if k.startswith("NetCash")) + ("CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalentsPeriodIncreaseDecreaseIncludingExchangeRateEffect",)
def filing_sets():
    by = defaultdict(dict)
    for x in rows("select adsh,ddate,qtrs,tag,any_value(value) v from {facts} where value is not null group by adsh,ddate,qtrs,tag having count(distinct value)=1"): by[x["adsh"], str(x["ddate"]), x["qtrs"]][x["tag"]] = x["v"]
    nm = {x["adsh"]: x for x in rows("select adsh,name,form from {filings}")}
    for (a, d, q), f in sorted(by.items(), key=lambda z: (z[0][0], z[0][1], str(z[0][2]))): yield a, d, q, f, nm.get(a, {"name": "Company", "form": "filing"})
def edgar(a): return "https://www.sec.gov/Archives/edgar/data/" + a[:10].lstrip("0") + "/" + a.replace("-", "")

@family("filing_totals_check", "company-filings", "noul", "injected_error", "compute",
        "Do all of these relations hold, where the lines are shown: assets = liabilities + equity; gross profit = revenues - cost of revenue; operating income = gross profit - operating expenses; net change in cash = operating + investing + financing cash flows?", HOLD,
        "Figures the company tagged in XBRL. Only sets whose published figures satisfy the relations are used; in half of them code changed one figure.", ["sec-financial-statement-data-sets"], numeric=True, decision="Accept or reject figures extracted from a filing")
def _():
    for a, d, q, f, m in filing_sets():
        for K, ok in ((A3, lambda v: v[0] - v[1] - v[2]), (G5, lambda v: abs(v[0] - v[1] - v[2]) + abs(v[2] - v[3] - v[4])), (C4, lambda v: v[0] + v[1] + v[2] - v[3])):
            if not all(k in f for k in K): continue
            v = [f[k] for k in K]
            if abs(ok(v)) > max(2, 1e-7 * max(map(abs, v))) or min(abs(z) for z in v) < 1000: continue
            s, k, e = inject(a + d + str(q) + K[0], {L3[k]: f[k] for k in K})
            yield Cand("adsh:" + a, table("%s, %s, %s" % (m["name"], m["form"], ("at " + d) if str(q) in ("0", "0.0") else "period of %s quarter(s) to %s" % (int(float(q)), d)), s.items()), "no" if k else "yes", None, a, edgar(a), e)

@family("filing_which_figure_is_wrong", "company-filings", "choice", "injected_error", "compute",
        "Exactly one of these figures was changed after filing. The filed figures satisfy: gross profit = revenues - cost of revenue, and operating income = gross profit - operating expenses. Which figure was changed?", {},
        "Figures the company tagged in XBRL, one of them changed by code. Only the changes that the two relations pin to one figure or one pair are used; options are figures the relations can separate.", ["sec-financial-statement-data-sets"], numeric=True, decision="Send the right cell back for re-keying")
def _():
    for a, d, q, f, m in filing_sets():
        if not all(k in f for k in G5): continue
        v = [f[k] for k in G5]
        if abs(v[0] - v[1] - v[2]) + abs(v[2] - v[3] - v[4]) > 2 or min(map(abs, v)) < 1000: continue
        r = rng("wfw", a, d, q); k = r.choice(["GrossProfit", "GrossProfit", "Revenues", "OperatingExpenses"]); n, kind = corrupt(r, f[k]); s = dict(f); s[k] = n
        # a break in both relations is gross profit; in the first only, revenue or cost; in the second only, expenses or operating income
        o = {"A": "Gross profit", "B": "Revenues or cost of revenue", "C": "Operating expenses or operating income"}
        yield Cand("adsh:" + a, table("%s, %s, period to %s" % (m["name"], m["form"], d), [(L3[z], s[z]) for z in G5]), {"GrossProfit": "A", "Revenues": "B", "OperatingExpenses": "C"}[k], o, a, edgar(a), {"changed": k, "published": f[k], "shown": n, "kind": kind})

IC = {"P": "Open market or private purchase", "S": "Open market or private sale", "A": "Grant or award from the company", "M": "Exercise or conversion of a derivative such as an option or RSU", "F": "Shares withheld or delivered to pay an exercise price or tax",
      "G": "Bona fide gift", "C": "Conversion of a convertible security", "J": "Other acquisition or disposition, described in a footnote", "D": "Return of shares to the company"}
@family("insider_transaction_code", "company-filings", "choice", "publisher_field", "classify", "Which transaction code did the insider report on Form 4 for this transaction?", IC,
        "The transaction code box of the filed form.", ["sec-insider-transactions-data-sets"], decision="Separate signal trades from tax withholding")
def _():
    F = {(x["ACCESSION_NUMBER"], x["FOOTNOTE_ID"]): x["FOOTNOTE_TXT"] for x in rows("select * from {insfoot}")}
    seen = set(); one = {x["a"] for x in rows("select ACCESSION_NUMBER a from {insider} group by 1 having count(distinct TRANS_CODE)=1")}   # footnotes belong to the form, so forms with several codes are left out
    for x in rows("select * from {insider} where SECURITY_TITLE_FN is not null or ACCESSION_NUMBER is not null order by ACCESSION_NUMBER"):
        a, c = x["ACCESSION_NUMBER"], x["TRANS_CODE"]
        if c not in IC or a not in one or (a, c) in seen: continue
        n = [clean(F[a, "F%d" % i], 420) for i in range(1, 4) if (a, "F%d" % i) in F]; n = [z for z in n if len(z) > 30]
        if not n: continue
        seen.add((a, c))
        st = "Security: %s\nShares: %s, %s\nPrice per share: %s\nFootnotes of the form:\n%s" % (x["SECURITY_TITLE"], num(x["TRANS_SHARES"] or 0), {"A": "acquired", "D": "disposed of"}.get(x["TRANS_ACQUIRED_DISP_CD"], "not stated"), money(x["TRANS_PRICEPERSHARE"], 2) if x["TRANS_PRICEPERSHARE"] else "none stated", "\n".join("- " + z for z in n))
        yield Cand("adsh:" + a, st, c, None, a, edgar(a), {"code": c})

# ------------------------------------------------------------------ credit
CP = ["Credit reporting or other personal consumer reports", "Debt collection", "Mortgage", "Credit card", "Checking or savings account", "Student loan", "Money transfer, virtual currency, or money service", "Vehicle loan or lease", "Payday loan, title loan, personal loan, or advance loan", "Prepaid card"]
CPK = ["credit_reporting", "debt_collection", "mortgage", "credit_card", "deposit_account", "student_loan", "money_transfer", "vehicle_loan", "personal_loan", "prepaid_card"]
@family("complaint_product", "credit", "choice", "publisher_field", "classify", "Which product is this consumer complaint about?", dict(zip(CPK, CP)),
        "The product the consumer selected on the CFPB complaint form. Only issue and sub-issue pairs that occur under one product are used.", ["cfpb-consumer-complaints"], cap=6000, decision="Route a complaint")
def _():
    for x in rows('select "Issue" i,"Sub-issue" s,list(distinct "Product") p,min("Complaint ID") id,count(*) n from {cfpb} group by all having len(p)=1'):
        if x["p"][0] in CP: yield Cand("cfpb:%s|%s" % (x["i"], x["s"]), "Issue: %s\nDetail: %s" % (x["i"], x["s"]), CPK[CP.index(x["p"][0])], None, str(x["id"]), "https://www.consumerfinance.gov/data-research/consumer-complaints/", {"complaints_with_this_pair": x["n"]})

@family("sba_loan_charged_off", "credit", "noul", "later_record", "forecast", "Was this small business loan later charged off?", {"yes": "The lender charged the loan off.", "no": "The loan was paid in full."},
        "The final loan status in the SBA's 7(a) file, recorded years after approval. Borrower and lender names are withheld. The loan term is left out because the SBA file rewrites it after a default, which would give the answer away.", ["sba-7a-504-loans"], balance=1.0, numeric=True, decision="Triage applications for manual underwriting")
def _():
    for x in rows("select * from {sba}"):
        st = "SBA 7(a) loan approved %s\nAmount: %s, of which guaranteed: %s\nIndustry: %s\nBusiness: %s; %s\nProgramme: %s\nRevolving: %s\nJobs supported: %s" % (str(x["ApprovalDate"])[:7], money(x["GrossApproval"]), money(x["SBAGuaranteedApproval"]), x["NaicsDescription"] or "not stated", (x["BusinessType"] or "").capitalize(), x["BusinessAge"] or "age not stated", x["ProcessingMethod"], "yes" if x["RevolverStatus"] in ("Y", "1") else "no", num(x["JobsSupported"] or 0))
        yield Cand("sba:%s|%s|%s" % (x["LocationID"], x["ApprovalDate"], x["GrossApproval"]), st, "yes" if x["LoanStatus"] == "CHGOFF" else "no", None, "", "https://data.sba.gov/", {"status": x["LoanStatus"]})

@family("sba_guarantee_within_cap", "credit", "noul", "arithmetic", "compute", "Rule: the guaranteed share may not exceed 85% of a loan of $150,000 or less, or 75% of a larger loan. Is this loan within the rule?", {"yes": "The guaranteed share is within the limit.", "no": "The guaranteed share is above the limit."},
        "Guaranteed amount divided by approved amount, computed from the SBA record and compared with the limit in the question.", ["sba-7a-504-loans"], numeric=True, decision="Apply a policy limit")
def _():
    for x in rows("select distinct GrossApproval g,SBAGuaranteedApproval s,ApprovalDate d,ProcessingMethod m from {sba} where s>0"):
        q = x["s"] / x["g"]; lim = .85 if x["g"] <= 150000 else .75; r = rng("cap", x["g"], x["s"], x["d"]); s = x["s"]
        if q <= lim + 1e-9 and r.random() < .5: s = round(x["g"] * (lim + r.choice([.02, .04, .05, .1])), -2)
        yield Cand("sbacap:%s|%s" % (x["g"], x["d"]), "Loan approved: %s\nGuaranteed by the SBA: %s\nProcessing: %s" % (money(x["g"]), money(s), x["m"]), "yes" if s / x["g"] <= lim + 1e-9 else "no", None, "", "https://data.sba.gov/", {"share": round(s / x["g"], 4), "published_guarantee": x["s"]})

# ------------------------------------------------------------------ crypto
GM = [("software_upgrade", "Schedule a software upgrade of the chain", r"SoftwareUpgrade"), ("community_spend", "Pay funds out of the community pool", r"CommunityPoolSpend"), ("parameter_change", "Change chain parameters", r"ParameterChange|MsgUpdateParams"),
      ("ibc_client", "Recover or update an expired IBC client", r"ClientUpdate|RecoverClient"), ("contract", "Store, run or administer a smart contract", r"wasm"), ("text", "Text only: signals an opinion and executes nothing", r"TextProposal")]
@family("chain_proposal_type", "crypto", "choice", "publisher_field", "classify", "What would this governance proposal do on chain if it passed?", {a: b for a, b, _ in GM},
        "The message type inside the proposal transaction. Proposals with several kinds of message are left out.", ["cosmos-chain-governance-proposals"], decision="Decide which proposals need a security review")
def _():
    for x in rows("select * from {gov} where length(summary)>60"):
        k = [a for a, _, p in GM if re.search(p, x["message_types"] or "")]
        if len(k) == 1: yield Cand("gov:%s:%s" % (x["chain"], x["proposal_id"]), clean("%s\n%s" % (x["title"], x["summary"]), 1500), k[0], None, "%s/%s" % (x["chain"], x["proposal_id"]), "", {"message_types": x["message_types"]})

@family("chain_vote_tally", "crypto", "noul", "arithmetic", "compute", "Rule: the proposal passes if more than half of the yes, no and veto votes are yes, and the veto votes are at most 33.4% of all votes including abstentions. By this rule, does it pass?", {"yes": "It passes.", "no": "It is rejected."},
        "Computed from the on-chain tally under the rule in the question. Only proposals where the rule gives the outcome the chain recorded are used.", ["cosmos-chain-governance-proposals"], numeric=True, balance=2, decision="Compute an outcome from a tally")
def _():
    for x in rows("select * from {gov} where status in ('passed','rejected') and yes+no+no_with_veto>0"):
        y, n, a, v = (float(x[k] or 0) for k in ("yes", "no", "abstain", "no_with_veto")); ok = y / (y + n + v) > .5 and v / (y + n + a + v) <= .334
        if ok != (x["status"] == "passed"): continue
        u = 10 ** max(0, len(str(int(max(y, n, a, v)))) - 9)
        yield Cand("gov:%s:%s" % (x["chain"], x["proposal_id"]), "Chain: %s, proposal %s\nYes: %s\nNo: %s\nNo with veto: %s\nAbstain: %s" % (x["chain"], x["proposal_id"], num(y / u), num(n / u), num(v / u), num(a / u)), "yes" if ok else "no", None, "%s/%s" % (x["chain"], x["proposal_id"]), "", {"status": x["status"]})

@family("chain_proposal_outcome", "crypto", "noul", "later_record", "forecast", "Did token holders pass this proposal?", {"yes": "It passed.", "no": "It was rejected."},
        "The final status recorded on chain after voting closed.", ["cosmos-chain-governance-proposals"], balance=1.0, decision="Anticipate a governance outcome")
def _():
    for x in rows("select * from {gov} where status in ('passed','rejected') and length(summary)>80"):
        yield Cand("gov:%s:%s" % (x["chain"], x["proposal_id"]), clean("Chain: %s\n%s\n%s" % (x["chain"], x["title"], x["summary"]), 1500), "yes" if x["status"] == "passed" else "no", None, "%s/%s" % (x["chain"], x["proposal_id"]), "", {"status": x["status"]})

# ------------------------------------------------------------------ derivatives and commodities
@family("cot_open_interest_check", "derivatives-commodities", "noul", "injected_error", "compute", "Does open interest equal the long positions of non-commercial, commercial and non-reportable traders plus non-commercial spreading?", HOLD,
        "CFTC Commitments of Traders figures; in half of them code changed one figure.", ["cftc-commitments-of-traders"], numeric=True, decision="Validate a market data load")
def _():
    for x in rows("select * from {cot} where oi>500 and oi=ncl+ncsp+cl+nrl"):
        v, k, e = inject("cot%s%s" % (x["market"], x["d"]), {"Open interest": x["oi"], "Non-commercial long": x["ncl"], "Non-commercial spreading": x["ncsp"], "Commercial long": x["cl"], "Non-reportable long": x["nrl"]})
        yield Cand("cot:" + clean(x["market"]), table("%s, %s, contracts" % (clean(x["market"]), x["d"]), v.items(), cur=None), "no" if k else "yes", None, "%s|%s" % (x["market"], x["d"]), "https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm", e)

@family("cot_speculators_net_long", "derivatives-commodities", "noul", "arithmetic", "read", "Are non-commercial traders net long in this market?", {"yes": "Their long positions exceed their short positions.", "no": "Their short positions exceed their long positions."},
        "Comparison of two figures in the CFTC Commitments of Traders record shown.", ["cftc-commitments-of-traders"], numeric=True, decision="Read a position off a table")
def _():
    for x in rows("select * from {cot} where ncl<>ncs and oi>500"):
        P = [("Non-commercial long", x["ncl"]), ("Non-commercial short", x["ncs"]), ("Commercial long", x["cl"]), ("Commercial short", x["cs"]), ("Non-reportable long", x["nrl"]), ("Non-reportable short", x["nrs"])]
        yield Cand("cot:" + clean(x["market"]), table("%s, %s, contracts" % (clean(x["market"]), x["d"]), [(a, float(b)) for a, b in P], cur=None), "yes" if x["ncl"] > x["ncs"] else "no", None, "%s|%s" % (x["market"], x["d"]), "https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm", {})

@family("fcm_net_capital_check", "derivatives-commodities", "noul", "injected_error", "compute", "Is excess net capital equal to adjusted net capital minus the requirement, and are excess segregated funds equal to customer assets in segregation minus the amount required?", HOLD,
        "Monthly CFTC reports of futures commission merchants; in half of them code changed one figure.", ["cftc-fcm-financial-data"], numeric=True, decision="Validate a regulatory return")
def _():
    N = {"adjusted_net_capital": "Adjusted net capital", "net_capital_requirement": "Net capital requirement", "excess_net_capital": "Excess net capital", "customer_assets_in_seg": "Customer assets in segregation", "customer_seg_required": "Customer amount required to be segregated", "excess_funds_in_seg": "Excess funds in segregation"}
    for x in rows("select * from {fcm}"):
        v = {b: x[a] for a, b in N.items()}
        if None in v.values(): continue
        z = [float(q) for q in v.values()]
        if abs(z[0] - z[1] - z[2]) > 2 or abs(z[3] - z[4] - z[5]) > 2 or z[3] < 1e4: continue
        s, k, e = inject("fcm%s%s" % (x["firm"], x["as_of_date"]), v)
        yield Cand("fcm:" + x["firm"], table("%s, %s" % (x["firm"], x["as_of_date"]), s.items()), "no" if k else "yes", None, "%s|%s" % (x["firm"], x["as_of_date"]), "https://www.cftc.gov/MarketReports/financialfcmdata/index.htm", e)

# ------------------------------------------------------------------ fixed income
@family("auction_bid_to_cover", "fixed-income", "choice", "arithmetic", "compute", "What was the bid-to-cover ratio (total tendered divided by total accepted), to two decimals?", {},
        "Division of two figures in the Treasury auction record.", ["treasury-fiscal-data"], numeric=True, decision="Compute a figure the record leaves out")
def _():
    for x in rows("select * from {auction} where try_cast(total_tendered as double)>0 and try_cast(total_accepted as double)>0"):
        t, a = float(x["total_tendered"]), float(x["total_accepted"]); q = round(t / a, 2)
        if q < 1.05 or q > 9: continue
        r = rng("btc", x["cusip"], x["issue_date"]); w = {round(q + s, 2) for s in r.sample([-.31, -.22, -.14, -.09, .08, .13, .21, .3], 5)} - {q}; w = [z for z in w if z > 1][:3]
        if len(w) < 3: continue
        o, l = lettered(r, "%.2f" % q, ["%.2f" % z for z in w])
        yield Cand("cusip:" + x["cusip"], "%s %s, auctioned %s\nTotal tendered: %s\nTotal accepted: %s" % (x["security_term"], x["security_type"], x["auction_date"], money(t), money(a)), l, o, "%s|%s" % (x["cusip"], x["issue_date"]), "https://fiscaldata.treasury.gov/", {"ratio": q})

@family("treasury_security_type", "fixed-income", "choice", "publisher_field", "classify", "Which type of Treasury security is this?", {"Bill": "Treasury bill", "Note": "Treasury note", "Bond": "Treasury bond"},
        "The security type in the Treasury's auction record. The original term is left out, so a reopened bond has to be recognised from its dates and coupon.", ["treasury-fiscal-data"], numeric=True, balance=4, decision="Classify a holding")
def _():
    for x in rows("select * from {auction}"):
        yield Cand("cusip:" + x["cusip"], "Issue date: %s\nMaturity date: %s\nCoupon rate: %s\nHigh yield at auction: %s\nReopening: %s\nOffering amount: %s" % (x["issue_date"], x["maturity_date"], x["int_rate"] or "none", x["high_yield"] or "not stated", x["reopening"], money(x["offering_amt"]) if x["offering_amt"] else "not stated"), x["security_type"], None, "%s|%s" % (x["cusip"], x["issue_date"]), "https://fiscaldata.treasury.gov/", {"original_term": x["original_security_term"]})

@family("yield_curve_inverted", "fixed-income", "choice", "arithmetic", "compute", "Which statement about this Treasury yield curve is true? A segment is inverted when the shorter maturity yields more than the longer one.",
        {"none": "Neither segment is inverted", "short": "Only 3 months to 10 years is inverted", "long": "Only 2 to 10 years is inverted", "both": "Both 3 months to 10 years and 2 to 10 years are inverted"},
        "Comparison of the yields in the Treasury's daily par yield curve.", ["treasury-yield-curves"], numeric=True, balance=2, decision="Trigger a market rule")
def _():
    for x in rows('select * from {yc} where "3 Mo" is not null and "2 Yr" is not null and "10 Yr" is not null'):
        a, b, c = x["3 Mo"], x["2 Yr"], x["10 Yr"]
        if a == c or b == c: continue
        yield Cand("yc:" + str(x["Date"])[:7], "Treasury par yields, %s, percent\n" % x["Date"] + "\n".join("%s: %s" % (k, v) for k, v in x.items() if k != "Date" and v is not None), "both" if a > c and b > c else "short" if a > c else "long" if b > c else "none", None, str(x["Date"]), "https://home.treasury.gov/", {})

# ------------------------------------------------------------------ funds
NA = {"debt": ("DBT", "Debt security, such as a bond or note"), "equity": ("EC", "Common equity"), "loan": ("LON", "Loan"), "mbs": ("ABS-MBS", "Mortgage-backed security"), "clo_cdo": ("ABS-CBDO", "Collateralised loan, bond or debt obligation"), "other_abs": ("ABS-O", "Other asset-backed security"),
      "fx_derivative": ("DFE", "Foreign exchange derivative"), "equity_derivative": ("DE", "Equity derivative"), "rate_derivative": ("DIR", "Interest rate derivative"), "short_term_vehicle": ("STIV", "Short-term investment vehicle, such as a money market fund")}
@family("fund_holding_asset_class", "funds", "choice", "publisher_field", "classify", "Which asset category did the fund report for this holding?", {k: v[1] for k, v in NA.items()},
        "The asset category on the fund's Form N-PORT.", ["sec-nport-data-sets"], decision="Classify a holding from its name")
def _():
    inv = {v[0]: k for k, v in NA.items()}
    for x in rows("select ISSUER_NAME n,ISSUER_TITLE t,ASSET_CAT c,min(ACCESSION_NUMBER) a,min(HOLDING_ID) id from {nport} where length(ISSUER_TITLE)>4 group by 1,2,3 qualify count(*) over (partition by n,t)=1"):
        if x["c"] in inv: yield Cand("issuer:" + str(x["n"]).lower(), "Issuer: %s\nTitle: %s" % (x["n"], x["t"]), inv[x["c"]], None, "%s|%s" % (x["a"], x["id"]), edgar(x["a"]), {"asset_cat": x["c"]})

NM = {"vrdn": "Variable Rate Demand Note", "agency_debt": "U.S. Government Agency Debt", "treasury_debt": "U.S. Treasury Debt", "tender_option_bond": "Tender Option Bond", "other_municipal": "Other Municipal Security", "financial_cp": "Financial Company Commercial Paper", "treasury_repo": "U.S. Treasury Repurchase Agreement", "agency_repo": "U.S. Government Agency Repurchase Agreement",
      "certificate_of_deposit": "Certificate of Deposit", "asset_backed_cp": "Asset Backed Commercial Paper", "nonfinancial_cp": "Non-Financial Company Commercial Paper", "time_deposit": "Non-Negotiable Time Deposit"}
@family("money_fund_holding_category", "funds", "choice", "publisher_field", "classify", "Which investment category did the money market fund report for this security?", NM,
        "The investment category on Form N-MFP.", ["sec-nmfp-data-sets"], decision="Classify a holding from its name")
def _():
    for x in rows("select NAMEOFISSUER n,TITLEOFISSUER t,INVESTMENTCATEGORY c,min(ACCESSION_NUMBER) a from {nmfp} group by 1,2,3 qualify count(*) over (partition by n,t)=1"):
        k = [k for k, v in NM.items() if str(x["c"]).startswith(v)]
        if k and x["t"]: yield Cand("issuer:" + str(x["n"]).lower(), "Issuer: %s\nTitle: %s" % (x["n"], x["t"]), k[0], None, x["a"], edgar(x["a"]), {"category": x["c"]})

PS = {"ObjectivePrimaryTextBlock": ("objective", "Investment objective"), "StrategyNarrativeTextBlock": ("strategy", "Principal investment strategies"), "RiskNarrativeTextBlock": ("risk", "Principal risks"), "PerformanceNarrativeTextBlock": ("performance", "Performance information"), "ExpenseNarrativeTextBlock": ("expenses", "Fees and expenses")}
@family("prospectus_section", "funds", "choice", "publisher_field", "classify", "Which section of a fund prospectus is this text from?", {v[0]: v[1] for v in PS.values()},
        "The XBRL block the fund filed the text under.", ["sec-mutual-fund-prospectus-data"], decision="Segment a long document")
def _():
    for x in rows("select * from {prosp}"):
        t = clean(re.sub(r"&\w+;|&#\d+;", " ", x["text"])); t = t[len(t) // 4:] if len(t) > 900 else t; t = clean(t[t.find(" ") + 1:], 900)
        if len(t) > 150: yield Cand("adsh:" + x["adsh"], t, PS[x["tag"]][0], None, "%s|%s|%s" % (x["adsh"], x["series"], x["tag"]), edgar(x["adsh"]), {"tag": x["tag"]})

@family("fund_fee_table_check", "funds", "noul", "injected_error", "compute", "Do the component fees add up to the total annual fund operating expenses?", HOLD,
        "Fee tables tagged in XBRL by the fund; in half of them code changed one line.", ["sec-mutual-fund-prospectus-data"], numeric=True, decision="Check a fee table before publication")
def _():
    N = {"ManagementFeesOverAssets": "Management fees", "DistributionAndService12b1FeesOverAssets": "Distribution and service (12b-1) fees", "OtherExpensesOverAssets": "Other expenses", "AcquiredFundFeesAndExpensesOverAssets": "Acquired fund fees and expenses", "ExpensesOverAssets": "Total annual fund operating expenses"}
    by = {}
    for x in rows("select adsh,series,otherdims,tag,max(value) v from {fees} where series is not null and value is not null and hash(adsh||series||otherdims)%4=0 group by all having count(distinct value)=1 order by all"): by.setdefault((x["adsh"], x["series"], x["otherdims"]), {})[x["tag"]] = x["v"]
    for (a, s, o), f in by.items():
        if "ExpensesOverAssets" not in f or "ManagementFeesOverAssets" not in f or "OtherExpensesOverAssets" not in f: continue
        v = {N[k]: round(f[k] * 10000) for k in N if k in f}; T = N["ExpensesOverAssets"]; c = [z for k, z in v.items() if k != T]
        if sum(c) != v[T] or v[T] < 20 or any(abs(f[k] * 10000 - round(f[k] * 10000)) > .01 for k in N if k in f): continue
        r = rng("fee", a, s, o); e = {}
        if r.random() < .5:
            k = r.choice([k for k in v if v[k] > 0]); n = v[k] + r.choice([-10, -9, -5, -3, 3, 5, 9, 10, 18, 27]); n = n if n > 0 else v[k] + 7; e = {"changed": k, "published_bp": v[k], "shown_bp": n}; v[k] = n
        yield Cand("adsh:" + a, "Annual fund operating expenses, percent of net assets\n" + "\n".join("%s: %.2f%%" % (k, z / 100) for k, z in v.items()), "no" if e else "yes", None, "%s|%s|%s" % (a, s, o), edgar(a), e)

# ------------------------------------------------------------------ private markets
@family("form_d_amounts_check", "private-markets", "noul", "injected_error", "compute", "Is the amount remaining to be sold equal to the total offering amount minus the total amount sold?", HOLD,
        "Form D notices filed with the SEC; in half of them code changed one amount.", ["sec-form-d-data-sets"], numeric=True, decision="Validate a filing before it goes in")
def _():
    for x in rows("select * from (select * from {formd} where try_cast(TOTALOFFERINGAMOUNT as double)>10000 and try_cast(TOTALAMOUNTSOLD as double)>1000 and try_cast(TOTALREMAINING as double)>1000 and hash(ACCESSIONNUMBER)%6=0)"):
        o, s, m = (float(x[k]) for k in ("TOTALOFFERINGAMOUNT", "TOTALAMOUNTSOLD", "TOTALREMAINING"))
        if o - s != m: continue
        v, k, e = inject(x["ACCESSIONNUMBER"], {"Total offering amount": o, "Total amount sold": s, "Total remaining to be sold": m})
        yield Cand("adsh:" + x["ACCESSIONNUMBER"], table("Form D notice, %s, first sale %s" % (x["INDUSTRYGROUPTYPE"], x["SALE_DATE"] or "yet to occur"), list(v.items()) + [("Investors to date", str(x["TOTALNUMBERALREADYINVESTED"]))]), "no" if k else "yes", None, x["ACCESSIONNUMBER"], edgar(x["ACCESSIONNUMBER"]), e)

FI = {"Pooled Investment Fund": "fund", "Other Technology": "technology", "Computers": "technology", "Commercial": "real_estate", "Residential": "real_estate", "Other Real Estate": "real_estate", "REITS and Finance": "real_estate", "Biotechnology": "health", "Pharmaceuticals": "health", "Other Health Care": "health", "Hospitals and Physicians": "health", "Oil and Gas": "energy", "Other Energy": "energy", "Energy Conservation": "energy", "Restaurants": "consumer", "Retailing": "consumer", "Lodging and Conventions": "consumer", "Commercial Banking": "banking_insurance", "Insurance": "banking_insurance"}
@family("private_issuer_industry", "private-markets", "choice", "publisher_field", "classify", "Which industry group did this issuer report on its Form D?", {"fund": "Pooled investment fund", "technology": "Technology or computers", "real_estate": "Real estate or REIT", "health": "Biotechnology, pharmaceuticals or health care", "energy": "Oil, gas or other energy", "consumer": "Restaurants, retail or lodging", "banking_insurance": "Commercial banking or insurance"},
        "The industry group ticked on Form D. Related boxes are merged; 'other' boxes are left out.", ["sec-form-d-data-sets"], decision="Classify a private company from its name")
def _():
    for x in rows("select i.ENTITYNAME n,i.CITY c,i.STATEORCOUNTRY s,i.ENTITYTYPE t,i.CIK,min(i.ACCESSIONNUMBER) a,any_value(f.INDUSTRYGROUPTYPE) g from {formdiss} i join {formd} f using(ACCESSIONNUMBER) group by all having count(distinct f.INDUSTRYGROUPTYPE)=1"):
        if x["g"] in FI: yield Cand("cik:" + str(x["CIK"]), "%s\n%s, %s, %s" % (x["n"], x["t"], x["c"], x["s"]), FI[x["g"]], None, x["a"], edgar(x["a"]), {"industry": x["g"]})

@family("bdc_loan_marked_below_90", "private-markets", "noul", "arithmetic", "compute", "Is this position carried at a fair value below 90% of its cost?", {"yes": "Fair value is less than 90% of cost.", "no": "Fair value is at least 90% of cost."},
        "Fair value divided by cost, from the lender's own XBRL schedule of investments.", ["sec-bdc-data-sets"], numeric=True, balance=1.2, decision="Build a watch list")
def _():
    for x in rows("select ident,name,ddate,min(adsh) adsh,min(cost) cost,min(fv) fv from {bdc} where ident is not null and fv>0 and cost>10000 group by 1,2,3 having count(distinct fv)=1"):
        q = x["fv"] / x["cost"]
        if .895 < q < .905: continue
        yield Cand("bdc:%s|%s" % (x["name"], clean(x["ident"])[:40]), "%s, schedule of investments, %s\n%s\nCost: %s\nFair value: %s" % (x["name"], x["ddate"], clean(x["ident"], 300), money(x["cost"]), money(x["fv"])), "yes" if q < .9 else "no", None, x["adsh"], edgar(x["adsh"]), {"ratio": round(q, 4)})

# ------------------------------------------------------------------ public markets
@family("short_interest_percent_check", "public-markets", "noul", "injected_error", "compute", "Is the stated percentage equal to short positions divided by shares in issue, to two decimals?", {"yes": "The percentage is right.", "no": "The percentage is not what the two counts give."},
        "ASIC daily short position reports; in half of them code changed the percentage or one count.", ["asic-short-position-reports"], numeric=True, decision="Check a derived figure")
def _():
    for x in rows("select * from {asic} where issued>0 and pct>=0.3"):
        if abs(100 * x["short"] / x["issued"] - x["pct"]) > .0051: continue
        r = rng("asic", x["code"], x["d"]); s, i, p, e = float(x["short"]), float(x["issued"]), x["pct"], {}
        if r.random() < .5:
            if r.random() < .6: n = round(p * r.choice([10, .1]) if r.random() < .3 else p + r.choice([-1, 1]) * r.choice([.11, .2, .35, .5, .9]) * min(p, 1.5), 2); n = n if n > 0 and abs(n - p) > .04 else round(p + .4, 2); e = {"changed": "percentage", "published": p, "shown": n}; p = n
            else: n, k = corrupt(r, s); n = abs(n); n = n if abs(n / s - 1) > .05 else s * 2; e = {"changed": "short positions", "published": s, "shown": n}; s = n
        yield Cand("asic:" + str(x["code"]), "%s (%s), %s\nReported short positions: %s\nTotal product in issue: %s\nReported short: %.2f%% of issue" % (clean(x["product"]), clean(x["code"]), str(x["d"])[:10], num(s), num(i), p), "no" if e else "yes", None, "%s|%s" % (x["code"], x["d"]), "https://asic.gov.au/regulatory-resources/markets/short-selling/", e)

@family("fails_to_deliver_value", "public-markets", "noul", "arithmetic", "compute", "Is the value of the fails to deliver (quantity times price) above $100,000?", {"yes": "Above $100,000.", "no": "$100,000 or less."},
        "Product of the two figures in the SEC's fails-to-deliver file.", ["sec-fails-to-deliver"], numeric=True, balance=1.2, decision="Apply a value threshold")
def _():
    for x in rows("select * from {ftd} where try_cast(price as double)>0 and quantity>50"):
        v = float(x["quantity"]) * float(x["price"])
        if not 15000 < v < 700000 or 95000 < v < 105000: continue
        yield Cand("cusip:" + x["cusip"], "%s (%s)\nSettlement date: %s\nFails to deliver, shares: %s\nPrice: $%s" % (x["description"], x["symbol"], x["settlement_date"], num(x["quantity"]), x["price"]), "yes" if v > 1e5 else "no", None, "%s|%s" % (x["cusip"], x["settlement_date"]), "https://www.sec.gov/data-research/sec-markets-data/fails-deliver-data", {"value": round(v)})

# ------------------------------------------------------------------ pensions
@family("pension_plan_accounts_check", "pensions", "noul", "injected_error", "compute", "Do both relations hold: net assets at year end = total assets - total liabilities, and net income = total income - total expenses?", HOLD,
        "Schedule H of Form 5500 as filed with the Department of Labor; in half of them code changed one amount.", ["dol-form-5500-schedules"], numeric=True, decision="Validate a filing before it goes in")
def _():
    N = {"TOT_ASSETS_EOY_AMT": "Total assets, end of year", "TOT_LIABILITIES_EOY_AMT": "Total liabilities, end of year", "NET_ASSETS_EOY_AMT": "Net assets, end of year", "TOT_INCOME_AMT": "Total income", "TOT_EXPENSES_AMT": "Total expenses", "NET_INCOME_AMT": "Net income"}
    for x in rows("select * from {schh} where TOT_LIABILITIES_EOY_AMT>1000 and NET_INCOME_AMT is not null and NET_ASSETS_EOY_AMT is not null"):
        z = [float(x[k]) for k in N]
        if abs(z[0] - z[1] - z[2]) > 1 or abs(z[3] - z[4] - z[5]) > 1: continue
        v, k, e = inject(x["ACK_ID"], {N[a]: x[a] for a in N})
        yield Cand("ack:" + x["ACK_ID"], table("Form 5500 Schedule H", v.items()), "no" if k else "yes", None, x["ACK_ID"], "https://www.efast.dol.gov/", e)

@family("pension_funding_status", "pensions", "score", "arithmetic", "compute", "How well funded is this pension plan? Funded ratio = actuarial assets divided by actuarial liabilities.",
        {"0": "Below 60% funded", "1": "60% to below 80% funded", "2": "80% to below 100% funded", "3": "100% funded or more"}, "Assets divided by liabilities, checked against the ratio the plan reported.", ["public-plans-database"], numeric=True, decision="Band plans by funding")
def _():
    for x in rows("select * from {ppd} where ActAssets_GASB>0 and ActLiabilities_GASB>0 and ActFundedRatio_GASB>0"):
        q = x["ActAssets_GASB"] / x["ActLiabilities_GASB"]
        if abs(q - x["ActFundedRatio_GASB"]) > .005 or min(abs(q - t) for t in (.6, .8, 1)) < .004: continue
        yield Cand("ppd:%s" % x["ppd_id"], "%s, fiscal year %s\nActuarial assets, thousands: %s\nActuarial accrued liabilities, thousands: %s" % (x["plan_name"], x["fy"], money(x["ActAssets_GASB"]), money(x["ActLiabilities_GASB"])), str(sum(q >= t for t in (.6, .8, 1))), None, "%s|%s" % (x["ppd_id"], x["fy"]), "https://publicplansdata.org/", {"ratio": round(q, 4)})

@family("proxy_proposal_sponsor", "pensions", "noul", "publisher_field", "classify", "Was this proxy proposal put forward by shareholders rather than by management?", {"yes": "Shareholder proposal", "no": "Management proposal"},
        "The proponent field in the New York City Comptroller's proxy voting record.", ["nyc-comptroller-pension-holdings"], balance=1.5, decision="Route a ballot item")
def _():
    for x in rows("select proposal_text t,min(company_name) c,min(meeting_date) d,list(distinct case when proponent='Management' then 'no' else 'yes' end) p from {proxy} group by 1"):
        if len(x["p"]) == 1 and not re.search(r"NO\. ?[A-Z]*\d", x["t"]): yield Cand("proxy:%s|%s" % (x["c"], x["d"]), clean(x["t"], 600), x["p"][0], None, "%s|%s" % (x["c"], x["d"]), "https://data.cityofnewyork.us/", {})

@family("proxy_vote_cast", "pensions", "noul", "later_record", "forecast", "Did the New York City pension systems vote for this proposal?", {"yes": "They voted for it.", "no": "They voted against it, withheld or abstained."},
        "The vote instruction in the Comptroller's record, cast after the proposal was published.", ["nyc-comptroller-pension-holdings"], balance=1.0, decision="Predict a policy decision")
def _():
    for x in rows("select company_name c,meeting_type m,meeting_date d,proposal_text t,min(proponent) p,list(distinct vote_instruction) v from {proxy} where vote_instruction in ('For','Against','Withhold','Abstain') group by 1,2,3,4"):
        if len(x["v"]) == 1 and not re.search(r"NO\. ?[A-Z]*\d", x["t"]): yield Cand("proxy:%s|%s" % (x["c"], x["d"]), "%s, %s meeting, %s\nProposed by: %s\nProposal: %s" % (x["c"], (x["m"] or "").lower(), x["d"], x["p"], clean(x["t"], 500)), "yes" if x["v"][0] == "For" else "no", None, "", "https://data.cityofnewyork.us/", {"vote": x["v"][0]})
