#!/usr/bin/env python3
"""urlocc.py MASTER PDF: count printed occurrences of the master's web addresses, page by page
(an address split across two pages is joined with the next page's text): printed whole, or
printed with gaps (found only once spaces are removed)."""
import re, sys
import fitz
M = open(sys.argv[1], encoding='utf-8').read()
urls = sorted(set(u.rstrip('.,;)') for u in re.findall(r'https?://[^\s)<>\]]+', M)), key=len, reverse=True)
pages = [p.get_text() for p in fitz.open(sys.argv[2])]
whole = gapped = 0
gapped_urls = []
for i, t in enumerate(pages):
    nxt = pages[i + 1][:400] if i + 1 < len(pages) else ''
    J = (t + nxt).replace('\n', '')
    N = re.sub(r'\s+', '', t + nxt)
    Jt = t.replace('\n', ''); Nt = re.sub(r'\s+', '', t)
    for u in urls:
        # count occurrences that start on this page
        w = sum(1 for m in re.finditer(re.escape(u), J) if m.start() < len(Jt))
        g = sum(1 for m in re.finditer(re.escape(u), N) if m.start() < len(Nt)) - w
        # avoid counting a shorter address inside a longer one
        whole += w; gapped += max(0, g)
        if g > 0: gapped_urls.append((i + 1, u))
print(f'printed occurrences: whole {whole}, with gaps {gapped}')
for p, u in gapped_urls[:50]: print('  p', p, u)
