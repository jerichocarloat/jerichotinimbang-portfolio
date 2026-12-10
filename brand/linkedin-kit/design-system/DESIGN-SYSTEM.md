# LinkedIn design system

The rules behind the nine templates in `assets/reference/`. `tools/render.py` applies all of this for you. Read it so your choices of ground, accent and elements are intentional, and so you can spot a slide that is off.

## 1. Principles

1. **One idea, read in two seconds.** A post is seen at about a third of its size on a phone. One headline, one supporting line, a lot of room.
2. **Type does the work.** Big Instrument Sans, tight tracking, one word in Instrument Serif Italic. Elements support the line, they never replace it.
3. **Flat and bright.** Solid colour grounds, flat shapes, rounded corners. No gradients, shadows, outlines, textures, photos or 3D.
4. **Same frame every time.** The signature is top left, the label top right, the site bottom left. People should know it is his before they read a word.
5. **Colour means something.** Red is brand, blue is web, green is ads, violet is data. Use the colour that matches the subject when there is one.

## 2. Canvas

| | |
|---|---|
| Post and carousel page | 1080 x 1350 px, portrait 4:5 |
| Side margins | 72 px. Content width 936 px |
| Header baseline | y = 84 |
| Footer baseline | y = 1284 |
| Content zone | y = 150 to 1230 |
| Profile banner | 1584 x 396 px. Left third stays empty for the profile photo |

Left-align everything. Nothing is centred except text inside pills, discs and buttons.

## 3. The frame

Every slide carries the same header and footer.

- **Signature, top left.** Four shapes in order: circle, square, triangle, quarter circle, each 22 px with 7 px gaps, then "Jericho Tinimbang" in Instrument Sans 600, 30 px. Shapes are red, blue, green, violet on paper, panel and ink. On a coloured ground they are one colour: white on blue, red and violet, ink on green, yellow and the tints.
- **Label, top right.** 26 px, muted. Says what the slide is: "Full-stack marketer" by default, "Case study", "Teardown", "Update", "Thanks for reading", or "2 / 6" inside a carousel.
- **Site, bottom left.** "jerichotinimbang.com", 26 px, muted.
- **Cue, bottom right, optional.** 26 px, weight 500: "Swipe" with an arrow, "Save this for later", "Message me" with an arrow.

Never move, resize, recolour or remove the signature. Never add a second logo.

## 4. Colour

### Palette

| Name | Hex | Meaning |
|---|---|---|
| Red | `#ff0033` | Brand |
| Blue | `#0449ff` | Web |
| Green | `#1fbf5f` | Ads |
| Violet | `#8a56ff` | Data |
| Yellow | `#ffc233` | Support: highlights, pills, end card |
| Orange | `#ff7a00` | Support, in elements |
| Pink | `#ff7ab8` | Support, in elements |
| Sky | `#35c2ff` | Support, in elements |
| Ink | `#1a1a1a` | Text, dark ground |
| Paper | `#ffffff` | Light ground, text on colour |
| Panel | `#f5f5f5` | Soft ground, cards |
| Copy | `#4d4d4d` | Body text on light grounds |
| Grey | `#808080` | Labels, muted headline words |

### Grounds

A ground is the slide's background with its matching text colours. Pick one by name in the spec (`"ground": "blue"`).

| Ground | Background | Text | Muted | Signature | Default accent | Use for |
|---|---|---|---|---|---|---|
| `paper` | `#ffffff` | Ink | Grey | four colours | red | Statements, carousel slides, before/after |
| `panel` | `#f5f5f5` | Ink | Grey | four colours | violet | Lists (cards are white) |
| `ink` | `#1a1a1a` | Paper | `#909090` | four colours | yellow | Carousel covers, serious results |
| `blue` | `#0449ff` | Paper | `#b9c8ff` | white | yellow | Results, web topics |
| `red` | `#ff0033` | Paper | `#ffc2cc` | white | yellow | Brand topics. Use rarely, it is loud |
| `violet` | `#8a56ff` | Paper | `#e3d6ff` | white | yellow | Data topics |
| `green` | `#1fbf5f` | Ink | `#0b5c2b` | ink | paper | Announcements, ads topics |
| `yellow` | `#ffc233` | Ink | `#6b5200` | ink | red | End cards |
| `tint-violet` | `#e6dcff` | Ink | `#6f55b5` | ink | violet | Beliefs |
| `tint-blue` | `#d6e0ff` | Ink | `#3f5cc0` | ink | blue | Beliefs, quiet slides |
| `tint-green` | `#d3f4e0` | Ink | `#1f7a45` | ink | blue | Beliefs, quiet slides |
| `tint-red` | `#ffd6de` | Ink | `#b3324d` | ink | red | Beliefs, quiet slides |
| `tint-yellow` | `#fff0c7` | Ink | `#7a5f00` | ink | red | Beliefs, quiet slides |

Rules:

- One ground per slide. Inside a carousel: cover on `ink`, inside slides on `paper`, end card on `yellow`.
- Text on blue, red and violet is white. Text on green, yellow and the tints is ink. Never white text on green or yellow.
- The accent colour must not be the ground colour, and must stand out from it. Red on paper, yellow on ink or blue, paper on green.
- Across a week, do not post the same ground twice in a row. The feed should look like a set, not a repeat.
- In a carousel, the number disc on inside slides cycles red, blue, green, violet (`"accent": "red"` and so on).

## 5. Type

Two families. Instrument Sans for everything, Instrument Serif Italic for the accent and for beliefs. Both are in `assets/fonts/`.

| Role | Face | Size (px) | Weight | Tracking | Line height |
|---|---|---|---|---|---|
| Statement headline | Sans | 132, down to 96 | 400 | -4% | 1.02 |
| Big figure | Sans | 400, down to 200 | 500 | -6% | 1 |
| Figure statement | Sans | 76, down to 60 | 400 | -4% | 1.1 |
| List headline | Sans | 96, down to 72 | 400 | -4% | 1.04 |
| Cover headline | Sans | 104, down to 80 | 400 | -4% | 1.06 |
| Slide headline | Sans | 112, down to 88 | 400 | -4% | 1.04 |
| End card | Sans | 140, down to 96 | 400 | -4% | 1.02 |
| Announcement | Sans | 190, down to 112 | 400 | -5% | 0.98 |
| Belief | Serif Italic | 116, down to 84 | 400 | -2% | 1.05 |
| Before / after text | Sans | 56, down to 44 | 400 | -4% | 1.14 |
| Row title | Sans | 50, down to 38 | 500 | -3% | 1 |
| Body | Sans | 38 to 40 | 400 | -2% | 1.35 |
| Row text | Sans | 30 | 400 | -1% | 1.28 |
| Pill, label, footer | Sans | 25 to 28 | 500 to 600 | -1% | 1 |

Rules:

- Headlines are weight 400, never bold. Size makes the hierarchy, not weight.
- **The serif accent.** One word or short phrase per headline, in Instrument Serif Italic at the headline's size, in the accent colour. Mark it with asterisks in the spec: `fail in the *hand-off*.` The full stop after it stays in sans. One accent per slide.
- **Muted words.** Part of a headline can sit in the muted colour to set up the rest: a client name above a headline, the question above the ask. Mark with tildes: `~Hiring a marketer?~`.
- Sizes step down automatically when copy is long, within the range above. Below the range the renderer refuses the copy. Cut words.
- Nothing on a slide is smaller than 25 px. Body text is never smaller than 30 px.
- No all caps, no underline, no bold inside sentences, no centred paragraphs, no justified text.
- Sentence case everywhere. Headlines that are sentences end with a full stop.

## 6. Components

| Component | Spec |
|---|---|
| Pill (tag, source, before/after label) | Height 50 to 64 px, fully rounded, flat fill, text 25 to 28 px weight 600, centred. Yellow on colour and paper, green for "Paid work", grey for "Before" |
| Number disc | Circle 108 px (lists) or 156 px (slides), flat brand colour, number in weight 600. White number, except ink on green |
| Card | Rounded rectangle, radius 36 to 40 px, full content width. White on panel, panel on paper. No border, no shadow |
| Quote card | Card 936 x 210 px with the Quote element at left and one or two lines of Serif Italic 40 px |
| Button | 96 px tall, radius 24 px, filled with the text colour, label in the ground colour, 36 px weight 500. End card only, one per post |
| Progress dots | 16 px dots, 30 px apart, centred at the bottom of carousel slides. Current dot in text colour |
| Arrow cue | A drawn arrow after "Swipe" or "Message me". Write `->` in the spec |

## 7. Elements

The element kit is Jericho's own icon set: 232 flat shapes, all drawn on a 240 x 240 grid in the brand palette. The index is in `ELEMENTS.md`, the files in `assets/elements/svg/`.

Rules:

- **Two to four elements per slide, or none.** Carousel inside slides take up to two. Lists and before/after take none or one.
- **They illustrate the subject.** A megaphone for brand, a browser for a website, a bar chart for a result. Do not decorate with unrelated shapes.
- **One large, the rest small.** One anchor element at 250 to 300 px, then smaller ones at 90 to 230 px.
- **They live in the template's slots**, mostly the bottom third or the right edge. They never sit behind or over text.
- **A small tilt is fine.** -8 to 12 degrees on one element per slide.
- **Check the ground.** An element that is mostly red disappears on red. The renderer warns, and you must look at the PNG.
- **Do not recolour, stretch, crop, outline or add shadows to an element.** Do not combine two into a new drawing.
- **Badges with words** (Brand pill, Web pill, Ads pill, Data pill, Hello, Open to work) count as elements and follow the same rules.
- Sparkles and bursts (Spark, Spark trio, Burst 12) are the only purely decorative shapes allowed, one per slide, next to the anchor.

## 8. The nine templates

Reference PNGs are in `assets/reference/`. Field names are for the spec (see `specs/SPEC.md`).

| # | Template | Reference | Default ground | What goes where |
|---|---|---|---|---|
| 1 | `statement` | `01-statement.png` | paper | Headline top left, up to 4 lines. Body 1 to 3 lines under it. Four element slots across the bottom |
| 2 | `number` | `02-number.png` | blue | One huge figure. Statement of up to 4 lines. Source pill bottom left. Two elements bottom right |
| 3 | `list` | `03-list.png` | panel | Headline, 1 to 2 lines. Two to four white cards, each with a numbered disc, a title and one or two lines |
| 4 | `carousel-cover` | `04-carousel-cover.png` | ink | Tag pill, muted kicker, headline. Four elements in a row. "Swipe" cue |
| 5 | `carousel-slide` | `05-carousel-inner.png` | paper | Number disc, headline, body, then a quote card or up to two elements. Page count top right, dots at the bottom |
| 6 | `end-card` | `06-end-card.png` | yellow | Muted question, the ask, one button with the link. Two elements. Tagline in the footer |
| 7 | `before-after` | `07-before-after.png` | paper | One-line headline. Grey "Before" card, coloured "After" card, one arrow element |
| 8 | `belief` | `08-belief.png` | tint-violet | Quote mark element, up to 5 lines of Serif Italic, two elements bottom right |
| 9 | `announcement` | `09-announcement.png` | green | Badge element, very large headline of up to 3 lines, 1 to 3 lines of body, two elements top right |

Copy limits the renderer enforces, as a guide when writing:

| Template | Field | About |
|---|---|---|
| statement | headline | 45 characters, 3 lines |
| statement | body | 90 characters, 2 lines |
| number | figure | 5 characters: +38%, 245, -48% |
| number | statement | 60 characters, 3 lines |
| list | headline | 40 characters |
| list | row title | 24 characters |
| list | row text | 60 characters (3 rows) |
| carousel-cover | kicker + headline | 70 characters, 4 lines |
| carousel-slide | headline | 30 characters, 2 lines |
| carousel-slide | body | 130 characters, 3 lines (with quote or elements) |
| end-card | question + ask | 45 characters, 4 lines |
| before-after | headline | 26 characters, 1 line |
| before-after | before, after | 75 characters each, 3 lines |
| belief | quote | 80 characters, 5 lines |
| announcement | headline | 26 characters, 3 lines |

## 9. Accessibility

- Text contrast: ink on paper, panel, green, yellow and tints; white on ink, blue, red and violet. These pairs are fixed by the grounds. Do not override text colours.
- Every image gets alt text that reads the slide's words in order. Put it in the spec's `alt` field.
- Never put a key fact only in an element. If the slide says "up 38%", the words say it, not just the arrow.
- The caption carries the whole message for people who cannot see the image.

## 10. Do not

- Design a new layout, or move parts of a template.
- Use a font other than Instrument Sans and Instrument Serif.
- Use a colour outside the palette, a gradient, a shadow, a glow or an outline.
- Use photos, stock images, AI-generated images, memes, screenshots of other people's posts, or emoji.
- Use icons from outside the element kit.
- Set a headline in bold, capitals or centred.
- Put more than one accent word, one button or one ask on a slide.
- Fill the empty space. The space is part of the brand.
- Shrink text to make copy fit.
