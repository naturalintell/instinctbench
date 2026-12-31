"""Take every picture from the built site, so the pictures and the page cannot disagree.

    python scripts/figures.py [<picture> ...]        needs pillow and Google Chrome (set CHROME if it is somewhere unusual)

Writes data/release/assets/*.png (the README and the dataset card), site/share.png (link previews) and
.github/social-preview.png (the repository's own preview, uploaded by hand under Settings).
"""
import functools, http.server, os, subprocess, sys, tempfile, threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image
HERE = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(HERE)); os.chdir(HERE)
from instinctbench import page  # noqa: E402
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"); A = "data/release/assets/"
PANEL = """.frame { width: 640px; min-height: 440px; padding: 40px 44px; display: flex; flex-direction: column; justify-content: center; background: var(--tint); border-radius: 20px; font-size: 20px; }
.frame h2 { font-size: 27px; } .frame h3 { font-size: 22px; } .frame .big { font-size: 29px; } .frame p { font-size: 19px; } .frame select { height: 50px; font-size: 19px; } .frame label { font-size: 18px; }"""
LINK = """.frame { background: #fff; } .hero { width: auto; flex: 1; margin: 0; padding: 0; } .brand { display: flex; justify-content: space-between; align-items: center; } .brand b { font-weight: 640; font-size: 30px; letter-spacing: -.03em; } .hero .maker { font-size: 22px; } .hero .maker b { font-size: 22px; font-weight: 600; letter-spacing: -.01em; } .hero .maker img { width: 36px; height: 36px; } .hero h1 { margin: 26px 0 28px; font-size: 57px; }
.open, .note, .more, .opt { display: none; } .cap h2 { font-size: 25px; } .cap p { font-size: 20px; } .board th { font-size: 18px; } .board td { height: 48px; font-size: 21px; } .board .who small { font-size: 18px; } .board .lead-row td { height: 78px; } .board .lead-row .who b { font-size: 28px; } .board .lead-row .score b { font-size: 35px; } .board .plot { width: 30%; }"""
HERO = "const n = document.querySelector('.hero'), m = n.querySelector('.maker'), d = document.createElement('div'); d.className = 'brand'; d.innerHTML = '<b>InstinctBench</b>'; d.append(m); n.prepend(d); [...n.querySelectorAll('.board tbody tr')].slice(4).forEach((r) => r.remove());"
def pick(sel, value): return "{ const e = document.querySelector('%s'); e.value = '%s'; (e.onchange || e.oninput).call(e); }" % (sel, value)
def parts(*sels): return "const n = document.createElement('div'); n.append(%s);" % ", ".join("document.querySelector('%s')" % s for s in sels)
SHOTS = {   # name: (file, page, ready when, what to frame as n, extra style, scale, exact size)
    "banner": (A + "banner.png", "", "1", "const n = document.querySelector('#leaderboard');", ".frame { width: 1080px; padding: 24px 30px 20px; background: #fff; border: 1px solid var(--line); border-radius: 16px; } .cap { border: 0; padding-top: 0; } .cap h2 { font-size: 23px; } .board .plot { width: 27%; }", 2, None),
    "sectors": (A + "sectors.png", "", "1", parts("#sectors .keys", "#sectors .grid"), ".frame { width: 1080px; padding: 24px 30px; background: #fff; border: 1px solid var(--line); border-radius: 16px; } .keys { margin: 0 0 18px; } .grid td { padding-block: 6px; } .grid th:first-child { width: 23%; } .grid td:first-child { font-size: 15px; line-height: 1.25; }", 2, None),
    "share": ("site/share.png", "", "1", HERO, LINK + ".frame { width: 1200px; height: 630px; padding: 0 56px; display: flex; align-items: center; }", 1, (1200, 630)),
    "social": (".github/social-preview.png", "", "1", HERO, LINK + ".frame { width: 1280px; height: 640px; padding: 0 76px; display: flex; align-items: center; }", 1, (1280, 640)),
    "reasoning": (A + "reasoning.png", "", "1", parts("#reasoning .keys", "#reasoning .work"), PANEL + ".keys { margin: 0; font-size: 19px; } .work { margin-top: 20px; } .work > div { grid-template-columns: 185px 1fr 128px; gap: 20px; padding: 15px 0; } .work small { display: none; } .work b { font-size: 21px; } .to { font-size: 19px; }", 2, None),
    "threshold": (A + "threshold.png", "decisions/tariff-heading/", "document.querySelector('#thr-out').textContent.startsWith('Act')", "const n = document.querySelector('#thr-out').parentElement; n.querySelector('h2').textContent = 'Which tariff heading does this product fall under?';", PANEL + ".frame .big + p { margin-top: 14px; color: var(--soft); }", 2, None),
    "cascade": (A + "cascade.png", "leaderboard/", "document.querySelector('#cas-out').textContent.includes('right')", parts("#cas-label", "#cas-share", "#cas-out", "#cas"), PANEL + "#cas-label { font-weight: 600; } .frame input { margin: 10px 0 0; } .frame .big { margin-top: 8px; } .frame .big + svg { margin-top: 30px; } svg text { font-size: 20px; }", 2, None),
    "evidence": (A + "evidence.png", "decisions/real-nonprofit-return-error/", "document.querySelector('#thr-out').textContent.startsWith('Act')", "for (let i = 0; i < 60 && !document.querySelector('#item pre').textContent.includes('$72,099'); i++) document.querySelector('#next').click(); if (!document.querySelector('#item pre').textContent.includes('$72,099')) throw 'item not found'; const n = document.createElement('div'); n.className = 'item'; n.append(document.querySelector('#item pre'), document.querySelector('#item .q'), document.querySelector('#item .opts'), document.querySelector('#item .ev'));", PANEL + ".item { margin: 0; }   .item .q { margin: 18px 0 0; font-size: 19px; line-height: 1.4; } .item pre { overflow: visible; max-height: none !important; font-size: 18px; padding: 14px 20px; line-height: 1.5; } .opts { margin: 12px 0; } .opts li { font-size: 19px; border: 0; padding: 5px 0; }", 2, None),
}
for k, words, name, logo in (("light", "#5a5d72", "#0b0c1a", "natural-intelligence"), ("dark", "#a8aac0", "#ffffff", "natural-intelligence-light")):   # Hugging Face can swap whole pictures by theme, not a logo inside a line
    SHOTS["maker-" + k] = (A + "maker-%s.png" % k, "", "1", "const n = document.querySelector('.hero .maker'); n.querySelector('img').src = '%s.png';" % logo, ".frame { width: 300px; height: 32px; display: flex; justify-content: center; align-items: center; background: #ffffff01; } .frame .maker { color: %s; font-size: 18px; } .maker b { color: %s; } .maker img { width: 24px; height: 24px; }" % (words, name), 3, None)
def take(name, tmp, port):
    file, where, ready, frame, css, scale, size = SHOTS[name]; p = Path(tmp) / "site" / where / ("shot-%s.html" % name)
    run = "addEventListener('load', () => { const t = setInterval(() => { if (!(%s) || ![...document.images].every((i) => i.complete && i.naturalWidth)) return; clearInterval(t); %s const f = document.createElement('div'); f.className = 'frame'; f.append(n); document.body.replaceChildren(f); document.body.classList.add('shot'); }, 40); });" % (ready, frame)
    h = (Path(tmp) / "site" / where / "index.html").read_text(encoding="utf-8")
    p.write_text(h.replace("</head>", "<style>%s html, body.shot { background: transparent; }</style></head>" % css).replace("</body>", "<script>%s</script></body>" % run), encoding="utf-8"); png = "%s/%s.png" % (tmp, name)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--default-background-color=00000000", "--force-device-scale-factor=%d" % scale, "--user-data-dir=%s/p-%s" % (tmp, name), "--window-size=1280,1400", "--virtual-time-budget=15000", "--screenshot=" + png, "http://127.0.0.1:%d/%sshot-%s.html" % (port, where, name)], check=True, capture_output=True, timeout=90)
    im = Image.open(png).convert("RGBA"); im = im.crop((0, 0) + size) if size else im.crop(im.getchannel("A").getbbox()); want = size[0] if size else {"banner": 2160, "sectors": 2160, "maker-light": 900, "maker-dark": 900}.get(name, 1280); assert im.width == want and (size or im.height < 2 * want), "%s was not ready: %s" % (name, im.size)
    if size: im = im.convert("RGB")
    Path(file).parent.mkdir(parents=True, exist_ok=True); im.save(file, optimize=True); print(file, im.size, os.path.getsize(file) // 1024, "KB")
class Server(http.server.ThreadingHTTPServer): request_queue_size = 256
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
if __name__ == "__main__":
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        page.main(tmp + "/site"); s = Server(("127.0.0.1", 0), functools.partial(Quiet, directory=tmp + "/site")); threading.Thread(target=s.serve_forever, daemon=True).start()
        with ThreadPoolExecutor(3) as pool: list(pool.map(lambda n: take(n, tmp, s.server_port), sys.argv[1:] or SHOTS))
