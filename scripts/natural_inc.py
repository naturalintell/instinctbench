"""python scripts/natural_inc.py <natural.inc checkout>: build the website into its public/instinctbench/ and list its sitemap in robots.txt."""
import os, shutil, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from instinctbench import page  # noqa: E402
from instinctbench.names import SITE  # noqa: E402
public = Path(sys.argv[1]).resolve() / "public"; assert public.is_dir(), "not a natural.inc checkout"
os.chdir(Path(__file__).resolve().parent.parent); out = public / "instinctbench"
if out.exists(): shutil.rmtree(out)   # so that no file of an older version stays behind
page.main(str(out)); robots, line = public / "robots.txt", "Sitemap: %ssitemap.xml" % SITE; text = robots.read_text() if robots.exists() else "User-agent: *\nAllow: /\n"
if line not in text.splitlines(): robots.write_text(text.rstrip("\n") + "\n" + line + "\n")
print("wrote", out)
