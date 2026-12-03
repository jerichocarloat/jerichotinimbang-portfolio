"""Write every brand element as its own SVG, plus a manifest and a contact sheet page.
Run: python3 brand/src/build_elements.py"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import core as K  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "elements"


def collect():
    import el_shapes
    items = list(el_shapes.ITEMS)
    try:
        import el_objects
        items += el_objects.ITEMS
    except ModuleNotFoundError:
        pass
    seen, out = set(), []
    for n, it in enumerate(items, 1):
        slug = re.sub(r"[^a-z0-9]+", "-", it["name"].lower()).strip("-")
        assert slug not in seen, f"duplicate element name: {it['name']}"
        seen.add(slug)
        it = dict(it, id=n, slug=slug, file=f"{n:03d}-{slug}.svg")
        # clip ids must be unique when many elements sit inline on one page
        for cid in re.findall(r'<clipPath id="([^"]+)"', it["defs"]):
            it["defs"] = it["defs"].replace(f'id="{cid}"', f'id="e{n}-{cid}"')
            it["inner"] = it["inner"].replace(f"url(#{cid})", f"url(#e{n}-{cid})")
        it["svg"] = K.svg(it["inner"], defs=it["defs"])
        out.append(it)
    return out


def main():
    items = collect()
    (OUT / "svg").mkdir(parents=True, exist_ok=True)
    for old in (OUT / "svg").glob("*.svg"):
        old.unlink()
    for it in items:
        (OUT / "svg" / it["file"]).write_text(it["svg"], encoding="utf-8")
    (OUT / "elements.json").write_text(json.dumps([{k: it[k] for k in ("id", "name", "cat", "file")} for it in items], indent=1), encoding="utf-8")
    cats = {}
    for it in items:
        cats.setdefault(it["cat"], []).append(it)
    cells = "".join(
        f'<h2>{c} <small>{len(v)}</small></h2><div class="g">' + "".join(f'<figure>{it["svg"]}<figcaption>{it["id"]:03d} {it["name"]}</figcaption></figure>' for it in v) + "</div>"
        for c, v in cats.items())
    (OUT / "sheet.html").write_text(
        '<!doctype html><meta charset="utf-8"><title>Elements</title><style>body{margin:24px;font:12px/1.3 system-ui,sans-serif;background:#fff;color:#1a1a1a}'
        'h2{font-size:15px;margin:22px 0 8px}small{color:#808080;font-weight:400}.g{display:grid;grid-template-columns:repeat(10,1fr);gap:10px}'
        'figure{margin:0;background:#f5f5f5;border-radius:14px;padding:10px}svg{width:100%;height:auto;display:block}figcaption{margin-top:6px;font-size:10px;color:#4d4d4d}</style>' + cells,
        encoding="utf-8")
    print(len(items), "elements;", ", ".join(f"{c} {len(v)}" for c, v in cats.items()))


if __name__ == "__main__":
    main()
