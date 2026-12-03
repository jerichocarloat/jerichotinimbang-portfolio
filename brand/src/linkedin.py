"""LinkedIn templates as editable SVG (live text in Instrument Sans / Instrument Serif), built from the brand elements.
Run through build_book.py, or: python3 brand/src/linkedin.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from core import RED, BLUE, GREEN, VIOLET, YELLOW, ORANGE, PINK, SKY, INK, PAPER, PANEL, GREY, TINT  # noqa: E402
import build_elements  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
EL = {it["name"]: it for it in build_elements.collect()}
SANS = "'Instrument Sans', 'Helvetica Neue', Arial, sans-serif"
SERIF = "'Instrument Serif', Georgia, serif"
W, H = 1080, 1350


def el(name, x, y, size, rot=0):
    it = EL[name]
    r = f" rotate({rot} 120 120)" if rot else ""
    d = f"<defs>{it['defs']}</defs>" if it["defs"] else ""
    return f'<g transform="translate({x} {y}) scale({size / 240:.4f}){r}">{d}{it["inner"]}</g>'


def t(x, y, lines, size, fill=INK, weight=400, font=SANS, anchor="start", lh=1.08, track=-0.04, style="normal", op=None):
    """Text block. lines is a list; each line is a string or a list of (text, fill or None, italic-serif?) runs."""
    out = []
    for i, line in enumerate(lines):
        runs = [(line, None, False)] if isinstance(line, str) else line
        spans = ""
        for txt, col, serif in runs:
            a = (f' fill="{col}"' if col else "") + (f' font-family="{SERIF}" font-style="italic" letter-spacing="-0.01em"' if serif else "")
            spans += f"<tspan{a}>{txt}</tspan>"
        out.append(f'<tspan x="{x}" y="{y + i * size * lh:.1f}">{spans}</tspan>')
    o = f' opacity="{op}"' if op else ""
    return (f'<text font-family="{font}" font-size="{size}" font-weight="{weight}" font-style="{style}" fill="{fill}" text-anchor="{anchor}" '
            f'letter-spacing="{track}em"{o} xml:space="preserve">' + "".join(out) + "</text>")


def sig(x, y, s=22, gap=7, mono=None):
    """The four-shape signature: circle, square, triangle, quarter. mono = one colour, for coloured grounds."""
    c = [mono] * 4 if mono else [RED, BLUE, GREEN, VIOLET]
    return (f'<circle cx="{x + s / 2}" cy="{y + s / 2}" r="{s / 2}" fill="{c[0]}"/>'
            f'<rect x="{x + s + gap}" y="{y}" width="{s}" height="{s}" fill="{c[1]}"/>'
            f'<polygon points="{x + 2 * (s + gap) + s / 2},{y} {x + 2 * (s + gap) + s},{y + s} {x + 2 * (s + gap)},{y + s}" fill="{c[2]}"/>'
            f'<path d="M{x + 3 * (s + gap)} {y + s}V{y}a{s} {s} 0 0 1 {s} {s}Z" fill="{c[3]}"/>')


def head(ink=INK, mute=GREY, label="Full-stack marketer", y=84, mono=None):
    return (sig(72, y - 20, mono=mono) + t(196, y, ["Jericho Tinimbang"], 30, ink, 600, track=-0.02)
            + t(W - 72, y, [label], 26, mute, 400, anchor="end", track=-0.01))


def foot(ink=INK, mute=GREY, left="jerichotinimbang.com", right="", y=H - 66):
    return t(72, y, [left], 26, mute, 400, track=-0.01) + (t(W - 72, y, [right], 26, ink, 500, anchor="end", track=-0.01) if right else "")


def page(bg, body, w=W, h=H):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'<rect width="{w}" height="{h}" fill="{bg}"/>{body}</svg>')


def templates():
    T = []

    # 1 statement
    T.append(("01-statement", "Statement", "One opinion, one line. The serif italic carries the word that matters.", page(PAPER,
        head() + t(72, 330, ["Most campaigns", "fail in the", [("hand-off", RED, True), (".", None, False)]], 132, INK, 400, lh=1.02)
        + t(72, 760, ["I plan it, make it and measure it myself,", "so nothing gets lost between three people."], 40, "#4d4d4d", 400, lh=1.35, track=-0.02)
        + el("Megaphone", 596, 880, 300, -8) + el("Spark trio", 850, 820, 170) + el("Wave", 72, 1010, 230) + el("Brand pill", 330, 1040, 230, 6)
        + foot())))

    # 2 number
    T.append(("02-number", "Number", "One result, said plainly, with where it came from.", page(BLUE,
        head(PAPER, "#b9c8ff", mono=PAPER) + t(64, 560, ["+38%"], 400, PAPER, 500, track=-0.06)
        + t(72, 700, ["more qualified leads,", "while the cost of each", "one fell 34%."], 76, PAPER, 400, lh=1.1)
        + f'<rect x="72" y="1010" width="276" height="64" rx="32" fill="{YELLOW}"/>' + t(210, 1053, ["33 Bondi, 2026"], 28, INK, 600, anchor="middle", track=-0.01)
        + el("Growth arrow", 700, 930, 300) + el("Burst 12", 820, 1060, 150, 12)
        + foot(PAPER, "#b9c8ff"))))

    # 3 list
    rows = [("Who is it for?", "One audience. If the answer is everyone, start again.", RED),
            ("What should they do?", "One action per page, ad or email.", BLUE),
            ("How will I know?", "The number is agreed before anything goes live.", GREEN)]
    body = head() + t(72, 290, ["Three questions", [("before I ", None, False), ("build", VIOLET, True), (" anything", None, False)]], 96, INK, 400, lh=1.04)
    for i, (a, b, c) in enumerate(rows):
        y = 470 + i * 238
        body += (f'<rect x="72" y="{y}" width="936" height="214" rx="36" fill="{PAPER}"/><circle cx="170" cy="{y + 107}" r="54" fill="{c}"/>'
                 + t(170, y + 127, [str(i + 1)], 60, PAPER if c != GREEN else INK, 600, anchor="middle", track=0)
                 + t(264, y + 92, [a], 50, INK, 500, track=-0.03) + t(264, y + 150, [b], 30, "#4d4d4d", 400, track=-0.01))
    T.append(("03-list", "List", "Three points at most. Each one has a number, a line and a reason.", page(PANEL, body + foot(right="Save this for later"))))

    # 4 carousel cover
    T.append(("04-carousel-cover", "Carousel cover", "First slide of a case study. Name the client, the job and what is inside.", page(INK,
        head(PAPER, "#909090", "Case study") + f'<rect x="72" y="212" width="214" height="56" rx="28" fill="{GREEN}"/>' + t(179, 250, ["Paid work"], 27, INK, 600, anchor="middle", track=-0.01)
        + t(72, 440, [[("McMurry &amp; Hughes.", "#909090", False)], "A brand that shows", "the market before", [("it asks for ", None, False), ("anything", YELLOW, True), (".", None, False)]], 104, PAPER, 400, lh=1.06)
        + el("Target", 72, 930, 250) + el("Layers", 340, 950, 220) + el("Browser", 580, 930, 250) + el("Spark", 860, 960, 150)
        + foot(PAPER, "#909090", right="Swipe &#8594;"))))

    # 5 carousel inner
    T.append(("05-carousel-inner", "Carousel slide", "Inside slides. One idea each, numbered, same place every time.", page(PAPER,
        head(label="2 / 6") + f'<circle cx="150" cy="330" r="78" fill="{RED}"/>' + t(150, 362, ["2"], 92, PAPER, 600, anchor="middle", track=0)
        + t(72, 560, ["The strategy fits", [("in ", None, False), ("one line", RED, True), (".", None, False)]], 112, INK, 400, lh=1.04)
        + t(72, 780, ["We work outside the market our clients", "already search. Everything else in the brand", "book follows from that sentence."], 40, "#4d4d4d", 400, lh=1.38, track=-0.02)
        + f'<rect x="72" y="960" width="936" height="210" rx="36" fill="{PANEL}"/>' + el("Quote", 104, 985, 160)
        + t(290, 1052, ["The people you&#8217;re looking for", "aren&#8217;t always where you look."], 40, INK, 400, SERIF, lh=1.25, track=-0.01, style="italic")
        + "".join(f'<circle cx="{480 + i * 30}" cy="{H - 76}" r="8" fill="{INK if i == 1 else "#d9d9d9"}"/>' for i in range(6))
        + foot(left="", right="Swipe &#8594;"))))

    # 6 end card
    T.append(("06-end-card", "End card", "Last slide. One ask, one link, nothing else.", page(YELLOW,
        head(INK, "#6b5200", "Thanks for reading", mono=INK) + t(72, 420, [[("Hiring a", "#7a5f00", False)], [("marketer?", "#7a5f00", False)], "Let&#8217;s talk", "about the role."], 140, INK, 400, lh=1.02)
        + f'<rect x="72" y="1010" width="470" height="96" rx="24" fill="{INK}"/>' + t(307, 1071, ["jerichotinimbang.com"], 36, PAPER, 500, anchor="middle", track=-0.02)
        + el("Smile", 720, 930, 280, 8) + el("Cursor", 880, 1100, 150) + foot(INK, "#6b5200", left="Brand, web, ads &amp; data. One marketer."))))

    # 7 before / after
    T.append(("07-before-after", "Before and after", "For teardowns and rewrites. Same layout both sides so the change is the only difference.", page(PAPER,
        head(label="Teardown") + t(72, 250, [[("Same offer. ", None, False), ("Clearer", BLUE, True), (" ask.", None, False)]], 84, INK, 400)
        + f'<rect x="72" y="330" width="936" height="400" rx="40" fill="{PANEL}"/>' + f'<rect x="112" y="370" width="150" height="50" rx="25" fill="#d9d9d9"/>' + t(187, 404, ["Before"], 25, "#4d4d4d", 600, anchor="middle", track=0)
        + t(112, 510, ["Unlock seamless synergies", "with our best-in-class", "end-to-end solution."], 56, GREY, 400, lh=1.14)
        + f'<rect x="72" y="760" width="936" height="440" rx="40" fill="{BLUE}"/>' + f'<rect x="112" y="800" width="130" height="50" rx="25" fill="{YELLOW}"/>' + t(177, 834, ["After"], 25, INK, 600, anchor="middle", track=0)
        + t(112, 944, ["See who you could hire", "outside your usual search.", "One page, free, this week."], 56, PAPER, 400, lh=1.14)
        + el("Arrow up right", 840, 1000, 150) + foot())))

    # 8 belief
    T.append(("08-belief", "Belief", "A line I stand behind. Serif italic, lots of room, one element.", page(TINT[VIOLET],
        head(INK, "#6f55b5", mono=INK) + el("Quote", 60, 200, 230)
        + t(72, 560, ["A campaign is not", "done when it ships.", "It is done when", "you know if it", "worked."], 116, INK, 400, SERIF, lh=1.05, track=-0.02, style="italic")
        + el("Bar chart", 760, 950, 250) + el("Spark", 660, 1110, 90) + foot(INK, "#6f55b5"))))

    # 9 announcement
    T.append(("09-announcement", "Announcement", "News about me: open to work, a new role, a new project.", page(GREEN,
        head(INK, "#0b5c2b", "Update", mono=INK) + el("Open to work", 72, 190, 250)
        + t(72, 640, ["Open to", "marketing", [("roles.", PAPER, True)]], 190, INK, 400, lh=0.98, track=-0.05)
        + t(72, 1080, ["Budapest or remote. Brand, web, paid media,", "CRM and analytics. No sponsorship needed."], 38, INK, 400, lh=1.36, track=-0.02)
        + el("Globe", 560, 250, 170) + el("Hello", 770, 420, 240, 8) + foot(INK, "#0b5c2b", right="Message me &#8594;"))))
    return T


def banner():
    w, h = 1584, 396
    body = (sig(560, 88, 26, 8) + t(560, 204, [[("Brand, web, ads &amp; data.", GREY, False)]], 62, INK, 400)
            + t(560, 274, ["One marketer."], 62, INK, 400)
            + t(560, 330, ["jerichotinimbang.com"], 26, GREY, 400, track=-0.01)
            + el("Megaphone", 1190, 40, 150, -8) + el("Browser", 1360, 56, 170, 6) + el("Bar chart", 1200, 214, 150) + el("Colour wheel", 1376, 236, 130)
            + el("Spark", 1516, 250, 50) + el("Burst 12", 1100, 230, 76) + el("Wave", 1090, 60, 76))
    return ("banner", "Profile banner", "1584 x 396. The left third stays clear for the profile photo.", page(PANEL, body, w, h))


def write():
    out = ROOT / "linkedin" / "svg"
    out.mkdir(parents=True, exist_ok=True)
    items = templates() + [banner()]
    for slug, name, note, svg in items:
        (out / f"{slug}.svg").write_text(svg, encoding="utf-8")
    return items


if __name__ == "__main__":
    print(len(write()), "templates")
