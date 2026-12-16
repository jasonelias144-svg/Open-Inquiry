"""Tables split across a page: the continuation page starts with a repeated header line.
Usage: python3 -I splittables.py book.pdf master.txt out.tsv"""
import sys, re
try:
    import pymupdf as fitz
except ImportError:  # PyMuPDF older than 1.24 has only the fitz name
    import fitz
pdf, master, out = sys.argv[1:4]
d = fitz.open(pdf)
def lines(p):
    res = []
    for b in d[p].get_text('dict')['blocks']:
        for l in b.get('lines', []):
            t = ' '.join(''.join(s['text'] for s in l['spans']).split())
            if t and l['bbox'][1] > 70 and l['bbox'][3] < 770:
                res.append((round(l['bbox'][1], 1), t))
    res.sort()
    return res
# master tables: header cells and body-row count
M = open(master, encoding='utf-8').read().split('\n')
tables = []
i = 0
while i < len(M) - 1:
    if M[i].startswith('|') and re.match(r'^\|\s*:?-{3}', M[i+1]):
        hdr = [c.strip() for c in M[i].strip('|').split('|')]
        j = i + 2; n = 0
        while j < len(M) and M[j].startswith('|'):
            n += 1; j += 1
        tables.append((i+1, hdr, n)); i = j
    else:
        i += 1
def plain(s):
    s = re.sub(r'\\\((.*?)\\\)', r'\1', s)
    s = re.sub(r'\\[a-zA-Z]+', '', s)
    return re.sub(r'[{}\\$]', '', s).strip()
rows = []
prev = lines(0)
for p in range(1, len(d)):
    cur = lines(p)
    if cur and prev:
        first_y = cur[0][0]
        # header lines at the top of this page (same y band as the first line)
        top = [t for y, t in cur if y - first_y < 2.5]
        prevtexts = set(t for y, t in prev)
        hit = [t for t in top if t in prevtexts and len(t) > 3]
        if hit:
            # find the master table whose header cells all occur in the hit line
            cand = []
            for ln, hdr, n in tables:
                h = [plain(c) for c in hdr if plain(c)]
                if h and all(x.split()[0] in hit[0] for x in h if x.split()):
                    cand.append((ln, n))
            rows.append((p, p+1, hit[0][:70], cand[:4]))
    prev = cur
with open(out, 'w', encoding='utf-8') as f:
    f.write('pages\theader line\tmaster tables (line, body rows)\n')
    for a, b, t, c in rows:
        f.write(f'{a}-{b}\t{t}\t{c}\n')
print(len(rows), 'split tables;', len(tables), 'tables in master')
