"""Build Master 19 from Master 18: explicit edits (edits_a..d) then rule passes.
Writes m19.txt, PATCH_19.tsv (line, row, old line, new line) and a log of every rule edit.
Usage: python3 -I make19.py master18 outdir pdf"""
import sys, re, os, importlib.util
src, out, pdf = sys.argv[1:4]
here = os.path.dirname(os.path.abspath(__file__))
def load(n):
    s = importlib.util.spec_from_file_location(n, os.path.join(here, n + '.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
M18 = open(src, encoding='utf-8').read().split('\n')
W = list(M18)
rowof = {}
log = []
def edit(n, old, new, count, row, kind='explicit'):
    l = W[n-1]
    c = l.count(old)
    assert c == count, (n, old[:60], c, count)
    W[n-1] = l.replace(old, new)
    rowof.setdefault(n, set()).add(row)
    log.append((kind, n, row, old, new))
for part in ('edits_a', 'edits_b', 'edits_c', 'edits_d', 'edits_e'):
    for e in load(part).E: edit(*e)

MATH = re.compile(r'\\\(.*?\\\)')
def outside(l):
    """spans of l outside inline math"""
    spans = []; pos = 0
    for m in MATH.finditer(l):
        spans.append((pos, m.start())); pos = m.end()
    spans.append((pos, len(l)))
    return spans
def sub_outside(l, pat, rep):
    res = []; pos = 0
    for m in MATH.finditer(l):
        res.append(re.sub(pat, rep, l[pos:m.start()])); res.append(m.group(0)); pos = m.end()
    res.append(re.sub(pat, rep, l[pos:]))
    return ''.join(res)
def rule(n, new, row, kind):
    if new != W[n-1]:
        log.append((kind, n, row, W[n-1], new)); W[n-1] = new; rowof.setdefault(n, set()).add(row)

disp = set(); d = False
for i, l in enumerate(M18, 1):
    s = l.strip()
    if s.startswith('\\['): d = True
    if d: disp.add(i)
    if d and s.endswith('\\]'): d = False

# R100: game letters and payoff pairs in Chapters 36, 39, 109
for n in list(range(12172, 12186)) + list(range(12739, 12751)) + list(range(27876, 27888)):
    if n in (12737,): continue
    l = W[n-1]
    l2 = sub_outside(l, r'(?<![\w\\(])(CC|CD|DC|DD|C|D)(?![\w)])', r'\\(\1\\)')
    l2 = sub_outside(l2, r'(?<![\w\\])\((\d),(\d)\)', r'\\((\1,\2)\\)')
    rule(n, l2, 100, 'game')

# R105: Mira/Sol sets and tuples outside math, outside displays
W_ = r'(?:Mira|Sol|Rao|[a-z]+(?:-[a-z]+)*|[A-Z][a-z]+)'
NAME = re.compile(r'(?<![\w\\])([{(])((?:\s*' + W_ + r'\s*,)*\s*(?:Mira|Sol|Rao)\s*(?:,\s*' + W_ + r'\s*)*)([})])')
def item(t):
    t = t.strip()
    return t if len(t) == 1 else r'\text{%s}' % t
def mira(m):
    o, body, c = m.groups()
    if (o == '{') != (c == '}'): return m.group(0)
    inner = ','.join(item(t) for t in body.split(','))
    return (r'\(\{' + inner + r'\}\)') if o == '{' else (r'\((' + inner + r')\)')
for n in range(1, len(W) + 1):
    if n in disp: continue
    l = W[n-1]
    if 'Mira' not in l and 'Sol' not in l: continue
    if re.match(r'^\[\d+\] ', l): continue
    rule(n, sub_outside(l, NAME, mira), 105, 'mirasol')

# R105: names of people inside formulas in one style, \text{Mira}, as in the prose and in most displays
for n in range(1, len(W) + 1):
    rule(n, re.sub(r'\\mathrm\{(Mira|Sol|Rao)\}', r'\\text{\1}', W[n-1]), 105, 'names')

# R108: yin/yang convention
for n in range(1, len(W) + 1):
    if '0=yin and 1=yang' in W[n-1]:
        rule(n, W[n-1].replace('0=yin and 1=yang', '0 for yin and 1 for yang'), 108, 'yinyang')

# R67: BWV 1080 with a no-break space
for n in range(1, len(W) + 1):
    if 'BWV1080' in W[n-1]:
        parts = re.split(r'(https?://\S+)', W[n-1])
        rule(n, ''.join(x if x.startswith('http') else x.replace('BWV1080', 'BWV\u00a01080') for x in parts), 67, 'bwv')

# R45: appendix plates are located in appendices
for n in range(1, len(W) + 1):
    l = W[n-1]
    if re.search(r'Chapter [A-M], page \d+', l):
        rule(n, re.sub(r'Chapter ([A-M]), page', r'Appendix \1, page', l), 45, 'appendixloc')

# R111: register entry titles bold, field labels italic (Appendix G); glossary headwords bold (Appendix I)
a = M18.index('APPENDIX G'); b = M18.index('APPENDIX H'); c = M18.index('APPENDIX I'); e = M18.index('APPENDIX J')
for n in range(a + 1, b + 1):
    l = W[n-1]
    m = re.match(r'^(G\d\d — .+)$', l)
    if m: rule(n, '**' + m.group(1) + '**', 111, 'register'); continue
    m = re.match(r'^(Statement and conditions:|Status and support:|Location:)(.*)$', l)
    if m: rule(n, '*' + m.group(1) + '*' + m.group(2), 111, 'register')
for n in range(c + 1, e + 1):
    l = W[n-1]
    m = re.match(r'^([A-Z][A-Za-z ()-]*?) — (.*)$', l)
    if m: rule(n, '**' + m.group(1) + '** — ' + m.group(2), 111, 'glossary')

# R36: split formulas joined (list from split_formulas.tsv)
SEP = {',': ',', ':': ':', ',...,': r',\ldots,', ',…,': r',\ldots,', '…': r'\ldots '}
seen = {}
for row in open(os.path.join(here, '..', 'split_formulas.tsv'), encoding='utf-8').read().split('\n'):
    if not row: continue
    n, sep = int(row.split('\t')[0]), row.split('\t')[1]
    seen.setdefault(n, set()).add(sep)
for n, seps in sorted(seen.items()):
    l = W[n-1]
    for sep in sorted(seps, key=len, reverse=True):
        pat = re.compile(r'\\\(((?:(?!\\[()]).)*?)\\\)' + re.escape(sep) + r'\\\(((?:(?!\\[()]).)*?)\\\)')
        rel = re.compile(r'=|<|>|\\leq|\\geq|\\neq|\\ne\b|\\le\b|\\ge\b')
        pos = 0
        while True:
            m = pat.search(l, pos)
            if not m: break
            x, y = m.groups()
            if sep == ',' and rel.search(x) and rel.search(y):
                # two clauses: keep two formulas, with a space after the comma (row 109's rule)
                rep = '\\(' + x + '\\), '; l = l[:m.start()] + rep + '\\(' + y + '\\)' + l[m.end():]; pos = m.start() + len(rep)
            else:
                l = l[:m.start()] + '\\(' + x + SEP[sep] + y + '\\)' + l[m.end():]; pos = m.start()
    rule(n, l, 36, 'split')

# R109: clause commas inside one formula -> separate formulas
def split_top(s):
    depth = 0; parts = []; cur = ''
    for ch in s:
        if ch in '{([': depth += 1
        elif ch in '})]': depth -= 1
        if ch == ',' and depth == 0: parts.append(cur); cur = ''
        else: cur += ch
    parts.append(cur); return parts
for row in open(os.path.join(here, '..', 'mathcomma.tsv'), encoding='utf-8').read().split('\n')[1:]:
    if not row: continue
    n, f = row.split('\t', 1); n = int(n)
    old = '\\(' + f + '\\)'
    if old not in W[n-1]: continue          # already changed by an explicit edit
    new = '\\), \\('.join(p.strip() for p in split_top(f))
    rule(n, W[n-1].replace(old, '\\(' + new + '\\)', 1), 109, 'mathcomma')

# R78/R118: sets, intervals, tuples and number lists written as plain text -> formulas
fence = set(); f = False
for i, l in enumerate(M18, 1):
    if l.startswith('```'): f = not f; fence.add(i); continue
    if f: fence.add(i)
pm = load('plainmath')
for n, o, nw in pm.apply(W, disp | fence):
    log.append(('plainmath', n, 118, o, nw)); rowof.setdefault(n, set()).update({78, 118})

# R63: references ending "URL ." -> bare URL
for n in range(1, len(W) + 1):
    l = W[n-1]
    if re.match(r'^\[\d+\] ', l) and l.endswith(' .') and re.search(r'https?://\S+ \.$', l):
        rule(n, l[:-2], 63, 'refdot')

# R72: American spelling, outside references, quotations and titles
SP = [('labelled', 'labeled'), ('labelling', 'labeling'), ('Labelled', 'Labeled'), ('cancelling', 'canceling'), ('cancelled', 'canceled'),
      ('centimetres', 'centimeters'), ('centimetre', 'centimeter'), ('millimetres', 'millimeters'), ('millimetre', 'millimeter'),
      ('kilometres', 'kilometers'), ('kilometre', 'kilometer'), ('metres', 'meters'), ('metre', 'meter'), ('Metre', 'Meter'),
      ('signalling', 'signaling'), ('colour', 'color'), ('Colour', 'Color'), ('modelling', 'modeling'), ('modelled', 'modeled'),
      ('grey', 'gray'), ('Grey', 'Gray'), ('catalogue', 'catalog'), ('programme', 'program'), ('centre', 'center'), ('Centre', 'Center'),
      ('centres', 'centers'), ('licence', 'license'),
      ('Cancelling', 'Canceling'), ('Cancelled', 'Canceled'), ('Signalling', 'Signaling'), ('Centimetre', 'Centimeter'), ('Modelling', 'Modeling'),
      ('Labelling', 'Labeling'), ('Programme', 'Program'), ('Catalogue', 'Catalog'), ('Licence', 'License')]
for n in range(1, len(W) + 1):
    l = W[n-1]
    if re.match(r'^\[(\d+|[A-M]\d)\] ', l): continue
    new = l
    for a_, b_ in SP:
        new = sub_outside(new, r'(?<![\w/])' + a_ + r'(?![\w/])', b_)
    # leave quoted titles alone: restore any change inside “...”
    if new != l:
        qs = re.findall(r'“[^”]*”', l)
        for q in qs:
            qn = q
            for a_, b_ in SP: qn = re.sub(r'(?<![\w/])' + a_ + r'(?![\w/])', b_, qn)
            new = new.replace(qn, q)
    rule(n, new, 72, 'spelling')

# atlas: page numbers measured in the Revision 18 complete edition (L.2 entries and L.4 register);
# the Revision 19 build replaces them with its own (atlas_writeback.py)
aw = load('atlas_writeback')
pages = aw.pages_from_pdf(pdf)
assert sorted(pages) == list(range(1, 117)), len(pages)
for n, o, nw in aw.write(W, pages):
    log.append(('atlaspage', n, 0, o, nw)); rowof.setdefault(n, set()).add(0)

os.makedirs(out, exist_ok=True)
assert len(W) == len(M18)
open(os.path.join(out, 'A_Mathematical_Theory_of_Opposites_Master_19.txt'), 'w', encoding='utf-8').write('\n'.join(W))
with open(os.path.join(out, 'PATCH_19.tsv'), 'w', encoding='utf-8') as f:
    f.write('line\trows\tmaster18\tmaster19\n')
    for n in range(1, len(W) + 1):
        if W[n-1] != M18[n-1]:
            f.write('%d\t%s\t%s\t%s\n' % (n, ','.join(map(str, sorted(rowof.get(n, [])))), M18[n-1], W[n-1]))
with open(os.path.join(out, 'EDIT_LOG_19.tsv'), 'w', encoding='utf-8') as f:
    f.write('kind\tline\trow\told\tnew\n')
    for k, n, r, o, nw in log: f.write('%s\t%d\t%s\t%s\t%s\n' % (k, n, r, o, nw))
from collections import Counter
print('lines changed:', sum(1 for x, y in zip(M18, W) if x != y), '| edits by kind:', dict(Counter(k for k, *_ in log)))
