"""How far each full-page figure's artwork moved between two editions: for every plate (found by
its "FIGURE N /" text), fit the positions of its words in B against A (scale and offset), and
report the largest movement of any word edge. Figures given in SKIP are left out.
Usage: plateshift.py A.pdf B.pdf [SKIP,SKIP,...]"""
import sys, fitz, re, numpy as np
skip = {int(x) for x in sys.argv[3].split(',')} if len(sys.argv) > 3 else set()
def plates(p):
    d = fitz.open(p); out = {}
    for i, pg in enumerate(d):
        m = re.search(r'FIGURE\s+(\d+)\s*/\s*(?:CHAPTER|APPENDIX)', pg.get_text())
        if m: out.setdefault(int(m.group(1)), i)
    return d, out
A, pa = plates(sys.argv[1]); B, pb = plates(sys.argv[2]); res = []; differ = []
for n in sorted(set(pa) & set(pb) - skip):
    wa = [w for w in A[pa[n]].get_text('words') if w[3] < 720]; wb = [w for w in B[pb[n]].get_text('words') if w[3] < 720]
    if [w[4] for w in wa] != [w[4] for w in wb]: differ.append(n); continue
    xa = np.array([[w[0], w[2]] for w in wa]).ravel(); xb = np.array([[w[0], w[2]] for w in wb]).ravel()
    ya = np.array([[w[1], w[3]] for w in wa]).ravel(); yb = np.array([[w[1], w[3]] for w in wb]).ravel()
    res.append((n, np.polyfit(xa, xb, 1)[0], np.polyfit(ya, yb, 1)[0], np.abs(xb - xa).max(), np.abs(yb - ya).max()))
print('plates compared', len(res), '| plates whose words differ', differ)
print('scale x %.5f..%.5f, y %.5f..%.5f' % (min(r[1] for r in res), max(r[1] for r in res), min(r[2] for r in res), max(r[2] for r in res)))
print('largest movement of a word edge: x %.3f pt, y %.3f pt' % (max(r[3] for r in res), max(r[4] for r in res)))
