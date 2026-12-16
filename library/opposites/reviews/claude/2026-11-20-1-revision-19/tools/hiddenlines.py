"""Line art hidden under a white fill drawn later (legend boxes, label nodes with fill=white).
For every white-filled shape on a page, sample the stroked paths drawn before it and count
the samples that fall inside it. Light-gray strokes (grids) are ignored.
Usage: python3 -I hiddenlines.py book.pdf out.tsv [first_page last_page]"""
import sys, re
try:
    import pymupdf as fitz
except ImportError:  # PyMuPDF older than 1.24 has only the fitz name
    import fitz
pdf, out = sys.argv[1], sys.argv[2]
d = fitz.open(pdf)
a = int(sys.argv[3]) if len(sys.argv) > 3 else 1
b = int(sys.argv[4]) if len(sys.argv) > 4 else len(d)
def white(c): return c is not None and all(x > 0.97 for x in c)
def light(c): return c is not None and min(c) > 0.72
def samples(item, n=24):
    k = item[0]
    if k == 'l':
        p, q = item[1], item[2]
        return [p + (q - p) * (i / n) for i in range(n + 1)]
    if k == 'c':
        p0, p1, p2, p3 = item[1:5]
        pts = []
        for i in range(n + 1):
            t = i / n; u = 1 - t
            pts.append(p0 * (u**3) + p1 * (3*u*u*t) + p2 * (3*u*t*t) + p3 * (t**3))
        return pts
    if k == 're':
        r = item[1]
        return samples(('l', r.tl, r.tr)) + samples(('l', r.tr, r.br)) + samples(('l', r.br, r.bl)) + samples(('l', r.bl, r.tl))
    return []
rows = []
for pno in range(a - 1, b):
    page = d[pno]
    t = page.get_text()
    m = re.search(r'FIGURE (\d+)\s*/\s*(CHAPTER|APPENDIX)', t)
    if not m: continue
    fig = m.group(1)
    dr = page.get_drawings()
    for j, f in enumerate(dr):
        if not white(f.get('fill')): continue
        r = f['rect']
        if r.width < 4 or r.height < 4 or r.width > 400: continue
        inner = fitz.Rect(r.x0 + 0.6, r.y0 + 0.6, r.x1 - 0.6, r.y1 - 0.6)
        hid = 0; cols = set()
        for e in dr[:j]:
            c = e.get('color')
            if c is None or white(c) or light(c): continue
            if not e['rect'].intersects(inner): continue
            for it in e['items']:
                for p in samples(it):
                    if inner.contains(p):
                        hid += 1; cols.add(tuple(round(x, 2) for x in c))
        if hid >= 6:
            words = [w[4] for w in page.get_text('words') if fitz.Rect(w[:4]).intersects(r)]
            if not words: continue          # open markers (hollow circles) carry no text
            rows.append((pno + 1, fig, round(r.x0, 1), round(r.y0, 1), round(r.width, 1), round(r.height, 1), hid, ' '.join(words)[:60], sorted(cols)))
with open(out, 'w', encoding='utf-8') as fo:
    fo.write('page\tfigure\tx\ty\tw\th\thidden_samples\ttext_on_fill\thidden_colors\n')
    for r in rows: fo.write('\t'.join(map(str, r)) + '\n')
print(len(rows), 'text-bearing white fills over earlier line art')
