#!/usr/bin/env python3
"""Renders og-blog-<slug>.png (1200x630) for every post in content.BLOG with headless Chrome.

    python3 build/blog_og.py
"""
import html, json, subprocess, sys, tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import content as C  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
COL = {"red": "#ff0033", "blue": "#0449ff", "green": "#1fbf5f", "violet": "#8a56ff"}
FONTS = "https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&family=Instrument+Serif:ital@1&display=swap"
SIG = ('<svg width="30" height="30" viewBox="0 0 22 22"><circle cx="11" cy="11" r="11" fill="#ff0033"/></svg>'
       '<svg width="30" height="30" viewBox="0 0 22 22"><rect width="22" height="22" fill="#0449ff"/></svg>'
       '<svg width="30" height="30" viewBox="0 0 22 22"><polygon points="11,0 22,22 0,22" fill="#1fbf5f"/></svg>'
       '<svg width="30" height="30" viewBox="0 0 22 22"><path d="M0 22V0a22 22 0 0 1 22 22Z" fill="#8a56ff"/></svg>')

for b in C.BLOG:
    m = json.loads((ROOT / "build" / "blog" / f"{b['slug']}.json").read_text(encoding="utf-8"))
    c = COL[m["colour"]]
    words = html.escape(m["og"] if "og" in m else m["title"])
    # *word* marks the serif accent
    parts = words.split("*")
    head = "".join(f'<em style="font-family:Instrument Serif;font-style:italic;color:{c}">{p}</em>' if i % 2 else p for i, p in enumerate(parts))
    page = f"""<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="{FONTS}"><style>
body{{margin:0;width:1200px;height:630px;background:#fff;font-family:'Instrument Sans';color:#1a1a1a;position:relative;overflow:hidden}}
.top{{position:absolute;left:72px;top:60px;display:flex;align-items:center;gap:14px;font-size:26px;font-weight:500}}
.sig{{display:flex;gap:6px;margin-right:6px}}
.chip{{position:absolute;right:72px;top:56px;background:{c};color:{'#1a1a1a' if m['colour']=='green' else '#fff'};padding:10px 22px;border-radius:999px;font-size:22px;font-weight:600;letter-spacing:.06em;text-transform:uppercase}}
h1{{position:absolute;left:72px;right:72px;bottom:116px;margin:0;font-weight:400;font-size:104px;line-height:1.02;letter-spacing:-.045em}}
.foot{{position:absolute;left:72px;right:72px;bottom:52px;display:flex;justify-content:space-between;font-size:22px;color:#808080}}
</style></head><body><div class="top"><span class="sig">{SIG}</span>Jericho Tinimbang</div><div class="chip">{html.escape(m['category'])}</div>
<h1>{head}</h1><div class="foot"><span>jerichotinimbang.com/blog</span><span>{html.escape(m['read'])}</span></div></body></html>"""
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(page)
    out = ROOT / f"og-blog-{b['slug']}.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=1200,630", "--virtual-time-budget=5000",
                    f"--screenshot={out}", f"file://{f.name}"], check=True, capture_output=True)
    print("wrote", out.name)
