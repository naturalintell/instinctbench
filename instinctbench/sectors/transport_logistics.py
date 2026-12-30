"""Transport, customs and logistics: vehicle recalls and roadworthiness, trucking, rail, aviation, customs and dangerous goods."""
import csv, datetime as dt, io, json, math, mmap, os, re, struct, urllib.parse, zipfile, zlib
from collections import Counter, defaultdict
from ..core import *
from ..families.util import rows, YN
from ..private import named, titled
from ..sources import sector, source

sector("transport-logistics", "Transport, customs & logistics", ["48-49"], "Vehicle recalls and roadworthiness, truck and rail safety, flights and airworthiness, customs duty and dangerous goods.", {
    "vehicle-safety": "Vehicle recalls & roadworthiness",
    "road-freight": "Road freight & driver rules",
    "rail-safety": "Rail accidents",
    "aviation": "Aviation safety & flight operations",
    "customs-tariff": "Customs classification & duty",
    "dangerous-goods": "Dangerous goods",
})

# ------------------------------------------------------------------ sources
SODA = "https://data.transportation.gov/resource/%s.%s?"
def soda(get, id, name=None, fmt="csv", **k):
    """One query of a data.transportation.gov table, kept as a file or read as JSON."""
    u = SODA % (id, fmt) + urllib.parse.urlencode({"$" + a: b for a, b in k.items()}); return get.file(u, name) if fmt == "csv" else get.json(u)
QCSV = "read_csv('%s', all_varchar=true, header=true, quote='\"', escape='\"', nullstr='#NA', sample_size=100000)"
CSV = "read_csv('%s', all_varchar=true, ignore_errors=true, strict_mode=false, max_line_size=4000000)"

RCL = "rid camp make model yr mfgcamp comp mfg bgman endman typ aff odate infl mfgtxt rcdate datea rpno fmvss defect conseq remedy notes cid cname cdesc cpt dnd park".split()
@source("nhtsa-recall-campaigns", "transport-logistics", "US National Highway Traffic Safety Administration", "US government work, public domain", "https://data.transportation.gov/d/6axg-epim", "https://www.nhtsa.gov/nhtsa-datasets-and-apis")
def _(get):
    get.pause = .5; zipfile.ZipFile(get.file("https://static.nhtsa.gov/odi/ffdd/rcl/FLAT_RCL_POST_2010.zip")).extractall(get.dir)
    return """select camp, any_value(mfgcamp) mfgcamp, any_value(comp) comp, any_value(mfg) mfg, any_value(typ) typ, max(try_cast(aff as bigint)) aff, any_value(infl) infl, any_value(rcdate) rcdate, any_value(defect) defect, any_value(conseq) conseq, any_value(remedy) remedy, any_value(notes) notes,
        any_value(dnd) dnd, any_value(park) park, list(distinct {'make': make, 'model': model, 'yr': yr, 'bg': bgman, 'en': endman} order by {'make': make, 'model': model, 'yr': yr, 'bg': bgman, 'en': endman})[:400] units
        from read_csv('%s/FLAT_RCL_POST_2010.txt', delim='\t', header=false, quote='', all_varchar=true, ignore_errors=true, strict_mode=false, max_line_size=4000000, columns={%s}) group by camp order by camp""" % (get.dir, ",".join("'%s':'varchar'" % k for k in RCL))

@source("tc-vehicle-recalls", "transport-logistics", "Transport Canada", "Open Government Licence - Canada 2.0", "https://open.canada.ca/en/open-government-licence-canada", "https://open.canada.ca/data/en/dataset/1ec92326-47ef-4110-b7ca-959fab03f96d")
def _(get):
    p = get.file("https://opendatatc.tc.canada.ca/vrdb_full_monthly.csv")
    return """select RECALL_NUMBER_NUM recall, any_value(MANUFACTURER_RECALL_NO_TXT) mfgcamp, any_value(CATEGORY_ETXT) category, any_value(SYSTEM_TYPE_ETXT) system, any_value(NOTIFICATION_TYPE_ETXT) notification, max(try_cast(UNIT_AFFECTED_NBR as double)) aff, any_value(COMMENT_ETXT) comment, any_value(RECALL_DATE_DTE) date,
        list(distinct {'make': MAKE_NAME_NM, 'model': MODEL_NAME_NM, 'yr': YEAR} order by {'make': MAKE_NAME_NM, 'model': MODEL_NAME_NM, 'yr': YEAR})[:200] units from %s group by 1 order by 1""" % (CSV % p)

class Remote(io.RawIOBase):
    """A file on a server that answers range requests, so that one member of a large archive can be read alone."""
    def __init__(s, get, url): s.get, s.url, s.p = get, url, 0; s.n = int(get.open(url, headers={"Range": "bytes=0-0"}).headers["Content-Range"].split("/")[1])
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.p
    def seek(s, o, w=0): s.p = o if w == 0 else s.p + o if w == 1 else s.n + o; return s.p
    def readinto(s, b):
        if s.p >= s.n: return 0
        d = s.get.open(s.url, headers={"Range": "bytes=%d-%d" % (s.p, min(s.n, s.p + len(b)) - 1)}).read(); b[:len(d)] = d; s.p += len(d); return len(d)
def member(get, url, suffix):
    """Copy one member of a remote zip to disk as gzip, without unpacking it -> path."""
    r = Remote(get, url); z = zipfile.ZipFile(io.BufferedReader(r, 1 << 16)); i = next(i for i in z.infolist() if i.filename.endswith(suffix) and "MACOSX" not in i.filename); assert i.compress_type == 8
    r.seek(i.header_offset); h30 = get.open(url, headers={"Range": "bytes=%d-%d" % (i.header_offset, i.header_offset + 29)}).read(); a = i.header_offset + 30 + sum(struct.unpack("<HH", h30[26:30])); os.makedirs(get.dir, exist_ok=True); p = "%s/%s.gz" % (get.dir, suffix)
    with open(p, "wb") as f:
        f.write(b"\x1f\x8b\x08\0\0\0\0\0\0\xff"); q = a
        while q < a + i.compress_size: e = min(a + i.compress_size, q + (16 << 20)); f.write(get.open(url, headers={"Range": "bytes=%d-%d" % (q, e - 1)}).read()); q = e
        f.write(struct.pack("<II", i.CRC, i.file_size & 0xffffffff))
    return p
DVSA = "https://edh-dvsa-data-gov-uk-files-prod.s3.eu-west-1.amazonaws.com/"
@source("dvsa-mot-test-pairs", "transport-logistics", "UK Driver and Vehicle Standards Agency", "Open Government Licence v3.0", "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/", "https://www.data.gov.uk/dataset/c63fca52-ae4c-4b75-bab5-8b4735e1a4c9/anonymised-mot-tests-and-results", note="Cars tested in January 2024 and again in December 2024, with the items the tester recorded each time. Registration numbers are not in the source.")
def _(get):
    import duckdb
    res, itm = DVSA + "MOT+testing+data+results+(2024).zip", DVSA + "MOT+Testing+data+failure+item+(2024).zip"; c = duckdb.connect("%s/t.db" % (os.makedirs(get.dir, exist_ok=True) or get.dir)); c.execute("set memory_limit='3GB'; set threads=2; set enable_progress_bar=false")
    for k, m in (("a", "01"), ("b", "12")):
        p = member(get, res, "test_result_2024%s.csv" % m)
        c.execute("create table %s as select distinct test_id,vehicle_id,test_date,test_result,test_mileage,make,model,fuel_type,cylinder_capacity,first_use_date from read_csv('%s',all_varchar=true,ignore_errors=true) where test_type='NT' and test_class_id='4' and test_result in ('P','F','PRS')%s" % (k, p, "" if k == "a" else " and vehicle_id in (select vehicle_id from a)")); os.remove(p)
    c.execute("create table p as select a.*,b.test_id test2,b.test_date date2,b.test_result result2,b.test_mileage mileage2 from a join b using(vehicle_id) qualify count(*) over (partition by vehicle_id)=1 order by hash(vehicle_id) limit 60000")
    for k, m, col in (("ia", "01", "test_id"), ("ib", "12", "test2")):
        p = member(get, itm, "test_item_2024%s.csv" % m); c.execute("create table %s as select test_id,list(distinct {'rfr': rfr_id,'type': rfr_type_code,'loc': mot_test_rfr_location_type_id,'danger': dangerous_mark} order by {'rfr': rfr_id,'type': rfr_type_code,'loc': mot_test_rfr_location_type_id,'danger': dangerous_mark}) items from read_csv('%s',all_varchar=true,ignore_errors=true) where test_id in (select %s from p) group by 1" % (k, p, col)); os.remove(p)
    c.execute("copy (select p.*,ia.items items1,ib.items items2 from p left join ia using(test_id) left join ib on ib.test_id=p.test2 order by vehicle_id) to '%s/pairs.parquet' (format parquet)" % get.dir); c.close(); os.remove(get.dir + "/t.db")
    return "select * from '%s/pairs.parquet'" % get.dir

@source("dvsa-mot-defect-list", "transport-logistics", "UK Driver and Vehicle Standards Agency", "Open Government Licence v3.0", "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/", "https://www.data.gov.uk/dataset/c63fca52-ae4c-4b75-bab5-8b4735e1a4c9/anonymised-mot-tests-and-results")
def _(get):
    z = zipfile.ZipFile(get.file(DVSA + "lookup.zip")); T = lambda n: list(csv.DictReader(io.StringIO(next(z.read(i) for i in z.infolist() if i.filename.endswith(n) and "MACOSX" not in i.filename).decode("utf-8", "replace")), delimiter="|", quoting=csv.QUOTE_NONE))
    G = {(x["test_item_id"], x["test_class_id"]): x for x in T("item_group.csv")}; L = {x["id"]: ", ".join(x[k] for k in ("lateral", "longitudinal", "vertical") if x[k]) for x in T("mdr_rfr_location.csv")}
    for x in T("item_detail.csv"):
        path, i = [], x["test_item_id"]
        while (i, x["test_class_id"]) in G and i != "0" and len(path) < 8: g = G[(i, x["test_class_id"])]; path.insert(0, g["item_name"]); i = g["parent_id"]
        yield {"kind": "defect", "id": x["rfr_id"], "class": x["test_class_id"], "path": path, "category": x["rfr_deficiency_category"], "text": x["rfr_desc"], "manual": x["rfr_insp_manual_desc"], "advisory": x["rfr_advisory_text"], "minor": x["minor_item"]}
    for k, v in L.items(): yield {"kind": "location", "id": k, "class": None, "path": [], "category": None, "text": v, "manual": None, "advisory": None, "minor": None}

# Reports that name a person are left out at the source. A name is taken to be: a job title or Mr/Ms before an initial and a word; two initials before a word; a common first name before a word that is
# not a place; a common surname or a word seen 25 times or less in the whole file straight after a job title. Telephone numbers count too. The rule drops some harmless reports; it cannot promise to find every name.
TITLE = r"(?:engineer|engr|conductor|condr?|brakeman|switchman|trainman|foreman|operator|driver|dispatcher|yardmaster|trainmaster|manager|mgr|supervisor|supt|superintendent|inspector|employee|trainee|officer|utility|pilot|rco)s?"
FIRST = "john james robert michael mike william david richard joseph thomas charles christopher daniel matthew anthony mark donald steven steve paul andrew joshua kenneth kevin brian george timothy ronald edward jason jeffrey jeff ryan jacob gary nicholas eric jonathan stephen larry justin scott brandon benjamin samuel gregory patrick raymond dennis jerry tyler aaron jose adam nathan henry douglas zachary peter kyle walter ethan jeremy keith roger terry sean carl dylan jesse bryan billy bruce gabriel joe bobby johnny randy randall wayne ralph russell louis philip phillip juan carlos mary patricia jennifer linda elizabeth barbara susan jessica karen sarah lisa nancy sandra ashley kimberly donna michelle carol amanda melissa deborah ruth betty helen sharon cynthia kathleen amy angela brenda pamela nicole samantha katherine christine debra rachel janet maria heather diane julie joyce victoria kelly lauren martha judith cheryl megan andrea alice ann jean doris kathryn teresa sara janice julia judy theresa denise marilyn danielle fred tony greg doug chuck jim tom bob bill dave dan ken ron tim"
SURNAME = "smith johnson williams brown jones garcia miller davis wilson anderson taylor moore jackson martin lee thompson white harris clark lewis robinson walker young allen king wright green baker adams nelson hill campbell mitchell roberts carter phillips evans turner parker collins edwards stewart morris murphy cook rogers morgan cooper reed bailey bell"
NAMED = re.compile(r"(?i)\b%s\.?[ ,:]+(?:[a-z]\. ?){1,2}[a-z]{3,}|\b%s\.?[ ,:]+(?:%s)\b|\b(?!u\.? ?[sp]\.|[ap]\. ?m|[eds]\. ?c\.|o\. ?[stdhw]\.|e\. ?g|n\. ?d)[a-z]\. ?[a-z]\. ?[a-z]{4,}\b|\b(?:mr|mrs|ms)\.? [a-z]+|\b(?:%s) (?:[a-z]\.? )?(?!yard|street|st\b|ave|road|rd\b|sub|junction|jct|county|river|creek|bridge|lane|blvd|drive|line|lead|track|indus|city|and\b|the\b|was\b|to\b|at\b|on\b|in\b|deere)[a-z]{3,}|\b\d{3}[-. ]\d{3}[-. ]\d{4}\b" % (TITLE, TITLE, SURNAME.replace(" ", "|"), FIRST.replace(" ", "|")))
AFTER_TITLE = re.compile(r"(?i)\b%s\.?,? ([a-z]{4,})\b" % TITLE)
@source("fra-rail-accidents", "transport-logistics", "US Federal Railroad Administration", "US government work, public domain", "https://data.transportation.gov/d/85tf-25kj", "https://data.transportation.gov/d/85tf-25kj")
def _(get):
    get.pause = 1; p = soda(get, "85tf-25kj", "f54.csv", select="reportkey,reportingrailroadcode,accidentnumber,date,time,accidenttype,stateabbr,countyname,tracktype,trackclass,equipmenttype,trainspeed,maximumspeed,methodofoperation,weathercondition,visibility,equipmentdamagecost,trackdamagecost,totaldamagecost,primaryaccidentcausecode,primaryaccidentcause,totalpersonskilled,totalpersonsinjured,maintenancerailroadcode,maintenanceaccidentnumber,otherrailroadcode,otheraccidentnumber,narrative", where="year>='1996'", limit=200000, order=":id")
    seen = Counter()
    for x in csv.DictReader(open(p, encoding="utf-8", errors="replace")): seen.update(re.findall(r"[a-z]{4,}", (x["narrative"] or "").lower()))
    for x in csv.DictReader(open(p, encoding="utf-8", errors="replace")):
        t = x["narrative"] = re.sub(r"(None)+$", "", x["narrative"] or "").strip()
        if not NAMED.search(t) and all(seen[w.lower()] > 25 for w in AFTER_TITLE.findall(t)): yield {k: v or None for k, v in x.items()}

@source("fmcsa-truck-inspections", "transport-logistics", "US Federal Motor Carrier Safety Administration", "US government work", "https://www.copyright.gov/title17/92chap1.html#105", "https://data.transportation.gov/d/rbkj-cgst", note="All roadside inspections of about one carrier in fifty. Carrier numbers, plates and vehicle identification numbers are not kept.")
def _(get):
    get.pause = 1; W = "dot_number like '%37' or dot_number like '%81'"
    a = soda(get, "rbkj-cgst", "insp.csv", select="unique_id,dot_number,report_state,insp_date,insp_level_id,time_weight,driver_oos_total,vehicle_oos_total,hazmat_oos_total,oos_total,unit_type_desc,unit_type_desc2,vh_maint_insp,basic_viol,vh_maint_viol", where=W, limit=1000000, order="unique_id")
    b = soda(get, "8mt8-2mdr", "viol.csv", select="unique_id,viol_code,basic_desc,oos_indicator,oos_weight,severity_weight,time_weight,total_severity_wght,section_desc,group_desc,viol_unit", where=W, limit=3000000, order="unique_id")
    return """select i.* exclude(dot_number), md5('c'||dot_number) carrier, v.v viol from %s i left join (select unique_id, list({'code':viol_code,'basic':basic_desc,'oos':oos_indicator,'oosw':oos_weight,'sev':severity_weight,'tot':total_severity_wght,'text':section_desc,'group':group_desc,'unit':viol_unit} order by viol_code,section_desc) v from %s group by 1) v using(unique_id) order by carrier, unique_id""" % (CSV % a, CSV % b)

def mdb(path, want):
    """Rows of the named tables of a Microsoft Access (Jet 4) file: {table: iterator of dicts}. Reads the data pages; no index, no password."""
    f = open(path, "rb"); m = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ); P = 4096; u16 = lambda b, o: struct.unpack_from("<H", b, o)[0]; u32 = lambda b, o: struct.unpack_from("<I", b, o)[0]
    page = lambda n: m[n * P:n * P + P]
    def text(b):
        if b[:2] != b"\xff\xfe": return b.decode("utf-16-le", "replace")
        out, small, i = [], True, 2                       # compressed text: a zero byte switches between one and two bytes a character
        while i < len(b):
            if b[i] == 0: small = not small; i += 1
            elif small: out.append(chr(b[i])); i += 1
            else: out.append(b[i:i + 2].decode("utf-16-le", "replace")); i += 2
        return "".join(out)
    def slot(n, r): b = page(n); a = u16(b, 14 + 2 * r); return a, b[a & 0x1fff:P if r == 0 else u16(b, 12 + 2 * r) & 0x1fff]
    def memo(b):
        if len(b) < 12: return ""
        n, p = u32(b, 0) & 0x3fffffff, u32(b, 4)
        if b[3] & 0x80: return text(b[12:12 + n])
        if b[3] & 0x40: return text(slot(p >> 8, p & 255)[1][:n])
        out = b""
        while p and len(out) < n: s = slot(p >> 8, p & 255)[1]; p = u32(s, 0); out += s[4:]
        return text(out[:n])
    def columns(n):
        b = page(n); nx = u32(b, 4)
        while nx: q = page(nx); b += q[8:]; nx = u32(q, 4)
        nc, o, C = u16(b, 45), 63 + 12 * u32(b, 51), []
        for i in range(nc): c = b[o + 25 * i:o + 25 * i + 25]; C.append([c[0], u16(c, 5), u16(c, 7), c[15] & 1, u16(c, 21), u16(c, 23)])
        o += 25 * nc
        for c in C: l = u16(b, o); c.append(b[o + 2:o + 2 + l].decode("utf-16-le")); o += 2 + l
        return C
    NUMS = {2: "<B", 3: "<h", 4: "<i", 6: "<f", 7: "<d", 8: "<d"}
    def row(b, C):
        n = u16(b, 0); w = (n + 7) // 8; nul = b[-w:]; t = len(b) - w - 2; nv = u16(b, t); off = [u16(b, t - 2 * (i + 1)) for i in range(nv + 1)]; x = {}
        for ty, num, vi, fixed, fo, ln, name in C:
            on, v = num < n and bool(nul[num >> 3] >> (num & 7) & 1), None
            if ty == 1: v = on
            elif on and fixed and ty in NUMS: v = struct.unpack(NUMS[ty], b[2 + fo:2 + fo + ln])[0]; v = str((dt.datetime(1899, 12, 30) + dt.timedelta(days=v)).date()) if ty == 8 else v
            elif on and not fixed and vi < nv: d = b[off[vi]:off[vi + 1]]; v = text(d) if ty == 10 else memo(d) if ty == 12 else None
            x[name] = v
        return x
    def table(tp):
        C = columns(tp)
        for n in by.get(tp, []):
            for r in range(u16(page(n), 12)):
                a, d = slot(n, r)
                if a & 0x8000: continue
                if a & 0x4000: p = u32(d, 0); d = slot(p >> 8, p & 255)[1]
                yield row(d, C)
    by = {}
    for n in range(len(m) // P):
        if m[n * P] == 1 and m[n * P + 4:n * P + 8] != b"LVAL": by.setdefault(u32(m, n * P + 4), []).append(n)
    ids = {x["Name"]: x["Id"] & 0xffffff for x in table(2) if x["Type"] == 1 and x["Name"] in want}
    return {t: table(ids[t]) for t in want}

@source("ntsb-aviation-accidents", "transport-logistics", "US National Transportation Safety Board", "US government work", "https://www.copyright.gov/title17/92chap1.html#105", "https://data.ntsb.gov/avdata", note="Owner and operator names, addresses, registration marks and serial numbers are not kept.")
def _(get):
    z = get.file("https://data.ntsb.gov/avdata/FileDirectory/DownloadFile?fileID=avall.zip", "avall.zip"); zipfile.ZipFile(z).extractall(get.dir); os.remove(z)
    T = mdb(get.dir + "/avall.mdb", ["events", "aircraft", "narratives", "Findings", "Events_Sequence"]); E = {x["ev_id"]: x for x in T["events"]}; A = {(x["ev_id"], x["Aircraft_Key"]): x for x in T["aircraft"]}; F, S = defaultdict(list), defaultdict(list)
    for x in T["Findings"]: F[(x["ev_id"], x["Aircraft_Key"])].append({"n": x["finding_no"], "code": x["finding_code"], "text": x["finding_description"], "cf": x["Cause_Factor"]})
    for x in T["Events_Sequence"]: S[(x["ev_id"], x["Aircraft_Key"])].append({"n": x["Occurrence_No"], "code": x["Occurrence_Code"], "text": x["Occurrence_Description"], "defining": x["Defining_ev"]})
    for x in sorted(T["narratives"], key=lambda x: (x["ev_id"], x["Aircraft_Key"])):
        k = (x["ev_id"], x["Aircraft_Key"]); e, a = E.get(k[0], {}), A.get(k, {})
        yield {"ev_id": k[0], "key": k[1], "ntsb_no": e.get("ntsb_no"), "type": e.get("ev_type"), "date": e.get("ev_date"), "state": e.get("ev_state"), "country": e.get("ev_country"), "changed": e.get("lchg_date"), "injury": e.get("ev_highest_injury"), "wx": e.get("wx_cond_basic"), "light": e.get("light_cond"),
               "damage": a.get("damage"), "category": a.get("acft_category"), "far_part": a.get("far_part"), "make": a.get("acft_make"), "model": a.get("acft_model"), "homebuilt": a.get("homebuilt"), "facts": x["narr_accp"], "final": x["narr_accf"], "cause": x["narr_cause"], "findings": sorted(F[k], key=lambda y: y["n"]), "events": sorted(S[k], key=lambda y: y["n"])}

BTS = "https://transtats.bts.gov/PREZIP/On_Time_Reporting_Carrier_On_Time_Performance_1987_present_%s.zip"
@source("bts-on-time-flights", "transport-logistics", "US Bureau of Transportation Statistics", "US government work", "https://www.copyright.gov/title17/92chap1.html#105", "https://www.transtats.bts.gov/Fields.asp?gnoyr_VQ=FGJ")
def _(get):
    q = []
    for m in ("2025_12", "2026_6", "2026_10"):
        z = get.file(BTS % m); n = next(i for i in zipfile.ZipFile(z).namelist() if i.endswith(".csv")); os.makedirs(get.dir + "/" + m, exist_ok=True); zipfile.ZipFile(z).extract(n, get.dir + "/" + m); os.remove(z)
        q.append("""select * from (select FlightDate date, DayOfWeek dow, Reporting_Airline airline, Flight_Number_Reporting_Airline flight, md5(Tail_Number) tail, Origin origin, OriginCityName origin_city, Dest dest, DestCityName dest_city, CRSDepTime crs_dep, DepTime dep, DepDelay dep_delay, TaxiOut taxi_out, WheelsOff wheels_off, WheelsOn wheels_on, TaxiIn taxi_in, CRSArrTime crs_arr, ArrTime arr, ArrDelay arr_delay, ArrDel15 late, Cancelled cancelled, Diverted diverted,
            CRSElapsedTime crs_elapsed, ActualElapsedTime elapsed, AirTime air, Distance distance, CarrierDelay d_carrier, WeatherDelay d_weather, NASDelay d_nas, SecurityDelay d_security, LateAircraftDelay d_late, lag({'origin': Origin, 'dest': Dest, 'crs_dep': CRSDepTime, 'crs_arr': CRSArrTime, 'arr': ArrTime, 'arr_delay': ArrDelay}) over (partition by Tail_Number, FlightDate order by CRSDepTime) inbound from %s where Tail_Number is not null) where hash(date||airline||flight||origin) %% 9 = 0""" % (CSV % ("%s/%s/%s" % (get.dir, m, n))))
    return " union all ".join(q) + " order by date, airline, flight, origin"

IEM = "https://mesonet.agron.iastate.edu/cgi-bin/request/"
STN = "ATL BOS BUF CLE CLT CVG DCA DEN DFW DTW EWR GRR HOU IAD JFK LAX MCI MDW MEM MIA MKE MSN MSP MSY OAK OMA ORD PDX PHL PIT PWM RDU RIC ROC SAN SEA SFO SLC STL SYR TUS ACV ASE BGR BIS DLH FAR FSD GEG HLN JNU MRY".split()
PER = [("2025-11-15", "2026-03-01"), ("2026-07-01", "2026-12-15")]
@source("iem-airport-forecasts", "transport-logistics", "Iowa State University, Iowa Environmental Mesonet (US National Weather Service forecasts)", "Public domain", "https://mesonet.agron.iastate.edu/disclaimer.php", "https://mesonet.agron.iastate.edu/request/taf.php")
def _(get):
    get.pause = 3
    for s in STN:
        for a, b in PER:
            t = get.text(IEM + "taf.py?station=%s&sts=%sT00:00Z&ets=%sT00:00Z&fmt=csv" % (s if len(s) == 4 else ("P" if s == "JNU" else "K") + s, a, b)); by = {}
            for x in csv.DictReader(io.StringIO(t)): by.setdefault(x["product_id"] + x["valid"], []).append(x)
            for k, v in by.items():
                if h("taf", s, k) % 5: continue             # one forecast in five
                yield {"station": v[0]["station"], "issued": v[0]["valid"], "product": v[0]["product_id"], "amended": v[0]["is_amendment"], "parts": [{c: x[c] for c in ("fx_valid", "fx_valid_end", "raw", "is_tempo", "ftype", "visibility", "skyc", "skyl", "presentwx")} for x in v]}
@source("iem-airport-observations", "transport-logistics", "Iowa State University, Iowa Environmental Mesonet (US National Weather Service observations)", "Public domain", "https://mesonet.agron.iastate.edu/disclaimer.php", "https://mesonet.agron.iastate.edu/request/download.phtml")
def _(get):
    get.pause = 5
    for s in STN:
        for a, b in PER:
            t = get.text(IEM + "asos.py?station=%s&data=metar&data=vsby&data=skyc1&data=skyc2&data=skyc3&data=skyc4&data=skyl1&data=skyl2&data=skyl3&data=skyl4&sts=%sT00:00Z&ets=%sT00:00Z&tz=UTC&format=onlycomma&missing=empty&report_type=3" % (s if s != "JNU" else "PAJN", a, b))
            for x in csv.DictReader(io.StringIO(t)): yield x

ATAR = "https://www.tax.service.gov.uk/search-for-advance-tariff-rulings/"
def fields(b):
    """{term: text} of the description list on a GOV.UK page; keywords stay separate lines."""
    return {clean(re.sub(r"<[^>]+>", " ", k)): clean(re.sub(r"<[^>]+>", " ", v)) for k, v in re.findall(r"(?s)<dt[^>]*>(.*?)</dt>\s*<dd[^>]*>(.*?)</dd>", b)}
@source("hmrc-advance-tariff-rulings", "transport-logistics", "HM Revenue & Customs", "Open Government Licence v3.0", "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/", "https://www.tax.service.gov.uk/search-for-advance-tariff-rulings")
def _(get):
    get.pause = .25; ids, p = [], 1
    while p < 400:
        b = get.text(ATAR + "search?enableTrackingConsent=true&page=%d" % p); new = [i for i in dict.fromkeys(re.findall(r"/ruling/(\d{9})", b)) if i not in ids]
        if not new: break
        ids += new; p += 1
    for i in ids:
        x = fields(get.text(ATAR + "ruling/" + i))
        yield {"ruling": i, "start": x.get("Start date"), "expiry": x.get("Expiry date"), "code": re.sub(r"\D", "", x.get("Commodity code", "").split("(")[0]), "description": x.get("Description"), "keywords": x.get("Keywords"), "justification": x.get("Justification")}

DBT = "https://data.api.trade.gov.uk/v1/datasets/uk-tariff-2021-01-01/versions/latest/tables/%s/data?format=csv"
@source("dbt-uk-tariff-measures", "transport-logistics", "UK Department for Business and Trade", "Open Government Licence v3.0", "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/", "https://data.api.trade.gov.uk/")
def _(get):
    p = get.file(DBT % "measures-on-declarable-commodities", "m.csv")
    return """select commodity__code code, commodity__description description, measure__sid sid, measure__type__id type, measure__type__description type_name, measure__additional_code__code additional, measure__duty_expression duty, measure__effective_start_date start, measure__effective_end_date "end", measure__geographical_area__id area, measure__geographical_area__description area_name, measure__excluded_geographical_areas__descriptions excluded, measure__quota__order_number quota, measure__conditions conditions
        from %s where measure__type__id in ('103','105','142','145','143','146','112','115','117','551','552','553','554') order by code, sid""" % (QCSV % p)
@source("dbt-uk-tariff-codes", "transport-logistics", "UK Department for Business and Trade", "Open Government Licence v3.0", "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/", "https://data.api.trade.gov.uk/")
def _(get): return "select * from " + QCSV % get.file(DBT % "commodities-report", "c.csv")

@source("ecfr-title-49", "transport-logistics", "US Pipeline and Hazardous Materials Safety Administration; Office of the Federal Register, GPO", "US government work", "https://www.govinfo.gov/about/policies", "https://www.ecfr.gov/current/title-49/section-172.101")
def _(get):
    p = get.file("https://www.govinfo.gov/bulkdata/ECFR/title-49/ECFR-title49.xml"); t = open(p, encoding="utf-8", errors="replace").read()
    for s in ("172.101", "177.848", "387.9", "395.3", "173.27", "172.202"):
        m = re.search(r'(?s)<DIV8 N="§?\s*%s"[^>]*TYPE="SECTION".*?</DIV8>' % re.escape(s), t)
        if not m: continue
        for i, tr in enumerate(re.findall(r"(?s)<TR[^>]*>(.*?)</TR>", m.group()) or [""]): yield {"section": s, "row": i, "cells": [clean(re.sub(r"<[^>]+>", "", c)) for c in re.findall(r"(?s)<T[DH][^>]*?(?:/>|>(.*?)</T[DH]>)", tr)], "text": None}
        yield {"section": s, "row": -1, "cells": [], "text": clean(re.sub(r"<[^>]+>", " ", re.sub(r"(?s)<TABLE.*?</TABLE>", " ", m.group())))[:60000]}

# ------------------------------------------------------------------ vehicle recalls and roadworthiness
NHTSA = "https://www.nhtsa.gov/recalls?nhtsaId=%s"
TC = "https://open.canada.ca/data/en/dataset/1ec92326-47ef-4110-b7ca-959fab03f96d"
day = lambda s: dt.date(int(s[:4]), int(s[4:6]), int(s[6:8]))
nice = lambda d: "%d %s %d" % (d.day, MON[d.month - 1], d.year)
def plain(s, n=None):
    """Recall text without telephone numbers, campaign numbers and web links; capitals are kept as published."""
    s = re.sub(r"(?i)<a [^>]*>.*?</a>|https?://\S+", "", s or ""); s = re.sub(r"\(?\b1?[-. ]?\(?\d{3}\)?[-. ]\d{3}[-. ]\d{4}\b\)?", "[number]", s); return clean(s, n)
def span(ys):
    ys = sorted({int(float(y)) for y in ys if y and re.match(r"(19|20)\d\d", str(y))}); return "" if not ys else str(ys[0]) if len(ys) == 1 else "%d to %d" % (ys[0], ys[-1])
def models(units, k=6):
    by = defaultdict(list)
    for u in units: by[("%s %s" % (u["make"] or "", u["model"] or "")).strip()].append(u["yr"])
    L = ["%s (%s)" % (m, span(y)) if span(y) else m for m, y in sorted(by.items())]; return "; ".join(L[:k]) + ("; and %d more models" % (len(L) - k) if len(L) > k else "")

@family("recall_same_defect_two_countries", "vehicle-safety", "noul", "publisher_field", "match",
        "Do these two notices, one filed in the United States and one in Canada, report the same recall by the manufacturer?", {"yes": "Same manufacturer campaign, filed in both countries.", "no": "Two different campaigns of the same make."},
        "The manufacturer's own campaign number, which both the US and the Canadian regulator record. It is withheld, as is the US campaign number. In the other pairs the Canadian notice belongs to a different campaign of the same make, close in date or on the same system.",
        ["nhtsa-recall-campaigns", "tc-vehicle-recalls"], balance=1.0, decision="Match a foreign recall notice to a campaign already on file", natural={"yes": .5, "no": .5})
def _():
    U, T = defaultdict(list), defaultdict(list); key = lambda x: re.sub(r"\W", "", (x["mfgcamp"] or "").upper())
    for x in rows("select * from {nhtsa-recall-campaigns} where typ='V' and length(defect)>60 order by camp"): U[key(x)].append(x)
    for x in rows("select * from {tc-vehicle-recalls} where length(comment)>60 and date>='2010' order by recall"): T[key(x)].append(x)
    P = []; low = lambda x: {(u["make"] or "").upper() for u in x["units"]}
    for k in sorted(U):
        if len(re.sub(r"\D", "", k)) < 2 or len(k) < 3: continue
        ps = [(u, t) for u in U[k] for t in T.get(k, []) if low(u) & low(t) and abs((day(u["rcdate"]) - dt.date.fromisoformat(t["date"][:10])).days) <= 120]
        if len(ps) == 1: P.append(ps[0])
    by = defaultdict(list); home = {}                       # one group per make and two-year block, so that a wrong partner can be close and still sit in the same split
    for u, t in P: home[u["camp"]] = g = "%s:%d" % (min(low(u) & low(t)), int(u["rcdate"][:4]) // 2 * 2); by[g].append((u, t))
    for u, t in P:
        r = rng("same", u["camp"]); no = r.random() < .5; v = t; g = home[u["camp"]]
        if no:
            O = [q for a, q in by[g] if a["camp"] != u["camp"] and key(a) != key(u)]; dn = lambda x: {(z["model"] or "").upper() for z in x["units"]}
            O = sorted(O, key=lambda q: (q["system"] != t["system"], not dn(q) & dn(u), abs((dt.date.fromisoformat(q["date"][:10]) - day(u["rcdate"])).days)))[:2]
            if not O: continue
            v = r.choice(O); a = next(a for a, q in by[g] if q is v); wa, wu = ({w for w in re.findall(r"[a-z]{4,}", z["defect"].lower().split("vehicles")[-1] if "vehicles" in z["defect"].lower() else z["defect"].lower())} for z in (a, u))
            if len(wa & wu) > .4 * min(len(wa), len(wu)) or v["system"] == t["system"] and len(wa & wu) > .25 * min(len(wa), len(wu)): continue      # two campaigns on nearly the same fault cannot be told apart
        c = re.sub(r"(?i)\b%s\b" % re.escape((v["mfgcamp"] or "~~").strip()), "[number]", plain(v["comment"], 900)); d = re.sub(r"(?i)\b%s\b" % re.escape((u["mfgcamp"] or "~~").strip()), "[number]", plain(u["defect"], 800))
        yield Cand("make:" + g, "US NOTICE\nManufacturer: %s\nVehicles: %s\nDefect: %s\n\nCANADIAN NOTICE\nVehicles: %s\n%s" % (u["mfg"], models(u["units"], 5), d, models(v["units"], 5), c), "no" if no else "yes", None, u["camp"], NHTSA % u["camp"], {"us_campaign": u["camp"], "manufacturer_number_us": u["mfgcamp"], "canadian_recall": v["recall"], "manufacturer_number_canada": v["mfgcamp"]}, doc="us:" + u["camp"], date=max(str(day(u["rcdate"])), v["date"][:10]))

@family("recall_covers_vehicle", "vehicle-safety", "noul", "arithmetic", "verify",
        "Is this vehicle covered by the recall? It is covered if its make, model and model year are listed on one line and its build date falls within the dates of that line, first and last day included.", {"yes": "The vehicle is covered.", "no": "The vehicle is not covered."},
        "The rule in the question, applied to the makes, models, model years and build dates the manufacturer filed with the US regulator. The vehicle is drawn by code: half are inside the recall, the others miss it by build date, model year or model.",
        ["nhtsa-recall-campaigns"], numeric=True, balance=1.0, decision="Decide whether to stop the sale of a vehicle on the lot", natural={"yes": .5, "no": .5})
def _():
    R = []; MM = defaultdict(set)
    for x in rows("select camp,mfg,rcdate,comp,units from {nhtsa-recall-campaigns} where typ='V' order by camp"):
        L = defaultdict(set); ok = 0 < len(x["units"]) < 300
        for u in x["units"]:
            if not (u["bg"] and u["en"] and u["bg"] <= u["en"] and re.fullmatch(r"(19|20)\d\d", u["yr"] or "") and u["model"] and u["make"] and re.fullmatch(r"\d{8}", u["bg"]) and re.fullmatch(r"\d{8}", u["en"])): ok = False; break
            L[(u["make"], u["model"], u["bg"], u["en"])].add(int(u["yr"])); MM[u["make"]].add(u["model"])
        if ok and 1 <= len(L) <= 10: R.append((x, L))
    M2 = {k: sorted(v) for k, v in MM.items()}
    for x, L in R:
        ks = sorted(L); mods = {(a, b) for a, b, _, _ in ks}
        for j in range(2):
            r = rng("cover", x["camp"], j); a, b, f, t = r.choice(ks); f, t = day(f), day(t); y = r.choice(sorted(L[(a, b, ks[0][2], ks[0][3])] if (a, b, ks[0][2], ks[0][3]) in L and False else L[(a, b, f.strftime("%Y%m%d"), t.strftime("%Y%m%d"))])); why = "inside"
            lo, hi = max(f, dt.date(y - 1, 1, 1)), min(t, dt.date(y, 12, 31))
            if lo > hi: continue
            d = r.choice([lo, hi, lo + dt.timedelta(r.randint(0, (hi - lo).days)), lo + dt.timedelta(r.randint(0, (hi - lo).days))])
            if r.random() < .5:
                why = r.choice(["date", "date", "year", "model"])
                if why == "date": d = r.choice([f - dt.timedelta(r.randint(1, 60)), t + dt.timedelta(r.randint(1, 60))])
                elif why == "year": y = r.choice([min(L[k]) - 1 for k in ks if k[:2] == (a, b)] + [max(L[k]) + 1 for k in ks if k[:2] == (a, b)]); d = min(max(d, dt.date(y - 1, 1, 1)), dt.date(y, 12, 31))
                else:
                    flat = lambda s: re.sub(r"[^a-z0-9]", "", s.lower()); O = [m for m in M2[a] if (a, m) not in mods and flat(m) and not any(flat(m) in flat(q) or flat(q) in flat(m) for _, q in mods)]      # "GEM EL" is the "GEM eL"
                    if not O: continue
                    b = r.choice(O)
            inside = any(k[0] == a and k[1] == b and y in v and day(k[2]) <= d <= day(k[3]) for k, v in L.items())
            if inside != (why == "inside"): continue
            tab = "\n".join("%s %s, model year%s %s, built %s to %s" % (k[0], k[1], "s" if len(L[k]) > 1 else "", ", ".join(map(str, sorted(L[k]))), nice(day(k[2])), nice(day(k[3]))) for k in ks)
            yield Cand("us:" + x["camp"], "Recall by %s, filed %s\nVehicles in the recall:\n%s\n\nVehicle on the lot: %s %s, model year %d, built %s" % (x["mfg"], nice(day(x["rcdate"])), tab, a, b, y, nice(d)), "yes" if inside else "no", None, "%s:%d" % (x["camp"], j), NHTSA % x["camp"], {"campaign": x["camp"], "case": why, "build_date": str(d)}, date=str(day(x["rcdate"])))

MOT = "https://www.data.gov.uk/dataset/c63fca52-ae4c-4b75-bab5-8b4735e1a4c9/anonymised-mot-tests-and-results"
def mot_texts():
    D, P = {}, {}
    for x in rows("select * from {dvsa-mot-defect-list}"):
        if x["kind"] == "location": P[x["id"]] = x["text"].lower()
        elif x["class"] == "4": D[x["id"]] = x
    return D, P
def mot_line(i, D, P):
    """One recorded item in the words of the inspection manual's list -> (text, level) or None. An advisory is shown in the words of its advisory note."""
    x = D.get(i["rfr"])
    if not x or x["category"] not in ("Major", "Dangerous", "Minor"): return
    t = clean(x["advisory"] if i["type"] == "A" else x["text"])
    if not t: return
    lv = {"A": "0", "M": "1"}.get(i["type"]) or {"Minor": "1", "Major": "2", "Dangerous": "3"}[x["category"]]
    if i["type"] == "M" and x["category"] != "Minor" or i["type"] in "FP" and x["category"] == "Minor" or i["danger"] and lv != "3": return     # the tester's mark and the list disagree
    loc = P.get(i["loc"], ""); return "%s%s: %s" % (x["path"][-1] if len(x["path"]) < 2 or x["path"][-1] == x["path"][-2] else "%s, %s" % (x["path"][-2], x["path"][-1][0].lower() + x["path"][-1][1:]), " (%s)" % loc if loc else "", t), lv
def car(x): return "%s %s, %s, %s cc, first used %s" % (x["make"].title(), x["model"], {"PE": "petrol", "DI": "diesel", "HY": "hybrid", "EL": "electric"}.get(x["fuel_type"], "other fuel"), x["cylinder_capacity"] or "?", x["first_use_date"][:7])

@family("mot_worst_defect", "vehicle-safety", "score", "publisher_field", "classify",
        "A British vehicle inspector recorded these items. How serious is the worst of them under the MOT inspection manual?", {"0": "Advisory: worth watching, not a defect", "1": "Minor: a defect that does not fail the test", "2": "Major: fails the test", "3": "Dangerous: fails the test and the car must not be driven"},
        "The category the UK Driver and Vehicle Standards Agency gives each reason for rejection in its inspection list. Categories and the test result are withheld. Tests in which the inspector's own mark disagrees with the list are left out.",
        ["dvsa-mot-test-pairs", "dvsa-mot-defect-list"], balance=2.0, decision="Decide whether a vehicle may leave the workshop")
def _():
    D, P = mot_texts(); seen = Counter()
    for x in rows("select * from {dvsa-mot-test-pairs} order by vehicle_id"):
        for k, d, t in (("items1", x["test_date"], x["test_id"]), ("items2", x["date2"], x["test2"])):
            if not x[k] or len(x[k]) > 12: continue
            L = [mot_line(i, D, P) for i in x[k]]
            if None in L: continue
            w = max(l for _, l in L); worst = min(i["rfr"] for i, (_, l) in zip(x[k], L) if l == w); seen[worst] += 1
            if seen[worst] > 60: continue                   # one group per worst defect, 60 tests at most, so that the test set asks about defects not met in training
            r = rng("mot", t); r.shuffle(L)
            yield Cand("defect:" + worst, "\n".join("- " + a for a, _ in L), w, None, t, MOT, {"test": t, "levels": [l for _, l in L]}, doc="mot:" + x["vehicle_id"], date=d)

@family("mot_fails_next_year", "vehicle-safety", "noul", "later_record", "forecast",
        "Did this car fail its MOT inspection at the next annual test, about eleven months later?", {"yes": "It failed, or had to be repaired on the spot to pass.", "no": "It passed as presented."},
        "The result of the test of the same vehicle in December 2024, in the UK Driver and Vehicle Standards Agency's records. The content shows the test of January 2024.",
        ["dvsa-mot-test-pairs", "dvsa-mot-defect-list"], balance=3.0, decision="Decide which vehicles of a fleet to repair ahead of the inspection")
def _():
    D, P = mot_texts()
    for x in rows("select * from {dvsa-mot-test-pairs} order by vehicle_id"):
        L = [mot_line(i, D, P) for i in x["items1"] or []]
        if len(L) > 14 or not x["test_mileage"] or None in L or x["first_use_date"] < "1980": continue
        N = {"0": "Advisory", "1": "Minor", "2": "Major", "3": "Dangerous"}
        yield Cand("mot:" + x["vehicle_id"], "%s\nMileage: %s\nTest on %s: %s\n%s" % (car(x), num(x["test_mileage"]), nice(dt.date.fromisoformat(x["test_date"])), {"P": "passed", "F": "failed", "PRS": "passed after a repair during the test"}[x["test_result"]], "\n".join("- %s: %s" % (N[l], a) for a, l in L) or "Nothing recorded."),
                   "no" if x["result2"] == "P" else "yes", None, x["test2"], MOT, {"next_test": x["test2"], "next_date": x["date2"], "next_result": x["result2"]}, date=x["date2"])

# ------------------------------------------------------------------ road freight
SMS = "https://data.transportation.gov/d/rbkj-cgst"
sdate = lambda s: dt.datetime.strptime(s.title(), "%d-%b-%y").date()
LEVEL = {"1": "full inspection of driver and vehicle", "2": "walk-around inspection of driver and vehicle", "3": "driver and papers only", "5": "vehicle only"}
@family("truck_out_of_service", "road-freight", "noul", "publisher_field", "classify",
        "Did the roadside inspector order the driver or a vehicle out of service, so that it could not drive on until the problem was fixed?", {"yes": "An out-of-service order was given.", "no": "The truck could continue."},
        "The out-of-service count on the US Federal Motor Carrier Safety Administration's inspection record. Violations whose wording mentions an out-of-service order are left out with the whole inspection.",
        ["fmcsa-truck-inspections"], balance=1.5, decision="Decide whether a truck can leave the yard with these defects")
def _():
    for x in rows("select * from {fmcsa-truck-inspections} where len(viol)>0 order by unique_id"):
        T = [v["text"] for v in x["viol"]]
        if x["insp_level_id"] not in LEVEL or any(not t or re.search(r"(?i)out.of.service|\boos\b|\bplacard", t) for t in T) or len(T) > 15: continue
        U = {"D": "Driver", "C": "Co-driver"}; r = rng("oos", x["unique_id"]); L = ["- %s: %s" % (U.get(v["unit"], "Vehicle"), clean(re.sub(r"(?i)[ -]*explain[:.]*\s*$", "", v["text"]), 220)) for v in x["viol"]]; r.shuffle(L)
        yield Cand("carrier:" + x["carrier"], "Inspection: %s\nVehicles: %s\nViolations found:\n%s" % (LEVEL[x["insp_level_id"]], ", ".join(z.lower() for z in (x["unit_type_desc"], x["unit_type_desc2"]) if z), "\n".join(L)), "yes" if int(x["oos_total"]) else "no", None, x["unique_id"], SMS, {"driver_orders": x["driver_oos_total"], "vehicle_orders": x["vehicle_oos_total"], "violations_with_order": sum(v["oos"] == "true" for v in x["viol"])}, date=str(sdate(x["insp_date"])))

def near(r, right, wrong, fmt):
    """Options from computed values: the right one and up to four wrong ones that read differently -> (options, label) or None."""
    W = []
    for w in wrong:
        if w is not None and w >= 0 and fmt(w) != fmt(right) and fmt(w) not in W: W.append(fmt(w))
    return lettered(r, fmt(right), W[:4]) if len(W) >= 3 else None
@family("carrier_maintenance_measure", "road-freight", "choice", "arithmetic", "compute",
        "What is this carrier's vehicle maintenance measure? For each inspection add the severity weights of its violations, plus 2 for each violation with an out-of-service order; cap the sum at 30; multiply by the inspection's time weight. Add these up and divide by the sum of the time weights of all inspections listed, clean ones included. Round to two decimals.", {},
        "Computed from the violations, severity weights and time weights in the US Federal Motor Carrier Safety Administration's safety measurement data. Wrong options leave out one step of the rule.",
        ["fmcsa-truck-inspections"], numeric=True, decision="Check a carrier's safety score before giving it freight")
def _():
    by = defaultdict(list)
    for x in rows("select * from {fmcsa-truck-inspections} where vh_maint_insp='true' order by carrier,unique_id"): by[x["carrier"]].append(x)
    for c in sorted(by):
        X = sorted(by[c], key=lambda x: (sdate(x["insp_date"]), x["unique_id"]))
        for j in range(0, min(len(X), 24), 6):
            Y = X[j:j + 6]; S = []
            if len(Y) < 2: continue
            for x in Y: S.append((int(x["time_weight"]), [(int(v["sev"]), v["oos"] == "true") for v in x["viol"] or [] if v["basic"] == "Vehicle Maintenance"]))
            if sum(bool(v) for _, v in S) < 2: continue
            f = lambda cap=30, o=2, tw=True, all=True: sum(min(cap, sum(s + o * b for s, b in v)) * (t if tw else 1) for t, v in S) / (sum((t if tw else 1) for t, v in S if all or v) or 1)
            r = rng("sms", c, j); W = [f(o=0), f(all=False), f(tw=False), f(cap=999), f() * sum(t for t, _ in S) / len(S), f(o=1), f(o=2, all=False, tw=False), f() * 1.1]; z = near(r, f(), W, lambda v: "%.2f" % (math.floor(v * 100 + .5 + 1e-9) / 100))
            if not z: continue
            st = "\n".join("Inspection %d, %s, time weight %d: %s" % (i + 1, nice(sdate(x["insp_date"])), t, "; ".join("severity %d%s" % (s, " with out-of-service order" if b else "") for s, b in v) or "no vehicle maintenance violation") for i, (x, (t, v)) in enumerate(zip(Y, S)))
            yield Cand("carrier:" + c, st, z[1], z[0], "%s:%d" % (c, j), SMS, {"measure": round(f(), 4), "inspections": [x["unique_id"] for x in Y]}, date=str(max(sdate(x["insp_date"]) for x in Y)))

HOS = {"none": "No limit is broken", "eleven": "The 11-hour driving limit", "fourteen": "The 14-hour limit", "break": "The 30-minute break rule"}
def hos(segs):
    """Limits broken by one shift, list of (minutes, driving?) from the first minute on duty -> set."""
    t = drive = run = rest = 0; out = set()
    for m, d in segs:
        if d:
            if rest >= 30: run = 0
            rest = 0; drive += m; run += m
            if drive > 660: out.add("eleven")
            if t + m > 840: out.add("fourteen")
            if run > 480: out.add("break")
        else: rest += m
        t += m
    return out, drive, t
@family("driver_hours_limit", "road-freight", "choice", "arithmetic", "compute",
        "Which limit does this truck driver's shift break? Rules: after 10 hours off duty the driver may drive at most 11 hours in total; may not drive after the 14th hour from coming on duty, and breaks do not stop that clock; and may not drive once 8 hours of driving have passed without 30 minutes in a row not driving (off duty or on other work).", HOS,
        "Computed by code from the log under the rule in the question, which is that of 49 CFR 395.3 for property-carrying trucks. The logs are written by code, not taken from drivers.",
        ["ecfr-title-49"], numeric=True, cap=9000, balance=1.0, decision="Check a driver's log before the next dispatch", natural={k: .25 for k in HOS})
def _():
    src = next(rows("select text from {ecfr-title-49} where section='395.3' and row=-1"))["text"]; assert "11 hours" in src and "14 consecutive hours" in src and "30-minute" in src
    OFF = ["Off duty, meal", "Off duty, rest stop", "Sleeper berth"]; ON = ["On duty, loading", "On duty, unloading", "On duty, waiting at the dock", "On duty, fuelling", "On duty, roadside inspection"]; got = Counter(); i = 0
    while min(got[k] for k in HOS) < 2300 and i < 400000:
        i += 1; r = rng("hos", i); q = lambda a, b: 5 * r.randint(a // 5, b // 5); S = [(q(10, 45), False, "On duty, vehicle check")]; total = q(530, 720); left = total
        while left > 0:
            m = min(left, q(45, 330)); m = left if left - m < 20 else m; S.append((m, True, "Driving")); left -= m
            if left: S.append((r.choice([q(10, 25), q(10, 25), q(30, 60), q(30, 110)]), False, r.choice(OFF + ON)))
        S.append((q(10, 40), False, "On duty, post-trip check")); bad, drive, t = hos([(m, d) for m, d, _ in S])
        if len(bad) > 1 or not 4 <= len(S) <= 13: continue
        k = next(iter(bad), "none"); lim = {"none": min(660 - drive, 840 - (t - S[-1][0]))}.get(k, 0)
        if got[k] >= 2300 or k == "none" and lim > 90: continue              # clear cases would make "no limit" easy to guess
        got[k] += 1; c = 5 * r.randint(36, 200); L = []
        for m, d, n in S: L.append("%02d:%02d to %02d:%02d  %s" % (c // 60 % 24, c % 60, (c + m) // 60 % 24, (c + m) % 60, n)); c += m
        yield Cand("hos:%d" % i, "The driver had 10 hours off duty before this shift. The clock runs over midnight where the times do.\n" + "\n".join(L), k, None, str(i), "https://www.ecfr.gov/current/title-49/section-395.3", {"driving_minutes": drive, "last_driving_ends_minute": t - S[-1][0]})

# ------------------------------------------------------------------ rail
FRA = "https://data.transportation.gov/d/85tf-25kj"
CAUSE = {"T0": "Roadbed: settled, soft, washed out", "T1": "Track geometry: wide gage, alignment, cross-level, buckled track", "T2": "Rail or joint bar broken, defective or missing", "T3": "Switch, frog or other track appliance worn, broken or out of adjustment", "S0": "Signal, retarder or communication equipment failure",
         "E0": "Brake equipment of a car or locomotive defective", "E2": "Car body or underframe defective", "E3": "Coupler or draft system defective", "E4": "Truck component defective: side bearing, bolster, side frame", "E5": "Axle or journal bearing failed", "E6": "Wheel broken or worn", "E7": "Locomotive defect, including fire on a locomotive", "E8": "Door of a car open or defective",
         "H0": "Hand brakes or air brakes not applied, released or secured properly", "H2": "Signal or flag, fixed, hand or radio, given wrongly or not obeyed", "H3": "Switching rules: shoving without watching the leading end, cars left foul, kicking cars, derail not used", "H4": "Main track authority not obeyed", "H5": "Train handling or make-up: slack action, power, dynamic brake, light cars badly placed", "H6": "Excessive speed, including failure to run at restricted speed", "H7": "Switch used wrongly: improperly lined, run through, not locked",
         "M1": "Environment: snow, ice, wind, flood, debris on the track", "M2": "Loading: load shifted, overloaded or improperly loaded car", "M3": "Road user at a highway-rail crossing"}
def rail_text(s): return clean(re.sub(r"(?i)\(?(?:(?:primary |contributing |fra |accident )*(?:cause )?(?:code|cause)s?\s*(?:is|was|of|:|-|=|#)*\s*)?\b[THMES]-?\d{2,3}[A-Z]?\b\)?(?![\w-])", "", s or ""), 1600)
LEAVE_OUT = re.compile(r"(?i)\b(?:suicid\w*|child\w*|infant|toddler|baby|juvenile|minor (?:child|male|female)|(?:boy|girl)s?|\d+[- ](?:year|yr|month)s?[- ]old|\d+ ?y/?o)\b|@|\d{3}[-. )]+\d{3}[-. ]\d{4}")
SAYS_WHY = re.compile(r"(?i)\b(?:due to|caus(?:e|ed|ing)|because|account(?: of)?|result(?:ed|ing)?|fail(?:ed|ure|ing)?|did not|broke|broken|defective|worn|wide ga[ug]+e|improper\w*|without|unsecured|not (?:lined|properly|secured|clear)|ran through|run through|run-?thr[uo]\w*|fouled|foul|struck|collided|shifted|excessive|ignored|disregard\w*)\b")

@family("rail_accident_cause", "rail-safety", "choice", "publisher_field", "classify",
        "Under which group of causes did the railroad report this train accident?", CAUSE,
        "The primary cause code on the railroad's report to the US Federal Railroad Administration, by the agency's own groups of codes. Code numbers are cut from the narrative; words that name the cause stay. Catch-all codes, catch-all groups and very small groups are left out, and so are narratives without any word that points to a cause, and those that speak of a child or a suicide.",
        ["fra-rail-accidents"], balance=4.0, decision="Code the cause of an accident for the regulator and for repairs")
def _():
    assert set(CAUSE) and 15 <= len(CAUSE) <= 60
    for x in rows("select * from {fra-rail-accidents} where length(narrative)>=120 order by reportkey,narrative"):
        k = (x["primaryaccidentcausecode"] or "")[:2]; k = "S0" if k == "S1" else k; t = rail_text(x["narrative"])
        if k not in CAUSE or len(t) < 100 or x["primaryaccidentcausecode"][2:] == "99" or not SAYS_WHY.search(t) or LEAVE_OUT.search(t) or named(t): continue
        yield Cand("fra:%s:%s:%s" % (x["date"][:10], x["stateabbr"], x["countyname"]), "%s, %s track, %s, train speed %s mph\n%s" % (x["accidenttype"], (x["tracktype"] or "unknown").lower(), (x["equipmenttype"] or "equipment not given").lower(), x["trainspeed"] or "not given", t), k, None, x["reportkey"], FRA, {"code": x["primaryaccidentcausecode"], "cause": x["primaryaccidentcause"], "report": x["reportkey"]}, date=x["date"][:10])

# ------------------------------------------------------------------ aviation
CAROL = "https://carol.ntsb.gov/"
EVENT = {"080": "Ground handling event, such as pushback, towing or a person struck on the ground", "090": "Hard landing or other abnormal contact with the runway, such as a bounce or a wing strike", "094": "Landing gear collapse", "095": "Landing gear not configured: gear left up, or down on water", "096": "Nose over or nose down", "110": "Cabin safety event",
         "120": "Collision with terrain, a wire, a tree or another obstacle while under control", "150": "Fire or smoke before any impact", "191": "Fuel starvation: fuel aboard did not reach the engine", "192": "Fuel exhaustion: the tanks ran dry", "193": "Fuel contamination", "200": "Ground collision while taxiing or parked", "230": "Loss of control on the ground", "240": "Loss of control in flight, stall or spin", "250": "Midair collision",
         "270": "Abrupt maneuver", "300": "Runway excursion or landing overrun", "310": "Wildlife encounter other than birds", "330": "Failure of a system or component other than the engine", "337": "Structural failure of the aircraft or a part separated from it", "341": "Total loss of engine power", "342": "Partial loss of engine power", "360": "Turbulence, windshear or thunderstorm", "370": "Landing area undershoot",
         "401": "Flight under visual rules into instrument weather", "901": "Bird strike"}
SAME = {"092": "090", "220": "120", "470": "120", "490": "120", "241": "240", "380": "300", "333": "330", "338": "337", "390": "360"}
HEADS = re.compile(r"(?m)^\s*[A-Z][A-Z /&\-]{6,60}$\n?|(?:HISTORY OF FLIGHT|PERSONNEL INFORMATION|AIRCRAFT INFORMATION|METEOROLOGICAL INFORMATION|AIRPORT INFORMATION|WRECKAGE AND IMPACT INFORMATION|MEDICAL AND PATHOLOGICAL INFORMATION|TESTS AND RESEARCH|ADDITIONAL INFORMATION|ORGANIZATIONAL AND MANAGEMENT INFORMATION|COMMUNICATIONS|FLIGHT RECORDERS|SURVIVAL ASPECTS|FIRE)(?=[A-Z][a-z])")
def accident(x, n):
    """The whole factual report without registration marks, section headings and the names of operators; None when it is too long to show in full or speaks of a child."""
    t = HEADS.sub("", x["facts"] or ""); t = re.sub(r"\bN\d{1,5}[A-Z]{0,2}\b,? ?", "", t); own = r"(?i)\b(registered to|owned by|operated by)(?! and| the pilot| a private| an individual| the owner| private)( and (?:was )?operated by)? "; t = re.sub(own + r"[^.]{2,120}?(?:, (?:Inc|LLC|Ltd|Co|Corp)\.?)?(?=,? under the provisions)", r"\1\2 its operator", t)
    if re.search(r"(?i)registered to (?!and operated by (?:its|the pilot|a private|an individual|the owner)|its operator|the pilot|a private|an individual|the owner|private)|full report is available|is being investigated|investigation (?:is|was) (?:being )?conducted by|under the jurisdiction", t): return
    if re.search(r"(?i)\b(child|children|infant|toddler|suicid\w*|\d+-(?:month|year)[- ]old)\b|@|\d{3}[-. )]+\d{3}[-. ]\d{4}", t): return
    t = clean(re.sub(r"(?i)the national transportation safety board[^.]*\.|\bprobable cause\b[^.]*\.", "", t)); return t if 180 < len(t) <= n and not titled(t) else None

@family("aviation_accident_event", "aviation", "choice", "publisher_field", "classify",
        "Which event did the safety investigators record as the one that defined this accident?", EVENT,
        "The event marked as defining in the US National Transportation Safety Board's accident file, with event codes that overlap put into one group by a fixed table. The findings, the analysis and the probable cause are withheld. Unknown and catch-all events are left out, and so are reports too long to show in full.",
        ["ntsb-aviation-accidents"], balance=8.0, decision="Code an occurrence report in a safety management system")
def _():
    for x in rows("select ev_id,ntsb_no,date,facts,damage,light,wx,category,events from {ntsb-aviation-accidents} where facts is not null and type='ACC' order by ntsb_no"):
        E = {SAME.get(e["code"][-3:], e["code"][-3:]) for e in x["events"] or [] if e["defining"]}
        if len(E) != 1 or min(E) not in EVENT: continue
        t = accident(x, 3200)
        if t: yield Cand("ntsb:" + x["ev_id"], t, min(E), None, x["ntsb_no"], CAROL, {"report": x["ntsb_no"], "defining_event": [e["text"] for e in x["events"] if e["defining"]][0]}, date=str(x["date"])[:10])

@family("aviation_probable_cause", "aviation", "choice", "publisher_field", "match",
        "Which probable cause did the investigators give for this accident?", {},
        "The probable cause published by the US National Transportation Safety Board. The other options are its published causes of other accidents with the same defining event and the same kind of aircraft, unless they say nearly the same.",
        ["ntsb-aviation-accidents"], decision="Draw the cause of an occurrence from the facts on file")
def _():
    X = defaultdict(list)
    for x in rows("select ev_id,ntsb_no,date,facts,cause,category,events from {ntsb-aviation-accidents} where facts is not null and type='ACC' and length(cause) between 90 and 420 order by ntsb_no"):
        E = [e["code"][-3:] for e in x["events"] or [] if e["defining"]]
        if E: X[(split_of("ntsb:" + x["ev_id"]), E[0], x["category"])].append(x)
    for k in sorted(X, key=str):
        if len(X[k]) < 12: continue
        for x in X[k]:
            t = accident(x, 3200)
            if not t: continue
            c = lambda y: clean(re.sub(r"^\s*(?:the national transportation safety board determines the probable cause[^:]*:\s*)", "", y["cause"], flags=re.I)); r = rng("cause", x["ntsb_no"]); o = r.sample([y for y in X[k] if y["ev_id"] != x["ev_id"]], 11); W = []
            bag = lambda t: set(re.findall(r"[a-z]{4,}", t.lower())) - {"pilot", "failure", "resulted", "which", "airplane", "accident", "contributing", "maintain", "control", "during", "that", "were", "with", "from"}
            for y in o:                                     # a cause in nearly the same words as the right one would make the question a coin toss
                if len(bag(c(y)) & bag(c(x))) < .4 * min(len(bag(c(y))), len(bag(c(x)))) and c(y) not in W and abs(len(c(y)) - len(c(x))) < 160: W.append(c(y))
            if len(W) < 3: continue
            opts, lab = lettered(r, c(x), W[:4]); yield Cand("ntsb:" + x["ev_id"], t, lab, opts, x["ntsb_no"], CAROL, {"report": x["ntsb_no"], "cause": c(x)}, date=str(x["date"])[:10])

AIRLINE = {"AA": "American", "AS": "Alaska", "B6": "JetBlue", "DL": "Delta", "F9": "Frontier", "G4": "Allegiant", "HA": "Hawaiian", "MQ": "Envoy", "NK": "Spirit", "OH": "PSA", "OO": "SkyWest", "UA": "United", "WN": "Southwest", "YX": "Republic", "9E": "Endeavor", "QX": "Horizon", "YV": "Mesa"}
BTS = "https://transtats.bts.gov/Tables.asp?DB_ID=120"
hm = lambda s: int(s) // 100 * 60 + int(s) % 100
clock = lambda m: "%02d:%02d" % (m % 1440 // 60, m % 60)
@family("flight_arrives_late", "aviation", "noul", "later_record", "forecast",
        "Did this flight reach its gate 15 minutes or more behind schedule?", {"yes": "It arrived 15 minutes late or more.", "no": "It arrived less than 15 minutes late, on time or early."},
        "The arrival time later reported to the US Bureau of Transportation Statistics. The content shows only the schedule and how the same aircraft's previous flight ended. Cancelled and diverted flights are left out.",
        ["bts-on-time-flights"], balance=1.5, decision="Warn a connecting passenger or a waiting truck before departure")
def _():
    for x in rows("select * from {bts-on-time-flights} where inbound.arr_delay is not null and inbound.arr is not null and late is not null and cancelled='0.00' and diverted='0.00' and hash(date||airline||flight||origin)%2=0 order by date,airline,flight,origin"):
        i = x["inbound"]; q = float(i["arr_delay"]); turn = (hm(x["crs_dep"]) - hm(i["crs_arr"])) % 1440
        if turn > 600: continue
        d = dt.date.fromisoformat(x["date"]); st = "%s flight %s, %s %s\n%s (%s) to %s (%s), %s miles\nScheduled departure %s, scheduled arrival %s (local times), planned time gate to gate %d minutes\nThe same aircraft came in from %s: due %s, at the gate %s, %s\nScheduled time on the ground between the two flights: %d minutes" % (
            AIRLINE.get(x["airline"], x["airline"]), x["flight"], "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split()[d.weekday()], nice(d), x["origin_city"], x["origin"], x["dest_city"], x["dest"], num(x["distance"]), clock(hm(x["crs_dep"])), clock(hm(x["crs_arr"])), float(x["crs_elapsed"]), i["origin"], clock(hm(i["crs_arr"])), clock(hm(i["arr"])), "%d minutes late" % q if q > 0 else "%d minutes early" % -q if q < 0 else "on time", turn)
        yield Cand("flight:%s:%s:%s:%s" % (x["date"], x["airline"], x["flight"], x["origin"]), st, "yes" if float(x["late"]) else "no", None, "%s %s%s %s" % (x["date"], x["airline"], x["flight"], x["origin"]), BTS, {"arrival_delay_minutes": float(x["arr_delay"]), "actual_arrival": x["arr"]}, doc="tail:%s:%s" % (x["tail"], x["date"]), date=x["date"])

FT = {"none": "All entries agree", "delay": "Departure delay", "off": "Wheels-off time", "arr": "Gate arrival time", "elapsed": "Total time gate to gate"}
@family("flight_times_wrong_entry", "aviation", "choice", "injected_error", "verify",
        "One entry in this flight's record may be wrong. Which one does not agree with the others?", FT,
        "The record as the airline reported it to the US Bureau of Transportation Statistics, in which every entry agrees. In four out of five items code changed one entry by 2 to 9 minutes.",
        ["bts-on-time-flights"], numeric=True, balance=1.0, cap=20000, decision="Clear a flight record before crew pay and delay codes are settled", natural={k: .2 for k in FT})
def _():
    for x in rows("select * from {bts-on-time-flights} where cancelled='0.00' and diverted='0.00' and arr is not null and hash(date||airline||flight||origin)%2=1 and hash(flight||date||origin)%3=0 order by date,airline,flight,origin"):
        try: cd, d, dd, to, off, on, ti, ca, a, ad, el, air = [hm(x[k]) for k in ("crs_dep", "dep")] + [int(float(x[k])) for k in ("dep_delay", "taxi_out")] + [hm(x["wheels_off"]), hm(x["wheels_on"]), int(float(x["taxi_in"])), hm(x["crs_arr"]), hm(x["arr"])] + [int(float(x[k])) for k in ("arr_delay", "elapsed", "air")]
        except (TypeError, ValueError): continue
        if (cd + dd - d) % 1440 or (d + to - off) % 1440 or (on + ti - a) % 1440 or (ca + ad - a) % 1440 or to + air + ti != el: continue
        r = rng("ftimes", x["date"], x["airline"], x["flight"], x["origin"]); k = r.choice(sorted(FT)); e = r.choice([-1, 1]) * r.randint(2, 9); was = {"delay": dd, "off": clock(off), "arr": clock(a), "elapsed": el}.get(k)
        if k == "delay": dd += e if dd + e else -e      # "on time" would be a fair word for a few minutes early
        elif k == "off": off += e
        elif k == "arr": a += e
        elif k == "elapsed": el += e
        if el <= 20: continue
        late = lambda v: "%d minutes %s" % (abs(v), "late" if v > 0 else "early") if v else "on time"
        st = "%s flight %s, %s, %s to %s (times are local at each airport)\nScheduled departure %s\nLeft the gate %s, departure delay: %s\nTaxi out %d minutes, wheels off %s\nTime in the air %d minutes\nWheels on %s, taxi in %d minutes\nAt the gate %s; scheduled %s, arrival delay: %s\nTotal time gate to gate %d minutes" % (
            AIRLINE.get(x["airline"], x["airline"]), x["flight"], nice(dt.date.fromisoformat(x["date"])), x["origin"], x["dest"], clock(cd), clock(d), late(dd), to, clock(off), air, clock(on), ti, clock(a), clock(ca), late(ad), el)
        yield Cand("flight:%s:%s:%s:%s" % (x["date"], x["airline"], x["flight"], x["origin"]), st, k, None, "%s %s%s %s" % (x["date"], x["airline"], x["flight"], x["origin"]), BTS, {"changed": k, "as_reported": was}, date=x["date"])

IEM_PAGE = "https://mesonet.agron.iastate.edu/request/taf.php"
utc = lambda s: dt.datetime.strptime(s, "%Y-%m-%d %H:%M"); zulu = lambda d: "%d %s, %02d:%02d UTC" % (d.day, MON[d.month - 1], d.hour, d.minute)
def lowest(cover, heights):
    """Lowest layer that is broken, overcast or a vertical visibility -> feet; 99999 without a ceiling; None if a height is missing."""
    L = [(a, b) for a, b in zip(cover, heights) if a in ("BKN", "OVC", "VV", "OVX")]
    return None if any(b in (None, "", "None") for _, b in L) else min([int(float(b)) for _, b in L], default=99999)
def forecasts():
    """Airport forecasts with their periods: (row, [(start, end, kind, ceiling, visibility, raw)]); those with a missing or unreadable part are skipped."""
    for x in rows("select * from {iem-airport-forecasts} order by station,issued,product"):
        P, ok = [], True; T = x["parts"]; main = [utc(p["fx_valid"]) for p in T if p["ftype"] in ("Observation", "Forecast")]
        for p in T:
            a = utc(p["fx_valid"]); c = lowest(re.findall(r"'(\w+)'", p["skyc"] or ""), re.findall(r"\d+|None", p["skyl"] or ""))
            if p["ftype"] in ("Observation", "Forecast"): b = min([m for m in main if m > a], default=a + dt.timedelta(hours=30))
            elif p["fx_valid_end"]: b = utc(p["fx_valid_end"])
            else: ok = False; break
            try: v = float(p["visibility"])
            except (TypeError, ValueError): v = None if p["ftype"] in ("Observation", "Forecast") else 99.0
            if c is None or v is None or "BECMG" in (p["raw"] or "") or not p["raw"]: ok = False; break
            P.append((a, b, p["ftype"], c, v, clean(p["raw"])))
        P.sort(key=lambda p: (p[0], p[2] not in ("Observation", "Forecast")))          # a main period comes before the temporary ones inside it
        if ok and len(P) >= 2 and main == sorted(main): yield x, P
@family("alternate_airport_needed", "aviation", "noul", "arithmetic", "compute",
        "Must the flight plan name an alternate airport? It must if, at any time from 1 hour before to 1 hour after the estimated arrival, the forecast gives a ceiling below 2,000 feet or a visibility below 3 statute miles. The ceiling is the lowest layer marked BKN, OVC or VV, in hundreds of feet. Count TEMPO and PROB periods too.", {"yes": "An alternate is required.", "no": "No alternate is required."},
        "The rule in the question, which follows 14 CFR 91.169 with temporary and probable conditions counted, applied by code to the cloud and visibility values of a published US National Weather Service airport forecast. The arrival time is drawn by code.",
        ["iem-airport-forecasts"], numeric=True, balance=1.0, cap=16000, decision="File an instrument flight plan")
def _():
    for x, P in forecasts():
        t0 = utc(x["issued"])
        for j in range(3):
            r = rng("alt", x["station"], x["product"], x["issued"], j); eta = t0.replace(minute=0) + dt.timedelta(hours=r.randint(2, 21), minutes=r.choice([10, 20, 40, 50])); lo, hi = eta - dt.timedelta(hours=1), eta + dt.timedelta(hours=1); hit = [p for p in P if p[0] < hi and p[1] > lo]; bad = [p for p in hit if p[3] < 2000 or p[4] < 3]
            if not hit or len({p[3] < 2000 or p[4] < 3 for p in P}) < 2: continue        # a forecast that is good or bad throughout needs no look at the time
            yield Cand("taf:%s:%s" % (x["station"], x["issued"][:10]), "Forecast for %s, issued %s\n%s\n\nEstimated arrival: %s" % (x["station"], zulu(t0), "\n".join(p[5] for p in P), zulu(eta)), "yes" if bad else "no", None, "%s:%d" % (x["product"], j), IEM_PAGE, {"periods_in_window": [p[5] for p in hit], "below": [p[5] for p in bad]}, doc="taf:%s:%s" % (x["station"], x["issued"]), date=x["issued"][:10])
@family("arrival_weather_turns_low", "aviation", "noul", "later_record", "forecast",
        "Did the airport report instrument conditions at the time shown, that is a ceiling below 1,000 feet or a visibility below 3 miles?", {"yes": "Yes, the ceiling or the visibility was that low.", "no": "No, both were better."},
        "The airport's own weather observation nearest to that time, at most 30 minutes away, made hours after the forecast in the content was issued.",
        ["iem-airport-forecasts", "iem-airport-observations"], balance=1.5, cap=20000, decision="Hold a departure or plan extra fuel before the weather is known")
def _():
    O = defaultdict(list)
    for x in rows("select * from {iem-airport-observations} where vsby is not null order by station,valid"):
        c = lowest([x["skyc%d" % i] for i in range(1, 5)], [x["skyl%d" % i] for i in range(1, 5)])
        if c is not None and x["vsby"] not in ("", "None"): O[x["station"][-3:]].append((utc(x["valid"][:16]), c, float(x["vsby"]), x["metar"]))
    import bisect
    K = {s: [o[0] for o in v] for s, v in O.items()}
    for x, P in forecasts():
        s = x["station"][-3:]; t0 = utc(x["issued"])
        if s not in O: continue
        for j in range(3):
            r = rng("low", x["station"], x["product"], x["issued"], j); t = t0.replace(minute=0) + dt.timedelta(hours=r.randint(3, 20)); i = bisect.bisect_left(K[s], t); C = [o for o in O[s][max(0, i - 1):i + 1] if abs(o[0] - t) <= dt.timedelta(minutes=30)]
            if not C: continue
            o = min(C, key=lambda o: abs(o[0] - t)); low = o[1] < 1000 or o[2] < 3
            yield Cand("taf:%s:%s" % (x["station"], x["issued"][:10]), "Forecast for %s, issued %s\n%s\n\nTime in question: %s" % (x["station"], zulu(t0), "\n".join(p[5] for p in P), zulu(t)), "yes" if low else "no", None, "%s:%d" % (x["product"], j), IEM_PAGE, {"observation": o[3], "ceiling_feet": None if o[1] == 99999 else o[1], "visibility_miles": o[2]}, doc="taf:%s:%s" % (x["station"], x["issued"]), date=str(t.date()))

# ------------------------------------------------------------------ customs
UKT = "https://data.api.trade.gov.uk/v1/datasets/uk-tariff-2021-01-01/versions/latest/metadata?format=html"
def thin(t): t = re.sub(r"(?:\s*<br\s*/?>\s*)+", " ", t or ""); return clean(re.sub(r"\$(\d)", r"\1", re.sub(r"(?<=\d)\|(?=\d{3})", ",", t or "").replace("|", " ")))
def uk_codes():
    """sid -> row, with 'up' (texts from the heading down) and 'leaf' for codes in force that goods can be declared under."""
    C = {x["commodity__sid"]: x for x in rows("select * from {dbt-uk-tariff-codes} order by commodity__code,commodity__suffix") if not x["commodity__validity_end"] or x["commodity__validity_end"] >= "2026-12-30"}; kids = {x["parent__sid"] for x in C.values()}
    for k, x in C.items():
        up, y = [], x
        while y and y["commodity__code"][2:] != "00000000": up += [thin(y["commodity__description"])] * (y["commodity__code"][4:] != "000000" or y["commodity__suffix"] == "80"); y = C.get(y["parent__sid"])
        x["up"] = up[::-1]; x["leaf"] = k not in kids and x["commodity__suffix"] == "80" and x["commodity__code"][2:] != "00000000"
    return C
def rate(d):
    """'8%', '12% + 147 GBP / 100 kg', '60.5 GBP / 1,000 kg' -> (share of value, pounds per kg) or None for any other kind of duty."""
    m = re.fullmatch(r"(?:([\d.]+)%)?(?: \+ )?(?:([\d.]+) GBP / ([\d,]+) kg)?", d or "")
    return None if not m or not (m.group(1) or m.group(2)) else (float(m.group(1) or 0) / 100, float(m.group(2) or 0) / float((m.group(3) or "1").replace(",", "")))
def shipments(tag):
    """Customs entries drawn by code on the published measures: the facts, the lines shown, the duty due and what a skipped step would give."""
    C = {x["commodity__code"]: x for x in uk_codes().values() if x["leaf"]}; M = defaultdict(lambda: defaultdict(list)); far = "2026-12-30"
    for m in rows("select code,type,area,area_name,additional,duty,start from {dbt-uk-tariff-measures} where type in ('103','142','552','554') and (\"end\" is null or \"end\">='2026-12-30') and start<='2026-12-30' and duty is not null and (area='1011' or not regexp_matches(area,'[0-9]')) order by code,type,area,additional,duty"):
        if rate(m["duty"]): M[m["code"]][m["type"]].append(m)
    for c in sorted(M):
        T = M[c]; base = [m for m in T["103"] if m["area"] == "1011"]; ad = [m for m in T["552"] + T["554"] if m["area"] != "1011"]; pf = {m["area_name"]: m for m in T["142"]}
        if c not in C or len(base) != 1 or (sum(rate(base[0]["duty"])) == 0 and not ad): continue
        b = base[0]; cut = [n for n in sorted(pf) if rate(pf[n]["duty"]) != rate(b["duty"])]
        for j in range(3 if ad else 2):
            r = rng(tag, c, j); value = r.choice([r.randint(20, 999) * 10, r.randint(100, 9999) * 10, r.randint(1000, 25000) * 10]); kg = max(1, round(value / r.choice([2, 5, 9, 14, 30, 60]) * r.uniform(.8, 1.2))); proof = r.random() < .5
            home = r.choice(ad)["area_name"] if ad and j else r.choice(cut) if cut and r.random() < .8 else r.choice(["Japan", "China", "United States", "Brazil", "Thailand"])
            mine = [m for m in ad if m["area_name"] == home]; ex = r.choice(sorted({m["additional"] or "" for m in mine})) if mine else ""; A = [m for m in mine if (m["additional"] or "") == ex]
            if len({m["type"] for m in A}) != len(A): continue
            other = r.sample([n for n in cut if n != home], min(2, len([n for n in cut if n != home]))); show = [b] + [pf[n] for n in sorted(other + ([home] if home in pf else []))] + sorted(A + r.sample([m for m in mine if m not in A], min(2, len(mine) - len(A))), key=lambda m: (m["type"], m["additional"] or ""))
            f = lambda m, w=kg: rate(m["duty"])[0] * value + rate(m["duty"])[1] * w; use = pf[home] if proof and home in pf else b; extra = sum(map(f, A)); right = f(use) + extra
            wrong = [f(b) + extra if use is not b else f(pf[home]) + extra if home in pf else None, f(use) if A else None, f(b) + f(use) + extra if use is not b else None, extra if A else None, f(use, kg / 10) + extra if rate(use["duty"])[1] else None, rate(use["duty"])[0] * value + extra if rate(use["duty"])[1] else None] + [f(pf[n]) + extra for n in other] + [f(m) + f(use) for m in mine if m not in A][:2] + [right * 1.1, right * .9, right + .01 * value, right + .02 * value]
            line = lambda m: "- %s, %s%s: %s" % ({"103": "Third country duty", "142": "Tariff preference", "552": "Anti-dumping duty", "554": "Countervailing duty"}[m["type"]], "all countries" if m["area"] == "1011" else m["area_name"], ", exporter code " + m["additional"] if m["additional"] else "", m["duty"])
            yield {"r": r, "code": c, "n": j, "right": right, "wrong": [w for w in wrong if w is not None], "goods": clean(" > ".join(C[c]["up"]), 500), "home": home, "proof": proof, "exporter": ex, "value": value, "kg": kg, "lines": "\n".join(map(line, show)), "used": [use] + A, "date": max(m["start"] for m in [b] + A),
                   "needs": [k for k, v in (("weight", any(rate(m["duty"])[1] for m in [use] + A)), ("proof", home in pf and abs(f(pf[home]) - f(b)) >= .01), ("exporter", bool(mine)), ("value", any(rate(m["duty"])[0] for m in [use] + A))) if v]}
POUNDS = lambda v: "£{:,.2f}".format(math.floor(v * 100 + .5 + 1e-7) / 100)
def entry(x, hide=None):
    """The entry as text. `hide` leaves out one fact."""
    facts = ["Country of origin: %s." % x["home"], None if hide == "proof" else "The importer holds proof of origin." if x["proof"] else "There is no proof of origin.", "Exporter code: %s." % x["exporter"] if x["exporter"] and hide != "exporter" else None]
    size = [None if hide == "value" else "Customs value: £%s." % num(x["value"]), None if hide == "weight" else "Net weight: %s kg." % num(x["kg"])]
    return "Goods: %s (code %s)\n%s\n%s\nMeasures:\n%s" % (x["goods"], x["code"], " ".join(filter(None, facts)), " ".join(filter(None, size)), x["lines"])

@family("import_duty_due", "customs-tariff", "choice", "arithmetic", "compute",
        "How much customs duty is due on this shipment? Use only the measures listed. Charge the preference rate instead of the third country duty if the goods come from that country and the importer holds proof of origin. Add anti-dumping and countervailing duties that name the country and the exporter's code. Percentages apply to the customs value, amounts per kg to the net weight.", {},
        "Computed from the duty rates in the UK Department for Business and Trade's published tariff. The value, the weight, the origin and the proof are drawn by code. Wrong options skip a step or use another line of the list.",
        ["dbt-uk-tariff-measures", "dbt-uk-tariff-codes"], numeric=True, cap=20000, decision="Check a customs entry before it is filed")
def _():
    for x in shipments("duty"):
        if x["right"] == 0 and x["r"].random() < .5: continue
        z = near(x["r"], x["right"], x["wrong"], POUNDS)
        if z: yield Cand("hs:" + x["code"][:6], entry(x), z[1], z[0], "%s:%d" % (x["code"], x["n"]), UKT, {"duty": round(x["right"], 2), "rates_used": [m["duty"] for m in x["used"]]}, doc="uk:" + x["code"], date=x["date"])

UNSAID = "The record does not say"
FACT = {"weight": "the net weight", "proof": "whether there is proof of origin", "exporter": "the exporter's code", "value": "the customs value"}
@family("customs_entry_missing_fact", "customs-tariff", "choice", "injected_error", "read",
        "How much customs duty is due on this shipment, or can that not be told from the entry? Use only the measures listed and assume nothing that is not stated. Charge the preference rate instead of the third country duty if the goods come from that country and the importer holds proof of origin. Add anti-dumping and countervailing duties that name the country and the exporter's code. Percentages apply to the customs value, amounts per kg to the net weight.", {},
        "The duty is computed from the rates in the UK Department for Business and Trade's published tariff; code draws the value, the weight, the origin and the proof. From about six in ten entries code then removes one fact. Where the calculation needs that fact, the right answer is that the record does not say. Where it does not, the amount stands.",
        ["dbt-uk-tariff-measures", "dbt-uk-tariff-codes"], numeric=True, cap=12000, decision="Send an incomplete customs entry back, or charge it")
def _():
    for x in shipments("missing"):
        r = x["r"]; need = x["needs"]; spare = [k for k in ("weight", "proof") if k not in need]; u = r.random(); hide = r.choice([k for k in need if k != "value"] * 6 + ["value"]) if u < (.45 if need != ["value"] else .12) and need else r.choice(spare) if u < .7 and spare else None
        if hide == "exporter" and not x["exporter"] or x["right"] == 0: continue
        z = near(r, x["right"], x["wrong"], POUNDS)
        if not z: continue
        amounts = [v for v in z[0].values() if v != POUNDS(x["right"])]; gone = hide in need
        opts, lab = lettered(r, UNSAID, [POUNDS(x["right"])] + amounts[:3]) if gone else lettered(r, POUNDS(x["right"]), amounts[:3] + [UNSAID])
        yield Cand("hs:" + x["code"][:6], entry(x, hide), lab, opts, "%s:%d" % (x["code"], x["n"]), UKT, {"duty_on_the_full_entry": round(x["right"], 2), "removed": FACT.get(hide), "the_calculation_needs_it": gone if hide else None, "rates_used": [m["duty"] for m in x["used"]]}, doc="uk:" + x["code"], date=x["date"])

RUL = "https://www.tax.service.gov.uk/search-for-advance-tariff-rulings/ruling/%s"
def goods(x):
    """Description of the goods in a ruling, or None if it is too short or gives a tariff code."""
    t = clean(x["description"], 1500); c = x["code"]
    if len(t) < 40 or re.search(r"(?i)\bsexual", t) or re.search(r"(?i)\b(heading|chapter|commodity code|tariff|hs code)\b", t) or c[:4] in re.sub(r"[ .]", "", t): return
    return re.sub(r"\S+@\S+|https?://\S+|www\.\S+", "[address]", t)
rdate = lambda s: dt.datetime.strptime(s.strip(), "%d %b %Y").date().isoformat()
CHAP = {"02": "Meat and offal", "03": "Fish, crustaceans and molluscs", "04": "Dairy produce, eggs, honey, other edible animal products", "05": "Other products of animal origin", "07": "Vegetables", "08": "Fruit and nuts", "09": "Coffee, tea and spices", "12": "Oil seeds, medicinal plants, straw and fodder", "16": "Preparations of meat, fish or insects", "17": "Sugars and sugar confectionery",
        "18": "Cocoa and its preparations", "19": "Preparations of cereals, flour, starch or milk; pastry", "20": "Preparations of vegetables, fruit or nuts", "21": "Miscellaneous edible preparations", "22": "Beverages, spirits and vinegar", "23": "Food industry residues and animal fodder", "24": "Tobacco and nicotine products", "29": "Organic chemicals", "30": "Pharmaceutical products", "32": "Dyes, pigments, paints, inks",
        "33": "Essential oils, perfumery, cosmetics", "34": "Soap, washing preparations, waxes, candles", "35": "Proteins, modified starches, glues, enzymes", "38": "Miscellaneous chemical products", "39": "Plastics and articles of plastics", "40": "Rubber and articles of rubber", "42": "Leather articles, bags, cases and travel goods", "44": "Wood and articles of wood", "48": "Paper and paperboard articles", "49": "Printed books, pictures and other printed matter",
        "56": "Wadding, felt, nonwovens, twine and ropes", "61": "Clothing, knitted or crocheted", "62": "Clothing, not knitted or crocheted", "63": "Other made-up textile articles", "64": "Footwear", "69": "Ceramic products", "70": "Glass and glassware", "71": "Jewellery, precious metals and stones, coins", "72": "Iron and steel", "73": "Articles of iron or steel", "76": "Aluminium and its articles", "82": "Tools and cutlery of base metal", "83": "Miscellaneous articles of base metal",
        "84": "Machinery and mechanical appliances", "85": "Electrical machinery, electronics, sound and image equipment", "87": "Vehicles other than railway, and their parts", "88": "Aircraft, spacecraft, drones", "90": "Optical, measuring, medical and precision instruments", "94": "Furniture, bedding, lighting", "95": "Toys, games and sports goods", "96": "Miscellaneous manufactured articles", "97": "Works of art and antiques"}
@family("tariff_ruling_chapter", "customs-tariff", "choice", "publisher_field", "classify",
        "Under which chapter of the tariff did customs classify these goods?", CHAP,
        "The commodity code in the binding ruling of HM Revenue and Customs. Descriptions that quote a tariff heading or the code are left out. Chapter titles are shortened; chapters with very few rulings are left out.",
        ["hmrc-advance-tariff-rulings"], balance=4.0, decision="Route goods to the right part of the tariff before entry")
def _():
    for x in rows("select * from {hmrc-advance-tariff-rulings} order by ruling"):
        t = goods(x)
        if t and x["code"][:2] in CHAP: yield Cand("ruling:" + x["ruling"], t, x["code"][:2], None, x["ruling"], RUL % x["ruling"], {"ruling": x["ruling"], "code": x["code"], "justification": clean(x["justification"], 1200)[-600:]}, date=rdate(x["start"]))

@family("tariff_ruling_code", "customs-tariff", "choice", "publisher_field", "classify",
        "All these lines sit under one tariff heading. Under which one did customs classify the goods?", {},
        "The commodity code in the binding ruling of HM Revenue and Customs. The other options are the nearest codes of the same heading in the UK tariff, with their full wording; code numbers are not shown.",
        ["hmrc-advance-tariff-rulings", "dbt-uk-tariff-codes"], decision="Pick the commodity code for a customs entry")
def _():
    by = defaultdict(dict)
    for x in uk_codes().values():
        if x["leaf"]: by[x["commodity__code"][:4]][x["commodity__code"]] = x["up"][1:]
    for x in rows("select * from {hmrc-advance-tariff-rulings} order by ruling"):
        t = goods(x); H = by.get(x["code"][:4], {})
        if not t or x["code"] not in H or len(H) < 3: continue
        same = lambda a: next((i for i in range(10) if a[i] != x["code"][i]), 10); W = sorted((c for c in H if c != x["code"]), key=lambda c: (-same(c), c))[:5]; r = rng("line", x["ruling"]); up = os.path.commonprefix([H[c][:-1] for c in W + [x["code"]]]); say = lambda c: clean(" > ".join(H[c][len(up):]), 420)
        opts, lab = lettered(r, say(x["code"]), [say(c) for c in W])
        if len(opts) < 3: continue
        yield Cand("ruling:" + x["ruling"], "Heading: %s\nGoods: %s" % (" > ".join(uk_heading(x["code"][:4]) + up), t), lab, opts, x["ruling"], RUL % x["ruling"], {"ruling": x["ruling"], "code": x["code"], "justification": clean(x["justification"], 1200)[-600:]}, date=rdate(x["start"]))
def uk_heading(h4, memo={}):
    if not memo:
        for x in uk_codes().values():
            if x["commodity__code"][4:] == "000000" and x["commodity__code"][2:] != "00000000" and x["commodity__suffix"] == "80": memo.setdefault(x["commodity__code"][:4], [clean(x["up"][0], 300)])
    return memo.get(h4, [])

# ------------------------------------------------------------------ dangerous goods
HMTURL = "https://www.ecfr.gov/current/title-49/section-172.101"
def materials():
    """Rows of the US hazardous materials table with a class, an identification number and a name; a row without a name belongs to the name above it."""
    name = ""
    for x in rows("select row,cells from {ecfr-title-49} where section='172.101' and row>=0 and len(cells)=14 order by row"):
        c = [clean(v) for v in x["cells"]]; name = c[1] or name
        if re.fullmatch(r"(UN|NA)\d{4}", c[3]) and c[2] and c[2] not in ("Forbidden", "Comb liq") and "see" not in name.lower().split(): yield dict(name=name, cls=c[2], un=c[3], pg=c[4], labels=[z.strip() for z in c[5].split(",") if z.strip()], sp=c[6].replace(" ", "").split(","), pax=c[10], cargo=c[11], row=int(x["row"]))
KG = lambda q: (float(m.group(1).replace(",", "")), m.group(2)) if (m := re.fullmatch(r"([\d.,]+) (kg|L)", q or "")) else None

@family("shipping_paper_matches_table", "dangerous-goods", "noul", "injected_error", "verify",
        "Does this air shipment agree with the hazardous materials table: same number, name, class, packing group and labels, and a quantity per package within the limit for the kind of aircraft?", {"yes": "Every entry agrees and the quantity is within the limit.", "no": "At least one entry disagrees or the quantity is over the limit."},
        "The table in 49 CFR 172.101. Half of the shipping entries follow the row; in the others code changed the number, class, packing group or labels to those of another row, or put the quantity above the limit.",
        ["ecfr-title-49"], numeric=True, balance=1.0, cap=20000, decision="Accept or refuse a dangerous goods consignment at the counter", natural={"yes": .5, "no": .5})
def _():
    R = [m for m in materials() if m["labels"]]; by = defaultdict(list)
    for i, m in enumerate(R): by[m["name"]].append(m)
    for i, m in enumerate(R):
        if not (KG(m["pax"]) or KG(m["cargo"])): continue
        near_ = [z for z in R[max(0, i - 6):i + 7] if z is not m]; T = sorted({z["row"]: z for z in by[m["name"]] + near_[4:8] + [m]}.values(), key=lambda z: z["row"])[:7]
        if m not in T: T = sorted(T[:6] + [m], key=lambda z: z["row"])
        for j in range(6):
            r = rng("paper", m["row"], j); s = dict(m); k = r.choice(["cargo", "pax"]); lim = KG(m[k])
            if not lim: k = "pax" if k == "cargo" else "cargo"; lim = KG(m[k])
            q = lim[0] * r.choice([1, .5, .8, .9, r.uniform(.2, .99)]); why = "none"
            if j % 2:
                O = [("quantity", None)] + [(f, z[f]) for f in ("un", "cls", "pg", "labels") for z in T + near_ if z[f] and z[f] != m[f] and (f != "pg" or m["pg"])]; f = r.choice(sorted({a for a, _ in O})); why = f
                if f == "quantity": o = KG(m["cargo"]); q = r.uniform(1.05, 3) * lim[0] if k == "cargo" or not o or o[0] <= lim[0] * 1.1 or r.random() < .3 else r.uniform(lim[0] * 1.05, o[0])
                else: s[f] = r.choice(sorted([v for a, v in O if a == f], key=str))
                if any(all(s[f] == z[f] for f in ("un", "name", "cls", "pg", "labels")) and f != "quantity" for z in R): continue
            q = round(q, 1) if q < 20 else round(q); q = int(q) if q == int(q) else q
            if (q > lim[0]) != (why == "quantity") or q <= 0: continue
            row = lambda z: "%s | %s | class %s | packing group %s | labels %s | passenger aircraft: %s | cargo aircraft only: %s" % (z["un"], z["name"], z["cls"], z["pg"] or "none", ", ".join(z["labels"]), z["pax"] or "none given", z["cargo"] or "none given")
            yield Cand("un:" + m["un"], "TABLE (limits are net quantity per package)\n%s\n\nSHIPMENT\n%s, %s, %s%s\nLabels on the package: %s\nNet quantity per package: %s %s\nBooked on: %s" % ("\n".join(map(row, T)), s["un"], m["name"], s["cls"], ", PG " + s["pg"] if s["pg"] else "", ", ".join(s["labels"]), num(q, 1) if q != int(q) else num(q), lim[1], "a cargo aircraft" if k == "cargo" else "a passenger aircraft"),
                       "no" if j % 2 else "yes", None, "%d:%d" % (m["row"], j), HMTURL, {"changed": why, "table_row": [m["un"], m["name"], m["cls"], m["pg"], m["labels"], m["pax"], m["cargo"]]})

SEG = {"free": "No restriction", "apart": "Allowed only if separated so that leaks could not mix", "no": "Must not be on the same truck"}
@family("dangerous_goods_segregation", "dangerous-goods", "choice", "arithmetic", "verify",
        "May these consignments travel on the same truck? Use the segregation table shown, apply it to every pair and to the subsidiary hazards too, and give the strictest result.", SEG,
        "The segregation table in 49 CFR 177.848, applied by code to classes and labels from the hazardous materials table in 49 CFR 172.101. Goods of the same class, goods whose zone or physical state the table does not settle, and cyanides with acids are left out.",
        ["ecfr-title-49"], numeric=True, cap=12000, balance=1.0, decision="Load a truck with mixed dangerous goods", natural={k: 1 / 3 for k in SEG})
def _():
    G = {x["row"]: x["cells"] for x in rows("select row,cells from {ecfr-title-49} where section='177.848' and row between 0 and 18")}; head = G[0][3:]; T = {}
    lab = {1: "1.1 1.2", 2: "1.3", 3: "1.4", 4: "1.5", 5: "1.6", 6: "2.1", 7: "2.2", 8: "2.3 gas zone A", 9: "2.3 gas Zone B", 10: "3", 11: "4.1", 12: "4.2", 13: "4.3", 14: "5.1", 15: "5.2", 16: "6.1 liquids PG I zone A", 17: "7", 18: "8 liquids only"}; assert set(lab.values()) == set(head)
    for i, a in lab.items():
        for b, v in zip(head, G[i][3:]): T[(a, b)] = v
    assert all(T[(a, b)] == T[(b, a)] for a, b in T)
    def keys(m):
        """Rows of the table that a material falls under, or None when the table row cannot be told from the entry."""
        sp = m["sp"]; dry = any(z in ("IB4", "IB6", "IB7", "IB8") for z in sp); wet = any(z in ("IB1", "IB2", "IB3") for z in sp); K = set(); say = ""
        for c in [m["cls"]] + m["labels"]:
            if c[0] == "1": return
            if c == "2.3":
                z = [q for q in sp if q in ("1", "2", "3", "4")]
                if len(z) != 1: return
                say = ", hazard zone " + "ABCD"[int(z[0]) - 1]; K |= {"2.3 gas zone A"} if z[0] == "1" else {"2.3 gas Zone B"} if z[0] == "2" else set()
            elif c == "6.1":
                if m["pg"] == "I" and m["cls"] != "2.3":
                    if "1" in sp: K.add("6.1 liquids PG I zone A"); say = ", liquid, hazard zone A"
                    elif "2" in sp: say = ", liquid, hazard zone B"
                    elif not dry: return
            elif c == "8":
                if m["cls"][0] == "2": return
                if dry == wet: return
                if wet: K.add("8 liquids only")
                say = say or (", liquid" if wet else ", solid")
            elif c in head: K.add(c)
            elif c not in ("9", "6.2", "None"): return
        return K, say
    M = [(m, k) for m in materials() if m["labels"] and "cyan" not in m["name"].lower() and len(m["name"]) < 110 and (k := keys(m))]
    N = {"X": 2, "O": 1, "": 0}; W = {"2.3 gas zone A": "2.3 zone A", "2.3 gas Zone B": "2.3 zone B", "6.1 liquids PG I zone A": "6.1 zone A liquids", "8 liquids only": "8 liquids"}; w = lambda a: W.get(a, a); show = [a for a in head if a[0] != "1"]
    tab = "\n".join("%s: %s" % (w(a), "; ".join(z for z in ("X with " + ", ".join(w(b) for b in show if T[(a, b)] == "X") if any(T[(a, b)] == "X" for b in show) else "", "O with " + ", ".join(w(b) for b in show if T[(a, b)] == "O") if any(T[(a, b)] == "O" for b in show) else "") if z) or "blank with all others") for a in show)
    by = defaultdict(list)
    for m, k in M: by[m["cls"]].append((m, k))
    got, i = Counter(), 0; rnk = ["free", "apart", "no"]
    while min(got[k] for k in SEG) < 4000 and i < 200000:
        i += 1; r = rng("seg", i); L = [r.choice(by[c]) for c in r.sample(sorted(by), r.choice([2, 2, 3]))]; worst = 0; pair = None
        for a in range(len(L)):
            for b in range(a):
                for p in sorted(L[a][1][0]):
                    for q in sorted(L[b][1][0]):
                        v = N[T[(p, q)]]
                        if v > worst: worst, pair = v, (p, q)
        k = rnk[worst]
        if got[k] >= 4000: continue
        got[k] += 1
        yield Cand("seg:" + "+".join(sorted(m["un"] for m, _ in L)), "Segregation table (X = must not travel together; O = only if separated so that leaks could not mix; not listed = no restriction)\n%s\n\nConsignments\n%s" % (tab, "\n".join("%d. %s, %s, class %s%s%s; labels: %s" % (n + 1, m["un"], m["name"], m["cls"], ", PG " + m["pg"] if m["pg"] else "", z[1], ", ".join(m["labels"])) for n, (m, z) in enumerate(L))), k, None, str(i), "https://www.ecfr.gov/current/title-49/section-177.848", {"deciding_pair": pair, "strictest": k})
