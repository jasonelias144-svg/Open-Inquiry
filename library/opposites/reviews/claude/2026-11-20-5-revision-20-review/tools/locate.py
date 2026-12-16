#!/usr/bin/env python3
"""locate.py OLD_MASTER NEW_MASTER PDF OUT.tsv: for each changed line, find the PDF page(s) holding it.
The line's plain words (markup and math removed) nearest the change are searched in the page texts with
all whitespace, hyphens and non-letters removed; a window of letters is tried at several offsets."""
import sys, re, fitz
A = open(sys.argv[1], encoding='utf-8').read().split('\n'); B = open(sys.argv[2], encoding='utf-8').read().split('\n')
ch = [i for i in range(len(A)) if A[i] != B[i]]
doc = fitz.open(sys.argv[3])
key = lambda s: re.sub(r'[^A-Za-z]', '', s).lower()
pages = [key(p.get_text()) for p in doc]
J = ''.join(pages); starts = []; pos = 0
for t in pages: starts.append(pos); pos += len(t)
import bisect
def page_of(k): return bisect.bisect_right(starts, k)
def plain(s):
    s = re.sub(r'\\\(.*?\\\)|\\\[.*?\\\]|\$[^$]*\$', ' ', s)
    s = re.sub(r'https?://\S+', ' ', s)
    s = re.sub(r'\\[A-Za-z]+', ' ', s)
    return s
out = []; miss = []
for i in ch:
    a, b = A[i], B[i]
    p = 0
    while p < min(len(a), len(b)) and a[p] == b[p]: p += 1
    pk = key(plain(b[:p])); sk = key(plain(b[p:]))
    found = None
    for n in (40, 30, 22, 16):
        for cand in ([pk[-n:]] if len(pk) >= n else []) + ([sk[:n]] if len(sk) >= n else []) + ([key(plain(b))[:n]] if len(key(plain(b))) >= n else []):
            hits = [m.start() for m in re.finditer(re.escape(cand), J)]
            if len(hits) == 1: found = page_of(hits[0]); break
            if len(hits) > 1 and found is None: found = ('many', [page_of(h) for h in hits[:5]])
        if isinstance(found, int): break
    if not isinstance(found, int): miss.append((i + 1, found, b[:120]))
    out.append((i + 1, found if isinstance(found, int) else '', b[:150]))
open(sys.argv[4], 'w', encoding='utf-8').write(''.join(f'{l}\t{p}\t{t}\n' for l, p, t in out))
print('changed lines', len(ch), 'located', len(ch) - len(miss), 'pages', len({p for _, p, _ in out if p}))
for m in miss: print('NOT LOCATED', m)
