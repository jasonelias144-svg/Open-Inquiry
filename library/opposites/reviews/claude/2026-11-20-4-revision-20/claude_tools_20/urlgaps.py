#!/usr/bin/env python3
"""urlgaps.py MASTER PDF: for every web address in the master, report whether the PDF prints it
whole (found in the page text with line breaks removed) or only with gaps (found only once
spaces are also removed). Run with python3 -I."""
import re, sys
import fitz
M = open(sys.argv[1], encoding='utf-8').read()
urls = sorted(set(u.rstrip('.,;)') for u in re.findall(r'https?://[^\s)<>\]]+', M)))
doc = fitz.open(sys.argv[2])
joined, nospace = [], []
for p in doc:
    t = p.get_text()
    joined.append(t.replace('\n', ''))
    nospace.append(re.sub(r'\s+', '', t))
J = ''.join(joined); N = ''.join(nospace)
whole = gapped = missing = 0
gaps = []
for u in urls:
    if u in J:
        whole += 1
    elif u in N:
        gapped += 1
        i = N.index(u)
        gaps.append(u)
    else:
        missing += 1
print(f'addresses {len(urls)}: printed whole {whole}, with gaps {gapped}, not found {missing}')
for u in gaps[:40]:
    print('  gap:', u)
