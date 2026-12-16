#!/usr/bin/env python3
"""lops.py MASTER: Appendix L consistency. Each figure's 'Operations:' line in L.2 names operations;
L.3 lists, for each operation, its figures. Every pairing must appear in both."""
import sys, re
L = open(sys.argv[1], encoding='utf-8').read().split('\n')
start = max(i for i, l in enumerate(L) if l.strip() == 'APPENDIX L')
opfigs = {}
for l in L[start:]:
    m = re.match(r'(\d+)\. ([^:]+): .*Figures? ([\d, and]+)\.$', l)
    if m: opfigs[m.group(2).strip()] = set(int(x) for x in re.findall(r'\d+', m.group(3)))
names = sorted(opfigs, key=len, reverse=True)
figops = {}; cur = None
for l in L[start:]:
    m = re.match(r'Figure (\d+)\. ', l)
    if m: cur = int(m.group(1)); continue
    m = re.match(r'Operations: (.*)$', l)
    if m and cur is not None:
        t = m.group(1); got = set()
        for n in names:
            if n in t: got.add(n); t = t.replace(n, '#')
        rest = re.sub(r'[#,.\s]|and', '', t)
        if rest: print('unmatched text in Figure', cur, repr(rest))
        figops[cur] = got; cur = None
print('figures', len(figops), 'operations', len(opfigs))
bad = [(f, op) for op, fs in opfigs.items() for f in fs if op not in figops.get(f, ())]
bad += [(f, op) for f, ops in figops.items() for op in ops if f not in opfigs[op]]
print('pairings in only one list:', len(bad), bad[:10])
