"""Lead-in lines cut off from the display or table they introduce by a page break.
Usage: python3 -I leadins.py book.pdf
Figure plates are skipped. Reports page i when its last body line does not end a
sentence (no final . ? or !) and the next text page begins with a line set in from
the left edge by more than 40 pt (a centred display or a table), other than a
chapter, appendix or part heading."""
import sys, re
try:
    import pymupdf as fitz
except ImportError:  # PyMuPDF older than 1.24 has only the fitz name
    import fitz
d = fitz.open(sys.argv[1])
def body(pg):
    out = []
    for b in pg.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            t = ''.join(s['text'] for s in l['spans']).strip()
            x0, y0, x1, y1 = l['bbox']
            if t and 60 < y0 < 760 and not re.fullmatch(r'[0-9ivxlc]+', t):
                out.append((y0, x0, x1, t))
    out.sort()
    return out
pages = []
for pg in d:
    head = pg.get_text('text', clip=fitz.Rect(0, 0, pg.rect.width, 115))
    pages.append(None if re.search(r'FIGURE\s+\d+\s*/', head) else body(pg))
hits = []
for i in range(len(pages) - 1):
    a = pages[i]
    if not a:
        continue
    j = i + 1
    while j < len(pages) and pages[j] is None:
        j += 1
    if j >= len(pages) or not pages[j]:
        continue
    b = pages[j]
    left = min(x[1] for x in b)
    if b[0][1] > left + 40 and not re.search(r'[.?!]$', a[-1][3]) and not re.match(r'^(Chapter|Appendix|Part)', b[0][3]):
        hits.append((i + 1, a[-1][3][-30:], b[0][3][:30]))
print(len(hits), 'lead-ins cut off')
for h in hits:
    print(*h, sep='\t')
