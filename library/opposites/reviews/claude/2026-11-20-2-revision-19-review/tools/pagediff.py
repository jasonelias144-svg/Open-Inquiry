"""List the pages whose body text differs between two PDFs, as runs of pages.

python3 -I pagediff.py A.pdf B.pdf
Running heads (top 50 pt) and folios (bottom 40 pt) are ignored.
"""
import sys, fitz

a, b = fitz.open(sys.argv[1]), fitz.open(sys.argv[2])

def body(p):
    h = p.rect.height
    return ' '.join(bl[4] for bl in p.get_text('blocks') if bl[1] > 50 and bl[3] < h - 40).split()

d = [i + 1 for i in range(min(len(a), len(b))) if body(a[i]) != body(b[i])]
print('pages', len(a), len(b), '| pages whose body text differs:', len(d))
runs = []
for p in d:
    if runs and p == runs[-1][1] + 1:
        runs[-1][1] = p
    else:
        runs.append([p, p])
print('runs:', ', '.join(f'{x}-{y}' if x != y else str(x) for x, y in runs))
