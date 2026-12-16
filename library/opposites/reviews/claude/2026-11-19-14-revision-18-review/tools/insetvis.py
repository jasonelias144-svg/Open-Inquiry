"""Smallest distance from any visible character to the page edge, per PDF. Combining marks
(accents such as the dot over a letter, which some PyMuPDF versions attach to the word before
them) are counted separately, so their effect on a word-based inset check can be seen.
Usage: insetvis.py PDF [PDF ...]"""
import sys, fitz, unicodedata
for p in sys.argv[1:]:
    d = fitz.open(p); best = (999, None); comb = 0; comb_min = 999
    for i, pg in enumerate(d, 1):
        W, H = pg.rect.width, pg.rect.height
        for b in pg.get_text('rawdict')['blocks']:
            for l in b.get('lines', []):
                for s in l['spans']:
                    for c in s['chars']:
                        if c['c'].isspace(): continue
                        x0, y0, x1, y1 = c['bbox']; ins = min(x0, y0, W - x1, H - y1)
                        if unicodedata.combining(c['c']): comb += 1; comb_min = min(comb_min, ins); continue
                        if ins < best[0]: best = (ins, (i, c['c'], s['font']))
    words = min((min(w[0], w[1], pg.rect.width - w[2], pg.rect.height - w[3]) for pg in d for w in pg.get_text('words')), default=None)
    print(p.split('/')[-1], 'visible characters: min inset %.3f pt' % best[0], best[1],
          '| combining marks: %d, min inset %.3f pt' % (comb, comb_min), '| word boxes (PyMuPDF %s): min inset %.3f pt' % (fitz.VersionFitz, words))
