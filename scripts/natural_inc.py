"""python scripts/natural_inc.py <natural.inc checkout>: copy the page into public/instinctbench/, using that site's own styles and icons."""
import hashlib, os, re, shutil, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from instinctbench import page
out = os.path.join(sys.argv[1], "public", "instinctbench"); assert os.path.isdir(os.path.dirname(out)), "not a natural.inc checkout"
for d in ("data", "cards"): shutil.copytree("site/" + d, os.path.join(out, d), dirs_exist_ok=True)
for f in ("app.js", "instinctbench.css", "share.png"): shutil.copy("site/" + f, out)
h = open("site/index.html").read()
D = re.search(r'<meta name="description" content="([^"]+)"', h).group(1); T = re.search("<title>(.*?)</title>", h).group(1); U = "https://natural.inc/instinctbench/"
h = re.sub(r'\s*<meta name="claude:search"[^>]*>', "", h)
h = h.replace('    <link rel="icon" href="assets/favicon.png" type="image/png" sizes="96x96" />\n', f'''    <meta name="theme-color" content="#ffffff" />
    <link rel="canonical" href="{U}" />
    <link rel="icon" href="../assets/favicon.png" type="image/png" sizes="96x96" />
    <link rel="icon" href="../assets/favicon.svg" type="image/svg+xml" />
    <link rel="apple-touch-icon" href="../assets/apple-touch-icon.png" />
    <meta property="og:type" content="website" />
    <meta property="og:url" content="{U}" />
    <meta property="og:title" content="{T}" />
    <meta property="og:description" content="{D}" />
    <meta property="og:image" content="https://natural.inc/instinctbench/share.png" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta property="og:image:alt" content="{T}" />
    <meta name="twitter:card" content="summary_large_image" />
{page.dataset_markup(D)}
''').replace('href="styles.css"', 'href="../styles.css"').replace('src="assets/', 'src="../assets/').replace('href="https://natural.inc/work/"', 'href="../work/"').replace('href="https://natural.inc/"', 'href="../"')
h = page.fill(h)
for f in ("app.js", "instinctbench.css"):   # a new address for each version, so a browser never pairs a new page with an old script
    assert h.count('"%s"' % f) == 1, f; h = h.replace('"%s"' % f, '"%s?v=%s"' % (f, hashlib.sha256(open("site/" + f, "rb").read()).hexdigest()[:8]))
assert 'og:url' in h and '="assets/' not in h
open(os.path.join(out, "index.html"), "w").write(h); print("wrote", out)
