#!/usr/bin/env python3
"""urlocc2.py MASTER PDF: printed occurrences of the master's web addresses, counted without
overlap (a shorter address inside a longer printed one is not counted again). Text of all pages
is joined with line breaks removed; 'whole' = found there; 'gapped' = found only once all
whitespace is removed; 'missing' = master address never printed. Also counts master occurrences."""
import re, sys, fitz
M = open(sys.argv[1], encoding='utf-8').read()
murls = [u.rstrip('.,;)') for u in re.findall(r'https?://[^\s)<>\]]+', M)]
urls = sorted(set(murls), key=len, reverse=True)
pages = [p.get_text() for p in fitz.open(sys.argv[2])]
J = ''.join(t.replace('\n', '') for t in pages)
N = re.sub(r'\s+', '', J)
def count(text):
    taken = [False] * len(text); occ = 0; per = {}
    for u in urls:
        for m in re.finditer(re.escape(u), text):
            if any(taken[m.start():m.end()]): continue
            for k in range(m.start(), m.end()): taken[k] = True
            occ += 1; per[u] = per.get(u, 0) + 1
    return occ, per
w, pw = count(J); n, pn = count(N)
print(f'master: {len(murls)} occurrences, {len(urls)} distinct')
print(f'printed whole (no overlap): {w}; with whitespace removed: {n}; so printed with gaps: {n - w}')
print('distinct printed whole', len(pw), '; never printed', [u for u in urls if u not in pn])
extra = {u: pw[u] - murls.count(u) for u in pw if pw[u] != murls.count(u)}
print('addresses printed a different number of times than the master has them:', extra)
