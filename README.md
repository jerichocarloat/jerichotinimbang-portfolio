# jerichotinimbang.com

Static portfolio site. No framework and no runtime dependencies: plain HTML, one stylesheet and one script.

## Pages

| File | What it is |
| --- | --- |
| `index.html` | Home: hero, profile grid, selected work, capabilities, results, craft, case studies, résumé, contact |
| `work-*.html` | Case studies: McMurry & Hughes, Windward, Cerca Talent, Amber Studios, COVER, Maya Business, 33 Bondi |
| `teardown-wise.html`, `teardown-figma.html` | Self-initiated lifecycle teardowns |
| `blog.html`, `blog-*.html` | Blog: articles live in `build/blog/<slug>.json` and `.html`, listed in `BLOG` in `build/content.py`. Run `python3 build/blog_og.py` for the link-preview images |
| `RESUME_Jericho_Tinimbang_2026.pdf` | One-page résumé |

## Editing

`index.html` and the `work-*.html` pages are generated. Do not edit them by hand.

1. Change the text in `build/content.py`.
2. Run the generator:

```bash
python3 build/build.py
```

Layout and templates are in `build/build.py`, styles in `assets/css/site.css`, interactions in `assets/js/site.js`.

The résumé source is `build/resume.html`. Open it in Chrome and print to PDF (US Letter, no headers or footers) to regenerate the PDF.

## Preview locally

```bash
python3 -m http.server 8000
```

Then open <http://localhost:8000>.

## Notes

- Windward, Cerca Talent, Amber Studios and COVER are pitch concepts and are labelled that way on every page that mentions them.
- No figures are invented. Numbers come from the brand books, the project repositories, or measured campaign results.
- Motion is scroll-linked and switches off for visitors who prefer reduced motion.
