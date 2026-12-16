# Applies Claude's Revision 15 patch to Master 14 (A Mathematical Theory of Opposites): one style for every symbol.
# Steps, per line from CHAPTER 1 to APPENDIX L (code blocks and multi-line displays untouched):
#   1. fprop15 proposes markup: letters naming objects, formulas outside markup, kets, sets and pairs,
#      letters before a hyphen, named predicates; numbers, units, conventions, labels and articles stay text;
#   2. hand corrections from overrides15.py, each asserted to occur once;
#   3. a formula broken in two by a space is joined: \(a\) \(b\) -> \(a b\);
#   4. Unicode signs inside formulas are written as TeX commands (√9.81 -> \sqrt{9.81}, θ -> \theta).
# Usage: python3 -I fapply15.py MASTER14 OUT_MASTER OUT_REPORT_JSON
import json, sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fprop15, fmark
import overrides15 as OV
fprop15.FORCE = OV.FORCE; fprop15.KEEPR = OV.KEEPR

master, out_master, out_report = sys.argv[1:4]
L = open(master, encoding='utf8').read().split('\n')
start = next(i for i, l in enumerate(L) if l.strip() == 'CHAPTER 1')
stop = next(i for i, l in enumerate(L) if l.strip() == 'APPENDIX L')
code, disp = set(), set(); inb = ind = False
for i, l in enumerate(L):
    n = i + 1
    if l.startswith('```'): inb = not inb; code.add(n); continue
    if inb: code.add(n); continue
    if ind:
        disp.add(n)
        if '\\]' in l: ind = False
        continue
    if '\\[' in l and '\\]' not in l.split('\\[', 1)[1]: ind = True; disp.add(n)

UNI = {'−': '-', '±': '\\pm', '∫': '\\int', '∇': '\\nabla', 'ℏ': '\\hbar', '←': '\\leftarrow', '…': '\\ldots',
       '⊥': '\\perp', '⟨': '\\langle', '⟩': '\\rangle', 'ᵗ': '^{t}'}
def uni_tex(c):
    """Unicode signs inside one formula's TeX become commands; returns (tex, count)."""
    out = []; i = 0; n = 0
    while i < len(c):
        ch = c[i]
        if ch == '√':
            n += 1; i += 1
            if i < len(c) and c[i] == '(':
                d = 0; j = i
                while j < len(c):
                    if c[j] == '(': d += 1
                    elif c[j] == ')':
                        d -= 1
                        if d == 0: break
                    j += 1
                out.append('\\sqrt{' + uni_tex(c[i + 1:j])[0] + '}'); i = j + 1; continue
            m = re.match(r'\\[A-Za-z]+|\d+(?:\.\d+)?|[A-Za-z]', c[i:])
            out.append('\\sqrt{' + m.group(0) + '}'); i += m.end(); continue
        if ch in UNI or ch in fmark.GREEK and fmark.GREEK[ch].startswith('\\'):
            n += 1
            t = UNI.get(ch) or fmark.GREEK[ch]
            out.append(t)
            if re.search(r'\\[A-Za-z]+$', t) and i + 1 < len(c) and re.match(r'[A-Za-z]', c[i + 1]): out.append(' ')
            i += 1; continue
        out.append(ch); i += 1
    return ''.join(out), n

report = []
for i in range(start, stop):
    n = i + 1
    if n in code or n in disp: continue
    old = L[i]; kinds = []
    prev_line = L[i - 1] if L[i - 1].strip() and not L[i - 1].startswith(('|', '```')) and not old.startswith('|') else ''
    next_line = L[i + 1] if L[i + 1].strip() and not L[i + 1].startswith(('|', '```', '\\[')) and not old.startswith('|') else ''
    new, dec = fprop15.propose15(old, n, skip=lambda nn, c: c in OV.KEEP.get(nn, ()), prev_line=prev_line, next_line=next_line)
    marks = [d for d in dec if d.get('mark')]
    if new != old:
        kc = {}
        for d in marks: kc[d['kind']] = kc.get(d['kind'], 0) + 1
        kinds += ['markup-%s:%d' % (k, v) for k, v in sorted(kc.items())]
    if re.search(r'(?<![\\A-Za-z])sqrt\(', re.sub(r'\\\(.*?\\\)', '', old)) and '\\sqrt' in new:
        kinds.append('repair:the square root written as the word sqrt')
    for a, b, why in OV.O.get(n, []):
        assert new.count(a) == 1, (n, a, new)
        new = new.replace(a, b); kinds.append('repair:' + why)
    c = len(re.findall(r'\\\) \\\(', new))
    if c:
        new = re.sub(r'\\\) \\\(', ' ', new); kinds.append('joined:%d' % c)
    # a closing bracket left just outside its formula: \(h(x_{n}\)) -> \(h(x_{n})\)
    nb = [0]
    def fb(m):
        f = re.sub(r'\\[()\[\]{}]', '', m.group(1))
        if f.count('(') == f.count(')') + 1: nb[0] += 1; return '\\(' + m.group(1) + ')\\)'
        return m.group(0)
    new = re.sub(r'\\\(((?:(?!\\[()]).)*)\\\)\)', fb, new)  # one formula, never across two
    if nb[0]: kinds.append('bracket-inside:%d' % nb[0])
    cnt = [0]
    def fu(m):
        t, k = uni_tex(m.group(1)); cnt[0] += k; return '\\(' + t + '\\)'
    new = re.sub(r'\\\((.*?)\\\)', fu, new)
    if cnt[0]: kinds.append('unicode-in-formula:%d' % cnt[0])
    if new != old:
        L[i] = new
        report.append({'line': n, 'old': old, 'new': new, 'kinds': kinds, 'decisions': [d for d in dec if 'at' in d]})
for n in OV.O:
    assert any(r['line'] == n for r in report), ('override not applied', n)
open(out_master, 'w', encoding='utf8').write('\n'.join(L))
json.dump(report, open(out_report, 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('changed lines', len(report))
import collections
c = collections.Counter(k.split(':')[0] for r in report for k in r['kinds'])
print(dict(c))
