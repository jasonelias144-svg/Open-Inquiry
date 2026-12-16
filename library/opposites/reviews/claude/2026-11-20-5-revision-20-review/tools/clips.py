#!/usr/bin/env python3
"""clips.py PDF TARGETS.json OUTDIR: TARGETS is a list of {page, needles:[...], label}. For each target,
find the first needle on that page, take a band of the text column around it, merge bands that overlap
on a page, and lay the bands out on sheets (vector copies, labelled with the page), rendered to PNG."""
import sys, json, fitz
src = fitz.open(sys.argv[1]); T = json.load(open(sys.argv[2])); out = sys.argv[3]
bands = {}; unfound = []
for t in T:
    p = src[t['page'] - 1]; r = None
    for n in t['needles']:
        n = n.strip()
        if len(n) < 3: continue
        hits = p.search_for(n)
        if hits: r = hits[0]; [r := r | h for h in hits[1:2] if abs(h.y0 - hits[0].y0) < 40]; break
    if r is None: unfound.append(t); r = fitz.Rect(0, 60, p.rect.width, 140)
    b = fitz.Rect(36, max(40, r.y0 - 26), p.rect.width - 36, min(p.rect.height - 30, r.y1 + 26))
    lst = bands.setdefault(t['page'], [])
    for i, (bb, labs) in enumerate(lst):
        if bb.intersects(b) or abs(bb.y1 - b.y0) < 8 or abs(b.y1 - bb.y0) < 8:
            lst[i] = (bb | b, labs + [t['label']]); break
    else: lst.append((b, [t['label']]))
W = 612; H = 1000; doc = fitz.open(); page = None; y = 0; k = 0
def newpage():
    global page, y
    page = doc.new_page(width=W, height=H); y = 4
for pno in sorted(bands):
    for b, labs in sorted(bands[pno], key=lambda x: x[0].y0):
        h = b.height + 12
        if page is None or y + h > H: newpage()
        page.insert_text((4, y + 9), f'p{pno}  ' + '; '.join(labs)[:110], fontsize=7, color=(0.8, 0, 0))
        page.show_pdf_page(fitz.Rect(0, y + 11, W, y + 11 + b.height), src, pno - 1, clip=b)
        page.draw_line((0, y + h - 0.5), (W, y + h - 0.5), color=(0.6, 0.6, 0.9), width=0.4)
        y += h; k += 1
for i, pg in enumerate(doc):
    pg.get_pixmap(dpi=118).save(f'{out}/clips_{i+1:02d}.png')
print('bands', k, 'sheets', len(doc), 'targets', len(T), 'not found', len(unfound))
for t in unfound: print('  not found p', t['page'], t['needles'][:2], t['label'])
