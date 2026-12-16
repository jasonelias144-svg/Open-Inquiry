"""Rule pass for read_log rows 78 and 118: sets, intervals, tuples and lists of numbers
written as plain text are put into formulas, so TeX sets them like the book's other formulas.
apply(W, skip) changes W in place and returns [(line, old_line, new_line)].
- outside inline formulas and URLs; lines in display blocks, Mermaid blocks and reference
  lines are skipped (skip = set of line numbers)
- tuple (1,0,1), (4,(3,1)), (1,1,?,0); set {0,1}, {1,…,6}, {(0,0),(1,1)}; interval [0,1],
  (0.25,1]; a chain of these joined by commas with no space is one formula
- interval brackets must follow a space, "(" or the line start, so citations ".[1,7]" stay
- list of three or more numbers "0,4,8,12" -> formula; followed by ", or"/", and" (an English
  series) -> spaced text "0, 1, 2, or 3"; bit-string lists "00,01,10,11" -> spaced text
- in table rows, a cell that is only a list stays as it is
- U+2212 minus becomes "-" and "…" becomes \ldots inside the new formula"""
import re
NUM = r'[-−]?\d+(?:\.\d+)?(?:/\d+)?'
INNER = r'\((?:%s)(?:,(?:%s))+\)' % (NUM, NUM)
EL = r'(?:%s|%s|\?)' % (INNER, NUM)
TUP = r'\(%s(?:,%s)+\)' % (EL, EL)
SETEL = r'(?:%s|%s|…)' % (INNER, NUM)
SET = r'(?<!\\)\{%s(?:,%s)*\}' % (SETEL, SETEL)
IV = r'(?:(?<=[\s(])|^)[\[(]%s,%s[\])]' % (NUM, NUM)
ATOM = r'(?:%s|%s|%s)' % (SET, IV, TUP)
CHAIN = re.compile(r'(?<![\w\\])%s(?:,%s)*(?![\w])' % (ATOM, ATOM))
LIST = re.compile(r'(?<![\w.,/(\\\-−{])(%s(?:,%s){2,})(?:(,…)|(?![\w/)}\]]))' % (NUM, NUM))
MATH = re.compile(r'\\\(.*?\\\)|https?://\S+')
def conv(s):
    return s.replace('{', r'\{').replace('}', r'\}').replace('…', r'\ldots').replace('−', '-')
def seg_sub(seg, table):
    def chain(m):
        return r'\(' + conv(m.group(0)) + r'\)'
    seg = CHAIN.sub(chain, seg)
    out = []; pos = 0
    for part in re.split(r'(\\\(.*?\\\))', seg):
        if part.startswith('\\('):
            out.append(part); continue
        def lst(m):
            t = m.group(1); ell = m.group(2) or ''
            if re.fullmatch(r'\d{1,3}(,\d{3})+', t): return m.group(0)
            items = t.split(',')
            after = part[m.end():m.end() + 6]
            if table and re.fullmatch(r'\s*', part[:m.start()].split('|')[-1]) and re.match(r'\s*\|', part[m.end():]):
                return m.group(0)
            if all(re.fullmatch(r'[01]{2,}', x) for x in items) or re.match(r', (or|and) ', part[m.end():]):
                return ', '.join(items) + (', …' if ell else '')
            return r'\(' + conv(t + ell) + r'\)'
        out.append(LIST.sub(lst, part))
    return ''.join(out)
def apply(W, skip):
    changes = []
    for n in range(1, len(W) + 1):
        l = W[n - 1]
        if n in skip or re.match(r'^(\[\d+\]|\[[A-M]\d\] )', l): continue
        table = l.startswith('|')
        res = []; pos = 0
        for m in MATH.finditer(l):
            res.append(seg_sub(l[pos:m.start()], table)); res.append(m.group(0)); pos = m.end()
        res.append(seg_sub(l[pos:], table))
        new = ''.join(res)
        if new != l:
            changes.append((n, l, new)); W[n - 1] = new
    return changes
