# Post spec

A post is one JSON file. `tools/render.py` reads it and writes the slides, the caption and the alt text.

## Shape

```json
{
  "slug": "2026-12-15-cost-per-lead",
  "pillar": "Proof",
  "caption": "Hook line.\n\nBody.\n\nClose.",
  "first_comment": "Optional. Text for the first comment, for example the link.",
  "slides": [
    { "template": "number", "figure": "+38%", "statement": "...", "source": "33 Bondi, 2026", "alt": "..." }
  ]
}
```

- `slug`: folder name for the output. Use the date and two or three words.
- `pillar`: Proof, Case study, Teardown, Playbook or Update. For your records.
- `caption`: the post text. `\n\n` for a blank line.
- `slides`: one slide is a single-image post. Two or more is a carousel and also produces `carousel.pdf`.

## Text markup

Works in headlines, statements, quotes and body fields.

| Write | Get |
|---|---|
| `*word*` | The serif italic accent in the accent colour. One per slide |
| `~words~` | Muted colour |
| `\n` | A forced line break. Without it, lines wrap and balance on their own |
| `->` at the end of `footer_right` | A drawn arrow |

Use straight text otherwise. Curly apostrophes are fine. Characters outside the brand fonts (the peso sign, emoji, arrows inside text) are refused.

## Fields on every slide

| Field | Meaning | Default |
|---|---|---|
| `template` | One of the nine names below | required |
| `ground` | Background, see the design system: `paper`, `panel`, `ink`, `blue`, `red`, `violet`, `green`, `yellow`, `tint-violet`, `tint-blue`, `tint-green`, `tint-red`, `tint-yellow` | per template |
| `accent` | Colour of the accent word: `red`, `blue`, `green`, `violet`, `yellow`, `orange`, `pink`, `sky`, `ink`, `paper` | per ground |
| `label` | Top-right label | per template |
| `footer_left` | Bottom-left text | `jerichotinimbang.com` |
| `footer_right` | Bottom-right cue | per template |
| `elements` | List of element names for the template's slots, in slot order. `[]` for none. An item can be a name, `null` to skip a slot, or `{"name": "Megaphone", "rot": -8, "size": 300, "dx": 0, "dy": 0}` | per template |
| `alt` | Alt text for this slide | none, but always write it |

## Templates

`*` marks a required field.

### `statement`

`headline`*, `body`. Four element slots: large right, small top right, bottom left, bottom middle.

### `number`

`figure`* (for example `+38%`), `statement`*, `source`* (employer and year, shown in a pill). Two element slots, bottom right: anchor, then a small one over it.

### `list`

`headline`*, `rows`* (2 to 4 items, each `{"title"*, "text"}`). `footer_right` defaults to "Save this for later". No elements.

### `carousel-cover`

`tag`* (Paid work, Paid trial, Pitch concept, Teardown, Playbook or Lesson; the colour follows the tag), `kicker` (muted line above, usually the client name with a full stop), `headline`*. Four element slots in a row.

### `carousel-slide`

`headline`*, `body`, then either `quote` (a line in a card) or `elements` (two slots, bottom right). The page count and dots are added for you. `accent` sets the disc and accent colour: cycle red, blue, green, violet through the slides. `number` overrides the disc number, `"number": null` hides it.

### `end-card`

`question` (muted), `ask`*, `link` (default `jerichotinimbang.com`). Two element slots. `footer_left` defaults to the tagline.

### `before-after`

`headline`* (one line), `before`*, `after`*. Optional `before_label`, `after_label`, `after_colour` (default blue). One element slot inside the After card.

### `belief`

`quote`*. Jericho's own words only. Two element slots, bottom right. The quote mark is added for you.

### `announcement`

`headline`*, `body`. Three element slots: badge top left, small top middle, large right.

## Running it

```bash
python3 tools/render.py path/to/post.json
```

```bash
python3 tools/render.py path/to/post.json --check
```

```bash
python3 tools/render.py path/to/post.json --scale 2 --out exports
```

Results:

- `OK`: rendered, no notes.
- `WARN`: rendered, with notes about voice, facts, hashtags, element colour or carousel structure. Fix them, or explain to Jericho why one stands.
- `FAIL`: nothing rendered. The message says which field does not fit or is missing. Shorten the copy and run again.

`--strict` turns warnings into failures. Use it before handing over.
