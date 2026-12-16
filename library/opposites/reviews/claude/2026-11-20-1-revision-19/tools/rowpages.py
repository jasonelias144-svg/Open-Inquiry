"""For each read_log row: find the PDF pages of the master lines it cites, and compare with the pages it states.
Usage: python3 -I rowpages.py book.pdf master.txt read_log.tsv"""
import sys, re
try:
    import pymupdf as fitz
except ImportError:  # PyMuPDF older than 1.24 has only the fitz name
    import fitz
pdf, master, log = sys.argv[1:4]
d = fitz.open(pdf)
pages = [' '.join(p.get_text().split()) for p in d]
norm = lambda s: re.sub(r'\W+', '', s).lower()
npages = [norm(t) for t in pages]
M = open(master, encoding='utf-8').read().split('\n')
def plain(s):
    s = re.sub(r'\\\(.*?\\\)', ' ', s); s = re.sub(r'\\\[.*?\\\]', ' ', s)
    s = re.sub(r'\\[a-zA-Z]+', ' ', s); s = re.sub(r'[{}|*_`#\\]', ' ', s)
    return ' '.join(s.split())
def find(ln):
    t = plain(M[ln-1])
    words = t.split()
    hits = set()
    for k in range(0, max(1, len(words) - 6), 4):
        frag = norm(' '.join(words[k:k+7]))
        if len(frag) < 25: continue
        found = [i+1 for i, p in enumerate(npages) if frag in p]
        if len(found) == 1: hits.add(found[0])
        if len(hits) >= 1 and k > 12: break
    return hits
rows = [l.split('\t') for l in open(log, encoding='utf-8').read().split('\n')[1:] if l]
bad = 0
for r in rows:
    stated = set(int(x) for x in re.findall(r'\b(\d{1,4})\b', r[0]) if 1 <= int(x) <= len(d))
    lines = [int(x) for x in re.findall(r'\b(\d{3,5})\b', r[2]) if 300 <= int(x) <= len(M)]
    if not lines or not stated: continue
    found = set()
    for ln in lines[:12]: found |= find(ln)
    if found and not (found & stated):
        bad += 1
        print('stated', r[0][:40], '| found', sorted(found)[:8], '| lines', lines[:6], '|', r[3][:60])
print(bad, 'rows whose stated pages share none of the found pages')
