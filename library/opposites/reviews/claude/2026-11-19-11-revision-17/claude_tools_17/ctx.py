"""Show where terms occur in a master: chapter, line, and the sentence around each hit.
Usage: python3 -I ctx.py MASTER MAXHITS term [term ...]   (case-insensitive, whole phrase)"""
import re, sys
path, mx, terms = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
L = open(path, encoding='utf-8').read().split('\n')
chap = []; c = '-'
for ln in L:
    m = re.match(r'^(CHAPTER \d+|APPENDIX [A-Z])$', ln)
    if m: c = m.group(1).replace('CHAPTER ', 'Ch').replace('APPENDIX ', 'App')
    chap.append(c)
for t in terms:
    rx = re.compile(r'(?<![\w-])' + re.escape(t) + r'(?![\w-])', re.I)
    hits = [(i, m) for i, ln in enumerate(L) for m in rx.finditer(ln)]
    chs = sorted(set(chap[i] for i, _ in hits), key=lambda x: (x[:2], int(x[2:]) if x[2:].isdigit() else 0))
    print(f'=== "{t}": {len(hits)} hits in {len(chs)} places: {" ".join(chs[:40])}')
    for i, m in hits[:mx]:
        ln = L[i]; a = max(0, ln.rfind('. ', 0, m.start()) + 2); b = ln.find('. ', m.end()); b = len(ln) if b < 0 else b + 1
        print(f'  {chap[i]}:{i+1}: {ln[a:b][:230]}')
