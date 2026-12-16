#!/usr/bin/env python3
"""plates2.py OLD.pdf NEW.pdf: per numbered plate: (1) page text with figure numbers and the folio
normalised, old vs new under the swaps; (2) each 'CROSS-REFERENCE / FIGURE n: TITLE' names a plate
whose own title is TITLE; (3) figure numbers printed in the plate's cross-references follow the swaps;
(4) which plates' XObject streams differ, and whether the rendered page differs."""
import sys, re, hashlib, fitz
SW = {4:5,5:4,14:15,15:14,33:34,34:33}
def load(path):
    d = fitz.open(path); out = {}
    for p in d:
        t = p.get_text()
        m = re.search(r'^FIGURE (\d+)\n/\n((?:CHAPTER|APPENDIX) [^\n]+)\n(.*)$', t, re.M)
        if not m: continue
        n = int(m.group(1))
        lines = t.rstrip('\n').split('\n')
        if lines[-1].strip().isdigit(): lines = lines[:-1]
        body = '\n'.join(lines)
        xr = re.findall(r'CROSS-REFERENCE\nFIGURE (\d+): (.*)', t)
        xs = sorted(hashlib.sha256(d.xref_stream(x[0]) or b'').hexdigest()[:16] for x in p.get_xobjects())
        out[n] = dict(title=m.group(3).strip(), chap=m.group(2), body=body, xr=xr, xs=xs, page=p.number+1, doc=d)
    return out
A, B = load(sys.argv[1]), load(sys.argv[2])
print('plates', len(A), len(B))
bodydiff = []
for o in sorted(A):
    n = SW.get(o, o); a, b = A[o], B[n]
    na = re.sub(r'FIGURE (\d+)', lambda m: 'FIGURE %d' % SW.get(int(m.group(1)), int(m.group(1))), a['body'])
    if na != b['body']: bodydiff.append((o, n))
print('plates whose text differs beyond the renumbering and folio:', bodydiff)
bad = []
for n, b in B.items():
    for k, title in b['xr']:
        k = int(k)
        if k not in B or B[k]['title'].upper() != title.strip().upper(): bad.append((n, k, title, B.get(k, {}).get('title')))
print('cross-references', sum(len(b['xr']) for b in B.values()), 'naming a plate with another title:', bad)
xd = [(o, SW.get(o, o)) for o in sorted(A) if A[o]['xs'] != B[SW.get(o, o)]['xs']]
print('xobject sets differ:', len(xd), xd)
# render-compare the xobject-different ones (figure region only: whole page minus folio)
for o, n in xd:
    pa = A[o]['doc'][A[o]['page']-1]; pb = B[n]['doc'][B[n]['page']-1]
    clip = fitz.Rect(0, 0, pa.rect.width, pa.rect.height - 50)
    ia = pa.get_pixmap(dpi=60, clip=clip).samples; ib = pb.get_pixmap(dpi=60, clip=clip).samples
    diff = sum(1 for x, y in zip(ia, ib) if abs(x - y) > 40)
    print(f'  old {o} p{A[o]["page"]} -> new {n} p{B[n]["page"]}: rendered bytes differing {diff} of {len(ia)}')
