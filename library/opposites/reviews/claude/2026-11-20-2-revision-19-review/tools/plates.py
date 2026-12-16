"""Find each full-page figure plate in two PDFs (a page whose second line is "FIGURE N")
and list the plates whose physical page differs.

python3 -I plates.py A.pdf B.pdf
"""
import sys, re, fitz

def plates(path):
    out = {}
    for i, p in enumerate(fitz.open(path)):
        m = re.match(r'[^\n]*\nFIGURE (\d+)\n/\n', p.get_text())
        if m:
            out[int(m.group(1))] = i + 1
    return out

a, b = plates(sys.argv[1]), plates(sys.argv[2])
print('plates found', len(a), len(b))
diff = [(n, a.get(n), b.get(n)) for n in sorted(set(a) | set(b)) if a.get(n) != b.get(n)]
print('plate pages that differ', len(diff), diff)
