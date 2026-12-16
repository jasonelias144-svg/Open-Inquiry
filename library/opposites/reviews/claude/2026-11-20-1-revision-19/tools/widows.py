"""Widows, orphans and words broken across pages, in the body pages of a book PDF.
Usage: python3 -I widows.py book.pdf
Body lines: text lines below the running head (y > 60 pt) and above y = 760 pt,
except the folio. Figure plates (head "FIGURE n /") are skipped. The text block's
width is the most common line width in the book (full lines); its left edge on a
page is the leftmost body line.
Widow: the first body line of a page is a paragraph's last line (it starts at the
left edge and ends at least 30 pt short of the block's right edge), and after it the
page ends, or a new paragraph (indented 8 to 25 pt) or a numbered heading begins.
Orphan: the last body line of a page is indented 8 to 25 pt (a paragraph's first
line) and is a full line (the paragraph goes on overleaf).
Broken word: the last body line of a page ends with a hyphen after a letter."""
import sys, re, collections
try:
    import pymupdf as fitz
except ImportError:  # PyMuPDF older than 1.24 has only the fitz name
    import fitz
d = fitz.open(sys.argv[1])
pages = []
widths = collections.Counter()
for i, pg in enumerate(d):
    if re.search(r'FIGURE\s+\d+\s*/', pg.get_text('text', clip=fitz.Rect(0, 0, pg.rect.width, 115))):
        continue
    raw = []
    for b in pg.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            t = ''.join(s['text'] for s in l['spans']).strip()
            x0, y0, x1, y1 = l['bbox']
            if t and 60 < y0 < 760 and not re.fullmatch(r'[0-9ivxlc]+', t):
                raw.append((y0, x0, x1, t))
    raw.sort()
    lines = []
    for y, x0, x1, t in raw:
        if lines and abs(lines[-1][0] - y) < 3:
            py, px0, px1, pt = lines[-1]
            lines[-1] = (py, min(px0, x0), max(px1, x1), pt + ' ' + t if x0 > px0 else t + ' ' + pt)
        else:
            lines.append((y, x0, x1, t))
    for y, x0, x1, t in lines:
        widths[round(x1 - x0)] += 1
    pages.append((i + 1, lines))
W = max((w for w in widths if w > 300), key=lambda w: widths[w])
widows, orphans, broken = [], [], []
for pno, lines in pages:
    if not lines:
        continue
    left = min(l[1] for l in lines); right = left + W
    y, x0, x1, t = lines[0]
    if x0 < left + 2 and x1 < right - 30 and not re.match(r'^[0-9A-M]+\.\d+\s', t):
        nxt = lines[1] if len(lines) > 1 else None
        if nxt is None or left + 8 < nxt[1] < left + 25 or re.match(r'^[0-9A-M]+\.\d+\s', nxt[3]):
            widows.append((pno, t[:60]))
    y, x0, x1, t = lines[-1]
    if left + 8 < x0 < left + 25 and x1 > right - 3:
        orphans.append((pno, t[:60]))
    if re.search(r'[A-Za-z]-$', t):
        broken.append((pno, t[-40:]))
print('text block width', W, 'pt')
print('widows', len(widows))
for w in widows: print('  W', w[0], w[1])
print('orphans', len(orphans))
for o in orphans: print('  O', o[0], o[1])
print('pages ending in a broken word', len(broken))
for b in broken: print('  B', b[0], b[1])
