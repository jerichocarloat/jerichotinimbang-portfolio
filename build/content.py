"""All site copy lives here. Edit, then run: python3 build/build.py

Rules this file follows:
- No invented numbers. Every figure comes from a brand book, a repo, or the earlier portfolio.
- Pitch concepts are labelled as pitch concepts and never described as client results.
"""

EMAIL = "jerichocarloat@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/jerichocarloat"
INSTAGRAM = "https://www.instagram.com/jerichocarlo.at/"
GITHUB = "https://github.com/jerichocarloat"
RESUME = "RESUME_Jericho_Tinimbang_2026.pdf"

HOME_TITLE = "Jericho Tinimbang, Full-stack Marketer"
HOME_DESC = (
    "Full-stack marketer in Budapest. Brand strategy, identity, websites, paid media, CRM and analytics, "
    "with case studies for McMurry & Hughes, Windward, Cerca Talent, Amber Studios, COVER, Maya and 33 Bondi."
)

PAID = ("paid", "Paid work")
PITCH = ("blue", "Pitch concept")

# ---------- home: selected work ----------
WORK = [
    {
        "slug": "mcmurry-hughes", "name": "McMurry &amp; Hughes", "chips": [PAID, "Recruiting", "2026"],
        "blurb": "Brand strategy, a 92-page brand book and a ten-page website for an outside recruiting desk in San Jos&eacute;, Costa Rica.",
        "facts": [("92", "brand book pages"), ("10", "site pages"), ("0", "external dependencies")],
        "img": "mh-site-d0.webp", "alt": "McMurry & Hughes home page", "url": "mcmurry-hughes · home",
    },
    {
        "slug": "windward", "name": "Windward Recruiting", "chips": [PITCH, "Executive search", "2026"],
        "blurb": "A rebrand for a wealth-management search firm: a new mark, eight greys with no accent colour, and a 58-page site.",
        "facts": [("80", "brand book pages"), ("58", "site pages"), ("79", "redirects kept")],
        "img": "windward-site-d0.webp", "alt": "Windward Recruiting home page concept", "url": "windward · home", "dark": True,
    },
    {
        "slug": "cerca-talent", "name": "Cerca Talent", "chips": [PITCH, "Life sciences recruiting", "2026"],
        "blurb": "Keep the recognition, improve the explanation. A rebuilt logo lockup, a plainer voice and a 76-page site.",
        "facts": [("72", "brand book pages"), ("76", "site pages"), ("43", "articles migrated")],
        "img": "cerca-site-d0.webp", "alt": "Cerca Talent home page concept", "url": "cerca talent · home",
    },
    {
        "slug": "amber-studios", "name": "Amber Studios", "chips": [PITCH, "Hospitality", "2026"],
        "blurb": "A direct-booking rebuild for serviced studios in central Budapest, with a new logo and every page pointing at one action.",
        "facts": [("21", "pages"), ("6", "studio pages"), ("73", "photos in 3 sizes")],
        "img": "amber-site-d0.webp", "alt": "Amber Studios home page concept", "url": "amber studios · home",
    },
    {
        "slug": "cover", "name": "COVER", "chips": [PITCH, "B2B software", "2026"],
        "blurb": "Positioning and a German-language site for a publishing-software company, built twice in two design directions.",
        "facts": [("23", "pages"), ("13", "module pages"), ("2", "design directions")],
        "img": "cover-site-d0.webp", "alt": "COVER home page concept", "url": "cover · startseite", "dark": True,
    },
]

# ---------- home: profile grid ----------
GRID_HEAD = "I shoot, design and build things. Marketing uses all of it."
QUOTE = "A campaign of mine never waits on a designer."
DECK = [(27, "Coming Soon, podcast teaser"), (9, "Progress is still progress, type poster"), (30, "Gregory, festival line-up poster"), (17, "Keep smiling, graphic")]
ABOUT = [
    "Photography and film taught me what makes people stop and look. Design taught me to say one thing clearly. Computer engineering taught me to write the query and check whether any of it worked.",
    "That mix is why I can take a brand from a blank page to a working site and a campaign with a number on it, without waiting on anyone.",
]
NOTES = [
    ("pin", "Budapest, Hungary", "Remote or hybrid. Hungarian residence permit to 2030, no sponsorship needed."),
    ("cap", "BSc Computer Engineering", "San Sebastian College Recoletos de Cavite, 2020 to 2024."),
    ("globe", "English and Filipino", "I have worked Sydney hours from Budapest, and Manila hours before that."),
    ("loop", "Six years in", "Four freelancing for shops, brands and a choir, then two in fintech and agency work."),
]

# ---------- home: the full stack (three stair cards) ----------
PILLARS = [
    ("Brand", "work/mh-p41-800.webp", "The McMurry & Hughes mark explained", [
        ("Strategy and positioning", "Research, positioning, messaging and offer structure, written so a team can pick it up and use it.", ["Brand strategy", "Messaging", "Tone of voice"]),
        ("Identity", "Logo systems, colour, type and the brand book that holds them together.", ["Logo systems", "Brand books", "Templates"]),
    ]),
    ("Build", "work/cerca-site-d0-800.webp", "Cerca Talent home page concept", [
        ("Web design and build", "Sites I design and code by hand, or build in Framer, Wix and WordPress when that suits the team.", ["HTML, CSS, JS", "Framer", "Wix", "WordPress"]),
        ("Creative", "Social, campaign and editorial design, photography and short film.", ["Photoshop", "Illustrator", "Canva"]),
    ]),
    ("Grow", "creative/c02.webp", "Maya Business rewards campaign", [
        ("Paid media and CRM", "Google, Meta and TikTok accounts that cost less per lead, and email, push and SMS journeys tested against a control group.", ["Google Ads", "Meta", "TikTok", "CleverTap"]),
        ("Analytics", "I write the SQL and build the cohorts myself, so every result has a method behind it.", ["SQL", "Databricks", "Tableau", "GA4"]),
    ]),
]

# ---------- home: draggable number cards (big, text, source, left, top, tilt, rise) ----------
DCARDS = [
    ("245", "dormant borrowers reactivated, worth about $340K in new lending", "Maya Business", "8%", "10%", -4, 200),
    ("+38%", "more qualified leads while the cost of each one fell 34%", "33 Bondi", "52%", "6%", 5, 160),
    ("33.5K", "member merchant community revived, active merchants up 35%", "Maya Business", "28%", "44%", 3, 180),
    ("292K", "people reached for a gaming retailer with paid media and chat automation", "Freelance", "60%", "50%", -6, 140),
]

# ---------- home: craft rows. Numbers are creatives, names are brand book pages ----------
ROWS = [
    [(15, "Short Break, social post"), (9, "Progress is still progress, type poster"), (12, "New menu, restaurant post"), (17, "Keep smiling, graphic"), (30, "Gregory, festival line-up poster"),
     (14, "Denim sale post"), (26, "New collection, type treatment"), (24, "Do things at your own pace, quote card"), (13, "Pizza offer post"), (32, "Podcast episode cover"), (29, "Coming Soon, launch teaser"), (19, "Dream home, real estate post")],
    [("windward-p30", "Windward: primary lockup"), ("mh-p41", "McMurry & Hughes: the mark"), ("cerca-p25", "Cerca Talent: three rules set the lockup"), ("windward-p44", "Windward: ink, fog and white"),
     ("mh-p47", "McMurry & Hughes: colour"), ("cerca-p33", "Cerca Talent: navy leads, cyan connects"), ("windward-p47", "Windward: two typefaces, one voice"), ("mh-p49", "McMurry & Hughes: Archivo"),
     ("cerca-p36", "Cerca Talent: Manrope"), ("windward-p10", "Windward: shared bearing"), ("mh-p01", "McMurry & Hughes: brand book cover")],
    [(1, "Maya Business, load promo"), (50, "Obodo, Artifax chair"), (7, "Imusicapella, concert poster"), (33, "Maya Business, send money promo"), (8, "Aurore Maison, Strawberry Reverie label"),
     (3, "Game Haven, gaming package ad"), (51, "Obodo, Nino bar stool"), (34, "Maya Business, egg hunt campaign"), (49, "Aurore Maison, product mock-up"), (46, "Imusicapella, auditions poster"), (35, "Maya Business, gaming pins promo"), (52, "Obodo, Sander chair")],
    [(22, "Todo es parte del proceso, gradient poster"), (28, "New track, single artwork"), (16, "Caramel cheesecake, menu post"), (27, "Coming Soon, podcast teaser"), (10, "You are so close, gradient poster"),
     (18, "Did you know, fact post"), (23, "Summer, gradient type"), (31, "Lemon, quote post"), (48, "Aurore Maison, Golden Peach Glow label"), (4, "Digital District, bundle ad"), (2, "Maya Business, rewards promo"), (42, "Effluve Sant&eacute;, product shot")],
]

REEL_SLOTS = ["Reel 01. Waiting for your clip.", "Reel 02. Waiting for your clip.", "Photo set. Waiting for your picks.", "Reel 03. Waiting for your clip."]

# ---------- home: more case studies (name, kind, big number, text, href, card class) ----------
FEATURES = [
    ("Maya Business", "In-house &middot; 2024 to 2025", "&#8369;219M", "About $3.9M in sales value recovered after I traced a failure to a supplier and led the switch. Three more results inside, with the journey and the SQL.", "work-maya.html", "tall"),
    ("33 Bondi", "Agency &middot; 2025 to 2026", "&minus;48%", "Cost per lead for furniture brand Obodo, on the same budget. Three Australian clients inside.", "work-33-bondi.html", ""),
    ("Wise", "Self-initiated teardown", "7M", "of Wise&rsquo;s 19M active customers were sending for the first time. What I would test.", "teardown-wise.html", "fill"),
    ("Figma", "Self-initiated teardown", "15,218", "of Figma&rsquo;s 690,000 paid customers are big enough for a sales call. The rest need a journey, and here are three in priority order.", "teardown-figma.html", "wide"),
]

XP = [
    ("McMurry &amp; Hughes", "Marketing &middot; Remote", "Sep to Nov 2026", "Brand strategy, a 92-page brand book and a ten-page website for an outside recruiting desk."),
    ("33 Bondi", "Marketing and Web Development Specialist &middot; Sydney, remote", "Nov 2025 to Jun 2026", "Paid search and social, conversion work, GA4 and website rebuilds across four client accounts."),
    ("Maya Business", "Campaign Associate, MSME &middot; Manila", "Nov 2024 to Nov 2025", "CRM and lifecycle for small-business customers: SQL segments, CleverTap journeys and incrementality reporting."),
    ("Freelance", "Marketing Specialist &middot; Remote", "2020 to 2024", "Paid media, content and brand identities for Game Haven, Digital District, Nanowires, Effluve Sant&eacute;, Imusicapella and Aurore Maison."),
]
EDU = [
    ("BSc Computer Engineering", "San Sebastian College Recoletos de Cavite. Where the SQL and the systems thinking come from.", "2020 to 2024"),
    ("Languages", "English, professional working proficiency. Filipino, native.", ""),
]
CERTS = [
    ("Google Ads Measurement", "https://skillshop.credential.net/2d74971e-fccb-4d29-8d25-61089ef0d902"),
    ("AI-Powered Performance Ads", "https://skillshop.credential.net/85818ace-adbe-45c5-b1cb-07895b00ed7b"),
    ("Databricks Data Engineering", "https://tinyurl.com/2dusfwnx"),
    ("Databricks Generative AI", "https://tinyurl.com/4tdxukf6"),
    ("SQL (Basic), HackerRank", "https://www.hackerrank.com/certificates/9b72efc66aa5"),
]

PITCH_NOTE = (
    "<b>Pitch concept.</b> I made this to show {who} what their brand could be. It was not commissioned, it is not the company&rsquo;s official material, "
    "and no business results are claimed for it. {extra}"
)

SQL = """<span class="c">-- Quiet but valuable Maya Advance borrowers</span>
<span class="k">WITH</span> last_loan <span class="k">AS</span> (
  <span class="k">SELECT</span> customer_id,
         <span class="k">MAX</span>(loan_date)        <span class="k">AS</span> last_loan_date,
         <span class="k">COUNT</span>(*)              <span class="k">AS</span> lifetime_loans,
         <span class="k">SUM</span>(principal_amount) <span class="k">AS</span> lifetime_gtv,
         <span class="k">AVG</span>(days_past_due)    <span class="k">AS</span> avg_dpd
  <span class="k">FROM</span>  fact_maya_advance_loans
  <span class="k">WHERE</span> status = <span class="s">'PAID'</span>
  <span class="k">GROUP BY</span> customer_id
)
<span class="k">SELECT</span> c.customer_id, c.msisdn, c.email, l.lifetime_gtv,
       <span class="k">DATEDIFF</span>(<span class="k">CURRENT_DATE</span>, l.last_loan_date) <span class="k">AS</span> days_quiet
<span class="k">FROM</span>  last_loan l
<span class="k">JOIN</span>  dim_customer c <span class="k">USING</span> (customer_id)
<span class="k">WHERE</span> <span class="k">DATEDIFF</span>(<span class="k">CURRENT_DATE</span>, l.last_loan_date) <span class="k">BETWEEN</span> <span class="n">90</span> <span class="k">AND</span> <span class="n">365</span>
  <span class="k">AND</span> l.avg_dpd &lt;= <span class="n">7</span>
  <span class="k">AND</span> l.lifetime_loans &gt;= <span class="n">2</span>
  <span class="k">AND</span> c.marketing_consent = <span class="k">TRUE</span>
<span class="k">ORDER BY</span> l.lifetime_gtv <span class="k">DESC</span>;"""


def creative(nums) -> str:
    out = []
    for n, cap in nums:
        out.append(
            f'<button type="button" class="shot sq rv" data-lb="assets/img/creative/c{n:02d}.webp" data-cap="{cap}">'
            f'<img src="assets/img/creative/c{n:02d}.webp" alt="{cap}" width="480" height="480" loading="lazy" decoding="async"></button>'
        )
    return '<div class="grid-3">' + "".join(out) + "</div>"


def result_card(tag, title, big, problem, action, result) -> str:
    return (
        f'<div class="tcard rv"><div class="chips"><span class="chip line">{tag}</span></div>'
        f'<h3>{title}</h3><p class="big">{big}</p>'
        f'<dl><div><dt>Problem</dt><dd>{problem}</dd></div><div><dt>Action</dt><dd>{action}</dd></div><div><dt>Result</dt><dd>{result}</dd></div></dl></div>'
    )


def client_card(name, sector, title, text, nums, href) -> str:
    facts = "".join(f'<div><b class="num">{a}</b><span>{b}</span></div>' for a, b in nums)
    return (
        f'<div class="tcard rv"><div class="chips"><span class="chip line">{sector}</span></div>'
        f'<h3>{name}</h3><p class="big">{title}</p><p>{text}</p>'
        f'<div class="facts-inline">{facts}</div><a class="link" href="{href}" target="_blank" rel="noopener">Visit the live site</a></div>'
    )


CASES = [
    # ------------------------------------------------------------------ McMurry & Hughes
    {
        "slug": "mcmurry-hughes", "name": "McMurry &amp; Hughes",
        "desc": "Brand strategy, a 92-page brand book and a ten-page website for McMurry & Hughes, an outside recruiting desk in San José, Costa Rica.",
        "chips": [PAID, "Recruiting", "Sep to Nov 2026"],
        "h1": ("McMurry &amp; Hughes.", "Show the market before you ask for anything."),
        "lede": "Brand strategy, a 92-page brand book and a ten-page website for an outside recruiting desk in San Jos&eacute;, Costa Rica that hires for companies in Germany, the rest of Europe and North America.",
        "links": [("View the code", "https://github.com/jerichocarloat/mcmurry-hughes")],
        "hero": ("mh-site-d0.webp", "McMurry & Hughes home page", "mcmurry-hughes · home"),
        "meta": [("Role", "Marketing, remote"), ("Scope", "Strategy, verbal and visual identity, website"), ("Type", "Paid engagement"), ("Stack", "Hand-written HTML, CSS and ES modules")],
        "facts": [("92", "pages in the brand book"), ("10", "website pages"), ("8", "logo variants"), ("0", "frameworks, CDNs or trackers")],
        "chapters": [
            {"eyebrow": "The observation", "title": "A shortage is usually <span class=\"g\">a search problem.</span>", "blocks": [
                ("p", "Employers describe a hard role as a talent shortage. Most of the time the people exist. They are working somewhere the search never looked, because every company runs the same city, the same job boards and the same agencies, and the same names come back.",
                 "The whole brand is built on that one observation. There are three markets: the whole market, the part a company searches, and the part it could actually reach and employ. The gap between the last two is where McMurry &amp; Hughes works."),
                ("pull", "A shortlist is not a sample of the market. It is a sample of the search.", "Brand book, page 10"),
                ("gallery", [("mh-p13.webp", "The three markets diagram from the brand book", True)]),
            ]},
            {"eyebrow": "The strategy", "title": "One line, one promise, <span class=\"g\">one action.</span>", "blocks": [
                ("p", "The positioning is short enough to say out loud: <em>we work outside the market our clients already search.</em> The brand line follows from it and is never rewritten, shortened or replaced: <em>The people you&rsquo;re looking for aren&rsquo;t always where you look.</em>",
                 "The promise turns that into an offer. Before any contract, an employer gets a dated one-page view of the market for their role. I structured the whole service as a ladder so each step earns the next one."),
                ("ladder", [
                    ("Cost of an open role.", "A two-minute check on the website."),
                    ("Tell us the role.", "The one action an employer is ever asked to take."),
                    ("Market snapshot.", "One dated page. Free, before you commit."),
                    ("Market map.", "The full count, priced per role."),
                    ("Recruiting.", "Paid on placement."),
                    ("The Desk.", "An ongoing arrangement."),
                ]),
                ("p", "The voice has five named ways to fail (corporate, salesy, technical, casual, aggressive), each with a rewrite. One rule does most of the work: if most of the sentences start with &ldquo;we&rdquo;, the piece is about us and it gets rewritten."),
            ]},
            {"eyebrow": "The identity", "title": "A mark shaped like <span class=\"g\">a document.</span>", "blocks": [
                ("p", "The symbol is a 24 by 16 unit frame. The dark field is the market already in view. The open field is the market beyond it. The single red square is one person outside the search. Nothing in it is decoration, and it works at favicon size."),
                ("gallery", [("mh-p41.webp", "The mark and what each part means"), ("mh-p43.webp", "Eight logo variants and where each is used")]),
                ("swatches", [("Paper", "#FCFCFA", "#0E0F12"), ("Bone", "#F1F1EE", "#0E0F12"), ("Field", "#E4E4E0", "#0E0F12"), ("Grey", "#9A9A96", "#0E0F12"), ("Ink", "#0E0F12", "#FCFCFA"), ("Vermilion", "#D33A1A", "#FCFCFA")]),
                ("p", "Colour carries meaning. Grey is a measurement, never a material. Vermilion means a person outside the search and nothing else, ever. Two type families do the rest: Archivo for everything that is read, IBM Plex Mono for everything that is counted."),
                ("gallery", [("mh-p47.webp", "Colour page from the brand book"), ("mh-p49.webp", "Archivo type specimen"), ("mh-p51.webp", "Type system in use"), ("mh-p56.webp", "The four graphic devices")]),
            ]},
            {"eyebrow": "The website", "title": "Ten pages, <span class=\"g\">no dependencies.</span>", "blocks": [
                ("p", "I designed and built the site as static HTML, CSS and ES modules. There is no framework, bundler, CDN, analytics script or cookie, and the fonts are self-hosted.",
                 "The home page makes the argument in motion. The frame opens zoomed in on the searched market, then pulls back as you scroll until the whole market is in view."),
                ("ul", [
                    "A cost-of-an-open-role calculator asks five questions and returns one of four readings. Two of them tell the employer the problem is not the search and send them elsewhere.",
                    "The calculator passes its answers to the enquiry form, so nobody types the role twice.",
                    "Talent profiles and roles are shown without names and labelled as examples until real, cleared ones exist.",
                    "The market map is keyboard-operable, the site respects reduced-motion settings, and it works with JavaScript switched off.",
                ]),
                ("gallery", [("mh-site-d1.webp", "The problem section: no company sees the whole market", True), ("mh-site-x1.webp", "Cost of an open role calculator"), ("mh-site-x2.webp", "Evidence page with an example market map"), ("mh-p59.webp", "Home page template in the brand book"), ("mh-p60.webp", "The pull-back section specified")]),
                ("phone", "mh-site-m0.webp", "McMurry & Hughes home page on a phone"),
            ]},
            {"eyebrow": "In the world", "title": "The same idea <span class=\"g\">on every surface.</span>", "blocks": [
                ("p", "The book ends with the brand applied: proposal and market map documents, a candidate summary, client notes, eight presentation masters, LinkedIn templates, stationery and signage. A recruiter can open any of them and stay inside the system without asking me."),
                ("gallery", [("mh-p85.webp", "Conference wall and interview room elevations", True), ("mh-p01.webp", "Brand book cover", True)]),
                ("note", "<b>What is left out on purpose.</b> Client names, time-to-hire figures and anything the owner has not confirmed do not appear here. Example profiles, roles and market maps on the site are labelled as examples."),
            ]},
        ],
    },
    # ------------------------------------------------------------------ Windward
    {
        "slug": "windward", "name": "Windward Recruiting",
        "desc": "Pitch concept: brand strategy, an 80-page brand book and a 58-page website for Windward Recruiting, an executive search firm in wealth management.",
        "chips": [PITCH, "Executive search", "2026"],
        "h1": ("Windward Recruiting.", "Same firm. A new way to show it."),
        "lede": "A pitch concept: brand strategy, an 80-page brand book and a 58-page website for an executive search firm that places senior people in wealth management and financial services.",
        "links": [("View the code", "https://github.com/jerichocarloat/windward-website")],
        "hero": ("windward-site-d0.webp", "Windward Recruiting home page concept", "windward · home", True),
        "meta": [("Role", "Strategy, identity, website"), ("Scope", "Brand book Edition 02 and full site"), ("Type", "Pitch concept"), ("Stack", "Static HTML generated with Python")],
        "facts": [("80", "pages in the brand book"), ("58", "website pages"), ("8", "colours, none of them an accent"), ("30", "icons on one grid")],
        "chapters": [
            {"eyebrow": "The problem", "title": "The people worth hiring <span class=\"g\">are rarely looking.</span>", "blocks": [
                ("p", "Windward finds advisors, planners and leaders for firms that look after other people&rsquo;s money. The people who can do those jobs well are rarely looking, and a job advert does not reach them. The firm&rsquo;s real asset is that it spends its days in conversation with the industry.",
                 "Its identity did not say that. A rope-knot logo, a navy and orange palette and Tahoma looked like any recruiter. The business did not need to change. The way it showed up did."),
                ("gallery", [("windward-p05.webp", "Kept, changed, gained: what the new edition does", True)]),
            ]},
            {"eyebrow": "The idea", "title": "Shared <span class=\"g\">bearing.</span>", "blocks": [
                ("pull", "A good placement happens when a firm and a person discover they are heading the same way.", "Brand book, page 10"),
                ("p", "That is the brand idea. To sail windward is to hold the advantage of position, so sailing is used as an idea and never as decoration: no boats, ropes, anchors or compass roses.",
                 "The tagline, <em>The right talent moves business forward</em>, grows out of the firm&rsquo;s long-standing line &ldquo;Moving You Forward&rdquo;, so nothing familiar is thrown away. Each audience gets its own line: <em>Hire with the whole market in view</em> for firms, <em>Find a role worth moving for</em> for professionals."),
                ("p", "The voice is a well-connected colleague, not a salesperson. The test I wrote for every sentence: if fifty recruiting firms could say it, Windward should not."),
                ("gallery", [("windward-p10.webp", "The brand idea: shared bearing"), ("windward-p13.webp", "Positioning statement")]),
            ]},
            {"eyebrow": "The identity", "title": "Two Vs cross <span class=\"g\">to make one W.</span>", "blocks": [
                ("p", "One V stands for the firm and one for the person. Neither leads. Where they cross, an open diamond appears: the bearing point. The symbol sits on a 49 by 40 unit grid with every arm at 73 degrees, and it only ever appears in black or white."),
                ("gallery", [("windward-p30.webp", "Primary lockup"), ("windward-p34.webp", "Construction grid")]),
                ("swatches", [("Ink", "#0B0C0E", "#fff"), ("Graphite", "#17191C", "#fff"), ("Slate", "#5F6366", "#fff"), ("Steel", "#8E9295", "#0B0C0E"), ("Mist", "#A3A7AA", "#0B0C0E"), ("Haze", "#D9DADA", "#0B0C0E"), ("Fog", "#F1F1F0", "#0B0C0E"), ("White", "#FFFFFF", "#0B0C0E")]),
                ("p", "There is no accent colour. Eight values from ink to white keep the page calm, and the colour comes from photographs of people, all put through one film grade. Geist sets headlines and numbers, Switzer sets everything you read."),
                ("gallery", [("windward-p44.webp", "Ink, fog and white: the palette"), ("windward-p47.webp", "Two typefaces, one voice")]),
            ]},
            {"eyebrow": "The website", "title": "58 pages <span class=\"g\">and nothing lost.</span>", "blocks": [
                ("p", "The site has two clear doors, one for firms and one for professionals, and every page ends on one next step. I generated it as static HTML with a small Python build, one stylesheet and one script with no dependencies."),
                ("ul", [
                    "25 role pages and 22 articles, with filters and a client-side search across the whole site.",
                    "79 redirects from the old addresses, so no existing link breaks.",
                    "Structured data for the agency, every job posting and every article.",
                    "Self-hosted fonts, lazy-loaded images, a skip link and reduced-motion support.",
                ]),
                ("gallery", [("windward-site-d1.webp", "Two doors: firms and professionals"), ("windward-site-x1.webp", "Employers page"), ("windward-site-d2.webp", "Open roles list"), ("windward-p65.webp", "Home page specified in the brand book")]),
                ("gallery", [("windward-p67.webp", "Designed for the phone first", True), ("windward-p01.webp", "Brand book cover", True)]),
                ("note", PITCH_NOTE.format(who="Windward Recruiting", extra="Photography in the concept is stock, and the firm&rsquo;s facts come from its public site.")),
            ]},
        ],
    },
    # ------------------------------------------------------------------ Cerca
    {
        "slug": "cerca-talent", "name": "Cerca Talent",
        "desc": "Pitch concept: brand strategy, a 72-page brand book, a rebuilt logo lockup and a 76-page website for Cerca Talent, a life sciences recruiter.",
        "chips": [PITCH, "Life sciences recruiting", "2026"],
        "h1": ("Cerca Talent.", "Keep the recognition. Improve the explanation."),
        "lede": "A pitch concept: brand strategy, a 72-page brand book, a rebuilt logo lockup and a 76-page website for a specialist recruiter in life sciences, diagnostics and health technology.",
        "links": [("View the code", "https://github.com/jerichocarloat/cerca-talent-website")],
        "hero": ("cerca-site-d0.webp", "Cerca Talent home page concept", "cerca talent · home"),
        "meta": [("Role", "Strategy, identity, website"), ("Scope", "Brand book Edition 01 and full site"), ("Type", "Pitch concept"), ("Stack", "Hand-written HTML, one stylesheet, 107 lines of JS")],
        "facts": [("72", "pages in the brand book"), ("76", "website pages"), ("121", "old addresses redirected"), ("16.2:1", "logo contrast, up from 2.53:1")],
        "chapters": [
            {"eyebrow": "The problem", "title": "The presentation lagged <span class=\"g\">behind the offer.</span>", "blocks": [
                ("p", "Cerca already recruits for a sharp niche. Its site named the sectors, then buried them under broad talent-and-growth language. I reviewed the public messaging of three peers and found the same pattern everywhere: expertise is expected, so nobody makes theirs tangible.",
                 "I wrote the brief as four frictions a reader actually feels, each paired with the change that removes it."),
                ("gallery", [("cerca-p07.webp", "Four frictions and the standard that replaces each", True), ("cerca-p06.webp", "Previous public site beside the prototype", True)]),
            ]},
            {"eyebrow": "The strategy", "title": "Specialist recruitment, <span class=\"g\">clearly explained.</span>", "blocks": [
                ("p", "That is the whole positioning. It rests on three pillars: specific work, named people, clear decisions. The headline, <em>Let&rsquo;s get this hire right</em>, is written as a hiring goal and never as a guarantee."),
                ("pull", "Expertise is expected. Make yours tangible.", "Brand book, page 9"),
                ("p", "The voice is a knowledgeable recruiter you can speak to: clear, personal, informed, grounded. The book lists the swaps, such as &ldquo;talent acquisition solutions&rdquo; becoming &ldquo;recruiting&rdquo; or &ldquo;help with hiring&rdquo;, and gives one rule for every button: name the next step."),
                ("gallery", [("cerca-p10.webp", "Positioning and its three pillars", True)]),
            ]},
            {"eyebrow": "The identity", "title": "Same symbol. <span class=\"g\">A lockup that holds together.</span>", "blocks": [
                ("p", "I kept what people recognise: the three cyan nodes around a hub, and the name. I rebuilt the symbol on a 40-unit grid and set the name on one line in navy. The old cyan lettering read at 2.53:1 on white. The new navy reads at 16.2:1.",
                 "Three rules set the lockup so nothing is placed by eye: the symbol is twice the cap height, it centres on the capitals, and the gap is three quarters of the disk radius."),
                ("gallery", [("cerca-p23.webp", "Previous logo beside the new lockup"), ("cerca-p25.webp", "Three rules set the lockup"), ("cerca-p30.webp", "Stacked, symbol and app icon"), ("cerca-p32.webp", "Icon family with a Cerca cue")]),
                ("swatches", [("Cerca navy", "#0B2236", "#fff"), ("Brand cyan", "#00AEEF", "#0B2236"), ("Working blue", "#007AB8", "#fff"), ("Steel", "#7D8B97", "#fff"), ("Photo navy", "#082D4D", "#fff"), ("Paper", "#F1F5F8", "#0B2236"), ("Pale blue", "#EDF5FC", "#0B2236")]),
                ("p", "Navy leads and cyan connects. Cyan is never used for text because it fails contrast, so a darker working blue handles links. One typeface, Manrope, in four weights with a job for each."),
                ("gallery", [("cerca-p33.webp", "Navy leads, cyan connects"), ("cerca-p36.webp", "Manrope gives the system one voice")]),
            ]},
            {"eyebrow": "The website", "title": "76 pages, <span class=\"g\">two clear routes.</span>", "blocks": [
                ("p", "Employers get one action, &ldquo;Get help hiring&rdquo;. Candidates get their own route to open roles. Every section answers one question."),
                ("ul", [
                    "43 articles brought across into a searchable Science Hub with five category filters.",
                    "121 redirects so every legacy address still lands somewhere useful.",
                    "Eight industry pages, six function pages and eight downloadable guides with real covers.",
                    "Hero copy checked at 1440, 390 and 320 pixels wide, with a skip link, visible focus and reduced-motion handling.",
                ]),
                ("gallery", [("cerca-site-d1.webp", "Industries section: speak with someone who knows your field"), ("cerca-site-x1.webp", "Life sciences industry page"), ("cerca-p57.webp", "LinkedIn banners"), ("cerca-p62.webp", "Social post formats")]),
                ("gallery", [("cerca-p01.webp", "Brand book cover", True)]),
                ("note", PITCH_NOTE.format(who="Cerca Talent", extra="The book itself says commercial improvement should be measured after rollout. Imagery in the concept is illustrative.")),
            ]},
        ],
    },
    # ------------------------------------------------------------------ Amber
    {
        "slug": "amber-studios", "name": "Amber Studios",
        "desc": "Pitch concept: a 21-page direct-booking website and a new logo for Amber Studios, serviced studios in central Budapest.",
        "chips": [PITCH, "Hospitality", "2026"],
        "h1": ("Amber Studios.", "Every page points at one button."),
        "lede": "A pitch concept: a full rebuild of the Amber Studios website, with a new logo and 21 static pages, for self-catering studios at two addresses in Budapest&rsquo;s 5th district.",
        "links": [("Open the live preview", "https://jerichocarloat.github.io/amber-studios-website/"), ("View the code", "https://github.com/jerichocarloat/amber-studios-website")],
        "hero": ("amber-site-d0.webp", "Amber Studios home page concept", "amber studios · home"),
        "meta": [("Role", "Strategy, logo, website"), ("Scope", "Full site rebuild"), ("Type", "Pitch concept"), ("Stack", "Static HTML from a Node build script")],
        "facts": [("21", "pages"), ("12", "Book now prompts on the home page"), ("25", "guest questions answered"), ("73", "photos, each in 3 sizes")],
        "chapters": [
            {"eyebrow": "The strategy", "title": "Book direct, <span class=\"g\">and say why.</span>", "blocks": [
                ("p", "Amber Studios runs self-catering studios on Veres P&aacute;ln&eacute; utca: Gardenview at number 26 and Terrace at number 7, a hundred metres apart. A guest can book on any travel site. The business earns more, and the guest pays less, when they book direct.",
                 "So the site has one job. Every page leads to the booking engine, and studio cards link straight to the right property inside it. Two reasons to book here repeat across the site: direct booking is 25% cheaper than other websites, and guest questions are answered around the clock."),
                ("gallery", [("amber-site-x1.webp", "Gardenview property page"), ("amber-site-x3.webp", "Three studio categories at both locations")]),
            ]},
            {"eyebrow": "The identity", "title": "An arch <span class=\"g\">around the amber.</span>", "blocks": [
                ("p", "The new mark is an arch, for the vaulted doorways of the street, holding a circle, for the amber. It runs from a light to a deep amber and has a single-colour version for small sizes. The wordmark and the site are set in Figtree, and one amber accent does all the pointing."),
                ("swatches", [("Amber light", "#F2A93B", "#1e1e1e"), ("Amber", "#DE8926", "#1e1e1e"), ("Amber deep", "#C9731A", "#fff"), ("Dark", "#1E1E1E", "#fff"), ("White", "#FFFFFF", "#1e1e1e")]),
            ]},
            {"eyebrow": "The website", "title": "21 pages, <span class=\"g\">one content file.</span>", "blocks": [
                ("p", "All copy lives in one content file and a small Node script writes the pages, so the owner can change a price without touching a template. The text comes from the existing Amber Studios site. I restructured it rather than rewriting what guests already know."),
                ("ul", [
                    "Six studio pages covering three studio types at two properties, plus services, restaurants, attractions and a 25-question FAQ.",
                    "The integrations the business already relies on are kept: the booking engine, the reviews widget, the chat reception and airport transfers.",
                    "Word-by-word heading reveals, count-up numbers and a slow image ticker, all switched off for visitors who prefer reduced motion.",
                    "Every photo is served at 600, 1000 or 1600 pixels depending on the screen.",
                ]),
                ("gallery", [("amber-site-d1.webp", "Services ticker and gallery heading"), ("amber-site-x2.webp", "Large studio page with booking panel")]),
                ("phone", "amber-site-m0.webp", "Amber Studios home page on a phone"),
                ("note", PITCH_NOTE.format(who="Amber Studios", extra="The copy and photographs belong to Amber Studios. The layout follows a Framer template I used as the visual and motion reference.")),
            ]},
        ],
    },
    # ------------------------------------------------------------------ COVER
    {
        "slug": "cover", "name": "COVER",
        "desc": "Pitch concept: positioning, messaging and a 23-page German-language website for COVER, a publishing-software company, built in two design directions.",
        "chips": [PITCH, "B2B software", "2026"],
        "h1": ("COVER.", "Less administration. More publishing."),
        "lede": "A pitch concept in German for a company that sells ERP, CRM and e-commerce software to publishers, plus the service teams that run it. Positioning, messaging and a 23-page site, built twice.",
        "links": [("Open the first direction", "https://jerichocarloat.github.io/cover-website-demo"), ("View the code", "https://github.com/jerichocarloat/cover-demo-website-v2")],
        "hero": ("cover-site-d0.webp", "COVER home page concept, second direction", "cover · startseite", True),
        "meta": [("Role", "Strategy, messaging, website"), ("Scope", "Full site in two directions"), ("Type", "Pitch concept"), ("Stack", "Next.js, then Vite, TypeScript and GSAP")],
        "facts": [("23", "pages in each version"), ("13", "ERP module pages"), ("2", "design directions"), ("22", "routes checked by a QA script")],
        "chapters": [
            {"eyebrow": "The strategy", "title": "Software <span class=\"g\">and the people who run it.</span>", "blocks": [
                ("p", "COVER sells publishing software. It also has service teams who do the customer service, accounting and marketing work for publishers. Most competitors only sell the software. That difference is the position.",
                 "I wrote the message around it: <em>one partner for the software and the work behind it</em>. A four-row table on the home page sets &ldquo;software only&rdquo; against &ldquo;software plus expert support&rdquo; so a buyer sees the choice in a few seconds."),
                ("pull", "Start with the workflow, not the module list.", "Key message, translated from the German"),
                ("gallery", [("cover-site-x1.webp", "Software page: publishers work differently, so should your software"), ("cover-site-x2.webp", "Services page")]),
            ]},
            {"eyebrow": "The path", "title": "Two questions <span class=\"g\">to a first proposal.</span>", "blocks": [
                ("p", "Thirteen ERP modules is a lot to ask a visitor to read. So the second direction adds a finder. Pick what you publish from five types, pick where you want to start from six options, and the site suggests up to four pages and opens the contact form with the topic already chosen."),
                ("gallery", [("cover-site-x3.webp", "The finder: what do you publish, where do you want to start", True), ("cover-site-d2.webp", "Service cards that expand on hover", True)]),
            ]},
            {"eyebrow": "The website", "title": "Built twice, <span class=\"g\">on purpose.</span>", "blocks": [
                ("p", "The first direction is a Next.js static export. A script checks all 22 routes for a single H1, the right language tag, a canonical address and working links before anything is published.",
                 "The second keeps the content and structure and changes the feel: a full-bleed hero, a large headline with one coloured accent, pill buttons and bigger customer quotes. It is built with Vite, TypeScript and GSAP."),
                ("ul", [
                    "Navigation is four items in both versions: Software, Services, About, Contact.",
                    "Every module has its own page, grouped into four areas.",
                    "Motion switches off for visitors who prefer reduced motion, and all content is visible without JavaScript.",
                ]),
                ("phone", "cover-site-m0.webp", "COVER home page on a phone"),
                ("note", PITCH_NOTE.format(who="COVER", extra="Both versions are marked as presentation concepts and hidden from search engines. The COVER logo and customer logos belong to their owners.")),
            ]},
        ],
    },
    # ------------------------------------------------------------------ Maya
    {
        "slug": "maya", "name": "Maya Business",
        "desc": "Four CRM and growth results at Maya Business: 245 dormant borrowers reactivated, ₱219M in sales value recovered, a 33,500-member community revived and ₱467M in transactions.",
        "chips": [("paid", "In-house"), "Fintech", "Nov 2024 to Nov 2025"],
        "h1": ("Maya Business.", "Four problems in the data, four numbers that moved."),
        "lede": "Maya is a fintech app used by millions of small businesses across the Philippines. I ran nationwide campaigns there as Campaign Associate for the MSME segment.",
        "links": [],
        "hero": None,
        "meta": [("Role", "Campaign Associate, MSME"), ("Scope", "CRM, lifecycle, campaigns, reporting"), ("Type", "In-house, Manila"), ("Stack", "SQL, Databricks, CleverTap, Tableau")],
        "facts": [("&#8369;219M", "sales value recovered, about $3.9M"), ("245", "dormant borrowers reactivated"), ("&#8369;467M", "driven by one tiered reward"), ("33.5K", "member community revived")],
        "chapters": [
            {"eyebrow": "Win-back", "title": "The customers <span class=\"g\">everyone had forgotten.</span>", "blocks": [
                ("p", "Borrowers with perfect repayment records had gone silent for months. They had not churned and nobody was contacting them. I pulled the cohort in SQL myself, then built a four-message CleverTap journey around a capped 30% cashback, with a control group left untouched so the result would be honest.",
                 "245 came back and borrowed again, worth &#8369;19.18M in loans and &#8369;1.26M in fees."),
                ("ladder", [
                    ("Entry.", "Quiet for 90 days or more, paid on time, two or more past loans, consented."),
                    ("Day 0, in-app and push.", "Your 30% cashback is waiting."),
                    ("Day 3, SMS.", "A short nudge with a real deadline."),
                    ("Day 7, email.", "Proof, plus exactly how to claim it."),
                    ("Converts.", "Takes a loan and exits into the retention track."),
                ]),
                ("p", "No action by day 14 means one final offer, then suppression. Respecting the inbox is part of the job. This is the query that found them:"),
                ("code", SQL),
            ]},
            {"eyebrow": "Diagnosis", "title": "When the leak is not marketing, <span class=\"g\">say so.</span>", "blocks": [
                ("raw", '<div class="grid-2">' + result_card("Diagnosis &middot; Cross-functional", "An &#8369;82M loss became &#8369;219M", "once the supply behind the shop actually worked.",
                    "Products kept failing to load and payments dropped out. Maya Shop was quietly losing sales value and merchant trust.",
                    "Traced it with Product and Engineering to the supplier rather than the app, built the case for a switch, then led the migration with no downtime.",
                    "&#8369;219M in sales value, about $3.9M, with 98% of products staying live.")
                 + result_card("Engagement &middot; Retention", "A quiet community of 33,500", "Entering only counted if you sold something.",
                    "Between promos the merchant group went silent and sales value dipped with it. Posting more would not have fixed it.",
                    "Ran weekly games where the only way to enter was to make a real transaction, so engagement paid for itself.",
                    "35% more merchants selling, 27% more sales value, and 250 to 300 entries a week with no extra spend.")
                 + "</div>"),
            ]},
            {"eyebrow": "Habit", "title": "Turning a one-off <span class=\"g\">into a routine.</span>", "blocks": [
                ("p", "Top-ups and bill payments had flattened. Merchants tried the feature once and forgot it. I built a tiered reward of an extra &#8369;12 and modelled the margin with Finance so growth never cost more than it returned. It drove &#8369;467M in sales value, up 28%, with a third more merchants transacting regularly."),
                ("raw", creative([(2, "Maya Business rewards promo"), (1, "Maya Business load promo"), (33, "Maya Business send money promo"), (34, "Maya Business egg hunt campaign"), (35, "Maya Business gaming pins promo"), (36, "Sales value by month, rebuilt from internal reporting")])),
                ("note", "<b>Confidentiality.</b> Journey structures and charts are rebuilt from internal reporting. The figures are unchanged."),
            ]},
        ],
    },
    # ------------------------------------------------------------------ 33 Bondi
    {
        "slug": "33-bondi", "name": "33 Bondi",
        "desc": "Paid media, conversion and website work for three Australian clients at 33 Bondi: 38% more leads, 34% lower cost per lead, and a 48% cut in cost per lead for Obodo.",
        "chips": [("paid", "Agency"), "Paid media and web", "Nov 2025 to Jun 2026"],
        "h1": ("33 Bondi.", "Same budget, working harder."),
        "lede": "33 Bondi is a technology consultancy in Sydney. I ran marketing and websites for their Australian clients, remotely from Budapest: paid search and social, conversion work, GA4 and site rebuilds across four accounts.",
        "links": [],
        "hero": None,
        "meta": [("Role", "Marketing and Web Development Specialist"), ("Scope", "Paid media, CRO, analytics, web"), ("Type", "Agency, remote to Sydney"), ("Stack", "Google Ads, Performance Max, Meta, GA4, Wix")],
        "facts": [("+38%", "qualified leads per month"), ("&minus;34%", "cost per lead"), ("&minus;48%", "cost per lead for Obodo"), ("$16K", "monthly budget restructured")],
        "chapters": [
            {"eyebrow": "The numbers", "title": "What changed, <span class=\"g\">before and after.</span>", "blocks": [
                ("bars", [("Leads per month", "104", "144", 72, 100), ("Cost per lead", "$168", "$111", 100, 66), ("Cost per lead, furniture client", "$436", "$227", 100, 52)]),
                ("p", "None of this came from a bigger budget. It came from moving the same money behind the keywords and audiences that were already converting, then fixing the pages the clicks landed on."),
            ]},
            {"eyebrow": "The clients", "title": "Three accounts, <span class=\"g\">three live sites.</span>", "blocks": [
                ("raw", '<div class="stack" style="--s:var(--gap)">'
                 + client_card("Wollongong Granny Flats", "Home building", "A third cheaper, every single lead.",
                    "I rebuilt Search and Performance Max around the keywords that actually convert, moved the $16K monthly budget behind them, fixed the site layout, and pushed a blog across YouTube, Facebook, Instagram and email.",
                    [("+38%", "more leads"), ("&minus;34%", "cost per lead"), ("&minus;36%", "PMax cost")], "https://www.wollongonggrannyflats.com.au")
                 + client_card("Obodo", "Furniture", "More enquiries at nearly half the cost.",
                    "Rebuilt the Google Ads account around high-value trade buyers, then layered Facebook, Instagram and email behind it.",
                    [("+80%", "conversions"), ("&minus;48%", "cost per lead")], "https://obodo.com.au")
                 + client_card("D4 Bioventures", "Life sciences", "A site serious enough for the science.",
                    "This firm turns medical research into funded companies, and the website did not say so. I rebuilt it in Wix around their four focus areas, with content aimed at universities and founders.",
                    [("4", "focus areas"), ("Wix", "rebuild")], "https://d4bioventures.com")
                 + "</div>"),
                ("raw", creative([(50, "Obodo, Artifax chair"), (51, "Obodo, Nino bar stool"), (52, "Obodo, Sander chair")])),
            ]},
        ],
    },
]
