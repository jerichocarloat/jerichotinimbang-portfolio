# Jericho Tinimbang: LinkedIn content kit

Everything an agent (or a person) needs to make on-brand LinkedIn posts for Jericho Tinimbang, full-stack marketer. Read this file first. It is the brief.

## The job

Make LinkedIn posts that get Jericho hired. Each post is a caption plus one image or one carousel, in his brand and his voice, using only facts he has approved. You draft. Jericho approves and posts. Nothing is published without his yes.

## What is in the kit

| Path | What it is | Read it when |
|---|---|---|
| `README.md` | This brief and the workflow | First |
| `content/CONTENT-GUIDE.md` | Goal, audience, content pillars, post formats, captions, cadence | Before choosing what to post |
| `content/VOICE.md` | How Jericho writes, with say / not pairs | Before writing any copy |
| `content/FACTS.md` | The only approved numbers, clients and claims | Before using any number or name |
| `content/POST-PLAN.md` | Twelve post briefs for the first four weeks | When you need the next post |
| `design-system/DESIGN-SYSTEM.md` | Canvas, colour, type, components, the nine templates, element rules | Before designing |
| `design-system/ELEMENTS.md` | The 232-element icon kit, by name, with what each is for | When picking elements |
| `design-system/tokens.json`, `tokens.css` | Design tokens | If you build outside the renderer |
| `specs/SPEC.md` | The post spec format | Before writing a spec |
| `specs/examples/` | Seven working specs, including a six-slide carousel | Copy one to start |
| `tools/render.py` | Spec in, slides out. Checks fit, brand and facts | Every post |
| `assets/reference/` | The nine reference designs and the profile banner, as PNG | To see the standard |
| `assets/elements/` | 232 SVG elements, an index and a contact sheet | Used by the renderer |
| `assets/fonts/` | Instrument Sans and Instrument Serif (SIL Open Font License) | Used by the renderer |
| `CHECKLIST.md` | The checks every post passes before it goes to Jericho | Last |

## Workflow: one post, start to finish

1. **Pick the post.** Take the next brief from `content/POST-PLAN.md`, or a topic Jericho gives you. Name its pillar and its one reader (see the content guide).
2. **Pull the facts.** Find the numbers and names in `content/FACTS.md`. If what you need is not there, stop and ask Jericho. Do not estimate.
3. **Write the caption first.** Hook, body, close. Follow `content/VOICE.md`. The first line must work without the image.
4. **Choose the template.** Use the table in the content guide: a result is a `number`, an opinion is a `statement`, a method is a `list`, a case study is a carousel, and so on.
5. **Write the spec.** Copy the closest file in `specs/examples/`, change the copy, pick elements from `design-system/ELEMENTS.md`.
6. **Render.**

   ```bash
   python3 tools/render.py my-post.json
   ```

   Output lands in `out/<slug>/`: `slide-01.png`, `slide-01.svg`, `carousel.pdf` for carousels, `caption.txt`, `alt-text.txt`, `preview.html`.
7. **Fix what the renderer says.** `FAIL` means the copy does not fit: shorten the copy. `WARN` means a brand, voice or fact problem: fix it or be ready to explain it.
8. **Look at the PNG.** Open every slide. Check nothing overlaps, no element hides in its ground, and the image reads at phone size.
9. **Run the checklist.** `CHECKLIST.md`.
10. **Hand over.** Send Jericho the PNG or PDF, the caption, the alt text, and one line on why this post, for whom. Wait for approval.

## The rules that do not bend

1. **Truth.** Only facts from `content/FACTS.md`. Paid work is labelled paid work. Pitch concepts are labelled "pitch concept". No invented numbers, quotes, clients or results.
2. **One idea per post.** One reader, one point, one ask.
3. **Use the templates.** Do not design new layouts, add gradients, shadows, stock photos, AI images or emoji. The nine templates are the system.
4. **Shorten the copy, never the type.** If text does not fit, cut words. Do not edit sizes or margins in the SVG.
5. **His elements only.** Icons and illustrations come from `assets/elements/`. No outside icon sets.
6. **His voice.** Plain, specific, first person, honest. No buzzwords, no em dashes, no hashtags piled at the end, nothing that reads like it was generated.
7. **Jericho approves everything.** You do not post, schedule, comment or message on his behalf unless he has told you to in that conversation.

## Requirements

- Python 3.8 or newer. No packages needed to produce SVG and `preview.html`.
- For PNG and carousel PDF: Playwright with Chromium, either `pip install playwright && playwright install chromium` or the Node package. The renderer finds whichever is there.
- No browser available? Deliver the SVGs and `preview.html`. The fonts are embedded in the preview, so it can be opened and screenshotted anywhere. Opening the raw SVG elsewhere needs Instrument Sans and Instrument Serif installed (both free on Google Fonts).

## Quick commands

```bash
python3 tools/render.py --templates
```

```bash
python3 tools/render.py --elements chart
```

```bash
python3 tools/render.py specs/examples/*.json
```

```bash
python3 tools/render.py my-post.json --check
```

## LinkedIn specs used here

- Single image: 1080 x 1350 px, portrait 4:5, PNG.
- Carousel: upload `carousel.pdf` as a document post. Same 1080 x 1350 pages. Give the document a short title when uploading.
- Profile banner: 1584 x 396 px, `assets/reference/banner.png`.
- Caption limit: 3,000 characters. Only the first lines show before "see more", so the hook goes first.
- Add the alt text from `alt-text.txt` when uploading an image.
