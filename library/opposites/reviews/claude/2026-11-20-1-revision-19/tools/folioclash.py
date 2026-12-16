"""Body text that runs into the folio or the running head.
Usage: python3 -I folioclash.py book.pdf
For each page: the folio is the line holding only the page number in the bottom
80 pt; the running head is the top line(s) above y = 60 pt. Reports every other
text line whose box comes within 2 pt of the folio's box vertically and overlaps it
horizontally, or whose top lies less than 6 pt below the running head's bottom."""
import sys, re
try:
    import pymupdf as fitz
except ImportError:  # PyMuPDF older than 1.24 has only the fitz name
    import fitz
d = fitz.open(sys.argv[1])
hits = []
for i, pg in enumerate(d):
    H = pg.rect.height
    lines = []
    for b in pg.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            t = ''.join(s['text'] for s in l['spans']).strip()
            if t:
                lines.append((fitz.Rect(l['bbox']), t))
    folio = [r for r, t in lines if r.y0 > H - 80 and t == str(i + 1)]
    head = [r for r, t in lines if r.y1 < 60]
    for r, t in lines:
        if t == str(i + 1):
            continue
        for f in folio:
            if r.y1 > f.y0 - 2 and r.y0 < f.y1 + 2 and r.x1 > f.x0 and r.x0 < f.x1:
                hits.append((i + 1, 'folio', t[:50], round(f.y0 - r.y1, 1)))
        if head and r.y0 >= 60:
            hb = max(h.y1 for h in head)
            if r.y0 - hb < 6:
                hits.append((i + 1, 'head', t[:50], round(r.y0 - hb, 1)))
print(len(hits), 'clashes')
for h in hits: print(*h, sep='\t')
