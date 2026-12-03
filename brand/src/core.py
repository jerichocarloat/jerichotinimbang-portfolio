"""Drawing kit for the brand elements: palette and a few flat-shape helpers that return SVG strings.
Every element is drawn on a 240 x 240 canvas, flat fills only, no gradients, no outlines."""
import json
import math
from pathlib import Path

# ---------------------------------------------------------------- palette
RED, BLUE, GREEN, VIOLET = "#ff0033", "#0449ff", "#1fbf5f", "#8a56ff"      # brand, web, ads, data
YELLOW, ORANGE, PINK, SKY = "#ffc233", "#ff7a00", "#ff7ab8", "#35c2ff"     # support
INK, PAPER, PANEL, GREY = "#1a1a1a", "#ffffff", "#f5f5f5", "#808080"
TINT = {RED: "#ffd6de", BLUE: "#d6e0ff", GREEN: "#d3f4e0", VIOLET: "#e6dcff",
        YELLOW: "#fff0c7", ORANGE: "#ffe1c7", PINK: "#ffe0ee", SKY: "#d8f2ff"}
CORE = [RED, BLUE, GREEN, VIOLET]
ALL = [RED, BLUE, GREEN, VIOLET, YELLOW, ORANGE, PINK, SKY]
NAMES = {RED: "Red", BLUE: "Blue", GREEN: "Green", VIOLET: "Violet", YELLOW: "Yellow", ORANGE: "Orange", PINK: "Pink", SKY: "Sky",
         INK: "Ink", PAPER: "Paper", PANEL: "Panel", GREY: "Grey"}

S = 240          # canvas
M = 120          # middle


def f(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


# ---------------------------------------------------------------- primitives
def C(cx, cy, r, fill):
    return f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="{fill}"/>'


def E(cx, cy, rx, ry, fill, rot=0):
    t = f' transform="rotate({f(rot)} {f(cx)} {f(cy)})"' if rot else ""
    return f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{t}/>'


def R(x, y, w, h, fill, r=0, rot=0):
    t = f' transform="rotate({f(rot)} {f(x + w / 2)} {f(y + h / 2)})"' if rot else ""
    rr = f' rx="{f(r)}"' if r else ""
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}"{rr} fill="{fill}"{t}/>'


def P(d, fill, rule=None):
    return f'<path d="{d}" fill="{fill}"' + (f' fill-rule="{rule}"' if rule else "") + "/>"


def L(d, stroke, w=14, cap="round", join="round", dash=None):
    """A line: the one place stroke is used."""
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{f(w)}" stroke-linecap="{cap}" stroke-linejoin="{join}"{da}/>'


def RING(cx, cy, r, w, stroke, dash=None):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="none" stroke="{stroke}" stroke-width="{f(w)}"{da}/>'


def pts(points):
    return " ".join(f"{f(x)},{f(y)}" for x, y in points)


def POLY(points, fill, soft=0):
    """Polygon; soft > 0 rounds the corners by that radius."""
    if soft:
        return f'<polygon points="{pts(points)}" fill="{fill}" stroke="{fill}" stroke-width="{f(soft * 2)}" stroke-linejoin="round"/>'
    return f'<polygon points="{pts(points)}" fill="{fill}"/>'


def G(*kids, t=None, op=None, clip=None):
    a = (f' transform="{t}"' if t else "") + (f' opacity="{op}"' if op else "") + (f' clip-path="url(#{clip})"' if clip else "")
    return f"<g{a}>" + "".join(kids) + "</g>"


def ROT(a, *kids, cx=M, cy=M):
    return G(*kids, t=f"rotate({f(a)} {f(cx)} {f(cy)})")


def CLIP(cid, shape):
    return f'<clipPath id="{cid}">{shape}</clipPath>'


def pol(cx, cy, r, a):
    """Point at angle a (degrees, 0 = up, clockwise)."""
    t = math.radians(a - 90)
    return cx + r * math.cos(t), cy + r * math.sin(t)


def PIE(cx, cy, r, a0, a1, fill):
    x0, y0 = pol(cx, cy, r, a0)
    x1, y1 = pol(cx, cy, r, a1)
    big = 1 if (a1 - a0) % 360 > 180 else 0
    return P(f"M{f(cx)} {f(cy)}L{f(x0)} {f(y0)}A{f(r)} {f(r)} 0 {big} 1 {f(x1)} {f(y1)}Z", fill)


def ARC(cx, cy, r, a0, a1, stroke, w=14, cap="round"):
    x0, y0 = pol(cx, cy, r, a0)
    x1, y1 = pol(cx, cy, r, a1)
    big = 1 if (a1 - a0) % 360 > 180 else 0
    return L(f"M{f(x0)} {f(y0)}A{f(r)} {f(r)} 0 {big} 1 {f(x1)} {f(y1)}", stroke, w, cap)


def QUARTER(x, y, s, corner, fill):
    """Quarter disc filling the square (x, y, s). corner names where the right angle sits: tl, tr, br, bl."""
    c = {"tl": (x, y, 90, 180), "tr": (x + s, y, 180, 270), "br": (x + s, y + s, 270, 360), "bl": (x, y + s, 0, 90)}[corner]
    return PIE(c[0], c[1], s, c[2], c[3], fill)


def HALF(cx, cy, r, a, fill):
    """Half disc; a is the direction the round side faces."""
    return PIE(cx, cy, r, a - 90, a + 90, fill)


def star_pts(cx, cy, n, r1, r2, rot=0):
    out = []
    for i in range(n * 2):
        out.append(pol(cx, cy, r1 if i % 2 == 0 else r2, rot + i * 180 / n))
    return out


def STAR(cx, cy, n, r1, r2, fill, rot=0, soft=0):
    return POLY(star_pts(cx, cy, n, r1, r2, rot), fill, soft)


def NGON(cx, cy, n, r, fill, rot=0, soft=0):
    return POLY([pol(cx, cy, r, rot + i * 360 / n) for i in range(n)], fill, soft)


def SPARK(cx, cy, r, fill, pinch=0.22, rot=0):
    """Four-point sparkle with curved sides."""
    p = [pol(cx, cy, r, rot + i * 90) for i in range(4)]
    q = [pol(cx, cy, r * pinch, rot + 45 + i * 90) for i in range(4)]
    d = f"M{f(p[0][0])} {f(p[0][1])}"
    for i in range(4):
        n = p[(i + 1) % 4]
        d += f"Q{f(q[i][0])} {f(q[i][1])} {f(n[0])} {f(n[1])}"
    return P(d + "Z", fill)


def smooth(points, closed=True, k=0.5):
    """Catmull-Rom spline through points, as cubic path data."""
    n = len(points)
    g = lambda i: points[i % n] if closed else points[max(0, min(n - 1, i))]
    d = f"M{f(points[0][0])} {f(points[0][1])}"
    for i in range(n if closed else n - 1):
        p0, p1, p2, p3 = g(i - 1), g(i), g(i + 1), g(i + 2)
        c1 = (p1[0] + (p2[0] - p0[0]) * k / 3, p1[1] + (p2[1] - p0[1]) * k / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * k / 3, p2[1] - (p3[1] - p1[1]) * k / 3)
        d += f"C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}"
    return d + ("Z" if closed else "")


def BLOB(cx, cy, radii, fill, rot=0):
    n = len(radii)
    return P(smooth([pol(cx, cy, r, rot + i * 360 / n) for i, r in enumerate(radii)], True, 1.0), fill)


def WAVE(x0, x1, y, amp, n, stroke, w=14):
    step = (x1 - x0) / n
    d = f"M{f(x0)} {f(y)}"
    for i in range(n):
        d += f"q{f(step / 2)} {f(-amp * 2 if i % 2 == 0 else amp * 2)} {f(step)} 0"
    return L(d, stroke, w)


def ZIG(x0, x1, y, amp, n, stroke, w=14):
    step = (x1 - x0) / n
    p = [(x0 + i * step, y + (amp if i % 2 else -amp)) for i in range(n + 1)]
    return L("M" + "L".join(f"{f(a)} {f(b)}" for a, b in p), stroke, w)


# ---------------------------------------------------------------- type as shapes
_G = json.loads((Path(__file__).parent / "glyphs.json").read_text())


def text_width(s, size, font="sans", track=0):
    g = _G[font]
    return sum(g["g"].get(ch, g["g"][" "])[0] for ch in s) * size / g["upm"] + track * max(len(s) - 1, 0)


def TEXT(s, x, y, size, fill, font="sans", anchor="middle", track=0):
    """Text as outlines. y is the baseline."""
    g = _G[font]
    k = size / g["upm"]
    w = text_width(s, size, font, track)
    cx = x - (w / 2 if anchor == "middle" else w if anchor == "end" else 0)
    out = []
    for ch in s:
        adv, d = g["g"].get(ch, g["g"][" "])
        if d:
            out.append(f'<path transform="translate({f(cx)} {f(y)}) scale({f(k)} {f(-k)})" d="{d}"/>')
        cx += adv * k + track
    return f'<g fill="{fill}">' + "".join(out) + "</g>"


def cap_h(size, font="sans"):
    return _G[font]["cap"] * size / _G[font]["upm"]


def svg(inner, size=S, bg=None, defs=""):
    b = f'<rect width="{size}" height="{size}" fill="{bg}"/>' if bg else ""
    d = f"<defs>{defs}</defs>" if defs else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" width="{size}" height="{size}">{d}{b}{inner}</svg>'
