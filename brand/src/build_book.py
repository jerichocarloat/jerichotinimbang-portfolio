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


def opener(num, title_grey, title_black, text, bg, ink=INK, mute="#4d4d4d", els="", mono=None):
    MARK[f"@P{num}@"] = len(PAGES) + 1
    page(f"Part {num}", f'<div class="open"><span class="eye" style="color:{mute}">Part {num}</span>'
         f'<h2 class="d1"><span style="color:{mute}">{title_grey}</span><br>{title_black}</h2><p class="lead" style="color:{ink};max-width:44cqw">{text}</p></div>{els}',
         bg=bg, ink=ink, mute=mute, mono=mono)


# ================================================================ 01 cover
page("", f'''
<div class="cover">
  <div class="cv-top">{lockup()}<span class="eye">{EDITION}</span></div>
  <h1 class="d0"><span class="g">Brand, web, ads<br>&amp; data.</span><br>One marketer.</h1>
  <div class="cv-bot"><span class="lead">Personal brand book</span><span class="eye">Strategy &middot; Identity &middot; 232 elements &middot; LinkedIn</span></div>
</div>
{e("Megaphone", 15, 64, 7, -8)}{e("Browser", 15, 80, 11, 6)}{e("Bar chart", 12, 70, 43)}{e("Colour wheel", 11, 84, 31)}
{e("Spark trio", 7, 55, 21)}{e("Cursor colour", 9, 84, 47)}{e("Wave", 7, 55, 9)}{e("Smile", 8, 73, 28, 10)}{e("Pinwheel", 7, 62, 30)}{e("Asterisk", 6, 61, 49)}
''', bare=True)

# ================================================================ 02 contents
toc = [("1", "Strategy", "Who I am, who I am for, how I sound", "@P1@", RED), ("2", "Identity", "Signature, colour, type, layout, photography", "@P2@", BLUE),
       ("3", "Elements", "232 flat colour elements and how to use them", "@P3@", GREEN), ("4", "LinkedIn", "Profile, post templates and the caption formula", "@P4@", VIOLET),
       ("5", "In use", "Portfolio, r&eacute;sum&eacute;, email and the checklist", "@P5@", YELLOW)]
page("Contents", '<h2 class="d2"><span class="g">What is</span> inside</h2><div class="toc">' + "".join(
    f'<div class="toc-r"><i style="background:{c}"></i><b>{a}</b><span class="t">{b}</span><span class="g">{d}</span><span class="n">{p}</span></div>' for a, b, d, p, c in toc)
     + '</div><p class="small" style="max-width:46cqw">This book is based on my portfolio at jerichotinimbang.com. The site is the source: if the two ever disagree, the site wins and the book gets updated.</p>')

# ================================================================ PART 1 strategy
opener(1, "Strategy.", "Who I am and who I am for.", "Before any colour or shape: what I do, who needs it, and how I talk about it.", "#ffd6de",
       els=e("Target", 17, 70, 12) + e("Speech bubble", 13, 60, 40, -6) + e("Brand pill", 14, 78, 42, 8) + e("Spark", 6, 90, 8), mono=INK)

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

voice = [("Plain", "I write the way I would say it across a table. Short words, short sentences.", "Reactivated 245 dormant borrowers.", "Leveraged data-driven synergies to unlock growth."),
         ("Specific", "A number, its unit and where it came from. No number is better than a vague one.", "Cost per lead fell 34% at 33 Bondi.", "Massively improved performance."),
         ("First person", "I say &ldquo;I&rdquo; and name what I did. If a team did it, I say which part was mine.", "I wrote the strategy and built the site.", "Was involved in a rebrand."),
         ("Honest", "Pitch concepts are labelled as pitch concepts. Nothing is dressed up as client work.", "Pitch concept. Not commissioned.", "Trusted by leading brands.")]
page("Strategy &middot; Voice", '<h2 class="d2"><span class="g">How I</span> sound</h2><div class="cols c4" style="flex:1;margin-top:2.4cqw">' + "".join(
    f'<div class="voice"><span class="chip big" style="background:{c};color:{ink}">{n}</span><p class="lead">{d}</p><div class="do"><span class="eye">Say</span><b>{a}</b></div><div class="dont"><span class="eye">Not</span><s>{b}</s></div></div>'
    for (n, d, a, b), (c, ink) in zip(voice, [(RED, "#fff"), (BLUE, "#fff"), (GREEN, INK), (VIOLET, "#fff")])) + '</div>'
     '<p class="small" style="margin-top:1.4cqw"><b>Words I use:</b> plan, make, measure, build, test, ship, live, cost, leads. <b>Words I leave out:</b> guru, ninja, rockstar, passionate, synergy, leverage, game-changing, results-driven.</p>')

page("Strategy &middot; Messaging", f'''
<h2 class="d2"><span class="g">Words</span> ready to paste</h2>
<div class="cols c2" style="flex:1;margin-top:2.4cqw;gap:1.2cqw">
  <div class="panel msg"><span class="eye">Short bio &middot; about 50 words</span><p class="lead">I&rsquo;m Jericho, a full-stack marketer in Budapest. I have run CRM at a fintech used by millions of small businesses, paid media for Australian clients, and a full brand and website for a recruiting firm. I can design it, build it, and write the SQL that shows whether it worked.</p></div>
  <div class="stack" style="gap:1.2cqw">
    <div class="panel msg"><span class="eye">LinkedIn headline</span><p class="lead">Full-stack Marketer | Brand, Web, Paid Media, CRM and Analytics</p></div>
    <div class="panel msg"><span class="eye">One sentence intro</span><p class="lead">I plan, make and measure marketing myself: brand, web, ads and data.</p></div>
    <div class="panel msg" style="background:{INK}"><span class="eye" style="color:#909090">Sign-off</span><p class="lead" style="color:#fff"><span style="color:#909090">Hiring a marketer?</span> Let&rsquo;s talk about the role.</p></div>
  </div>
</div>''')

# ================================================================ PART 2 identity
opener(2, "Identity.", "What it looks like.", "A signature made of four shapes, eight colours, two typefaces and a lot of white space.", "#d6e0ff",
       els=e("Layers", 15, 72, 10) + e("Pen nib", 12, 60, 36, -10) + e("Swatches", 14, 80, 38) + e("Type", 8, 90, 14, 8), mono=INK)

page("Identity &middot; Signature", f'''
<div class="cols c2" style="flex:1;gap:4cqw">
  <div class="stack"><span class="eye">The signature</span><h2 class="d2">Four shapes that<br><span class="g">stand for four jobs.</span></h2>
    <p>My name is the logo. The four shapes after it are the signature: a circle for brand, a square for web, a triangle for ads and a quarter for data. Together they say one marketer, four disciplines.</p>
    <p>The shapes are also where the element library starts. Every tile in the Geometry set is built from these same four forms.</p>
    <div class="legend">''' + "".join(f'<span><i style="color:{c}">{shape[s]}</i>{n}</span>' for n, c, s in [("Brand", RED, "circle"), ("Web", BLUE, "square"), ("Ads", GREEN, "triangle"), ("Data", VIOLET, "quarter")]) + f'''</div></div>
  <div class="stack" style="gap:1.2cqw">
    <div class="panel show" style="flex:1.4"><span class="biglock">{sig()}<b>Jericho Tinimbang</b></span><span class="eye cap">Primary: signature and name</span></div>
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
page("Identity &middot; Signature rules", f'''
<h2 class="d2"><span class="g">Using the</span> signature</h2>
<div class="cols c3" style="margin-top:2.4cqw;flex:1">
  <div class="panel rule"><div class="clear"><span class="cs">{sig()}</span></div><h3 class="d4">Clear space</h3><p>Keep one shape of empty space on every side. Nothing else enters it.</p></div>
  <div class="panel rule"><div class="sizes"><span style="width:10cqw">{sig()}</span><span style="width:6cqw">{sig()}</span><span style="width:3.4cqw">{sig()}</span></div><h3 class="d4">Smallest size</h3><p>The row is never narrower than 40 px on screen or 12 mm in print. Below that, use the block.</p></div>
  <div class="panel rule"><div class="grounds"><span style="background:#fff">{sig()}</span><span style="background:{INK}">{sig()}</span><span style="background:{YELLOW}">{sig(INK)}</span><span style="background:{BLUE}">{sig("#fff")}</span></div><h3 class="d4">Grounds</h3><p>Full colour on white, grey or ink. On any brand colour, the signature turns one colour: white or ink.</p></div>
</div>
<div class="cols c4" style="margin-top:1.2cqw">''' + "".join(f'<div class="panel no"><div class="nob">{s}</div><span class="eye">{t}</span></div>' for t, s in dont) + "</div>")

core = [("Brand Red", RED, "#fff", "255 0 51", "Brand. Headline words that carry the point."), ("Web Blue", BLUE, "#fff", "4 73 255", "Web. Links in artwork, digital work."),
        ("Ads Green", GREEN, INK, "31 191 95", "Ads. Growth, results, good news."), ("Data Violet", VIOLET, "#fff", "138 86 255", "Data. Numbers, charts, analysis.")]
page("Identity &middot; Colour", '<h2 class="d2"><span class="g">Four colours</span> that mean something</h2><div class="cols c4" style="flex:1;margin-top:2.4cqw">' + "".join(
    f'<div class="swatch" style="background:{c};color:{ink}"><h3 class="d3">{n}</h3><div class="sw-b"><span>{c.upper()}</span><span>RGB {rgb}</span><p style="color:{ink}">{use}</p></div></div>' for n, c, ink, rgb, use in core)
     + '</div><p class="small" style="margin-top:1.4cqw">The four core colours are taken from the headline on my portfolio. Each one belongs to a discipline, so colour is never only decoration: red on a post tells you it is about brand before you read a word.</p>')

support = [("Yellow", YELLOW), ("Orange", ORANGE), ("Pink", PINK), ("Sky", SKY)]
neutral = [("Ink", "#1A1A1A", "#fff"), ("Copy", "#4D4D4D", "#fff"), ("Grey", "#808080", "#fff"), ("Panel", "#F5F5F5", INK), ("Paper", "#FFFFFF", INK)]
contrast = [("Blue", BLUE, "#fff", "6.2"), ("Violet", VIOLET, "#fff", "4.3"), ("Red", RED, "#fff", "4.0"), ("Green", GREEN, INK, "7.2"), ("Yellow", YELLOW, INK, "10.8"),
            ("Orange", ORANGE, INK, "6.7"), ("Pink", PINK, INK, "7.2"), ("Sky", SKY, INK, "8.6")]
page("Identity &middot; Colour system", f'''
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

page("Identity &middot; Typography", f'''
<div class="cols c2" style="flex:1;gap:4cqw">
  <div class="stack"><span class="eye">Instrument Sans &middot; everything that is read</span>
    <div class="spec sans">Aa</div>
    <p class="glyphs">ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz<br>0123456789 &amp; % @ # + ?</p>
    <div class="wts"><span style="font-weight:400">Regular 400</span><span style="font-weight:500">Medium 500</span><span style="font-weight:600">Semibold 600</span><span style="font-weight:700">Bold 700</span></div>
    <p>Headlines are Regular, large and tight (&minus;4% tracking, line height 1.0 to 1.1). Body is Regular at 1.5 line height. Labels are small capitals with wide tracking.</p></div>
  <div class="stack"><span class="eye">Instrument Serif Italic &middot; one word, for emphasis</span>
    <div class="spec serif" style="color:{RED}">Aa</div>
    <p class="glyphs serif">ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz</p>
    <div class="panel" style="margin-top:auto"><span class="eye">The two moves</span>
      <h3 class="d2" style="margin:.8cqw 0"><span class="g">Hiring a marketer?</span><br>Let&rsquo;s talk about the role.</h3>
      <p>1. Two-tone headline: the set-up in grey, the point in ink.</p>
      <h3 class="d2" style="margin:1.4cqw 0 .8cqw">Most campaigns fail in the <i class="s" style="color:{RED}">hand-off</i>.</h3>
      <p>2. One serif italic word in a discipline colour. One per headline, never a whole sentence unless it is a quote.</p></div></div>
</div>''')

page("Identity &middot; Layout", f'''
<h2 class="d2"><span class="g">Layout:</span> soft panels on white</h2>
<div class="cols" style="grid-template-columns:1.3fr 1fr;gap:3cqw;flex:1;margin-top:2.4cqw">
  <div class="panel mock"><div class="mk-nav">{sig()}<b>Jericho Tinimbang</b><span>Work</span><span>About</span><span>Contact</span></div>
    <div class="cols" style="grid-template-columns:1.5fr 1fr;flex:1"><div class="card mk-card"><span class="eye">Case study</span><h3 class="d3"><span class="g">McMurry &amp; Hughes.</span><br>Show the market first.</h3><span class="btn">Visit the live site</span></div>
    <div class="stack" style="gap:.8cqw"><div class="card" style="flex:1;background:{BLUE}"></div><div class="card mk-fact" style="flex:1"><b>92</b><span>brand book pages</span></div></div></div></div>
  <div class="stack rules">
    <div><b>Ground</b><p>White page. Grey panels (#F5F5F5) group things. White cards sit on the panels.</p></div>
    <div><b>Corners</b><p>Always rounded: 12 px for buttons and chips, 20 to 24 px for cards, up to 36 px for panels.</p></div>
    <div><b>Shadows</b><p>Soft and short, only on images and floating cards. Never on text or on elements.</p></div>
    <div><b>Buttons</b><p>Blue (#0075DE) with white text, 12 px corners. One main button per view.</p></div>
    <div><b>Grid and space</b><p>8 px base. Content up to 1200 px wide. Generous margins: when in doubt, add space, not lines.</p></div>
    <div><b>Motion</b><p>Things move because the reader scrolled, not on their own. Respect reduced-motion settings.</p></div>
  </div>
</div>''')

page("Identity &middot; Photography", f'''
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

# ================================================================ PART 3 elements
opener(3, "Elements.", "232 pieces of colour.", "A library of flat shapes, objects and stickers that makes a post or a page recognisably mine.", "#d3f4e0",
       els=e("Pinwheel", 12, 58, 8) + e("Burst 12", 11, 73, 6, 10) + e("Megaphone", 13, 86, 10, -6) + e("Daisy", 10, 62, 30) + e("Bar chart", 11, 75, 28) + e("Cursor colour", 9, 89, 32)
       + e("Smile", 9, 56, 50) + e("Wave", 9, 68, 50) + e("Colour wheel", 10, 80, 47) + e("Spark trio", 8, 91, 50), mono=INK)

rules = [("One canvas", "Every element is drawn on the same 240 unit square with a 24 unit margin, so any two sit together at the same size.", "Artboard"),
         ("Flat colour", "Solid fills only. No gradients, no shadows, no outlines. Lines appear only where the element is a line.", "Two and two"),
         ("Brand palette", "Eight colours, ink and white. Two or three colours per element, never all eight unless colour is the subject.", "Colour wheel"),
         ("Round corners", "Corners are softened the same way everywhere, which is what makes 232 pieces look like one family.", "Soft plus")]
cats = {}
for it in ITEMS:
    cats.setdefault(it["cat"], []).append(it)
page("Elements &middot; How they are drawn", '<h2 class="d2"><span class="g">One family,</span> four rules</h2><div class="cols c4" style="margin-top:2.4cqw;flex:1">' + "".join(
    f'<div class="panel aud">{inline(i, 12)}<h3 class="d3" style="margin-top:auto">{a}</h3><p class="lead">{b}</p></div>' for a, b, i in rules) + '</div><div class="catrow">' + "".join(
    f'<span><b>{len(v)}</b>{c}</span>' for c, v in cats.items()) + '</div><p class="small">Files: <b>brand/elements/svg</b> holds every element as its own SVG, numbered as in this book. <b>brand/elements/png</b> has the same set as transparent PNGs for Canva, LinkedIn and slides.</p>')

PER = 50
for i in range(0, len(ITEMS), PER):
    chunk = ITEMS[i:i + PER]
    names = sorted({it["cat"] for it in chunk}, key=lambda c: list(cats).index(c))
    page("Elements &middot; Library", f'<div class="libh"><h2 class="d3"><span class="g">Library</span> {chunk[0]["id"]:03d} to {chunk[-1]["id"]:03d}</h2><span class="eye">{" &middot; ".join(names)}</span></div><div class="lib">' + "".join(
        f'<figure>{it["svg"]}<figcaption><b>{it["id"]:03d}</b> {it["name"]}</figcaption></figure>' for it in chunk) + "</div>")

page("Elements &middot; How to use them", f'''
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

# ================================================================ PART 4 linkedin
LI = linkedin.write()
LIS = {slug: (name, note, svg) for slug, name, note, svg in LI}
opener(4, "LinkedIn.", "Where most people meet me first.", "A profile that matches the site, and nine post templates so I never start from a blank square.", "#e6dcff",
       els=f'<div class="li-open">{LIS["02-number"][2]}{LIS["01-statement"][2]}{LIS["09-announcement"][2]}</div>', mono=INK)

page("LinkedIn &middot; Profile", f'''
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
    <div><b>About</b><p>Open with the short bio from page 09. Then three results with their source. End with how to reach me.</p></div>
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
    page("LinkedIn &middot; Post templates", f'<div class="libh"><h2 class="d3"><span class="g">Post templates</span> {a} to {b}</h2><span class="eye">1080 &times; 1350 px &middot; portrait 4:5 &middot; SVG and PNG in brand/linkedin</span></div><div class="tpls">'
         + "".join(tcard(s) for s in group) + "</div>" + WHEN)

page("LinkedIn &middot; Anatomy of a post", f'''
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

# ================================================================ PART 5 in use
MARK["@P5@"] = len(PAGES) + 1
page("In use &middot; Applications", f'''
<h2 class="d2"><span class="g">The brand</span> in use</h2>
<div class="apps">
  <figure class="a1"><img src="{IMG["home"]}" alt="Portfolio home page"><figcaption class="eye">Portfolio &middot; jerichotinimbang.com</figcaption></figure>
  <figure class="a2"><img src="{IMG["case"]}" alt="Case study page"><figcaption class="eye">Case study page</figcaption></figure>
  <figure class="a3"><img src="{IMG["resume"]}" alt="R&eacute;sum&eacute;"><figcaption class="eye">R&eacute;sum&eacute; &middot; one page, plain on purpose</figcaption></figure>
  <figure class="a4"><div class="mail"><img src="{IMG["avatar"]}" alt=""><div><b>Jericho Tinimbang</b><span>Full-stack Marketer</span><span class="g">jerichotinimbang.com &middot; Budapest</span>{sig()}</div></div><figcaption class="eye">Email signature</figcaption></figure>
  <figure class="a5"><div class="avs">{block(cls="bm", bg="#f5f5f5")}{block(cls="bm", bg=INK)}{block("#fff", "bm", BLUE)}<img src="{IMG["avatar"]}" alt=""></div><figcaption class="eye">Avatars and favicon</figcaption></figure>
</div>''')

checks = ["Does it say what I did, in the first person?", "Is every number real, with its source next to it?", "Is concept work labelled as a pitch concept?", "Is the headline two-tone or does it have one serif italic word, not both?",
          "Is most of the layout white or grey, with colour in the minority?", "Are there four elements or fewer, and do they match the topic?", "Is the signature in its place, in the right order, untouched?", "Would I say this sentence out loud to a hiring manager?"]
page("In use &middot; Checklist", f'''
<div class="cols" style="grid-template-columns:1.2fr 1fr;gap:4cqw;flex:1">
  <div class="stack"><h2 class="d2"><span class="g">Before anything</span><br>goes out</h2><div class="checks">''' + "".join(f'<div><i></i><span>{c}</span></div>' for c in checks) + f'''</div></div>
  <div class="stack" style="gap:1.2cqw"><div class="panel files"><span class="eye">What comes with this book</span>
    <p><b>brand/Jericho_Tinimbang_Brand_Book.pdf</b><br>This document.</p>
    <p><b>brand/elements/svg</b> and <b>/png</b><br>232 elements, numbered, vector and transparent PNG.</p>
    <p><b>brand/linkedin/svg</b> and <b>/png</b><br>Nine post templates and the profile banner. The SVGs keep live text: install Instrument Sans and Instrument Serif (both free on Google Fonts) and edit them in Figma or any vector tool.</p>
    <p><b>brand/src</b><br>The Python that draws everything, so the set can grow.</p></div>
    <div class="panel" style="background:{INK};flex:1;display:flex;flex-direction:column;justify-content:flex-end"><h3 class="d2" style="color:#fff"><span style="color:#909090">Brand, web, ads &amp; data.</span><br>One marketer.</h3></div></div>
</div>''')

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
.who { display: inline-flex; align-items: center; gap: .7cqw; } .who b { font-weight: 600; } .who .sig, .lockup .sig { height: .95cqw; width: auto; }
.lockup { display: inline-flex; align-items: center; gap: .8cqw; font-size: 1.2cqw; } .lockup b { font-weight: 600; letter-spacing: -.02em; } .lockup .sig { height: 1.2cqw; }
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
.toc { margin: 3cqw 0 auto; display: grid; } .toc-r { display: grid; grid-template-columns: 1.6cqw 3cqw 16cqw 1fr auto; align-items: center; gap: 1cqw; padding: 1.5cqw 0; border-top: .08cqw solid rgba(0,0,0,.12); font-size: 1.3cqw; }
.toc-r i { width: 1.2cqw; height: 1.2cqw; border-radius: 50%; } .toc-r b { font-weight: 500; color: var(--grey); } .toc-r .t { font-size: 2.3cqw; letter-spacing: -.035em; } .toc-r .n { font-variant-numeric: tabular-nums; }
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
/* identity */
.legend { display: flex; gap: 2cqw; margin-top: auto; font-size: 1.1cqw; font-weight: 500; } .legend span { display: inline-flex; align-items: center; gap: .6cqw; } .legend i { width: 1.5cqw; display: block; } .legend svg { display: block; width: 100%; }
.show { display: flex; align-items: center; justify-content: center; position: relative; } .show .cap { position: absolute; left: 1.4cqw; bottom: 1.1cqw; }
.biglock { display: inline-flex; align-items: center; gap: 1.4cqw; font-size: 2.7cqw; letter-spacing: -.03em; white-space: nowrap; } .biglock b { font-weight: 600; } .biglock .sig { height: 2.4cqw; width: auto; }
.bm { width: 7cqw; height: auto; display: block; } .bm.big { width: 12cqw; }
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
.mk-nav b { color: var(--ink); font-weight: 600; } .mk-nav .sig { height: .9cqw; width: auto; } .mk-card { display: flex; flex-direction: column; justify-content: space-between; gap: 1cqw; } .btn { align-self: flex-start; background: #0075de; color: #fff; border-radius: .9cqw; padding: .7cqw 1.2cqw; font-size: 1cqw; font-weight: 500; }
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


def main():
    (ROOT / "book.html").write_text(
        f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{TITLE}</title>{FONTS}<style>{CSS}</style></head><body>{BODY}</body></html>',
        encoding="utf-8")
    if "--preview" in sys.argv:
        out = Path(sys.argv[sys.argv.index("--preview") + 1])
        out.mkdir(parents=True, exist_ok=True)
        (out / "brand-book.html").write_text(f'<title>{TITLE}</title><meta name="claude:viewport-fit-sides" content="cover">{FONTS}<style>{CSS}</style>{BODY}', encoding="utf-8")
    print(len(PAGES), "pages,", len(ITEMS), "elements,", len(LI), "linkedin files;", round(len(BODY) / 1024), "KB")


if __name__ == "__main__":
    main()
