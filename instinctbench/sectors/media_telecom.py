"""Media, advertising and telecom: broadcast complaints, news and rights, museum collections, adverts and calls, networks, and telecom services.
Labels come from a regulator's decisions, funding records, registers, catalogues, editors' choices and arithmetic. No model writes one."""
import bz2, csv, datetime, functools, html, ipaddress, json, re, tarfile
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from ..core import *
from ..families.util import rows, YN
from ..private import AFTER, lists, named, titled
from ..sources import sector, source

sector("media-telecom", "Media, advertising & telecom", ["51 (without 5132 and 518)", "5418", "71"], "Broadcast standards, news, rights, museum collections, adverts, calls, networks and telecom services.", {
    "broadcast-standards": "Broadcast standards",
    "news-publishing": "News & publishing",
    "books-collections": "Books, rights & museum collections",
    "adverts-calls": "Adverts & marketing calls",
    "network-operations": "Network operations",
    "telecom-services": "Telecom services & numbering",
})

# ------------------------------------------------------------------ sources
def strip(t):
    t = re.sub(r"(?is)<(script|style|svg).*?</\1>", " ", t); t = re.sub(r"</(p|h\d|li|div|dt|dd|blockquote|tr)>|<br ?/?>", "\n", t); t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    return re.sub(r"\n\s*\n*", "\n", re.sub(r"[ \t\xa0\r]+", " ", t)).strip()

BSA = "https://www.bsa.govt.nz"
@source("nz-broadcasting-standards-decisions", "media-telecom", "Broadcasting Standards Authority, New Zealand", "CC BY 3.0 NZ", BSA + "/about-this-site/terms-of-use/", BSA + "/decisions/all-decisions/", "Complainants' names are removed when items are made.")
def _(get):
    """The list of decisions, the site's own list of upheld decisions, then every decision page. Three light connections: the site has no robots.txt and answers in about two seconds."""
    lst = lambda i: re.findall(r'href="(/decisions/all-decisions/[a-z0-9][^"?]*)"', open(get.file("%s/decisions/all-decisions/?start=%d" % (BSA, i), "list%d.html" % i)).read())
    last = max(int(x) for x in re.findall(r"all-decisions/\?start=(\d+)", open(get.file(BSA + "/decisions/all-decisions/", "list.html")).read()))
    with ThreadPoolExecutor(3) as ex: L = sorted({u for us in ex.map(lst, range(0, last + 10, 10)) for u in us})
    F = "%s/decisions/search/DecisionSearchForm/?OnlyUpheldDecisions=1&action_dobasicsearchform=Search&start=%d"; up = lambda i: open(get.file(F % (BSA, i), "up%d.html" % i)).read()
    n = int(re.search(r"Showing 1 - 20 of (\d+) results", up(0)).group(1)); UP = {u for i in range(0, n, 20) for u in re.findall(r'href="(/decisions/all-decisions/[a-z0-9][^"?#]*)', up(i))}
    if len(UP) < .97 * n: raise ValueError("the list of upheld decisions is short: %d of %d" % (len(UP), n))
    def page(u):
        try: return u, open(get.file(BSA + u, re.sub(r"\W", "_", u[-110:]) + ".html"), errors="replace").read()
        except Exception: return u, ""
    with ThreadPoolExecutor(3) as ex:
        for u, t in ex.map(page, L):
            i = t.find("<h5>Dated</h5>"); j = t.find('<div class="wysiwyg-content">', i)
            if i < 0 or j < 0: continue
            side = t[i:j]; f = {k.lower().split("/")[0]: v for k, v in ((strip(a), strip(b)) for a, b in re.findall(r"(?s)<h5>(.*?)</h5>(.*?)(?=<h5>|$)", side))}; d = re.search(r'datetime="(\d{4}-\d\d-\d\d)', side); e = t.find("footer__", j)
            b = t[j:e]; k = re.search(r'(?i)<h\d[^>]*>\s*(?:Next|Previous) Decision', b)
            yield {"url": BSA + u, "upheld": u in UP, "title": strip(re.search(r"(?s)<title>(.*?)\|", t).group(1)), "date": d.group(1) if d else "", "number": f.get("number", ""), "complainant": f.get("complainant", ""), "programme": f.get("programme", ""), "broadcaster": f.get("broadcaster", ""), "channel": f.get("channel", ""), "standards": f.get("standards", ""), "text": strip(b[:k.start()] if k else b)[:30000]}

GV = "https://globalvoices.org/wp-json/wp/v2/"
@source("global-voices-stories", "media-telecom", "Global Voices", "CC BY 3.0", "https://globalvoices.org/about/global-voices-attribution-policy/", "https://globalvoices.org/", "Opening part of each story. Authors are credited at the address of each item.")
def _(get):
    """Newest 5,000 stories, then pages spread over the years. robots.txt asks for ten seconds between requests."""
    get.pause = 10; cats = {}
    for p in range(1, 6):
        b = get.json(GV + "categories?per_page=100&page=%d&_fields=id,name,parent" % p); cats.update({c["id"]: (html.unescape(c["name"]), c["parent"]) for c in b})
        if len(b) < 100: break
    for p in [*range(1, 51), *range(60, 1000, 11)]:
        for x in get.json(GV + "posts?per_page=100&page=%d&_fields=id,date,link,title,excerpt,content,categories" % p):
            yield {"id": x["id"], "date": x["date"][:10], "url": x["link"], "title": strip(x["title"]["rendered"]), "excerpt": strip(x["excerpt"]["rendered"]), "text": strip(re.sub(r"(?s)<(figure|blockquote|aside|table).*?</\1>", "\n", x["content"]["rendered"]))[:5000], "topics": [cats[c][0] for c in x["categories"] if c in cats and cats[c][1] == 238], "regions": [cats[c][0] for c in x["categories"] if c in cats and cats[c][1] == 219]}

def soda(get, base, select, where, name, page=50000, order=":id"):
    """All pages of a Socrata query as CSV files, one second apart -> a path pattern."""
    from urllib.parse import quote
    get.pause = 1; i = 0
    while True:
        p = get.file("%s.csv?$select=%s&$where=%s&$order=%s&$limit=%d&$offset=%d" % (base, quote(select), quote(where), quote(order), page, i * page), "%s%03d.csv" % (name, i))
        with open(p, newline="") as f: n = sum(1 for _ in csv.reader(f)) - 1
        i += 1
        if n < page: return "%s/%s*.csv" % (get.dir, name)
CSV = "read_csv('%s', all_varchar=true, header=true, delim=',', quote='\"', escape='\"', union_by_name=true)"

USAC = "https://opendata.usac.org/resource/"
FRN = "funding_request_number,form_version,funding_year,state,organization_entity_type_name,form_471_service_type_name,contract_type_name,bid_count,is_based_on_state_master_contract,establishing_form_470,was_fcc_form_470_posted,award_date,service_start_date,contract_expiration_date,is_certified_in_window,narrative,months_of_service,total_monthly_recurring_cost,total_monthly_recurring_ineligible_costs,total_monthly_recurring_eligible_costs,total_pre_discount_eligible_recurring_costs,total_one_time_costs,total_ineligible_one_time_costs,total_pre_discount_eligible_one_time_costs,total_pre_discount_costs,dis_pct,funding_commitment_request,form_471_frn_status_name,fcdl_letter_date"
@source("usac-e-rate-funding-requests", "media-telecom", "Universal Service Administrative Company, for the FCC", "Public domain", "https://opendata.usac.org/d/qdmp-ygft", "https://opendata.usac.org/d/qdmp-ygft", "Requests with a number ending in 1, 4 or 7. Contacts and names are left out of the query.")
def _(get):
    """Each request in its original version, joined to the status it reached in the current version."""
    end = " or ".join("funding_request_number like '%%%s'" % d for d in "147"); o = soda(get, USAC + "qdmp-ygft", FRN, "form_version='Original' and (%s)" % end, "orig")
    c = soda(get, USAC + "qdmp-ygft", "funding_request_number,form_471_frn_status_name,funding_commitment_request,fcdl_letter_date,fcdl_comment_frn", "form_version='Current' and (%s)" % end, "cur")
    return "select o.* exclude (form_471_frn_status_name,fcdl_letter_date,form_version), c.form_471_frn_status_name status, c.funding_commitment_request final_commitment, left(c.fcdl_letter_date,10) decided, left(c.fcdl_comment_frn,400) reason from %s o join %s c using (funding_request_number) where status<>'Pending' and decided is not null and (status<>'Funded' or funding_request_number like '%%1')" % (CSV % o, CSV % c)

@source("usac-e-rate-line-items", "media-telecom", "Universal Service Administrative Company, for the FCC", "Public domain", "https://opendata.usac.org/d/hbj5-2bpj", "https://opendata.usac.org/d/hbj5-2bpj", "Lines that name a model, from requests with a number ending in 0, 2 or 5.")
def _(get):
    p = soda(get, USAC + "hbj5-2bpj", "form_471_line_item_number,funding_year,state,applicant_type,form_471_function_name,form_471_product_name,form_471_manufacturer_name,model_of_equipment,total_one_time_cost,one_time_quantity,total_monthly_cost,monthly_quantity,form_471_unit_name", "form_version='Current' and model_of_equipment is not null and (funding_request_number like '%5' or funding_request_number like '%0' or funding_request_number like '%2')", "item")
    return "select * from " + CSV % p

@source("fcc-consumer-complaints", "media-telecom", "US Federal Communications Commission", "US government work", "https://opendata.fcc.gov/d/3xyp-aqkj", "https://opendata.fcc.gov/d/3xyp-aqkj", "Unwanted-call complaints that name a caller number. The number is hashed at fetch time: only its first six digits are kept in clear.")
def _(get):
    p = soda(get, "https://opendata.fcc.gov/resource/3xyp-aqkj", "id,ticket_created,date_created,issue_time,method,caller_id_number,type_of_call_or_messge,state", "issue='Unwanted Calls' and caller_id_number != '' and ticket_created > '2024-01-01'", "calls")
    return "select id, left(ticket_created,10) received, left(date_created,10) called, issue_time, method, left(replace(caller_id_number,'-',''),6) first_six, md5('mt'||caller_id_number) number_key, caller_id_number in ('000-000-0000','555-555-5555','999-999-9999','111-111-1111','123-456-7890') dummy, type_of_call_or_messge kind, state from %s where regexp_full_match(caller_id_number,'\\d{3}-\\d{3}-\\d{4}')" % (CSV % p)

@source("fec-independent-expenditures", "media-telecom", "US Federal Election Commission", "US government work", "https://www.fec.gov/about/privacy-and-security-policy/", "https://www.fec.gov/data/browse-data/?tab=bulk-data", "Candidates' and payees' names are left out.")
def _(get):
    ps = [get.file("https://www.fec.gov/files/bulk-downloads/%d/independent_expenditure_%d.csv" % (y, y)) for y in (2018, 2020, 2022, 2024, 2026)]
    return "select spe_id, spe_nam, ele_type, can_office, can_office_state, can_office_dis, cand_pty_aff, try_cast(exp_amo as double) amount, exp_date, try_cast(agg_amo as double) running, sup_opp, pur, file_num, amndt_ind, tran_id, image_num, receipt_dat, fec_election_yr, prev_file_num, dissem_dt from read_csv(%s, all_varchar=true, header=true, delim=',', quote='\"', escape='\"', union_by_name=true)" % ps

LPN = "https://raw.githubusercontent.com/google/libphonenumber/master/"
@source("libphonenumber-metadata", "media-telecom", "Google (libphonenumber), from national numbering plans", "Apache-2.0", LPN + "LICENSE", "https://github.com/google/libphonenumber")
def _(get):
    x = get.text(LPN + "resources/PhoneNumberMetadata.xml")
    for m in re.finditer(r'(?s)<territory id="(\w+)" (.*?)>(.*?)</territory>', x):
        cc = re.search(r'countryCode="(\d+)"', m.group(2)).group(1)
        for k, b in re.findall(r"(?s)<(generalDesc|fixedLine|mobile|pager|tollFree|premiumRate|sharedCost|personalNumber|voip|uan|voicemail)>(.*?)</\1>", m.group(3)):
            p = re.search(r"(?s)<nationalNumberPattern>(.*?)</nationalNumberPattern>", b); n = re.search(r'national="([^"]+)"', b)
            if p: yield {"kind": "type", "key": m.group(1), "a": cc, "b": k, "c": re.sub(r"\s", "", p.group(1)), "d": n.group(1) if n else ""}
    tz = dict(l.split("|") for l in get.text(LPN + "resources/timezones/map_data.txt").split("\n") if l.startswith("1") and "|" in l)
    for l in get.text(LPN + "resources/geocoding/en/1.txt").split("\n"):
        if not l.startswith("1") or "|" not in l: continue
        k, v = l.split("|"); z = next((tz[k[:i]] for i in range(len(k), 0, -1) if k[:i] in tz), "")
        yield {"kind": "place", "key": k, "a": v, "b": z, "c": "", "d": ""}

@source("ipverse-as-ip-blocks", "media-telecom", "ipverse", "CC0 1.0", "https://github.com/ipverse/as-ip-blocks/blob/master/LICENSE", "https://github.com/ipverse/as-ip-blocks", "Names and descriptions of the networks are left out.")
def _(get):
    """IPv4 blocks and the AS that announces them, from the daily bulk archive: one block in three. Neighbouring blocks of one AS come joined."""
    a = next(a for a in get.json("https://api.github.com/repos/ipverse/as-ip-blocks/releases/latest")["assets"] if a["name"] == "as-ip-blocks.tar.gz")
    with tarfile.open(get.file(a["url"], "blocks.tar.gz", headers={"Accept": "application/octet-stream"})) as z:
        for m in z:
            if not m.name.endswith("/aggregated.json"): continue
            x = json.load(z.extractfile(m))
            for q in x["prefixes"]["ipv4"]:
                if h("as", q) % 3 == 0: yield {"asn": int(x["asn"]), "prefix": q}

CCE = "https://raw.githubusercontent.com/NYPL/catalog_of_copyright_entries_project/master/xml/"
@source("nypl-copyright-entries", "media-telecom", "New York Public Library, from the US Copyright Office's Catalog of Copyright Entries", "CC0 1.0", "https://github.com/NYPL/catalog_of_copyright_entries_project/blob/master/LICENSE", "https://github.com/NYPL/catalog_of_copyright_entries_project")
def _(get):
    tx = lambda s: clean(re.sub(r"<[^>]+>", " ", s or ""))
    first = lambda k, e: (re.search(r"(?s)<%s[ >].*?</%s>" % (k, k), e) or [""])[0]
    for f in ("1950/1950_v4_n1", "1950/1950_v4_n2", "1953/1953_v7_n1", "1953/1953_v7_n2", "1954/1954_v8_n1", "1954/1954_v8_n2", "1955/1955_v9_n1", "1955/1955_v9_n2"):
        t = open(get.file(CCE + f + ".xml", f[5:] + ".xml"), errors="replace").read()
        for e in re.findall(r"(?s)<copyrightEntry .*?</copyrightEntry>", t):
            if "<additionalEntry" in e: continue
            d = re.search(r'<regDate date="(\d{4}-\d\d-\d\d)"', e); n = re.search(r"<regNum>([^<]+)</regNum>", e)
            if d and n: yield {"reg": n.group(1), "date": d.group(1), "title": tx(first("title", e))[:300], "author": tx(first("authorName", e))[:120], "publisher": tx(first("pubName", e))[:120], "extent": tx(first("desc", e))[:80], "edition": tx(first("edition", e))[:60], "new_matter": tx(first("newMatterClaimed", e))[:160], "price": tx(first("price", e))[:40], "entry": tx(e)[:700], "volume": f}
@source("nypl-copyright-renewals", "media-telecom", "New York Public Library, from the US Copyright Office's renewal records", "CC0 1.0", "https://github.com/NYPL/cce-renewals/blob/master/LICENSE", "https://github.com/NYPL/cce-renewals")
def _(get):
    b = "https://raw.githubusercontent.com/NYPL/cce-renewals/master/"; ps = [f["path"] for f in get.json("https://api.github.com/repos/NYPL/cce-renewals/git/trees/master?recursive=1")["tree"] if re.match(r"data/19\d\d.*\.tsv$|data/.*\.tsv$", f["path"])]
    ps = [get.file(b + p, p.replace("/", "_")) for p in ps]
    return "select oreg, odat, id, rdat, left(title,200) title, left(author,100) author from read_csv(%s, all_varchar=true, header=true, delim='\t', quote='', escape='', union_by_name=true, ignore_errors=true) where odat >= '1949' and odat < '1956'" % ps

def wiki_text(x):
    """Wikitext to plain text."""
    x = re.sub(r"(?s)<!--.*?-->|<ref[^>]*/>|<ref.*?</ref>|<gallery.*?</gallery>|\{\|.*?\|\}", " ", x); x = re.sub(r"\{\{(?:w|wikt|W)\|([^{}|]*)(?:\|([^{}|]*))?[^{}]*\}\}", lambda m: m.group(2) or m.group(1), x)
    for _ in range(4): x = re.sub(r"\{\{[^{}]*\}\}", " ", x)
    for _ in range(3): x = re.sub(r"(?i)\[\[(?:image|file|category|[a-z-]{2,12}):[^\[\]]*(?:\[\[[^\]]*\]\][^\[\]]*)*\]\]", " ", x)
    x = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]|]*)\]\]", r"\1", x); x = re.sub(r"\[https?://\S+\s*([^\]]*)\]", r"\1", x); x = re.sub(r"__[A-Z]+__|\{\{w\|[^|\]}]*\||\]\]|\[\[|\}\}|\{\{", "", x); return clean(re.sub(r"'{2,}|<[^>]+>", "", x))
@source("wikinews-english", "media-telecom", "Wikinews contributors, Wikimedia Foundation", "CC BY 2.5", "https://en.wikinews.org/wiki/Wikinews:Copyright", "https://dumps.wikimedia.org/enwikinews/")
def _(get):
    t = bz2.open(get.file("https://dumps.wikimedia.org/enwikinews/latest/enwikinews-latest-pages-articles-multistream.xml.bz2"), "rt", encoding="utf-8").read()
    for a, i, x in (m.groups() for m in (re.search(r"(?s)<title>([^<]*)</title>\s*<ns>0</ns>\s*<id>(\d+)</id>.*?<text[^>]*>(.*?)</text>", q) for q in t.split("<page>")) if m):
        x = html.unescape(x); d = re.search(r"(?i)\{\{(?:date|byline\|date=)\|?([A-Z][a-z]+ \d{1,2}, \d{4})", x)
        if not re.search(r"(?i)\{\{publish(?:ed)?\}\}|\[\[Category:Published", x) or not d: continue
        b = re.split(r"(?m)^==+ *(?:Sources?|Related news|References|External links|See also)", x)[0]
        yield {"id": i, "title": html.unescape(a), "date": datetime.datetime.strptime(d.group(1), "%B %d, %Y").date().isoformat(), "text": wiki_text(b)[:5000], "categories": re.findall(r"\[\[Category:([^\]|]+)", x), "templates": sorted({m.strip().lower() for m in re.findall(r"\{\{([^|}\n]{2,40})", x)}), "correction": wiki_text((re.search(r"(?is)\{\{correction\s*\|((?:[^{}]|\{\{[^{}]*\}\})*)\}\}", x) or ["", ""])[1])[:900]}

@source("iptc-media-topics", "media-telecom", "International Press Telecommunications Council (IPTC)", "CC BY 4.0", "https://cv.iptc.org/newscodes/mediatopic/", "https://cv.iptc.org/newscodes/mediatopic/")
def _(get):
    for c in get.json("https://cv.iptc.org/newscodes/mediatopic/?format=json&lang=x-all")["conceptSet"]:
        yield {"code": c["qcode"], "retired": str(c.get("retired") or ""), "parent": (c.get("broader") or [""])[0].split("/")[-1], "labels": json.dumps(c["prefLabel"], ensure_ascii=False), "definitions": json.dumps(c.get("definition", {}), ensure_ascii=False), "modified": (c.get("modified") or "")[:10]}

@source("moma-collection", "media-telecom", "The Museum of Modern Art, New York", "CC0 1.0", "https://github.com/MuseumofModernArt/collection/blob/main/LICENSE", "https://github.com/MuseumofModernArt/collection")
def _(get):
    p = get.file("https://media.githubusercontent.com/media/MuseumofModernArt/collection/main/Artworks.csv")
    return "select ObjectID, Title, Date, Medium, left(Dimensions,200) Dimensions, Classification, Department, left(ConstituentID,30) artist, DateAcquired, URL, \"Duration (sec.)\" as duration_s from %s where Medium is not null" % (CSV % p)

# ------------------------------------------------------------------ network operations
def announced():
    """Address blocks with the AS that announces them, and the two ASes that announce the blocks next to them in the list."""
    X = [(ipaddress.ip_network(p), a) for p, a in {x["prefix"]: x["asn"] for x in rows("select * from {ipverse-as-ip-blocks} order by prefix, asn")}.items()]; X.sort(); A = [a for _, a in X]
    return sorted(((n, a, [b for b in A[max(0, i - 3):i + 4] if b != a] or [a + 1]) for i, (n, a) in enumerate(X)), key=lambda x: h("route", x[0]))
BLOCKS = "https://github.com/ipverse/as-ip-blocks/tree/master/as/%d"
def inside(r, net, k):
    """A random /k inside a network."""
    return ipaddress.ip_network((int(net.network_address) + (r.getrandbits(k - net.prefixlen) << (32 - k)), k))

@family("route_origin_validity", "network-operations", "choice", "arithmetic", "compute",
    "A route arrives from a peer, and the table lists the route origin authorisations on file. An authorisation covers the route if its prefix contains the whole route. The route is valid if a covering authorisation names the route's origin AS and its maximum length is at least the route's length. It is invalid if authorisations cover it but none of them makes it valid. Otherwise there is no covering authorisation. What is the state of the route?",
    {"valid": "Valid", "invalid": "Invalid: covered, but no authorisation fits", "not_found": "No authorisation covers it"},
    "Computed by code with the rule of RFC 6811. The address block and its origin AS are real, from a daily list of announced blocks; the authorisations are written by code for this exercise and are not real registry entries.", ["ipverse-as-ip-blocks"], numeric=True, decision="Accept, drop or down-rank a route by its RPKI state.")
def _():
    for i, (net, a, near) in enumerate(announced()):
        if i % 2 or not 12 <= net.prefixlen <= 24: continue
        r = rng("roa", net); k = net.prefixlen; R = []
        want = r.choice(["valid", "invalid", "invalid", "not_found"]); up = lambda: net.supernet(new_prefix=r.randint(max(8, k - 5), k))
        if want == "valid": c = up(); R.append((c, r.randint(k, 24), a))
        if want == "invalid" or r.random() < .35 and want == "valid":
            for _ in range(r.choice([1, 1, 2])):
                c = up()
                if c.prefixlen < k and r.random() < .55: R.append((c, r.randint(c.prefixlen, k - 1), a))
                else: R.append((c, r.randint(k, 24), r.choice(near)))
        while len(set(R)) < 5:   # rows that do not cover the route: neighbours, and smaller blocks inside it
            q = r.random(); m = r.randint(max(9, k - 3), 24)
            if q < .35 and k < 24: c = inside(r, net, r.randint(k + 1, 24))
            else: c = inside(r, net.supernet(new_prefix=max(8, min(k, m - r.randint(1, 4)))), m)
            if not net.subnet_of(c): R.append((c, r.randint(c.prefixlen, 24), a if r.random() < .75 else r.choice(near)))
        R = sorted(set(R)); r.shuffle(R); cov = [x for x in R if net.subnet_of(x[0])]; ok = [x for x in cov if x[2] == a and x[1] >= k]; lab = "valid" if ok else "invalid" if cov else "not_found"
        yield Cand("AS%d" % a, "Route: %s\nOrigin AS: AS%d\n\nAuthorisations on file\nPrefix | maximum length | AS\n%s" % (net, a, "\n".join("%s | /%d | AS%d" % x for x in R)), lab, source_id=str(net), url=BLOCKS % a, evidence={"covering": ["%s max /%d AS%d" % x for x in cov], "fitting": len(ok)})

@family("next_hop_for_address", "network-operations", "choice", "arithmetic", "compute",
    "A router sends each packet by the most specific route that contains the destination address. Through which port does this packet leave?", {},
    "Computed by code: longest prefix match. One prefix is a block that a network really announces; the other rows and the port names are written by code around it.", ["ipverse-as-ip-blocks"], numeric=True, decision="Trace where traffic for an address goes before changing a route.")
def _():
    for i, (net, a, _) in enumerate(announced()):
        if not i % 2 or not 11 <= net.prefixlen <= 23: continue
        r = rng("hop", net); k = net.prefixlen; ip = net.network_address + r.randrange(1, net.num_addresses - 1); T = {net}
        for _ in range(r.choice([0, 1, 1, 2])): T.add(net.supernet(new_prefix=r.randint(max(8, k - 6), k - 1)))
        if r.random() < .5: T.add(ipaddress.ip_network("%s/%d" % (ip, r.randint(k + 1, 28)), strict=False))
        while len(T) < 7:
            m = r.randint(k, 28); base = ipaddress.ip_network("%s/%d" % (ip, max(8, m - r.randint(1, 4))), strict=False); c = inside(r, base, m)
            if ip not in c: T.add(c)
        T = sorted(T); r.shuffle(T); hit = max((c for c in T if ip in c), key=lambda c: c.prefixlen); P = r.sample(range(1, 25), len(T)); port = dict(zip(T, ("port %d" % p for p in P))); d = r.random() < .5
        o, lab = lettered(r, port[hit], [port[c] for c in T if c != hit][:5])
        if len([c for c in T if ip in c]) < 2 and r.random() < .6: continue
        yield Cand("AS%d" % a, "Destination address: %s\n\nRoutes\n%s%s" % (ip, "\n".join("%s via %s" % (c, port[c]) for c in T), "\n0.0.0.0/0 via port 25" if d else ""), lab, o, str(net), BLOCKS % a, {"matching": sorted(map(str, (c for c in T if ip in c))), "chosen": str(hit)})

# ------------------------------------------------------------------ telecom services and numbering
def draw(p, r, trees={}):
    """A random string that a digit pattern accepts."""
    from re import _parser as sp
    if p not in trees: trees[p] = sp.parse(p)
    def go(t):
        s = ""
        for op, v in t:
            op = str(op)
            if op == "LITERAL": s += chr(v)
            elif op == "IN":
                C = []
                for o, w in v: C += [chr(w)] if str(o) == "LITERAL" else [chr(c) for c in range(w[0], w[1] + 1)] if str(o) == "RANGE" else list("0123456789")
                s += r.choice(C)
            elif op == "BRANCH": s += go(r.choice(v[1]))
            elif op == "SUBPATTERN": s += go(v[3])
            elif op == "MAX_REPEAT": s += "".join(go(v[2]) for _ in range(r.randint(v[0], min(v[1], v[0] + 3))))
            else: raise ValueError(op)
        return s
    return go(trees[p])
PHONE = {"fixedLine": "Fixed line", "mobile": "Mobile", "tollFree": "Free to the caller", "premiumRate": "Premium rate", "sharedCost": "Shared cost", "voip": "Internet telephony (VoIP)", "personalNumber": "Personal number that follows its owner", "uan": "Company-wide number (universal access)", "pager": "Pager"}
@family("phone_number_type", "telecom-services", "choice", "publisher_field", "classify",
    "Which kind of number is this under the numbering plan of the country or territory? The hidden digits are shown as x and do not change the answer.", PHONE,
    "The number range's type in Google's libphonenumber metadata, which is kept from national numbering plans. Code draws a number from the range, hides the last digits, and keeps it only if 80 random completions all fall in the same single type.", ["libphonenumber-metadata"], numeric=True, decision="Rate, route or block a call by the kind of number.")
def _():
    T = defaultdict(dict); cc = {}
    for x in rows("select key, a, b, c from {libphonenumber-metadata} where kind='type' and b not in ('generalDesc') order by key, b"): T[x["key"]][x["b"]] = re.compile(x["c"]); cc[x["key"]] = x["a"]
    for t in sorted(T):
        if not t.isalpha() or len(t) != 2: continue
        for k, p in T[t].items():
            if k not in PHONE: continue
            r = rng("phone", t, k); seen = set(); C = []
            for _ in range(90): C.append(draw(p.pattern, r))
            for n in C:
                if len(seen) >= (22 if k in ("fixedLine", "mobile") else 34) or len(n) < 6: continue
                for keep in range(3, len(n) - 2):   # the shortest beginning that settles the type
                    if n[:keep] in seen: break
                    hits = 0
                    for _ in range(80):
                        t2 = n[:keep] + "".join(r.choice("0123456789") for _ in n[keep:]); own = p.fullmatch(t2)
                        if any(z.fullmatch(t2) for j, z in T[t].items() if j != k): hits = -1; break
                        hits += bool(own)
                    if hits > 3:
                        s = n[:keep]; seen.add(s)
                        yield Cand(t, "Country or territory (ISO code): %s\nNumber: +%s %s" % (t, cc[t], s + "x" * (len(n) - keep)), k, source_id="%s-%s-%s" % (t, k, s), url="https://github.com/google/libphonenumber/blob/master/resources/PhoneNumberMetadata.xml", evidence={"range": p.pattern[:300]}); break

F471 = "https://opendata.usac.org/resource/qdmp-ygft.json?funding_request_number="
fl = lambda v: float(v or 0)
def frn_text(x):
    d = lambda k: (x[k] or "")[:10] or "not given"
    return "\n".join(["Funding year: %s" % x["funding_year"], "Applicant: %s in %s" % (x["organization_entity_type_name"], x["state"]), "Service: %s" % x["form_471_service_type_name"], "Purchase: %s, awarded %s, runs %s to %s" % (x["contract_type_name"], d("award_date"), d("service_start_date"), d("contract_expiration_date")), "Bids received: %s" % (x["bid_count"] or "not given"),
        "Request for bids posted: %s" % (x["was_fcc_form_470_posted"] or "not given"), "Application filed: %s" % (x["is_certified_in_window"] or "not given"), "Monthly charges: %s, of which not eligible %s, for %s months" % (money(fl(x["total_monthly_recurring_cost"]), 2), money(fl(x["total_monthly_recurring_ineligible_costs"]), 2), x["months_of_service"] or 0),
        "One-time charges: %s, of which not eligible %s" % (money(fl(x["total_one_time_costs"]), 2), money(fl(x["total_ineligible_one_time_costs"]), 2)), "Eligible cost for the year: %s" % money(fl(x["total_pre_discount_costs"]), 2), "Discount rate: %.0f%%" % (100 * fl(x["dis_pct"])), "Amount requested: %s" % money(fl(x["funding_commitment_request"]), 2), "Applicant's description: %s" % (clean(x["narrative"], 700) or "none")])
PRIV = re.compile(r"[\w.]+@[\w.]+|\(?\d{3}\)?[-. ]\d{3}[-. ]\d{4}|\b(?:Mr|Mrs|Ms|Dr)\.? [A-Z]")
@family("broadband_funding_outcome", "telecom-services", "score", "later_record", "forecast",
    "A school or library asked the US E-Rate programme to pay part of its telecom or network costs. The application was not withdrawn. How much of the requested amount did the programme commit in the end?",
    {"0": "Nothing: denied", "1": "A part of it", "2": "All of it, or more"},
    "The final status and commitment of the same request in the administrator's data, set months after the application; the application is shown in its original version. A difference of up to $1 counts as all.", ["usac-e-rate-funding-requests"], natural={"0": .020, "1": .165, "2": .815}, decision="Check which funding requests need more evidence before they are filed.")
def _():
    for x in rows("select * from {usac-e-rate-funding-requests} where status in ('Funded','Denied') order by funding_request_number"):
        q, c = fl(x["funding_commitment_request"]), fl(x["final_commitment"])
        if q < 100 or PRIV.search(x["narrative"] or "") or named(x["narrative"] or ""): continue
        lab = "0" if x["status"] == "Denied" else "1" if c < q - 1 else "2"
        if lab == "2" and h("e", x["funding_request_number"]) % 100 < 45: continue
        yield Cand(x["establishing_form_470"] or x["funding_request_number"], frn_text(x), lab, source_id=x["funding_request_number"], url=F471 + x["funding_request_number"], evidence={"status": x["status"], "requested": q, "committed": c, "share": round(c / q, 3)}, date=x["decided"])

@family("funding_request_adds_up", "telecom-services", "noul", "injected_error", "verify",
    "Do the figures of this funding request agree? Eligible monthly charges times the months, plus eligible one-time charges, give the eligible cost for the year. That cost times the discount rate gives the amount requested. Differences under $1 are rounding.", YN,
    "Real E-Rate requests whose figures agree. In half of them code changes one figure by 0.5% to 10%.", ["usac-e-rate-funding-requests"], numeric=True, decision="Check a funding request before it is filed.")
def _():
    for x in rows("select * from {usac-e-rate-funding-requests} order by funding_request_number"):
        m, rc, ri, o, oi, t, p, f = [fl(x[k]) for k in ("months_of_service", "total_monthly_recurring_cost", "total_monthly_recurring_ineligible_costs", "total_one_time_costs", "total_ineligible_one_time_costs", "total_pre_discount_costs", "dis_pct", "funding_commitment_request")]
        ok = lambda m, rc, ri, o, oi, t, p, f: abs((rc - ri) * m + o - oi - t) < 1 and abs(t * p - f) < 1
        if not (rc > 0 and m > 1 and f > 50 and ok(m, rc, ri, o, oi, t, p, f)) or (o == 0 and ri == 0 and h("k", x["funding_request_number"]) % 100 >= 45): continue
        r = rng("add", x["funding_request_number"]); V = {"monthly": rc, "ineligible_monthly": ri, "one_time": o, "ineligible_one_time": oi, "year": t, "request": f}; ev = {"changed": None}; lab = "yes"
        if r.random() < .5:
            k = r.choice([k for k, v in V.items() if v >= 10])
            for _ in range(40):   # small errors only: a large one shows without any arithmetic
                n, how = corrupt(r, V[k]); n = abs(n) + (V[k] - int(V[k]))
                if how != "sign" and .005 <= abs(n / V[k] - 1) <= .1: break
            else: n = round(V[k] * (1 + r.choice([-1, 1]) * r.uniform(.01, .1)), 2)
            if ok(m, *[n if j == k else V[j] for j in ("monthly", "ineligible_monthly", "one_time", "ineligible_one_time", "year")], p, n if k == "request" else f): continue
            ev = {"changed": k, "from": V[k], "to": n}; V[k] = n; lab = "no"
        yield Cand(x["establishing_form_470"] or x["funding_request_number"], "Service: %s\nMonthly charges: %s\n  of which not eligible: %s\nMonths of service: %d\nOne-time charges: %s\n  of which not eligible: %s\nEligible cost for the year: %s\nDiscount rate: %g%%\nAmount requested: %s" % (x["form_471_service_type_name"], money(V["monthly"], 2), money(V["ineligible_monthly"], 2), m, money(V["one_time"], 2), money(V["ineligible_one_time"], 2), money(V["year"], 2), round(100 * p, 1), money(V["request"], 2)), lab, source_id=x["funding_request_number"], url=F471 + x["funding_request_number"], evidence=ev, date=x["decided"])

GEAR = {"switch": "Switch", "access_point": "Wireless access point", "wireless_controller": "Wireless controller", "router": "Router", "firewall": "Firewall", "transceiver": "Transceiver", "module": "Module", "antenna": "Antenna", "cabling": "Cabling", "connectors": "Connectors", "racks": "Rack or cabinet", "ups": "Battery backup (UPS)", "caching": "Caching equipment", "licence": "Licence or operating system software", "installation": "Installation, activation and first set-up", "fees": "Fees, taxes and similar"}
GEAR_OF = {"Switch": "switch", "Access Point": "access_point", "Wireless Controller": "wireless_controller", "Router": "router", "Firewall Services & Components": "firewall", "Transceiver": "transceiver", "Module": "module", "Antenna": "antenna", "Cabling": "cabling", "Connectors": "connectors", "Racks & Cabinets": "racks", "UPS/ Battery Backup": "ups", "Caching Equipment": "caching", "License": "licence", "Operating System Software of Eligible Equipment": "licence", "Installation, Activation, & Initial Configuration": "installation", "Fees, Taxes, etc.": "fees"}
@family("network_equipment_type", "telecom-services", "choice", "publisher_field", "classify",
    "Under which product type does this line of a network purchase belong?", GEAR,
    "The product type that schools and libraries chose for the line on their E-Rate application. A model is used only if applications from at least two states name it and all of them chose the same type. Code joins two types that applicants use for the same products: licences, and operating system software.", ["usac-e-rate-line-items"], numeric=True, decision="Sort purchase lines by type before an eligibility check.")
def _():
    D = defaultdict(list)
    for x in rows("select * from {usac-e-rate-line-items} order by form_471_line_item_number"):
        if x["form_471_product_name"] in GEAR_OF: D[(x["form_471_manufacturer_name"] or "Other", re.sub(r"[\W_]+", "", x["model_of_equipment"].lower()))].append(x)
    for (mk, md), L in sorted(D.items()):
        if len({x["state"] for x in L}) < 2 or len({GEAR_OF[x["form_471_product_name"]] for x in L}) > 1 or len(md) < 4: continue
        x = L[h(mk, md) % len(L)]; one = fl(x["total_one_time_cost"]) > 0; cost, q, t = (x["total_one_time_cost"], x["one_time_quantity"], "each, one-time") if one else (x["total_monthly_cost"], x["monthly_quantity"], "each, per month")
        if fl(cost) <= 0 or PRIV.search(x["model_of_equipment"]): continue
        yield Cand(md[:5], "Maker: %s\nModel or description: %s\nPrice: %s %s\nQuantity: %s" % (mk if mk != "Other" else "not on the list of makers", clean(x["model_of_equipment"], 200), money(cost, 2), t, q or "not given"), GEAR_OF[x["form_471_product_name"]], source_id=x["form_471_line_item_number"], url="https://opendata.usac.org/resource/hbj5-2bpj.json?form_471_line_item_number=" + x["form_471_line_item_number"], evidence={"product_type": x["form_471_product_name"], "lines": len(L), "states": len({x["state"] for x in L})}, date=x["funding_year"])

# ------------------------------------------------------------------ adverts and marketing calls
FCC = "https://opendata.fcc.gov/resource/3xyp-aqkj.json?id="
US_TZ = ("America/New_York", "America/Chicago", "America/Denver", "America/Phoenix", "America/Los_Angeles", "America/Boise", "America/Juneau", "Pacific/Honolulu", "America/Anchorage")
@family("call_time_allowed", "adverts-calls", "noul", "arithmetic", "compute",
    "US rules allow telephone sales calls to a home only from 8 am to 9 pm, by the clock at the place that is called. May this call be made at the time shown?", YN,
    "Computed by code from the time zones of both places, with daylight saving time (47 CFR 64.1200(c)(1)). The places and their time zones come from Google's libphonenumber data; code picks the pair and the time, at least ten minutes from a limit.", ["libphonenumber-metadata"], numeric=True, decision="Hold or place a sales call.")
def _():
    from zoneinfo import ZoneInfo
    P = [x for x in rows("select key, a, b from {libphonenumber-metadata} where kind='place' order by key") if x["b"] in US_TZ and re.fullmatch(r"[A-Z][\w .'-]+, [A-Z]{2}", x["a"]) and len(x["key"]) >= 7]; Z = {z: ZoneInfo(z) for z in US_TZ}; by = defaultdict(list)
    for x in P: by[x["b"]].append(x)
    H = [x for x in P if x["b"] in ("America/New_York", "America/Chicago", "America/Los_Angeles", "America/Denver", "America/Phoenix")]; zs = sorted(by)
    for i in range(30000):
        r = rng("callt", i); c = r.choice(by[r.choice(zs)]) if r.random() < .6 else r.choice(P); a = r.choice(H)
        if a["b"] == c["b"] and r.random() < .8: continue
        lim = r.choice([8, 21]); d = datetime.date(2025, 1, 1) + datetime.timedelta(r.randrange(900)); off = r.choice([-1, 1]) * r.randint(10, 200)
        t = datetime.datetime(d.year, d.month, d.day, lim, 0, tzinfo=Z[c["b"]]) + datetime.timedelta(minutes=off); t = t.replace(minute=t.minute // 5 * 5); m = t.hour * 60 + t.minute
        if min(abs(m - 480), abs(m - 1260)) < 10: continue
        s = t.astimezone(datetime.timezone.utc).astimezone(Z[a["b"]]); u = c["key"][1:]
        yield Cand(c["a"], "Caller's office: %s\nTime at the caller's office: %s, %s %d %s %d\nPlace called: %s (area code %s)\nPurpose: sales call to a home" % (a["a"], s.strftime("%I:%M %p").lstrip("0").lower(), s.strftime("%A"), s.day, MON[s.month - 1], s.year, c["a"], u[:3]), "yes" if 480 <= m <= 1260 else "no", source_id="%s-%d" % (c["key"], i), url="https://github.com/google/libphonenumber/blob/master/resources/timezones/map_data.txt", evidence={"local_time_at_place_called": t.strftime("%H:%M"), "zone_called": c["b"], "zone_caller": a["b"]})

@family("caller_number_reported_again", "adverts-calls", "noul", "later_record", "forecast",
    "A consumer reported an unwanted call to the US telecom regulator. Will another complaint about the same caller number arrive in the next 30 days? The last four digits are hidden.", YN,
    "Whether the regulator's public complaint data holds a later complaint with the same caller number, received 1 to 30 days afterwards. Placeholder numbers such as 000-000-0000 are left out.", ["fcc-consumer-complaints"], numeric=True, decision="Choose which reported numbers to block or trace first.")
def _():
    X = list(rows("select *, received::date rd from {fcc-consumer-complaints} where not dummy and received >= '2024-01-01' order by received, id")); last = X[-1]["rd"]; N = defaultdict(list); six = defaultdict(list); day = datetime.timedelta(1)
    for x in X: N[x["number_key"]].append(x["rd"]); six[x["first_six"]].append(x["rd"])
    for x in X:
        d = x["rd"]
        if d > last - 32 * day or d < datetime.date(2024, 3, 1) or datetime.date(2025, 8, 28) <= d <= datetime.date(2025, 11, 30): continue
        again = any(d < y <= d + 30 * day for y in N[x["number_key"]]); before = sum(d - 60 * day <= y < d for y in N[x["number_key"]]); same = sum(y == d for y in N[x["number_key"]]) - 1; near = sum(d - 30 * day <= y < d for y in six[x["first_six"]]) - sum(d - 30 * day <= y < d for y in N[x["number_key"]])
        yield Cand(x["number_key"], "Complaint received: %s\nTime of call: %s\nCaller number: %s-%s-xxxx\nReached on: %s\nKind of call: %s\nConsumer's state: %s\nOther complaints about this number on the same day: %d\nComplaints about this number in the 60 days before: %d\nComplaints about other numbers with the same first six digits in the 30 days before: %d" % (d, x["issue_time"] or "not given", x["first_six"][:3], x["first_six"][3:], x["method"] or "not given", x["kind"] or "not given", x["state"] or "not given", same, before, near), "yes" if again else "no", source_id=x["id"], url=FCC + x["id"], evidence={"later_complaints_in_30_days": sum(d < y <= d + 30 * day for y in N[x["number_key"]])}, date=str(d + 30 * day))

@family("real_impossible_caller_id", "adverts-calls", "noul", "arithmetic", "verify",
    "A consumer's phone showed this caller number. In the North American plan an area code starts with 2 to 9, has no 9 as its second digit and does not end in 11; the next three digits also start with 2 to 9 and do not end in 11. Could this number have been assigned to a caller?", YN,
    "Computed by code with the rules in the question. The numbers are real caller numbers from complaints to the US telecom regulator; those that break a rule were made up by the caller or mistyped by the consumer.", ["fcc-consumer-complaints"], numeric=True, real=True, decision="Block calls that show a number nobody can own.")
def _():
    bad = lambda s: [k for k, b in (("area code starts with 0 or 1", s[0] in "01"), ("area code has 9 as second digit", s[1] == "9"), ("area code ends in 11", s[1:3] == "11"), ("next three digits start with 0 or 1", s[3] in "01"), ("next three digits end in 11", s[4:6] == "11")) if b]
    n = Counter(); seen = set()
    for x in rows("select * from {fcc-consumer-complaints} where not dummy order by md5(id)"):
        s = x["first_six"]; b = bad(s); k = "bad" if b else "close" if s[1] in "19" or s[4] in "19" or "11" in s else "plain"
        if s in seen or n[k] >= {"bad": 700, "close": 400, "plain": 300}[k]: continue
        seen.add(s); n[k] += 1; yield Cand(x["number_key"], "Caller number shown: %s-%s-xxxx\nKind of call: %s\nReached on: %s\nTime of call: %s" % (s[:3], s[3:], x["kind"], x["method"] or "not given", x["issue_time"] or "not given"), "no" if b else "yes", source_id=x["id"], url=FCC + x["id"], evidence={"rules_broken": b}, date=x["received"])

GENERAL = {"2018": datetime.date(2018, 11, 6), "2020": datetime.date(2020, 11, 3), "2022": datetime.date(2022, 11, 8), "2024": datetime.date(2024, 11, 5), "2026": datetime.date(2026, 11, 3)}
def fec(where="true"):
    q = "select *, try_cast(try_strptime(dissem_dt,'%d-%b-%y') as date) d, try_cast(try_strptime(receipt_dat,'%d-%b-%y') as date) r, coalesce(can_office,'')||'-'||coalesce(can_office_state,'')||'-'||coalesce(can_office_dis,'') race from {fec-independent-expenditures} where " + where
    return rows(q + " order by file_num, tran_id, image_num")
OFF = {"P": "President", "S": "US Senate", "H": "US House"}
race_name = lambda x: OFF[x["can_office"]] + (", " + x["can_office_state"] if x["can_office"] != "P" and x["can_office_state"] else "") + (" district " + x["can_office_dis"] if x["can_office"] == "H" and x["can_office_dis"] else "")
day_of = lambda d: "%d %s %d" % (d.day, MON[d.month - 1], d.year)
@family("political_ad_report_on_time", "adverts-calls", "choice", "arithmetic", "compute",
    "US groups that buy adverts for or against a candidate without the campaign must report fast. Up to and including the 20th day before the election, a report is due once spending on the race in the year reaches $10,000, by the end of the second day after the advert first goes out. After that day the limit is $1,000 and the report is due by the end of the next day. Did the report of this advert arrive in time?",
    {"in_time": "Yes, in time", "late": "No, late", "not_due": "No fast report was due"},
    "Computed by code from the dates and amounts in the spender's filing, with the rule in the question (11 CFR 104.4). It is not a finding by the election commission: some filings repeat an advert that an earlier report had already shown.", ["fec-independent-expenditures"], numeric=True, decision="Check the deadline before an advert goes out, or after it did.")
def _():
    for x in fec("ele_type='G' and amndt_ind='N' and amount>0 and running>=amount and dissem_dt is not null"):
        e = GENERAL.get(x["fec_election_yr"]); d, r = x["d"], x["r"]
        if not (e and d and r) or d.year != e.year or r < d or d > e - datetime.timedelta(2) or x["can_office"] not in OFF or x["can_office"] == "P" and e.year % 4: continue
        early = d <= e - datetime.timedelta(20); need = x["running"] >= (10000 if early else 1000); gap = (r - d).days; lim = 2 if early else 1; lab = "not_due" if not need else "in_time" if gap <= lim else "late"
        close = lim <= gap <= lim + 2 or abs((e - d).days - 20) <= 2 or .7 < x["running"] / (10000 if early else 1000) < 1.4
        if h("near", x["file_num"], x["tran_id"]) % 100 >= {"in_time": 25 if close else 6, "late": 100 if close else 30, "not_due": 100 if close else 80}[lab]: continue   # most reports are nowhere near a limit; those near one are kept more often
        yield Cand(x["spe_id"], "Election day: %s\nRace: %s\nAdvert first went out: %s\nCost of this advert: %s\nSpending on this race in the year, with this advert: %s\nReport received by the commission: %s" % (day_of(e), race_name(x), day_of(d), money(x["amount"], 2), money(x["running"], 2), day_of(r)), lab, source_id=x["file_num"] + "-" + (x["tran_id"] or ""), url="https://docquery.fec.gov/cgi-bin/fecimg/?" + x["image_num"], evidence={"days_before_election": (e - d).days, "days_to_report": gap, "limit": 10000 if early else 1000}, doc=x["file_num"], date=str(r))

@family("real_ad_running_total", "adverts-calls", "noul", "arithmetic", "verify",
    "One filing lists adverts for or against candidates in one race. On each line the running total should hold the spender's costs in this race for the year so far, so it cannot be smaller than the line's own cost plus the costs of all lines with an earlier date. Is a running total too small for that?", YN,
    "Computed by code with the test in the question, with a tolerance of $1. The figures are the spender's own, from filings with the US Federal Election Commission.", ["fec-independent-expenditures"], numeric=True, real=True, decision="Check a spending report before it is accepted.")
def _():
    G = defaultdict(list)
    for x in fec("ele_type='G' and dissem_dt is not null and amount is not null and running is not null"):
        if x["d"] and x["can_office"] in OFF: G[(x["file_num"], x["race"], x["fec_election_yr"])].append(x)
    n = Counter()
    for k in sorted(G, key=lambda k: h("rt", *k)):
        L = sorted(G[k], key=lambda x: (x["d"], x["running"], x["tran_id"] or ""))
        if not 3 <= len(L) <= 7 or len({x["d"] for x in L}) < 2 or min(x["amount"] for x in L) <= 0 or len({x["d"].year for x in L}) > 1: continue
        bad = [i for i, x in enumerate(L) if x["running"] < x["amount"] + sum(y["amount"] for y in L if y["d"] < x["d"]) - 1]; lab = "yes" if bad else "no"
        if any(L[i]["running"] <= 0 for i in bad) or n[lab] >= 400: continue
        n[lab] += 1; yield Cand(L[0]["spe_id"], "Race: %s\nDate | cost | running total\n%s" % (race_name(L[0]), "\n".join("%s | %s | %s" % (day_of(x["d"]), money(x["amount"], 2), money(x["running"], 2)) for x in L)), lab, source_id="%s-%s" % (k[0], k[1]), url="https://docquery.fec.gov/cgi-bin/fecimg/?" + L[0]["image_num"], evidence={"lines_too_small": [i + 1 for i in bad]}, doc=k[0], date=str(max((x["r"] for x in L if x["r"]), default="")))

# ------------------------------------------------------------------ news, books and collections
@family("copyright_renewed", "books-collections", "noul", "later_record", "forecast",
    "This book was registered for US copyright between 1950 and 1955. The copyright ended after 28 years unless somebody renewed it. Was it renewed?", YN,
    "Whether the New York Public Library's file of US renewal records holds a renewal with the same registration number and date. Books whose number or title turns up in a renewal under another date are left out. A renewal that the file misses would count as no.", ["nypl-copyright-entries", "nypl-copyright-renewals"], decision="Choose which old books to check first before a library puts them online.")
def _():
    reg = lambda s: re.sub(r"^([A-Z]+)0+", r"\1", re.sub(r"\W", "", s or "")); flat = lambda s: re.sub(r"\W", "", (s or "").lower())[:40]; R = {}; nums = set(); names = set()
    for x in rows("select * from {nypl-copyright-renewals}"): R[(reg(x["oreg"]), x["odat"])] = (x["id"], x["rdat"]); nums.add(reg(x["oreg"])); names.add(flat(x["title"]))
    for x in rows("select *, count(*) over (partition by reg) n from {nypl-copyright-entries} where reg similar to 'A[A-Z]?[0-9]+' order by reg, date"):
        if x["n"] > 1 or not x["title"] or not x["date"][:4] in ("1950", "1951", "1952", "1953", "1954", "1955"): continue
        k = R.get((reg(x["reg"]), x["date"])); kind = {"AF": "foreign book", "AI": "ad interim, printed abroad in English"}.get(re.match("[A-Z]+", x["reg"]).group(), "book")
        if not k and (reg(x["reg"]) in nums or flat(x["title"]) in names or h("cr", x["reg"]) % 100 >= 45): continue   # a doubtful match is left out, not called a no
        yield Cand(x["author"] or x["title"], "\n".join(["Title: " + x["title"]] + ["%s: %s" % (a, x[b]) for a, b in (("Author", "author"), ("Copyright owner or publisher", "publisher"), ("Extent", "extent"), ("Edition", "edition"), ("Claim covers", "new_matter"), ("Price", "price")) if x[b]] + ["Kind of registration: " + kind, "Registered: " + x["date"]]), "yes" if k else "no", source_id=x["reg"], url="https://github.com/NYPL/catalog_of_copyright_entries_project/blob/master/xml/%s.xml" % x["volume"], evidence={"registration": x["reg"], "renewal": k[0] if k else None, "renewed_on": k[1] if k else None}, date=str(k[1] or "")[:10] if k else str(int(x["date"][:4]) + 28))

MOMA = {"photograph": "Photograph", "print": "Print", "illustrated_book": "Illustrated Book", "drawing": "Drawing", "design": "Design", "architecture": "Architecture", "painting": "Painting", "video": "Video", "notebook": "Notebook", "sculpture": "Sculpture", "multiple": "Multiple", "periodical": "Periodical", "installation": "Installation", "audio": "Audio", "ephemera": "Ephemera", "film": "Film"}
MOMA_TEXT = {**MOMA, "illustrated_book": "Illustrated book, or a page or plate from one", "design": "Design object or graphic design", "architecture": "Architecture: drawing, model or plan of a building", "multiple": "Multiple: an object made in an edition", "ephemera": "Ephemera: cards, flyers and similar"}
SITTER = re.compile(r"(?i)\b(?:elementary|middle|high|public|primary|grammar) schools?\b|\b(?:first|second|third|fourth|fifth|sixth|seventh|eighth|\d+th) grade|\bserved [\w.]+ (?:years|months)|\bscene of (?:the )?(?:crime|arrest)|\bsentence for\b|death row|\binmates?\b|\bwitness at\b|\bvictims?\b|\bmental hospital|\basylum\b")
NEAR_KIN = re.compile(r"(?i)\b(?:schools?|students?|pupils?|class|prison\w*|jail|hospital|patients?|orphan\w*|murder\w*|suicide|execut\w*|arrest\w*|accident|dead|daughters?|sons?|boys?|girls?|child(?:ren)?|baby|mother|father|wife|widow|husband|family)\b")
def private_sitter(x):
    """Whether the title of a work may name a private person: a pupil at a school, somebody in a criminal case, a named person with a family word, or anybody named in the title of a photograph."""
    t = x["Title"] or ""
    if SITTER.search(t): return True
    P = [n for n in people(t) if n[0] in first_names() or n[0].lower() in lists()[0]]
    return bool(P) and (x["Classification"] == "Photograph" or bool(NEAR_KIN.search(t)))
@family("museum_object_class", "books-collections", "choice", "publisher_field", "classify",
    "Under which class does the museum of modern art catalogue this work?", MOMA_TEXT,
    "The Classification field of the Museum of Modern Art's own collection data.", ["moma-collection"], decision="Catalogue a new object from its label text.")
def _():
    B = {v: k for k, v in MOMA.items()}; n = Counter()
    for x in rows("select * from {moma-collection} order by md5(ObjectID)"):
        k = B.get(x["Classification"]); a = (k, x["artist"]); w = re.sub(r"\W", "", (x["Medium"] or "").lower())
        if not k or n[a] >= 25 or n[(k, w)] >= 60 or not x["URL"] or private_sitter(x) or re.search(r"\b%s\b" % re.escape(MOMA[k].lower()), (x["Title"] or "").lower()): continue
        n[a] += 1; n[(k, w)] += 1
        yield Cand(x["artist"] or x["ObjectID"], "\n".join("%s: %s" % (l, clean(x[c], 400)) for l, c in (("Title", "Title"), ("Date", "Date"), ("Medium", "Medium"), ("Dimensions", "Dimensions"), ("Duration in seconds", "duration_s")) if x[c]), k, source_id=x["ObjectID"], url=x["URL"], evidence={"classification": x["Classification"], "department": x["Department"]}, date=x["DateAcquired"] or "")

LANGS = {"en-GB": "English", "de": "German", "sv": "Swedish", "pt-PT": "Portuguese (Portugal)", "pt-BR": "Portuguese (Brazil)", "da": "Danish", "zh-Hans": "Chinese", "nb-NO": "Norwegian", "fr": "French", "es": "Spanish", "ar": "Arabic", "nl": "Dutch"}
@family("news_code_for_definition", "news-publishing", "choice", "publisher_field", "match",
    "News agencies tag stories with a shared list of topics that exists in many languages. Which topic does this definition describe?", {},
    "The definition and the names belong to the same entry of the IPTC Media Topics list. The wrong names are the topic's closest neighbours in the same list, shown in the same language.", ["iptc-media-topics"], decision="Map the topic codes of two news systems onto each other.")
def _():
    X = [{**x, "L": json.loads(x["labels"]), "D": json.loads(x["definitions"])} for x in rows("select * from {iptc-media-topics} where retired='' order by code")]; kids = defaultdict(list); by = {x["code"].split(":")[-1]: x for x in X}
    for x in X: kids[x["parent"]].append(x)
    for x in X:
        c = x["code"].split(":")[-1]; near = [y for y in kids[x["parent"]] if y is not x]; up = by.get(x["parent"]); far = ([up] if up else []) + kids[c] + ([y for y in kids[up["parent"]] if y is not up] if up else [])
        for l in ("en-GB", "de", "sv", "pt-PT", "pt-BR", "da", "zh-Hans"):
            r = rng("iptc", c, l); d = clean(x["D"].get(l), 700); m = r.choice([k for k in LANGS if x["L"].get(k) and k.split("-")[0] != l.split("-")[0]] or [None])
            if not m or len(d) < 25: continue
            W = r.sample(near, min(5, len(near))); W += r.sample(far, min(5 - len(W), len(far))); W = [y["L"][m] for y in W if y["L"].get(m)]
            if len(W) < 3 or x["L"][m].lower() in d.lower(): continue
            o, lab = lettered(r, x["L"][m], W); yield Cand(c, "Definition (%s): %s" % (LANGS[l], d), lab, o, x["code"], "https://cv.iptc.org/newscodes/mediatopic/" + c, {"topic": x["L"].get("en-GB"), "names_in": LANGS[m]}, date=x["modified"])

WNEWS = "https://en.wikinews.org/?curid="
STOP = set("a an the of in on at to for from by with and or as is are was were be been after over new says say said his her its their it he she they this that has have had will not no out up into who which than about more us uk".split())
toks = lambda s: {w for w in re.findall(r"[a-z0-9]{3,}", s.lower()) if w not in STOP}
MARKUP = re.compile(r"\{\{(?:w|W)\|(?:[^|\]}\n]*\|)?|\[\[(?:[^|\]}\n]*\|)?|\]\]|\}\}|\{\{|'{2,}")   # links that the authors did not close
CAPS = r"(?:Ma?c|O['’]|D['’]|Fitz)?[A-ZÀ-ÖØ-ÞĀĒĪŌŪ][a-zß-öø-ÿāēīōū]+(?:[-'’][A-ZÀ-ÖØ-Þ]?[a-zß-öø-ÿāēīōū]+)*"
PAIR = re.compile(r"(?<![\w’'-])(?=(%s) (?:[A-Z]\.? )?(%s)(?!\w))" % (CAPS, CAPS))
NO_NAME = set("""Zealand Zealander Zealanders Ltd Inc Hon Rt Mr Mrs Ms Te Tel Aviv Hong Kong Sri Lanka Lankan Las Los Vegas San Santa Sao São Saint St Mt Ngāti Ngati Ngāi Ngai Tahu Pāti Māori Maori Pākehā Pakeha Reo Tai Tokerau Whānau Whanau Aotearoa Auckland Wellington Christchurch Hamilton Dunedin Tauranga Rotorua Otago Southland Canterbury Waikato Manawatu Hawkes Palmerston Porou Whātua Whatua
America American Americans Britain British England English Scotland Scottish Wales Welsh Ireland Irish Europe European Africa African Asia Asian Australia Australian Australians Canada Canadian China Chinese Japan Japanese India Indian Pakistan Pakistani Iran Iranian Iraq Iraqi Israel Israeli Palestine Palestinian Gaza Russia Russian Ukraine Ukrainian France French Germany German Italy Italian Spain Spanish Mexico Mexican Brazil Brazilian Turkey Turkish Greece Greek Egypt Egyptian Syria Syrian Lebanon Lebanese Korea Korean Taiwan Indonesia Indonesian Malaysia Thailand Thai Vietnam Vietnamese Philippines Afghanistan Afghan Kenya Nigeria Nigerian Zimbabwe Sudan Somalia Fiji Fijian Samoa Samoan Tonga Tongan Pacific Atlantic London Paris Moscow Beijing Tokyo Sydney Melbourne Brisbane Perth Queensland Victoria Tasmania California Florida Texas York Washington Chicago Toronto Ontario Quebec Latin Puerto Rico Saudi Arabia Arab Arabian Emirates Sierra Leone Burkina Faso Buenos Aires El Al Costa
Christian Christians Muslim Muslims Jewish Jews Islam Islamic Catholic Catholics Anglican Hindu Sikh Buddhist Bible Nazi Olympics Olympic Commonwealth Labour Greens Tories Monday Tuesday Wednesday Thursday Friday Saturday Sunday January February March April May June July August September October November December Easter Christmas Anzac Waitangi
In On An As To It At Is Up By Of Or No So We He She They This That These Those There Then When While After Before During However Although According But And The For From With Hi Oh Ok Mainland North South East West Northern Southern Eastern Western Central United Kingdom States Union Nations Herald Times Post Tribune Google Twitter Facebook YouTube Wikipedia Boeing Airbus Microsoft Firefox Toyota Jazeera Reuters Associated Press Hollywood Broadway Grand Prix Premier League Airlines Airways Tangata Whenua Mana Runanga Rūnanga Karere Papa Tiriti Kaupapa Hikoi""".split())
CUED = re.compile(r"(?:\b(?:named|identified as|known as|called|Mr|Mrs|Ms|Miss|Dr|witness|resident|victim|spokes(?:man|woman|person)|driver|pilot|student|teacher)\.?,?|\b(?:said|says|told|added))\s$")
SPOKE = re.compile(r",? (?:who|aged)\b|, (?:\d\d?\b|an? (?:\w+ ){0,3}(?:witness|resident|student|teacher|driver|pilot|neighbou?r|father|mother|spokes\w+))| (?:said|says|told|added)\b")   # what stands beside a person's name
NOT_A_NAME = re.compile(r"^\w{3,}[.!?:;]|^(?:Irish|Asia Pages|India Daily|Sydney Gay|Eden Park|Victoria Cross|Merry Christmas)\b|\s(?:January|February|March|April|May|June|July|August|September|October|November|December) \d")   # finds of the shared list that run over the end of a sentence, or are a place or a date
def people(t):
    """[(first word, last word, start, end)] of each likely full name: from the shared list, from given names in the copyright catalogue, and any two words side by side that Wikinews never writes in lower case, unless they are places, peoples or firms."""
    F, low = first_names(), lower_words(); first, _, words = lists(); out = {(re.split(r"\s", t[a:c])[0], t[b:c], a, c) for a, b, c in named(t) if not NOT_A_NAME.search(t[a:c])}
    for m in PAIR.finditer(t):
        a, b = m.groups(); w = t[m.start() + len(a) + 1 + len(b):]; nxt = re.match(r"['’]?s? ([A-Za-z]+)", t[m.end(2):m.end(2) + 30])
        if a in NO_NAME or re.sub(r"['’]s$", "", b) in NO_NAME or b.lower() in AFTER or nxt and nxt.group(1)[0].isupper() and nxt.group(1).lower() in AFTER or ORG.search(b): continue
        known = a in F and low[b.lower()] < 15 or a.lower() in first and a.lower() not in words or bool(CUED.search(t[max(0, m.start() - 24):m.start()]) or SPOKE.match(t, m.end(2))); rare = low[a.lower()] <= 2 and low[re.sub(r"['’]s$", "", b).lower()] <= 2
        if known or rare and not re.search(r"\b(?:in|at|near|around|outside|across|the)\s$", t[max(0, m.start() - 9):m.start()]): out.add((a, re.sub(r"['’]s$", "", b), m.start(), m.end(2)))
    return sorted(out, key=lambda x: (x[2], -x[3], x))
ROLES = r"(?:presidents?|vice[- ]president|prime minister|premier|chancellor|ministers?|senators?|sen\.|congress(?:man|woman)|representative|rep\.|governor|gov\.|mayor|mp|mep|king|queen|prince|princess|pope|cardinal|archbishop|bishop|ambassador|secretary(?:[- ]general)?|attorney[- ]general|judge|justice|general|admiral|commissioner|chair(?:man|woman|person)?|chief|ceo|chief executive|executive|director|leader|spokes(?:man|woman|person)|candidate|nominee|speaker|professor|dr\.?|scientist|researcher|economist|analyst|astronaut|cosmonaut|astronomer|actor|actress|singer|musician|rapper|guitarist|author|writer|novelist|poet|film-?maker|producer|comedian|presenter|broadcaster|coach|manager|captain|skipper|player|footballer|striker|midfielder|defender|goalkeeper|quarterback|pitcher|batsman|bowler|golfer|swimmer|sprinter|cyclist|champion|founder|co-founder|editor|journalist|politician|diplomat|deputy|councillor|legislator|lawmaker|dictator|sir|dame|lord|lady)"
ROLE_BEFORE = re.compile(r"(?i)\b%s,?\s$" % ROLES); ROLE_AFTER = re.compile(r"(?i)(?:, | \()(?:[\w'’-]+ ){0,5}%s\b" % ROLES)
def in_role(t, n):
    """Whether the words beside a name give it a public role: 'Senator X', or 'X, the chairman'."""
    return bool(ROLE_BEFORE.search(t[max(0, n[2] - 28):n[2]]) or ROLE_AFTER.match(t, n[3]))
def around(t, n):
    """The sentence a name stands in."""
    a = max(t.rfind(". ", 0, n[2]), t.rfind("\n", 0, n[2]), 0); return t[a:min(k for k in (t.find(". ", n[3]), t.find("\n", n[3]), len(t)) if k >= 0)]
SAD = r"kill\w*|die[sd]?|dying|dead(?!line|lock)|deaths?|fatal\w*|arrest\w*|charged with|convict\w*|sentenced|jail\w*|prison\w*|imprison\w*|guilty|pleaded|murder\w*|manslaughter|homicide|stabb\w+|kidnap\w*|abduct\w*|hostages?|drown\w*|suicid\w*|cancer|diagnos\w+|coma|lawsuit|sued|custody|detain\w*|extradit\w+|assault\w*|abus\w+|harass\w+|robb(?:ed|ery|eries)|bodies|funeral|mourn\w*|overdose|HIV|AIDS|boys?|girls?|toddler|baby|infant|teenage\w*|school(?:girl|boy)s?"
HARSH = re.compile(r"(?i)\b(?:%s)\b" % SAD); HARSHER = re.compile(r"(?i)\b(?:%s|injur\w+|wound(?:ed|s)|hospital\w*|charges|trial|suspect(?:s|ed)?|accus\w+|alleg\w+|victims?|shot|shooting|missing|crash\w*|illness|ill|disease|infect\w+|surgery|court|bail|fraud|theft|stolen|rescued|heart attack|stroke)\b" % SAD)
SORE = re.compile(r"crime|\blaw$|\bcourts?\b|trial|murder|killing|obituar|deaths?\b|missing persons|accident|disaster|suicide|abuse|assault|shooting|^fires$|kidnap|hostage|mental health|police")
@functools.lru_cache
def wikinews():
    """No stories filed under crime, courts, accidents, disasters or death: a reading showed that code misses some names of victims and witnesses. Of the others, none with a sentence on such matters, on illness or on a child that names somebody whom the same story does not show in a public role."""
    X = [(x, x["title"] + ".\n" + x["text"]) for x in wikinews_all()]; N = [people(t) for _, t in X]; out = []
    for (x, t), P in zip(X, N):
        C = {re.sub(r"[_\s]+", " ", c).strip().lower() for c in x["categories"]}; bad = HARSH if "sports" in C else HARSHER; public = {n[:2] for n in P if in_role(t, n)}
        if any(SORE.search(c) for c in C) or any(n[:2] not in public and bad.search(around(t, n)) for n in P): continue
        out.append(x)
    return out
def wikinews_all():
    return [x for x in ({**x, "title": MARKUP.sub("", x["title"]), "text": re.sub(r"[\w.%+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}\b", "[email]", MARKUP.sub("", x["text"]))} for x in rows("select id, title, date, text, categories from {wikinews-english} order by id::int")) if len(x["text"]) > 500 and not re.search(r"(?i)wikinews|interview|shorts|crossword|\bposter|digest|results|schedule|review of", x["title"]) and not {"Missing persons", "Crime and law", "Obituaries"} & set(x["categories"]) and not HARD.search(x["text"]) and not re.search(r"year-old|\baged \d", x["text"])]   # these stories tend to name private persons
@family("news_headline", "news-publishing", "choice", "publisher_field", "match",
    "Which headline did this news story run under?", {},
    "The headline of the same Wikinews article. The wrong headlines are real ones: three that share the most words with this story, and one from an article close to it in time. A headline from the same weeks that shares a word with the right one, or many with the story, is left out: it may be about the same event.", ["wikinews-english"], decision="Attach the right headline to a story in a content system.")
def _():
    X = wikinews(); T = [toks(x["title"]) for x in X]; I = defaultdict(list)
    for i, t in enumerate(T):
        for w in t: I[w].append(i)
    order = sorted(range(len(X)), key=lambda i: (X[i]["date"], int(X[i]["id"]))); pos = {i: p for p, i in enumerate(order)}
    for i, x in enumerate(X):
        r = rng("wnh", x["id"]); S = Counter(); body = clean(re.sub(r"==+[^=]*==+", " ", x["text"]), 900); B = toks(body); day = x["date"].toordinal()
        for w in sorted(B):
            if len(I[w]) < 150:
                for j in I[w]: S[j] += 1
        fit = lambda j: len(T[j] & B) / len(T[j]); same = lambda j: abs(X[j]["date"].toordinal() - day) <= 45 and (bool(T[j] & T[i]) or fit(j) >= .4)   # may be about the same event
        W = sorted((j for j in sorted(S, key=lambda j: (-S[j], j))[:80] if j != i and len(T[j]) >= 3 and not same(j) and len(T[j] & T[i]) < .6 * len(T[i] | T[j])), key=lambda j: (-fit(j), j))[:3]
        for _ in range(200):
            if len(W) == 4: break
            j = order[(pos[i] + r.choice([-1, 1]) * r.randint(1, 60)) % len(order)]
            if j != i and j not in W and not same(j): W.append(j)
        if len(W) < 4: continue
        o, lab = lettered(r, x["title"], [X[j]["title"] for j in W])
        if toks(x["title"]) and x["title"].lower() not in body.lower(): yield Cand(x["id"], body, lab, o, x["id"], WNEWS + x["id"], {"headline": x["title"]}, date=str(x["date"]))

MONTH = r"(?:January|February|March|April|May|June|July|August|September|October|November|December)"
def impossible(t, new):
    """Whether a statement holds a date, time or year that cannot be: then it shows itself to be wrong without the story."""
    return any(int(d) > 31 or int(d) == 0 for d in re.findall(r"\b%s (\d{1,3})\b(?!,?\d)" % MONTH, t) + re.findall(r"\b(\d{1,3})(?:st|nd|rd|th)? (?:of )?%s\b" % MONTH, t)) or any(int(a) > 23 or int(b) > 59 for a, b in re.findall(r"\b(\d{1,3})[:.](\d\d)(?= ?(?:[ap]\.?m|UTC|GMT|EST|local|\())", t) + re.findall(r"\b(\d{1,3}):(\d\d)\b", t)) or any(int(a) > 12 for a in re.findall(r"(?i)\b(\d{1,3}) ?[ap]\.?m\b", t)) or bool(re.search(r"(?i)\b(?:in|since|until|by|%s|of|from|the) %s\b(?! [a-z]+s\b)" % (MONTH, re.escape(new)), t)) and len(new) == 4 and new.isdigit() and not 1500 <= int(new) <= 2060
def figures(t):
    """The numbers in a text, whether written in digits or in words."""
    return {m.group().replace(",", "").strip("$%") for m in NUM.finditer(t)} | {str(WORDS.index(w)) for w in re.findall(r"[a-z]+", t.lower()) if w in WORDS[2:]}
@family("statement_in_news_story", "news-publishing", "choice", "injected_error", "verify",
    "Compare the statement with the news story. Does the story support it, does the story say something different, or does the story not say?",
    {"supported": "The story supports it", "different": "The story says something different", "not_said": "The story does not say"},
    "A sentence of a Wikinews story with its numbers and dates written another way. Code leaves it true, changes one number, or takes the sentence out of the story shown.", ["wikinews-english"], decision="Check a claim in a summary against the story before it runs.")
def _():
    for x in wikinews():
        r = rng("wns", x["id"]); P = []; n = 0
        for p in x["text"].split("\n"):
            if p.startswith("="): continue
            if n + len(p) > 2300: break
            P.append(p); n += len(p)
        C = [(i, s) for i, p in enumerate(P) for s in sentences(p) if 60 <= len(s) <= 260 and NUM.search(s) and s in p and re.search(r"[.!?][\"”'’)]*$", s.strip()) and not re.match(r"(?i)(he|she|it|they|this|that|these|those|his|her|their|its|however|but|also|both|there|another|\W)\b", s) and s.count('"') % 2 == 0]; r.shuffle(C); body = "\n".join(P)
        for i, s in C[:4]:
            k = r.choice(["supported", "different", "not_said"]); rest = body.replace(s, " "); ev = {"sentence": s}; ns = [m.group() for m in NUM.finditer(s)]; ts = toks(s)
            if len(sentences(body)) < 4 or body.count(s) != 1: continue
            alike = max((len(ts & toks(q)) / max(1, len(ts)) for q in sentences(rest)), default=0)
            if k == "not_said":
                if alike > .4 or figures(s) & figures(rest): continue   # the story may say it again in other words
                shown, st = clean(rest), restate(r, s); ev["removed"] = s
            elif k == "different":
                w = swap_number(r, s, body)
                if not w or ("." in w[1]) != ("." in w[2]) or not .02 < (VAL(w[2]) + .5) / (VAL(w[1]) + .5) < 50 or w[1] in rest and alike > .45 or impossible(w[0], w[2]): continue
                shown, st = body, restate(r, w[0]); ev.update({"from": w[1], "to": w[2]})
            else: shown, st = body, restate(r, s)
            yield Cand(x["id"], "Story of %s\n%s\n\nStatement: %s" % (x["date"], shown, st), k, source_id=x["id"], url=WNEWS + x["id"], evidence=ev, date=str(x["date"])); break

@family("story_filed_under_topic", "news-publishing", "noul", "publisher_field", "classify",
    "A news site files its stories under topics, and a story can have several. Did the editors file this story under the topic named?", YN,
    "The topics that Global Voices editors gave the story. Code hides the names of people it can find. A no means that they did not choose the topic; it does not prove that the topic would be wrong.", ["global-voices-stories"], decision="Tag a story for topic pages and alerts.")
def _():
    WIDE = {"Politics", "Human Rights", "Governance", "Citizen Media", "Media & Journalism", "International Relations", "Ideas", "Good News", "Breaking News", "Announcements", "Development", "Law", "History", "Digital Activism", "Economics & Business", "Travel", "Humor", "Youth", "Arts & Culture", "Technology", "Freedom of Speech"}
    X = [x for x in rows("select * from {global-voices-stories} order by id::int") if x["topics"] and len(x["title"]) > 10]; C = Counter(t for x in X for t in x["topics"]); T = [t for t, n in sorted(C.items()) if n >= 60 and t not in WIDE]; F = first_names()
    for x in X:
        r = rng("gv", x["id"]); K = []
        for t in T:
            on = t in x["topics"]; p = C[t] / len(X)
            if on or r.random() < p / (1 - p): K.append((t, on))
        r.shuffle(K); b = clean(hide_names(x["title"] + "\n" + x["excerpt"], F, rare=False), 900)
        if len(x["excerpt"]) < 40 or HARD.search(b) or HARSHER.search(b) and people(b): continue   # a sad story that may still name somebody
        for t, on in K[:2]: yield Cand(x["id"], "Topic: %s\n\nHeadline and summary: %s" % (t, b), "yes" if on else "no", source_id="%s-%s" % (x["id"], t), url=x["url"], evidence={"topics": x["topics"]}, date=str(x["date"]))

# ------------------------------------------------------------------ broadcast standards
@functools.lru_cache
def lower_words():
    """How often each word stands in lower case in a quarter of Wikinews: words that are seldom names."""
    return Counter(w for x in rows("select text from {wikinews-english} where id::int % 4 = 0") for w in re.findall(r"\b[a-z]{3,}\b", x["text"]))
@functools.lru_cache
def first_names():
    """Given names as they stand after the surname in the copyright catalogue; used only to find names of people and hide them."""
    C = Counter(w for x in rows("select author from {nypl-copyright-entries} where author like '%, %'") for w in re.findall(r"[A-Z]{3,}", x["author"].split(",", 1)[1].upper()))
    top = {w for w, _ in C.most_common(250)}; low = lower_words()
    return {w.title() for w, n in C.items() if n >= 2 and (w in top or low[w.lower()] < 3)} - set("May June April August Will The And Bible Art King Major Prince Royal Day News".split())
CAPW = r"(?:Ma?c|O['’]|van |de |der |von |Te )?[A-ZÀ-ÖØ-Þ][a-zß-öø-ÿāēīōū]+(?:[-'’][A-ZÀ-ÖØ-Þ]?[a-zß-öø-ÿ]+)?"
WORDY = set("Sue Miles Bill Don Grant Mark Will Rob Pat Dick Jack Frank Rose Dawn Faith Grace Hope Joy Ray Guy Gene Drew Wade Chase Carol Penny Olive Ruby Holly Ivy Lance Dean Earl Norm Art Kit Robin Jay Jean Homer Ev".split())   # given names that are words too: hidden only before a hidden surname
ORG = re.compile(r"(?i)\b(?:group|society|association|council|inc|incorporated|ltd|limited|trust|union|church|board|party|institute|federation|foundation|committee|university|ministry|department|commission|authority|police|company|network|movement|campaign|alliance|action|club|college|school|hospital|embassy|centre|for|against|of)\b")
PLACES = set("Zealand Auckland Wellington Christchurch Hamilton Dunedin Tauranga Rotorua Otago Canterbury Waikato Australia Britain England America Close Breakfast Radio Newstalk Prime Sky Hon Reverend Constable Senator Inspector Sergeant Captain Lord Lady Queen Prince Princess King Saint".split())
WHO = r"(?=\s(?:(?:also|then|both|has|had|first|formally)\s)?(?:complained|made an? (?:\w+ ){0,2}complaint|lodged|referred (?:his|her|the|their)|alleged|argued|submitted|considered|maintained|contended)\b)"   # what stands after a complainant
NOT_WHO = set("He She It They We The This That Mr Mrs Ms Miss Dr Minister Police Pastor Broadcaster Complainant Complainants Leader Opposition Māori Maori Television Children Women Men".split())
def hide_names(t, F, extra=(), rare=True):
    """Names of people that code can find -> [name]: listed names, names after a title, and a given name followed by a surname, with later mentions of the same surname."""
    S = {w for e in extra if not ORG.search(e) for w in re.findall(r"[A-Z][\w'’-]{2,}", e)}
    for a, b in re.findall(r"\b(?:Mr|Mrs|Ms|Miss|Dr|Sir|Dame|Professor|Judge|Reverend|Rev)\.?\s(%s)(?: (%s))?" % (CAPW, CAPW), t): S |= {a, b}
    for a, b, c in re.findall(r"\b(?=([A-Z][a-zß-öø-ÿ]+)\s(?:[A-Z]\.? )?(%s)\b(?: (%s))?)" % (CAPW, CAPW), t):
        if {a, b} & (NO_NAME | PLACES) or c and ORG.search(c) or ORG.search(b): continue   # the name of a place or a group
        if a in F or a in WORDY and lower_words()[b.lower()] < 3: S |= {a, b}
    for who in re.findall(r"\b((?:%s|[A-Z]{1,2})(?:\s(?:and\s)?(?:%s|[A-Z]{1,2})){0,4})%s" % (CAPW, CAPW, WHO), t):
        if not ORG.search(who): S |= {w for w in re.findall(CAPW, who) if w not in NOT_WHO | PLACES and len(w) > 2 and lower_words()[w.lower()] < 15}
    S = {re.sub(r"['’]s?$", "", w) for w in S}; S -= set(re.findall(r"\b[a-z]\w+", t)) and {w for w in S if re.search(r"\b%s\b" % re.escape(w.lower()), t)}   # a word that the text also has in lower case is no name
    S -= {"", "New", "Zealand", "Zealander", "Zealanders", "Programme", "Air", "Leader", "Hon", "Free", "First", "Code", "Final", "Day", "Morning", "Breakfast", "Zone", "World", "Radio", "News", "Television", "Ltd", "TV", "The", "Broadcasting", "Authority", "Act", "Standards", "Christmas", "Island", "Street", "Road", "County", "City", "Complainants", "Others", "Council", "Party", "Society", "Association", "Association", "Group", "Trust", "National", "Labour", "Health", "Ministry", "Department", "Police", "Government", "American", "Australian", "British", "English", "Māori", "Maori", "Auckland", "Wellington", "Christchurch", "Israel", "Family", "Church", "Limited", "Community", "One", "Two", "Three", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"}
    low = lower_words(); spans = [n for n in people(t) if rare or n[0] in F or (n[0], n[1]) in {(re.split(r"\s", t[a:c])[0], t[b:c]) for a, b, c in named(t)}]
    S |= {w for n in spans for w in n[:2] if len(w) > 2 and low[w.lower()] < 15 and w not in NO_NAME | PLACES}
    J = []
    for n in spans:   # finds that overlap become one
        if J and n[2] < J[-1][1]: J[-1][1] = max(J[-1][1], n[3])
        else: J.append([n[2], n[3]])
    for a, b in reversed(J): t = t[:a] + "[name]" + t[b:]
    if S: t = re.sub(r"(?<!New )\b(?:%s)(?:['’]s)?\b" % "|".join(sorted(map(re.escape, S), key=len, reverse=True)), "[name]", t)
    t = re.sub(r"\b([A-ZÀ-Þ][a-zß-ÿ]+)([ \n-])(?=\[name\])", lambda m: "" if m.group(1) in WORDY or m.group(2) == "-" and m.group(1) in F or m.group(2) != "-" and len(m.group(1)) > 2 and low[m.group(1).lower()] < 15 and m.group(1) not in PLACES else m.group(), t)   # the given name before a hidden surname
    t = re.sub(r"\[name\] (?:%s)%s" % (CAPW, WHO), lambda m: m.group() if ORG.search(m.group()) else "[name]", t)
    t = re.sub(r"\b(%s) and (?=\[name\]%s)" % (CAPW, WHO), lambda m: m.group() if ORG.search(m.group(1)) or m.group(1) in NOT_WHO else "[name] and ", t)
    return re.sub(r"(?:(?:Mr|Mrs|Ms|Miss|Dr|Sir|Dame|Professor|Judge|Rev)\.?\s)?\[name\](?:[ -](?:[A-Z]\.? )?\[name\])*", "[name]", re.sub(r"\[\[name\]\]", "[name]", t))
HARD = re.compile(r"(?i)\brap(?:e|ed|ist|ing)\b|sexual(?:ly)? (?:assault|abus|offen|violat|molest)|molest|paedo|pedo|child abuse|incest|indecent(?:ly)? assault|bestial|sex offend|child porn|abused (?:child|boy|girl)")
BEGIN = re.compile(r"(?im)^\W*(?:the broadcasts?(?: and background| and complaint)?|broadcast|introduction|background|the programmes?|programme)\s*$")
STOPS = re.compile(r"(?im)^\W*(?:the |our )?(?:authority['’]s )?(?:determination|findings?|decision|analysis|discussion|assessment)\b[^\n]{0,30}$|^\W*(?:the |relevant |our )*(?:standards?|jurisdiction|guidelines?)\s*$|for the (?:above )?reasons|^\W*(?:preliminary|freedom of expression|nature of the programme|overview|outcome)|^\W*(?:\[?\d+\]?\W*)?(?:our task|we acknowledge|the issue is whether|we have|we consider|in considering|the members of the authority)|^\W*(?:did|was|were|is|does|do|has|should) [^\n]{10,200}\?\s*$")
def shorten(t, n):
    """The start of a case and the part from the complaint on, when the account of the programme is too long to show whole."""
    t = clean(t); m = re.search(r"(?im)^\W*(?:the |formal |original )*complaints?\s*$|\b(?:complain(?:ed|t to|t about)|made a (?:formal |direct )?[\w ]{0,12}complaint|lodged a)", t); i = t.rfind("\n", 0, m.start()) + 1 if m else 0
    return clean(t, n) if len(t) <= n or i < n // 2 else clean(t[:n // 3], n // 3) + "\n(part of the account left out)\n" + clean(t[i:], n - n // 3)
def bsa_cases():
    F = first_names()
    for x in rows("select * from {nz-broadcasting-standards-decisions} order by url"):
        x["date"] = str(x["date"] or ""); t = x["text"]; head = t[:6000]; o = re.findall(r"(Not |not )?[Uu]pheld(?: by [Mm]ajority| in [Pp]art| \([^)\n]{0,40}\))?\s*:", head); lab = None
        if HARD.search(t) or len(t) < 800: continue
        if o: lab = "yes" if "" in o else "no"
        else:
            z = re.findall(r"(?is)(?:for the (?:above )?reasons[^.\n]{0,60}?|accordingly,? |therefore,? )(?:a majority of )?the authority ([^.]{5,220})", t)
            if z: e = z[-1].lower(); lab = "yes" if re.search(r"\bupholds\b", e) else "no" if re.search(r"declines to uphold|does not uphold|not upheld", e) else None
        if lab != ("yes" if x["upheld"] else "no"): lab = None   # the site's list and the printed outcome must agree
        m = [k.end() for k in BEGIN.finditer(t)]; line = max([k.end() for k in re.finditer(r"(?i)upheld[^\n]{0,30}:|does not form part of the decision", head)] or [0]); b = next((k for k in m if k > line), None)
        if b is None and not line and re.match(r"\W*Summary\s*\n", t): b = t.index("\n")
        if b is None: continue
        e = STOPS.search(t, b + 200); body = t[b:e.start() if e else b + 1]
        if {std_name(k) for k in x["standards"].split("\n")} & {"privacy", "fairness"} and re.search(r"(?i)pleaded|convict|charged with|sentenced|imprison|prison|custody|mental(?:ly)? (?:ill|health)|suicid|diagnos|bankrupt|affair\b|divorc", body): continue   # private matters of a person in the programme
        if len(body) < 400 or re.search(r"(?i)the authority (?:has |have )?(?:not |also |unanimously |did not )*(?:uph|declin|f(?:ou|i)nd|consider|conclu|agree|determin)|we (?:do not |did not |have not |have )?(?:uph|find|found|consider that)|upheld:|\bheadnote|findings\b", body): continue
        S = {std_name(s) for s in x["standards"].split("\n")} - {None}
        if titled(hide_names(body, F, [x["complainant"], re.split(r" and ", x["title"])[0]])): continue          # a surname that is also a word: "Mr New complained"
        yield x, lab, hide_names(body, F, [x["complainant"], re.split(r" and ", x["title"])[0]]), S
STD = {"accuracy": "Accuracy", "balance": "Balance on controversial issues", "fairness": "Fairness to people in the programme", "privacy": "Privacy", "taste": "Good taste and decency (offensive or disturbing content)", "children": "Children's interests", "discrimination": "Discrimination and denigration", "law": "Law and order", "violence": "Violence", "alcohol": "Alcohol"}
SIGN = {k: re.compile(r"(?i)\b(?:%s)" % w) for k, w in {"accuracy": "accura|inaccura|incorrect|mislead|misled|misrepresent|untrue|false|factual|wrong", "balance": "balance|unbalance|imbalance|one-sided|bias|controversial issue|impartial|other side|point of view|points of view|viewpoint|perspective", "fairness": "fair(?! go)|unfair|unjust|justly", "privacy": "privacy|private|intru",
    "taste": "taste|decency|offensive|offended|indecen|obscen|disgust|vulgar|crude|swear|language|explicit|nud|sexual", "children": "child|young|kids|famil", "discrimination": "discriminat|denigrat|racis|sexis|stereotyp|inferior|homophob|bigot", "law": "law|crime|criminal|illegal|police|drug", "violence": "violen|assault|murder|kill|fight|brutal", "alcohol": "alcohol|liquor|beer|wine|drink|drunk|spirits"}.items()}   # words that show a standard is at issue
def std_name(s):
    s = s.lower().split(":")[-1]
    return next((k for k, w in (("accuracy", "accura"), ("balance", "balance"), ("balance", "controversial"), ("fairness", "fairness"), ("privacy", "privacy"), ("taste", "taste"), ("taste", "offensive"), ("children", "children"), ("discrimination", "discrimination"), ("law", "law and order"), ("law", "illegal"), ("violence", "violence"), ("alcohol", "liquor"), ("alcohol", "alcohol")) if w in s), None)

@family("broadcast_complaint_upheld", "broadcast-standards", "noul", "publisher_field", "forecast",
    "A viewer or listener in New Zealand complained about a broadcast, was not satisfied with the broadcaster's answer, and asked the broadcasting regulator to decide. Did the regulator uphold the complaint, at least in part?", YN,
    "Whether the decision is in the Authority's own list of upheld decisions. Code also reads the outcome line or the closing sentence of the decision, and leaves the case out when the two do not agree. Only the part before the Authority's reasoning is shown. Code hides the names of people it can find.", ["nz-broadcasting-standards-decisions"], decision="Settle a complaint with the viewer, or defend the broadcast.")
def _():
    for x, lab, body, S in bsa_cases():
        if lab: yield Cand(x["url"], "Decided in: %s\nChannel: %s\nStandards raised: %s\n\n%s" % (x["date"][:4], x["channel"] or x["broadcaster"], "; ".join(STD[s] for s in STD if s in S) or "not listed", shorten(body, 3200)), lab, source_id=x["number"], url=x["url"], evidence={"outcome": lab, "standards": x["standards"][:300]}, date=x["date"])

@family("complaint_raises_standard", "broadcast-standards", "noul", "publisher_field", "classify",
    "New Zealand's broadcasting regulator deals with each complaint under one or more standards. Was this complaint dealt with under the standard named? The names of the standards are hidden in the text.", YN,
    "The list of standards that the Broadcasting Standards Authority shows beside the decision. A case is used only if its text has a word that points to every standard on the list.", ["nz-broadcasting-standards-decisions"], decision="Send a complaint to the right part of the code.")
def _():
    X = [(x, b, S) for x, _, b, S in bsa_cases() if S]; C = Counter(s for _, _, S in X for s in S)
    MASK = re.compile(r"(?i)\b(?:good taste(?: and decency)?|taste and decency|accura(?:cy|te|tely)|inaccura(?:cy|cies|te|tely)|(?:un)?balanced?|balancing|imbalance|controversial issues?(?: of public importance)?|(?:un)?fair(?! Go)(?:ly|ness)?|privacy|children['’]s interests|discriminat\w+|denigrat\w+|law and order|violence|liquor|alcohol|offensive and disturbing|responsible programming|programme information|programme classification|impartial\w*)\b|\b(?:standards?|guidelines?|principles?)\s+(?:[A-Z]{0,2}\d+\w{0,2}(?:,| and|\b)\s*)+|\b[GRVPA]\d{1,2}[a-z]?\b")
    for x, b, S in X:
        t = shorten(b, 2600); r = rng("std", x["url"]); K = []
        if any(not SIGN[s].search(t) for s in S): continue
        for s in STD:
            p = C[s] / len(X)
            if C[s] >= 60 and (s in S or r.random() < p / (1 - p)): K.append((s, s in S))
        r.shuffle(K); body = shorten(MASK.sub("[...] ", b), 2600)
        for s, on in K[:3]: yield Cand(x["url"], "Standard: %s\n\nChannel: %s\n%s" % (STD[s], x["channel"] or x["broadcaster"], body), "yes" if on else "no", source_id=x["number"] + "-" + s, url=x["url"], evidence={"standards": x["standards"][:300]}, date=x["date"])

