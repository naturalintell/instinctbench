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
DEEP = """.frame { position: relative; overflow: hidden; background: var(--deep); color: #fff; } .frame .wrap { width: auto; margin: 0; } .first { grid-template-columns: minmax(0, 1fr) 470px; gap: 56px; padding: 0; } .brand { font-weight: 700; font-size: 27px; letter-spacing: -.025em; margin-bottom: 30px; }
.go, .case .end button { display: none; } .hero { background: none; } .lead { margin: 22px 0 34px; font-size: 21px; } .hero .maker { font-size: 19px; } .hero .maker img { width: 30px; height: 30px; } .case { box-shadow: none; }"""
HERO = "const n = document.querySelector('.hero'); n.querySelector('h1').insertAdjacentHTML('beforebegin', '<div class=\"brand\">InstinctBench</div>');"
def pick(sel, value): return "{ const e = document.querySelector('%s'); e.value = '%s'; (e.onchange || e.oninput).call(e); }" % (sel, value)
def parts(*sels): return "const n = document.createElement('div'); n.append(%s);" % ", ".join("document.querySelector('%s')" % s for s in sels)
SHOTS = {   # name: (file, page, ready when, what to frame as n, extra style, scale, exact size)
    "banner": (A + "banner.png", "", "1", "const n = document.querySelector('#case'); const l = document.createElement('div'), r = document.createElement('div'); l.append(n.querySelector('.what'), n.querySelector('.facts')); r.append(n.querySelector('h2'), n.querySelector('.ask'), n.querySelector('.end p')); n.replaceChildren(l, r);", """.frame { width: 880px; padding: 26px 34px; background: var(--deep); border-radius: 16px; } .case { margin: 0; padding: 0; display: grid; grid-template-columns: 1fr 1fr; gap: 52px; align-items: center; background: none; color: #fff; box-shadow: none; border-radius: 0; }
.case .what, .case .facts dt, .case .ask li, .case p { color: #b9d3c8; } .case .what { font-size: 16px; } .case .facts { margin: 6px 0 0; min-height: 0; } .case .facts div { border-color: #ffffff26; padding: 4px 0; font-size: 17px; } .case .facts div:last-child { border: 0; } .case h2 { min-height: 0; font-size: 23px; } .case .ask { min-height: 0; margin: 14px 0 16px; } .case .ask li { font-size: 17px; } .case .ask li.top1, .case p b { color: #fff; } .case p b { display: block; font-size: 17px; font-weight: 650; } .case .ask i { background: linear-gradient(#7f9c90, #7f9c90) 0 / var(--v) 100% no-repeat #ffffff1f; } .case .ask .top1 i { background-image: linear-gradient(var(--mint), var(--mint)); }""", 2, None),
    "share": ("site/share.png", "", "1", HERO, DEEP + ".frame { width: 1200px; height: 630px; padding: 0 60px; display: flex; align-items: center; }", 1, (1200, 630)),
    "social": (".github/social-preview.png", "", "1", HERO, DEEP + ".frame { width: 1280px; height: 640px; padding: 0 84px; display: flex; align-items: center; }", 1, (1280, 640)),
    "reasoning": (A + "reasoning.png", "", "1", parts("#reasoning .keys", "#reasoning .work"), PANEL + ".keys { margin: 0; font-size: 19px; } .work { margin-top: 20px; } .work > div { grid-template-columns: 185px 1fr 128px; gap: 20px; padding: 15px 0; } .work small { display: none; } .work b { font-size: 21px; } .to { font-size: 19px; }", 2, None),
    "threshold": (A + "threshold.png", "decisions/tariff-heading/", "document.querySelector('#thr-out').textContent.startsWith('Act')", "const n = document.querySelector('#thr-out').parentElement; n.querySelector('h2').textContent = 'Which tariff heading does this product fall under?';", PANEL + ".frame .big + p { margin-top: 14px; color: var(--soft); }", 2, None),
    "cascade": (A + "cascade.png", "leaderboard/", "document.querySelector('#cas-out').textContent.includes('right')", parts("#cas-label", "#cas-share", "#cas-out", "#cas"), PANEL + "#cas-label { font-weight: 600; } .frame input { margin: 10px 0 0; } .frame .big { margin-top: 8px; } .frame .big + svg { margin-top: 30px; } svg text { font-size: 20px; }", 2, None),
    "evidence": (A + "evidence.png", "decisions/real-nonprofit-return-error/", "document.querySelector('#thr-out').textContent.startsWith('Act')", "for (let i = 0; i < 60 && !document.querySelector('#item pre').textContent.includes('$72,099'); i++) document.querySelector('#next').click(); if (!document.querySelector('#item pre').textContent.includes('$72,099')) throw 'item not found'; const n = document.createElement('div'); n.className = 'item'; n.append(document.querySelector('#item pre'), document.querySelector('#item .q'), document.querySelector('#item .opts'), document.querySelector('#item .ev'));", PANEL + ".item { margin: 0; }   .item .q { margin: 18px 0 0; font-size: 19px; line-height: 1.4; } .item pre { overflow: visible; max-height: none !important; font-size: 18px; padding: 14px 20px; line-height: 1.5; } .opts { margin: 12px 0; } .opts li { font-size: 19px; border: 0; padding: 5px 0; }", 2, None),
}
for k, words, name, logo in (("light", "#55645d", "#12211b", "natural-intelligence"), ("dark", "#aab7b1", "#ffffff", "natural-intelligence-light")):   # Hugging Face can swap whole pictures by theme, not a logo inside a line
    SHOTS["maker-" + k] = (A + "maker-%s.png" % k, "", "1", "const n = document.querySelector('.hero .maker'); n.querySelector('img').src = '%s.png';" % logo, ".frame { width: 300px; height: 32px; display: flex; justify-content: center; align-items: center; background: #ffffff01; } .frame .maker { color: %s; font-size: 18px; } .maker b { color: %s; } .maker img { width: 24px; height: 24px; }" % (words, name), 3, None)
def take(name, tmp, port):
    file, where, ready, frame, css, scale, size = SHOTS[name]; p = Path(tmp) / "site" / where / ("shot-%s.html" % name)
    run = "addEventListener('load', () => { const t = setInterval(() => { if (!(%s) || ![...document.images].every((i) => i.complete && i.naturalWidth)) return; clearInterval(t); %s const f = document.createElement('div'); f.className = 'frame'; f.append(n); document.body.replaceChildren(f); document.body.classList.add('shot'); }, 40); });" % (ready, frame)
    h = (Path(tmp) / "site" / where / "index.html").read_text(encoding="utf-8")
    p.write_text(h.replace("</head>", "<style>%s html, body.shot { background: transparent; }</style></head>" % css).replace("</body>", "<script>%s</script></body>" % run), encoding="utf-8"); png = "%s/%s.png" % (tmp, name)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--default-background-color=00000000", "--force-device-scale-factor=%d" % scale, "--user-data-dir=%s/p-%s" % (tmp, name), "--window-size=1280,1400", "--virtual-time-budget=15000", "--screenshot=" + png, "http://127.0.0.1:%d/%sshot-%s.html" % (port, where, name)], check=True, capture_output=True, timeout=90)
    im = Image.open(png).convert("RGBA"); im = im.crop((0, 0) + size) if size else im.crop(im.getchannel("A").getbbox()); want = size[0] if size else {"banner": 1760, "maker-light": 900, "maker-dark": 900}.get(name, 1280); assert im.width == want and (size or im.height < 2 * want), "%s was not ready: %s" % (name, im.size)
    if size: im = im.convert("RGB")
    Path(file).parent.mkdir(parents=True, exist_ok=True); im.save(file, optimize=True); print(file, im.size, os.path.getsize(file) // 1024, "KB")
class Server(http.server.ThreadingHTTPServer): request_queue_size = 256
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
if __name__ == "__main__":
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        page.main(tmp + "/site"); s = Server(("127.0.0.1", 0), functools.partial(Quiet, directory=tmp + "/site")); threading.Thread(target=s.serve_forever, daemon=True).start()
        with ThreadPoolExecutor(3) as pool: list(pool.map(lambda n: take(n, tmp, s.server_port), sys.argv[1:] or SHOTS))
