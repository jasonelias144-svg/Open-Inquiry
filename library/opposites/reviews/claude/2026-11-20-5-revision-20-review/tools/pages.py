#!/usr/bin/env python3
"""pages.py TEXT_DIFFS.tsv LOCATED.tsv MASTER_20.txt PDF OUT.tsv DIFFERENCES.json: the pages of the Revision 20 PDF
that the round changed, each with the reasons it is on the list:
  text     a text difference found by pdfdiff2.py/classify.py lies there;
  line     a changed master line was placed there by locate.py;
  near     a changed line locate.py could not place (its letters are mostly inside formulas or
           tables) lies near a neighbouring line that is placed there: that page and the pages
           before and after it;
  atlas    a changed Appendix L line (its words also occur on a plate or elsewhere, so locate.py
           found it more than once) lies there: its occurrence on or after Appendix L's first page;
  plate    one of the six plates whose printed number was swapped;
  swap     a swapped figure number (4/5, 14/15, 33/34) is printed there (from DIFFERENCES.json).
Run with python3 -I; needs PyMuPDF."""
import sys, re, bisect, collections, fitz
diffs, located, master, pdf, out, alldiffs = sys.argv[1:7]
doc = fitz.open(pdf)
key = lambda s: re.sub(r'[^A-Za-z]', '', s).lower()
texts = [p.get_text() for p in doc]
pages = [key(t) for t in texts]; J = ''.join(pages); starts = []; pos = 0
for t in pages: starts.append(pos); pos += len(t)
pg = lambda k: bisect.bisect_right(starts, k)
M = open(master, encoding='utf-8').read().split('\n')
L_line = max(i for i, l in enumerate(M) if l.strip() == 'APPENDIX L') + 1
L_page = min(i + 1 for i, t in enumerate(texts) if re.search(r'^Appendix L\s*$', t, re.M) and 'Atlas of Figures' in t and i > 900)
why = collections.defaultdict(set)
for l in open(diffs, encoding='utf-8').read().split('\n')[1:]:
    if l: why[int(l.split('\t')[1])].add('text')
unplaced = []
for l in open(located, encoding='utf-8'):
    n, p, _ = l.rstrip('\n').split('\t', 2)
    if p: why[int(p)].add('line')
    else: unplaced.append(int(n))
plain = lambda s: key(re.sub(r'\\\(.*?\\\)|\\[A-Za-z]+', '', s))
for n in unplaced:
    if n > L_line:
        k = plain(M[n - 1])[:30]
        hits = [pg(m.start()) for m in re.finditer(re.escape(k), J)] if len(k) >= 12 else []
        hits = [h for h in hits if h >= L_page]
        if hits: why[hits[0]].add('atlas'); continue
        print('atlas line not found:', n)
        continue
    for d in range(1, 40):
        found = None
        for j in (n - 1 - d, n - 1 + d):
            if 0 <= j < len(M):
                k = plain(M[j])
                if len(k) >= 30:
                    h = [m.start() for m in re.finditer(re.escape(k[:30]), J)]
                    if len(h) == 1: found = pg(h[0]); break
        if found:
            for q in (found - 1, found, found + 1): why[q].add('near')
            break
    else: print('no neighbour for line', n)
for i, t in enumerate(texts):
    m = re.search(r'^FIGURE (\d+)\n/\n', t, re.M)
    if m and int(m.group(1)) in (4, 5, 14, 15, 33, 34): why[i + 1].add('plate')
import json
SW = {'4': '5', '5': '4', '14': '15', '15': '14', '33': '34', '34': '33'}
for d in json.load(open(alldiffs, encoding='utf-8')):
    ta, tb = d['old'].split(), d['new'].split()
    if ta and tb and len(ta) == len(tb) and all(re.fullmatch(r'\d+[.,;:)]*', x) for x in ta + tb) \
            and all(SW.get(x.rstrip('.,;:)')) == y.rstrip('.,;:)') for x, y in zip(ta, tb)):
        why[d['new_page']].add('swap')
with open(out, 'w') as f:
    f.write('page\treasons\n')
    for p in sorted(why): f.write(f'{p}\t{",".join(sorted(why[p]))}\n')
c = collections.Counter(r for v in why.values() for r in v)
print('pages', len(why), '| pages per reason', dict(c), '| Appendix L starts on page', L_page)
