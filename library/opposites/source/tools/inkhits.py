"""Text that a drawn line touches on the figure pages, measured in ink.

Usage: python3 -I inkhits.py book.pdf out.tsv [dpi] [level]

A figure page is one whose running head reads "FIGURE n". Each is rendered
twice: once with all text removed (drawings only) and once with all drawings
removed (text only). Text ink is every pixel darker than 160 in the text-only
image, grown by one pixel. Line ink is every pixel of the drawings-only image
that differs from the mean of its 9 x 9 neighbourhood by more than level
grey levels (default 48; 20 also catches pale grid lines): lines and the
edges of shapes count, the inside of a shaded area does not.
Rules that belong to the text itself are masked first: a horizontal rule
shorter than 60 pt with text directly under it (glyph box top within 2.5 pt
above to 4 pt below it, glyph centre below it, along at least 60% of its length) is a fraction bar or accent; with a glyph at its left end
and text under at least 30% of it, a root sign; with a glyph at each end, the
middle of a brace or long arrow. A word is reported
when at least 4 of its pixels are both text ink and line ink. Clipping and
painting order are handled by the renderer: a line hidden under a filled
label box or outside a clip leaves no ink."""
import sys, re
import numpy as np
try:
    import pymupdf as fitz
except ImportError:  # PyMuPDF older than 1.24 has only the fitz name
    import fitz
from scipy.ndimage import uniform_filter, binary_dilation

pdf, out = sys.argv[1], sys.argv[2]
dpi = int(sys.argv[3]) if len(sys.argv) > 3 else 300
level = int(sys.argv[4]) if len(sys.argv) > 4 else 48
zoom = dpi / 72.0
src = fitz.open(pdf)

def render(doc, pno, mode):
    tmp = fitz.open()
    tmp.insert_pdf(doc, from_page=pno, to_page=pno)
    p = tmp[0]
    p.add_redact_annot(p.rect)
    if mode == 'drawings':
        p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE,
                           graphics=fitz.PDF_REDACT_LINE_ART_NONE,
                           text=fitz.PDF_REDACT_TEXT_REMOVE)
    else:
        p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_REMOVE,
                           graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_TOUCHED,
                           text=fitz.PDF_REDACT_TEXT_NONE)
    pix = p.get_pixmap(dpi=dpi, colorspace=fitz.csGRAY, alpha=False)
    return np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width).astype(np.int16)

rows = []
for pno in range(len(src)):
    pg = src[pno]
    head = pg.get_text('text', clip=fitz.Rect(0, 0, pg.rect.width, 115))
    m = re.search(r'FIGURE\s+(\d+)', head)
    if not m:
        continue
    fig = m.group(1)
    G = render(src, pno, 'drawings')
    T = render(src, pno, 'text')
    text_ink = binary_dilation(T < 160, iterations=1)
    line_ink = np.abs(G - uniform_filter(G.astype(np.float32), size=9)) > level
    # chars, for the masking rule
    chars = []
    for b in pg.get_text('rawdict')['blocks']:
        for l in b.get('lines', []):
            for s in l['spans']:
                for c in s['chars']:
                    if c['c'].strip():
                        chars.append(fitz.Rect(c['bbox']))
    for dr in pg.get_drawings():
        for it in dr['items']:
            if it[0] == 'l':
                a, b2 = it[1], it[2]
                x0, x1, y0, y1 = min(a.x, b2.x), max(a.x, b2.x), min(a.y, b2.y), max(a.y, b2.y)
            elif it[0] == 're':
                r = it[1]; x0, x1, y0, y1 = r.x0, r.x1, r.y0, r.y1
            else:
                continue
            if y1 - y0 > 1.5 or x1 - x0 <= 0:
                continue
            ym = (y0 + y1) / 2
            # an extensible glyph's middle (brace, long arrow): a glyph meets each end
            def meets(xe):
                return any(c.x0 - 1 <= xe <= c.x1 + 1 and c.y0 - 1 <= ym <= c.y1 + 1 for c in chars)
            joined = meets(x0) and meets(x1)
            covered = 0.0
            if x1 - x0 < 60:
                for c in chars:
                    if ym - 2.5 <= c.y0 <= ym + 4 and (c.y0 + c.y1) / 2 > ym and c.x1 > x0 and c.x0 < x1:
                        covered += min(c.x1, x1) - max(c.x0, x0)
            radical = meets(x0) and covered >= 0.3 * (x1 - x0)
            if joined or radical or covered >= 0.6 * (x1 - x0):
                X0, X1 = int((x0 - 1) * zoom), int((x1 + 1) * zoom) + 1
                Y0, Y1 = int((y0 - 1) * zoom), int((y1 + 1) * zoom) + 1
                line_ink[max(Y0, 0):Y1, max(X0, 0):X1] = False
    hit = text_ink & line_ink
    hit[:int(115 * zoom), :] = False   # the running head and its rule
    if not hit.any():
        continue
    for w in pg.get_text('words'):
        r = fitz.Rect(w[:4])
        if r.y1 < 115:
            continue
        X0, X1 = int(r.x0 * zoom), int(r.x1 * zoom) + 1
        Y0, Y1 = int(r.y0 * zoom), int(r.y1 * zoom) + 1
        n = int(hit[Y0:Y1, X0:X1].sum())
        if n >= 4:
            rows.append((pno + 1, fig, w[4], f'{r.x0:.1f}', f'{r.y0:.1f}', n))
with open(out, 'w', encoding='utf-8') as f:
    f.write('page\tfigure\tword\tx\ty\tpixels\n')
    for r in rows:
        f.write('\t'.join(map(str, r)) + '\n')
print(len(rows), 'words touched on', len({r[0] for r in rows}), 'figure pages')
