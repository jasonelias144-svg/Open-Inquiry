"""Check that every cross-reference in the master names something that exists.
python3 -I xrefs.py master.txt
Targets: chapters (CHAPTER N), appendices (APPENDIX X), sections (a line "N.M Title" or "X.N Title"),
labelled claims (**Kind N.M.K ...**), figures (### Figure N. / Figure N. Title in Appendix L).
References: Chapter(s) N[–M], Section(s)/§ N.M, Appendix X[.N], Kind N.M.K, Figure(s) N."""
import sys, re, collections
L = open(sys.argv[1], encoding='utf-8').read().split('\n')
chap, app, sec, labels, figs = {}, {}, {}, collections.defaultdict(list), set()
for i, l in enumerate(L):
    m = re.fullmatch(r'CHAPTER (\d+)', l.strip())
    if m: chap[int(m.group(1))] = (i + 1, L[i + 1].strip())
    m = re.fullmatch(r'APPENDIX ([A-M])', l.strip())
    if m: app[m.group(1)] = (i + 1, L[i + 1].strip())
    m = re.fullmatch(r'((?:\d+|[A-M])\.\d+) ([A-Z].{2,120})', l.strip())
    if m and not l.strip().endswith('.') : sec.setdefault(m.group(1), (i + 1, m.group(2)))
    for m in re.finditer(r'\*\*(Definition|Result|Theorem|Lemma|Proposition|Corollary|Example|Remark|Convention|Notation) ((?:\d+|[A-M])\.\d+(?:\.\d+)?)', l):
        labels[(m.group(1), m.group(2))].append(i + 1)
    m = re.match(r'(?:#+ )?Figure (\d+)\. ', l)
    if m: figs.add(int(m.group(1)))
print('chapters', len(chap), 'appendices', len(app), 'sections', len(sec), 'labels', len(labels), 'figures', len(figs))
dups = {k: v for k, v in labels.items() if len(v) > 1}
print('labels defined twice:', dups)
bad = []
def chk(kind, key, line, text):
    ok = {'chap': lambda k: int(k) in chap, 'app': lambda k: k in app, 'sec': lambda k: k in sec,
          'fig': lambda k: int(k) in figs}.get(kind, lambda k: (kind, k) in labels)(key)
    if not ok: bad.append((line, kind, key, text))
for i, l in enumerate(L):
    if l.startswith('|') and False: continue
    s = re.sub(r'https?://\S+', '', l)
    for m in re.finditer(r'\bChapters? (\d+)(?:\s*(?:–|-|to|and|,)\s*(\d+))?', s):
        chk('chap', m.group(1), i + 1, m.group(0))
        if m.group(2): chk('chap', m.group(2), i + 1, m.group(0))
    for m in re.finditer(r'(?:\bSections? |§\s?)((?:\d+|[A-M])\.\d+)\b', s):
        chk('sec', m.group(1), i + 1, m.group(0))
    for m in re.finditer(r'\bAppendix ([A-M])\b(?:\.(\d+))?', s):
        chk('app', m.group(1), i + 1, m.group(0))
    for m in re.finditer(r'\bAppendices ([A-M])(?:\s*(?:–|-|and|,)\s*([A-M]))?', s):
        chk('app', m.group(1), i + 1, m.group(0))
        if m.group(2): chk('app', m.group(2), i + 1, m.group(0))
    for m in re.finditer(r'\b(Definition|Result|Theorem|Lemma|Proposition|Corollary) ((?:\d+|[A-M])\.\d+\.\d+)\b', s):
        if not s[m.start()-2:m.start()] == '**':
            chk(m.group(1), m.group(2), i + 1, m.group(0))
    for m in re.finditer(r'\bFigures? (\d+)(?:\s*(?:–|-|and|,)\s*(\d+))?', s):
        chk('fig', m.group(1), i + 1, m.group(0))
        if m.group(2): chk('fig', m.group(2), i + 1, m.group(0))
print('references that name nothing:', len(bad))
for b in bad: print('  line %d: %s %s  [%s]' % b)
