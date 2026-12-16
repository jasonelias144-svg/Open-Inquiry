# Applies Claude's Revision 14 patch to Master 13 (A Mathematical Theory of Opposites).
# Steps, per line from CHAPTER 1 to APPENDIX L (code blocks and multi-line displays untouched):
#   1. formula markup proposed by fmark.py on candidate lines (spans judged to be text are skipped);
#   2. digit subscripts restored inside markup on listed lines (x1 -> x_{1});
#   3. spaces restored between a word and a number that were lost before Master 01 (at6 -> at 6);
#   4. a space restored after a comma that runs into a word, outside brackets (pitches,durations);
#   5. hand corrections from overrides14.py, each asserted.
# Usage: python3 -I fapply14.py MASTER13 lines.json OUT_MASTER OUT_REPORT_JSON
import json, sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fmark
import overrides14 as OV

master, lines_json, out_master, out_report = sys.argv[1:5]
L = open(master, encoding='utf8').read().split('\n')
start = next(i for i, l in enumerate(L) if l.strip() == 'CHAPTER 1')
stop = next(i for i, l in enumerate(L) if l.strip() == 'APPENDIX L')

# lines inside fenced code blocks or multi-line displays (1-based)
code, disp = set(), set()
inb = False; ind = False
for i, l in enumerate(L):
    n = i + 1
    if l.startswith('```'): inb = not inb; code.add(n); continue
    if inb: code.add(n); continue
    if ind:
        disp.add(n)
        if '\\]' in l: ind = False
        continue
    if '\\[' in l and '\\]' not in l.split('\\[', 1)[1]: ind = True; disp.add(n)

cand = set(json.load(open(lines_json))['outside'])
fmark.SKIP = lambda line, orig: orig in OV.SKIP_ALWAYS or orig in OV.SKIP.get(line, ())

def split_mark(s):
    """Split s into [(is_protected, text)], protecting \\( \\), \\[ \\] and URLs."""
    out = []; pos = 0
    for m in re.finditer(r'\\\(.*?\\\)|\\\[.*?\\\]|https?://\S+', s):
        if m.start() > pos: out.append((False, s[pos:m.start()]))
        out.append((True, m.group(0))); pos = m.end()
    if pos < len(s): out.append((False, s[pos:]))
    return out

SUBPAT = re.compile(r"(?<![\\\w{}^_])((?:\\(?:theta|pi|varepsilon))|[A-Za-z])([0-9]+)(?![0-9.])")
def subfix(s, n):
    excl = OV.SUBFIX_EXCLUDE.get(n, ())
    cnt = [0]
    def inner(m):
        if m.group(0) in excl: return m.group(0)
        cnt[0] += 1
        return m.group(1) + '_{' + m.group(2) + '}'
    parts = []
    for prot, t in split_mark(s):
        if prot and t.startswith('\\('):
            body = t[2:-2]
            # leave \mathrm{...}, \operatorname{...}, \text{...} contents alone
            pieces = re.split(r'(\\(?:mathrm|operatorname|text)\{[^}]*\})', body)
            body = ''.join(p if p.startswith('\\') and '{' in p and p.split('{')[0] in ('\\mathrm', '\\operatorname', '\\text') else SUBPAT.sub(inner, p) for p in pieces)
            t = '\\(' + body + '\\)'
        parts.append(t)
    return ''.join(parts), cnt[0]

EN2 = {'at', 'by', 'to', 'is', 'in', 'of', 'be', 'or', 'on', 'as', 'an'}
GLUE = re.compile(r'(?<![\w\\])([A-Za-z]*[a-z]{2,}|[A-Z][a-z])(?=[0-9]|[−+][A-Za-z0-9])')
def unglue(s):
    cnt = [0]
    def rep(m):
        w = m.group(1)
        if len(w) == 2 and w.lower() not in EN2: return w
        if w in OV.UNGLUE_KEEP: return w
        cnt[0] += 1
        LOG.append((w + m.string[m.end():m.end() + 6], w + ' ' + m.string[m.end():m.end() + 6]))
        return w + ' '
    parts = []
    for prot, t in split_mark(s):
        parts.append(t if prot else GLUE.sub(rep, t))
    return ''.join(parts), cnt[0]

def comma_fix(s):
    cnt = [0]
    parts = []; depth = 0
    for prot, t in split_mark(s):
        if prot: parts.append(t); continue
        o = []
        for k, ch in enumerate(t):
            if ch in '([{⟨': depth += 1
            elif ch in ')]}⟩': depth = max(0, depth - 1)
            o.append(ch)
            if ch == ',' and depth == 0 and k > 0 and not t[k - 1].isspace() and re.match(r'[A-Za-z“][a-z]{2,}', t[k + 1:]):
                o.append(' '); cnt[0] += 1
                LOG.append((t[max(0, k - 12):k + 1] + t[k + 1:k + 11], t[max(0, k - 12):k + 1] + ' ' + t[k + 1:k + 11]))
        parts.append(''.join(o))
    return ''.join(parts), cnt[0]


UNIT = r'(?:m/s\^\{2\}|m\^\{2\}/s|m\^\{3\}/s|W/m\^\{2\}|N\\cdot m|N\\cdot s|m/s|N/m|rad/s|m|s\^\{-1\}|s|kg|N|J|W|Pa|Hz|cm)'
NUM = r'[-+]?(?:\d+(?:\.\d+)?|\d*\.\d+)(?:\\times10\^\{[-−]?\d+\})?|(?:\(\d+/\d+\)|\d+/\d+)\\times10\^\{[-−]?\d+\}|10\^\{[-−]?\d+\}|√\d+(?:\.\d+)?'
PART = re.compile(r'^(.*?)(' + NUM + r')\s+(' + UNIT + r')$')
def unit_text(u):
    return u.replace('^{2}', '²').replace('^{3}', '³').replace('^{-1}', '⁻¹').replace('\\cdot ', '·').replace('\\cdot', '·')
def units_out(s):
    """A unit typed inside a formula moves out as upright text: \\(h=1 m\\) -> \\(h=1\\) m."""
    cnt = [0]
    def fix(m):
        parts = [p.strip() for p in re.split(r',\s*', m.group(1))]
        if not any(PART.match(p) for p in parts): return m.group(0)
        res = []
        for p in parts:
            mm = PART.match(p)
            if mm:
                cnt[0] += 1
                lhs, num, u = mm.group(1), mm.group(2), unit_text(mm.group(3))
                if lhs == '' and re.fullmatch(r'\d+(?:\.\d+)?', num): res.append(num + ' ' + u)
                else: res.append('\\(' + lhs + num + '\\) ' + u)
            else:
                res.append('\\(' + p + '\\)')
        return ', '.join(res)
    return re.sub(r'\\\((.*?)\\\)', fix, s), cnt[0]

WORDS = {'ref', 'eff', 'paper', 'ext', 'step', 'sole', 'sp', 'peak', 'old', 'new', 'net', 'mix', 'lin',
         'initial', 'final', 'diss', 'LP', 'BP', 'CM', 'hf', 'loss', 'out', 'in', 'det', 'total', 'cons', 'other'}
OPWORDS = {'min': '\\min', 'max': '\\max', 'log': '\\log'}
def upright_words(s):
    """Descriptive subscripts and superscripts are upright: X_{ref} -> X_{\\mathrm{ref}}."""
    cnt = [0]
    def inner(m):
        w = m.group(2)
        if w in WORDS: cnt[0] += 1; return m.group(1) + '{\\mathrm{' + w + '}}'
        if w in OPWORDS: cnt[0] += 1; return m.group(1) + '{' + OPWORDS[w] + '}'
        return m.group(0)
    def fix(m):
        return '\\(' + re.sub(r'([_^])\{([A-Za-z]+)\}', inner, m.group(1)) + '\\)'
    return re.sub(r'\\\((.*?)\\\)', fix, s), cnt[0]

report = []
LOG = []
for i in range(start, stop):
    n = i + 1
    if n in code or n in disp or n in OV.UNTOUCHED: continue
    old = L[i]; new = old; kinds = []; LOG.clear()
    if n in cand:
        fmark.CUR_LINE[0] = n
        p, spans = fmark.propose(old)
        if p != old: new = p; kinds.append('markup:%d' % len(spans))
    if n in OV.SUBFIX_LINES:
        new, c = subfix(new, n)
        if c: kinds.append('subscript:%d' % c)
    new, c = unglue(new)
    if c: kinds.append('space-after-word:%d' % c)
    if n not in OV.NO_COMMA_FIX:
        new, c = comma_fix(new)
        if c: kinds.append('space-after-comma:%d' % c)
    if n in OV.UNIT_LINES:
        new, c = units_out(new)
        if c: kinds.append('units-out:%d' % c)
    for a, b, kind in OV.O.get(n, []):
        if a == '*LINE*':
            new = b
        else:
            assert new.count(a) == 1, (n, a, new)
            new = new.replace(a, b)
        kinds.append(kind)
    new, c = upright_words(new)
    if c: kinds.append('upright-subscript:%d' % c)
    if new != old:
        L[i] = new
        report.append({'line': n, 'old': old, 'new': new, 'kinds': kinds, 'spaces': list(LOG)})
for n in OV.O:
    assert any(r['line'] == n for r in report) or n in OV.UNTOUCHED, ('override not applied', n)

open(out_master, 'w', encoding='utf8').write('\n'.join(L))
json.dump(report, open(out_report, 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('changed lines', len(report))
import collections
c = collections.Counter(k.split(':')[0] for r in report for k in r['kinds'])
print(dict(c))
