"""Build the personal brand book: brand/book.html (print source for the PDF) and, with --preview DIR, a page fragment for review.
Run: python3 brand/src/build_book.py [--preview DIR]"""
import base64
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import core as K  # noqa: E402
import build_elements  # noqa: E402
import linkedin  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
ITEMS = build_elements.collect()
EL = {it["name"]: it for it in ITEMS}
RED, BLUE, GREEN, VIOLET, YELLOW, ORANGE, PINK, SKY = K.RED, K.BLUE, K.GREEN, K.VIOLET, K.YELLOW, K.ORANGE, K.PINK, K.SKY
INK, GREY = K.INK, K.GREY
EDITION = "Edition 1 &middot; December 2026"


def data_uri(path, mime="image/webp"):
    return f"data:{mime};base64," + base64.b64encode(Path(path).read_bytes()).decode()


IMG = {
    "avatar": data_uri(REPO / "assets/img/avatar.webp"),
    "portrait": data_uri(REPO / "assets/img/portrait-card.webp"),
    "home": data_uri(ROOT / "src/img/home.webp"),
    "case": data_uri(ROOT / "src/img/case.webp"),
    "resume": data_uri(ROOT / "src/img/resume.webp"),
}


# ---------------------------------------------------------------- small parts
def sig(mono=None, cls="sig"):
    c = [mono] * 4 if mono else [RED, BLUE, GREEN, VIOLET]
    return (f'<svg class="{cls}" viewBox="0 0 109 22" aria-hidden="true"><circle cx="11" cy="11" r="11" fill="{c[0]}"/><rect x="29" width="22" height="22" fill="{c[1]}"/>'
            f'<polygon points="69,0 80,22 58,22" fill="{c[2]}"/><path d="M87 22V0a22 22 0 0 1 22 22Z" fill="{c[3]}"/></svg>')


def block(mono=None, cls="blockmark", bg=None):
    c = [mono] * 4 if mono else [RED, BLUE, GREEN, VIOLET]
    b = f'<rect x="-9" y="-9" width="69" height="69" rx="14" fill="{bg}"/>' if bg else ""
    return (f'<svg class="{cls}" viewBox="-9 -9 69 69" aria-hidden="true">{b}<circle cx="11" cy="11" r="11" fill="{c[0]}"/><rect x="29" width="22" height="22" fill="{c[1]}"/>'
            f'<polygon points="11,29 22,51 0,51" fill="{c[2]}"/><path d="M29 51V29a22 22 0 0 1 22 22Z" fill="{c[3]}"/></svg>')


def e(name, w, x, y, rot=0):
    """An element placed on the page: width, left, top in page-width units."""
    r = f"rotate:{rot}deg;" if rot else ""
    return f'<i class="el" style="width:{w}cqw;left:{x}cqw;top:{y}cqw;{r}">{EL[name]["svg"]}</i>'


def inline(name, w):
    return f'<i class="eli" style="width:{w}cqw">{EL[name]["svg"]}</i>'


def lockup(ink=INK, mono=None):
    return f'<span class="lockup" style="color:{ink}">{sig(mono)}<b>Jericho Tinimbang</b></span>'


PAGES = []
MARK = {}


def page(section, body, bg="#ffffff", ink=INK, mute=GREY, bare=False, mono=None):
    n = len(PAGES) + 1
    furn = "" if bare else (
        f'<div class="top" style="color:{mute}"><span class="who" style="color:{ink}">{sig(mono)}<b>Jericho Tinimbang</b><span style="color:{mute}">Brand book</span></span><span>{section}</span></div>'
        f'<div class="bot" style="color:{mute}"><span>{n:02d}</span><span>{EDITION}</span></div>')
    PAGES.append(f'<section class="pg" id="p{n}" style="background:{bg};color:{ink}">{furn}<div class="in">{body}</div></section>')



def opener(num, name, title, text, bg, ink=INK, mute="#4d4d4d", els="", mono=INK):
    MARK[f"@P{num}@"] = len(PAGES) + 1
    page(name, f'<div class="open"><span class="eye" style="color:{mute}">{num:02d}</span>'
         f'<h2 class="d1"><span style="color:{mute}">{name}.</span><br>{title}</h2><p class="lead" style="color:{ink};max-width:44cqw">{text}</p></div>{els}',
         bg=bg, ink=ink, mute=mute, mono=mono)


# ================================================================ 01 cover
page("", f'''
<div class="cover">
  <div class="cv-top">{lockup()}<span class="eye">{EDITION}</span></div>
  <h1 class="d0"><span class="g">Brand, web, ads<br>&amp; data.</span><br>One marketer.</h1>
  <div class="cv-bot"><span class="lead">Personal brand book</span><span class="eye">Strategy &middot; Logo &middot; Design system &middot; 232 elements &middot; LinkedIn</span></div>
</div>
{e("Megaphone", 15, 64, 7, -8)}{e("Browser", 15, 80, 11, 6)}{e("Bar chart", 12, 70, 43)}{e("Colour wheel", 11, 84, 31)}
{e("Spark trio", 7, 55, 21)}{e("Cursor colour", 9, 84, 47)}{e("Wave", 7, 55, 9)}{e("Smile", 8, 73, 28, 10)}{e("Pinwheel", 7, 62, 30)}{e("Asterisk", 6, 61, 49)}
''', bare=True)


# ================================================================ contents
toc = [(1, "Strategy", "Who I am, who I am for and the idea behind the work."), (2, "Voice", "How I sound on the site, the r&eacute;sum&eacute; and LinkedIn."),
       (3, "Logo", "The signature: the idea, construction, versions, rules and motion."), (4, "Visual system", "Colour, typography, the design system and 232 elements."),
       (5, "Imagery", "The portrait, the colour grade and how work is shown."), (6, "Applications", "Website, r&eacute;sum&eacute;, email and LinkedIn templates."),
       (7, "Governance", "Checks, files, rollout and credits.")]
page("Contents", '<span class="eye">Contents</span><div class="toc">' + "".join(
    f'<div class="toc-r"><span class="n">{n:02d}</span><span class="t">{t}</span><span class="d">{d}</span><span class="n">@P{n}@</span></div>' for n, t, d in toc) + "</div>")


# ================================================================ 01 strategy
opener(1, "Strategy", "Who I am and who I am for.", "Before any colour or shape: what I do, who needs it, and why one person doing all four is the point.", K.TINT[RED],
       els=e("Target", 17, 70, 12) + e("Speech bubble", 13, 60, 40, -6) + e("Brand pill", 14, 78, 42, 8) + e("Spark", 6, 90, 8))

page("Strategy &middot; The idea", f'''
<span class="eye">The idea</span>
<h2 class="d1" style="margin-top:2cqw">A marketer who<br>can <i class="s" style="color:{RED}">make</i> the work.</h2>
{e("Pen nib", 10, 62, 9, -8)}{e("Code", 10, 74, 6)}{e("Megaphone", 12, 84, 12, 6)}{e("Bar chart", 10, 67, 25)}{e("Spark trio", 7, 80, 28)}
<div class="cols c3" style="margin-top:auto">
  <div><h3 class="d4">What I do</h3><p>I find where the growth is, build what it takes to get it, and measure whether it worked.</p></div>
  <div><h3 class="d4">What is different</h3><p>I can make it myself. I know design, I build the site, and I write the SQL. A campaign of mine goes from idea to live to measured without waiting on anyone.</p></div>
  <div><h3 class="d4">The name for it</h3><p><b style="color:{INK}">Full-stack marketer.</b> It is the title on my site, my r&eacute;sum&eacute; and my LinkedIn. I do not swap it for &ldquo;growth hacker&rdquo; or &ldquo;specialist&rdquo;.</p></div>
</div>''')

proof = [("245", "dormant borrowers reactivated, worth about $340K in new lending", "Maya Business", GREEN),
         ("+38%", "more qualified leads while the cost of each one fell 34%", "33 Bondi", BLUE),
         ("92", "page brand book, plus the live website, for a recruiting firm", "McMurry &amp; Hughes", RED),
         ("+35%", "active merchants in a 33.5K member community I revived", "Maya Business", VIOLET)]
page("Strategy &middot; Positioning", f'''
<div class="cols c2" style="gap:4cqw;flex:1">
  <div class="stack"><span class="eye">Positioning</span>
    <p class="quote">For teams that need marketing done end to end, I am the marketer who plans it, makes it and measures it myself, across brand, web, ads and data.</p>
    <div class="kv"><div><span class="eye">Tagline</span><b>Brand, web, ads &amp; data. One marketer.</b></div>
    <div><span class="eye">One line</span><b>Marketing I plan, make and measure myself.</b></div>
    <div><span class="eye">Call to action</span><b>Hiring a marketer? Let&rsquo;s talk about the role.</b></div></div>
  </div>
  <div class="stack"><span class="eye">Proof I lead with</span><div class="cols c2" style="flex:1">''' + "".join(
    f'<div class="panel proof"><b class="num" style="color:{c}">{n}</b><p>{t}</p><span class="eye">{s}</span></div>' for n, t, s, c in proof) + '''</div>
  <p class="small">Every number comes from my portfolio and carries its source. If I cannot name where a number came from, I do not use it.</p></div>
</div>''')

pillars = [("Brand", RED, "#fff", "circle", "Strategy, positioning, voice, identity and the brand book that holds them together.", "McMurry &amp; Hughes: strategy and a 92-page book"),
           ("Web", BLUE, "#fff", "square", "Sites I design and build myself, by hand or in Framer, WordPress and Wix.", "mcmurry-hughes.com, live in my design"),
           ("Ads", GREEN, INK, "triangle", "Paid search and social, landing pages and conversion work.", "33 Bondi: four client accounts"),
           ("Data", VIOLET, "#fff", "quarter", "SQL segments, CRM journeys, GA4 and reporting that shows what worked.", "Maya Business: CRM and lifecycle")]
shape = {"circle": '<svg viewBox="0 0 22 22"><circle cx="11" cy="11" r="11" fill="currentColor"/></svg>', "square": '<svg viewBox="0 0 22 22"><rect width="22" height="22" fill="currentColor"/></svg>',
         "triangle": '<svg viewBox="0 0 22 22"><polygon points="11,0 22,22 0,22" fill="currentColor"/></svg>', "quarter": '<svg viewBox="0 0 22 22"><path d="M0 22V0a22 22 0 0 1 22 22Z" fill="currentColor"/></svg>'}
page("Strategy &middot; Four disciplines", '<h2 class="d2"><span class="g">Four disciplines,</span> one person</h2><div class="cols c4" style="flex:1;margin-top:2.4cqw">' + "".join(
    f'<div class="pillar" style="background:{c};color:{ink}"><i class="shape">{shape[s]}</i><h3 class="d2">{n}</h3><p style="color:{ink}">{d}</p><span class="eye" style="color:{ink};opacity:.8">Shape: {s}</span><span class="pf" style="border-color:{ink}">{p}</span></div>'
    for n, c, ink, s, d, p in pillars) + '</div><p class="small" style="margin-top:1.4cqw">Each discipline owns one colour and one shape. Wherever the four appear together they keep this order: brand, web, ads, data.</p>')

aud = [("Heads of marketing", "Can he own a channel and report on it?", "Lead with a result and the method behind it. Show the SQL, the dashboard, the test.", "Megaphone"),
       ("Founders and small teams", "Can one person really cover this?", "Show a project taken from strategy to a live site. McMurry &amp; Hughes is the example.", "Rocket"),
       ("Recruiters", "Is he a fit, and can he work here?", "Say it early: Budapest, remote or hybrid, residence permit to 2030, no sponsorship needed.", "Location pin")]
page("Strategy &middot; Audience", '<h2 class="d2"><span class="g">Three readers,</span> three questions</h2><div class="cols c3" style="flex:1;margin-top:2.4cqw">' + "".join(
    f'<div class="panel aud">{inline(i, 11)}<h3 class="d3">{a}</h3><p class="q">&ldquo;{q}&rdquo;</p><span class="eye">What I show them</span><p class="lead">{s}</p></div>' for a, q, s, i in aud) + "</div>")


# ================================================================ 02 voice
opener(2, "Voice", "Plain words,<br>real numbers.", "Four habits that make a sentence sound like me, how they flex from place to place, and copy that is ready to paste.", K.TINT[YELLOW],
       els=e("Speech bubble", 16, 68, 10, 6) + e("Quote", 11, 84, 30, -6) + e("Megaphone", 13, 60, 38, -8) + e("Spark trio", 7, 88, 10))

voice = [("Plain", "I write the way I would say it across a table. Short words, short sentences.", "Reactivated 245 dormant borrowers.", "Leveraged data-driven synergies to unlock growth."),
         ("Specific", "A number, its unit and where it came from. No number is better than a vague one.", "Cost per lead fell 34% at 33 Bondi.", "Massively improved performance."),
         ("First person", "I say &ldquo;I&rdquo; and name what I did. If a team did it, I say which part was mine.", "I wrote the strategy and built the site.", "Was involved in a rebrand."),
         ("Honest", "Pitch concepts are labelled as pitch concepts. Nothing is dressed up as client work.", "Pitch concept. Not commissioned.", "Trusted by leading brands.")]
page("Voice &middot; Principles", '<h2 class="d2"><span class="g">How I</span> sound</h2><div class="cols c4" style="flex:1;margin-top:2.4cqw">' + "".join(
    f'<div class="voice"><span class="chip big" style="background:{c};color:{ink}">{n}</span><p class="lead">{d}</p><div class="do"><span class="eye">Say</span><b>{a}</b></div><div class="dont"><span class="eye">Not</span><s>{b}</s></div></div>'
    for (n, d, a, b), (c, ink) in zip(voice, [(RED, "#fff"), (BLUE, "#fff"), (GREEN, INK), (VIOLET, "#fff")])) + '</div>'
     '<p class="small" style="margin-top:1.4cqw"><b>Words I use:</b> plan, make, measure, build, test, ship, live, cost, leads. <b>Words I leave out:</b> guru, ninja, rockstar, passionate, synergy, leverage, game-changing, results-driven.</p>')


places = [("Website", "Confident and short. A headline makes one claim and the proof sits directly under it.", "Headline of 12 words or fewer", "One button", "Hiring a marketer? Let&rsquo;s talk about the role."),
          ("R&eacute;sum&eacute;", "The plainest of all. Verb first, then the number, then how it was done.", "One line a bullet, two at most", "The number", "Reactivated 245 dormant borrowers, worth about $340K in new lending."),
          ("LinkedIn", "A little warmer. One idea per post, and a first line that works without the image.", "Short lines, one idea each", "A question or a link", "Cost per lead fell 34%. Here is what I changed."),
          ("Email", "Three short paragraphs: why I am writing, the one proof that fits them, and what I am asking for.", "Under 120 words", "One clear ask", "I built the live site for McMurry &amp; Hughes. Happy to walk you through it.")]
page("Voice &middot; By place", '<h2 class="d2"><span class="g">Same voice,</span> four places</h2><div class="cols c4" style="flex:1;margin-top:2.4cqw">' + "".join(
    f'<div class="panel voice place"><h3 class="d3">{n}</h3><p class="lead">{d}</p><div class="rules"><div><b>Length</b><p>{l}</p></div><div><b>Ends with</b><p>{x}</p></div></div><div class="do"><span class="eye">Sounds like</span><b>{a}</b></div></div>' for n, d, l, x, a in places) + '</div>'
     '<p class="small" style="margin-top:1.4cqw">The voice does not change, only the volume. If a line would sound odd said out loud to a hiring manager, it is rewritten wherever it appears.</p>')

MARK["@MSG@"] = len(PAGES) + 1
page("Voice &middot; Messaging", f'''
<h2 class="d2"><span class="g">Words</span> ready to paste</h2>
<div class="cols c2" style="flex:1;margin-top:2.4cqw;gap:1.2cqw">
  <div class="panel msg"><span class="eye">Short bio &middot; about 50 words</span><p class="lead">I&rsquo;m Jericho, a full-stack marketer in Budapest. I have run CRM at a fintech used by millions of small businesses, paid media for Australian clients, and a full brand and website for a recruiting firm. I can design it, build it, and write the SQL that shows whether it worked.</p></div>
  <div class="stack" style="gap:1.2cqw">
    <div class="panel msg"><span class="eye">LinkedIn headline</span><p class="lead">Full-stack Marketer | Brand, Web, Paid Media, CRM and Analytics</p></div>
    <div class="panel msg"><span class="eye">One sentence intro</span><p class="lead">I plan, make and measure marketing myself: brand, web, ads and data.</p></div>
    <div class="panel msg" style="background:{INK}"><span class="eye" style="color:#909090">Sign-off</span><p class="lead" style="color:#fff"><span style="color:#909090">Hiring a marketer?</span> Let&rsquo;s talk about the role.</p></div>
  </div>
</div>''')


# ================================================================ 03 logo
SH = [("Brand", RED, "circle"), ("Web", BLUE, "square"), ("Ads", GREEN, "triangle"), ("Data", VIOLET, "quarter")]
opener(3, "Logo", "Four shapes<br>after a name.", "Where the signature came from, why each shape is the shape it is, how it is built, how it moves and the rules for using it.", K.TINT[BLUE],
       els=f'<div class="open-sig">{block(cls="bmf")}</div>')

page("Logo &middot; The idea", f"""
<div class="cols" style="grid-template-columns:1.2fr 1fr;gap:3.4cqw;flex:1">
  <div class="stack"><span class="eye">The idea</span><h2 class="d1" style="font-size:4.2cqw;white-space:nowrap;text-wrap:nowrap">My name is the logo.<br><span class="g">The shapes are the job.</span></h2>
    <p class="lead" style="margin-top:auto">&ldquo;Full-stack marketer&rdquo; is a claim anyone can type. I wanted a mark that shows it: four disciplines, one person, understood in a second and before anyone reads my title.</p></div>
  <div class="panel sigx">""" + "".join(f'<div><i style="color:{c}">{shape[s]}</i><b>{n}</b><span class="eye">{s}</span></div>' for n, c, s in SH) + """</div>
</div>
<div class="cols c3 rules" style="margin-top:1.8cqw">
  <div><b>Why four shapes</b><p>I work across four disciplines, so the mark has four parts. Each one is the simplest shape that can stand for its job, and they always appear in the same order.</p></div>
  <div><b>Why no monogram</b><p>A &ldquo;JT&rdquo; would need explaining and would look like every other pair of initials. My full name is distinctive enough, so it is set plainly and the shapes carry the idea.</p></div>
  <div><b>Why so simple</b><p>Circle, square, triangle, quarter: the first shapes anyone learns to draw. They survive at 16 pixels, in one colour, on a slide, or drawn by hand on a whiteboard.</p></div>
</div>""")

why = [("Circle", "Brand", RED, "circle", "Recognised from any side", "A circle looks the same whichever way you turn it. That is the job of a brand: to be recognised wherever you meet it. It comes first because everything else borrows from it.", "Red is the loudest colour in the set, and brand is the part people remember."),
       ("Square", "Web", BLUE, "square", "Built from boxes", "Screens, browser windows, pixels and layout grids are all boxes. The square is the thing the web is made of, so it stands for the sites I design and build.", "Blue is the colour of a link."),
       ("Triangle", "Ads", GREEN, "triangle", "It points", "A triangle has a direction. Ads exist to send people one way, and up is where the numbers are meant to go.", "Green means go, and it means growth."),
       ("Quarter", "Data", VIOLET, "quarter", "A slice of the whole", "A quarter circle is a slice of a pie chart. Data work is cutting the whole into segments and finding the one that matters.", "Violet is the coolest of the four: the measured end of the row, opposite the loud start.")]
page("Logo &middot; Why each shape", '<h2 class="d2"><span class="g">Why a circle,</span> a square, a triangle and a quarter</h2><div class="cols c4" style="flex:1;margin-top:2.4cqw">' + "".join(
    f'<div class="panel whyc"><i style="color:{c}">{shape[s]}</i><span class="eye">{n} &middot; {d}</span><h3 class="d3">{h}</h3><p>{t}</p><div class="whyk"><i style="background:{c}"></i><p>{k}</p></div></div>' for n, d, c, s, h, t, k in why)
     + '</div><p class="small" style="margin-top:1.4cqw">The four colours were already the headline colours on my portfolio. Each was matched to the discipline it fits best, so shape and colour say the same thing twice.</p>')

flow = [("1", "Brand", RED, "circle", "Decide what to say", "Positioning, voice and identity come first. Every later piece borrows from them."),
        ("2", "Web", BLUE, "square", "Build where it lives", "A site or landing page gives the message a home that I control."),
        ("3", "Ads", GREEN, "triangle", "Bring people to it", "Paid search and social send the right people there."),
        ("4", "Data", VIOLET, "quarter", "Measure what happened", "SQL, GA4 and reporting show what worked, and that feeds the next round.")]
page("Logo &middot; The order", '<h2 class="d2"><span class="g">The order</span> is the workflow</h2><div class="flow">' + "".join(
    f'<div><i style="color:{c}">{shape[s]}</i><span class="eye">{n} &middot; {d}</span><h3>{h}</h3><p>{t}</p></div>' for n, d, c, s, h, t in flow) + f"""</div>
<p class="small" style="margin:1.2cqw 0 1.6cqw">Read left to right, the signature is a sentence: plan it, build it, promote it, measure it. That is why the shapes are never reordered.</p>
<div class="cols c3" style="flex:1">
  <div class="panel rule"><div><span style="width:6cqw">{block(cls="bmf", bg="#fff")}</span><span style="width:3cqw">{block(cls="bmf", bg="#fff")}</span><span style="width:1.4cqw">{block(cls="bmf", bg="#fff")}</span></div><h3 class="d4">It works small</h3><p>The block still reads at 16 pixels, the size of the icon in a browser tab.</p></div>
  <div class="panel rule"><div class="grounds"><span style="background:#fff">{sig(INK)}</span><span style="background:{INK}">{sig("#fff")}</span><span style="background:{YELLOW}">{sig(INK)}</span><span style="background:{BLUE}">{sig("#fff")}</span></div><h3 class="d4">It works in one colour</h3><p>In black and white or on a coloured ground, the shapes alone carry it. Colour is a bonus.</p></div>
  <div class="panel rule"><div>{inline("Totem", 6)}{inline("Overlap", 6)}{inline("Stairs", 6)}{inline("Double arch", 6)}</div><h3 class="d4">It grows into a system</h3><p>The 232 elements in section 04 start from the same four forms, so they look like they belong to the logo.</p></div>
</div>""")


def construction():
    """Lockup and block drawn over their construction squares."""
    u = 30.0
    g = u * 7 / 22
    x0, top = 40.0, 52.0
    base = top + u
    fs = u / 0.72
    xs = [x0 + i * (u + g) for i in range(4)]
    nx = xs[3] + u + u * 2 / 3
    w = nx + K.text_width("Jericho Tinimbang", fs, "sans") + 34
    gd = f'stroke="{RED}" stroke-width=".6" fill="none"'
    lab = f'font-family="Instrument Sans, Helvetica, Arial, sans-serif" font-size="8.5" fill="{RED}"'

    def dim(a, b, y, text, above=False):
        ty = y - 5 if above else y + 11
        return (f'<path d="M{a:.1f} {y - 3}v6M{b:.1f} {y - 3}v6M{a:.1f} {y}H{b:.1f}" {gd}/>'
                f'<text x="{(a + b) / 2:.1f}" y="{ty}" text-anchor="middle" {lab}>{text}</text>')
    o = [f'<svg class="cons" viewBox="0 0 {w:.0f} 134" role="img" aria-label="Construction of the lockup">',
         f'<path d="M14 {top}H{w - 14:.0f}M14 {base}H{w - 14:.0f}" {gd} stroke-dasharray="3 3"/>']
    o += [f'<rect x="{x:.2f}" y="{top}" width="{u}" height="{u}" {gd}/>' for x in xs]
    o.append(f'<circle cx="{xs[0] + u / 2:.2f}" cy="{top + u / 2}" r="{u / 2}" fill="{RED}"/><rect x="{xs[1]:.2f}" y="{top}" width="{u}" height="{u}" fill="{BLUE}"/>'
             f'<polygon points="{xs[2] + u / 2:.2f},{top} {xs[2] + u:.2f},{base} {xs[2]:.2f},{base}" fill="{GREEN}"/><path d="M{xs[3]:.2f} {base}V{top}a{u} {u} 0 0 1 {u} {u}Z" fill="{VIOLET}"/>')
    o.append(f'<text x="{nx:.1f}" y="{base}" font-family="Instrument Sans, Helvetica, Arial, sans-serif" font-weight="600" font-size="{fs:.2f}" letter-spacing="-.02em" fill="{INK}">Jericho Tinimbang</text>')
    o.append(dim(xs[0], xs[0] + u, base + 14, "x") + dim(xs[1] + u, xs[2], top - 12, "7/22 x", True) + dim(xs[3] + u, nx, base + 14, "2/3 x"))
    o.append(f'<text x="{w - 14:.0f}" y="{top - 5}" text-anchor="end" {lab}>capital height</text><text x="{w - 14:.0f}" y="{base + 11}" text-anchor="end" {lab}>baseline</text></svg>')
    lock = "".join(o)
    u = 40.0
    g = u * 7 / 22
    a = (160 - 2 * u - g) / 2
    b = a + u + g
    pad = u * 9 / 22
    o = ['<svg class="cons" viewBox="0 0 160 160" role="img" aria-label="Construction of the block">',
         f'<rect x="{a - pad:.1f}" y="{a - pad:.1f}" width="{2 * u + g + 2 * pad:.1f}" height="{2 * u + g + 2 * pad:.1f}" rx="{u * 14 / 22:.1f}" {gd} stroke-dasharray="3 3"/>']
    o += [f'<rect x="{x:.2f}" y="{y:.2f}" width="{u}" height="{u}" {gd}/>' for x, y in [(a, a), (b, a), (a, b), (b, b)]]
    o.append(f'<circle cx="{a + u / 2:.2f}" cy="{a + u / 2:.2f}" r="{u / 2}" fill="{RED}"/><rect x="{b:.2f}" y="{a:.2f}" width="{u}" height="{u}" fill="{BLUE}"/>'
             f'<polygon points="{a + u / 2:.2f},{b:.2f} {a + u:.2f},{b + u:.2f} {a:.2f},{b + u:.2f}" fill="{GREEN}"/><path d="M{b:.2f} {b + u:.2f}V{b:.2f}a{u} {u} 0 0 1 {u} {u}Z" fill="{VIOLET}"/></svg>')
    return lock, "".join(o)


CONS_LOCK, CONS_BLOCK = construction()
page("Logo &middot; Construction", f"""
<h2 class="d2"><span class="g">Built on</span> one square</h2>
<div class="panel consp" style="margin-top:2.4cqw">{CONS_LOCK}<span class="eye cap">Lockup</span></div>
<div class="cols" style="grid-template-columns:1fr 2.9fr;gap:2.4cqw;margin-top:1.2cqw;flex:1">
  <div class="panel consp">{CONS_BLOCK}<span class="eye cap">Block</span></div>
  <div class="cols c2 rules" style="align-content:space-between">
    <div><b>One square each</b><p>Every shape fills the same square, x. The circle touches all four sides, the triangle spans the full base, and the quarter circle uses x as its radius.</p></div>
    <div><b>A third between</b><p>The gap is 7/22 of x, just under a third. Close enough to read as one mark, open enough that the shapes never merge when small.</p></div>
    <div><b>As tall as a capital</b><p>In the lockup, x is the height of the capital J. The shapes sit on the baseline of the name, like four more letters in the word.</p></div>
    <div><b>Two thirds to the name</b><p>The name starts two thirds of x after the last shape. It is always Instrument Sans Semibold with &minus;2% tracking.</p></div>
  </div>
</div>""")

page("Logo &middot; Versions", f'''
<div class="cols c2" style="flex:1;gap:4cqw">
  <div class="stack"><span class="eye">Versions</span><h2 class="d2">Three versions,<br><span class="g">one for each space.</span></h2>
    <p><b>Lockup.</b> Signature and name together. This is the default, used wherever there is room for it.</p>
    <p><b>Row.</b> The four shapes alone, where my name is already written close by, as in the header of every page of this book.</p>
    <p><b>Block.</b> The shapes stacked two by two for square spaces: avatars, favicons, stickers. It reads like a page: brand, web, then ads, data.</p>
    <div class="legend">''' + "".join(f'<span><i style="color:{c}">{shape[s]}</i>{n}</span>' for n, c, s in [("Brand", RED, "circle"), ("Web", BLUE, "square"), ("Ads", GREEN, "triangle"), ("Data", VIOLET, "quarter")]) + f'''</div></div>
  <div class="stack" style="gap:1.2cqw">
    <div class="panel show" style="flex:1.4"><span class="biglock">{sig()}<b>Jericho Tinimbang</b></span><span class="eye cap">Lockup: signature and name</span></div>
    <div class="cols c3" style="flex:1">
      <div class="panel show">{block(cls="bm")}<span class="eye cap">Block</span></div>
      <div class="panel show" style="background:{INK}">{block(cls="bm")}<span class="eye cap" style="color:#909090">Block on ink</span></div>
      <div class="panel show" style="background:{BLUE}">{block("#fff", "bm")}<span class="eye cap" style="color:#d6e0ff">One colour</span></div>
    </div>
  </div>
</div>''')

dont = [("Do not reorder the shapes", f'<svg class="sig" viewBox="0 0 109 22"><rect width="22" height="22" fill="{BLUE}"/><circle cx="40" cy="11" r="11" fill="{RED}"/><path d="M58 22V0a22 22 0 0 1 22 22Z" fill="{VIOLET}"/><polygon points="98,0 109,22 87,22" fill="{GREEN}"/></svg>'),
        ("Do not recolour them", f'<svg class="sig" viewBox="0 0 109 22"><circle cx="11" cy="11" r="11" fill="{YELLOW}"/><rect x="29" width="22" height="22" fill="{PINK}"/><polygon points="69,0 80,22 58,22" fill="{ORANGE}"/><path d="M87 22V0a22 22 0 0 1 22 22Z" fill="{SKY}"/></svg>'),
        ("Do not stretch or tilt", f'<span style="display:block;transform:scaleX(1.5) rotate(-6deg)">{sig()}</span>'),
        ("Do not outline or add effects", f'<svg class="sig" viewBox="-2 -2 113 26" fill="none" stroke-width="2"><circle cx="11" cy="11" r="11" stroke="{RED}"/><rect x="29" width="22" height="22" stroke="{BLUE}"/><polygon points="69,0 80,22 58,22" stroke="{GREEN}"/><path d="M87 22V0a22 22 0 0 1 22 22Z" stroke="{VIOLET}"/></svg>')]
page("Logo &middot; Rules", f'''
<h2 class="d2"><span class="g">Using the</span> signature</h2>
<div class="cols c3" style="margin-top:2.4cqw;flex:1">
  <div class="panel rule"><div class="clear"><span class="cs">{sig()}</span></div><h3 class="d4">Clear space</h3><p>Keep one shape of empty space on every side. Nothing else enters it.</p></div>
  <div class="panel rule"><div class="sizes"><span style="width:10cqw">{sig()}</span><span style="width:6cqw">{sig()}</span><span style="width:3.4cqw">{sig()}</span></div><h3 class="d4">Smallest size</h3><p>The row is never narrower than 32 px on screen or 8 mm in print. Below that, use the block.</p></div>
  <div class="panel rule"><div class="grounds"><span style="background:#fff">{sig()}</span><span style="background:{INK}">{sig()}</span><span style="background:{YELLOW}">{sig(INK)}</span><span style="background:{BLUE}">{sig("#fff")}</span></div><h3 class="d4">Grounds</h3><p>Full colour on white, grey or ink. On any brand colour, the signature turns one colour: white or ink.</p></div>
</div>
<div class="cols c4" style="margin-top:1.2cqw">''' + "".join(f'<div class="panel no"><div class="nob">{s}</div><span class="eye">{t}</span></div>' for t, s in dont) + "</div>")


def shp(i, x, y, s=14, rot=0, sx=1, sy=1, op=1):
    """One logo shape, centred on x,y inside a 160 by 100 storyboard frame."""
    body = [f'<circle cx="11" cy="11" r="11" fill="{RED}"/>', f'<rect width="22" height="22" fill="{BLUE}"/>',
            f'<polygon points="11,0 22,22 0,22" fill="{GREEN}"/>', f'<path d="M0 22V0a22 22 0 0 1 22 22Z" fill="{VIOLET}"/>'][i]
    k = s / 22
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({k * sx:.3f} {k * sy:.3f}) translate(-11 -11)" opacity="{op}">{body}</g>'


def row(y, s=14, cx=80):
    step = s * 29 / 22
    return "".join(shp(i, cx - 1.5 * step + i * step, y, s) for i in range(4))


def frame(inner, cap, note):
    return f'<figure class="mf"><svg viewBox="0 -40 160 180">{inner}</svg><figcaption><b>{cap}</b><span>{note}</span></figcaption></figure>'


TXT = 'font-family="Instrument Sans, sans-serif" text-anchor="middle"'
LOCK = row(24, 5, 57) + f'<text x="72.7" y="25.8" font-family="Instrument Sans, sans-serif" font-size="5" font-weight="600" fill="{INK}">Jericho Tinimbang</text>'
frames = [
    frame(shp(0, 10, 70, 26, op=.14) + shp(0, 34, 60, 20) + shp(1, 56, 6, 24, -50, op=.14) + shp(1, 66, 26, 18, -24) + shp(2, 104, 96, 24, 50, op=.14) + shp(2, 96, 76, 18, 22)
          + shp(3, 152, 26, 26, 60, op=.14) + shp(3, 128, 38, 20, 32), "0.0 s &middot; Tumble in", "Four shapes arrive from four sides, turning."),
    frame(shp(0, 52.3, 57.5, 14, sx=1.14, sy=.84) + shp(1, 70.8, 34, 14, 48, .94, 1.08) + shp(2, 89.2, 56, 14) + shp(3, 107.7, 56, 14)
          + f'<ellipse cx="70.8" cy="64.5" rx="5" ry=".9" fill="{INK}" opacity=".12"/>', "1.2 s &middot; Hop", "Each one crouches, jumps with its own spin, and lands."),
    frame(row(44) + f'<text x="80" y="68" {TXT} font-size="7.4" font-weight="600" fill="{INK}" letter-spacing="-.1">Jericho Tinimbang</text>', "1.9 s &middot; Name", "The row settles in its fixed order and the name appears."),
    frame(row(60, 14).replace('opacity="1"', 'opacity=".13"') + f'<path d="M80 52 80 34" stroke="{INK}" stroke-width=".7" stroke-dasharray="1.6 2" opacity=".5"/>' + LOCK, "2.8 s &middot; Fly", "Shapes and name shrink and travel to the top of the page."),
    frame(LOCK
          + f'<text x="80" y="47" {TXT} font-size="10.5" letter-spacing="-.4" fill="#808080">Brand, web, ads &amp; data.</text><text x="80" y="60" {TXT} font-size="10.5" letter-spacing="-.4" fill="{INK}">One marketer.</text>'
          + '<rect x="67" y="69" width="26" height="8.5" rx="2.6" fill="#0075de"/>', "3.7 s &middot; Land", "They become the signature above the headline."),
]
page("Logo &middot; In motion", f"""
<div class="libh"><h2 class="d2"><span class="g">In motion:</span> the shapes arrive first</h2><span class="eye">Home page intro &middot; about 3.7 seconds</span></div>
<div class="panel mfs">{"".join(frames)}</div>
<div class="cols rules" style="grid-template-columns:repeat(5,1fr);margin-top:auto">
  <div><b>Once, at the door</b><p>The intro plays when the home page opens at the top. A link to a section skips it, and it never repeats on other pages.</p></div>
  <div><b>Play, then order</b><p>The squash and the spin exist only while the shapes move. They always come to rest untouched: brand, web, ads, data.</p></div>
  <div><b>Follows the page</b><p>White in light mode, black in dark mode. Only the shapes and the name, no bars and no other graphics.</p></div>
  <div><b>Elements on scroll</b><p>On the site, elements drift a little and turn slightly as the reader scrolls. On phones they sit in a row above the heading.</p></div>
  <div><b>Reduced motion</b><p>If the reader asks for less motion, the intro and the drifting switch off and everything is simply there.</p></div>
</div>""")


# ================================================================ 04 visual system
opener(4, "Visual system", "Colour, type and the parts.", "Eight colours, two typefaces, the design system that runs my site, and 232 elements grown from the four shapes.", K.TINT[GREEN],
       els=e("Layers", 15, 72, 10) + e("Pen nib", 12, 60, 36, -10) + e("Swatches", 14, 80, 38) + e("Type", 8, 90, 14, 8))

core = [("Brand Red", RED, "#fff", "255 0 51", "Brand. Headline words that carry the point."), ("Web Blue", BLUE, "#fff", "4 73 255", "Web. Links in artwork, digital work."),
        ("Ads Green", GREEN, INK, "31 191 95", "Ads. Growth, results, good news."), ("Data Violet", VIOLET, "#fff", "138 86 255", "Data. Numbers, charts, analysis.")]
page("Visual system &middot; Colour", '<h2 class="d2"><span class="g">Four colours</span> that mean something</h2><div class="cols c4" style="flex:1;margin-top:2.4cqw">' + "".join(
    f'<div class="swatch" style="background:{c};color:{ink}"><h3 class="d3">{n}</h3><div class="sw-b"><span>{c.upper()}</span><span>RGB {rgb}</span><p style="color:{ink}">{use}</p></div></div>' for n, c, ink, rgb, use in core)
     + '</div><p class="small" style="margin-top:1.4cqw">The four core colours are taken from the headline on my portfolio. Each one belongs to a discipline, so colour is never only decoration: red on a post tells you it is about brand before you read a word.</p>')

support = [("Yellow", YELLOW), ("Orange", ORANGE), ("Pink", PINK), ("Sky", SKY)]
neutral = [("Ink", "#1A1A1A", "#fff"), ("Copy", "#4D4D4D", "#fff"), ("Grey", "#808080", "#fff"), ("Panel", "#F5F5F5", INK), ("Paper", "#FFFFFF", INK)]
contrast = [("Blue", BLUE, "#fff", "6.2"), ("Violet", VIOLET, "#fff", "4.3"), ("Red", RED, "#fff", "4.0"), ("Green", GREEN, INK, "7.2"), ("Yellow", YELLOW, INK, "10.8"),
            ("Orange", ORANGE, INK, "6.7"), ("Pink", PINK, INK, "7.2"), ("Sky", SKY, INK, "8.6")]
page("Visual system &middot; Colour system", f'''
<div class="cols" style="grid-template-columns:1.25fr 1fr;gap:3cqw;flex:1">
  <div class="stack" style="gap:1.4cqw">
    <span class="eye">Support colours &middot; for elements and backgrounds, never for a discipline</span>
    <div class="cols c4" style="flex:1">''' + "".join(f'<div class="chipc" style="background:{c}"><b>{n}</b><span>{c.upper()}</span></div>' for n, c in support) + '''</div>
    <span class="eye">Tints &middot; soft grounds for posts and section pages</span>
    <div class="cols" style="grid-template-columns:repeat(8,1fr);gap:.6cqw">''' + "".join(f'<div class="tint" style="background:{K.TINT[c]}"><span>{K.TINT[c].upper()}</span></div>' for c in K.ALL) + '''</div>
    <span class="eye">Neutrals &middot; most of every layout</span>
    <div class="cols" style="grid-template-columns:repeat(5,1fr);flex:.8">''' + "".join(f'<div class="chipc ne" style="background:{c};color:{ink}"><b>{n}</b><span>{c}</span></div>' for n, c, ink in neutral) + f'''</div>
  </div>
  <div class="stack" style="gap:1.4cqw">
    <span class="eye">How much of each</span>
    <div class="ratio"><span style="flex:70;background:#f5f5f5;color:{INK}">70% paper and panel</span><span style="flex:15;background:{INK};color:#fff">15% ink</span><span style="flex:15;background:linear-gradient(90deg,{RED} 25%,{BLUE} 25% 50%,{GREEN} 50% 75%,{VIOLET} 75%);color:#fff">15%</span></div>
    <p>White space is part of the brand. Colour is strongest when most of the layout is quiet. A full colour background is fine for one post or one section page, not for every surface.</p>
    <span class="eye">Text on colour &middot; contrast ratio</span>
    <div class="cols c4" style="gap:.6cqw">''' + "".join(f'<div class="ct" style="background:{c};color:{ink}"><b>Aa</b><span>{n} {r}</span></div>' for n, c, ink, r in contrast) + f'''</div>
    <p class="small">White text on blue at any size. White on violet and red for large text only (24 px and up). On green, yellow, orange, pink and sky, text is always ink. Buttons and links on the site use <b>#0075DE</b>.</p>
  </div>
</div>''')

page("Visual system &middot; Typography", f'''
<div class="cols c2" style="flex:1;gap:4cqw">
  <div class="stack"><span class="eye">Instrument Sans &middot; everything that is read</span>
    <div class="spec sans">Aa</div>
    <p class="glyphs">ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz<br>0123456789 &amp; % @ # + ?</p>
    <div class="wts"><span style="font-weight:400">Regular 400</span><span style="font-weight:500">Medium 500</span><span style="font-weight:600">Semibold 600</span><span style="font-weight:700">Bold 700</span></div>
    <p>Headlines are Regular, large and tight (&minus;4% tracking, line height 1.12). Body is Regular at 1.36 line height. Labels are small capitals with wide tracking.</p></div>
  <div class="stack"><span class="eye">Instrument Serif Italic &middot; one word, for emphasis</span>
    <div class="spec serif" style="color:{RED}">Aa</div>
    <p class="glyphs serif">ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz</p>
    <div class="panel" style="margin-top:auto"><span class="eye">The two moves</span>
      <h3 class="d2" style="margin:.8cqw 0"><span class="g">Hiring a marketer?</span><br>Let&rsquo;s talk about the role.</h3>
      <p>1. Two-tone headline: the set-up in grey, the point in ink.</p>
      <h3 class="d2" style="margin:1.4cqw 0 .8cqw">Most campaigns fail in the <i class="s" style="color:{RED}">hand-off</i>.</h3>
      <p>2. One serif italic word in a discipline colour. One per headline, never a whole sentence unless it is a quote.</p></div></div>
</div>''')


scale = [("h1, h2", "Display", "One marketer.", "40 to 80 px", "1.12", "&minus;4%", "400", "font-size:5.2cqw;letter-spacing:-.04em"),
         ("h3", "Section", "Four disciplines", "34 to 64 px", "1.12", "&minus;4%", "400", "font-size:3.9cqw;letter-spacing:-.04em"),
         ("h4", "Title", "McMurry &amp; Hughes", "24 to 32 px", "1.12", "&minus;2%", "400", "font-size:2.5cqw;letter-spacing:-.02em"),
         ("lead", "Lead", "Marketing I plan, make and measure myself.", "16 to 20 px", "1.36", "0", "400", "font-size:1.7cqw"),
         ("body", "Body", "I find where the growth is and build what it takes to get it.", "16 px", "1.36", "0", "400", "font-size:1.3cqw;color:#4d4d4d"),
         ("small", "Buttons, navigation", "Visit the live site", "14 px", "1.36", "0", "500", "font-size:1.15cqw;font-weight:500"),
         ("tiny", "Chips, captions", "Pitch concept. Not commissioned.", "12 px", "1.36", "0", "500", "font-size:1cqw;font-weight:500"),
         ("eyebrow", "Label", "Case study", "12 to 16 px", "1.2", "+40%", "400", "font-size:.9cqw;letter-spacing:.4em;text-transform:uppercase;color:#808080")]
page("Visual system &middot; Type scale", '<div class="libh"><h2 class="d2"><span class="g">Design system:</span> type scale</h2><span class="eye">Instrument Sans &middot; sizes on screen</span></div>'
     '<div class="ts"><div class="ts-r ts-h"><span>Token</span><span>Role</span><span>Sample</span><span>Size</span><span>Line</span><span>Tracking</span><span>Weight</span></div>' + "".join(
    f'<div class="ts-r"><code>{t}</code><span>{r}</span><span class="smp" style="{st}">{s}</span><span>{sz}</span><span>{lh}</span><span>{tr}</span><span>{w}</span></div>' for t, r, s, sz, lh, tr, w, st in scale) + f"""</div>
<div class="cols c3 rules" style="margin-top:auto">
  <div><b>Fluid sizes</b><p>Headings grow with the screen between the two sizes shown, with no jumps. Body text stays at 16 px everywhere.</p></div>
  <div><b>The serif accent</b><p>Instrument Serif Italic at the size of the headline it sits in. <i class="s" style="color:{RED};font-size:1.4em;line-height:1">One</i> word, in a discipline colour.</p></div>
  <div><b>Line length</b><p>A lead paragraph runs to about 46 characters a line and body text to about 62. Headlines balance their lines.</p></div>
</div>""")

roles = [("--bg", "Page", "#FFFFFF", "#000000"), ("--fg", "Text and headlines", "#1A1A1A", "#F2F2F2"), ("--copy", "Paragraphs", "#4D4D4D", "#B3B3B3"), ("--muted", "Grey half of a headline, labels", "#808080", "#8A8A8A"),
         ("--panel", "Section panels, fact cards", "#F5F5F5", "#0F0F0F"), ("--card", "Cards", "#FFFFFF", "#161616"), ("--line", "Hairlines", "rgba(0,0,0,.12)", "rgba(255,255,255,.16)"), ("--accent", "Buttons and links", "#0075DE", "#40A3FF")]
radii = [("--r-s", "12", ".94", "Buttons"), ("--r-m", "20", "1.56", "Images"), ("--r-l", "24", "1.88", "Cards"), ("--r-xl", "24 to 36", "2.8", "Panels"), ("pill", "999", "2.2", "Chips")]
space = [("8 px", "--gap", "Between cards in a grid", .62), ("12 px", "", "Inside a component", .94), ("20 to 40 px", "", "Panel padding", 3.1), ("64 to 120 px", "--sec", "Between sections", 9.4)]


def curve(x1, y1, x2, y2):
    f = lambda v: 6 + 48 * v  # noqa: E731
    h = lambda v: 54 - 48 * v  # noqa: E731
    return (f'<svg viewBox="0 -14 60 74"><path d="M6 54H54M6 54V6" stroke="rgba(0,0,0,.2)" stroke-width=".8" fill="none"/>'
            f'<path d="M6 54C{f(x1):.1f} {h(y1):.1f} {f(x2):.1f} {h(y2):.1f} 54 6" stroke="{BLUE}" stroke-width="2.4" fill="none" stroke-linecap="round"/><circle cx="54" cy="6" r="3" fill="{BLUE}"/></svg>')


page("Visual system &middot; Tokens", '<div class="libh"><h2 class="d2"><span class="g">Design system:</span> tokens</h2><span class="eye">Named as in the site&rsquo;s stylesheet &middot; brand/design-system/tokens.css</span></div>'
     '<div class="cols" style="grid-template-columns:1.2fr 1fr 1fr;gap:2.6cqw;flex:1"><div class="stack" style="gap:.9cqw"><span class="eye">Colour roles &middot; light and dark</span><div>' + "".join(
    f'<div class="tk"><i style="background:{a}"></i><i style="background:{b}"></i><code>{t}</code><span><b>{u}</b><br>{a} &middot; {b}</span></div>' for t, u, a, b in roles)
     + '</div><p class="small">The site follows the reader&rsquo;s light or dark setting. Every role has both values. The eight brand colours stay the same in both.</p></div>'
     '<div class="stack" style="gap:.9cqw"><span class="eye">Corner radius</span><div class="rad">' + "".join(
    f'<div><i style="border-radius:{r}cqw"></i><code>{t}</code><span>{px} px<br>{u}</span></div>' for t, px, r, u in radii)
     + '</div><span class="eye" style="margin-top:1.2cqw">Space</span><div>' + "".join(
    f'<div class="sp"><i style="width:{w}cqw"></i><span><b>{px}</b> {u}{" &middot; <code>" + t + "</code>" if t else ""}</span></div>' for px, t, u, w in space)
     + '</div><p class="small">Content is at most 1200 px wide (<code>--maxw</code>) with a 16 to 24 px gutter. The layout changes at 900 px and at 560 px.</p></div>'
     f"""<div class="stack" style="gap:.9cqw"><span class="eye">Shadow</span><div class="shd"><div class="s1"><code>--sh-img</code>Images</div><div class="s2"><code>--sh-card</code>Cards</div><div class="s3"><code>--sh-pop</code>Overlays</div></div>
     <span class="eye" style="margin-top:1.2cqw">Motion</span><div class="mo"><div>{curve(.44, 0, .56, 1)}<code>--ease</code><span>Fades, colour</span></div><div>{curve(0, 0, .2, 1)}<code>--ease-out</code><span>Things arriving</span></div><div>{curve(.3, 1.3, .5, 1)}<code>--spring</code><span>Cards, buttons</span></div></div>
     <p class="small">Movement lasts 0.3 to 0.6 seconds and answers a scroll or a hover. The one exception is the logo intro on the home page. Nothing loops, and all of it switches off for reduced motion.</p></div></div>
<div class="code"><span class="eye">In code</span><pre>.card  {{ background: var(--card);   border-radius: var(--r-l); box-shadow: var(--sh-card); }}
.btn   {{ background: var(--accent); border-radius: var(--r-s); transition: transform .5s var(--spring); }}
.panel {{ background: var(--panel);  border-radius: var(--r-xl); }}</pre></div>""")

ARW = '<svg viewBox="0 0 12 12" style="width:.85cqw;height:.85cqw"><path d="M2 6h8M6.5 2.5 10 6l-3.5 3.5" stroke="currentColor" stroke-width="1.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
page("Visual system &middot; Components", f"""
<div class="libh"><h2 class="d2"><span class="g">Design system:</span> components</h2><span class="eye">Drawn close to their size on a laptop screen</span></div>
<div class="panel navs"><span class="eye">Navigation</span><span class="nv"><img src="{IMG["avatar"]}" alt=""><b>Jericho Tinimbang</b><span>Work</span><span>About</span><span>R&eacute;sum&eacute;</span><span class="b acc">Contact</span></span>
  <p class="small">A floating glass pill, 12 px from the top, 17 px corners. It stays out of the way over the hero and appears once the reader scrolls.</p></div>
<div class="comps">
  <div class="panel comp"><span class="eye">Buttons</span><div class="spm"><span class="b acc">Visit the live site</span><span class="b blue">View the work</span><span class="b dark">Download r&eacute;sum&eacute;</span><span class="b ghost">View the code</span><span class="b out">Email me</span></div>
    <p class="small">36 px tall, 12 px corners, 14 px Medium. One accent button per view. Hover darkens it 16%, press 24%.</p></div>
  <div class="panel comp"><span class="eye">Chips</span><div class="spm"><span class="ch">SQL</span><span class="ch">Tone of voice</span><span class="ch">2026</span><span class="ch paid">Paid work</span><span class="ch blue">Pitch concept</span><span class="ch line">Budapest or remote</span></div>
    <p class="small">Fully rounded, 12 px Medium. Grey for skills, ink for paid work, blue tint for pitch concepts, outline for facts.</p></div>
  <div class="panel comp"><span class="eye">Fact cards</span><div class="spm"><div class="fc"><b>92</b><span>brand book pages</span></div><div class="fc"><b>Live</b><span>website</span></div><div class="fc"><b>+38%</b><span>qualified leads</span></div></div>
    <p class="small">Grey, 24 px corners. Figure in Regular at 30 to 48 px, 13 px grey label. Only figures with a source.</p></div>
  <div class="panel comp"><span class="eye">Cards</span><div class="spm" style="background:none;padding:.2cqw 0"><div class="cd"><em>Paid work</em><b>McMurry &amp; Hughes</b><span>Marketing &middot; Remote</span><div><span class="ch">Brand strategy</span><span class="ch">Website</span></div></div></div>
    <p class="small">White, 28 px corners, card shadow and a hairline. Title 20 px Medium, subtitle 16 px grey.</p></div>
  <div class="panel comp"><span class="eye">Panels</span><div class="spm"><div class="pn"><div><b>Panel</b><span>#F5F5F5</span></div><div class="pc"><b>Card</b><span>#FFFFFF</span></div></div></div>
    <p class="small">Grey, 24 to 36 px corners, 20 to 40 px padding. Cards sit on panels, panels sit on the page, nothing nests deeper.</p></div>
  <div class="panel comp"><span class="eye">Heading and link</span><div class="spm" style="justify-content:flex-start"><div class="hl"><span class="eye">Case study</span><h3 class="d3" style="font-size:1.9cqw"><span class="g">McMurry &amp; Hughes.</span><br>Show the market first.</h3><span class="lk">Read the case study {ARW}</span></div></div>
    <p class="small">Label, then a two-tone heading. Links are accent blue, 13 px Medium. Keyboard focus is a 2 px accent outline.</p></div>
</div>""")

page("Visual system &middot; Layout", f'''
<h2 class="d2"><span class="g">Layout:</span> soft panels on white</h2>
<div class="cols" style="grid-template-columns:1.3fr 1fr;gap:3cqw;flex:1;margin-top:2.4cqw">
  <div class="panel mock"><div class="mk-nav">{sig()}<b>Jericho Tinimbang</b><span>Work</span><span>About</span><span>Contact</span></div>
    <div class="cols" style="grid-template-columns:1.5fr 1fr;flex:1"><div class="card mk-card"><span class="eye">Case study</span><h3 class="d3"><span class="g">McMurry &amp; Hughes.</span><br>Show the market first.</h3><span class="btn">Visit the live site</span></div>
    <div class="stack" style="gap:.8cqw"><div class="card" style="flex:1;background:{BLUE}"></div><div class="card mk-fact" style="flex:1"><b>92</b><span>brand book pages</span></div></div></div></div>
  <div class="stack rules">
    <div><b>Ground</b><p>White page. Grey panels (#F5F5F5) group things. White cards sit on the panels.</p></div>
    <div><b>Corners</b><p>Always rounded: 12 px for buttons and chips, 20 to 24 px for cards, up to 36 px for panels.</p></div>
    <div><b>Shadows</b><p>Soft and short, only on images and floating cards. Never on text or on elements.</p></div>
    <div><b>Buttons and ink</b><p>Blue (#0075DE) with white text, 12 px corners, one main button per view. On the site, solid ink is kept for things you click. Panels and the footer stay light.</p></div>
    <div><b>Grid and space</b><p>8 px base. Content up to 1200 px wide. Generous margins: when in doubt, add space, not lines.</p></div>
    <div><b>Motion</b><p>Things move because the reader scrolled. Only the logo intro plays on its own, once. Respect reduced-motion settings.</p></div>
  </div>
</div>''')

rules = [("One canvas", "Every element is drawn on the same 240 unit square with a 24 unit margin, so any two sit together at the same size.", "Artboard"),
         ("Flat colour", "Solid fills only. No gradients, no shadows, no outlines. Lines appear only where the element is a line.", "Two and two"),
         ("Brand palette", "Eight colours, ink and white. Two or three colours per element, never all eight unless colour is the subject.", "Colour wheel"),
         ("Round corners", "Corners are softened the same way everywhere, which is what makes 232 pieces look like one family.", "Soft plus")]
cats = {}
for it in ITEMS:
    cats.setdefault(it["cat"], []).append(it)
page("Visual system &middot; Elements", '<h2 class="d2"><span class="g">One family,</span> four rules</h2><div class="cols c4" style="margin-top:2.4cqw;flex:1">' + "".join(
    f'<div class="panel aud">{inline(i, 12)}<h3 class="d3" style="margin-top:auto">{a}</h3><p class="lead">{b}</p></div>' for a, b, i in rules) + '</div><div class="catrow">' + "".join(
    f'<span><b>{len(v)}</b>{c}</span>' for c, v in cats.items()) + '</div><p class="small">Files: <b>brand/elements/svg</b> holds every element as its own SVG, numbered as in this book. <b>brand/elements/png</b> has the same set as transparent PNGs for Canva, LinkedIn and slides.</p>')

PER = 50
for i in range(0, len(ITEMS), PER):
    chunk = ITEMS[i:i + PER]
    names = sorted({it["cat"] for it in chunk}, key=lambda c: list(cats).index(c))
    page("Visual system &middot; Element library", f'<div class="libh"><h2 class="d3"><span class="g">Library</span> {chunk[0]["id"]:03d} to {chunk[-1]["id"]:03d}</h2><span class="eye">{" &middot; ".join(names)}</span></div><div class="lib">' + "".join(
        f'<figure>{it["svg"]}<figcaption><b>{it["id"]:03d}</b> {it["name"]}</figcaption></figure>' for it in chunk) + "</div>")

page("Visual system &middot; Using elements", f'''
<h2 class="d2"><span class="g">Using</span> the elements</h2>
<div class="cols c3" style="flex:1;margin-top:2.4cqw">
  <div class="stack" style="gap:1cqw"><div class="panel use ok">{e("Megaphone", 11, 12, 6, -8)}{e("Spark trio", 6, 4, 4)}{e("Wave", 6, 3, 15)}</div><span class="chip" style="background:{GREEN};color:{INK}">Do</span><p><b>One hero, two helpers.</b> Pick one large element that matches the subject, then one or two small ones for rhythm.</p></div>
  <div class="stack" style="gap:1cqw"><div class="panel use ok" style="background:{BLUE}">{e("Growth arrow", 10, 14, 8)}{e("Burst 12", 6, 4, 4, 10)}</div><span class="chip" style="background:{GREEN};color:{INK}">Do</span><p><b>Contrast with the ground.</b> On a colour background, use elements that do not contain that colour.</p></div>
  <div class="stack" style="gap:1cqw"><div class="panel use bad">{e("Megaphone", 6, 2, 2)}{e("Rocket", 6, 9, 3)}{e("Smile", 6, 16, 2)}{e("Coin", 6, 22, 5)}{e("Trophy", 6, 3, 11)}{e("Daisy", 6, 10, 12)}{e("Gift", 6, 17, 11)}{e("Crown", 6, 23, 13)}</div><span class="chip" style="background:{RED};color:#fff">Do not</span><p><b>No confetti.</b> More than four elements in one layout stops being a brand and becomes a sticker sheet.</p></div>
</div>
<div class="cols c4 rules" style="margin-top:1.6cqw">
  <div><b>Match the subject</b><p>Data post, Data element. The element should tell you the topic.</p></div>
  <div><b>Rotate a little</b><p>Up to 12 degrees either way. Never flip an element with text.</p></div>
  <div><b>Keep them whole</b><p>Do not recolour, outline, stretch or crop inside an element. Bleeding off the edge is fine.</p></div>
  <div><b>Leave text alone</b><p>Elements never sit behind body text and never touch a headline.</p></div>
</div>''')


# ================================================================ 05 imagery
opener(5, "Imagery", "Real pictures<br>of real work.", "One portrait, one colour grade, and screenshots of the live thing instead of mockups.", K.TINT[PINK],
       els=e("Camera", 16, 70, 10, -6) + e("Eye", 12, 60, 38) + e("Sun", 10, 86, 34) + e("Spark trio", 7, 88, 10))

page("Imagery &middot; Photography", f'''
<div class="cols" style="grid-template-columns:.8fr 1.2fr;gap:4cqw;flex:1">
  <div class="photo"><img src="{IMG["portrait"]}" alt="Portrait of Jericho Tinimbang"></div>
  <div class="stack"><span class="eye">Photography</span><h2 class="d2">One portrait,<br><span class="g">used everywhere.</span></h2>
    <p>I use the same portrait on my site, LinkedIn and r&eacute;sum&eacute; so people recognise me across all three. My eye for colour comes from photography and colour grading, so pictures get the same care as type.</p>
    <div class="cols c2 rules" style="margin-top:1cqw">
      <div><b>Portrait</b><p>Eye level, natural light, plain background. Face near the centre so a round crop works.</p></div>
      <div><b>Colour grade</b><p>Warm skin tones, soft contrast, nothing over-saturated. No filters or heavy retouching.</p></div>
      <div><b>Work shots</b><p>Real screenshots in a browser or phone frame. Brand book pages shown flat, never on stock mockups.</p></div>
      <div><b>Never</b><p>Stock photos, AI-generated people, or other people&rsquo;s faces without asking them first.</p></div>
    </div>
    <div class="crops"><img src="{IMG["avatar"]}" alt="" style="border-radius:50%"><img src="{IMG["avatar"]}" alt="" style="border-radius:22%"><span class="eye">Round for profiles &middot; soft square for cards</span></div>
  </div>
</div>''')


page("Imagery &middot; Showing work", f"""
<h2 class="d2"><span class="g">Showing work:</span> real screens, flat pages</h2>
<div class="cols c2" style="margin-top:2.4cqw">
  <figure class="panel shot"><img src="{IMG["home"]}" alt="Portfolio home page"><figcaption class="eye">Portfolio home &middot; captured at 1440 px wide</figcaption></figure>
  <figure class="panel shot"><img src="{IMG["case"]}" alt="Case study page"><figcaption class="eye">Case study &middot; McMurry &amp; Hughes, paid work</figcaption></figure>
</div>
<div class="cols rules" style="grid-template-columns:repeat(5,1fr);margin-top:auto">
  <div><b>Real screens</b><p>Screenshots of the live page. No phones floating at an angle, no stock mockups.</p></div>
  <div><b>One frame</b><p>20 to 24 px corners and the image shadow. Nothing else is drawn on.</p></div>
  <div><b>Brand books</b><p>Pages shown flat and in order, so a reader can actually read them.</p></div>
  <div><b>Captions</b><p>Say what it is, which part was mine, and whether it was paid work or a pitch concept.</p></div>
  <div><b>Crop</b><p>Start from the top left of the page. Never cut a headline in half.</p></div>
</div>""")


# ================================================================ 06 applications
LI = linkedin.write()
LIS = {slug: (name, note, svg) for slug, name, note, svg in LI}
opener(6, "Applications", "The brand, out in the world.", "The website, the r&eacute;sum&eacute; and email, then LinkedIn: a profile that matches the site and nine post templates.", K.TINT[VIOLET],
       els=f'<div class="li-open">{LIS["02-number"][2]}{LIS["01-statement"][2]}{LIS["09-announcement"][2]}</div>')

page("Applications &middot; Site, r&eacute;sum&eacute;, email", f'''
<h2 class="d2"><span class="g">The brand</span> in use</h2>
<div class="apps">
  <figure class="a1"><img src="{IMG["home"]}" alt="Portfolio home page"><figcaption class="eye">Portfolio &middot; jerichotinimbang.com</figcaption></figure>
  <figure class="a2"><img src="{IMG["case"]}" alt="Case study page"><figcaption class="eye">Case study page</figcaption></figure>
  <figure class="a3"><img src="{IMG["resume"]}" alt="R&eacute;sum&eacute;"><figcaption class="eye">R&eacute;sum&eacute; &middot; one page, plain on purpose</figcaption></figure>
  <figure class="a4"><div class="mail"><img src="{IMG["avatar"]}" alt=""><div><b>Jericho Tinimbang</b><span>Full-stack Marketer</span><span class="g">jerichotinimbang.com &middot; Budapest</span>{sig()}</div></div><figcaption class="eye">Email signature</figcaption></figure>
  <figure class="a5"><div class="avs">{block(cls="bm", bg="#f5f5f5")}{block(cls="bm", bg=INK)}{block("#fff", "bm", BLUE)}<img src="{IMG["avatar"]}" alt=""></div><figcaption class="eye">Avatars and favicon</figcaption></figure>
</div>''')

page("Applications &middot; LinkedIn profile", f'''
<div class="cols" style="grid-template-columns:1.35fr 1fr;gap:3cqw;flex:1">
  <div class="stack" style="gap:1.2cqw"><span class="eye">Profile, as it should look</span>
    <div class="lip"><div class="lib-b">{LIS["banner"][2]}</div><img class="lip-a" src="{IMG["avatar"]}" alt="">
      <div class="lip-t"><b>Jericho Tinimbang</b><span>Full-stack Marketer | Brand, Web, Paid Media, CRM and Analytics</span><em>Budapest, Hungary &middot; jerichotinimbang.com</em>
      <div class="lip-btn"><span style="background:#0a66c2;color:#fff">Open to work</span><span>Message</span></div></div></div>
    <p class="small">Banner: 1584 &times; 396 px. The left third stays empty because the profile photo covers it on desktop and on phones. File: <b>brand/linkedin/png/banner.png</b></p>
    <div class="panel about"><span class="eye">About section, ready to paste</span>
      <p>I&rsquo;m Jericho, a full-stack marketer in Budapest. I plan, make and measure marketing myself: brand, web, ads and data.</p>
      <p>Recent work: reactivated 245 dormant borrowers at Maya Business, worth about $340K in new lending. Grew qualified leads 38% at 33 Bondi while the cost of each fell 34%. Wrote the brand strategy and built the live website for McMurry &amp; Hughes.</p>
      <p>Open to marketing roles, remote or in Budapest. The work is at jerichotinimbang.com.</p></div></div>
  <div class="stack rules">
    <div><b>Photo</b><p>The same portrait as the site, round crop, face centred.</p></div>
    <div><b>Headline</b><p>Title first, then the five things I do. No slogans, no emoji.</p></div>
    <div><b>About</b><p>Open with the short bio from page @MSG@. Then three results with their source. End with how to reach me.</p></div>
    <div><b>Featured</b><p>Pin three things: the portfolio, the McMurry &amp; Hughes case study and the r&eacute;sum&eacute;.</p></div>
    <div><b>Experience</b><p>Same order, dates and wording as the r&eacute;sum&eacute;. If one changes, both change.</p></div>
  </div>
</div>''')


def tcard(slug):
    name, note, svg = LIS[slug]
    return f'<figure class="tpl">{svg}<figcaption><b>{slug[:2]} {name}</b><span>{note}</span></figcaption></figure>'


WHEN = ('<div class="when"><span class="eye">Which one, when</span><span><b>A result</b> 02</span><span><b>An opinion</b> 01 or 08</span><span><b>A how-to</b> 03</span>'
        '<span><b>A project</b> 04, 05, 06 as a carousel</span><span><b>A rewrite</b> 07</span><span><b>News</b> 09</span></div>')
for a, b, group in [("01", "03", ["01-statement", "02-number", "03-list"]), ("04", "06", ["04-carousel-cover", "05-carousel-inner", "06-end-card"]), ("07", "09", ["07-before-after", "08-belief", "09-announcement"])]:
    page("Applications &middot; LinkedIn templates", f'<div class="libh"><h2 class="d3"><span class="g">Post templates</span> {a} to {b}</h2><span class="eye">1080 &times; 1350 px &middot; portrait 4:5 &middot; SVG and PNG in brand/linkedin</span></div><div class="tpls">'
         + "".join(tcard(s) for s in group) + "</div>" + WHEN)

page("Applications &middot; Anatomy of a post", f'''
<div class="cols" style="grid-template-columns:.62fr 1fr 1fr;gap:3cqw;flex:1">
  <div class="anat">{LIS["01-statement"][2]}</div>
  <div class="stack rules"><span class="eye">The image</span>
    <div><b>1. Signature and name, top left</b><p>Always there, always the same size. On a colour ground the signature turns one colour.</p></div>
    <div><b>2. Label, top right</b><p>What kind of post this is: case study, teardown, update, or the slide count.</p></div>
    <div><b>3. One headline</b><p>Twelve words at most. One serif italic word in the colour of the discipline.</p></div>
    <div><b>4. Elements</b><p>One hero and up to two helpers, in the bottom third, never touching the headline.</p></div>
    <div><b>5. Footer</b><p>The site address on the left. On the right, one small ask: swipe, save or message.</p></div>
    <p class="small">Margins are 72 px on every side. Text never goes below 26 px, because most people read it on a phone.</p></div>
  <div class="stack rules"><span class="eye">The caption</span>
    <div class="panel cap"><p><b>Line 1: the hook.</b> The result or the opinion, in one plain sentence. It has to work without the image.</p>
    <p><b>Lines 2 to 5: the how.</b> What I did, in order. Short lines, one idea each.</p>
    <p><b>One line of proof.</b> The number and where it came from.</p>
    <p><b>Last line: one ask.</b> A question, or the link to the case study.</p></div>
    <div><b>Colour by topic</b><p>Brand posts lean red, web blue, ads green, data violet. Yellow and the tints are for everything else.</p></div>
    <div><b>Rhythm</b><p>Do not post the same template twice in a row. Rotate grounds: white, colour, ink, tint.</p></div>
    <div><b>Honesty</b><p>Pitch concepts carry the &ldquo;Pitch concept&rdquo; label in the image, not only in the caption.</p></div></div>
</div>''')


# ================================================================ 07 governance
opener(7, "Governance", "Keeping it honest.", "A checklist before anything goes out, where the files live, and how the book stays current.", K.TINT[SKY],
       els=e("Lock", 15, 70, 10, 4) + e("Five stars", 13, 60, 38, -6) + e("Clock", 12, 84, 34) + e("Spark", 6, 90, 10))

checks = ["Does it say what I did, in the first person?", "Is every number real, with its source next to it?", "Is concept work labelled as a pitch concept?", "Is the headline two-tone or does it have one serif italic word, not both?",
          "Is most of the layout white or grey, with colour in the minority?", "Are there four elements or fewer, and do they match the topic?", "Is the signature in its place, in the right order, untouched?", "Would I say this sentence out loud to a hiring manager?"]
page("Governance &middot; Checklist", f'''
<div class="cols" style="grid-template-columns:1.2fr 1fr;gap:4cqw;flex:1">
  <div class="stack"><h2 class="d2"><span class="g">Before anything</span><br>goes out</h2><div class="checks">''' + "".join(f'<div><i></i><span>{c}</span></div>' for c in checks) + f'''</div></div>
  <div class="stack" style="gap:1.2cqw"><div class="panel files"><span class="eye">What comes with this book</span>
    <p><b>brand/Jericho_Tinimbang_Brand_Book.pdf</b><br>This document.</p>
    <p><b>brand/elements/svg</b> and <b>/png</b><br>232 elements, numbered, vector and transparent PNG.</p>
    <p><b>brand/linkedin/svg</b> and <b>/png</b><br>Nine post templates and the profile banner. The SVGs keep live text: install Instrument Sans and Instrument Serif (both free on Google Fonts) and edit them in Figma or any vector tool.</p>
    <p><b>brand/design-system</b><br>tokens.css and tokens.json: colours, type sizes, radii, shadows and motion as variables.</p>
    <p><b>brand/email</b><br>The email signature as a page with a copy button, plus its two images.</p>
    <p><b>brand/src</b><br>The Python that draws everything, so the set can grow.</p></div>
    <div class="panel" style="background:{INK};flex:1;display:flex;flex-direction:column;justify-content:flex-end"><h3 class="d2" style="color:#fff"><span style="color:#909090">Brand, web, ads &amp; data.</span><br>One marketer.</h3></div></div>
</div>''')


roll = ["Website and case studies", "R&eacute;sum&eacute;", "LinkedIn profile and banner", "Email signature", "Avatars and favicon"]
page("Governance &middot; Rollout and credits", f"""
<h2 class="d2"><span class="g">Keeping it</span> current</h2>
<div class="cols c3" style="flex:1;margin-top:2.4cqw">
  <div class="panel gov"><span class="eye">Source of truth</span><h3 class="d2">The site wins.</h3><p class="lead">This book is based on my portfolio at jerichotinimbang.com. If the two ever disagree, the site is right and the book gets updated.</p><p>Token names in this book match the site&rsquo;s stylesheet, so nothing has to be translated between them.</p>{inline("Browser", 9)}</div>
  <div class="panel gov"><span class="eye">Rollout order</span><div class="ro">""" + "".join(f'<div><span>{i:02d}</span>{r}</div>' for i, r in enumerate(roll, 1)) + f"""</div><p style="margin-top:auto">A change starts at the top and works down, so the site is never the one that is out of date.</p></div>
  <div class="panel gov"><span class="eye">Editions and credits</span><div class="stack rules"><div><b>Edition 1, December 2026</b><p>A new edition is issued when the title, a discipline, a colour or a typeface changes.</p></div>
    <div><b>Typefaces</b><p>Instrument Sans and Instrument Serif by Instrument, open source under the SIL Open Font License, served from Google Fonts.</p></div>
    <div><b>Elements and templates</b><p>Generated from the code in brand/src. New ones are added there so the set stays one family.</p></div>
    <div><b>Design tokens</b><p>brand/design-system holds the same values as variables, ready for a stylesheet or a design tool.</p></div></div></div>
</div>""")

page("", f'<div class="back">{block(cls="bm big")}<b>Jericho Tinimbang</b><span>jerichotinimbang.com</span></div>', bg="#f5f5f5", bare=True)

# ================================================================ css
CSS = """
/* layout: a stack of A4 landscape pages; every size inside a page is in cqw, so a page scales as one piece */
:root { --bg: #ececec; --fg: #1a1a1a; --muted: #6b6b6b; --line: rgba(0,0,0,.12); --paper: #ffffff; --ink: #1a1a1a; --grey: #808080; --copy: #4d4d4d; --panel: #f5f5f5;
  --f-sans: "Instrument Sans", "Helvetica Neue", Helvetica, Arial, system-ui, sans-serif; --f-serif: "Instrument Serif", "Iowan Old Style", Georgia, serif; }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --bg: #101010; --fg: #f2f2f2; --muted: #9a9a9a; --line: rgba(255,255,255,.16); color-scheme: dark; } }
:root[data-theme="dark"] { --bg: #101010; --fg: #f2f2f2; --muted: #9a9a9a; --line: rgba(255,255,255,.16); color-scheme: dark; }
body { background: var(--bg); color: var(--fg); font-family: var(--f-sans); margin: 0; }
.wrap { padding-block: 24px 48px; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); display: grid; gap: 20px; justify-items: center; }
.intro { width: min(100%, 1280px); display: flex; flex-wrap: wrap; gap: 8px 24px; align-items: baseline; justify-content: space-between; }
.intro h1 { font-size: clamp(1.4rem, 1rem + 1.6vw, 2.2rem); font-weight: 400; letter-spacing: -.04em; margin: 0; text-wrap: balance; }
.intro p { margin: 0; color: var(--muted); font-size: 14px; }
.pg { position: relative; container-type: inline-size; width: min(100%, 1280px); max-width: 100%; aspect-ratio: 297 / 210; overflow: hidden; border-radius: 10px; box-shadow: 0 1px 2px rgba(0,0,0,.08), 0 12px 32px -12px rgba(0,0,0,.25);
  font-family: var(--f-sans); -webkit-font-smoothing: antialiased; }
.pg * { box-sizing: border-box; }
.in { position: absolute; inset: 0; padding: 6cqw 4.4cqw 5cqw; font-size: 1.2cqw; line-height: 1.5; display: flex; flex-direction: column; }
.top, .bot { position: absolute; left: 4.4cqw; right: 4.4cqw; display: flex; justify-content: space-between; align-items: center; font-size: .82cqw; letter-spacing: -.005em; z-index: 2; }
.top { top: 2.3cqw; } .bot { bottom: 2cqw; font-variant-numeric: tabular-nums; }
/* lockup: shapes are as tall as a capital letter, sit on the baseline, and the name starts two thirds of a shape later */
.who, .lockup, .biglock { display: inline-flex; align-items: baseline; gap: .48em; white-space: nowrap; } .who b, .lockup b, .biglock b { font-weight: 600; letter-spacing: -.02em; }
.who .sig, .lockup .sig, .biglock .sig, .mk-nav .sig { height: .72em; width: auto; flex: none; display: block; }
.who { font-size: 1cqw; } .who > span { font-size: .82cqw; margin-left: .2cqw; } .lockup { font-size: 1.5cqw; }
.pg h1, .pg h2, .pg h3, .pg p, .pg figure { margin: 0; }
.pg p { color: var(--copy); } .pg p b { color: var(--ink); font-weight: 600; }
.d0 { font-size: 8.6cqw; line-height: .98; letter-spacing: -.05em; font-weight: 400; }
.d1 { font-size: 6.6cqw; line-height: 1; letter-spacing: -.045em; font-weight: 400; text-wrap: balance; }
.d2 { font-size: 3.5cqw; line-height: 1.04; letter-spacing: -.04em; font-weight: 400; }
.d3 { font-size: 2.3cqw; line-height: 1.08; letter-spacing: -.035em; font-weight: 400; }
.d4 { font-size: 1.5cqw; line-height: 1.2; letter-spacing: -.02em; font-weight: 600; margin-bottom: .5cqw !important; }
.g { color: var(--grey); } .s { font-family: var(--f-serif); font-style: italic; letter-spacing: -.01em; }
.eye { font-size: .74cqw; line-height: 1.3; letter-spacing: .26em; text-transform: uppercase; color: var(--grey); font-weight: 500; }
.pg p.lead, .lead { font-size: 1.7cqw; line-height: 1.36; letter-spacing: -.02em; color: var(--ink); }
.small { font-size: 1cqw; line-height: 1.45; }
.cols { display: grid; gap: 1.2cqw; min-height: 0; } .c2 { grid-template-columns: 1fr 1fr; } .c3 { grid-template-columns: repeat(3, 1fr); } .c4 { grid-template-columns: repeat(4, 1fr); }
.stack { display: flex; flex-direction: column; gap: 1.6cqw; min-width: 0; min-height: 0; }
.panel { background: var(--panel); border-radius: 1.8cqw; padding: 1.8cqw; min-width: 0; } .card { background: #fff; border-radius: 1.2cqw; padding: 1.4cqw; }
.el { position: absolute; display: block; } .el svg, .eli svg { width: 100%; height: auto; display: block; } .eli { display: block; }
.chip { align-self: flex-start; padding: .35cqw 1cqw; border-radius: 2cqw; font-size: 1cqw; font-weight: 600; }
/* cover */
.cover { display: flex; flex-direction: column; justify-content: space-between; height: 100%; position: relative; z-index: 1; }
.cv-top, .cv-bot { display: flex; justify-content: space-between; align-items: center; } .cover .d0 { max-width: 56cqw; margin-top: 10cqw; font-size: 7.6cqw; }
.pg:first-of-type .in { padding-top: 3.4cqw; padding-bottom: 3.4cqw; }
/* contents */
.toc { margin: auto 0; display: grid; } .toc-r { display: grid; grid-template-columns: 6.4cqw 23cqw 1fr auto; align-items: baseline; gap: 1cqw; padding: 1.85cqw 0; border-top: .08cqw solid rgba(0,0,0,.12); }
.toc-r:last-child { border-bottom: .08cqw solid rgba(0,0,0,.12); } .toc-r .n { font-size: .74cqw; letter-spacing: .26em; font-weight: 600; color: var(--copy); font-variant-numeric: tabular-nums; }
.toc-r .t { font-size: 2.5cqw; line-height: 1.1; letter-spacing: -.035em; font-weight: 500; } .toc-r .d { font-size: 1.3cqw; color: var(--copy); }
/* opener */
.open { display: flex; flex-direction: column; justify-content: flex-end; gap: 2cqw; height: 100%; max-width: 54cqw; position: relative; z-index: 1; }
.li-open { position: absolute; right: 4.4cqw; top: 9cqw; display: flex; align-items: flex-start; gap: 1.2cqw; } .li-open svg { width: 12.4cqw; height: auto; border-radius: .8cqw; display: block; box-shadow: 0 1cqw 2cqw -1cqw rgba(0,0,0,.35); }
.li-open svg:nth-child(2) { margin-top: 6cqw; } .li-open svg:nth-child(3) { margin-top: 12cqw; }
/* strategy */
.quote { font-size: 2.9cqw; line-height: 1.16; letter-spacing: -.035em; color: var(--ink) !important; }
.kv { display: grid; gap: 1.1cqw; margin-top: auto; } .kv div { display: grid; gap: .3cqw; padding-top: 1cqw; border-top: .08cqw solid rgba(0,0,0,.12); } .kv b { font-size: 1.5cqw; font-weight: 500; letter-spacing: -.02em; }
.proof { display: flex; flex-direction: column; gap: .5cqw; } .proof .num { font-size: 4.6cqw; line-height: 1; letter-spacing: -.05em; font-weight: 500; } .proof .eye { margin-top: auto; }
.pillar { border-radius: 1.8cqw; padding: 1.8cqw; display: flex; flex-direction: column; gap: .9cqw; } .pillar .shape { width: 5cqw; display: block; margin-bottom: auto; } .pillar .shape svg { width: 100%; display: block; }
.pillar .pf { margin-top: .6cqw; padding-top: .9cqw; border-top: .08cqw solid; font-size: 1cqw; font-weight: 500; }
.aud { display: flex; flex-direction: column; gap: .9cqw; } .aud .q { font-family: var(--f-serif); font-style: italic; font-size: 2.9cqw; line-height: 1.08; color: var(--ink) !important; } .aud .lead { font-size: 1.45cqw; } .aud .eye { margin-top: auto; padding-top: 1cqw; }
.voice { display: flex; flex-direction: column; gap: 1cqw; } .voice .do, .voice .dont { border-radius: 1.2cqw; padding: 1.1cqw 1.2cqw; display: grid; gap: .4cqw; }
.voice .do { background: var(--panel); margin-top: auto; } .chip.big { font-size: 1.5cqw; padding: .5cqw 1.4cqw; } .voice .lead { font-size: 1.55cqw; }
.voice .do b { font-size: 1.7cqw; line-height: 1.2; font-weight: 500; letter-spacing: -.02em; }
.voice .dont { border: .1cqw dashed rgba(0,0,0,.25); } .voice .dont s { color: var(--grey); font-size: 1.35cqw; line-height: 1.3; }
.msg { display: flex; flex-direction: column; gap: 1cqw; flex: 1; justify-content: space-between; } .pg .msg p.lead { font-size: 1.9cqw; }
.place .do { background: #fff; } .place .rules { margin-top: .6cqw; }
/* identity */
.legend { display: flex; gap: 2cqw; margin-top: auto; font-size: 1.1cqw; font-weight: 500; } .legend span { display: inline-flex; align-items: center; gap: .6cqw; } .legend i { width: 1.5cqw; display: block; } .legend svg { display: block; width: 100%; }
.show { display: flex; align-items: center; justify-content: center; position: relative; } .show .cap { position: absolute; left: 1.4cqw; bottom: 1.1cqw; }
.biglock { font-size: 2.9cqw; }
.bm { width: 7cqw; height: auto; display: block; } .bm.big { width: 12cqw; }
.mfs { display: grid; grid-template-columns: repeat(5, 1fr); gap: 1.2cqw; margin-top: 2cqw; } .mf { margin: 0; display: grid; gap: .9cqw; } .mf svg { display: block; width: 100%; height: auto; background: #fff; border-radius: 1.2cqw; } .mf figcaption { display: grid; gap: .25cqw; } .mf b { font-size: 1.15cqw; font-weight: 600; letter-spacing: -.01em; } .mf span { font-size: 1.02cqw; color: #4d4d4d; line-height: 1.35; }
.rule { display: flex; flex-direction: column; gap: .3cqw; } .rule > div:first-child { flex: 1; display: flex; align-items: center; justify-content: center; gap: 1.6cqw; min-height: 12cqw; }
.clear .cs { display: block; padding: 2.2cqw; border: .1cqw dashed var(--grey); } .clear .sig { width: 11cqw; display: block; } .sizes span { display: block; } .sizes .sig { width: 100%; display: block; }
.grounds { display: grid !important; grid-template-columns: 1fr 1fr; gap: .6cqw !important; width: 100%; } .grounds span { display: flex; align-items: center; justify-content: center; border-radius: .8cqw; padding: 1.6cqw 0; } .grounds .sig { width: 7cqw; }
.no { display: flex; flex-direction: column; gap: .8cqw; padding: 1.2cqw 1.4cqw; } .nob { height: 5.4cqw; display: flex; align-items: center; justify-content: center; opacity: .9; } .nob .sig { width: 9cqw; display: block; }
.swatch { border-radius: 1.8cqw; padding: 1.8cqw; display: flex; flex-direction: column; justify-content: space-between; } .sw-b { display: grid; gap: .3cqw; font-size: 1.1cqw; font-variant-numeric: tabular-nums; } .sw-b p { margin-top: .8cqw; font-size: 1.1cqw; }
.chipc { border-radius: 1.2cqw; padding: 1.1cqw; display: flex; flex-direction: column; justify-content: flex-end; gap: .1cqw; font-size: 1cqw; color: var(--ink); min-height: 7cqw; } .chipc b { font-weight: 600; } .chipc.ne { outline: .08cqw solid rgba(0,0,0,.1); outline-offset: -.08cqw; }
.tint { border-radius: .8cqw; height: 4.4cqw; display: flex; align-items: flex-end; padding: .5cqw; font-size: .68cqw; color: var(--copy); }
.ratio { display: flex; height: 5cqw; border-radius: 1.2cqw; overflow: hidden; font-size: .95cqw; font-weight: 500; } .ratio span { display: flex; align-items: flex-end; padding: .7cqw .9cqw; white-space: nowrap; }
.ct { border-radius: .8cqw; padding: .8cqw; display: grid; gap: .1cqw; font-size: .82cqw; } .ct b { font-size: 1.8cqw; line-height: 1; font-weight: 500; }
.spec { font-size: 15cqw; line-height: .9; letter-spacing: -.05em; } .spec.serif, .glyphs.serif { font-family: var(--f-serif); font-style: italic; } .glyphs { font-size: 1.5cqw; line-height: 1.35; color: var(--ink) !important; letter-spacing: 0; }
.wts { display: flex; gap: 1.6cqw; font-size: 1.2cqw; }
.mock { display: flex; flex-direction: column; gap: 1.2cqw; } .mk-nav { align-self: center; display: inline-flex; align-items: center; gap: 1.2cqw; background: #fff; border-radius: 1.2cqw; padding: .7cqw 1.2cqw; font-size: .95cqw; color: var(--grey); box-shadow: 0 .3cqw 1cqw -.4cqw rgba(0,0,0,.2); }
.mk-nav b { color: var(--ink); font-weight: 600; } .mk-card { display: flex; flex-direction: column; justify-content: space-between; gap: 1cqw; } .btn { align-self: flex-start; background: #0075de; color: #fff; border-radius: .9cqw; padding: .7cqw 1.2cqw; font-size: 1cqw; font-weight: 500; }
.mk-fact { display: flex; flex-direction: column; justify-content: flex-end; } .mk-fact b { font-size: 3.4cqw; line-height: 1; letter-spacing: -.05em; font-weight: 400; } .mk-fact span { font-size: .9cqw; color: var(--grey); }
.rules { gap: 0; } .rules > div { padding: .95cqw 0; border-top: .08cqw solid rgba(0,0,0,.12); display: grid; gap: .2cqw; } .rules > div > b { font-size: 1.25cqw; font-weight: 600; letter-spacing: -.015em; } .cols.rules { gap: 0 1.6cqw; }
.rules > .eye { margin-bottom: 1cqw; } .rules > .small { margin-top: .8cqw; }
.photo { border-radius: 1.8cqw; overflow: hidden; background: var(--panel); } .photo img { width: 100%; height: 100%; object-fit: cover; display: block; }
.crops { display: flex; align-items: center; gap: 1.2cqw; margin-top: auto; } .crops img { width: 6cqw; height: 6cqw; object-fit: cover; }
/* elements */
.catrow { display: flex; flex-wrap: wrap; gap: .6cqw; margin: 1.6cqw 0 1.2cqw; } .catrow span { background: var(--panel); border-radius: 2cqw; padding: .5cqw 1.1cqw; font-size: 1.05cqw; display: inline-flex; gap: .5cqw; } .catrow b { font-weight: 600; }
.libh { display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 1.4cqw; }
.lib { display: grid; grid-template-columns: repeat(10, 1fr); gap: .8cqw; } .lib figure { background: var(--panel); border-radius: 1.1cqw; padding: .9cqw .9cqw .6cqw; } .lib svg { width: 100%; height: auto; display: block; }
.lib figcaption { margin-top: .4cqw; font-size: .7cqw; line-height: 1.2; color: var(--copy); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; } .lib figcaption b { color: var(--ink); font-weight: 600; }
.use { position: relative; height: 24cqw; padding: 0; overflow: hidden; } .use.bad { outline: .12cqw dashed rgba(0,0,0,.25); outline-offset: -.12cqw; }
/* linkedin */
.tpls { display: grid; grid-template-columns: repeat(3, 28.6cqw); justify-content: space-between; gap: 1.2cqw; flex: 1; }
.when { display: flex; flex-wrap: wrap; align-items: center; gap: .6cqw 1.6cqw; font-size: 1cqw; color: var(--copy); padding-top: 1cqw; border-top: .08cqw solid rgba(0,0,0,.12); } .when b { color: var(--ink); font-weight: 600; margin-right: .4cqw; } .tpl svg, .anat svg { width: 100%; height: auto; display: block; border-radius: .9cqw; box-shadow: 0 0 0 .08cqw rgba(0,0,0,.1), 0 1cqw 2cqw -1.2cqw rgba(0,0,0,.3); }
.tpl figcaption { margin-top: 1cqw; display: grid; gap: .2cqw; font-size: 1.05cqw; line-height: 1.35; color: var(--copy); } .tpl figcaption b { color: var(--ink); font-size: 1.3cqw; font-weight: 600; }
.tnote { display: flex; flex-direction: column; gap: .5cqw; align-self: start; font-size: 1.05cqw; } .anat { align-self: center; }
.lip { background: #fff; border-radius: 1.2cqw; overflow: hidden; box-shadow: 0 0 0 .08cqw rgba(0,0,0,.12); position: relative; } .lib-b svg { width: 100%; height: auto; display: block; }
.lip-a { position: absolute; left: 2cqw; top: 6.6cqw; width: 9cqw; height: 9cqw; border-radius: 50%; border: .35cqw solid #fff; object-fit: cover; }
.lip-t { padding: 5.2cqw 2cqw 1.8cqw; display: grid; gap: .3cqw; } .lip-t b { font-size: 1.9cqw; font-weight: 600; letter-spacing: -.02em; } .lip-t span { font-size: 1.15cqw; } .lip-t em { font-style: normal; font-size: 1cqw; color: var(--grey); }
.lip-btn { display: flex; gap: .6cqw; margin-top: .8cqw; } .lip-btn span { border-radius: 2cqw; padding: .4cqw 1.2cqw; font-size: 1cqw; font-weight: 600; box-shadow: inset 0 0 0 .1cqw #0a66c2; color: #0a66c2; }
.cap { display: grid; gap: .8cqw; margin-bottom: 1cqw; } .about { display: grid; gap: .8cqw; margin-top: auto; } .pg .about p { color: var(--ink); font-size: 1.15cqw; }
/* in use */
.apps { flex: 1; margin-top: 2cqw; display: grid; grid-template-columns: 1.5fr 1.5fr 1fr; grid-template-rows: 1fr auto; gap: 1.2cqw; min-height: 0; }
.apps figure { background: var(--panel); border-radius: 1.4cqw; padding: 1.2cqw; display: flex; flex-direction: column; gap: .8cqw; min-height: 0; } .apps img { border-radius: .7cqw; display: block; }
.a1 img, .a2 img { width: 100%; flex: 1; min-height: 0; object-fit: cover; object-position: top left; box-shadow: 0 .6cqw 1.6cqw -.8cqw rgba(0,0,0,.3); }
.a3 { grid-row: span 2; } .a3 img { width: 100%; flex: 1; min-height: 0; object-fit: cover; object-position: top; box-shadow: 0 .6cqw 1.6cqw -.8cqw rgba(0,0,0,.3); }
.mail { background: #fff; border-radius: .9cqw; padding: 1.2cqw; display: flex; gap: 1.2cqw; align-items: center; } .mail img { width: 5cqw; height: 5cqw; border-radius: 50%; } .mail div { display: grid; gap: .15cqw; font-size: 1cqw; } .mail b { font-size: 1.3cqw; font-weight: 600; } .mail .sig { height: .9cqw; width: auto; margin-top: .5cqw; }
.avs { display: flex; gap: 1cqw; align-items: center; } .avs .bm, .avs img { width: 5cqw; height: 5cqw; border-radius: 50%; }
.checks { display: grid; margin-top: auto; } .checks div { display: flex; gap: 1.2cqw; align-items: center; padding: 1cqw 0; border-top: .08cqw solid rgba(0,0,0,.12); font-size: 1.4cqw; letter-spacing: -.015em; } .checks i { flex: none; width: 1.5cqw; height: 1.5cqw; border-radius: .4cqw; box-shadow: inset 0 0 0 .14cqw var(--ink); }
.files { display: grid; gap: .9cqw; font-size: 1.05cqw; } .files p b { font-size: 1.1cqw; }
.back { height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: .6cqw; font-size: 1.3cqw; color: var(--grey); } .back b { margin-top: 2cqw; font-size: 2.4cqw; font-weight: 600; letter-spacing: -.03em; color: var(--ink); }
/* logo rationale */
.open-sig { position: absolute; right: 9cqw; top: 13cqw; width: 26cqw; } .bmf { width: 100%; height: auto; display: block; }
.sigx { display: grid; grid-template-columns: repeat(4, 1fr); gap: 1.8cqw; align-content: center; padding: 3cqw; } .sigx div { display: grid; gap: .5cqw; } .sigx i { display: block; margin-bottom: 1.2cqw; } .sigx svg { width: 100%; display: block; }
.sigx b { font-size: 1.6cqw; font-weight: 600; letter-spacing: -.02em; }
.whyc { display: flex; flex-direction: column; gap: .8cqw; } .whyc > i { width: 10.5cqw; display: block; margin-bottom: 2cqw; } .whyc h3 { min-height: 2.16em; } .whyc > i svg { width: 100%; display: block; }
.whyk { display: flex; gap: .8cqw; align-items: flex-start; margin-top: auto; padding-top: 1cqw; border-top: .08cqw solid rgba(0,0,0,.12); } .whyk i { flex: none; width: 1.1cqw; height: 1.1cqw; border-radius: 50%; margin-top: .25cqw; } .pg .whyk p { font-size: 1.05cqw; color: var(--ink); }
.flow { display: grid; grid-template-columns: repeat(4, 1fr); gap: 1.2cqw; margin-top: 2.4cqw; } .flow > div { display: grid; gap: .5cqw; align-content: start; padding-top: 1.3cqw; border-top: .16cqw solid var(--ink); }
.flow i { width: 3.2cqw; display: block; margin-bottom: .6cqw; } .flow svg { width: 100%; display: block; } .flow h3 { font-size: 1.75cqw; line-height: 1.15; letter-spacing: -.03em; font-weight: 500; margin: 0; }
.rule > div:first-child > span { display: block; flex: none; } .rule .eli { flex: none; }
.consp { display: flex; align-items: center; justify-content: center; position: relative; background: #fff; box-shadow: inset 0 0 0 .08cqw rgba(0,0,0,.12); padding: 1.6cqw 3cqw 2.6cqw; min-height: 0; } .consp .cap { position: absolute; left: 1.4cqw; bottom: 1.1cqw; } .cons { width: 100%; height: auto; display: block; max-height: 100%; }
/* design system */
.pg code { font-family: ui-monospace, "SF Mono", Menlo, Consolas, monospace; font-size: .92em; letter-spacing: -.02em; color: var(--ink); }
.ts { margin-top: 1cqw; } .ts-r { display: grid; grid-template-columns: 7cqw 11cqw 1fr 8.4cqw 4.4cqw 5.6cqw 4.4cqw; align-items: baseline; gap: 1cqw; padding: 1.2cqw 0; border-top: .08cqw solid rgba(0,0,0,.12); font-size: 1.02cqw; color: var(--copy); font-variant-numeric: tabular-nums; }
.ts-h { font-size: .74cqw; letter-spacing: .26em; text-transform: uppercase; color: var(--grey); border-top: 0; padding-top: 0; } .ts-r .smp { color: var(--ink); line-height: 1.12; white-space: nowrap; overflow: hidden; }
.tk { display: grid; grid-template-columns: 2.5cqw 2.5cqw 6.4cqw 1fr; gap: .8cqw; align-items: center; padding: 1.02cqw 0; border-top: .08cqw solid rgba(0,0,0,.12); font-size: .95cqw; line-height: 1.3; color: var(--copy); } .tk b { color: var(--ink); font-weight: 600; }
.tk i { display: block; height: 2.5cqw; border-radius: .55cqw; box-shadow: inset 0 0 0 .08cqw rgba(128,128,128,.45); } .tk code { font-size: 1cqw; }
.rad { display: grid; grid-template-columns: repeat(5, 1fr); gap: .8cqw; } .rad div { display: grid; gap: .35cqw; font-size: .85cqw; line-height: 1.3; color: var(--copy); } .rad i { display: block; height: 5.4cqw; background: var(--panel); box-shadow: inset 0 0 0 .12cqw var(--ink); }
.sp { display: grid; grid-template-columns: 9.6cqw 1fr; gap: 1cqw; align-items: center; padding: 1.25cqw 0; border-top: .08cqw solid rgba(0,0,0,.12); font-size: .95cqw; color: var(--copy); } .sp i { display: block; height: .9cqw; background: #0449ff; border-radius: .2cqw; justify-self: end; } .sp b { color: var(--ink); font-weight: 600; }
.shd { background: var(--panel); border-radius: 1.4cqw; padding: 1.5cqw 1.5cqw 2.2cqw; display: grid; grid-template-columns: repeat(3, 1fr); gap: 1.2cqw; } .shd div { background: #fff; border-radius: 1.1cqw; height: 7.6cqw; display: flex; flex-direction: column; justify-content: flex-end; padding: .7cqw; font-size: .85cqw; color: var(--copy); }
.shd .s1 { box-shadow: 0 .04cqw .1cqw -.05cqw rgba(0,0,0,.07), 0 .14cqw .37cqw -.1cqw rgba(0,0,0,.07), 0 .62cqw 1.62cqw -.16cqw rgba(0,0,0,.1); } .shd .s2 { box-shadow: 0 .14cqw .35cqw -.1cqw rgba(0,0,0,.05), 0 .62cqw 1.52cqw -.14cqw rgba(0,0,0,.08); }
.shd .s3 { box-shadow: 0 .08cqw .16cqw rgba(0,0,0,.08), 0 .94cqw 1.9cqw -.47cqw rgba(0,0,0,.16), 0 2.5cqw 4.4cqw -1.4cqw rgba(0,0,0,.24); }
.mo { display: grid; grid-template-columns: repeat(3, 1fr); gap: 1.2cqw; } .mo div { display: grid; gap: .2cqw; font-size: .85cqw; color: var(--copy); } .mo svg { width: 100%; height: auto; display: block; background: var(--panel); border-radius: 1cqw; margin-bottom: .4cqw; }
.navs { display: grid; grid-template-columns: 9cqw auto 1fr; align-items: center; gap: 2.4cqw; padding: 1.2cqw 1.4cqw; margin-bottom: 1.2cqw; }
.comps { display: grid; grid-template-columns: repeat(3, 1fr); grid-template-rows: 1fr 1fr; gap: 1.2cqw; flex: 1; min-height: 0; } .comp { display: flex; flex-direction: column; gap: .8cqw; padding: 1.3cqw; min-height: 0; }
.pn { width: 100%; background: #f5f5f5; border-radius: 1.9cqw; padding: 1.2cqw; display: grid; grid-template-columns: 1fr 1.3fr; gap: 1cqw; align-items: center; font-size: .95cqw; color: var(--grey); } .pn b { display: block; color: var(--ink); font-weight: 600; font-size: 1.1cqw; }
.pc { background: #fff; border-radius: 1.3cqw; padding: 1.1cqw; box-shadow: 0 .14cqw .35cqw -.1cqw rgba(0,0,0,.05), 0 .62cqw 1.52cqw -.14cqw rgba(0,0,0,.08); }
.spm { flex: 1; background: #fff; border-radius: 1.1cqw; padding: 1cqw; display: flex; flex-wrap: wrap; gap: .6cqw; align-items: center; align-content: center; justify-content: center; min-height: 0; }
.b { display: inline-flex; align-items: center; min-height: 2.8cqw; padding: .62cqw .94cqw; border-radius: .94cqw; font-size: 1.1cqw; font-weight: 500; line-height: 1.14; white-space: nowrap; }
.b.acc { background: #0075de; color: #fff; box-shadow: inset 0 0 0 .08cqw rgba(255,255,255,.24), inset 0 .16cqw .62cqw rgba(255,255,255,.15); } .b.blue { background: #0449ff; color: #fff; } .b.dark { background: #1a1a1a; color: #fff; }
.b.ghost { background: #f5f5f5; color: #1a1a1a; box-shadow: inset 0 0 0 .08cqw rgba(0,0,0,.06); } .b.out { color: #0075de; box-shadow: inset 0 0 0 .08cqw #0075de; }
.ch { display: inline-flex; align-items: center; padding: .39cqw .78cqw; border-radius: 9cqw; background: #f5f5f5; color: #1a1a1a; font-size: .94cqw; font-weight: 500; line-height: 1.3; white-space: nowrap; }
.ch.line { background: none; box-shadow: inset 0 0 0 .08cqw rgba(0,0,0,.16); } .ch.paid { background: #1a1a1a; color: #fff; } .ch.blue { background: rgba(0,117,222,.1); color: #0075de; }
.nv { display: inline-flex; align-items: center; gap: .16cqw; padding: .4cqw; border-radius: 1.33cqw; background: rgba(255,255,255,.82); box-shadow: 0 .14cqw .35cqw -.1cqw rgba(0,0,0,.05), 0 .62cqw 1.52cqw -.14cqw rgba(0,0,0,.08), inset 0 0 0 .08cqw rgba(0,0,0,.06); white-space: nowrap; }
.nv img { width: 2.34cqw; height: 2.34cqw; border-radius: .78cqw; object-fit: cover; object-position: 50% 16%; } .nv b { font-size: 1.1cqw; font-weight: 600; letter-spacing: -.01em; padding: 0 .8cqw 0 .6cqw; } .nv > span:not(.b) { padding: .62cqw .7cqw; font-size: 1.1cqw; font-weight: 500; color: var(--grey); }
.fc { background: #f5f5f5; border-radius: 1.88cqw; padding: 1.1cqw; min-height: 6.8cqw; flex: 1; display: grid; align-content: space-between; gap: 1cqw; } .fc b { font-weight: 400; font-size: 3cqw; letter-spacing: -.05em; line-height: 1; } .fc span { font-size: 1cqw; color: var(--grey); }
.cd { position: relative; width: 100%; background: #fff; border-radius: 2.2cqw; padding: 1.4cqw; display: grid; gap: .2cqw; box-shadow: 0 .14cqw .35cqw -.1cqw rgba(0,0,0,.05), 0 .62cqw 1.52cqw -.14cqw rgba(0,0,0,.08), inset 0 0 0 .08cqw rgba(0,0,0,.06); }
.cd b { font-size: 1.56cqw; font-weight: 500; letter-spacing: -.015em; } .cd > span { font-size: 1.25cqw; color: var(--grey); } .cd div { display: flex; gap: .47cqw; margin-top: .8cqw; }
.cd em { position: absolute; right: 1.4cqw; top: 1.4cqw; font-style: normal; font-size: .86cqw; font-weight: 600; letter-spacing: .04em; padding: .3cqw .62cqw; border-radius: .55cqw; background: #1a1a1a; color: #fff; }
.hl { display: grid; gap: .8cqw; justify-items: start; } .lk { display: inline-flex; align-items: center; gap: .45cqw; color: #0075de; font-size: 1.02cqw; font-weight: 500; }
.code { margin-top: 1.4cqw; background: #1a1a1a; border-radius: 1.4cqw; padding: 1.3cqw 1.6cqw; display: grid; grid-template-columns: 8cqw 1fr; align-items: center; } .code .eye { color: #909090; }
.code pre { margin: 0; font-family: ui-monospace, "SF Mono", Menlo, Consolas, monospace; font-size: 1cqw; line-height: 1.7; color: #f2f2f2; white-space: pre; overflow: hidden; }
/* imagery, governance */
.shot { display: flex; flex-direction: column; gap: .9cqw; padding: 1.2cqw; min-height: 0; } .shot { align-self: start; } .shot img { width: 100%; height: auto; border-radius: 1.2cqw; display: block; box-shadow: 0 .6cqw 1.6cqw -.8cqw rgba(0,0,0,.3); }
.shot.s2 { padding: 0; align-self: stretch; margin-top: auto; } .gov { display: flex; flex-direction: column; gap: 1.1cqw; } .gov > .eli { margin-top: auto; } .gov .lead { font-size: 1.5cqw; } .ro { display: grid; } .ro div { display: flex; align-items: baseline; gap: 1.2cqw; padding: 1.5cqw 0; border-top: .08cqw solid rgba(0,0,0,.12); font-size: 1.8cqw; letter-spacing: -.025em; }
.ro span { font-size: .8cqw; letter-spacing: .2em; color: var(--grey); font-weight: 600; }
@media print { @page { size: 297mm 210mm; margin: 0; } body { background: #fff; } .wrap { padding: 0; gap: 0; display: block; } .intro { display: none; }
  .pg { width: 297mm; height: 210mm; aspect-ratio: auto; border-radius: 0; box-shadow: none; break-after: page; break-inside: avoid; } * { -webkit-print-color-adjust: exact; print-color-adjust: exact; } }
"""

FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Sans:ital,wght@0,400..700;1,400..700&family=Instrument+Serif:ital@0;1&display=swap">'
INTRO = (f'<header class="intro"><h1>Jericho Tinimbang, personal brand book</h1><p>{len(PAGES)} pages &middot; {len(ITEMS)} elements &middot; {len(LI) - 1} LinkedIn templates and a banner</p></header>')
BODY = f'<div class="wrap">{INTRO}{"".join(PAGES)}</div>'
for _k, _v in MARK.items():
    if _v:
        BODY = BODY.replace(_k, f"{_v:02d}")
TITLE = "Jericho Tinimbang Brand Book"


TOKENS_CSS = """/* Jericho Tinimbang design tokens. The portfolio stylesheet (assets/css/site.css) is the source; names match it. */
:root {
  /* brand: one colour per discipline */
  --brand-red: #ff0033; --web-blue: #0449ff; --ads-green: #1fbf5f; --data-violet: #8a56ff;
  /* support: elements and backgrounds only */
  --yellow: #ffc233; --orange: #ff7a00; --pink: #ff7ab8; --sky: #35c2ff;
  /* tints */
  --tint-red: #ffd6de; --tint-blue: #d6e0ff; --tint-green: #d3f4e0; --tint-violet: #e6dcff; --tint-yellow: #fff0c7; --tint-orange: #ffe1c7; --tint-pink: #ffe0ee; --tint-sky: #d8f2ff;
  /* roles */
  --bg: #ffffff; --fg: #1a1a1a; --copy: #4d4d4d; --muted: #808080; --panel: #f5f5f5; --panel-2: #ebebeb; --card: #ffffff;
  --line: rgba(0, 0, 0, .12); --line-soft: rgba(0, 0, 0, .06); --accent: #0075de; --accent-ink: #ffffff;
  /* type */
  --f-sans: "Instrument Sans", "Helvetica Neue", Helvetica, Arial, system-ui, sans-serif;
  --f-serif: "Instrument Serif", "Iowan Old Style", Georgia, serif;
  --h1: clamp(2.5rem, 1rem + 5.6vw, 5rem); --h2: clamp(2.4rem, 1rem + 5vw, 5rem); --h3: clamp(2.1rem, 1.2rem + 3.2vw, 4rem); --h4: clamp(1.5rem, 1.2rem + 1.2vw, 2rem);
  --lead: clamp(1rem, .95rem + .3vw, 1.25rem);
  /* shape and space */
  --r-s: 12px; --r-m: 20px; --r-l: 24px; --r-xl: clamp(24px, 3vw, 36px);
  --gap: 8px; --sec: clamp(64px, 9vw, 120px); --maxw: 1200px;
  /* shadow */
  --sh-img: 0 .48px 1.25px -.67px rgba(0, 0, 0, .07), 0 1.83px 4.76px -1.33px rgba(0, 0, 0, .07), 0 8px 20.8px -2px rgba(0, 0, 0, .1);
  --sh-card: 0 .48px 1.18px -.6px rgba(0, 0, 0, .05), 0 1.83px 4.47px -1.2px rgba(0, 0, 0, .05), 0 8px 19.5px -1.8px rgba(0, 0, 0, .08);
  --sh-pop: 0 1px 2px rgba(0, 0, 0, .08), 0 12px 24px -6px rgba(0, 0, 0, .16), 0 32px 56px -18px rgba(0, 0, 0, .24);
  /* motion */
  --ease: cubic-bezier(.44, 0, .56, 1); --ease-out: cubic-bezier(0, 0, .2, 1); --spring: cubic-bezier(.3, 1.3, .5, 1);
  /* the logo intro on the home page is the only movement that plays on its own: about 3.7s, once */
}
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #000000; --fg: #f2f2f2; --copy: #b3b3b3; --muted: #8a8a8a; --panel: #0f0f0f; --panel-2: #1c1c1c; --card: #161616;
    --line: rgba(255, 255, 255, .16); --line-soft: rgba(255, 255, 255, .08); --accent: #40a3ff; --accent-ink: #00101f;
  }
}
"""
TOKENS = {
    "color": {"brand": {"brand-red": "#ff0033", "web-blue": "#0449ff", "ads-green": "#1fbf5f", "data-violet": "#8a56ff"},
              "support": {"yellow": "#ffc233", "orange": "#ff7a00", "pink": "#ff7ab8", "sky": "#35c2ff"},
              "role": {"light": {"bg": "#ffffff", "fg": "#1a1a1a", "copy": "#4d4d4d", "muted": "#808080", "panel": "#f5f5f5", "card": "#ffffff", "line": "rgba(0,0,0,.12)", "accent": "#0075de"},
                       "dark": {"bg": "#000000", "fg": "#f2f2f2", "copy": "#b3b3b3", "muted": "#8a8a8a", "panel": "#0f0f0f", "card": "#161616", "line": "rgba(255,255,255,.16)", "accent": "#40a3ff"}}},
    "font": {"sans": "Instrument Sans", "serif": "Instrument Serif (italic, one word for emphasis)"},
    "type": {"h1": {"size": "40-80px", "line": 1.12, "tracking": "-0.04em", "weight": 400}, "h3": {"size": "34-64px", "line": 1.12, "tracking": "-0.04em", "weight": 400},
             "h4": {"size": "24-32px", "line": 1.12, "tracking": "-0.02em", "weight": 400}, "lead": {"size": "16-20px", "line": 1.36}, "body": {"size": "16px", "line": 1.36},
             "small": {"size": "14px", "weight": 500}, "tiny": {"size": "12px", "weight": 500}, "eyebrow": {"size": "12-16px", "tracking": "0.4em", "case": "upper"}},
    "radius": {"s": "12px", "m": "20px", "l": "24px", "xl": "24-36px", "pill": "999px"},
    "space": {"gap": "8px", "component": "12px", "panel": "20-40px", "section": "64-120px", "maxw": "1200px", "gutter": "16-24px"},
    "motion": {"ease": "cubic-bezier(.44,0,.56,1)", "ease-out": "cubic-bezier(0,0,.2,1)", "spring": "cubic-bezier(.3,1.3,.5,1)", "duration": "0.3-0.6s", "intro": "about 3.7s, once, home page only, off for reduced motion"},
    "logo": {"shapes": ["circle = brand", "square = web", "triangle = ads", "quarter circle = data"], "gap": "7/22 of a shape", "height": "capital height of the name", "name-gap": "2/3 of a shape"},
}


def main():
    import json
    (ROOT / "design-system").mkdir(exist_ok=True)
    (ROOT / "design-system/tokens.css").write_text(TOKENS_CSS, encoding="utf-8")
    (ROOT / "design-system/tokens.json").write_text(json.dumps(TOKENS, indent=2) + "\n", encoding="utf-8")
    (ROOT / "book.html").write_text(
        f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>{TITLE}</title>{FONTS}<style>{CSS}</style></head><body>{BODY}</body></html>',
        encoding="utf-8")
    if "--preview" in sys.argv:
        out = Path(sys.argv[sys.argv.index("--preview") + 1])
        out.mkdir(parents=True, exist_ok=True)
        (out / "brand-book.html").write_text(f'<title>{TITLE}</title><meta name="claude:viewport-fit-sides" content="cover">{FONTS}<style>{CSS}</style>{BODY}', encoding="utf-8")
    print(len(PAGES), "pages,", len(ITEMS), "elements,", len(LI), "linkedin files;", round(len(BODY) / 1024), "KB")


if __name__ == "__main__":
    main()
