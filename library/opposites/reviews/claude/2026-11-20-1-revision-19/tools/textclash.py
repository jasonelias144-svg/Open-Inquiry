"""Letters or digits that overlap other letters or digits on the figure pages.
Usage: python3 -I textclash.py book.pdf out.tsv
Glyph boxes are taken with small glyph heights (box height = font size). Only
letters and digits are compared, and not glyphs from a math extension font
(delimiters, braces, root signs and accents are built from overlapping pieces). Two glyphs from different text lines
whose boxes overlap by more than 1 square point are reported."""
import sys, re, unicodedata, collections
try:
    import pymupdf as fitz
except ImportError:  # PyMuPDF older than 1.24 has only the fitz name
    import fitz
pdf, out = sys.argv[1], sys.argv[2]
fitz.TOOLS.set_small_glyph_heights(True)
d = fitz.open(pdf)
rows = []
for pno in range(len(d)):
    pg = d[pno]
    head = pg.get_text('text', clip=fitz.Rect(0, 0, pg.rect.width, 115))
    m = re.search(r'FIGURE\s+(\d+)', head)
    if not m:
        continue
    glyphs = []
    for bi, b in enumerate(pg.get_text('rawdict')['blocks']):
        for li, l in enumerate(b.get('lines', [])):
            for s in l['spans']:
                for c in s['chars']:
                    r = fitz.Rect(c['bbox'])
                    if r.y0 >= 115 and not r.is_empty and unicodedata.category(c['c'])[0] in 'LN' and 'Extension' not in s['font'] and 'cmex' not in s['font'].lower():
                        glyphs.append(((bi, li), r, c['c']))
    grid = collections.defaultdict(list)
    for k, g in enumerate(glyphs):
        for gx in range(int(g[1].x0 // 20), int(g[1].x1 // 20) + 1):
            for gy in range(int(g[1].y0 // 20), int(g[1].y1 // 20) + 1):
                grid[(gx, gy)].append(k)
    seen = set()
    for cell in grid.values():
        for a in range(len(cell)):
            for b in range(a + 1, len(cell)):
                i, j = cell[a], cell[b]
                if (i, j) in seen or glyphs[i][0] == glyphs[j][0]:
                    continue
                seen.add((i, j))
                x = glyphs[i][1] & glyphs[j][1]
                if not x.is_empty and x.width * x.height > 1.0:
                    rows.append((pno + 1, m.group(1), glyphs[i][2], glyphs[j][2], f'{glyphs[i][1].x0:.1f}', f'{glyphs[i][1].y0:.1f}', f'{x.width * x.height:.1f}'))
with open(out, 'w', encoding='utf-8') as f:
    f.write('page\tfigure\tglyph1\tglyph2\tx\ty\toverlap_pt2\n')
    for r in rows:
        f.write('\t'.join(map(str, r)) + '\n')
print(len(rows), 'overlapping glyph pairs on', len({r[0] for r in rows}), 'figure pages')
