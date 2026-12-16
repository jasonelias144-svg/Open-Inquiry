#!/usr/bin/env python3
"""Render a type-led cover from book.json.
Usage: render_cover.py BOOK_JSON [--volume N] [--out DIR]
Writes cover.png (1600x2560) + cover-thumb.png (400x640), or with --volume N
cover-vol-N.png + cover-vol-N-thumb.png. Needs rsvg-convert (librsvg2-bin)."""
import argparse, json, os, subprocess, tempfile, textwrap
from xml.sax.saxutils import escape
HERE = os.path.dirname(os.path.abspath(__file__))

def lines(text, width, x, y0, size, lh, extra=""):
    out = []
    for i, ln in enumerate(textwrap.wrap(text, width)):
        out.append(f'<text x="{x}" y="{y0 + i*lh}" font-size="{size}"{extra}>{escape(ln)}</text>')
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("book_json"); ap.add_argument("--volume", type=int); ap.add_argument("--out", default=".")
    a = ap.parse_args()
    b = json.load(open(a.book_json))
    vols = b.get("volumes") or []
    vlabel = ""
    if a.volume is not None:
        if not any(v.get("n") == a.volume for v in vols):
            raise SystemExit(f"volume {a.volume} not in book.json volumes")
        vlabel = f"Volume {a.volume} of {len(vols)}"
    title = b["title"].upper()
    tl = lines(title, 12, 800, 900, 150, 175, ' letter-spacing="6"')
    rule_y = 900 + (len(tl)-1)*175 + 130
    sl = lines(b.get("subtitle") or "", 30, 800, rule_y + 150, 58, 80, ' font-style="italic" fill="#cfcfcf"')
    svg = open(os.path.join(HERE, "cover.svg.tmpl")).read().format(
        phase=escape((b.get("phase") or "").upper()), title_lines="\n".join(tl), rule_y=rule_y,
        subtitle_lines="\n".join(sl), author=escape(b.get("author") or ""), volume_label=escape(vlabel))
    os.makedirs(a.out, exist_ok=True)
    stem = f"cover-vol-{a.volume}" if a.volume is not None else "cover"
    with tempfile.NamedTemporaryFile("w", suffix=".svg", delete=False) as f:
        f.write(svg); tmp = f.name
    for suf, w, h in (("", 1600, 2560), ("-thumb", 400, 640)):
        p = os.path.join(a.out, f"{stem}{suf}.png")
        subprocess.run(["rsvg-convert", "-w", str(w), "-h", str(h), "-o", p, tmp], check=True)
        print(p)
    os.replace(tmp, os.path.join(a.out, f"{stem}.svg")); print(os.path.join(a.out, f"{stem}.svg"))

if __name__ == "__main__":
    main()
