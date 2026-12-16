"""PDF pages of given master lines. Usage: python3 -I linepages.py book.pdf master.txt line [line ...]
Prints line<TAB>pages (empty when the line's text is not found once)."""
import sys, re
try:
    import pymupdf as fitz
except ImportError:  # PyMuPDF older than 1.24 has only the fitz name
    import fitz
pdf, master = sys.argv[1:3]
d = fitz.open(pdf)
norm = lambda s: re.sub(r'\W+', '', s).lower()
npages = [norm(' '.join(p.get_text().split())) for p in d]
M = open(master, encoding='utf-8').read().split('\n')
def plain(s):
    s = re.sub(r'\\\(.*?\\\)', ' ', s); s = re.sub(r'\\\[.*?\\\]', ' ', s)
    s = re.sub(r'\\[a-zA-Z]+', ' ', s); s = re.sub(r'[{}|*_`#\\]', ' ', s)
    return ' '.join(s.split())
for a in sys.argv[3:]:
    ln = int(a); words = plain(M[ln-1]).split(); hits = set()
    for k in range(0, max(1, len(words) - 4), 3):
        frag = norm(' '.join(words[k:k+6]))
        if len(frag) < 18: continue
        f = [i+1 for i, p in enumerate(npages) if frag in p]
        if len(f) == 1: hits.add(f[0])
    print(ln, ','.join(map(str, sorted(hits))), sep='\t')
