"""Cybersecurity: vulnerability triage, dependency advisories, threat detection, hardening audits and breach reports."""
import csv, gzip, html, io, json, re, subprocess, time, urllib.parse, urllib.request, http.cookiejar, zipfile
from collections import Counter, defaultdict
from ..core import *
from ..families.util import rows, YN
from ..private import titled
from ..sources import AGENT, sector, source

sector("cybersecurity", "Cybersecurity", ["5415"], "Flaws, patches, detection rules, hardening checks and breach reports.", {
    "vuln-triage": "Vulnerability triage",
    "software-advisories": "Dependency & vendor advisories",
    "threat-detection": "Threat detection & attack mapping",
    "hardening-audits": "Hardening & control audits",
    "breach-reports": "Breach reports",
})

# ------------------------------------------------------------------ sources
def repo(get, url, prefix, pat):
    """Yield (path, bytes) of the files under `prefix` at the newest commit, through git's own protocol and without a checkout."""
    d = "%s/repo.git" % get.dir; get.urls.append(url); g = ["git", "-C", d]
    subprocess.run(["git", "clone", "-q", "--bare", "--depth", "1", "--filter=blob:none", url, d], check=True)
    ls = subprocess.run(g + ["ls-tree", "-r", "-z", "HEAD", prefix], capture_output=True, check=True).stdout.decode().split("\0")
    F = sorted((l.split("\t")[1], l.split()[2]) for l in ls if l and re.search(pat, l.split("\t")[1]))
    subprocess.run(g + ["-c", "fetch.negotiationAlgorithm=noop", "fetch", "-q", "origin", "--no-tags", "--no-write-fetch-head", "--filter=blob:none", "--stdin"], input="\n".join(o for _, o in F).encode(), check=True)
    p = subprocess.Popen(g + ["cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    for path, o in F:
        p.stdin.write((o + "\n").encode()); p.stdin.flush(); n = int(p.stdout.readline().split()[2]); b = p.stdout.read(n); p.stdout.read(1); yield path, b
    p.stdin.close(); p.wait()

@source("nvd-cve", "cybersecurity", "US National Institute of Standards and Technology", "US government work, public domain; CVE text free to reproduce under the CVE terms of use", "https://nvd.nist.gov/general/faq", "https://nvd.nist.gov/vuln/data-feeds", "Yearly feeds 2016 to 2026. Descriptions come from the CVE list.")
def _(get):
    for y in range(2016, 2027):
        p = get.file("https://nvd.nist.gov/feeds/json/cve/2.0/nvdcve-2.0-%d.json.gz" % y); V = json.load(gzip.open(p))["vulnerabilities"]
        for v in V:
            c = v["cve"]
            if c["vulnStatus"] == "Rejected": continue
            M = [m for k in ("cvssMetricV31", "cvssMetricV30") for m in c["metrics"].get(k, [])]; nv = next((m for m in M if m["source"] == "nvd@nist.gov"), None); cn = next((m for m in M if m["source"] != "nvd@nist.gov"), None)
            W = {s: [d["value"] for w in c.get("weaknesses", []) if (w["source"] == "nvd@nist.gov") == s for d in w["description"] if d["value"].startswith("CWE-")] for s in (True, False)}
            cp = [m for z in c.get("configurations", []) for n in z["nodes"] for m in n["cpeMatch"] if m["vulnerable"]]; first = cp[0]["criteria"].split(":") if cp else [""] * 6
            ends = sorted({m["versionEndExcluding"] for m in cp if m.get("versionEndExcluding")}); ss = (c["metrics"].get("ssvcV203") or [{}])[0].get("ssvcData", {}); o = {k: v for z in ss.get("options", []) for k, v in z.items()}
            f = lambda m, k: m["cvssData"][k] if m else None
            yield {"id": c["id"], "published": c["published"][:10], "status": c["vulnStatus"], "text": next((d["value"] for d in c["descriptions"] if d["lang"] == "en"), ""), "assigner": c.get("sourceIdentifier"),
                   "nvd_score": f(nv, "baseScore"), "nvd_vector": f(nv, "vectorString"), "nvd_severity": f(nv, "baseSeverity"), "cna_score": f(cn, "baseScore"), "cna_vector": f(cn, "vectorString"), "cna_severity": f(cn, "baseSeverity"), "cna": cn and cn["source"],
                   "nvd_cwe": ",".join(dict.fromkeys(W[True])), "cna_cwe": ",".join(dict.fromkeys(W[False])), "vendor": first[3], "product": first[4], "products": len({tuple(m["criteria"].split(":")[3:5]) for m in cp}), "fixed_in": ends[0] if len(ends) == 1 else "",
                   "automatable": o.get("automatable"), "ssvc_date": (ss.get("timestamp") or "")[:10], "tags": ",".join(t for z in c.get("cveTags", []) for t in z["tags"])}
        del V; __import__("os").remove(p)

@source("cisa-kev", "cybersecurity", "US Cybersecurity and Infrastructure Security Agency", "CC0 1.0", "https://github.com/cisagov/kev-data/blob/main/LICENSE", "https://www.cisa.gov/known-exploited-vulnerabilities-catalog", "Read from the agency's own copy on GitHub.")
def _(get):
    d = get.json("https://raw.githubusercontent.com/cisagov/kev-data/main/known_exploited_vulnerabilities.json")
    for v in d["vulnerabilities"]: yield {"id": v["cveID"], "added": v["dateAdded"], "vendor": v["vendorProject"], "product": v["product"], "ransomware": v["knownRansomwareCampaignUse"], "catalog": d["dateReleased"][:10]}

@source("github-advisory-database", "cybersecurity", "GitHub", "CC BY 4.0", "https://github.com/github/advisory-database/blob/main/LICENSE.md", "https://github.com/advisories", "Reviewed advisories only.")
def _(get):
    for p, b in repo(get, "https://github.com/github/advisory-database.git", "advisories/github-reviewed", r"\.json$"):
        d = json.loads(b); A = []
        for a in d.get("affected", []):
            for r in a.get("ranges", []):
                e = {k: v for z in r["events"] for k, v in z.items()}; A.append({"eco": a["package"]["ecosystem"], "name": a["package"]["name"], "introduced": e.get("introduced", ""), "fixed": e.get("fixed", ""), "last": e.get("last_affected", "")})
        s = d.get("database_specific", {})
        yield {"id": d["id"], "cve": next((x for x in d.get("aliases", []) if x.startswith("CVE-")), ""), "published": d["published"][:10], "withdrawn": (d.get("withdrawn") or "")[:10], "summary": d.get("summary") or "", "details": (d.get("details") or "")[:12000], "severity": s.get("severity") or "", "cwe": ",".join(s.get("cwe_ids") or []), "affected": json.dumps(A)}

@source("red-hat-security-data", "cybersecurity", "Red Hat Product Security", "CC BY 4.0", "https://access.redhat.com/security/data", "https://access.redhat.com/security/data", "The Security Data API's list of CVEs, one page every 10 seconds as robots.txt asks.")
def _(get):
    get.pause = 10
    for i in range(1, 60):
        d = get.json("https://access.redhat.com/hydra/rest/securitydata/cve.json?after=2014-01-01&per_page=5000&page=%d" % i, timeout=300)
        for x in d: yield {"id": x["CVE"], "severity": x["severity"], "public": (x["public_date"] or "")[:10], "title": x["bugzilla_description"] or "", "advisories": ",".join(x["advisories"] or []), "packages": ",".join((x["affected_packages"] or [])[:5]), "cwe": x["CWE"] or ""}
        if len(d) < 5000: break

@source("mitre-attack", "cybersecurity", "The MITRE Corporation", "MITRE ATT&CK licence: free to reproduce, also commercially, with MITRE's copyright notice", "https://attack.mitre.org/resources/legal-and-branding/terms-of-use/", "https://attack.mitre.org/", "© The MITRE Corporation. Reproduced and distributed with the permission of The MITRE Corporation.")
def _(get):
    for k in ("enterprise", "mobile", "ics"):
        O = get.json("https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/%s-attack/%s-attack.json" % (k, k))["objects"]; T = {}; N = {}
        ok = lambda o: not o.get("revoked") and not o.get("x_mitre_deprecated")
        for o in O:
            if o["type"] == "attack-pattern" and ok(o): T[o["id"]] = o
            if o["type"] in ("malware", "tool", "intrusion-set", "campaign", "course-of-action") and ok(o): N[o["id"]] = o
        ext = lambda o: next(r["external_id"] for r in o["external_references"] if r["source_name"].startswith("mitre"))
        for o in T.values(): yield {"kind": "technique", "matrix": k, "technique": ext(o), "name": o["name"], "tactics": ",".join(p["phase_name"] for p in o.get("kill_chain_phases", [])), "actor": "", "actor_type": "", "text": (o.get("description") or "")[:3000], "date": o["modified"][:10], "parent": bool(o.get("x_mitre_is_subtechnique"))}
        for o in O:
            if o["type"] == "relationship" and ok(o) and o["target_ref"] in T and o["source_ref"] in N and o["relationship_type"] in ("uses", "mitigates"):
                t, a = T[o["target_ref"]], N[o["source_ref"]]; yield {"kind": o["relationship_type"], "matrix": k, "technique": ext(t), "name": t["name"], "tactics": ",".join(p["phase_name"] for p in t.get("kill_chain_phases", [])), "actor": a["name"], "actor_type": a["type"], "text": o.get("description") or "", "date": o["created"][:10], "parent": bool(t.get("x_mitre_is_subtechnique"))}

@source("splunk-security-content", "cybersecurity", "Splunk Threat Research Team", "Apache-2.0", "https://github.com/splunk/security_content/blob/develop/LICENSE", "https://research.splunk.com/", "Descriptions and technique tags of the detection rules; authors' names are not kept.")
def _(get):
    for p, b in repo(get, "https://github.com/splunk/security_content.git", "detections", r"\.yml$"):
        t = b.decode("utf-8", "replace"); one = lambda k: (re.search(r"(?m)^%s:\s*(.*(?:\n[ \t]+.*)*)" % k, t) or [0, ""])[1].strip().strip("'\"|")
        m = re.search(r"(?m)^\s*mitre_attack_id:\s*\n((?:\s*-\s*T[\d.]+\s*\n)+)", t)
        yield {"path": p, "id": one("id"), "name": one("name"), "status": one("status"), "kind": one("type"), "date": one("modification_date") or one("date"), "text": re.sub(r"\s+", " ", one("description")), "techniques": ",".join(re.findall(r"T[\d.]+", m.group(1))) if m else ""}

@source("nist-sp800-53", "cybersecurity", "US National Institute of Standards and Technology", "US public domain, CC0 1.0", "https://github.com/usnistgov/oscal-content/blob/main/LICENSE.md", "https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final", "SP 800-53 revision 5 and the assessment objectives of SP 800-53A, as published in OSCAL.")
def _(get):
    C = get.json("https://raw.githubusercontent.com/usnistgov/oscal-content/main/nist.gov/SP800-53/rev5/json/NIST_SP-800-53_rev5_catalog.json")["catalog"]
    def walk(parts):
        for p in parts: yield p; yield from walk(p.get("parts", []))
    def ctl(c, fam):
        P = {p["id"]: {"control-origination": ""}.get(p["id"]) or "; ".join(p.get("select", {}).get("choice", [])) or p.get("label", "") for p in c.get("params", [])}
        fill = lambda s: re.sub(r"\{\{ insert: param, ([\w.-]+) \}\}", lambda m: "[%s]" % (P.get(m.group(1)) or "organization-defined value"), s)
        lab = next((p["value"] for p in c.get("props", []) if p["name"] == "label" and "class" not in p), c["id"].upper())
        if not any(p["name"] == "status" and p["value"] == "withdrawn" for p in c.get("props", [])):
            for p in walk(c.get("parts", [])):
                if p.get("prose"): yield {"control": lab, "title": c["title"], "family": fam, "part": p["name"], "part_id": p.get("id", ""), "text": fill(fill(p["prose"]))}
        for d in c.get("controls", []): yield from ctl(d, fam)
    for g in C["groups"]:
        for c in g["controls"]: yield from ctl(c, g["title"])

@source("disa-stig-library", "cybersecurity", "US Defense Information Systems Agency", "US government work, published without restriction", "https://www.cyber.mil/stigs/", "https://www.cyber.mil/stigs/downloads/", "Security Technical Implementation Guides, library of October 2026.")
def _(get):
    z = zipfile.ZipFile(get.file("https://dl.dod.cyber.mil/wp-content/uploads/stigs/zip/U_SRG-STIG_Library_October_2026.zip", "stig.zip")); X = lambda t, a: html.unescape((re.search(r"(?s)<%s(?:\s[^>]*)?>(.*?)</%s>" % (a, a), t) or [0, ""])[1])
    for a in sorted(n for n in z.namelist() if n.lower().endswith(".zip")):
        try: y = zipfile.ZipFile(io.BytesIO(z.read(a)))
        except zipfile.BadZipFile: continue
        for m in sorted(n for n in y.namelist() if n.lower().endswith("xccdf.xml")):
            t = y.read(m).decode("utf-8", "replace"); title = X(t, "title"); dt = (re.search(r'<status date="([\d-]+)"', t) or [0, ""])[1]
            for g in re.findall(r"(?s)<Group .*?</Group>", t):
                r = g[g.find("<Rule "):]; yield {"stig": title, "file": a, "released": dt, "group": re.search(r'<Group id="([^"]+)"', g).group(1), "rule": re.search(r'<Rule id="([^"]+)"', r).group(1), "severity": (re.search(r'severity="(\w+)"', r) or [0, ""])[1], "srg": X(g, "title"), "title": X(r, "title"), "discussion": X(html.unescape(X(r, "description")), "VulnDiscussion"), "fix": X(r, "fixtext"), "check": X(r, "check-content")}

GENERIC = set("health healthcare care center centers medical hospital hospitals clinic group services service system systems county state university department insurance company plan community associates family physicians dental surgery regional memorial home network inc corporation behavioral pharmacy management of the and for".split())
@source("hhs-breach-portal", "cybersecurity", "US Department of Health and Human Services, Office for Civil Rights", "US government work, public domain", "https://www.hhs.gov/web/policies-and-standards/hhs-web-policies/index.html", "https://ocrportal.hhs.gov/ocr/breach/breach_report.jsf", "The CSV export of the portal's open and archived lists.")
def _(get):
    B = "https://ocrportal.hhs.gov/ocr/breach/"; o = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar())); o.addheaders = [("User-Agent", AGENT)]; get.urls.append(B + "breach_report.jsf"); T = lambda r: r.read().decode("utf-8", "replace")
    vs = lambda t: re.search(r'name="javax.faces.ViewState"[^>]*value="([^"]*)"', t).group(1); CSV = lambda t: re.search(r"\{'(ocrForm:j_idt\d+)':'\1'\},''\);return false\"><img[^>]*alt=\"CSV\"", t).group(1)
    def post(f, h={}):
        b = "----form7d3f9a"; d = "".join('--%s\r\nContent-Disposition: form-data; name="%s"\r\n\r\n%s\r\n' % (b, k, v) for k, v in f.items()) + "--%s--\r\n" % b
        time.sleep(1); return o.open(urllib.request.Request(B + "breach_report_hip.jsf", d.encode(), {"Content-Type": "multipart/form-data; boundary=" + b, **h}), timeout=300)
    t = T(o.open(B + "breach_frontpage.jsf", timeout=60)); link = re.search(r"'(ocrForm:j_idt\d+)':'\1'\},''\);return false\">View HIPAA Breach Reports", t).group(1)
    u = T(o.open(B + "breach_frontpage.jsf", urllib.parse.urlencode({"ocrForm": "ocrForm", link: link, "javax.faces.ViewState": vs(t)}).encode(), timeout=60)); tab = re.search(r'href="#(ocrForm:j_idt\d+):archiveTab"', u).group(1)
    now = T(post({"ocrForm": "ocrForm", CSV(u): CSV(u), "javax.faces.ViewState": vs(u)}))
    x = T(post({"javax.faces.partial.ajax": "true", "javax.faces.source": tab, "javax.faces.partial.execute": tab, "javax.faces.partial.render": "ocrForm:breachReports ocrForm:results", "javax.faces.behavior.event": "tabChange", "javax.faces.partial.event": "tabChange", tab + "_contentLoad": "true", tab + "_newTab": tab + ":archiveTab", tab + "_tabindex": "1", "ocrForm": "ocrForm", "javax.faces.ViewState": vs(u)}, {"Faces-Request": "partial/ajax", "X-Requested-With": "XMLHttpRequest"}))
    old = T(post({"ocrForm": "ocrForm", CSV(x): CSV(x), "javax.faces.ViewState": vs(u)}))
    for k, t in (("open", now), ("archive", old)):
        for r in list(csv.reader(io.StringIO(t)))[1:]:
            if len(r) != 9: continue
            e, st, et, ppl, sub, kind, loc, ba, x = [z.strip() for z in r]; x = re.sub(r"\s+", " ", x); m = re.match(r".{0,260}?\breport(?:ed|s) that\b", x)      # some practices carry their owner's name: the opening that names the organisation goes, and any text that still names it
            x = "The organization reported that" + x[m.end():] if m else ""; w = [z for z in re.findall(r"[A-Za-z]{4,}", e) if z.lower() not in GENERIC]
            if any(re.search(r"\b%s\b" % z, x) for z in w): x = ""
            yield {"entity": "%012x" % h("hhs", e.lower()), "entity_type": et, "people": ppl, "submitted": sub, "kind": kind, "location": loc, "associate": ba, "text": x, "list": k}

@source("mitre-cwe", "cybersecurity", "The MITRE Corporation", "CWE terms of use: free to reproduce, also commercially, with MITRE's copyright notice", "https://cwe.mitre.org/about/termsofuse.html", "https://cwe.mitre.org/", "© The MITRE Corporation.")
def _(get):
    z = zipfile.ZipFile(get.file("https://cwe.mitre.org/data/xml/cwec_latest.xml.zip")); t = z.read(z.namelist()[0]).decode("utf-8", "replace")
    for m in re.finditer(r'(?s)<Weakness ID="(\d+)" Name="([^"]+)" Abstraction="(\w+)"[^>]*Status="(\w+)".*?<Description>(.*?)</Description>', t): yield {"cwe": "CWE-" + m.group(1), "name": html.unescape(m.group(2)), "level": m.group(3), "status": m.group(4), "text": clean(m.group(5))}

# ------------------------------------------------------------------ vulnerability triage
CVE = lambda i: "https://nvd.nist.gov/vuln/detail/" + i
NVD = "select n.* replace(published::varchar as published, ssvc_date::varchar as ssvc_date) from {nvd-cve} n where length(text) between 60 and 1800 and tags not like '%disputed%' "
MAIL = re.compile(r"(?:[\w.%+-]+|\[?\w+\]?)@(?!(?:openssh|libssh|example)\.|[\w.-]*\.example\b)[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}\b")
def clean(s, n=None, whole=clean): return whole(MAIL.sub("[email]", str(s or "")), n)      # addresses of reporters and developers go; ssh algorithm names stay
def grp(x): return "%s:%s:%s" % (x["vendor"] or x["assigner"], x["product"], x["published"][:4]) if x["vendor"] else "%s:%s" % (x["assigner"], x["published"][:7])
def capped(X, n):
    """At most n rows per split group, so that one browser or kernel does not fill a split."""
    c = Counter()
    for x in X:
        c[grp(x)] += 1
        if c[grp(x)] <= n: yield x
def body(x, n=1500): return clean(re.sub(re.escape(x["id"]), "this flaw", x["text"]), n)

SEV = {"0": "Low (0.1 to 3.9)", "1": "Medium (4.0 to 6.9)", "2": "High (7.0 to 8.9)", "3": "Critical (9.0 to 10.0)"}
@family("flaw_severity", "vuln-triage", "score", "publisher_field", "classify", "Which CVSS version 3 severity did the National Vulnerability Database give this flaw?", SEV,
        "The base severity that the National Vulnerability Database's own analysts recorded for the CVE. Scores by vendors are not used. The score and its parts are withheld.", ["nvd-cve"], decision="Set the priority of a newly published flaw")
def _():
    K = {"LOW": "0", "MEDIUM": "1", "HIGH": "2", "CRITICAL": "3"}
    for x in rows(NVD + "and nvd_severity in ('LOW','MEDIUM','HIGH','CRITICAL') order by md5(id) limit 90000"):
        if re.search(r"(?i)\bCVSS|base score|severity|\bcritical\b", x["text"]): continue
        yield Cand(grp(x), body(x), K[x["nvd_severity"]], None, x["id"], CVE(x["id"]), {"severity": x["nvd_severity"], "score": x["nvd_score"], "vector": x["nvd_vector"]}, x["id"], x["published"])

CWE = {"CWE-79": "Cross-site scripting: input ends up as script in a web page", "CWE-89": "SQL injection", "CWE-78": "Operating system command injection", "CWE-94": "Code injection: input is run as program code", "CWE-22": "Path traversal out of the permitted folder", "CWE-352": "Cross-site request forgery", "CWE-434": "Upload of files of a dangerous type", "CWE-502": "Deserialization of untrusted data", "CWE-918": "Server-side request forgery", "CWE-611": "XML external entity reference", "CWE-601": "Redirect to an untrusted site", "CWE-1321": "Prototype pollution",
       "CWE-787": "Memory write out of bounds", "CWE-125": "Memory read out of bounds", "CWE-416": "Use after free", "CWE-415": "Double free", "CWE-476": "Null pointer dereference", "CWE-190": "Integer overflow or wraparound", "CWE-401": "Memory leak: memory is not released", "CWE-908": "Use of an uninitialized resource", "CWE-843": "Type confusion", "CWE-369": "Division by zero", "CWE-617": "Reachable assertion", "CWE-835": "Infinite loop", "CWE-674": "Uncontrolled recursion", "CWE-770": "Resources allocated without a limit", "CWE-1333": "Inefficient regular expression", "CWE-362": "Race condition",
       "CWE-862": "Missing authorization check", "CWE-306": "Missing authentication for a critical function", "CWE-798": "Hard-coded credentials", "CWE-295": "Improper certificate validation", "CWE-347": "Improper verification of a cryptographic signature", "CWE-327": "Broken or risky cryptographic algorithm", "CWE-319": "Sensitive data sent in clear text", "CWE-312": "Sensitive data stored in clear text", "CWE-532": "Sensitive data written to a log file", "CWE-203": "Observable difference in behavior or timing", "CWE-427": "Uncontrolled search path (such as DLL hijacking)", "CWE-59": "Link followed to the wrong file"}
OFFICIAL = {"CWE-79": "during web page generation", "CWE-89": "used in an sql command", "CWE-78": "used in an os command", "CWE-94": "control of generation of code", "CWE-22": "limitation of a pathname", "CWE-434": "unrestricted upload of file"}
@family("flaw_weakness_type", "vuln-triage", "choice", "publisher_field", "classify", "Which type of weakness is behind this flaw?", CWE,
        "The one weakness (CWE) that the National Vulnerability Database's own analysts recorded for the CVE. Only 40 types that do not contain each other are used, and texts that quote the type's official name or number are left out.", ["nvd-cve"], decision="Tag a flaw with its weakness type")
def _():
    for x in rows(NVD + "and nvd_cwe in (%s) order by md5(id)" % ",".join("'%s'" % k for k in CWE)):
        if "CWE-" in x["text"] or OFFICIAL.get(x["nvd_cwe"], "~") in x["text"].lower(): continue
        yield Cand(grp(x), body(x), x["nvd_cwe"], None, x["id"], CVE(x["id"]), {"cwe": x["nvd_cwe"]}, x["id"], x["published"])

@family("flaw_access_needed", "vuln-triage", "choice", "publisher_field", "classify", "What access must an attacker already have on the vulnerable system to use this flaw?",
        {"none": "None: no account or login is needed", "low": "An ordinary user account or basic privileges", "high": "Administrator or similarly high privileges"},
        "The 'privileges required' part of the CVSS 3 vector that the National Vulnerability Database's own analysts recorded.", ["nvd-cve"], decision="Judge who could use a flaw before deciding how fast to patch")
def _():
    for x in rows(NVD + "and nvd_vector is not null order by md5(id) limit 120000"):
        yield Cand(grp(x), body(x), {"N": "none", "L": "low", "H": "high"}[re.search(r"/PR:(.)", x["nvd_vector"]).group(1)], None, x["id"], CVE(x["id"]), {"vector": x["nvd_vector"]}, x["id"], x["published"])

@family("flaw_attack_automatable", "vuln-triage", "noul", "publisher_field", "classify", "Could attackers reliably automate the use of this flaw against many targets, from finding them to exploiting them?",
        {"yes": "Yes: all early steps of an attack can be automated", "no": "No: at least one step cannot be reliably automated"},
        "The 'automatable' decision point that CISA recorded for the CVE in its SSVC triage. Read from the copy in the National Vulnerability Database.", ["nvd-cve"], balance=1.0, decision="Decide which flaws to patch out of the normal cycle")
def _():
    for x in rows(NVD + "and automatable in ('yes','no') order by md5(id) limit 110000"):
        yield Cand(grp(x), body(x), x["automatable"], None, x["id"], CVE(x["id"]), {"automatable": x["automatable"], "assessed": x["ssvc_date"]}, x["id"], x["ssvc_date"])

WILD = re.compile(r"(?i)in the wild|actively exploit|been exploited|exploited in|known exploit|as exploited|zero.day")
@family("flaw_exploited_later", "vuln-triage", "noul", "later_record", "forecast", "Was this flaw later added to CISA's catalog of vulnerabilities known to be exploited?", {"yes": "Yes, it was listed as exploited", "no": "No, it was not listed"},
        "Presence in CISA's Known Exploited Vulnerabilities catalog of 29 December 2026, with a listing date after the CVE was published. The other flaws come from the same vendors and years and are at least a year old. Texts that already speak of exploitation are left out.", ["nvd-cve", "cisa-kev"], balance=1.5,
        natural={"yes": .0052, "no": .9948}, decision="Predict which published flaws attackers will use")
def _():
    q = "select n.* replace(n.published::varchar as published),k.added,k.catalog from {nvd-cve} n left join {cisa-kev} k using(id) where length(n.text)>=60 and n.nvd_vector is not null and n.vendor<>''"; V = Counter()
    X = list(rows(q + " and k.added is not null and k.added::date>n.published::date"))
    for x in X: V[(x["vendor"], x["published"][:4])] += 1
    st = lambda x: "Published: %s\nVendor and product: %s %s\nCVSS vector: %s\n%s" % (x["published"][:7], x["vendor"].replace("_", " "), x["product"].replace("_", " "), x["nvd_vector"], body(x, 1100))
    for x in X:
        if not WILD.search(x["text"]): yield Cand(grp(x), st(x), "yes", None, x["id"], CVE(x["id"]), {"added_to_catalog": str(x["added"])}, x["id"], str(x["added"]))
    got = Counter()
    for x in rows(q + " and k.added is null and n.published::date<'2025-12-29' order by md5(n.id)"):
        k = (x["vendor"], x["published"][:4])
        if got[k] < 3 * V[k] and not WILD.search(x["text"]): got[k] += 1; yield Cand(grp(x), st(x), "no", None, x["id"], CVE(x["id"]), {"in_catalog_of": "2026-12-29", "listed": False}, x["id"], x["published"])

def cvss(v):
    """CVSS 3.0/3.1 base score from a vector. Agrees with all 431,364 scores printed in the source rows."""
    m = dict(p.split(":") for p in v.split("/")[1:]); C = m["S"] == "C"; I = {"H": .56, "L": .22, "N": 0}; s = 1 - (1 - I[m["C"]]) * (1 - I[m["I"]]) * (1 - I[m["A"]])
    i = 7.52 * (s - .029) - 3.25 * (s - .02) ** 15 if C else 6.42 * s; e = 8.22 * {"N": .85, "A": .62, "L": .55, "P": .2}[m["AV"]] * {"L": .77, "H": .44}[m["AC"]] * {"N": .85, "L": .68 if C else .62, "H": .5 if C else .27}[m["PR"]] * {"N": .85, "R": .62}[m["UI"]]
    if i <= 0: return 0.0
    n = round(min(1.08 * (i + e) if C else i + e, 10) * 100000); return n / 100000 if n % 10000 == 0 else (n // 10000 + 1) / 10
@family("cvss_score_matches_vector", "vuln-triage", "noul", "injected_error", "compute",
        "Is the printed base score the right one for this CVSS 3.1 vector? Rule: ISS = 1 - (1-C)(1-I)(1-A), with High .56, Low .22, None 0. Impact = 6.42 x ISS if scope is unchanged (S:U), or 7.52 x (ISS-.029) - 3.25 x (ISS-.02)^15 if changed (S:C). Exploitability = 8.22 x AV x AC x PR x UI, with AV: N .85, A .62, L .55, P .2; AC: L .77, H .44; PR: N .85, L .62 (.68 if S:C), H .27 (.5 if S:C); UI: N .85, R .62. Score = Impact + Exploitability (times 1.08 if S:C), at most 10, rounded up to one decimal; 0 if Impact is 0.",
        YN, "The base score printed with the vector in the National Vulnerability Database, left as it is or replaced by code with the score of a vector that differs in one or two parts. The rule was checked against every printed score.", ["nvd-cve"], balance=1.0, numeric=True, decision="Check a severity score before it drives a deadline")
def _():
    O = {"AV": "NALP", "AC": "LH", "PR": "NLH", "UI": "NR", "S": "UC", "C": "HLN", "I": "HLN", "A": "HLN"}
    for x in rows("select v,min(s) s,min(id) id,count(*) n from (select nvd_vector v,nvd_score s,id from {nvd-cve} where nvd_vector is not null union all select cna_vector,cna_score,id from {nvd-cve} where cna_vector is not null) group by v order by v"):
        v = re.sub(r"^CVSS:3\.\d", "CVSS:3.1", x["v"]); v = "/".join(v.split("/")[:9])
        if x["s"] == 0: continue
        for k in range(2):
            r = rng("cvss", v, k); s = x["s"]
            for _ in range(60 if k else 0):
                w = v
                for a in r.sample(list(O), r.choice([1, 1, 2])): w = re.sub(r"/%s:." % a, "/%s:%s" % (a, r.choice(O[a])), w)
                if cvss(w) not in (x["s"], 0.0): s = cvss(w); break
            if k and s == x["s"]: continue
            yield Cand("cvss:" + v, "Vector: %s\nPrinted base score: %.1f" % (v, s), "no" if k else "yes", None, x["id"], CVE(x["id"]), {"published_score": x["s"], "shown_score": s, "records_with_this_vector": x["n"]})

# ------------------------------------------------------------------ dependency and vendor advisories
RHT = lambda i: "https://access.redhat.com/security/cve/" + i.lower()
RH = "select r.*,n.text,n.vendor,n.product,n.assigner,n.published::varchar as published from {red-hat-security-data} r join {nvd-cve} n using(id) where r.title<>'' and length(n.text) between 60 and 1800"
def rtitle(t): return clean(re.sub(r"^(.{2,40}?): (?=\1:)", "", re.sub(r"\(?CVE-\d+-\d+\)?|\((?:MFSA|CPU|JDK|Oracle)[^)]*\)|\bEMBARGOED\b", "", t), flags=re.I), 300)
@family("vendor_severity_rating", "software-advisories", "score", "publisher_field", "classify", "How severe did Red Hat rate this flaw for its own products?",
        {"0": "Low: hard to use, or little harm if used", "1": "Moderate: harder to use, but could cause some harm", "2": "Important: could easily harm confidentiality, integrity or availability", "3": "Critical: a remote attacker without a login could easily take over the system, and it could spread by itself"},
        "The impact rating that Red Hat Product Security gave the CVE. It can differ from the CVSS severity.", ["red-hat-security-data", "nvd-cve"], decision="Plan updates by the vendor's own rating")
def _():
    for x in capped(rows(RH + " and r.severity is not null order by md5(id)"), 400):
        yield Cand(grp(x), "Red Hat's title: %s\nDescription: %s" % (rtitle(x["title"]), body(x, 1200)), {"low": "0", "moderate": "1", "important": "2", "critical": "3"}[x["severity"]], None, x["id"], RHT(x["id"]), {"severity": x["severity"]}, x["id"], str(x["public"]))

@family("vendor_fix_shipped", "software-advisories", "noul", "later_record", "forecast", "Did Red Hat later ship a security update for this flaw?", {"yes": "Yes, at least one security advisory with a fix", "no": "No update was shipped (the products were not affected, or the flaw was left open)"},
        "Whether Red Hat's security data lists a security advisory (RHSA) for the CVE on 30 December 2026. Only flaws made public between 2014 and June 2025 are used.", ["red-hat-security-data", "nvd-cve"], balance=1.0, decision="Decide whether to wait for a vendor update or to work around a flaw now")
def _():
    for x in capped(rows(RH + " and r.severity is not null and r.public between '2014-01-01' and '2025-06-30' order by md5(id)"), 60):
        a = sorted(re.findall(r"RHSA-\d{4}:\d+", x["advisories"])); yield Cand(grp(x), "Made public: %s\nRed Hat's rating: %s\nTitle: %s\nDescription: %s" % (str(x["public"])[:7], x["severity"], rtitle(x["title"]), body(x, 1000)), "yes" if a else "no", None, x["id"], RHT(x["id"]), {"advisories": a[:6]}, x["id"], a[0][5:9] if a else str(x["public"]))

@family("same_flaw_in_vendor_notice", "software-advisories", "choice", "publisher_field", "match", "Which of these vendor notices is about the flaw described?", None,
        "The CVE number that Red Hat's notice and the CVE description share. It is withheld. The other notices are about the same component.", ["red-hat-security-data", "nvd-cve"], decision="Match a scanner finding to the vendor's notice")
def _():
    C = defaultdict(list); X = [x for x in rows(RH + " order by md5(id)")]
    for x in X: x["t"] = rtitle(x["title"]); x["c"] = x["t"].split(":")[0].lower().strip(); C[x["c"]].append(x["t"])
    for x in capped(X, 300):
        r = rng("same", x["id"]); W = [t for t in C[x["c"]] if t.lower() != x["t"].lower()]
        if len(x["t"]) < 25 or len(W) < 8: continue
        k = set(re.findall(r"[a-z_0-9]{4,}", x["t"].lower())); W = sorted(r.sample(W, min(60, len(W))), key=lambda t: -len(k & set(re.findall(r"[a-z_0-9]{4,}", t.lower())))); w = []
        for t in W[:3] + r.sample(W[3:], min(3, len(W) - 3)):
            if t not in w and len(w) < 4: w.append(t)
        d = body(x, 1200)
        if x["t"].lower()[len(x["c"]) + 2:] in d.lower(): continue        # the notice repeats the description word for word
        o, l = lettered(r, x["t"], w); yield Cand(grp(x), d, l, o, x["id"], RHT(x["id"]), {"cve": x["id"], "title": x["t"]}, x["id"], str(x["public"]))

VER = re.compile(r"\d+\.\d+(?:\.\d+){0,2}")
key = lambda v: tuple((list(map(int, v.split("."))) + [0, 0, 0, 0])[:4])
ECO = {"npm": "npm", "PyPI": "PyPI", "Maven": "Maven", "Packagist": "Packagist (PHP)", "RubyGems": "RubyGems", "Go": "Go", "crates.io": "crates.io (Rust)", "NuGet": "NuGet"}
GHSA = "select * from {github-advisory-database} where withdrawn='' "
GH = lambda i: "https://github.com/advisories/" + i
@family("installed_version_affected", "software-advisories", "noul", "arithmetic", "compute", "Is the installed version affected, according to the version ranges in this advisory?", YN,
        "Code compared the installed version with the ranges in the GitHub advisory, number by number (2.10 is newer than 2.9). The installed version was drawn by code near the ends of the ranges.", ["github-advisory-database"], balance=1.0, numeric=True, decision="Decide whether a dependency has to be updated")
def _():
    for x in rows(GHSA + "order by id"):
        P = defaultdict(list)
        for a in json.loads(x["affected"]): P[(a["eco"], a["name"])].append(a)
        for (e, n), A in list(P.items())[:2]:
            if e not in ECO or any(a["last"] or not VER.fullmatch(a["fixed"]) or not (a["introduced"] == "0" or VER.fullmatch(a["introduced"])) for a in A): continue
            R = sorted({(a["introduced"], a["fixed"]) for a in A}, key=lambda z: key(z[0]) if z[0] != "0" else (0,)); r = rng("ver", x["id"], n); pool = []
            for lo, hi in R[:5]:
                for v in ([hi] if lo == "0" else [lo, hi]):
                    p = list(map(int, v.split("."))); pool.append(v)
                    for i in range(len(p)):
                        for d in (-1, 1, r.choice([2, 3, 7, 10])):
                            q = p[:]; q[i] += d
                            if d > 1 and i < len(p) - 1: q[i + 1:] = [r.randrange(0, 12) for _ in q[i + 1:]]
                            if min(q) >= 0: pool.append(".".join(map(str, q)))
            inn = lambda v: any((lo == "0" or key(v) >= key(lo)) and key(v) < key(hi) for lo, hi in R[:5]); pool = [v for v in dict.fromkeys(pool) if any(map(int, v.split(".")))]; Y = [v for v in pool if inn(v)]; N = [v for v in pool if not inn(v)]
            if len(R) > 5 or not Y or not N: continue
            v = r.choice(Y if r.random() < .5 else N)
            yield Cand("ghsa:" + n.lower(), "Advisory: %s\nPackage: %s (%s)\nAffected versions: %s\nInstalled version: %s" % (clean(x["summary"], 200), n, ECO[e], "; ".join("before %s" % hi if lo == "0" else "%s up to, but not including, %s" % (lo, hi) for lo, hi in R), v), "yes" if inn(v) else "no", None, x["id"] + n, GH(x["id"]), {"ranges": R, "installed": v}, x["cve"] or x["id"], str(x["published"]))

SAID = re.compile(r"(?i)\b(?:patch|fix|upgrad|updat|resolv|address|prior|before|up to|through|until|earlier|below|later|newer|bump|and above|starting)|[<>≤≥]")
NOT = "The advisory does not say"
def also_fixed(L):
    """Versions that the text may also name as a fix: any version after a word for fixing, or in the short lines under such a heading."""
    bad = set(); head = False
    for s in L:
        m = re.search(r"(?i)patch|\bfix|upgrad|updat|resolv|address", s)
        if m or (head and len(s) < 60): bad |= set(VER.findall(s[m.end():] if m else s))
        head = bool(m and not VER.search(s)) or (head and not m and len(s) < 60)
    return bad
@family("advisory_names_fixed_version", "software-advisories", "choice", "injected_error", "read", "Which version of the package does this advisory name as the one that fixes the flaw?", None,
        "The first fixed version in the advisory's structured record, which its text also names. In part of the items, code removed every sentence that names it or gives another version limit. The right answer is then that the advisory does not say. The removed sentences are kept as evidence.", ["github-advisory-database"], decision="Read the version to update to out of a security notice")
def _():
    for x in rows(GHSA + "and length(details) between 200 and 9000 order by id"):
        A = json.loads(x["affected"]); F = {a["fixed"] for a in A}
        if len(A) != 1 or not VER.fullmatch(A[0]["fixed"]): continue
        v = A[0]["fixed"]; t = clean(re.sub(r"(?s)```.*?```|<!--.*?-->|https?://\S+", " ", x["details"])); t = re.sub(r"[`*#]+", "", t); has = lambda s: re.search(r"(?<![\d.])v?%s(?!\d|\.\d)" % re.escape(v), s); L = [s for l in t.split("\n") for s in re.split(r"(?<=[a-z0-9)][.;])\s+(?=[A-Z])", l) if s.strip()]
        if not any(has(s) and re.search(r"(?i)patch|fix|upgrad|updat|before|prior", s) for s in L): continue
        r = rng("fixv", x["id"]); gone = []
        if r.random() < .11:
            gone = [s for s in L if has(s) or (VER.search(s) and SAID.search(s))]; L = [s for s in L if s not in gone]; s = x["summary"]
            if has(s) or VER.search(s): continue
        t = clean("\n".join(L), 1800)
        if len(t) < 150 or (gone and has(t)) or (not gone and not has(t)): continue
        p = list(map(int, v.split("."))); bad = also_fixed(L) - {v}; o = [m for m in dict.fromkeys(VER.findall(x["details"])) if m != v and m not in bad][:8]; r.shuffle(o); near = [".".join(map(str, p[:i] + [p[i] + d] + p[i + 1:])) for i in range(len(p)) for d in (-1, 1, 2) if p[i] + d >= 0]; r.shuffle(near)
        W = [w for w in dict.fromkeys(o[:2] + near) if w != v and w not in bad][:3] + [NOT]
        if not gone and not any(m in t for m in o[:2]): continue          # another version has to stand in the text, or a search for any number settles it
        if gone: O, l = lettered(r, NOT, [v] + W[:3])
        else: O, l = lettered(r, v, W)
        yield Cand("ghsa:" + A[0]["name"].lower(), "%s\nPackage: %s\n%s" % (clean(x["summary"], 200), A[0]["name"], t), l, O, x["id"], GH(x["id"]), {"fixed_version": v, "removed": [s[:300] for s in gone]}, x["cve"] or x["id"], str(x["published"]))

@family("advisory_is_duplicate", "software-advisories", "noul", "later_record", "match", "Are these two advisories about the same flaw?", {"yes": "Yes, the same flaw", "no": "No, two different flaws"},
        "GitHub later withdrew one advisory of the 'yes' pairs and named the other as the original. The 'no' pairs are two advisories for the same package that both still stand, with the closest titles. The titles are withheld, because duplicates often share them. At most 60 pairs per package.", ["github-advisory-database"], balance=1.5, natural={"yes": .03, "no": .97}, decision="Merge duplicate security reports")
def _():
    X = {x["id"]: x for x in rows("select * from {github-advisory-database} order by id")}; P = defaultdict(list); w = lambda s: set(re.findall(r"[a-z]{4,}", s.lower()))
    def tx(x):
        d = x["details"]; m = re.search(r"(?i)original (?:description|advisory)[^\n]*\n+", d); d = d[m.end():] if m else d; s = re.sub(r"(?i)^\W*(?:withdrawn|duplicate)(?: advisory)?\W*", "", x["summary"])
        return clean(re.sub(r"(?s)```.*?```|https?://\S+|GHSA(?:-\w{4}){3}|CVE-\d+-\d+|[`*#]+", " ", d), 750), clean(s, 200)
    for x in X.values():
        for n in {a["name"] for a in json.loads(x["affected"])}:
            if not x["withdrawn"]: P[n].append(x)
    def pair(r, a, b): a, b = r.sample([a, b], 2); (d1, s1), (d2, s2) = tx(a), tx(b); return "Advisory 1: %s\n\nAdvisory 2: %s" % (d1, d2)
    bad = re.compile(r"(?i)withdrawn|duplicate"); used = Counter()
    for x in X.values():
        m = re.search(r"uplicate of\W*(?:https\S*/)?(GHSA(?:-\w{4}){3})", x["details"]); y = X.get(m.group(1)) if m and x["withdrawn"] else None; n = next((a["name"] for a in json.loads(x["affected"])), "")
        if not y or y["withdrawn"] or tx(x)[0][:200] == tx(y)[0][:200]: continue
        s = pair(rng("dup", x["id"]), x, y)
        if bad.search(s): continue
        used[n] += 1
        if used[n] > 24: continue
        yield Cand("ghsa:" + n.lower(), s, "yes", None, x["id"], GH(x["id"]), {"withdrawn": str(x["withdrawn"]), "duplicate_of": y["id"]}, x["id"], str(x["withdrawn"]))
        r = rng("nodup", x["id"]); C = sorted((z for z in P[n] if z["id"] != y["id"]), key=lambda z: (-len(w(z["summary"]) & w(y["summary"])), z["id"]))
        for z in C[:2]:
            s = pair(r, y, z)
            if not bad.search(s) and not (y["cve"] and y["cve"] in z["details"]) and tx(z)[1].lower() != tx(y)[1].lower(): yield Cand("ghsa:" + n.lower(), s, "no", None, y["id"] + z["id"], GH(z["id"]), {"both_stand": [y["id"], z["id"]], "cves": [y["cve"], z["cve"]]}, z["id"], str(z["published"]))

SURE = {"CWE-79": r"cross.site scripting|\bXSS\b", "CWE-89": r"SQL injection", "CWE-352": r"cross.site request forgery|\bCSRF\b", "CWE-22": r"path traversal|directory traversal", "CWE-416": r"use.after.free", "CWE-190": r"integer overflow", "CWE-125": r"out.of.bounds read|over-?read", "CWE-787": r"out.of.bounds write", "CWE-918": r"server.side request forgery|\bSSRF\b", "CWE-502": r"deseriali[sz]ation", "CWE-476": r"null pointer", "CWE-78": r"command injection", "CWE-434": r"arbitrary file upload|unrestricted (?:file )?upload", "CWE-601": r"open redirect", "CWE-611": r"XML external entity|\bXXE\b"}
@family("inventory_entry_matches_flaw", "software-advisories", "noul", "injected_error", "verify", "Does every line of the tracker entry agree with the description of the flaw?", YN,
        "Product, weakness type, version limit and login need from the National Vulnerability Database's record, left as they are or changed by code in one recorded line. Only records whose text itself names the version limit and the weakness are used.", ["nvd-cve"], balance=1.0, decision="Check a vulnerability tracker entry against the original notice")
def _():
    X = []
    for x in rows(NVD + "and fixed_in<>'' and products=1 and nvd_vector is not null and nvd_cwe in (%s) order by md5(id)" % ",".join("'%s'" % k for k in SURE)):
        if VER.fullmatch(x["fixed_in"]) and re.search(r"(?i)(?:before|prior to|below)(?: version)? v?%s(?!\d|\.\d)" % re.escape(x["fixed_in"]), x["text"]) and re.search(SURE[x["nvd_cwe"]], x["text"], re.I) and re.sub(r"[^a-z0-9]", "", x["product"]) in re.sub(r"[^a-z0-9]", "", x["text"].lower()): X.append(x)
    pr = [x["product"] for x in X]
    for x in X:
        r = rng("inv", x["id"]); un = re.search(r"(?i)unauthenticated", x["text"]); au = re.search(r"(?i)(?<!un)authenticated (?:attacker|user|remote)", x["text"]); pv = re.search(r"/PR:(.)", x["nvd_vector"]).group(1)
        E = {"product": x["product"].replace("_", " ").replace("\\", ""), "type": CWE[x["nvd_cwe"]].split(":")[0], "version": x["fixed_in"]}
        if un and not au and pv == "N": E["login"] = "no"
        elif au and not un and pv in "LH": E["login"] = "yes"
        T = dict(E); c = None
        if r.random() < .5:
            c = r.choice([k for k in ("product", "type", "version", "version", "login") if k in E])
            if c == "type": E[c] = CWE[r.choice([k for k in SURE if k != x["nvd_cwe"] and not re.search(SURE[k], x["text"], re.I)])].split(":")[0]
            elif c == "login": E[c] = "yes" if E[c] == "no" else "no"
            elif c == "product":
                p = r.choice(pr).replace("_", " ").replace("\\", "")
                if re.sub(r"[^a-z0-9]", "", p) in re.sub(r"[^a-z0-9]", "", x["text"].lower()): continue
                E[c] = p
            else:
                p = list(map(int, x["fixed_in"].split("."))); i = r.randrange(len(p)); p[i] = max(0, p[i] + r.choice([-2, -1, 1, 2, 3])); E[c] = ".".join(map(str, p))
                if E[c] == x["fixed_in"] or E[c] in x["text"]: continue
        yield Cand(grp(x), "Description: %s\n\nTracker entry\nProduct: %s\nWeakness: %s\nVersions affected: before %s%s" % (body(x, 1300), E["product"], E["type"], E["version"], "\nAttacker needs a login: " + E["login"] if "login" in E else ""), "no" if c else "yes", None, x["id"], CVE(x["id"]), {"changed": c, "true": T.get(c) if c else None, "shown": E.get(c) if c else None}, x["id"], x["published"])

# ------------------------------------------------------------------ threat detection
def act(x):
    t = re.sub(r"\(Citation:[^)]*\)", "", x["text"]); t = re.sub(r"\[([^\]]+)\]\(https?://attack[^)]*\)", r"\1", t); t = re.sub(r"</?code>", "`", t)
    if x["actor"]: t = re.sub(r"\b%s\b(?:'s)?" % re.escape(x["actor"]), {"intrusion-set": "The group", "campaign": "The campaign"}.get(x["actor_type"], "The program"), t)
    t = re.sub(r"\b([Tt]he) The (program|group|campaign)", r"\1 \2", t); t = re.sub(r"(?<=[a-z,;] )The (?=program|group|campaign)", "the ", t)
    return clean(t, 1200)
WORD = lambda s: set(re.findall(r"[a-z]{4,}", s.lower()))
def hard(r, text, C, about, often, k=4):
    """k wrong options out of the names C: half share the most words with the text (by name and description), half are the most used ones. So neither a rare name nor a shared word gives the answer away."""
    w = WORD(text); C = sorted(set(C)); r.shuffle(C); near = sorted(C, key=lambda n: -len(w & about.get(n, set())) / (8 + len(about.get(n, ()))) ** .5)[:6]; r.shuffle(near); out = near[:k // 2]
    pop = [n for n in sorted(C, key=lambda n: -often.get(n, 0)) if n not in out][:10]; r.shuffle(pop); return out + pop[:k - len(out)]
def near_techniques(r, text, tactics, T, avoid):
    """Names of four techniques of the same tactic, none of them the parent, a child or a sibling of a tagged one."""
    root = {z.split(".")[0] for z in avoid}; own = {T["name"][z] for z in avoid if z in T["name"]}
    return hard(r, text, [n for k, n in T["name"].items() if k.split(".")[0] not in root and T["tactic"][k] & tactics and n not in own], T["about"], T["often"])
def techniques():
    O = {m: {"name": {}, "tactic": {}, "about": {}, "often": Counter()} for m in ("enterprise", "mobile", "ics")}
    for x in rows("select * from {mitre-attack} order by matrix,kind,technique,actor"):
        o = O[x["matrix"]]
        if x["kind"] == "technique": o["name"][x["technique"]] = x["name"]; o["tactic"][x["technique"]] = set(x["tactics"].split(",")); o["about"][x["name"]] = WORD(x["name"] + " " + x["text"][:600])
        if x["kind"] == "uses": o["often"][x["name"]] += 1
    return O
@family("attack_technique_of_act", "threat-detection", "choice", "publisher_field", "classify", "Which attack technique does this observed behavior show?", None,
        "The ATT&CK technique under which MITRE files this example. The other options serve the same tactic. Texts that contain the technique's name are left out.", ["mitre-attack"], decision="Tag observed attacker behavior with its technique")
def _():
    T = techniques()
    for x in rows("select * from {mitre-attack} where kind='uses' order by md5(text||technique)"):
        t = act(x); r = rng("att", x["technique"], x["actor"], x["matrix"])
        if len(t) < 45 or x["name"].lower() in t.lower(): continue
        w = near_techniques(r, t, set(x["tactics"].split(",")), T[x["matrix"]], [x["technique"]])
        if len(w) < 4: continue
        o, l = lettered(r, x["name"], w); yield Cand("att:" + x["actor"], t, l, o, "%s:%s" % (x["actor"], x["technique"]), "https://attack.mitre.org/techniques/%s/" % x["technique"].replace(".", "/"), {"technique": x["technique"], "name": x["name"], "example": x["actor"]}, "", str(x["date"]))

@family("detection_rule_technique", "threat-detection", "choice", "publisher_field", "classify", "Which attack technique is this detection rule meant to catch?", None,
        "The first ATT&CK technique that Splunk's threat research team tagged on its rule. The other options serve the same tactic and are not tagged on the rule.", ["splunk-security-content", "mitre-attack"], decision="Tag a detection rule with the technique it covers")
def _():
    T = techniques()["enterprise"]
    for x in rows("select * from {splunk-security-content} where techniques<>'' order by id"):
        K = [k for k in x["techniques"].split(",") if k in T["name"]]; t = clean(x["text"], 1300); r = rng("spl", x["id"])
        if not K or len(t) < 80 or T["name"][K[0]].lower() in t.lower(): continue
        w = near_techniques(r, x["name"] + " " + t, T["tactic"][K[0]], T, K)
        if len(w) < 4: continue
        o, l = lettered(r, T["name"][K[0]], w); yield Cand("spl:" + x["name"].lower(), "Rule: %s\n%s" % (x["name"], t), l, o, x["id"], "https://research.splunk.com/%s/%s/" % (x["path"].split("/")[1], x["id"]), {"techniques": K}, "", str(x["date"]))

@family("defense_for_technique", "threat-detection", "choice", "publisher_field", "match", "Under which defensive measure does this advice belong?", None,
        "The ATT&CK mitigation under which MITRE gives this advice for the technique. The other options are measures that MITRE does not list for that technique.", ["mitre-attack"], decision="Assign a hardening task to the right security program")
def _():
    X = [x for x in rows("select * from {mitre-attack} where kind='mitigates' order by md5(text||technique)")]; M = defaultdict(set); A = defaultdict(set); N = Counter(x["actor"] for x in X); D = defaultdict(set)
    for x in X: D[x["actor"]] |= WORD(x["actor"] + " " + x["text"])
    for x in X: M[(x["matrix"], x["technique"])].add(x["actor"]); A[x["matrix"]].add(x["actor"])
    for x in X:
        t = act({**x, "actor": ""}); r = rng("mit", x["technique"], x["actor"]); w = sorted(A[x["matrix"]] - M[(x["matrix"], x["technique"])])
        if len(t) < 50 or x["actor"].lower() in t.lower() or len(w) < 4: continue
        o, l = lettered(r, x["actor"], hard(r, t, w, D, N)); yield Cand("mit:" + x["technique"].split(".")[0], "Attack technique: %s\nAdvice: %s" % (x["name"], t), l, o, "%s:%s" % (x["technique"], x["actor"]), "https://attack.mitre.org/techniques/%s/" % x["technique"].replace(".", "/"), {"mitigation": x["actor"], "technique": x["technique"]}, "", str(x["date"]))

# ------------------------------------------------------------------ hardening and audits
STIG = "https://www.cyber.mil/stigs/downloads/"
def sgrp(x): return "stig:" + (x["srg"] if not x["srg"].endswith("000480") else x["srg"] + ":" + " ".join(re.findall(r"[a-z]+", x["title"].lower())[-4:]))
def disc(x, n): return clean(re.split(r"\n\s*Satisfies:", x["discussion"])[0], n)
@family("audit_finding_category", "hardening-audits", "score", "publisher_field", "classify", "Into which severity category does this requirement fall if a system fails it?",
        {"0": "Category III (low): weakens measures that protect the system", "1": "Category II (medium): could lead to a loss of confidentiality, availability or integrity", "2": "Category I (high): leads directly and at once to such a loss"},
        "The severity that the US Defense Information Systems Agency set for the requirement in its Security Technical Implementation Guide.", ["disa-stig-library"], balance=2.0, decision="Order audit findings by severity")
def _():
    for x in rows("select * from {disa-stig-library} where severity in ('low','medium','high') and length(discussion)>80 order by md5(rule)"):
        yield Cand(sgrp(x), "Requirement: %s\nWhy: %s" % (clean(x["title"], 400), disc(x, 1200)), {"low": "0", "medium": "1", "high": "2"}[x["severity"]], None, x["rule"], STIG, {"severity": x["severity"], "guide": x["stig"], "rule": x["rule"]}, "", str(x["released"] or ""))

@family("audit_finding_fix", "hardening-audits", "choice", "publisher_field", "match", "Which of these actions fixes a failure of this requirement?", None,
        "The fix text that the Defense Information Systems Agency gives for the requirement. The other options are fixes for other requirements in the same guide.", ["disa-stig-library"], decision="Attach the right remediation to an audit finding")
def _():
    G = defaultdict(list); cut = lambda s: clean(re.sub(r"\s*\n\s*", " ", s), 330)
    for x in rows("select * from {disa-stig-library} where length(fix) between 40 and 6000 order by rule"): x["f"] = cut(x["fix"]); G[x["stig"]].append(x)
    w = lambda s: set(re.findall(r"[a-z_]{4,}", s.lower()))
    for k in sorted(G):
        X = G[k]
        for x in X:
            r = rng("fix", x["rule"]); C = [y for y in X if y["f"][:120] != x["f"][:120] and y["title"] != x["title"]]
            if len(C) < 6: continue
            C = r.sample(C, min(40, len(C))); C.sort(key=lambda y: -len(w(y["title"]) & w(x["title"]))); W = list(dict.fromkeys(y["f"] for y in C))[:3]
            if len(W) < 3: continue
            o, l = lettered(r, x["f"], W); yield Cand(sgrp(x), "Requirement: %s\nWhy: %s" % (clean(x["title"], 400), disc(x, 500)), l, o, x["rule"], STIG, {"guide": x["stig"], "rule": x["rule"]}, "", str(x["released"] or ""))

LE, GE = "or less", "or greater"
def limits(c):
    """(setting, value, direction, zero allowed) when a check names exactly one numeric limit, else None."""
    a = re.findall(r"Value Name:\s*(\S+)", c); b = re.findall(r"(?m)^\s*Value(?: Data)?:\s*(?:0x[0-9a-fA-F]+ \((\d+)\)|(\d+))[ \t]*(\([^)\n]*\))?[ \t]*$", c)
    if len(a) == 1 and len(b) == 1:
        v, n = int(b[0][0] or b[0][1]), b[0][2].lower()
        if not n: return a[0], v, "", True
        if "or greater" in n and "less" not in n: return a[0], v, GE, True
        if "or less" in n: return a[0], v, LE, not re.search(r"not 0|excluding", n)
        return None
    m = re.findall(r"(?i)\bif (?:the )?(?:value (?:of|for) )?(?:the )?[\"“']([\w.\- ]{3,50})[\"”'](?: (?:value|setting|parameter|option|attribute))? is not (?:set to|configured to) (?:a value of )?[\"“']?(\d+)[\"”']?(?: (?:minutes|seconds|days|characters))?( or (?:less|fewer|lower|greater|more|higher))?", c)
    if len(m) == 1 and len(re.findall(r"(?i)this is a finding", c)) == 1:
        d = m[0][2].lower().strip(); return m[0][0], int(m[0][1]), "" if not d else LE if d.split()[1] in ("less", "fewer", "lower") else GE, not re.search(r"(?i)\bnot 0\b|[\"“']0[\"”']|excluding|zero", c)
@family("setting_passes_audit", "hardening-audits", "noul", "arithmetic", "verify", "Going by this audit check, is the observed setting a finding (a failure)?", {"yes": "Yes, it is a finding", "no": "No, the setting passes"},
        "Code compared the observed value with the limit in the Defense Information Systems Agency's check text. The observed value was drawn by code.", ["disa-stig-library"], balance=1.0, numeric=True, cap=8000, decision="Mark a configuration check as passed or failed")
def _():
    for x in rows("select * from {disa-stig-library} where length(\"check\") between 60 and 2200 order by rule"):
        z = limits(x["check"])       # an exact limit has one passing value, a range several
        if not z: continue
        n, v, d, zero = z; r = rng("set", x["rule"]); bad = lambda o: (o != v if not d else o > v or (o == 0 and not zero) if d == LE else o < v)
        P = {0, 1, 2} if v < 2 and not d else {v, v + 1, max(0, v - 1), v * 2, v // 2, v * 10, v // 10, 0, v + r.randrange(2, 9), max(0, v - r.randrange(2, 9))}; P -= {0} if d == LE and zero else set(); Y = sorted(o for o in P if bad(o)); N = sorted(o for o in P if not bad(o))      # a 0 where "15 or less" passes often means "never", and the check does not say
        for k, S in (("yes", Y), ("no", N)):
            for o in r.sample(S, min(6 if d else 2, len(S))):
                yield Cand(sgrp(x), "Requirement: %s\nCheck: %s\n\nObserved on the system: %s = %d" % (clean(x["title"], 300), clean(x["check"], 1700), n, o), k, None, "%s:%d" % (x["rule"], o), STIG, {"setting": n, "limit": v, "direction": d or "exactly", "observed": o, "guide": x["stig"]}, "", str(x["released"] or ""))

@family("control_behind_test", "hardening-audits", "choice", "publisher_field", "match", "Which security control does this assessment statement test?", None,
        "The control under which NIST SP 800-53A lists this assessment objective. The other options are controls of the same family.", ["nist-sp800-53"], decision="File audit evidence under the right control")
def _():
    X = [x for x in rows("select * from {nist-sp800-53} order by part_id")]; F = defaultdict(dict)
    for x in X: F[x["family"]][x["control"]] = x["title"]
    for x in X:
        if x["part"] not in ("assessment-objective", "item") or len(x["text"]) < 45: continue
        r = rng("ctl", x["part_id"], x["control"]); base = x["control"].split("(")[0]; name = x["title"]; C = [(c, t) for c, t in sorted(F[x["family"]].items()) if c != x["control"] and t != name and c.split("(")[0] != base]
        if len(C) < 4 or name.lower() in x["text"].lower(): continue
        w = set(re.findall(r"[a-z]{5,}", x["text"].lower())); r.shuffle(C); C.sort(key=lambda c: -len(w & set(re.findall(r"[a-z]{5,}", c[1].lower())))); C = C[:2] + r.sample(C[2:], min(2, len(C) - 2))
        o, l = lettered(r, name, [t for _, t in C]); yield Cand("nist:" + base, "Control family: %s\nStatement: %s" % (x["family"], clean(x["text"], 900)), l, o, x["part_id"], "https://csrc.nist.gov/projects/cprt/catalog#/cprt/framework/version/SP_800_53_5_1_1/home", {"control": x["control"], "part": x["part_id"]})

# ------------------------------------------------------------------ breach reports
OCR = "https://ocrportal.hhs.gov/ocr/breach/breach_report.jsf"
BR = "select * from {hhs-breach-portal} where length(text)>150 order by md5(text)"
def bdate(x): m, d, y = x["submitted"].split("/"); return "%s-%s-%s" % (y, m, d)
@family("breach_type", "breach-reports", "choice", "publisher_field", "classify", "Under which type is this health data breach recorded?",
        {"hack": "Hacking or IT incident", "unauthorized": "Unauthorized access or disclosure", "theft": "Theft", "loss": "Loss or improper disposal"},
        "The breach type on the record of the US Department of Health and Human Services. The text is the department's own summary, without the organization's name.", ["hhs-breach-portal"], balance=4.0, decision="Classify an incident for a breach notice")
def _():
    K = {"Hacking/IT Incident": "hack", "Unauthorized Access/Disclosure": "unauthorized", "Theft": "theft", "Loss": "loss", "Improper Disposal": "loss"}
    for i, x in enumerate(rows(BR)):
        if x["kind"] in K and not titled(x["text"]): yield Cand("hhs:" + x["entity"], clean(x["text"], 1500), K[x["kind"]], None, "%s:%s" % (x["entity"], x["submitted"]), OCR, {"type": x["kind"], "submitted": x["submitted"], "people": x["people"]}, "", bdate(x))

@family("breach_data_location", "breach-reports", "choice", "publisher_field", "classify", "Where was the breached information, according to the record?",
        {"server": "Network server", "email": "Email", "paper": "Paper or films", "laptop": "Laptop", "emr": "Electronic medical record", "desktop": "Desktop computer", "portable": "Other portable electronic device"},
        "The location field on the record of the US Department of Health and Human Services. Records with more than one location are left out.", ["hhs-breach-portal"], balance=6.0, decision="Record where exposed data was kept")
def _():
    K = {"Network Server": "server", "Email": "email", "Paper/Films": "paper", "Laptop": "laptop", "Electronic Medical Record": "emr", "Desktop Computer": "desktop", "Other Portable Electronic Device": "portable"}
    for x in rows(BR):
        if x["location"] in K and not titled(x["text"]): yield Cand("hhs:" + x["entity"], clean(x["text"], 1500), K[x["location"]], None, "%s:%s" % (x["entity"], x["submitted"]), OCR, {"location": x["location"], "submitted": x["submitted"]}, "", bdate(x))
