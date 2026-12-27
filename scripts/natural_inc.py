"""python scripts/natural_inc.py <natural.inc checkout>: copy the page into public/instinctbench/, using that site's own styles and icons."""
import os, re, shutil, sys
out = os.path.join(sys.argv[1], "public", "instinctbench"); assert os.path.isdir(os.path.dirname(out)), "not a natural.inc checkout"
for d in ("data", "cards"): shutil.copytree("site/" + d, os.path.join(out, d), dirs_exist_ok=True)
for f in ("app.js", "instinctbench.css"): shutil.copy("site/" + f, out)
h = open("site/index.html").read()
D = re.search(r'<meta name="description" content="([^"]+)"', h).group(1); T = "InstinctBench · Natural Intelligence"; U = "https://natural.inc/instinctbench/"
h = re.sub(r'\s*<meta name="claude:search"[^>]*>', "", h).replace("<title>InstinctBench</title>", "<title>%s</title>" % T)
h = h.replace('    <link rel="icon" href="assets/favicon.png" type="image/png" sizes="96x96" />\n', f'''    <meta name="theme-color" content="#ffffff" />
    <link rel="canonical" href="{U}" />
    <link rel="icon" href="../assets/favicon.png" type="image/png" sizes="96x96" />
    <link rel="icon" href="../assets/favicon.svg" type="image/svg+xml" />
    <link rel="apple-touch-icon" href="../assets/apple-touch-icon.png" />
    <meta property="og:type" content="website" />
    <meta property="og:url" content="{U}" />
    <meta property="og:title" content="{T}" />
    <meta property="og:description" content="{D}" />
    <meta property="og:image" content="https://natural.inc/assets/og.png" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta name="twitter:card" content="summary_large_image" />
''').replace('href="styles.css"', 'href="../styles.css"').replace('src="assets/', 'src="../assets/').replace('href="https://natural.inc/work/"', 'href="../work/"').replace('href="https://natural.inc/"', 'href="../"')
assert 'og:url' in h and '="assets/' not in h
open(os.path.join(out, "index.html"), "w").write(h); print("wrote", out)
