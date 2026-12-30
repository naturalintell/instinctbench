"""Sectors and the public sources behind them. python -m instinctbench.sources <sector | source key> ... fetches source rows into data/raw/.

A source is a function that yields rows (dicts), or returns a DuckDB query. Each fetch is recorded in instinctbench/sectors/<sector>.lock.json
(date, addresses, rows, SHA-256), so a reader can tell which copy of a live source the items were made from."""
import datetime, glob, gzip, hashlib, inspect, json, os, re, shutil, ssl, sys, time, urllib.error, urllib.request
from dataclasses import dataclass, field

RAW, TMP = "data/raw", "data/tmp"
MIN_FREE_GB = float(os.environ.get("INSTINCTBENCH_MIN_FREE_GB", 5)); MAX_RAW_MB = 300   # kept source rows per sector
AGENT = "public-data-client/1.0"      # says what it is: not a browser, and never a person's name or address
SECTORS, SOURCES = {}, {}

@dataclass
class Sector:
    id: str; name: str; naics: list; about: str; areas: dict
@dataclass
class Source:
    key: str; sector: str; publisher: str; licence: str; licence_url: str; home: str; fn: object = None; note: str = ""; urls: list = field(default_factory=list)

def sector(id, name, naics, about, areas):
    """areas: {area id: name}. An area id is used by families as their `vertical` and must be unique across sectors."""
    assert id not in SECTORS and re.fullmatch(r"[a-z-]+", id), id
    for s in SECTORS.values(): assert not set(s.areas) & set(areas), "area used twice: %s" % (set(s.areas) & set(areas))
    SECTORS[id] = Sector(id, name, naics, about, areas); return SECTORS[id]

def source(key, sector, publisher, licence, licence_url, home, note=""):
    assert key not in SOURCES and re.fullmatch(r"[a-z0-9-]+", key), key; assert sector in SECTORS, sector
    def deco(fn): SOURCES[key] = Source(key, sector, publisher, licence, licence_url, home, fn, note); return fn
    return deco

def sector_of(area):
    """Finance is every area of the first release that no other sector has taken over."""
    from .names import AREAS
    for s in SECTORS.values():
        if area in s.areas: return s.id
    if area in AREAS: return "finance"
    raise KeyError("no sector has the area %r" % area)
def area_name(area):
    from .names import AREAS
    return next((s.areas[area] for s in SECTORS.values() if area in s.areas), None) or AREAS[area]
def licences():
    """{source: [publisher, licence, address of the terms]} for finance and every sector."""
    return {**json.load(open(os.path.join(os.path.dirname(__file__), "licences.json"))), **{s.key: [s.publisher, s.licence, s.licence_url] for s in SOURCES.values()}}

def _facts(kind, sid): return ("data/%s.json" % kind) if sid == "finance" else os.path.join(os.path.dirname(__file__), "sectors", "%s.%s.json" % (sid.replace("-", "_"), kind))
def facts(kind):
    """kind: build_stats or baselines. {family: record} over finance and every sector; each sector keeps its own file, so branches do not collide."""
    out = {}
    for s in ["finance", *SECTORS]:
        if os.path.exists(_facts(kind, s)): out.update(json.load(open(_facts(kind, s))))
    return out
def save_facts(kind, new):
    from .core import FAMILIES
    by = {}
    for f, v in new.items(): by.setdefault(sector_of(FAMILIES[f].vertical), {})[f] = v
    for s, v in by.items():
        p = _facts(kind, s); old = json.load(open(p)) if os.path.exists(p) else {}; live = {k: x for k, x in {**old, **v}.items() if s == "finance" or k in FAMILIES}; json.dump(live, open(p, "w"), indent=1)

def room():
    g = shutil.disk_usage(".").free / 1e9
    if g < MIN_FREE_GB: raise SystemExit("only %.1f GB of disk left, and fetching stops at %.0f GB. Delete data/tmp and raw files you no longer need." % (g, MIN_FREE_GB))

class _Redirect(urllib.request.HTTPRedirectHandler):
    """Open data portals redirect to signed storage addresses with an explicit :443, which urllib would repeat in the Host header and so break the signature."""
    def redirect_request(self, req, fp, code, msg, headers, newurl): return super().redirect_request(req, fp, code, msg, headers, re.sub(r"^(https://[^/:]+):443(?=/)", r"\1", newurl))
def _tls():
    """The system's certificates plus those of certifi (which httpx brings): the system list alone can lack the root of some open data portals."""
    c = ssl.create_default_context()
    try: import certifi; c.load_verify_locations(certifi.where())
    except ImportError: pass
    return c
OPENER = urllib.request.build_opener(_Redirect, urllib.request.HTTPSHandler(context=_tls()))

class Get:
    """Polite downloads for one source. Files are kept in data/tmp/<key>/ until the source is written."""
    def __init__(self, key, pause=.2): self.key, self.pause, self.dir, self.urls, self.last = key, pause, "%s/%s" % (TMP, key), [], 0.0
    def open(self, url, data=None, headers=None, tries=5, timeout=120):
        room(); self.urls.append(url)
        for i in range(tries):
            time.sleep(max(0, self.pause - (time.time() - self.last))); self.last = time.time()
            try: return OPENER.open(urllib.request.Request(url, data=data, headers={"User-Agent": AGENT, **(headers or {})}), timeout=timeout)
            except urllib.error.HTTPError as e:
                if e.code not in (408, 425, 429, 500, 502, 503, 504) or i == tries - 1: raise
                w = e.headers.get("Retry-After", ""); time.sleep(min(120, float(w)) if w.isdigit() else 3 * 2 ** i)
            except (urllib.error.URLError, TimeoutError, ConnectionError):
                if i == tries - 1: raise
                time.sleep(3 * 2 ** i)
    def body(self, url, **kw):
        r = self.open(url, **kw); b = r.read()      # some servers send gzip although we did not ask for it
        return gzip.decompress(b) if r.headers.get("Content-Encoding", "").lower() == "gzip" and b[:2] == b"\x1f\x8b" else b
    def text(self, url, **kw): return self.body(url, **kw).decode("utf-8", "replace")
    def json(self, url, **kw): return json.loads(self.body(url, **kw))
    def file(self, url, name=None, max_mb=600, **kw):
        """Download to disk -> path. Stops at max_mb: ask for a smaller extract, a year, or a column filter instead."""
        os.makedirs(self.dir, exist_ok=True); p = "%s/%s" % (self.dir, re.sub(r"[^\w.-]", "_", name or url.split("?")[0].rstrip("/").split("/")[-1])[-120:])
        if os.path.exists(p): self.urls.append(url); return p
        n = 0
        with self.open(url, **kw) as r, open(p + ".part", "wb") as f:
            while b := r.read(1 << 20):
                n += len(b); f.write(b)
                if n > max_mb * 1e6: f.close(); os.remove(p + ".part"); raise ValueError("%s is larger than %d MB" % (url, max_mb))
                if n % (64 << 20) < (1 << 20): room()
        os.rename(p + ".part", p); return p

def recipe(s):
    """A short hash of the function that makes a source, so that rows made by an older version of it are noticed."""
    return hashlib.sha256(inspect.getsource(s.fn).encode()).hexdigest()[:12]
def fetch(key):
    import duckdb
    s = SOURCES[key]; out = "%s/%s.parquet" % (RAW, key); os.makedirs(RAW, exist_ok=True)
    if os.path.exists(out):
        p = os.path.join(os.path.dirname(__file__), "sectors", s.sector.replace("-", "_") + ".lock.json"); was = (json.load(open(p)) if os.path.exists(p) else {}).get(key, {}).get("recipe")
        return "have" if was in (None, recipe(s)) else "have, but its code has changed since: delete %s and fetch it again if the rows should change" % out
    room(); t = time.time(); g = Get(key); c = duckdb.connect(); c.execute("set enable_progress_bar=false; set threads=3; set memory_limit='4GB'"); r = s.fn(g); part = "%s.%d.part" % (out, os.getpid())
    if isinstance(r, str): c.execute("copy (%s) to '%s' (format parquet, compression zstd)" % (r, part))
    else:
        os.makedirs(TMP, exist_ok=True); j = "%s/%s.%d.rows.jsonl" % (TMP, key, os.getpid()); n = 0      # one file per process: two runs of one source must not write into each other
        with open(j, "w") as f:
            for x in r:
                f.write(json.dumps(x, ensure_ascii=False, default=str) + "\n"); n += 1
                if n % 20000 == 0: room()
        if not n: raise ValueError("no rows")
        c.execute("copy (select * from read_json('%s', format='newline_delimited', sample_size=-1, maximum_object_size=50000000)) to '%s' (format parquet, compression zstd)" % (j, part)); os.remove(j)
    os.rename(part, out); shutil.rmtree(g.dir, ignore_errors=True)
    n = duckdb.execute("select count(*) from '%s'" % out).fetchone()[0]; p = os.path.join(os.path.dirname(__file__), "sectors", s.sector.replace("-", "_") + ".lock.json"); L = json.load(open(p)) if os.path.exists(p) else {}
    u = list(dict.fromkeys(g.urls)); L[key] = {"retrieved": datetime.date.today().isoformat(), "rows": n, "bytes": os.path.getsize(out), "sha256": hashlib.sha256(open(out, "rb").read()).hexdigest(), "addresses": u[:5], "address_count": len(u), "recipe": recipe(s)}
    json.dump(dict(sorted(L.items())), open(p, "w"), indent=1); return "%d rows, %.1f MB, %.0fs" % (n, os.path.getsize(out) / 1e6, time.time() - t)

def main(names):
    from . import families  # noqa: F401
    ks = [k for k, s in SOURCES.items() if not names or k in names or s.sector in names]; bad = 0
    for k in ks:
        try: print(k, fetch(k), flush=True)
        except Exception as e: bad += 1; print(k, "ERR", type(e).__name__, str(e)[:400], flush=True)
    for s in {SOURCES[k].sector for k in ks}:
        mb = sum(os.path.getsize(f) for k in SOURCES if SOURCES[k].sector == s for f in glob.glob("%s/%s.parquet" % (RAW, k))) / 1e6; print("%s: %.0f MB of source rows kept%s" % (s, mb, "" if mb <= MAX_RAW_MB else "  OVER the %d MB limit: keep fewer rows or columns" % MAX_RAW_MB))
    return bad
if __name__ == "__main__":
    from instinctbench import sources as _s     # the registry the sector files filled, not this copy of the module
    sys.exit(_s.main(sys.argv[1:]))
