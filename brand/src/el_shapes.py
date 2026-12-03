"""Abstract elements: geometry, bursts, blooms, blobs, lines, arrows, patterns, sky."""
import math
from core import *

ITEMS = []


def add(cat, name, inner, defs=""):
    ITEMS.append({"cat": cat, "name": name, "inner": inner, "defs": defs})


# ================================================================ GEOMETRY
def cell(x, y, s, spec):
    if not spec:
        return ""
    k, col = spec.split(":")
    col = globals()[col]
    cx, cy = x + s / 2, y + s / 2
    if k.startswith("q-"):
        return QUARTER(x, y, s, k[2:], col)
    if k.startswith("h-"):
        a = {"u": 0, "r": 90, "d": 180, "l": 270}[k[2:]]
        ox, oy = {"u": (cx, y + s), "d": (cx, y), "l": (x + s, cy), "r": (x, cy)}[k[2:]]
        return HALF(ox, oy, s / 2, a, col)
    if k == "c":
        return C(cx, cy, s / 2, col)
    if k == "s":
        return R(x, y, s, s, col)
    if k == "d":
        return C(cx, cy, s / 4, col)
    if k == "r":
        return RING(cx, cy, s / 2 - s * .14, s * .28, col)
    if k == "x":
        return POLY([(cx, y), (x + s, cy), (cx, y + s), (x, cy)], col)
    if k.startswith("t-"):
        p = {"tl": [(x, y), (x + s, y), (x, y + s)], "tr": [(x, y), (x + s, y), (x + s, y + s)],
             "br": [(x + s, y), (x + s, y + s), (x, y + s)], "bl": [(x, y), (x + s, y + s), (x, y + s)]}[k[2:]]
        return POLY(p, col)
    return ""


TILES = [
    ("Pinwheel", ["q-br:RED", "q-bl:BLUE", "q-tr:YELLOW", "q-tl:GREEN"]),
    ("Clover", ["q-tl:VIOLET", "q-tr:PINK", "q-bl:SKY", "q-br:YELLOW"]),
    ("Two and two", ["c:BLUE", "s:RED", "s:YELLOW", "c:GREEN"]),
    ("Leaf pair", ["q-tl:GREEN", "q-br:GREEN", "q-br:YELLOW", "q-tl:BLUE"]),
    ("Wave tile", ["q-bl:BLUE", "q-tr:SKY", "q-tr:VIOLET", "q-bl:PINK"]),
    ("Sunrise tile", ["h-u:ORANGE", "h-u:YELLOW", "s:RED", "s:BLUE"]),
    ("Arch tile", ["q-br:VIOLET", "q-bl:VIOLET", "s:VIOLET", "s:PINK"]),
    ("Corner dots", ["d:RED", "q-bl:BLUE", "q-tr:GREEN", "d:YELLOW"]),
    ("Diamond set", ["x:RED", "c:YELLOW", "c:SKY", "x:VIOLET"]),
    ("Triangles", ["t-br:BLUE", "t-bl:GREEN", "t-tr:YELLOW", "t-tl:RED"]),
    ("Arrow tile", ["t-br:ORANGE", "t-bl:ORANGE", "s:INK", "q-tl:PINK"]),
    ("Rings and blocks", ["r:BLUE", "s:YELLOW", "s:GREEN", "r:RED"]),
    ("Fish scale", ["h-d:SKY", "h-d:BLUE", "h-d:VIOLET", "h-d:PINK"]),
    ("Stair tile", ["s:RED", "", "s:ORANGE", "s:YELLOW"]),
    ("Eye tile", ["q-br:INK", "q-bl:INK", "q-tr:INK", "q-tl:INK"]),
    ("Moon tile", ["c:YELLOW", "q-bl:ORANGE", "q-tr:BLUE", "c:SKY"]),
    ("Petal tile", ["q-tl:PINK", "q-br:RED", "q-br:ORANGE", "q-tl:YELLOW"]),
    ("Checker", ["s:BLUE", "c:BLUE", "c:GREEN", "s:GREEN"]),
    ("Flag tile", ["t-tl:RED", "t-br:BLUE", "t-br:GREEN", "t-tl:VIOLET"]),
    ("Keyhole tile", ["q-br:GREEN", "q-bl:GREEN", "x:YELLOW", "x:ORANGE"]),
]
for name, cells in TILES:
    s = 96
    inner = "".join(cell(24 + (i % 2) * s, 24 + (i // 2) * s, s, sp) for i, sp in enumerate(cells))
    if name == "Eye tile":
        inner += C(M, M, 40, PAPER) + C(M, M, 22, BLUE)
    add("Geometry", name, inner)

# single forms
add("Geometry", "Arch", P("M36 216V120a84 84 0 0 1 168 0v96h-52v-96a32 32 0 0 0-64 0v96Z", BLUE) + C(M, 190, 22, YELLOW))
add("Geometry", "Double arch", P("M24 204v-72a48 48 0 0 1 96 0v72Z", RED) + P("M120 204v-72a48 48 0 0 1 96 0v72Z", PINK) + R(24, 204, 192, 14, INK))
add("Geometry", "Stairs", R(24, 168, 192, 48, VIOLET) + R(72, 120, 144, 48, BLUE) + R(120, 72, 96, 48, SKY) + R(168, 24, 48, 48, GREEN))
add("Geometry", "Totem", C(M, 60, 36, RED) + R(84, 96, 72, 60, YELLOW) + POLY([(M, 156), (168, 216), (72, 216)], BLUE))
add("Geometry", "Totem two", HALF(M, 72, 48, 0, GREEN) + R(72, 72, 96, 48, INK) + C(96, 168, 48, PINK) + C(144, 168, 48, ORANGE))
add("Geometry", "Eclipse", C(100, 120, 76, YELLOW) + C(146, 120, 70, VIOLET))
add("Geometry", "Overlap", C(92, 100, 64, RED) + C(148, 100, 64, BLUE) + C(120, 148, 64, YELLOW) + C(120, 116, 22, INK))
add("Geometry", "Target block", R(24, 24, 192, 192, BLUE, 28) + C(M, M, 72, PAPER) + C(M, M, 48, RED) + C(M, M, 20, YELLOW))
add("Geometry", "Pills", R(24, 36, 192, 48, GREEN, 24) + R(24, 96, 132, 48, YELLOW, 24) + R(84, 156, 132, 48, VIOLET, 24) + C(192, 120, 24, RED) + C(48, 180, 24, SKY))
add("Geometry", "Capsule cross", R(84, 24, 72, 192, ORANGE, 36) + R(24, 84, 192, 72, PINK, 36) + C(M, M, 24, INK))
add("Geometry", "Plus", P("M88 24h64v64h64v64h-64v64H88v-64H24V88h64Z", RED))
add("Geometry", "Soft plus", R(92, 24, 56, 192, BLUE, 28) + R(24, 92, 192, 56, BLUE, 28) + C(M, M, 18, YELLOW))
add("Geometry", "Hexagon", NGON(M, M, 6, 92, GREEN, 30, 8) + NGON(M, M, 6, 52, YELLOW, 0, 6) + C(M, M, 18, INK))
add("Geometry", "Diamond", POLY([(M, 28), (212, M), (M, 212), (28, M)], VIOLET, 8) + POLY([(M, 76), (164, M), (M, 164), (76, M)], PINK, 6))
add("Geometry", "Cube", POLY([(M, 32), (200, 76), (M, 120), (40, 76)], SKY) + POLY([(40, 76), (M, 120), (M, 212), (40, 168)], BLUE) + POLY([(200, 76), (M, 120), (M, 212), (200, 168)], VIOLET))
add("Geometry", "Slice", PIE(M, M, 92, 40, 320, YELLOW) + PIE(M, 104, 92, 320, 40, RED))
add("Geometry", "Heart", P("M120 208C48 160 24 118 24 86a48 48 0 0 1 96-10 48 48 0 0 1 96 10c0 32-24 74-96 122Z", RED) + C(84, 84, 14, PINK))
add("Geometry", "Scallop", "".join(C(*pol(M, M, 66, i * 36), 30, PINK) for i in range(10)) + C(M, M, 70, PINK) + C(M, M, 34, RED))
add("Geometry", "Half stack", HALF(M, 96, 72, 0, BLUE) + HALF(M, 156, 72, 0, SKY) + HALF(M, 216, 72, 0, GREEN))
add("Geometry", "Quarter fan", QUARTER(24, 24, 192, "bl", RED) + QUARTER(24, 72, 144, "bl", ORANGE) + QUARTER(24, 120, 96, "bl", YELLOW) + QUARTER(24, 168, 48, "bl", PAPER))
add("Geometry", "Rings linked", RING(92, 120, 54, 22, BLUE) + RING(148, 120, 54, 22, RED) + ARC(92, 120, 54, 20, 100, BLUE, 22, "butt"))
add("Geometry", "Semicircle pair", HALF(M, 114, 90, 0, VIOLET) + HALF(M, 126, 90, 180, YELLOW))
add("Geometry", "Split circle", PIE(M, M, 92, 0, 90, RED) + PIE(M, M, 92, 90, 180, BLUE) + PIE(M, M, 92, 180, 270, GREEN) + PIE(M, M, 92, 270, 360, VIOLET) + C(M, M, 34, PAPER))
add("Geometry", "Triangle stack", POLY([(M, 30), (176, 104), (64, 104)], YELLOW, 6) + POLY([(M, 82), (196, 160), (44, 160)], ORANGE, 6) + POLY([(M, 134), (212, 210), (28, 210)], RED, 6))

# ================================================================ BURSTS
BURSTS = [
    ("Burst 8", 8, 94, 52, RED, 0), ("Burst 12", 12, 94, 62, YELLOW, 0), ("Burst 16", 16, 94, 70, ORANGE, 0),
    ("Burst 24", 24, 94, 76, PINK, 0), ("Star 5", 5, 96, 42, YELLOW, 0), ("Star 6", 6, 94, 52, BLUE, 0),
    ("Star 4", 4, 96, 34, VIOLET, 0), ("Star 10", 10, 94, 58, GREEN, 0), ("Burst 32", 32, 94, 82, SKY, 0),
]
for name, n, r1, r2, col, rot in BURSTS:
    inner = STAR(M, M, n, r1, r2, col, rot, 4)
    if n in (12, 24):
        inner += C(M, M, 30, INK if col == YELLOW else PAPER)
    if n == 16:
        inner += C(M, M, 40, YELLOW) + C(M, M, 16, RED)
    if n == 32:
        inner += C(M, M, 52, BLUE)
    add("Bursts", name, inner)
add("Bursts", "Spark", SPARK(M, M, 96, BLUE))
add("Bursts", "Spark trio", SPARK(96, 132, 72, YELLOW) + SPARK(176, 68, 40, RED) + SPARK(188, 176, 26, VIOLET))
add("Bursts", "Asterisk", "".join(ROT(i * 60, R(102, 28, 36, 184, RED, 18)) for i in range(3)))
add("Bursts", "Asterisk eight", "".join(ROT(i * 45, R(106, 26, 28, 188, VIOLET, 14)) for i in range(4)) + C(M, M, 22, YELLOW))
add("Bursts", "Rays", "".join(ROT(i * 30, R(113, 26, 14, 52, ORANGE, 7)) for i in range(12)) + C(M, M, 40, YELLOW))
add("Bursts", "Pop", "".join(ROT(i * 45, R(111, 24, 18, 46, [RED, BLUE, GREEN, VIOLET, YELLOW, ORANGE, PINK, SKY][i], 9)) for i in range(8)))
add("Bursts", "Seal", STAR(M, M, 20, 96, 82, GREEN, 0, 3) + RING(M, M, 60, 6, PAPER) + SPARK(M, M, 36, PAPER))

# ================================================================ BLOOMS
def bloom(n, pr, dist, col, centre, cr, rot=0):
    return "".join(C(*pol(M, M, dist, rot + i * 360 / n), pr, col) for i in range(n)) + C(M, M, dist, col) + C(M, M, cr, centre)


add("Blooms", "Daisy", bloom(8, 30, 62, PINK, YELLOW, 34))
add("Blooms", "Clover bloom", bloom(4, 48, 46, GREEN, YELLOW, 22))
add("Blooms", "Five petal", bloom(5, 42, 52, VIOLET, YELLOW, 26))
add("Blooms", "Six petal", bloom(6, 38, 56, RED, PINK, 28))
add("Blooms", "Sunflower", STAR(M, M, 14, 96, 64, YELLOW, 0, 6) + C(M, M, 44, ORANGE) + C(M, M, 22, INK))
add("Blooms", "Tulip", P("M120 150c-44 0-64-30-64-62V40l32 30 32-38 32 38 32-30v48c0 32-20 62-64 62Z", RED) + R(113, 148, 14, 68, GREEN, 7) + P("M120 206c0-30 22-44 52-44 0 30-22 44-52 44Z", GREEN))
add("Blooms", "Pinwheel bloom", "".join(ROT(i * 90, P("M120 120V28a46 46 0 0 1 0 92Z", [RED, YELLOW, BLUE, GREEN][i])) for i in range(4)) + C(M, M, 14, INK))
add("Blooms", "Petal ring", "".join(ROT(i * 45, E(M, 62, 20, 38, [PINK, VIOLET][i % 2])) for i in range(8)) + C(M, M, 26, YELLOW))
add("Blooms", "Leaf sprig", L("M120 212V70", GREEN, 10) + "".join(P(f"M120 {y}c{s * 14}-26 {s * 44}-34 {s * 66}-26-{s * 6} 24-{s * 30} 36-{s * 66} 26Z", GREEN if s > 0 else "#12a150") for y, s in [(180, 1), (150, -1), (120, 1), (92, -1)]) + C(M, 52, 24, RED))
add("Blooms", "Rosette", "".join(C(*pol(M, M, 58, i * 60), 38, [RED, ORANGE, YELLOW, GREEN, BLUE, VIOLET][i]) for i in range(6)) + C(M, M, 30, PAPER))

# ================================================================ BLOBS
BLOBS = [
    ("Blob one", [88, 70, 92, 74, 84, 66, 90, 78], RED, 0), ("Blob two", [92, 62, 80, 94, 66, 86, 72, 90], BLUE, 20),
    ("Blob three", [70, 94, 76, 60, 92, 80, 64, 88], GREEN, 45), ("Blob four", [94, 78, 60, 86, 92, 66, 84, 70], VIOLET, 10),
    ("Blob five", [80, 94, 70, 92, 62, 90, 74, 86], YELLOW, 30), ("Blob six", [90, 66, 94, 70, 88, 62, 92, 76], PINK, 60),
]
for i, (name, radii, col, rot) in enumerate(BLOBS):
    inner = BLOB(M, M, radii, col, rot)
    extra = [C(96, 104, 16, PAPER), SPARK(150, 96, 26, YELLOW), RING(M, M, 30, 12, PAPER), C(104, 132, 12, INK) + C(140, 108, 12, INK),
             L("M84 128q18-28 36 0t36 0", INK, 10), SPARK(M, M, 40, PAPER)][i]
    add("Blobs", name, inner + extra)
add("Blobs", "Bean", P(smooth([(60, 60), (120, 44), (180, 70), (196, 130), (150, 150), (140, 196), (80, 200), (44, 140)], True, 1.0), ORANGE) + C(150, 96, 14, PAPER))
add("Blobs", "Puddle", P(smooth([(40, 130), (70, 80), (130, 96), (170, 60), (206, 110), (190, 170), (120, 190), (70, 180)], True, 1.0), SKY) + C(96, 130, 10, PAPER) + C(150, 140, 16, PAPER))

# ================================================================ LINES
add("Lines", "Wave", WAVE(28, 212, 84, 16, 4, BLUE, 16) + WAVE(28, 212, 124, 16, 4, SKY, 16) + WAVE(28, 212, 164, 16, 4, VIOLET, 16))
add("Lines", "Zigzag", ZIG(30, 210, 90, 20, 6, RED, 16) + ZIG(30, 210, 150, 20, 6, YELLOW, 16))
add("Lines", "Spiral", L("M120 120c0-10 14-10 14 2 0 20-30 20-30-4 0-34 48-34 48 6 0 50-68 50-68-8 0-66 88-66 88 10 0 80-108 80-108-12", VIOLET, 14))
add("Lines", "Loop", L("M28 150c40 0 70-10 92-40s20-70-8-70-34 40-6 76 70 40 106 34", ORANGE, 16))
add("Lines", "Spring", "".join(f'<ellipse cx="{56 + i * 32}" cy="120" rx="26" ry="68" fill="none" stroke="{GREEN}" stroke-width="12"/>' for i in range(5)))
add("Lines", "Scribble", L("M36 96 196 60 44 128l156-28L52 164l140-24-96 60", PINK, 14))
add("Lines", "Underline", L("M28 104c50-18 130-22 184-10", INK, 14) + L("M40 140c50-16 110-18 160-8", RED, 14) + L("M64 174c36-10 76-12 112-6", YELLOW, 14))
add("Lines", "Circle mark", L("M176 60C120 28 44 58 40 118s52 94 106 86 70-70 46-112S108 44 76 76", BLUE, 12))
add("Lines", "Arcs", ARC(M, 196, 150, -34, 34, RED, 16) + ARC(M, 196, 112, -38, 38, ORANGE, 16) + ARC(M, 196, 74, -44, 44, YELLOW, 16) + C(M, 196, 18, INK))
add("Lines", "Dash ring", RING(M, M, 80, 16, GREEN, "30 20.3") + C(M, M, 30, YELLOW))
add("Lines", "Cross hatch", "".join(L(f"M{40 + i * 40} 40 {40 + i * 40} 200", SKY, 12) for i in range(5)) + "".join(L(f"M40 {60 + i * 40} 200 {60 + i * 40}", BLUE, 12) for i in range(4)))
add("Lines", "Dotted route", L("M44 192c10-90 60-30 86-76s20-60 66-68", VIOLET, 13, dash="0.1 25") + C(200, 46, 18, RED) + C(44, 194, 13, INK))
add("Lines", "Bolt line", L("M150 28 70 128h60l-40 84", YELLOW, 20, join="round") + L("M150 28 70 128h60l-40 84", INK, 5))
add("Lines", "Knot", L("M60 60c120 0 120 120 0 120M180 60C60 60 60 180 180 180", RED, 16) + C(60, 60, 14, INK) + C(180, 180, 14, INK))

# ================================================================ ARROWS
def arrow_up(col, w=44, head=92):
    return P(f"M120 24 {120 + head} {24 + head}h-{f(head - w / 2)}v100h-{w}v-100h-{f(head - w / 2)}Z", col)


add("Arrows", "Arrow up", POLY([(M, 30), (200, 112), (146, 112), (146, 210), (94, 210), (94, 112), (40, 112)], GREEN, 8))
add("Arrows", "Arrow up right", ROT(45, POLY([(M, 30), (196, 108), (144, 108), (144, 210), (96, 210), (96, 108), (44, 108)], RED, 8)))
add("Arrows", "Arrow right pill", R(24, 84, 192, 72, BLUE, 36) + L("M70 120h96M134 92l32 28-32 28", PAPER, 14))
add("Arrows", "Chevrons", L("M48 70l52 50-52 50", YELLOW, 22) + L("M100 70l52 50-52 50", ORANGE, 22) + L("M152 70l52 50-52 50", RED, 22))
add("Arrows", "U turn", L("M72 200V104a48 48 0 0 1 96 0v72", VIOLET, 22) + L("M132 150l36 36 36-36", VIOLET, 22))
add("Arrows", "Swoop", L("M36 190c20-90 80-130 150-120", PINK, 18) + L("M150 44l40 26-26 40", PINK, 18))
add("Arrows", "Both ways", L("M40 88h150M150 52l40 36-40 36", BLUE, 18) + L("M200 160H50M90 124l-40 36 40 36", GREEN, 18))
add("Arrows", "Cursor", POLY([(60, 36), (196, 126), (134, 138), (168, 204), (138, 218), (106, 152), (60, 192)], INK, 7) + POLY([(74, 62), (166, 122), (118, 130), (96, 150), (74, 166)], PAPER, 2))
add("Arrows", "Cursor colour", POLY([(60, 36), (196, 126), (134, 138), (168, 204), (138, 218), (106, 152), (60, 192)], BLUE, 7) + SPARK(182, 60, 30, YELLOW))
add("Arrows", "Growth arrow", L("M36 190 96 130l36 36 72-84", GREEN, 20) + L("M156 76h52v52", GREEN, 20))
add("Arrows", "Down arrow badge", C(M, M, 96, ORANGE) + L("M120 68v100M80 130l40 40 40-40", PAPER, 18))
add("Arrows", "Refresh", ARC(M, M, 72, 40, 330, SKY, 20) + POLY([(M + 8, 26), (M + 62, 50), (M + 14, 84)], SKY, 6))

# ================================================================ PATTERNS
def clipped(cid, shape, body):
    return G(body, clip=cid), CLIP(cid, shape)


b, d = clipped("p1", C(M, M, 96, INK), R(0, 0, 240, 240, YELLOW) + "".join(C(36 + x * 34 + (y % 2) * 17, 36 + y * 30, 9, INK) for x in range(6) for y in range(7)))
add("Patterns", "Dots", b, d)
b, d = clipped("p2", R(24, 24, 192, 192, INK, 28), R(0, 0, 240, 240, PAPER) + "".join(R(-40 + i * 44, -40, 22, 340, RED, 0, 35) for i in range(8)))
add("Patterns", "Stripes", b, d)
b, d = clipped("p3", R(24, 24, 192, 192, INK, 28), R(0, 0, 240, 240, BLUE) + "".join(R(24 + x * 48, 24 + y * 48, 48, 48, SKY) for x in range(4) for y in range(4) if (x + y) % 2))
add("Patterns", "Checkerboard", b, d)
add("Patterns", "Concentric", "".join(C(M, M, r, c) for r, c in [(96, VIOLET), (78, PINK), (60, VIOLET), (42, PINK), (24, VIOLET), (8, PAPER)]))
b, d = clipped("p5", C(M, M, 96, INK), R(0, 0, 240, 240, GREEN) + "".join(WAVE(0, 240, 44 + i * 34, 9, 6, PAPER, 9) for i in range(6)))
add("Patterns", "Waves", b, d)
b, d = clipped("p6", R(24, 24, 192, 192, INK, 28), R(0, 0, 240, 240, ORANGE) + "".join(L(f"M{24 + i * 32} 0V240M0 {24 + i * 32}H240", PAPER, 5) for i in range(7)))
add("Patterns", "Grid", b, d)
b, d = clipped("p7", C(M, M, 96, INK), R(0, 0, 240, 240, PINK) + "".join(C(30 + x * 30, 30 + y * 30, 2 + (x + y) * 1.1, RED) for x in range(7) for y in range(7)))
add("Patterns", "Halftone", b, d)
b, d = clipped("p8", R(24, 24, 192, 192, INK, 28), R(0, 0, 240, 240, YELLOW) + "".join(ZIG(0, 240, 44 + i * 40, 12, 8, INK, 9) for i in range(5)))
add("Patterns", "Chevron field", b, d)
b, d = clipped("p9", C(M, M, 96, INK), R(0, 0, 240, 240, SKY) + "".join(QUARTER(x * 48, y * 48, 48, ["tl", "br"][(x + y) % 2], BLUE) for x in range(5) for y in range(5)))
add("Patterns", "Quarter field", b, d)
b, d = clipped("p10", R(24, 24, 192, 192, INK, 28), R(0, 0, 240, 240, VIOLET) + "".join(SPARK(48 + x * 48, 48 + y * 48, 16, YELLOW if (x + y) % 2 else PAPER) for x in range(4) for y in range(4)))
add("Patterns", "Spark field", b, d)

# ================================================================ SKY
add("Sky", "Sun", "".join(ROT(i * 45, R(111, 22, 18, 40, ORANGE, 9)) for i in range(8)) + C(M, M, 52, YELLOW))
add("Sky", "Moon", P("M150 28a94 94 0 1 0 62 140A76 76 0 0 1 150 28Z", VIOLET) + SPARK(176, 76, 22, YELLOW) + C(196, 122, 7, YELLOW))
add("Sky", "Cloud", C(84, 140, 44, SKY) + C(128, 108, 54, SKY) + C(172, 142, 40, SKY) + R(84, 138, 88, 46, SKY))
add("Sky", "Rainbow", ARC(M, 176, 88, -90, 90, RED, 22, "butt") + ARC(M, 176, 66, -90, 90, YELLOW, 22, "butt") + ARC(M, 176, 44, -90, 90, GREEN, 22, "butt") + ARC(M, 176, 22, -90, 90, BLUE, 22, "butt"))
add("Sky", "Planet", C(M, M, 60, ORANGE) + E(M, M, 104, 26, VIOLET, -20) + PIE(M, M, 60, 250, 70, ORANGE) + C(100, 100, 12, YELLOW))
add("Sky", "Drop", P("M120 28c40 50 64 86 64 118a64 64 0 0 1-128 0c0-32 24-68 64-118Z", BLUE) + ARC(M, 146, 40, 200, 250, PAPER, 10))
add("Sky", "Flame", P("M124 24c8 40 60 64 60 120a64 64 0 0 1-128 0c0-28 14-44 30-60 2 20 10 28 20 30-6-40 0-66 18-90Z", ORANGE) + P("M120 208a34 34 0 0 1-34-34c0-22 20-30 34-58 14 28 34 36 34 58a34 34 0 0 1-34 34Z", YELLOW))
add("Sky", "Bolt", POLY([(140, 24), (56, 132), (112, 132), (92, 216), (184, 100), (126, 100)], YELLOW, 6))
add("Sky", "Mountain", POLY([(24, 204), (96, 76), (168, 204)], BLUE, 6) + POLY([(92, 204), (156, 108), (216, 204)], VIOLET, 6) + C(180, 60, 24, YELLOW))
add("Sky", "Globe", C(M, M, 92, BLUE) + E(M, M, 40, 92, SKY) + E(M, M, 14, 92, BLUE) + R(28, 113, 184, 14, PAPER, 7) + L("M44 76q76 26 152 0M44 164q76-26 152 0", PAPER, 8))
add("Sky", "Leaf", P("M40 200C40 104 104 40 200 40c0 96-64 160-160 160Z", GREEN) + L("M60 180 150 90", PAPER, 8))
add("Sky", "Shooting star", L("M36 196 122 110", SKY, 14) + L("M36 150 96 90", PINK, 10) + L("M84 200 136 148", YELLOW, 10) + STAR(160, 80, 5, 50, 22, YELLOW, 20, 4))
