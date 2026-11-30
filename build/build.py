#!/usr/bin/env python3
"""Generates index.html and the work-*.html case study pages.

    python3 build/build.py            # writes the site pages into the repo root

Edit the text in build/content.py, then run this again. No dependencies.
"""
from __future__ import annotations

import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import content as C  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://jerichotinimbang.com"
FONTS = "https://fonts.googleapis.com/css2?family=Instrument+Sans:ital,wght@0,400..700;1,400..700&family=Instrument+Serif:ital@0;1&display=swap"

e = html.escape

I = {
    "ne": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4.5 11.5l7-7M5.5 4.5h6v6"/></svg>',
    "left": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 8H3M7 4L3 8l4 4"/></svg>',
    "right": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4"/></svg>',
    "down": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 2.5v8M4.5 7.5L8 11l3.5-3.5M3 13.5h10"/></svg>',
    "sun": '<svg class="sun" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><circle cx="8" cy="8" r="3"/><path d="M8 1.5v1.6M8 12.9v1.6M1.5 8h1.6M12.9 8h1.6M3.4 3.4l1.1 1.1M11.5 11.5l1.1 1.1M3.4 12.6l1.1-1.1M11.5 4.5l1.1-1.1"/></svg>',
    "moon": '<svg class="moon" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13.5 9.6A5.6 5.6 0 0 1 6.4 2.5a5.6 5.6 0 1 0 7.1 7.1z"/></svg>',
    "play": '<svg viewBox="0 0 12 12" fill="currentColor" aria-hidden="true"><path d="M2.5 1.2v9.6L10.5 6z"/></svg>',
    "info": '<svg viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" aria-hidden="true"><circle cx="9" cy="9" r="7"/><path d="M9 8.2v4.3M9 5.6v.1"/></svg>',
    "in": '<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M3.6 5.9H1.5v8.6h2.1zM2.55 1.5a1.25 1.25 0 1 0 0 2.5 1.25 1.25 0 0 0 0-2.5zM14.5 9.3c0-2.2-1.2-3.6-3.1-3.6-1 0-1.8.5-2.2 1.2V5.9h-2v8.6h2.1V9.9c0-1.1.6-1.8 1.5-1.8s1.5.6 1.5 1.8v4.6h2.2z"/></svg>',
    "ig": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><rect x="2" y="2" width="12" height="12" rx="3.6"/><circle cx="8" cy="8" r="2.8"/><circle cx="11.6" cy="4.4" r=".6" fill="currentColor" stroke="none"/></svg>',
    "gh": '<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M8 1.2a6.8 6.8 0 0 0-2.15 13.25c.34.06.46-.15.46-.33v-1.2c-1.9.42-2.3-.8-2.3-.8-.3-.8-.76-1-.76-1-.62-.43.05-.42.05-.42.69.05 1.05.7 1.05.7.6 1.05 1.6.75 2 .57.06-.44.24-.75.43-.92-1.5-.17-3.1-.76-3.1-3.37 0-.74.27-1.35.7-1.83-.07-.17-.3-.86.07-1.8 0 0 .57-.18 1.87.7a6.5 6.5 0 0 1 3.4 0c1.3-.88 1.87-.7 1.87-.7.37.94.14 1.63.07 1.8.44.48.7 1.09.7 1.83 0 2.62-1.6 3.2-3.11 3.37.24.21.46.62.46 1.26v1.86c0 .18.12.4.47.33A6.8 6.8 0 0 0 8 1.2z"/></svg>',
    "mail": '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="1.8" y="3.2" width="12.4" height="9.6" rx="2"/><path d="M2.4 4.6L8 8.8l5.6-4.2"/></svg>',
    "pin": '<svg class="ic" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 25s8-7 8-13a8 8 0 1 0-16 0c0 6 8 13 8 13z"/><circle cx="14" cy="12" r="3"/></svg>',
    "cap": '<svg class="ic" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 11l11-5 11 5-11 5z"/><path d="M8 13.5V19c2 2 10 2 12 0v-5.5M25 11v6"/></svg>',
    "globe": '<svg class="ic" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><circle cx="14" cy="14" r="10"/><path d="M4 14h20M14 4c3 3 4 6.500 4 10s-1 7-4 10c-3-3-4-6.500-4-10s1-7 4-10z"/></svg>',
    "compass": '<svg class="ic" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="14" cy="14" r="10"/><path d="M18 10l-2.300 5.700L10 18l2.300-5.700z"/></svg>',
    "shape": '<svg class="ic" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="4" width="11" height="11" rx="2.500"/><circle cx="18" cy="18" r="6"/></svg>',
    "window": '<svg class="ic" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3.500" y="5" width="21" height="18" rx="3"/><path d="M3.500 10h21M7 7.500h.1M10 7.500h.1"/></svg>',
    "target": '<svg class="ic" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><circle cx="14" cy="14" r="10"/><circle cx="14" cy="14" r="5.500"/><circle cx="14" cy="14" r="1" fill="currentColor"/></svg>',
    "loop": '<svg class="ic" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 9a9 9 0 0 0-16 3M6 19a9 9 0 0 0 16-3"/><path d="M22 4v5h-5M6 24v-5h5"/></svg>',
    "bars": '<svg class="ic" viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="M5 23V14M11.500 23V5M18 23v-7M24 23V10"/></svg>',
}

MARKS = {
    "mh": '<svg viewBox="0 0 24 16" aria-hidden="true"><rect x=".75" y=".75" width="22.5" height="14.5" fill="none" stroke="#FCFCFA" stroke-width="1.5"/><rect x="1.5" y="8" width="9.5" height="6.5" fill="#FCFCFA"/><rect x="17.5" y="3.5" width="1.6" height="1.6" fill="#D33A1A"/></svg>',
    "windward": '<svg viewBox="0 0 49 40" aria-hidden="true"><path fill="#fff" fill-rule="evenodd" d="M0 0h8.6L17 27 25.400 0H34L22 40H12zM15 0h8.600L32 27 40.400 0H49L37 40H27z"/></svg>',
    "amber": '<svg viewBox="0 0 64 64" fill="none" aria-hidden="true"><defs><linearGradient id="am-g" x1="14" y1="8" x2="50" y2="60" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#F2A93B"/><stop offset="1" stop-color="#C96F15"/></linearGradient></defs><path fill-rule="evenodd" clip-rule="evenodd" d="M9 60V31C9 18.300 19.300 8 32 8s23 10.300 23 23v29h-9.500V31c0-7.500-6-13.500-13.500-13.500S18.500 23.500 18.500 31v29H9Z" fill="url(#am-g)"/><circle cx="32" cy="33" r="7.500" fill="url(#am-g)"/></svg>',
}


# Original glyph set: two-tone solid shapes on a 24 px grid, shown on coloured rounded tiles.
GLYPHS = {
    "brand": '<circle cx="9" cy="9.5" r="6"/><rect x="11.5" y="11.5" width="9" height="9" rx="2.5" opacity=".55"/>',
    "build": '<path d="M3 6.5A2.5 2.5 0 0 1 5.5 4h13A2.5 2.5 0 0 1 21 6.5V8H3z"/><path opacity=".55" d="M3 9.5h18v8a2.5 2.5 0 0 1-2.5 2.5h-13A2.5 2.5 0 0 1 3 17.5z"/>',
    "grow": '<rect x="3.5" y="13" width="4.5" height="7.5" rx="1.5" opacity=".5"/><rect x="9.75" y="8.5" width="4.5" height="12" rx="1.5" opacity=".75"/><rect x="16" y="3.5" width="4.5" height="17" rx="1.5"/>',
    "lens": '<circle cx="12" cy="12" r="9" opacity=".5"/><circle cx="12" cy="12" r="4.5"/>',
    "data": '<ellipse cx="12" cy="6.5" rx="8" ry="3.5"/><path opacity=".7" d="M4 10c0 1.9 3.6 3.5 8 3.5s8-1.6 8-3.5v3.5c0 1.9-3.6 3.5-8 3.5s-8-1.600-8-3.500z"/><path opacity=".45" d="M4 15.5c0 1.9 3.6 3.5 8 3.5s8-1.6 8-3.5V18c0 1.900-3.600 3.500-8 3.500S4 19.900 4 18z"/>',
    "loop": '<path d="M12 3a9 9 0 0 1 9 9h-3.5A5.5 5.5 0 0 0 12 6.5z"/><path opacity=".55" d="M12 21a9 9 0 0 1-9-9h3.5a5.5 5.5 0 0 0 5.5 5.5z"/><circle cx="12" cy="12" r="2.500"/>',
    "target": '<circle cx="12" cy="12" r="9" opacity=".35"/><circle cx="12" cy="12" r="5.5" opacity=".6"/><circle cx="12" cy="12" r="2.2"/>',
    "compass": '<circle cx="12" cy="12" r="9" opacity=".4"/><path d="M16.5 7.5l-2.7 6.3-6.3 2.7 2.7-6.3z"/>',
    "pin": '<path opacity=".55" d="M12 21.5s7-6 7-11.5a7 7 0 1 0-14 0c0 5.5 7 11.5 7 11.5z"/><circle cx="12" cy="10" r="3"/>',
    "cap": '<path d="M2 9.5l10-5 10 5-10 5z"/><path opacity=".55" d="M6 13v4c2 2 10 2 12 0v-4l-6 3z"/>',
    "globe": '<circle cx="12" cy="12" r="9" opacity=".45"/><path d="M12 3c2.7 2.7 4 5.7 4 9s-1.3 6.3-4 9c-2.700-2.700-4-5.700-4-9s1.300-6.300 4-9z"/>',
    "spark": '<path d="M12 2.5l2.3 7.2 7.2 2.300-7.200 2.300-2.300 7.200-2.300-7.200L2.500 12l7.200-2.300z"/>',
    "search": '<circle cx="10.5" cy="10.5" r="6.5" opacity=".5"/><circle cx="10.5" cy="10.5" r="3"/><path d="M15 16.400l1.400-1.400 4.600 4.600-1.400 1.400z"/>',
}


def glyph(name: str) -> str:
    return f'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{GLYPHS[name]}</svg>'


def ict(name: str, colour: str, fg: str = "#fff", size: str = "") -> str:
    return f'<span class="ict {size}" style="--c:{colour};--f:{fg}">{glyph(name)}</span>'


def phone_frame(img: str, alt: str, bar: str = "#fff", eager: bool = False) -> str:
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (
        f'<span class="phone" style="--sb:{bar}"><span class="phone-screen"><span class="phone-sb" aria-hidden="true"><i></i></span>'
        f'<img src="assets/img/work/{img}" alt="{e(alt)}" width="780" height="1712" {load}></span></span>'
    )


DIMS = {"windward-p": (1600, 1000), "cerca-p": (1600, 1131), "mh-p": (1600, 1131), "site-ph": (780, 1712), "site-m": (780, 1560), "site": (1600, 1000)}


def dims(name: str) -> tuple[int, int]:
    for k, v in DIMS.items():
        if k in name:
            return v
    return (1600, 1000)


# ---------- shared chrome ----------
def head(title: str, desc: str, path: str, og: str = "og-image.png") -> str:
    url = f"{SITE}/{path}" if path != "index.html" else f"{SITE}/"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/{og}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="assets/css/site.css">
<script>document.documentElement.classList.add('js');try{{var t=localStorage.getItem('jt-theme');if(t==='light'||t==='dark')document.documentElement.dataset.theme=t}}catch(e){{}}</script>
</head>
<body>
"""


def nav(home: bool) -> str:
    p = "" if home else "index.html"
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="nav">
  <nav class="nav-in" aria-label="Main">
    <a class="nav-brand" href="{p or '#top'}"><img src="assets/img/portrait-card.webp" alt="" width="60" height="60"><span>Jericho Tinimbang</span></a>
    <div class="nav-links">
      <a href="{p}#work">Work</a>
      <a class="opt" href="{p}#about">About</a>
      <a class="opt" href="{p}#craft">Craft</a>
      <a href="{p}#experience">R&eacute;sum&eacute;</a>
      <a href="{p}#contact">Contact</a>
    </div>
    <button class="theme" type="button" aria-label="Switch between light and dark">{I['sun']}{I['moon']}</button>
  </nav>
</header>
"""


def footer() -> str:
    return f"""<footer class="foot wrap">
  <div class="foot-pill rv">
    <span><span aria-hidden="true">&#127469;&#127482;</span> <span class="muted">Remotely crafted from Budapest.</span></span>
    <span class="foot-links">
      <a href="{C.LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>
      <a href="{C.INSTAGRAM}" target="_blank" rel="noopener">Instagram</a>
      <a href="{C.GITHUB}" target="_blank" rel="noopener">GitHub</a>
      <a href="{C.RESUME}">R&eacute;sum&eacute;</a>
    </span>
    <span class="muted">&copy; 2026 Jericho Tinimbang</span>
  </div>
</footer>
<script src="assets/js/site.js" defer></script>
</body>
</html>
"""


# ---------- small builders ----------
def chips(items, cls="") -> str:
    out = []
    for it in items:
        c, label = (it if isinstance(it, tuple) else ("", it))
        out.append(f'<span class="chip {c}">{label}</span>')
    return f'<div class="chips {cls}">' + "".join(out) + "</div>"


def browser(img: str, alt: str, url: str, dark: bool = False, eager: bool = False, href: str = "") -> str:
    w, h = dims(img)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    tag, attrs = ("a", f' href="{href}"') if href else ("div", "")
    return (
        f'<{tag} class="browser{" is-dark" if dark else ""}"{attrs}>'
        f'<span class="browser-bar"><span class="lights" aria-hidden="true"><i></i><i></i><i></i></span><span class="browser-url">{e(url)}</span></span>'
        f'<span class="browser-shot"><img src="assets/img/work/{img}" alt="{e(alt)}" width="{w}" height="{h}" {load}></span></{tag}>'
    )


def shot(img: str, cap: str, full: bool = False) -> str:
    w, h = dims(img)
    return (
        f'<button type="button" class="shot rv{" full" if full else ""}" data-lb="assets/img/work/{img}" data-cap="{e(cap)}">'
        f'<img src="assets/img/work/{img}" alt="{e(cap)}" width="{w}" height="{h}" loading="lazy" decoding="async"></button>'
    )


def gallery(items) -> str:
    out = []
    for it in items:
        img, cap = it[0], it[1]
        out.append(shot(img, cap, full=len(it) > 2 and it[2]))
    return '<div class="gallery">' + "".join(out) + "</div>"


def phone(img: str, cap: str, bar: str = "#fff") -> str:
    return f'<button type="button" class="phone-fig rv" data-lb="assets/img/work/{img}" data-cap="{e(cap)}">{phone_frame(img, cap, bar)}</button>'


def P(*paras) -> str:
    return "".join(f'<p class="rv">{p}</p>' for p in paras)


def UL(items) -> str:
    return '<ul class="rv">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def pull(text: str, src: str = "") -> str:
    s = f"<small>{src}</small>" if src else ""
    return f'<p class="pull rv">{text}{s}</p>'


def ladder(items) -> str:
    return '<ol class="ladder rv">' + "".join(f"<li><div><b>{a}</b> <span>{b}</span></div></li>" for a, b in items) + "</ol>"


def swatches(items) -> str:
    out = []
    for name, hx, ink in items:
        out.append(f'<div style="background:{hx};color:{ink}"><b>{name}</b><span>{hx}</span></div>')
    return '<div class="swatches rv" role="img" aria-label="Colour palette">' + "".join(out) + "</div>"


def note(text: str) -> str:
    return f'<div class="note rv">{I["info"]}<p>{text}</p></div>'


def code(text: str) -> str:
    return f'<pre class="code rv" tabindex="0"><code>{text}</code></pre>'


def bars(rows) -> str:
    out = []
    for label, before, after, wb, wa in rows:
        out.append(
            f'<div class="bar-row"><div class="lab"><span>{label}</span><span class="num"><span class="muted">{before}</span> &rarr; <b>{after}</b></span></div>'
            f'<div class="bar"><i style="--w:{wb}%"></i></div><div class="bar"><i class="now" style="--w:{wa}%"></i></div></div>'
        )
    return '<div class="bars rv">' + "".join(out) + '<p class="tiny muted">Grey is before, blue is after.</p></div>'


BLOCKS = {"p": P, "ul": UL, "pull": pull, "ladder": ladder, "swatches": swatches, "note": note, "gallery": gallery, "phone": phone, "code": code, "bars": bars}


def render_blocks(blocks) -> str:
    out = []
    for b in blocks:
        kind, *args = b
        if kind == "raw":
            out.append(args[0])
        elif kind == "p":
            out.append(P(*args))
        else:
            out.append(BLOCKS[kind](*args))
    return "\n".join(out)


# ---------- case study page ----------
def case_page(c: dict, nxt: dict, prev: dict) -> str:
    grey, black = c["h1"]
    links = "".join(
        f'<a class="btn lg{" ghost" if i else ""}" href="{href}" target="_blank" rel="noopener">{label} {I["ne"]}</a>' for i, (label, href) in enumerate(c.get("links", []))
    )
    meta = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in c["meta"])
    facts = "".join(f'<div class="fact rv"><b class="num">{n}</b><span>{label}</span></div>' for n, label in c["facts"])
    chapters = []
    for ch in c["chapters"]:
        chapters.append(
            f'<section class="chapter"><div class="chapter-h"><p class="eyebrow">{ch["eyebrow"]}</p><h2>{ch["title"]}</h2></div>'
            f'<div class="chapter-b">{render_blocks(ch["blocks"])}</div></section>'
        )
    hero = c.get("hero")
    hero_html = f'<div class="mount" style="--i:2;transform-origin:50% 0">{browser(hero[0], hero[1], hero[2], dark=len(hero) > 3 and hero[3], eager=True)}</div>' if hero else ""
    body = f"""<main id="main">
<div class="wrap">
  <header class="case-hero">
    <a class="back" href="index.html#work">{I['left']} All work</a>
    {chips(c['chips'])}
    <h1 class="h1 mount"><span class="g">{grey}</span><br>{black}</h1>
    <p class="lead mount" style="--i:1">{c['lede']}</p>
    {f'<div class="row mount" style="--i:1">{links}</div>' if links else ''}
  </header>
  {hero_html}
  <dl class="meta" style="margin-top:clamp(28px,4vw,56px)">{meta}</dl>
  <div class="facts" data-stagger style="margin-top:var(--gap)">{facts}</div>
  {''.join(chapters)}
  <section class="sec">
    <div class="next" data-stagger>
      <a class="rv" href="work-{prev['slug']}.html"><span class="eyebrow">Previous</span><span class="h3">{prev['name']}</span></a>
      <a class="go rv" href="work-{nxt['slug']}.html"><span class="eyebrow">Next case study</span><span class="h3">{nxt['name']}</span></a>
    </div>
  </section>
</div>
</main>
"""
    return head(f"{c['name']} case study | Jericho Tinimbang", c["desc"], f"work-{c['slug']}.html") + nav(False) + body + footer()


# ---------- home ----------
def home() -> str:
    ext = ' target="_blank" rel="noopener"'

    def im(src: str, alt: str = "", w: int = 480, h: int = 480, eager: bool = False) -> str:
        load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
        return f'<img src="assets/img/{src}" alt="{e(alt)}" width="{w}" height="{h}" {load}>'

    def fly(spec: str, small: str = "") -> str:
        return f' data-fly="{spec}"' + (f' data-fly-s="{small}"' if small else "")

    def pill(cls: str, icon: str, label: str, action: str, href: str, spec: str = "", btn: str = "blue", small: str = "") -> str:
        attr = fly(spec, small) if spec else ' data-rel="0,200,0,1"'
        return (
            f'<a class="blk c2 r1 blk-pill" href="{href}"{ext}{attr}>'
            f'<span class="ico {cls}">{I[icon]}</span><span class="grow">{label}</span><span class="btn sm {btn}">{action}</span></a>'
        )

    deck = "".join(
        f'<span class="deck-card" style="--k:{k}" data-k="{k}" data-cap="{e(cap)}">{im(f"work/{name}.webp", cap, 800, 800, eager=k == 0)}</span>'
        for k, (name, cap) in enumerate(C.DECK)
    )
    minis = "".join(f'<span class="ict" style="--c:{c};--f:{f}">{glyph(g)}</span>' for g, c, f in C.MINI_ICONS)

    grid = "".join([
        f'<div class="blk c4 r1 blk-head" data-rel="0,-90,0,1.2,0">{C.GRID_HEAD}</div>',
        f'<a class="blk blk-tile" href="work-mcmurry-hughes.html" aria-label="McMurry &amp; Hughes case study"{fly("16,24,-24", "10,84,-24")}>{MARKS["mh"]}<span class="tag">McMurry &amp; Hughes</span></a>',
        f'<a class="blk blk-tile navy" href="work-cerca-talent.html" aria-label="Cerca Talent case study"{fly("64,9,8", "92,82,8")}><img src="assets/img/work/cerca-icon.svg" alt="" width="100" height="100"><span class="tag">Cerca Talent</span></a>',
        f'<a class="blk blk-tile light" href="work-amber-studios.html" aria-label="Amber Studios case study"{fly("4,90,19", "-8,108,19")}>{MARKS["amber"]}<span class="tag">Amber Studios</span></a>',
        f'<a class="blk blk-tile" href="work-windward.html" aria-label="Windward Recruiting case study"{fly("85,48,38", "52,96,38")}>{MARKS["windward"]}<span class="tag">Windward</span></a>',
        pill("in", "in", "Jericho Tinimbang", "Connect", C.LINKEDIN, "82,20,24", small="122,10,24"),
        pill("ig", "ig", "@jerichocarlo.at", "Follow", C.INSTAGRAM, "15,61,-22", small="-22,68,-22"),
        f'<button type="button" class="blk c2 r4 deck" aria-label="Brand work. Click to see the next piece."{fly("86,90,8", "100,122,8")}>{deck}<span class="deck-cap"></span></button>',
        f'<button type="button" class="blk r4 blk-tall" data-lb="assets/img/work/mh-site-ph.webp" data-cap="McMurry &amp; Hughes on a phone"{fly("34,5,-6", "8,-2,-6")}>{phone_frame("mh-site-ph.webp", "McMurry & Hughes site on a phone", "#fcfcfa", eager=True)}</button>',
        f'<a class="blk blk-img" href="{C.INSTAGRAM}"{ext} aria-label="Photography on Instagram"{fly("31,93,-8", "28,112,-8")}>{im("ig/ig-02.webp", "The Hungarian Parliament at golden hour", 720, 540)}<span class="tag"><span class="ico ig">{I["ig"]}</span>Photo</span></a>',
        f'<a class="blk blk-icons" href="#stack" aria-label="What I do"{fly("57,97,10", "70,114,10")}>{minis}</a>',
        pill("gh", "gh", "github.com/jerichocarloat", "View", C.GITHUB, btn="dark"),
        f'<a class="blk c2 r1 blk-pill" href="{C.RESUME}" data-rel="0,200,0,1"><span class="ico ml">{I["down"]}</span><span class="grow">R&eacute;sum&eacute;, one page</span><span class="btn sm dark">PDF</span></a>',
    ])
    notes = "".join([
        f'<div class="blk blk-note text w2" data-rel="0,200,0,1"><p class="eyebrow" style="font-size:12px">Who I am</p>{"".join(f"<p>{p}</p>" for p in C.ABOUT)}</div>',
    ] + [
        f'<div class="blk blk-note" data-rel="0,200,0,1">{ict(g, c, f)}<div class="stack" style="--s:6px"><h3>{t}</h3><p>{d}</p></div></div>' for g, c, f, t, d in C.NOTES
    ])

    previews = []
    for n, w in enumerate(C.WORK):
        facts = "".join(f'<div><b class="num">{a}</b><span>{b}</span></div>' for a, b in w["facts"])
        href = f'work-{w["slug"]}.html'
        wd, ht = dims(w["img"])
        previews.append(
            f'<span class="pv-mark"></span><article class="pv{" is-dark" if w.get("dark") else ""}" style="--z:{n + 1}">'
            f'<header class="pv-bar"><h3 class="pv-title">{w["name"]} {chips(w["chips"])}</h3><a class="btn sm outline" href="{href}">Case study</a></header>'
            f'<a class="pv-shot" href="{href}" aria-label="{e(w["alt"])}, open the case study"><img src="assets/img/work/{w["img"]}" alt="{e(w["alt"])}" width="{wd}" height="{ht}" loading="lazy" decoding="async"></a>'
            f'<footer class="pv-foot"><p>{w["blurb"]}</p><div class="facts-inline">{facts}</div></footer></article>'
        )

    pcards = []
    for i, (name, g, c, f, vis, items) in enumerate(C.PILLARS):
        body = "".join(f'<div class="pcard-item"><h3>{t}</h3><p>{d}</p>{chips(ch)}</div>' for t, d, ch in items)
        if vis[0] == "img":
            top = f'<div class="pcard-img">{im(vis[1], vis[2], 800, 500)}</div>'
        else:
            bars_ = "".join(
                f'<div class="mbar"><div class="lab"><span>{lab}</span><span class="num"><s>{a}</s> {b}</span></div><div class="trk"><i style="--w:{wa}%"></i><i class="now" style="--w:{wb}%"></i></div></div>'
                for lab, a, b, wa, wb in vis[1]
            )
            top = f'<div class="pcard-img chart" role="img" aria-label="{e(vis[2])}"><span class="chart-tag">Same budget, before and after</span>{bars_}</div>'
        pcards.append(
            f'<article class="pcard" data-rise="{200 - i * 40}" data-spring>{top}'
            f'<div class="pcard-body"><div class="row" style="--s:12px">{ict(g, c, f)}<h3 class="pcard-name">{name}</h3></div>{body}</div></article>'
        )

    dcards = "".join(
        f'<div class="dcard" style="--x:{x};--y:{y}" data-rise="{rise}" data-spring><div class="dcard-in" style="--rot:{rot}deg"><b class="num">{big}</b><span>{txt}</span><small>{src}</small></div></div>'
        for big, txt, src, x, y, rot, rise in C.DCARDS
    )

    rows = []
    for i, row in enumerate(C.ROWS):
        tiles = "".join(
            f'<button type="button" class="tile" style="aspect-ratio:{w}/{h}" data-lb="assets/img/{full}" data-cap="{e(cap)}"><img src="assets/img/{src}" alt="{e(cap)}" width="{w}" height="{h}" loading="lazy" decoding="async"></button>'
            for src, full, cap, w, h in row
        )
        rows.append(f'<div class="srow {"r" if i % 2 else "l"}">{tiles}</div>')

    igt = "".join(
        f'<a class="igt{" tall" if tall else ""}" href="{C.INSTAGRAM}"{ext}>{im(f"ig/{name}.webp", cap, w, h)}<span class="igt-cap">{cap}</span></a>'
        for name, cap, w, h, tall in C.IG
    )

    def feat(f: dict) -> str:
        v = f["vis"]
        if v[0] == "img":
            chips_ = "".join(f"<span>{s}</span>" for s in v[3])
            vis = f'<span class="feat-vis"><span class="feat-img">{im(v[1], v[2], 480, 480)}</span><span class="steps">{chips_}</span></span>'
        elif v[0] == "bars":
            vis = '<span class="feat-vis">' + "".join(
                f'<span class="mbar"><span class="lab"><span>{lab}</span><span class="num"><s>{a}</s> {b}</span></span><span class="trk"><i style="--w:{wa}%"></i><i class="now" style="--w:{wb}%"></i></span></span>' for lab, a, b, wa, wb in v[1]
            ) + "</span>"
        else:
            vis = f'<span class="feat-vis"><span class="meter" style="--w:{v[1]}%"><i></i></span><span class="meter-lab"><span>{v[2]}</span><span>{v[3]}</span></span></span>'
        return (
            f'<a class="feat {f["cls"]} rv" href="{f["href"]}"><span class="kind"><span class="row" style="--s:10px">{ict(f["icon"][0], f["icon"][1], f["icon"][2], "sm")}<span>{f["kind"]}</span></span><span class="go">{I["ne"]}</span></span>'
            f'{vis}<span class="feat-main"><b class="num">{f["big"]}</b><span><h3>{f["name"]}</h3><p>{f["txt"]}</p></span></span></a>'
        )

    feats = "".join(feat(f) for f in C.FEATURES)

    xp = "".join(
        f'<div class="xp-item"><div class="row between" style="--s:6px"><h4>{org}</h4><span class="when num">{when}</span></div><p style="color:var(--fg)">{role}</p><p>{txt}</p></div>'
        for org, role, when, txt in C.XP
    )
    certs = "".join(f'<a class="chip line" href="{href}" target="_blank" rel="noopener">{label} {I["ne"]}</a>' for label, href in C.CERTS)
    edu = "".join(f'<div class="xp-item"><div class="row between" style="--s:6px"><h4>{a}</h4><span class="when num">{c}</span></div><p>{b}</p></div>' for a, b, c in C.EDU)

    body = f"""<main id="main">
<section class="hero" id="top">
  <div class="hero-text">
    <p class="wordmark">Jericho Tinimbang</p>
    <h1 class="h1"><span class="g">Brand, web, ads &amp; data.</span><br>One marketer.</h1>
  </div>
  <div class="hero-cta">
    <a class="btn lg" href="#work">See the work</a>
    <a class="link" href="{C.RESUME}">Download r&eacute;sum&eacute;</a>
  </div>
</section>

<section class="profile wrap" id="about">
  <div class="profile-id">
    <div class="avatar">{im('avatar.webp', 'Jericho Tinimbang', 600, 600, eager=True)}</div>
    <h2 class="name">Jericho<br>Tinimbang</h2>
    <p class="bio">A full-stack marketer who came in through art.</p>
    {chips([('', '<i class="dot"></i>Open to marketing roles'), ('line', 'Budapest or remote')])}
  </div>
  <div class="pgrid-wrap"><div class="pgrid">{grid}</div><div class="pnotes">{notes}</div></div>
</section>

<section class="wrap" id="work">
  <div class="center" style="padding-block:clamp(56px,9vw,120px) 0">
    <h2 class="h2"><span class="g">Five brands.</span><br>Strategy to working site.</h2>
    <p class="lead">One paid engagement and four pitch concepts. Each one starts with the positioning and ends with a site you can click through.</p>
  </div>
  <div class="previews">{''.join(previews)}</div>
</section>

<section class="wrap" id="stack" style="padding-block:var(--gap)">
  <div class="panel stairs-panel" data-rise="360">
    <div class="stairs-top"><h2 class="h3">One person,</h2><p class="lead" style="max-width:34ch">Most teams hire three people for this. I plan it, build it and measure it myself.</p></div>
    <div class="stairs">{''.join(pcards)}</div>
    <p class="h3 stairs-end">the full stack</p>
  </div>
</section>

<section class="wrap" id="results" style="padding-bottom:var(--gap)">
  <div class="duo">
    <div class="panel drag-area">{dcards}<span class="drag-hint">Drag the cards around.</span></div>
    <div class="panel duo-copy">
      <p class="eyebrow">Measured results</p>
      <h2 class="h2">And the numbers moved</h2>
    </div>
  </div>
</section>

<section id="craft">
  <div class="wrap"><div class="panel pad-l center">
    <h2 class="h3">Made by hand</h2>
    <p class="lead">Brand systems, campaign design and photography. I make the creative myself, and that eye is a big part of why the marketing works.</p>
    <a class="link" href="{C.INSTAGRAM}"{ext}>See more on Instagram</a>
  </div></div>
  <div class="wrap"><div class="rows">{''.join(rows)}</div></div>
  <div class="wrap"><div class="panel pad-l center" data-rise="200" id="film">
    <h2 class="h3">And behind the camera too</h2>
    <p class="lead">{C.CAMERA}</p>
    <div class="igrid">{igt}
      <a class="igt follow" href="{C.INSTAGRAM}"{ext}><span class="ico ig">{I['ig']}</span><span class="stack" style="--s:2px"><b>@jerichocarlo.at</b><span>Photo and video on Instagram</span></span><span class="btn sm blue">Follow</span></a>
    </div>
  </div></div>
</section>

<section class="wrap" id="cases" style="padding-block:clamp(24px,4vw,40px)">
  <div class="features" data-stagger>{feats}</div>
</section>

<section class="wrap" id="experience">
  <div class="resume">
    <div class="resume-copy">
      <h2 class="h2">Hire one.<br>Get the stack.</h2>
      <p class="lead">Fintech, agency, recruiting and freelance.<br>The short version is on the cards.<br>The full r&eacute;sum&eacute; is one page.</p>
      <div class="row"><a class="btn lg" href="{C.RESUME}">Download r&eacute;sum&eacute; {I['down']}</a></div>
      <button type="button" class="link" data-swap data-a="Show education and certificates" data-b="Show experience" aria-pressed="false">Show education and certificates</button>
    </div>
    <div class="cards2">
      <div class="rcard is-back"><span class="rcard-tag">SCHOOL</span><h3>Education</h3><p class="sub">And the certificates</p>{edu}<div class="xp-item"><h4>Certificates</h4><div class="chips" style="margin-top:6px">{certs}</div></div></div>
      <div class="rcard is-front"><span class="rcard-tag">WORK</span><h3>Experience</h3><p class="sub">2020 to 2026</p>{xp}</div>
    </div>
  </div>
</section>

<section class="wrap" id="contact" style="padding-bottom:var(--gap)">
  <div class="panel pad-l center">
    <h2 class="h3"><span class="g">Got a brand, a site or a funnel</span><br>that needs one owner?</h2>
    <p class="lead">Tell me what you are building and where it is stuck.</p>
    <div class="mail"><span id="mail">{C.EMAIL}</span><button class="btn sm" type="button" data-copy="{C.EMAIL}" data-target="#mail">Copy</button></div>
    <div class="row" style="justify-content:center"><a class="btn lg dark" href="{C.LINKEDIN}"{ext}>Message me on LinkedIn {I['ne']}</a><a class="btn lg ghost" href="mailto:{C.EMAIL}" style="background:var(--card)">Open email app</a></div>
  </div>
</section>
</main>
"""
    ld = (
        '<script type="application/ld+json">{"@context":"https://schema.org","@type":"Person","name":"Jericho Carlo Tinimbang","jobTitle":"Full-stack Marketer",'
        f'"url":"{SITE}/","address":{{"@type":"PostalAddress","addressLocality":"Budapest","addressCountry":"HU"}},"sameAs":["{C.LINKEDIN}","{C.INSTAGRAM}","{C.GITHUB}"]}}</script>\n'
    )
    return head(C.HOME_TITLE, C.HOME_DESC, "index.html") + ld + nav(True) + body + footer()


def fragment(page: str) -> str:
    """Artifact preview: page content without the document wrapper."""
    body = page.split("<body>", 1)[1].rsplit("</body>", 1)[0]
    return (
        '<title>Jericho Tinimbang Portfolio</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n'
        f'<link rel="stylesheet" href="{FONTS}">\n<link rel="stylesheet" href="assets/css/site.css">\n'
        "<script>document.documentElement.classList.add('js')</script>\n" + body
    )


def main() -> None:
    out = {"index.html": home()}
    cases = C.CASES
    for i, c in enumerate(cases):
        out[f"work-{c['slug']}.html"] = case_page(c, cases[(i + 1) % len(cases)], cases[i - 1])
    for name, text in out.items():
        (ROOT / name).write_text(text, encoding="utf-8")
        print(f"wrote {name} ({len(text) // 1024} KB)")
    if len(sys.argv) > 2 and sys.argv[1] == "--preview":
        prev = Path(sys.argv[2])
        prev.mkdir(parents=True, exist_ok=True)
        (prev / "portfolio.html").write_text(fragment(out["index.html"]), encoding="utf-8")
        print(f"wrote preview fragment to {prev / 'portfolio.html'}")


if __name__ == "__main__":
    main()
