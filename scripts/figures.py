"""Draw the dataset card's images, in a light and a dark version each.

    python scripts/figures.py [<figure> ...]        needs pillow and Google Chrome (set CHROME if it is somewhere unusual)

Writes data/release/assets/<figure>-{light,dark}.png. Every number is read from data/release/index/*.jsonl, which
`python -m instinctbench.datacard` writes. The look follows naturalinc/open-financial-data.
"""
import base64, html, io, json, math, os, subprocess, sys, tempfile, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image, ImageChops
REL = Path(__file__).resolve().parent.parent / "data/release"; ASSETS = REL / "assets"; WIDTH, SCALE = 800, 2
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
BANNER = "https://huggingface.co/spaces/naturalinc/README/resolve/main/banner.png"
THEMES = {
    "light": dict(ink="#1b1d20", ink2="#45484c", ink3="#666a6e", line="#e3e4e5", mute="#a9adb2", c1="#3a6ea5", c2="#c95f33", bg="#ffffff"),
    "dark": dict(ink="#f3f4f6", ink2="#c9cdd3", ink3="#9aa1ab", line="#252c39", mute="#69717e", c1="#5b8fc9", c2="#d9713f", bg="#0b0f19"),
}
rows = lambda n: [json.loads(l) for l in open(REL / "index" / (n + ".jsonl"))]
FAM, BOARD, STATS = rows("families"), rows("leaderboard"), json.load(open(REL.parent / "release_stats.json"))
VERTICALS = {"public-finance": "Public finance, tax & spending", "company-filings": "Company filings & registries", "funds": "Funds & asset management", "enforcement-legal": "Enforcement, sanctions & courts", "regulation": "Laws, rules & rulemaking", "insurance": "Insurance", "esg-climate": "ESG, climate & environment", "banking": "Banking", "central-banks": "Central banks & monetary policy", "private-markets": "Private markets", "derivatives-commodities": "Derivatives, commodities & energy", "entities-ownership": "Entities, ownership & governance", "pensions": "Pensions & retirement", "venture-innovation": "Venture, startups & innovation", "politics-influence": "Politics, lobbying & public opinion", "public-markets": "Public markets & trading", "real-estate": "Real estate & housing", "trade-supply-chain": "Trade & supply chains", "credit": "Credit & lending", "research-text": "Research, news & financial text", "macro": "Macro & national statistics", "fixed-income": "Fixed income & securitization", "households-labor": "Households, labor & consumers", "crypto": "Crypto & digital assets"}
KINDS = [("compute", "Arithmetic or a multi-step rule"), ("verify", "Checking a statement against its source"), ("classify", "Choosing the publisher’s category"), ("match", "Matching near-identical names or terms"), ("read", "Finding what the text says"), ("forecast", "Predicting what happened later")]

def text(x, y, s, cls="", anchor="start", size=16, fill=None): return '<text x="%.1f" y="%.1f" class="%s" text-anchor="%s" style="font-size:%spx;%s">%s</text>' % (x, y, cls, anchor, size, "fill:%s" % fill if fill else "", html.escape(str(s)))
def line(x1, y1, x2, y2, c, w=1, extra=""): return '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" %s/>' % (x1, y1, x2, y2, c, w, extra)
def dot(x, y, r, c, ring, o=1): return '<circle cx="%.1f" cy="%.1f" r="%s" fill="%s" stroke="%s" stroke-width="1.5" fill-opacity="%s"/>' % (x, y, r, c, ring, o)
def svg(w, h, parts): return w, h, '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">%s</svg>' % (w, h, w, h, "".join(parts))
def legend(t, y, items):
    out, x = [], 6
    for label, c in items: out += [dot(x, y - 5, 6, t[c], "none"), text(x + 14, y, label, size=16, fill=t["ink2"])]; x += 44 + 7.8 * len(label)
    return out

def ink(box, colour, strength):
    """A region of the organisation's banner as `colour` ink on nothing, as a data URI."""
    if not hasattr(ink, "image"): ink.image = Image.open(io.BytesIO(urllib.request.urlopen(BANNER).read())).convert("L")
    alpha = ImageChops.invert(ink.image.crop(box)).point(lambda v: 0 if v < 2 else min(255, round(v * strength)))
    out = Image.new("RGBA", alpha.size, tuple(int(colour[i:i + 2], 16) for i in (1, 3, 5)) + (0,)); out.putalpha(alpha); buf = io.BytesIO(); out.save(buf, "PNG")
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()

def hero(t):
    h = 262; return WIDTH, h, f"""<div style="position:relative;width:{WIDTH}px;height:{h}px;text-align:center;color:{t['ink']}">
      <img src="{ink((0, 214, 2256, 382), t['ink'], 1.7 if t is THEMES['dark'] else 1.25)}" style="position:absolute;left:0;bottom:0;width:{WIDTH}px;height:84px;-webkit-mask-image:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent)">
      <img src="{ink((750, 92, 1512, 212), t['ink'], 1.18)}" style="position:absolute;left:277px;top:14px;width:246px">
      <div class="serif" style="position:absolute;top:58px;width:100%;font-size:74px;font-weight:600;letter-spacing:-.5px;line-height:1.1">InstinctBench</div>
      <div class="serif" style="position:absolute;top:145px;width:100%;font-size:28px;font-weight:500;color:{t['ink2']}">The largest open benchmark of System One models for finance</div></div>"""

def stats(t):
    tiles = [("{:,}".format(STATS["items"] + STATS["real_errors"]), "decisions"), (len(FAM), "kinds of decision"), ("{:,}".format(STATS["source_documents"]), "documents and entities"), (STATS["verticals"], "areas of finance"), (len(BOARD), "models scored"), (0, "answers written by a model")]
    w, h, out = WIDTH / 3, 196, []
    for i, (v, label) in enumerate(tiles):
        x, y = w * (i % 3) + w / 2, 98 * (i // 3); out += [text(x, y + 50, v, "num", "middle", 46, t["ink"]), text(x, y + 78, label, "", "middle", 19, t["ink3"])]
        if i % 3: out.append(line(w * (i % 3), y + 16, w * (i % 3), y + 82, t["line"]))
    return svg(WIDTH, h, out + [line(40, 98, WIDTH - 40, 98, t["line"])])

def reasoning(t):
    left, right, top, step = 300, 660, 100, 40; x = lambda v: left + (v - .5) * 2 * (right - left); bottom = top + step * len(KINDS)
    out = [text(0, 24, "Reasoning helps most with arithmetic", "serif title", size=27)] + legend(t, 57, [("Reasoning off", "c1"), ("Reasoning on", "c2")])
    for v in (.5, .6, .7, .8, .9, 1): out += [line(x(v), top - 14, x(v), bottom - 8, t["line"]), text(x(v), bottom + 14, "%d%%" % (100 * v), "", "middle", 15, t["ink3"])]
    for i, (k, label) in enumerate(KINDS):
        g = [f for f in FAM if f["demand"] == k]; a, b = (sum(f[c] for f in g) / len(g) for c in ("accuracy_reasoning_off", "accuracy_reasoning_on")); y = top + step * i + 8
        out += [text(left - 22, y + 5, label, "", "end", 16, t["ink"]), line(x(a), y, x(b), y, t["mute"], 3), dot(x(b), y, 7.5, t["c2"], t["bg"]), dot(x(a), y, 7.5, t["c1"], t["bg"]), text(right + 24, y + 5, "%.0f%% to %.0f%%" % (100 * a, 100 * b), "", size=16, fill=t["ink2"])]
    return svg(WIDTH, bottom + 24, out)

def kinds(t):
    l, r, top, lo, low = 52, 14, 100, .2, .4; u = (WIDTH - l - r) / (1 - lo) * .8; right = l + u * (1 - lo); h = top + u * (1 - low); x = lambda v: l + (v - lo) * u; y = lambda v: h - (v - low) * u
    n = {k: sum(f["verdict"] == k for f in FAM) for k in ("reasoning pays", "fast is enough")}; out = [text(0, 24, "All %d kinds of decision" % len(FAM), "serif title", size=27)]
    out += legend(t, 57, [("Reasoning pays (%d)" % n["reasoning pays"], "c2"), ("Fast is enough (%d)" % n["fast is enough"], "c1"), ("Neither (%d)" % (len(FAM) - sum(n.values())), "mute")]) + [text(0, 84, "Right with reasoning", size=15, fill=t["ink3"])]
    for v in (.4, .6, .8, 1): out += [line(l, y(v), right, y(v), t["line"]), text(l - 10, y(v) + 5, "%d%%" % (100 * v), "", "end", 15, t["ink3"])]
    for v in (.2, .4, .6, .8, 1): out.append(text(x(v), h + 22, "%d%%" % (100 * v), "", "middle", 15, t["ink3"]))
    out += [line(x(low), y(low), x(1), y(1), t["ink3"], 1.2, 'stroke-dasharray="4 5"'), text(right, h + 44, "Right without reasoning", "", "end", 15, t["ink3"]), text(x(.43) + 10, y(.43) + 4, "no difference", size=15, fill=t["ink3"])]
    c = {"reasoning pays": "c2", "fast is enough": "c1"}
    for f in sorted(FAM, key=lambda f: ("reasoning pays", "fast is enough").index(f["verdict"]) if f["verdict"] in c else -1): out.append(dot(x(f["accuracy_reasoning_off"]), y(f["accuracy_reasoning_on"]), 6.5, t[c.get(f["verdict"], "mute")], t["bg"], .9))
    tx = right + 18
    for i, (a, b) in enumerate((("Above the line,", "reasoning helps."), ("On the line,", "it adds nothing."))): out += [text(tx, y(.93) + 74 * i, a, size=16, fill=t["ink2"]), text(tx, y(.93) + 21 + 74 * i, b, size=16, fill=t["ink2"])]
    return svg(WIDTH, h + 52, out)

NAMES = {"claude-sonnet-5.6 (thinking)": ("Sonnet 5.6, thinking", 0, -14, "end"), "gpt-6.2-sol (reasoning, high)": ("GPT-6.2 Sol, high", 6, 25, "middle"), "gpt-6.2-sol (reasoning, medium)": ("GPT-6.2 Sol, medium", -12, -8, "end"), "gpt-6-luna (reasoning)": ("GPT-6 Luna, reasoning", -12, -6, "end"), "claude-haiku-5.5 (thinking)": ("Haiku 5.5, thinking", 13, 8, "start"), "jev-1.16.0": ("Jev 1.16", 13, 5, "start"), "jev-1.14.0": ("Jev 1.14", 0, -13, "middle"), "jev-1.13.0": ("Jev 1.13", 0, 23, "middle"), "gpt-6-luna (one step)": ("GPT-6 Luna, one step", 20, 24, "middle"), "gpt-6-luna (no reasoning)": ("GPT-6 Luna", 0, -13, "middle"), "claude-haiku-5.5 (no thinking)": ("Haiku 5.5", 0, 23, "middle"), "gemini-3.5-flash-lite (minimal)": ("Gemini 3.5 Flash-Lite", 13, 5, "start"), "grok-4.3 (no reasoning)": ("Grok 4.3", 0, -13, "middle")}
def leaderboard(t):
    l, right, top, h = 52, WIDTH - 24, 100, 440; lx = lambda v: l + 14 + (math.log10(v) + 2) / 2.5 * (right - l - 14); y = lambda v: h - (v - .74) / .21 * (h - top)
    out = [text(0, 24, "Accuracy against price", "serif title", size=27)] + legend(t, 57, [("Fast: one step", "c1"), ("Slow: reasons first", "c2")]) + [text(0, 84, "Right answers", size=15, fill=t["ink3"])]
    for v in (.75, .8, .85, .9, .95): out += [line(l, y(v), right, y(v), t["line"]), text(l - 10, y(v) + 5, "%d%%" % round(100 * v), "", "end", 15, t["ink3"])]
    for v, s in ((.01, "$0.01"), (.1, "$0.10"), (1, "$1")): out.append(text(lx(v), h + 24, s, "", "middle", 15, t["ink3"]))
    out.append(text(right, h + 46, "Price per 1,000 decisions, each step ten times the last", "", "end", 15, t["ink3"]))
    for m in BOARD:
        name, dx, dy, an = NAMES[m["model"]]; X, Y = lx(m["usd_per_1000"]), y(m["accuracy"]); out += [dot(X, Y, 7.5, t["c1" if m["mode"] == "fast" else "c2"], t["bg"]), text(X + dx, Y + dy, name, "", an, 15, t["ink"])]
    return svg(WIDTH, h + 54, out)

def contents(t):
    g = {}
    for f in FAM: a = g.setdefault(f["vertical"], [0, 0]); a[0] += f["items"]; a[1] += 1
    order = sorted(g, key=lambda k: -g[k][0]); left, top, step, thick = 268, 46, 27, 13; unit = (WIDTH - left - 150) / g[order[0]][0]; out = [text(0, 24, "Decisions in 24 areas of finance", "serif title", size=27)]
    for i, k in enumerate(order):
        y = top + step * i + 12; end = left + unit * g[k][0]
        out += [text(left - 16, y + 5, VERTICALS[k], "", "end", 16, t["ink"]), '<path d="M%.1f,%.1f H%.1f a4,4 0 0 1 4,4 v%.1f a4,4 0 0 1 -4,4 H%.1f Z" fill="%s"/>' % (left, y - thick / 2, end - 4, thick - 8, left, t["c1"]), text(end + 10, y + 5, "{:,} · {} kinds".format(*g[k]), "", size=15, fill=t["ink3"])]
    return svg(WIDTH, top + step * len(order) + 4, out)

FIGURES = {"hero": hero, "stats": stats, "reasoning": reasoning, "kinds": kinds, "leaderboard": leaderboard, "contents": contents}
PAGE = """<!doctype html><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Source+Sans+3:wght@400;600&display=block" rel="stylesheet">
<style>html,body{margin:0;background:transparent}svg{display:block}*{font-family:'Source Sans 3',sans-serif;font-variant-numeric:lining-nums}.serif,.num{font-family:'Cormorant Garamond',Georgia,serif}.title{font-weight:600;fill:%(ink)s}.num{font-weight:600}</style>%(body)s"""
def render(name, theme, w, h, body):
    dest = ASSETS / ("%s-%s.png" % (name, theme)); w, h = int(w), math.ceil(h)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        page = Path(tmp) / "page.html"; page.write_text(PAGE % {"ink": THEMES[theme]["ink"], "body": body}, encoding="utf-8")
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--user-data-dir=%s/profile" % tmp, "--default-background-color=00000000", "--force-device-scale-factor=%d" % SCALE, "--window-size=%d,%d" % (w, h), "--virtual-time-budget=8000", "--screenshot=%s/shot.png" % tmp, page.as_uri()], check=True, capture_output=True, timeout=120)
        Image.open(Path(tmp) / "shot.png").crop((0, 0, w * SCALE, h * SCALE)).save(dest, optimize=True)
    print("%-28s %4d KB" % (dest.name, dest.stat().st_size / 1024))
if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True); jobs = [(f, m, *FIGURES[f](THEMES[m])) for f in sys.argv[1:] or FIGURES for m in THEMES]
    with ThreadPoolExecutor(4) as pool: list(pool.map(lambda j: render(*j), jobs))
