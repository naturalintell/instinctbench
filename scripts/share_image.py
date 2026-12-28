"""python scripts/share_image.py -> site/share.png, the 1200 x 630 picture shown when the page is shared. Needs pillow and Chrome."""
import json, subprocess, tempfile
from pathlib import Path
from figures import BOARD, CHROME, FAM, PAGE, STATS, THEMES, ink
from PIL import Image
t = THEMES["light"]; figs = [("{:,}".format(STATS["items"] + STATS["real_errors"]), "decisions"), (len(FAM), "kinds"), (len(BOARD), "models scored")]
body = f"""<div style="position:relative;width:1200px;height:630px;background:#fff;color:{t['ink']};text-align:center">
<img src="{ink((750, 92, 1512, 212), t['ink'], 1.18)}" style="position:absolute;left:460px;top:48px;width:280px">
<div class="serif" style="position:absolute;top:104px;width:100%;font-size:122px;font-weight:600;line-height:1.1">InstinctBench</div>
<div class="serif" style="position:absolute;top:250px;width:100%;font-size:43px;font-weight:500;color:{t['ink2']}">The largest open benchmark of System One models for finance</div>
<div style="position:absolute;top:346px;left:150px;width:900px;display:grid;grid-template-columns:1.5fr 1fr 1fr">{"".join(f'<div><div class="num" style="font-size:66px;line-height:1.1">{v}</div><div style="font-size:26px;color:{t["ink3"]}">{l}</div></div>' for v, l in figs)}</div>
<img src="{ink((0, 214, 2256, 382), t['ink'], 1.25)}" style="position:absolute;left:0;bottom:0;width:1200px;height:126px"></div>"""
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    p = Path(tmp) / "p.html"; p.write_text(PAGE % {"ink": t["ink"], "body": body}, encoding="utf-8")
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={tmp}/profile", "--window-size=1200,630", "--virtual-time-budget=8000", f"--screenshot={tmp}/s.png", p.as_uri()], check=True, capture_output=True, timeout=60)
    Image.open(f"{tmp}/s.png").convert("RGB").crop((0, 0, 1200, 630)).save("site/share.png", optimize=True)
