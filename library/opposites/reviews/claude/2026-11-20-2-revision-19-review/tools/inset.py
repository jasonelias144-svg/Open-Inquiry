"""Smallest distance from any visible character's box to a page edge, per PDF.

python3 -I inset.py A.pdf [B.pdf ...]
Whitespace characters are skipped. Boxes are PyMuPDF's character boxes (rawdict).
"""
import sys, fitz

for f in sys.argv[1:]:
    best = (1e9, None, None)
    for i, p in enumerate(fitz.open(f)):
        W, H = p.rect.width, p.rect.height
        for b in p.get_text('rawdict')['blocks']:
            for l in b.get('lines', []):
                for s in l['spans']:
                    for c in s['chars']:
                        if c['c'].isspace():
                            continue
                        x0, y0, x1, y1 = c['bbox']
                        m = min(x0, y0, W - x1, H - y1)
                        if m < best[0]:
                            best = (m, i + 1, c['c'])
    print(f.split('/')[-1], 'min inset %.3f pt on page %s (%r)' % best)
