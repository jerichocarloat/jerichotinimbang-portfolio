#!/usr/bin/env python3
"""Jericho Tinimbang LinkedIn kit: turn a post spec (JSON) into on-brand slides.

    python3 tools/render.py specs/examples/01-statement.json      render one post
    python3 tools/render.py specs/examples/*.json                 render several
    python3 tools/render.py my-post.json --check                  lint only, write nothing
    python3 tools/render.py --elements chart                      search the element kit
    python3 tools/render.py --templates                           list templates and their fields

Output goes to out/<slug>/ : slide-NN.svg, slide-NN.png, carousel.pdf (2+ slides), caption.txt, preview.html.
SVG and preview.html need only Python 3. PNG and PDF need Playwright (Python or Node) with Chromium.
The script refuses copy that does not fit a template: shorten the copy, never shrink the type by hand.
"""
import argparse
import base64
import json
import re
import shutil
import subprocess
import sys
from html import escape
from pathlib import Path

KIT = Path(__file__).resolve().parents[1]
W, H = 1080, 1350
MARGIN = 72
CONTENT = W - 2 * MARGIN          # 936

# ------------------------------------------------------------------ colour
RED, BLUE, GREEN, VIOLET = "#ff0033", "#0449ff", "#1fbf5f", "#8a56ff"
YELLOW, ORANGE, PINK, SKY = "#ffc233", "#ff7a00", "#ff7ab8", "#35c2ff"
INK, PAPER, PANEL, GREY, COPY = "#1a1a1a", "#ffffff", "#f5f5f5", "#808080", "#4d4d4d"
COLOURS = {"red": RED, "blue": BLUE, "green": GREEN, "violet": VIOLET, "yellow": YELLOW, "orange": ORANGE,
           "pink": PINK, "sky": SKY, "ink": INK, "paper": PAPER}
CYCLE = [RED, BLUE, GREEN, VIOLET]

GROUNDS = {
    # name:        background, text, body copy, small labels, muted headline, card, signature colour (None = four colours), default accent
    "paper":       dict(bg=PAPER, fg=INK, copy=COPY, mute=GREY, soft=GREY, card=PANEL, mono=None, accent=RED, dot="#d9d9d9"),
    "panel":       dict(bg=PANEL, fg=INK, copy=COPY, mute=GREY, soft=GREY, card=PAPER, mono=None, accent=VIOLET, dot="#d9d9d9"),
    "ink":         dict(bg=INK, fg=PAPER, copy="#b3b3b3", mute="#909090", soft="#909090", card="#2b2b2b", mono=None, accent=YELLOW, dot="#4d4d4d"),
    "blue":        dict(bg=BLUE, fg=PAPER, copy=PAPER, mute="#b9c8ff", soft="#b9c8ff", card="#033ad0", mono=PAPER, accent=YELLOW, dot="#5c86ff"),
    "red":         dict(bg=RED, fg=PAPER, copy=PAPER, mute="#ffc2cc", soft="#ffc2cc", card="#d6002b", mono=PAPER, accent=YELLOW, dot="#ff6685"),
    "violet":      dict(bg=VIOLET, fg=PAPER, copy=PAPER, mute="#e3d6ff", soft="#e3d6ff", card="#7343e6", mono=PAPER, accent=YELLOW, dot="#b294ff"),
    "green":       dict(bg=GREEN, fg=INK, copy=INK, mute="#0b5c2b", soft="#0b5c2b", card="#48d483", mono=INK, accent=PAPER, dot="#17994b"),
    "yellow":      dict(bg=YELLOW, fg=INK, copy=INK, mute="#6b5200", soft="#7a5f00", card="#ffd670", mono=INK, accent=RED, dot="#d9a31f"),
    "tint-violet": dict(bg="#e6dcff", fg=INK, copy=COPY, mute="#6f55b5", soft="#6f55b5", card=PAPER, mono=INK, accent=VIOLET, dot="#c4b0f5"),
    "tint-blue":   dict(bg="#d6e0ff", fg=INK, copy=COPY, mute="#3f5cc0", soft="#3f5cc0", card=PAPER, mono=INK, accent=BLUE, dot="#aabcf5"),
    "tint-green":  dict(bg="#d3f4e0", fg=INK, copy=COPY, mute="#1f7a45", soft="#1f7a45", card=PAPER, mono=INK, accent=BLUE, dot="#a3dcb9"),
    "tint-red":    dict(bg="#ffd6de", fg=INK, copy=COPY, mute="#b3324d", soft="#b3324d", card=PAPER, mono=INK, accent=RED, dot="#f5aab8"),
    "tint-yellow": dict(bg="#fff0c7", fg=INK, copy=COPY, mute="#7a5f00", soft="#7a5f00", card=PAPER, mono=INK, accent=RED, dot="#ecd592"),
}
SANS = "'Instrument Sans', 'Helvetica Neue', Arial, sans-serif"
SERIF = "'Instrument Serif', Georgia, serif"


def lum(hexc):
    v = [int(hexc[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    v = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in v]
    return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]


def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def on(col):
    """Text colour that reads on a flat brand colour."""
    return INK if contrast(INK, col) >= contrast(PAPER, col) + 1.5 or col in (GREEN, YELLOW, PINK, SKY, ORANGE) else PAPER


class SpecError(Exception):
    pass


# ------------------------------------------------------------------ text engine
METRICS = json.loads((KIT / "tools" / "metrics.json").read_text(encoding="utf-8"))


def parse(markup):
    """'Most *campaigns*\\n~muted~' -> paragraphs -> words -> [(text, style)].  style: '' | 'accent' | 'mute'."""
    paras, words, word, buf, style = [], [], [], "", ""

    def flush_seg():
        nonlocal buf
        if buf:
            word.append((buf, style))
            buf = ""

    def flush_word():
        nonlocal word
        flush_seg()
        if word:
            words.append(word)
            word = []

    for ch in str(markup):
        if ch == "*":
            flush_seg()
            style = "" if style == "accent" else "accent"
        elif ch == "~":
            flush_seg()
            style = "" if style == "mute" else "mute"
        elif ch == "\n":
            flush_word()
            paras.append(words)
            words = []
        elif ch == " ":
            flush_word()
        else:
            buf += ch
    flush_word()
    paras.append(words)
    if style:
        raise SpecError(f"Unclosed {'*' if style == 'accent' else '~'} in: {markup!r}")
    return paras


class Type:
    """One text style: size, weight, base face, tracking, and how accents are drawn."""

    def __init__(self, size, weight=400, base="sans", track=-0.04, lh=1.08, serif_accent=True):
        self.size, self.weight, self.base, self.track, self.lh, self.serif_accent = size, weight, base, track, lh, serif_accent

    def face(self, style):
        if self.base == "serif" or (style == "accent" and self.serif_accent):
            return "serif-i", (-0.01 if self.base == "sans" else self.track)
        return f"sans-{self.weight}", self.track

    def seg_w(self, text, style):
        key, track = self.face(style)
        m = METRICS[key]
        missing = [c for c in text if c not in m]
        if missing:
            raise SpecError(f"Character(s) {''.join(sorted(set(missing)))!r} are not in the brand fonts. Rewrite without them "
                            f"(for example write 'PHP 219M', not the peso sign; use -> only in footers).")
        return sum(m[c] for c in text) * self.size / 1000 + track * self.size * len(text)

    def word_w(self, word):
        return sum(self.seg_w(t, s) for t, s in word)

    def space_w(self):
        return METRICS[f"sans-{self.weight}" if self.base == "sans" else "serif-i"][" "] * self.size / 1000 + self.track * self.size

    def line_w(self, line):
        return sum(self.word_w(w) for w in line) + self.space_w() * max(len(line) - 1, 0)


def wrap(paras, ty, maxw):
    lines = []
    for words in paras:
        cur = []
        for w in words:
            if cur and ty.line_w(cur + [w]) > maxw:
                lines.append(cur)
                cur = [w]
            else:
                cur.append(w)
        lines.append(cur)
    return lines


def balanced(paras, ty, maxw):
    """Greedy wrap, then narrow the measure while the line count holds, so lines come out even."""
    base = wrap(paras, ty, maxw)
    lo, hi, best = maxw * 0.45, maxw, base
    for _ in range(12):
        mid = (lo + hi) / 2
        trial = wrap(paras, ty, mid)
        if len(trial) == len(base) and max(ty.line_w(l) for l in trial) <= mid:
            best, hi = trial, mid
        else:
            lo = mid
    return best


def fit(markup, sizes, maxw, max_lines, what, make=lambda s: Type(s), balance=True, ok=None, slack=1.015):
    """Largest size at which the copy fits. ok(lines, ty) may add layout rules. Raises SpecError with what to do."""
    paras = parse(markup)
    if not any(paras):
        raise SpecError(f"{what}: text is empty.")
    worst, need_lines = "", 0
    for s in sizes:
        ty = make(s)
        lines = (balanced if balance else wrap)(paras, ty, maxw * slack)
        widest = max(ty.line_w(l) for l in lines)
        if widest > maxw * slack:
            worst = "one word or forced line is wider than the layout"
            continue
        if len(lines) > max_lines:
            worst, need_lines = f"needs {len(lines)} lines, the layout holds {max_lines}", len(lines)
            continue
        if ok:
            why = ok(lines, ty)
            if why:
                worst = why
                continue
        return ty, lines
    n = sum(len(t) for p in paras for w in p for t, _ in w) + sum(max(len(p) - 1, 0) for p in paras)
    target = int(n * max_lines / need_lines * 0.9) if need_lines else int(n * 0.75)
    raise SpecError(f"{what}: copy does not fit ({worst}). It is {n} characters; cut it to about {target} and try again.")


def draw(x, y, lines, ty, fill, accent=None, mute=None, anchor="start", op=None):
    """SVG <text>. y is the first baseline."""
    out = []
    for i, line in enumerate(lines):
        runs = []
        for j, word in enumerate(line):
            segs = list(word) if j == 0 else [(" ", "")] + list(word)
            for txt, st in segs:
                if runs and runs[-1][1] == st:
                    runs[-1] = (runs[-1][0] + txt, st)
                else:
                    runs.append((txt, st))
        spans = ""
        for txt, st in runs:
            a = ""
            if st == "accent":
                a += f' fill="{accent or fill}"'
                if ty.base == "sans" and ty.serif_accent:
                    a += f' font-family="{SERIF}" font-style="italic" font-weight="400" letter-spacing="-0.01em"'
            elif st == "mute":
                a += f' fill="{mute or fill}"'
            spans += f"<tspan{a}>{escape(txt)}</tspan>"
        out.append(f'<tspan x="{x}" y="{y + i * ty.size * ty.lh:.1f}">{spans}</tspan>')
    fam, style = (SERIF, "italic") if ty.base == "serif" else (SANS, "normal")
    o = f' opacity="{op}"' if op else ""
    return (f'<text font-family="{fam}" font-size="{ty.size}" font-weight="{ty.weight}" font-style="{style}" fill="{fill}" '
            f'text-anchor="{anchor}" letter-spacing="{ty.track}em"{o} xml:space="preserve">' + "".join(out) + "</text>")


def one(x, y, text, size, fill, weight=400, anchor="start", track=-0.01, base="sans"):
    ty = Type(size, weight, base, track)
    return draw(x, y, wrap(parse(text.replace("*", "").replace("~", "")), ty, 10 ** 6), ty, fill, anchor=anchor)


def last_base(y, lines, ty):
    return y + (len(lines) - 1) * ty.size * ty.lh


# ------------------------------------------------------------------ elements
_INDEX = json.loads((KIT / "assets" / "elements" / "elements.json").read_text(encoding="utf-8"))
_BY = {}
for _it in _INDEX:
    _BY[_it["name"].lower()] = _it
    _BY[str(_it["id"])] = _it
    _BY[_it["file"].lower()] = _it
    _BY[_it["file"][:-4].lower()] = _it
_uid = [0]
INTENDED = {("Smile", YELLOW)}      # on yellow only the face lines show: that is the end-card reference


def element_inner(name):
    it = _BY.get(str(name).strip().lower())
    if not it:
        import difflib
        close = difflib.get_close_matches(str(name).lower(), [e["name"].lower() for e in _INDEX], 5, 0.55)
        raise SpecError(f"No element called {name!r}." + (f" Close: {', '.join(close)}." if close else "") + " Search with: render.py --elements <word>")
    svg = (KIT / "assets" / "elements" / "svg" / it["file"]).read_text(encoding="utf-8")
    inner = svg[svg.index(">") + 1: svg.rindex("</svg>")]
    _uid[0] += 1
    ids = set(re.findall(r'id="([^"]+)"', inner))
    for i in ids:                                   # the same element can sit on a slide twice
        inner = inner.replace(f'id="{i}"', f'id="{i}-u{_uid[0]}"').replace(f"url(#{i})", f"url(#{i}-u{_uid[0]})").replace(f'href="#{i}"', f'href="#{i}-u{_uid[0]}"')
    return it, inner, svg


def place(spec, x, y, size, rot, g, warn):
    """spec: 'Megaphone' or {'name': 'Megaphone', 'rot': -8, 'size': 300, 'dx': 0, 'dy': 0} or None."""
    if not spec:
        return ""
    if isinstance(spec, dict):
        name = spec.get("name")
        rot = spec.get("rot", rot)
        size = spec.get("size", size)
        x += spec.get("dx", 0)
        y += spec.get("dy", 0)
    else:
        name = spec
    it, inner, raw = element_inner(name)
    share = it.get("colours", {}).get(g["bg"].lower(), 0)
    if share >= 0.6 and (it["name"], g["bg"]) not in INTENDED:
        warn(f"Element '{it['name']}' is {round(share * 100)}% the same colour as the {g['name'] if 'name' in g else g['bg']} ground and will mostly disappear. "
             f"Pick another element or another ground.")
    r = f" rotate({rot} 120 120)" if rot else ""
    return f'<g transform="translate({x} {y}) scale({size / 240:.4f}){r}">{inner}</g>'


def slots(s, defaults, layout, g, warn):
    """layout: [(x, y, size, rot)]. spec key 'elements': list, shorter lists leave later slots empty; [] = none."""
    names = s.get("elements", defaults)
    if len(names) > len(layout):
        raise SpecError(f"This template has {len(layout)} element slots, the spec gives {len(names)}.")
    return "".join(place(n, *layout[i], g, warn) for i, n in enumerate(names))


# ------------------------------------------------------------------ fixed parts
def sig(x, y, s=22, gap=7, mono=None):
    c = [mono] * 4 if mono else CYCLE
    return (f'<circle cx="{x + s / 2}" cy="{y + s / 2}" r="{s / 2}" fill="{c[0]}"/>'
            f'<rect x="{x + s + gap}" y="{y}" width="{s}" height="{s}" fill="{c[1]}"/>'
            f'<polygon points="{x + 2 * (s + gap) + s / 2},{y} {x + 2 * (s + gap) + s},{y + s} {x + 2 * (s + gap)},{y + s}" fill="{c[2]}"/>'
            f'<path d="M{x + 3 * (s + gap)} {y + s}V{y}a{s} {s} 0 0 1 {s} {s}Z" fill="{c[3]}"/>')


def head(g, label="Full-stack marketer"):
    return (sig(MARGIN, 62, mono=g["mono"]) + one(196, 84, "Jericho Tinimbang", 30, g["fg"], 600, track=-0.02)
            + (one(W - MARGIN, 84, label, 26, g["mute"], anchor="end") if label else ""))


def arrow(x, y, col, s=26):
    """Right arrow ending at x, sitting on the text line at baseline y."""
    cy, L, hd = y - s * 0.33, s * 0.82, s * 0.3
    return (f'<path d="M{x - L:.1f} {cy:.1f}H{x:.1f}M{x - hd:.1f} {cy - hd:.1f}L{x:.1f} {cy:.1f}L{x - hd:.1f} {cy + hd:.1f}" fill="none" '
            f'stroke="{col}" stroke-width="{s * 0.1:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')


def foot(g, left="jerichotinimbang.com", right=""):
    y = H - 66
    out = one(MARGIN, y, left, 26, g["mute"]) if left else ""
    if right:
        m = re.match(r"^(.*?)\s*(?:->|→)\s*$", right)
        if m:
            out += arrow(W - MARGIN, y, g["fg"]) + one(W - MARGIN - 32, y, m.group(1), 26, g["fg"], 500, anchor="end")
        else:
            out += one(W - MARGIN, y, right, 26, g["fg"], 500, anchor="end")
    return out


def pill(x, y, text, fill, h=56, size=27, pad=38, col=None):
    w = Type(size, 600, track=-0.01).line_w(wrap(parse(text), Type(size, 600, track=-0.01), 10 ** 6)[0]) + 2 * pad
    return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{h}" rx="{h / 2}" fill="{fill}"/>'
            + one(x + w / 2, y + h / 2 + size * 0.36, text, size, col or on(fill), 600, anchor="middle"), w)


def page(g, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
            f'<rect width="{W}" height="{H}" fill="{g["bg"]}"/>{body}</svg>')


def ground(s, default):
    name = s.get("ground", default)
    if name not in GROUNDS:
        raise SpecError(f"Unknown ground {name!r}. Use one of: {', '.join(GROUNDS)}.")
    g = dict(GROUNDS[name], name=name)
    if "accent" in s:
        if s["accent"] not in COLOURS:
            raise SpecError(f"Unknown accent {s['accent']!r}. Use one of: {', '.join(COLOURS)}.")
        g["accent"] = COLOURS[s["accent"]]
    return g


def need(s, *keys):
    for k in keys:
        if not str(s.get(k, "")).strip():
            raise SpecError(f"Template '{s.get('template')}' needs the field '{k}'.")


def cap(size):
    return 0.72 * size


# ------------------------------------------------------------------ templates
def statement(s, ctx):
    """One opinion, one line."""
    need(s, "headline")
    g = ground(s, "paper")
    has_el = s.get("elements", True) != []
    limit = 860 if has_el else 1180
    body_ty = Type(40, track=-0.02, lh=1.35)
    body = wrap(parse(s["body"]), body_ty, CONTENT) if s.get("body") else []
    if len(body) > 3:
        raise SpecError(f"statement body: {len(body)} lines, the layout holds 3. Cut it to about 120 characters.")
    top = 235

    def ok(lines, ty):
        end = last_base(top + cap(ty.size), lines, ty)
        if body:
            end = end + ty.size * 1.2 + (len(body) - 1) * 54
        return None if end <= limit else "headline and body run into the elements"

    ty, lines = fit(s["headline"], [132, 120, 108, 96], CONTENT, 4, "statement headline", make=lambda z: Type(z, lh=1.02), ok=ok)
    y0 = top + cap(ty.size)
    out = head(g, s.get("label", "Full-stack marketer")) + draw(MARGIN, y0, lines, ty, g["fg"], g["accent"], g["soft"])
    if body:
        out += draw(MARGIN, last_base(y0, lines, ty) + ty.size * 1.2, body, body_ty, g["copy"], g["accent"], g["mute"])
    out += slots(s, ["Megaphone", "Spark trio", "Wave", "Brand pill"], [(596, 880, 300, -8), (850, 820, 170, 0), (72, 1010, 230, 0), (330, 1040, 230, 6)], g, ctx["warn"])
    return page(g, out + foot(g, s.get("footer_left", "jerichotinimbang.com"), s.get("footer_right", "")))


def number(s, ctx):
    """One result, said plainly, with where it came from."""
    need(s, "figure", "statement", "source")
    g = ground(s, "blue")
    fty, flines = fit(s["figure"], [400, 360, 320, 280, 240, 200], 950, 1, "number figure", make=lambda z: Type(z, 500, track=-0.06), balance=False)
    out = head(g, s.get("label", "Full-stack marketer")) + draw(64, 560, flines, fty, g["fg"], g["accent"])
    ty, lines = fit(s["statement"], [76, 68, 60], CONTENT, 4, "number statement", make=lambda z: Type(z, lh=1.1),
                    ok=lambda l, t: None if last_base(700, l, t) <= 960 else "statement runs into the source pill")
    out += draw(MARGIN, 700, lines, ty, g["fg"], g["accent"], g["soft"])
    pcol = YELLOW if g["bg"] != YELLOW else INK
    p, _ = pill(MARGIN, 1010, s["source"], pcol, h=64, size=28, pad=42)
    out += p + slots(s, ["Growth arrow", "Burst 12"], [(700, 930, 300, 0), (820, 1060, 150, 12)], g, ctx["warn"])
    return page(g, out + foot(g, s.get("footer_left", "jerichotinimbang.com"), s.get("footer_right", "")))


def list_(s, ctx):
    """Two to four points. Each has a number, a line and a reason."""
    need(s, "headline")
    g = ground(s, "panel")
    rows = s.get("rows") or []
    if not 2 <= len(rows) <= 4:
        raise SpecError("list: give 2 to 4 rows. Three is the standard.")
    ty, lines = fit(s["headline"], [96, 84, 72], CONTENT, 2, "list headline", make=lambda z: Type(z, lh=1.04))
    out = head(g, s.get("label", "Full-stack marketer")) + draw(MARGIN, 290 if len(lines) == 2 else 340, lines, ty, g["fg"], g["accent"], g["soft"])
    n, area, gap = len(rows), 690, 24
    rh = (area - gap * (n - 1)) / n
    small = n == 4
    r = 44 if small else 54
    tx = 244 if small else 264
    for i, row in enumerate(rows):
        need(dict(row, template="list row"), "title")
        y = 470 + i * (rh + gap)
        c = CYCLE[i % 4]
        tty, tl = fit(row["title"], [42, 38, 34] if small else [50, 46, 42, 38], W - MARGIN - 40 - tx, 1, f"list row {i + 1} title", make=lambda z: Type(z, 500, track=-0.03), balance=False)
        bty = Type(27 if small else 30, track=-0.01, lh=1.28)
        bl = wrap(parse(row["text"]), bty, W - MARGIN - 40 - tx) if row.get("text") else []
        if len(bl) > (1 if small else 2):
            raise SpecError(f"list row {i + 1} text: {len(bl)} lines, the layout holds {1 if small else 2}. Cut it to about {48 if small else 95} characters.")
        block = cap(tty.size) + (18 + len(bl) * bty.size * bty.lh if bl else 0)
        ty0 = y + (rh - block) / 2 + cap(tty.size)
        out += (f'<rect x="{MARGIN}" y="{y:.0f}" width="{CONTENT}" height="{rh:.0f}" rx="36" fill="{g["card"]}"/>'
                f'<circle cx="{MARGIN + 44 + r}" cy="{y + rh / 2:.0f}" r="{r}" fill="{c}"/>'
                + one(MARGIN + 44 + r, y + rh / 2 + (17 if small else 20), str(row.get("number", i + 1)), 50 if small else 60, on(c), 600, anchor="middle", track=0)
                + draw(tx, ty0, tl, tty, g["fg"] if g["card"] in (PAPER, PANEL) else g["fg"], g["accent"]))
        if bl:
            out += draw(tx, ty0 + 18 + bty.size, bl, bty, g["copy"])
    return page(g, out + foot(g, s.get("footer_left", "jerichotinimbang.com"), s.get("footer_right", "Save this for later")))


TAGS = {"paid work": GREEN, "paid trial": SKY, "pitch concept": YELLOW, "teardown": VIOLET, "playbook": PINK, "lesson": ORANGE}


def cover(s, ctx):
    """First slide of a carousel. Says what it is, who it was for and what is inside."""
    need(s, "headline", "tag")
    g = ground(s, "ink")
    tcol = COLOURS.get(s.get("tag_colour", ""), TAGS.get(s["tag"].strip().lower(), GREEN))
    p, _ = pill(MARGIN, 212, s["tag"], tcol)
    text = (f"~{s['kicker']}~\n" if s.get("kicker") else "") + s["headline"]
    ty, lines = fit(text, [104, 96, 88, 80], CONTENT, 4, "cover headline (kicker + headline)", make=lambda z: Type(z, lh=1.06),
                    ok=lambda l, t: None if last_base(365 + cap(t.size), l, t) <= 850 else "headline runs into the elements")
    out = head(g, s.get("label", "Case study")) + p + draw(MARGIN, 365 + cap(ty.size), lines, ty, g["fg"], g["accent"], g["soft"])
    out += slots(s, ["Target", "Layers", "Browser", "Spark"], [(72, 930, 250, 0), (340, 950, 220, 0), (580, 930, 250, 0), (860, 960, 150, 0)], g, ctx["warn"])
    return page(g, out + foot(g, s.get("footer_left", "jerichotinimbang.com"), s.get("footer_right", "Swipe ->")))


def slide(s, ctx):
    """Inside slide of a carousel. One idea, numbered, same place every time."""
    need(s, "headline")
    g = ground(s, "paper")
    i, n = ctx["index"], ctx["count"]
    disc = COLOURS[s["disc"]] if s.get("disc") in COLOURS else g["accent"]
    num = s.get("number", i)
    has_q, has_el = bool(s.get("quote")), bool(s.get("elements"))
    limit = 915 if has_q else (900 if has_el else 1160)
    body_ty = Type(40, track=-0.02, lh=1.38)
    body = wrap(parse(s["body"]), body_ty, CONTENT) if s.get("body") else []

    def ok(lines, ty):
        end = last_base(560, lines, ty) + (ty.size * 0.93 + (len(body) - 1) * 55.2 if body else 0)
        return None if end <= limit else "headline and body are too long for this slide"

    try:
        ty, lines = fit(s["headline"], [112, 100, 88], CONTENT, 3, "slide headline", make=lambda z: Type(z, lh=1.04), ok=ok)
    except SpecError as e:
        raise SpecError(str(e) + (" Or cut the body: this slide holds about %d lines of body." % (3 if has_q or has_el else 6)))
    out = head(g, s.get("label", f"{i} / {n}"))
    if num is not None and num != "":
        out += f'<circle cx="150" cy="330" r="78" fill="{disc}"/>' + one(150, 362, str(num), 92, on(disc), 600, anchor="middle", track=0)
    out += draw(MARGIN, 560, lines, ty, g["fg"], g["accent"], g["soft"])
    if body:
        out += draw(MARGIN, last_base(560, lines, ty) + ty.size * 0.93, body, body_ty, g["copy"], g["accent"], g["mute"])
    if has_q:
        qty, ql = fit(s["quote"], [40, 36, 32], 660, 3, "slide quote", make=lambda z: Type(z, base="serif", track=-0.01, lh=1.25))
        qy = 960 + 105 - (len(ql) - 1) * qty.size * qty.lh / 2 + qty.size * 0.3
        out += (f'<rect x="{MARGIN}" y="960" width="{CONTENT}" height="210" rx="36" fill="{g["card"]}"/>'
                + place("Quote", 104, 985, 160, 0, g, ctx["warn"]) + draw(290, qy, ql, qty, g["fg"], g["accent"]))
    elif has_el:
        out += slots(s, [], [(740, 930, 260, 0), (560, 1010, 170, 0)], g, ctx["warn"])
    x0 = W / 2 - (n - 1) * 15
    out += "".join(f'<circle cx="{x0 + k * 30:.0f}" cy="{H - 76}" r="8" fill="{g["fg"] if k == i - 1 else g["dot"]}"/>' for k in range(n))
    return page(g, out + foot(g, "", s.get("footer_right", "Swipe ->" if i < n else "")))


def end(s, ctx):
    """Last slide. One ask, one link, nothing else."""
    need(s, "ask")
    g = ground(s, "yellow")
    text = (f"~{s['question']}~\n" if s.get("question") else "") + s["ask"]
    ty, lines = fit(text, [140, 124, 108, 96], CONTENT, 4, "end card (question + ask)", make=lambda z: Type(z, lh=1.02),
                    ok=lambda l, t: None if last_base(320 + cap(t.size), l, t) <= 905 else "text runs into the button")
    out = head(g, s.get("label", "Thanks for reading")) + draw(MARGIN, 320 + cap(ty.size), lines, ty, g["fg"], g["accent"], g["soft"])
    link = s.get("link", "jerichotinimbang.com")
    bw = Type(36, 500, track=-0.02).line_w(wrap(parse(link), Type(36, 500, track=-0.02), 10 ** 6)[0]) + 116
    out += f'<rect x="{MARGIN}" y="1010" width="{bw:.0f}" height="96" rx="24" fill="{g["fg"]}"/>' + one(MARGIN + bw / 2, 1071, link, 36, g["bg"], 500, anchor="middle", track=-0.02)
    out += slots(s, ["Smile", "Cursor"], [(720, 930, 280, 8), (880, 1100, 150, 0)], g, ctx["warn"])
    return page(g, out + foot(g, s.get("footer_left", "Brand, web, ads & data. One marketer."), s.get("footer_right", "")))


def before_after(s, ctx):
    """Teardowns and rewrites. Same layout both sides so the change is the only difference."""
    need(s, "headline", "before", "after")
    g = ground(s, "paper")
    acc = COLOURS.get(s.get("after_colour", ""), BLUE)
    ty, lines = fit(s["headline"], [84, 76, 68, 60], CONTENT, 1, "before/after headline", balance=False)
    out = head(g, s.get("label", "Teardown")) + draw(MARGIN, 250, lines, ty, g["fg"], g["accent"], g["soft"])
    mk = lambda z: Type(z, lh=1.14)
    bty, bl = fit(s["before"], [56, 50, 44], CONTENT - 80, 4, "before text", make=mk, balance=False)
    aty, al = fit(s["after"], [56, 50, 44], 700, 4, "after text", make=mk, balance=False)
    p1, _ = pill(112, 370, s.get("before_label", "Before"), "#d9d9d9", h=50, size=25, pad=36, col=COPY)
    p2, _ = pill(112, 800, s.get("after_label", "After"), YELLOW if acc != YELLOW else INK, h=50, size=25, pad=36)
    out += (f'<rect x="{MARGIN}" y="330" width="{CONTENT}" height="400" rx="40" fill="{g["card"]}"/>' + p1 + draw(112, 510, bl, bty, GREY)
            + f'<rect x="{MARGIN}" y="760" width="{CONTENT}" height="440" rx="40" fill="{acc}"/>' + p2 + draw(112, 944, al, aty, on(acc)))
    out += slots(s, ["Arrow up right"], [(840, 1000, 150, 0)], dict(g, bg=acc), ctx["warn"])
    return page(g, out + foot(g, s.get("footer_left", "jerichotinimbang.com"), s.get("footer_right", "")))


def belief(s, ctx):
    """A line Jericho stands behind. Serif italic, lots of room."""
    need(s, "quote")
    g = ground(s, "tint-violet")

    def ok(lines, ty):
        for k, l in enumerate(lines):
            if 560 + k * ty.size * ty.lh > 925 and ty.line_w(l) > 590 and s.get("elements", True) != []:
                return "the last lines run into the elements"
        return None if last_base(560, lines, ty) <= 1080 else "too many lines"

    ty, lines = fit(s["quote"], [116, 104, 92, 84], 900, 6, "belief quote", make=lambda z: Type(z, base="serif", track=-0.02, lh=1.05), ok=ok)
    out = head(g, s.get("label", "Full-stack marketer")) + place("Quote", 60, 200, 230, 0, g, ctx["warn"]) + draw(MARGIN, 560, lines, ty, g["fg"], g["accent"], g["soft"])
    out += slots(s, ["Bar chart", "Spark"], [(760, 950, 250, 0), (660, 1110, 90, 0)], g, ctx["warn"])
    return page(g, out + foot(g, s.get("footer_left", "jerichotinimbang.com"), s.get("footer_right", "")))


def announcement(s, ctx):
    """News about Jericho: open to work, a new role, a new project."""
    need(s, "headline")
    g = ground(s, "green")
    els = s.get("elements", ["Open to work", "Globe", "Hello"])

    def ok(lines, ty):
        if len(els) > 2 and els[2] and ty.line_w(lines[0]) > 660:
            return "the first line runs into the element on the right"
        return None if last_base(503 + cap(ty.size), lines, ty) <= 1015 else "too many lines"

    ty, lines = fit(s["headline"], [190, 170, 150, 130, 112], CONTENT, 4, "announcement headline", make=lambda z: Type(z, track=-0.05, lh=0.98), ok=ok, balance=False)
    out = head(g, s.get("label", "Update")) + draw(MARGIN, 503 + cap(ty.size), lines, ty, g["fg"], g["accent"], g["soft"])
    if s.get("body"):
        bty = Type(38, track=-0.02, lh=1.36)
        bl = wrap(parse(s["body"]), bty, CONTENT)
        if len(bl) > 3:
            raise SpecError(f"announcement body: {len(bl)} lines, the layout holds 3. Cut it to about 130 characters.")
        out += draw(MARGIN, 1080, bl, bty, g["copy"], g["accent"], g["mute"])
    out += slots(dict(s, elements=els), [], [(72, 190, 250, 0), (560, 250, 170, 0), (770, 420, 240, 8)], g, ctx["warn"])
    return page(g, out + foot(g, s.get("footer_left", "jerichotinimbang.com"), s.get("footer_right", "Message me ->")))


TEMPLATES = {
    "statement": (statement, "paper", "headline*, body, elements[4]"),
    "number": (number, "blue", "figure*, statement*, source*, elements[2]"),
    "list": (list_, "panel", "headline*, rows*[2-4]{title*, text}, footer_right"),
    "carousel-cover": (cover, "ink", "tag*, kicker, headline*, elements[4]"),
    "carousel-slide": (slide, "paper", "headline*, body, quote | elements[2], disc, number"),
    "end-card": (end, "yellow", "question, ask*, link, elements[2], footer_left"),
    "before-after": (before_after, "paper", "headline*, before*, after*, after_colour, elements[1]"),
    "belief": (belief, "tint-violet", "quote*, elements[2]"),
    "announcement": (announcement, "green", "headline*, body, elements[3]"),
}

# ------------------------------------------------------------------ lint
BANNED = ["unlock", "seamless", "synergy", "synergies", "leverage", "game-changer", "game changer", "best-in-class", "cutting-edge",
          "revolutionize", "revolutionise", "supercharge", "elevate", "delve", "in today's fast-paced", "thrilled to announce",
          "excited to share", "humbled", "rockstar", "ninja", "guru", "10x", "growth hack", "disrupt", "world-class",
          "let that sink in", "agree?", "thoughts?"]
FACT_NUM = re.compile(r"(?<![\w.])[+\-]?(?:USD|PHP|EUR|\$|€)?\s?\d[\d,.]*\s?(?:%|[KMB]\b|k\b|x\b|million|billion)|(?<![\w.])(?:USD|PHP|EUR|\$|€)\s?\d[\d,.]*")


def norm_num(t):
    return re.sub(r"[\s,+]", "", t).lower()


def lint(spec, texts, warn, before_texts=()):
    facts = norm_num((KIT / "content" / "FACTS.md").read_text(encoding="utf-8"))
    allt = " \n ".join(texts)
    low = allt.lower()
    quoted = " \n ".join(before_texts).lower()
    for b in BANNED:
        if b in low and b not in quoted:
            warn(f"Banned phrase '{b}'. Say the plain thing instead (see content/VOICE.md).")
    if "—" in allt:
        warn("Em dash found. Use a full stop or a comma; em dashes are off-brand.")
    if re.search(r"[\U0001F300-\U0001FAFF☀-➿]", allt):
        warn("Emoji found. The brand uses its own elements in the image and none in the copy.")
    seen = {}
    for m in FACT_NUM.finditer(allt):
        raw = m.group(0).strip().rstrip(".,")
        seen.setdefault(norm_num(raw).strip("-"), raw)
    for key, m in sorted(seen.items()):
        if key not in facts:
            warn(f"Number '{m}' is not in content/FACTS.md. Use only approved numbers, or ask Jericho and add it there first.")
    cap_ = spec.get("caption", "")
    if not cap_.strip():
        warn("No caption. Every post ships with a caption (see content/CONTENT-GUIDE.md).")
        return
    first = cap_.strip().split("\n")[0]
    if len(first) > 140:
        warn(f"Caption hook is {len(first)} characters. Keep the first line under 140 so it shows before 'see more'.")
    if len(cap_) > 3000:
        warn(f"Caption is {len(cap_)} characters; LinkedIn's limit is 3,000.")
    if len(re.findall(r"#\w+", cap_)) > 3:
        warn("More than 3 hashtags. Use 0 to 3, at the very end.")
    if re.search(r"https?://", cap_) and "jerichotinimbang.com" not in cap_:
        warn("Caption links somewhere other than jerichotinimbang.com. Check that is intended.")


def strings(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for k, v in o.items():
            if k not in ("template", "ground", "accent", "elements", "disc", "after_colour", "tag_colour", "slug", "notes", "pillar"):
                yield from strings(v)
    elif isinstance(o, list):
        for v in o:
            yield from strings(v)


# ------------------------------------------------------------------ build
def build(spec_path, check=False, scale=1, out_root=None):
    spec = json.loads(Path(spec_path).read_text(encoding="utf-8"))
    slug = spec.get("slug") or Path(spec_path).stem
    slides = spec.get("slides") or []
    if not slides:
        raise SpecError("The spec has no slides.")
    if len(slides) > 12:
        raise SpecError("More than 12 slides. Carousels run 5 to 9 slides; split the idea into two posts.")
    warnings = []
    svgs = []
    for i, s in enumerate(slides, 1):
        t = s.get("template")
        if t not in TEMPLATES:
            raise SpecError(f"Slide {i}: unknown template {t!r}. Use one of: {', '.join(TEMPLATES)}.")
        ctx = dict(index=i, count=len(slides), warn=lambda m, i=i: warnings.append(f"slide {i}: {m}"))
        try:
            svgs.append(TEMPLATES[t][0](s, ctx))
        except SpecError as e:
            raise SpecError(f"Slide {i} ({t}): {e}")
    if len(slides) > 1:
        kinds = [s["template"] for s in slides]
        if kinds[0] != "carousel-cover":
            warnings.append("carousel: the first slide should be a carousel-cover.")
        if kinds[-1] != "end-card":
            warnings.append("carousel: the last slide should be an end-card with one ask.")
        if len(slides) < 5:
            warnings.append("carousel: fewer than 5 slides. Use a single image instead, or add substance.")
    befores = [s.get("before", "") for s in slides]
    lint(spec, list(strings(spec)), lambda m: warnings.append(m), befores)
    if check:
        return slug, warnings, None
    out = Path(out_root or (Path.cwd() / "out")) / slug
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    names = []
    for i, svg in enumerate(svgs, 1):
        (out / f"slide-{i:02d}.svg").write_text(svg, encoding="utf-8")
        names.append(f"slide-{i:02d}")
    (out / "caption.txt").write_text(spec.get("caption", "").strip() + "\n", encoding="utf-8")
    if spec.get("first_comment"):
        (out / "first-comment.txt").write_text(spec["first_comment"].strip() + "\n", encoding="utf-8")
    alt = [s.get("alt", "") for s in slides]
    if any(alt):
        (out / "alt-text.txt").write_text("\n".join(f"slide {i}: {a}" for i, a in enumerate(alt, 1)) + "\n", encoding="utf-8")
    (out / "preview.html").write_text(preview(slug, svgs, spec.get("caption", "")), encoding="utf-8")
    (out / "print.html").write_text(preview(slug, svgs, "", bare=True), encoding="utf-8")
    exported = export(out, names, scale, pdf=len(svgs) > 1)
    (out / "print.html").unlink(missing_ok=True)
    return slug, warnings, (out, exported)


def font_css():
    f = KIT / "assets" / "fonts"
    b = lambda n: base64.b64encode((f / n).read_bytes()).decode()
    face = lambda fam, n, w, st, rng: (f"@font-face{{font-family:'{fam}';font-style:{st};font-weight:{w};font-display:block;"
                                       f"src:url(data:font/woff2;base64,{b(n)}) format('woff2');unicode-range:{rng}}}")
    lat = "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2212"
    ext = "U+0100-02BA,U+1E00-1E9F,U+20A0-20AB,U+20AD-20C0"
    return (face("Instrument Sans", "instrument-sans-latin-wght-normal.woff2", "400 700", "normal", lat)
            + face("Instrument Sans", "instrument-sans-latin-ext-wght-normal.woff2", "400 700", "normal", ext)
            + face("Instrument Serif", "instrument-serif-latin-400-italic.woff2", "400", "italic", lat)
            + face("Instrument Serif", "instrument-serif-latin-ext-400-italic.woff2", "400", "italic", ext))


def preview(slug, svgs, caption, bare=False):
    if bare:
        css = "@page{size:1080px 1350px;margin:0}html,body{margin:0;background:#fff}svg{display:block;page-break-after:always;break-after:page}"
        return f"<!doctype html><meta charset='utf-8'><style>{font_css()}{css}</style>" + "".join(svgs)
    css = ("body{margin:0;padding:32px;background:#f5f5f5;color:#1a1a1a;font:16px/1.4 'Instrument Sans',Arial,sans-serif}"
           ".g{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:20px}svg{width:100%;height:auto;display:block;border-radius:12px}"
           "pre{white-space:pre-wrap;font:inherit;background:#fff;padding:24px;border-radius:12px;max-width:640px}h1{font-weight:600;font-size:20px}")
    return (f"<!doctype html><meta charset='utf-8'><title>{escape(slug)}</title><style>{font_css()}{css}</style><h1>{escape(slug)}</h1>"
            f"<div class='g'>{''.join(svgs)}</div><h1>Caption</h1><pre>{escape(caption)}</pre>")


NODE_JS = r"""
const { chromium } = require('playwright'); const path = require('path');
const [dir, names, scale, pdf] = [process.argv[2], process.argv[3].split(','), +process.argv[4], process.argv[5] === '1'];
(async () => {
  const b = await chromium.launch(process.env.PW_CHROMIUM ? { executablePath: process.env.PW_CHROMIUM } : {});
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: scale });
  await p.goto('file://' + path.join(dir, 'print.html')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200);
  const svgs = await p.$$('svg');
  for (let i = 0; i < svgs.length; i++) await svgs[i].screenshot({ path: path.join(dir, names[i] + '.png') });
  if (pdf) await p.pdf({ path: path.join(dir, 'carousel.pdf'), width: '1080px', height: '1350px', printBackground: true });
  await b.close();
})().catch(e => { console.error(e.message); process.exit(1); });
"""


def export(out, names, scale, pdf):
    """PNG per slide and a PDF for carousels. Tries Python Playwright, then Node Playwright."""
    try:
        from playwright.sync_api import sync_playwright  # type: ignore
        with sync_playwright() as pw:
            b = pw.chromium.launch()
            p = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=scale)
            p.goto((out / "print.html").as_uri())
            p.evaluate("() => document.fonts.ready")
            p.wait_for_timeout(200)
            for i, el in enumerate(p.query_selector_all("svg")):
                el.screenshot(path=str(out / f"{names[i]}.png"))
            if pdf:
                p.pdf(path=str(out / "carousel.pdf"), width="1080px", height="1350px", print_background=True)
            b.close()
        return "png" + (" + pdf" if pdf else "")
    except Exception:
        pass
    if shutil.which("node"):
        js = out / "_export.cjs"
        js.write_text(NODE_JS, encoding="utf-8")
        r = subprocess.run(["node", str(js), str(out), ",".join(names), str(scale), "1" if pdf else "0"], capture_output=True, text=True)
        js.unlink(missing_ok=True)
        if r.returncode == 0:
            return "png" + (" + pdf" if pdf else "")
        return f"svg only (browser export failed: {r.stderr.strip()[:160]})"
    return "svg only (install Playwright with Chromium to get PNG and PDF; or open preview.html and screenshot)"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("specs", nargs="*")
    ap.add_argument("--check", action="store_true", help="lint only")
    ap.add_argument("--scale", type=int, default=1, help="PNG scale. 1 = 1080 x 1350 (LinkedIn standard), 2 = 2160 x 2700")
    ap.add_argument("--out", help="output folder (default ./out)")
    ap.add_argument("--elements", metavar="WORD", nargs="?", const="", help="search the element kit by name or category")
    ap.add_argument("--templates", action="store_true")
    ap.add_argument("--strict", action="store_true", help="treat warnings as errors")
    a = ap.parse_args()
    if a.templates:
        for k, (fn, g, fields) in TEMPLATES.items():
            print(f"{k:16} ground: {g:12} {fn.__doc__}\n{'':16} fields: {fields}")
        print("\nGrounds:", ", ".join(GROUNDS), "\nAccents:", ", ".join(COLOURS), "\n* = required. Markup: *word* = serif italic accent, ~text~ = muted, \\n = forced line break.")
        return 0
    if a.elements is not None:
        q = a.elements.lower()
        for it in _INDEX:
            if q in it["name"].lower() or q in it["cat"].lower():
                print(f"{it['id']:>3}  {it['name']:22} {it['cat']}")
        return 0
    if not a.specs:
        ap.print_help()
        return 1
    bad = 0
    for sp in a.specs:
        try:
            slug, warnings, res = build(sp, a.check, a.scale, a.out)
        except SpecError as e:
            print(f"FAIL  {sp}\n      {e}")
            bad += 1
            continue
        except (json.JSONDecodeError, FileNotFoundError) as e:
            print(f"FAIL  {sp}\n      {e}")
            bad += 1
            continue
        print(f"{'OK   ' if not warnings else 'WARN '} {slug}" + (f"  ->  {res[0]}  [{res[1]}]" if res else ""))
        for w in warnings:
            print(f"      - {w}")
        if warnings and a.strict:
            bad += 1
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
