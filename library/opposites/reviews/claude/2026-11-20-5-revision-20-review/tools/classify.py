#!/usr/bin/env python3
"""classify.py DIFFERENCES.json OUT.tsv: sort the differences pdfdiff2.py found into
  reflow   the same characters once spaces and hyphens are removed (a line or word broken elsewhere);
  pages    every word on both sides is a number, not a figure-number swap (page numbers that moved);
  swap     every word is a number and each is one of the swaps 4<->5, 14<->15, 33<->34;
  text     everything else, written to OUT.tsv with a header row.
Run with python3 -I."""
import sys, json, re, collections
D = json.load(open(sys.argv[1], encoding='utf-8'))
SW = {'4': '5', '5': '4', '14': '15', '15': '14', '33': '34', '34': '33'}
norm = lambda s: re.sub(r'[-‐\s]', '', s)
count = collections.Counter(); rows = []
for d in D:
    a, b = d['old'], d['new']
    if norm(a) == norm(b): count['reflow'] += 1; continue
    ta, tb = a.split(), b.split()
    if ta and tb and len(ta) == len(tb) and all(re.fullmatch(r'\d+[.,;:)]*', x) for x in ta + tb):
        swap = all(SW.get(x.rstrip('.,;:)')) == y.rstrip('.,;:)') for x, y in zip(ta, tb))
        count['swap' if swap else 'pages'] += 1; continue
    count['text'] += 1; rows.append((d['old_page'], d['new_page'], a, b))
with open(sys.argv[2], 'w', encoding='utf-8') as f:
    f.write('r19_page\tr20_page\tr19_text\tr20_text\n')
    for r in rows: f.write('\t'.join(map(str, r)) + '\n')
print('differences', len(D), dict(count), '| text differences on', len({r[1] for r in rows}), 'Revision 20 pages')
