#!/usr/bin/env python3
"""Renders assets/img/blog/<slug>.jpg (1600x900) for every post in content.BLOG with headless Chrome.

    python3 build/blog_hero.py
"""
import html, json, subprocess, sys, tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import content as C  # noqa: E402
from hero_icons import I  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "img" / "blog"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FONTS = "https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&family=Instrument+Serif:ital@1&display=swap"
COL = {"red": ("#ff0033", "#ffe1e7"), "blue": ("#0449ff", "#dfe7ff"), "green": ("#1fbf5f", "#dcf6e6"), "violet": ("#8a56ff", "#ece4ff")}
# per post: main icon, two floating icons, a scene for the card
SCENE = {
    "cyber-week-ai-shoppers": ("cart", "bot", "users", "chart"),
    "search-console-ai-report": ("search", "eye", "up", "serp"),
    "chatgpt-ads-first-year": ("megaphone", "bot", "coin", "chat"),
    "dior-ai-accusation": ("eye", "warning", "shield", "video"),
    "ai-slop-word-of-the-year": ("warning", "bot", "cross", "copy"),
    "guess-ai-models-vogue": ("eye", "users", "warning", "gallery"),
    "eu-ai-act-labels": ("shield", "check", "bot", "copy"),
    "google-pomelli": ("bulb", "search", "check", "gallery"),
    "dollar-shave-club": ("megaphone", "cart", "users", "video"),
    "write-the-outcome": ("bulb", "check", "cross", "copy"),
    "ga4-unassigned": ("database", "search", "warning", "chart"),
    "positioning-alternatives": ("flag", "eye", "brief", "copy"),
    "ai-overviews-clicks": ("search", "bot", "down", "serp"),
    "klarna-ai-assistant": ("bot", "users", "phone", "chat"),
    "heinz-ai-ketchup": ("bulb", "eye", "trophy", "gallery"),
    "coca-cola-ai-christmas": ("megaphone", "calendar", "eye", "video"),
}

# floating brand tile per post: logo file in build/logos (Simple Icons, CC0) or a drawn stand-in, and its colour
LOGO = {
    "search-console-ai-report": ("google", "#4285F4"),
    "google-pomelli": ("google", "#4285F4"),
    "ai-overviews-clicks": ("google", "#4285F4"),
    "ga4-unassigned": ("googleanalytics", "#E37400"),
    "coca-cola-ai-christmas": ("cocacola", "#D00013"),
    "klarna-ai-assistant": ("klarna", "#0B051D"),
    "write-the-outcome": ("apple", "#1a1a1a"),
    "heinz-ai-ketchup": ("@bottle", "#ff0033"),
    "dollar-shave-club": ("@razor", "#0449ff"),
}
DRAWN = {
    "@bottle": '<path d="M9.2 1h5.6v3.2l1.6 2.6c.7 1.1 1 2.3 1 3.6V21a2 2 0 0 1-2 2H8.6a2 2 0 0 1-2-2V10.4c0-1.3.3-2.5 1-3.6l1.6-2.6z" fill="C"/><rect x="8.6" y="11" width="6.8" height="6" rx="1.2" fill="#fff"/><rect x="9" y="0" width="6" height="2.2" rx=".8" fill="#1a1a1a"/>',
    "@razor": '<rect x="3" y="2" width="18" height="6" rx="2" fill="C"/><rect x="5" y="4" width="14" height="1.4" rx=".7" fill="#fff"/><rect x="10.5" y="8" width="3" height="14" rx="1.5" fill="#1a1a1a"/>',
}


def logo(slug, size):
    if slug not in LOGO:
        return ""
    name, col = LOGO[slug]
    if name.startswith("@"):
        inner = DRAWN[name].replace('"C"', f'"{col}"')
    else:
        import re
        svg = (ROOT / "build" / "logos" / f"{name}.svg").read_text(encoding="utf-8")
        inner = "".join(f'<path d="{d}" fill="{col}"/>' for d in re.findall(r'<path d="([^"]+)"', svg))
    return f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24">{inner}</svg>'


def ic(name, size):
    return f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 240 240">{I[name]}</svg>'


def card(kind, c):
    line = lambda w, col="#e6e6e6", h=16: f'<div style="height:{h}px;width:{w}%;border-radius:99px;background:{col}"></div>'
    if kind == "serp":
        return (f'<div class="box" style="background:{COL["blue"][1]}"><div class="tag" style="align-self:end">AI summary</div>{line(92, "#9fb6ff")}{line(80, "#9fb6ff")}{line(64, "#9fb6ff")}</div>'
                + "".join(f'<div class="res">{line(40, c, 14)}{line(86)}{line(70)}</div>' for _ in range(2)))
    if kind == "chat":
        b = lambda me, w: f'<div style="align-self:{"end" if me else "start"};width:{w}%;padding:18px;border-radius:22px;background:{c if me else "#f2f2f2"}">{line(90, "#ffffff" if me else "#d6d6d6", 12)}<div style="height:10px"></div>{line(60, "#ffffff" if me else "#d6d6d6", 12)}</div>'
        return b(False, 70) + b(True, 60) + b(False, 76) + b(True, 44)
    if kind == "chart":
        bars = [(62, "#e6e6e6"), (88, c), (40, "#e6e6e6"), (100, "#ffc233"), (54, "#e6e6e6")]
        return '<div style="display:flex;align-items:flex-end;gap:18px;height:300px">' + "".join(f'<div style="flex:1;height:{h}%;border-radius:14px;background:{col}"></div>' for h, col in bars) + "</div>" + line(100, "#1a1a1a", 10)
    if kind == "video":
        return (f'<div style="height:300px;border-radius:22px;background:{c};display:grid;place-items:center"><svg width="110" height="110" viewBox="0 0 24 24"><circle cx="12" cy="12" r="12" fill="#fff"/><path d="M10 7.5v9l7-4.5z" fill="{c}"/></svg></div>'
                + line(70, "#1a1a1a", 14) + line(46))
    if kind == "gallery":
        cells = [c, "#ffc233", "#1a1a1a", "#ff7ab8", c, "#35c2ff"]
        return '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:16px">' + "".join(f'<div style="aspect-ratio:1;border-radius:18px;background:{x}"></div>' for x in cells) + "</div>" + line(60, "#1a1a1a", 14)
    return line(100, "#1a1a1a", 22) + line(84, c, 22) + line(92) + line(76) + line(88) + line(54)


OUT.mkdir(parents=True, exist_ok=True)
for b in C.BLOG:
    m = json.loads((ROOT / "build" / "blog" / f"{b['slug']}.json").read_text(encoding="utf-8"))
    c, soft = COL[m["colour"]]
    main, f1, f2, kind = SCENE[b["slug"]]
    num, label = m["stats"][0]
    page = f"""<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="{FONTS}"><style>
body{{margin:0;width:1600px;height:900px;background:{soft};font-family:'Instrument Sans';color:#1a1a1a;position:relative;overflow:hidden}}
.chip{{position:absolute;left:96px;top:96px;background:{c};color:{'#1a1a1a' if m['colour']=='green' else '#fff'};padding:12px 26px;border-radius:999px;font-size:26px;font-weight:600;letter-spacing:.06em;text-transform:uppercase}}
.num{{position:absolute;left:88px;bottom:250px;font-size:{220 if len(num) <= 4 else 165}px;font-weight:500;letter-spacing:-.06em;line-height:.85}}
.lab{{position:absolute;left:96px;bottom:150px;width:560px;font-size:40px;line-height:1.15;letter-spacing:-.03em}}
.card{{position:absolute;right:150px;top:120px;width:640px;padding:40px;border-radius:40px;background:#fff;box-shadow:0 30px 80px rgba(0,0,0,.12);transform:rotate(-3deg);display:flex;flex-direction:column;gap:22px}}
.dots{{display:flex;gap:10px}}.dots i{{width:16px;height:16px;border-radius:50%}}
.box{{padding:26px;border-radius:24px;display:flex;flex-direction:column;gap:14px}}.tag{{align-self:start;background:#0449ff;color:#fff;font-size:20px;font-weight:600;padding:6px 16px;border-radius:99px}}
.res{{display:flex;flex-direction:column;gap:12px;padding:10px 4px}}
.tile{{position:absolute;width:190px;height:190px;border-radius:44px;background:#fff;box-shadow:0 20px 50px rgba(0,0,0,.12);display:grid;place-items:center}}
.blob{{position:absolute}}
</style></head><body>
<svg class="blob" style="right:-120px;bottom:-160px" width="520" height="520" viewBox="0 0 22 22"><circle cx="11" cy="11" r="11" fill="{c}" opacity=".18"/></svg>
<svg class="blob" style="left:690px;top:70px" width="60" height="60" viewBox="0 0 22 22"><polygon points="11,0 22,22 0,22" fill="#1fbf5f"/></svg>
<svg class="blob" style="left:760px;bottom:70px" width="54" height="54" viewBox="0 0 22 22"><rect width="22" height="22" fill="#0449ff"/></svg>
<svg class="blob" style="right:70px;top:60px" width="58" height="58" viewBox="0 0 22 22"><path d="M0 22V0a22 22 0 0 1 22 22Z" fill="#8a56ff"/></svg>
<div class="chip">{html.escape(m['category'])}</div>
<div class="num">{html.escape(num)}</div><div class="lab">{html.escape(label)}</div>
<div class="card"><div class="dots"><i style="background:#ff0033"></i><i style="background:#ffc233"></i><i style="background:#1fbf5f"></i></div>{card(kind, c)}</div>
<div class="tile" style="right:700px;top:520px;transform:rotate(-8deg)">{ic(main, 130)}</div>
<div class="tile" style="right:90px;top:560px;transform:rotate(7deg)">{ic(f1, 120)}</div>
<div class="tile" style="right:380px;top:640px;width:150px;height:150px;border-radius:36px;transform:rotate(-4deg)">{ic(f2, 92)}</div>
{f'<div class="tile logo" style="right:735px;top:150px;width:176px;height:176px;border-radius:42px;transform:rotate(7deg)">{logo(b["slug"], 140 if b["slug"] == "coca-cola-ai-christmas" else 104)}</div>' if b["slug"] in LOGO else ""}
</body></html>"""
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(page)
    png = Path(tempfile.gettempdir()) / f"hero-{b['slug']}.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1", "--window-size=1600,900",
                    "--virtual-time-budget=5000", f"--screenshot={png}", f"file://{f.name}"], check=True, capture_output=True)
    out = OUT / f"{b['slug']}.jpg"
    subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "82", str(png), "--out", str(out)], check=True, capture_output=True)
    print("wrote", out.relative_to(ROOT))
