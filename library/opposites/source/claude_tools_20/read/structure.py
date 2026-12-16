"""Contents, chapter openings and running heads against each other and the master.
python3 -I structure.py pages.json master.txt"""
import sys, json, re
P = json.load(open(sys.argv[1])); L = open(sys.argv[2], encoding='utf-8').read().split('\n')
norm = lambda s: ' '.join(s.replace('’', "'").split())
# master titles
mt = {}
for i, l in enumerate(L):
    m = re.fullmatch(r'(CHAPTER (\d+)|APPENDIX ([A-M]))', l.strip())
    if m: mt[m.group(2) or m.group(3)] = norm(L[i + 1])
# chapter openings in the PDF
op = {}
for i, p in enumerate(P):
    m = re.match(r'(Chapter (\d+)|Appendix ([A-M]))\n\n(.+?)\n\n', p['text'], re.S)
    if m and not p['head']:
        op[m.group(2) or m.group(3)] = (i + 1, norm(m.group(4)))
print('openings found', len(op), 'of', len(mt))
for k in mt:
    if k not in op: print('  no opening page for', k)
    elif op[k][1] != mt[k]: print('  title differs', k, '| master:', mt[k], '| page', op[k][0], ':', op[k][1])
# contents
toc = norm(' '.join(P[i]['text'] for i in range(2, 9)).replace('\n', ' '))
ent = []
for i in range(2, 9):
    ent += re.findall(r'(?:^|\n\n)(\d+|[A-M]|[IVX]+)\n(.+?)\n(\d+)(?=\n|$)', P[i]['text'], re.S)
parts = [e for e in ent if re.fullmatch(r'[IVX]+', e[0]) and e[1].isupper()]
ent = [e for e in ent if e not in parts]
print('contents entries', len(ent), '+ parts', len(parts))
for k, t, pg in ent:
    t = norm(t)
    if k not in mt: print('  contents key not in master', k, t); continue
    if t != mt[k]: print('  contents title differs', k, '|', t, '| master:', mt[k])
    if k in op and int(pg) != op[k][0]: print('  contents page differs', k, pg, 'actual', op[k][0])
# running heads
cur = None; bad = 0; order = sorted(op.items(), key=lambda x: x[1][0])
starts = [(v[0], k) for k, v in order]
for i, p in enumerate(P):
    pg = i + 1
    owner = None
    for s, k in starts:
        if s <= pg: owner = k
    h = p['head']
    if not h or h.startswith('A MATHEMATICAL'): continue
    m = re.match(r'(Chapter (\d+)|Appendix ([A-M]))\. (.*)', h)
    if not m: print('  odd head p%d: %r' % (pg, h)); bad += 1; continue
    k = m.group(2) or m.group(3)
    if k != owner: print('  head p%d names %s, page is in %s' % (pg, k, owner)); bad += 1
    elif norm(m.group(4)) != mt[k]: print('  head p%d title %r vs master %r' % (pg, m.group(4), mt[k])); bad += 1
print('running-head problems', bad)
