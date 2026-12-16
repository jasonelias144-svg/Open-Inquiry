"""Evaluate every chain of equalities in the master's mathematics whose links are plain numbers.
python3 -I numeq.py master.txt
Reports links that are not equal (exactly, or within 0.5 in the last shown digit for \\approx)."""
import sys, re
from sympy import sympify, nsimplify, Rational, sqrt, pi, E, Abs, N
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application, convert_xor
T = standard_transformations + (implicit_multiplication_application, convert_xor)
src = open(sys.argv[1], encoding='utf-8').read()
lines = src.split('\n')
# math segments with their line numbers
segs = []
for i, l in enumerate(lines):
    for m in re.finditer(r'\\\((.+?)\\\)', l): segs.append((i + 1, m.group(1)))
disp = re.finditer(r'\\\[(.+?)\\\]', src, re.S)
for m in disp: segs.append((src.count('\n', 0, m.start()) + 1, m.group(1)))
def tex2py(s):
    s = s.strip().rstrip(',.;')
    s = re.sub(r'\\(?:left|right|,|;|!|quad|qquad)\b', ' ', s)
    s = s.replace('\\cdot', '*').replace('\\times', '*').replace('−', '-').replace('\\pi', 'pi')
    for _ in range(4):
        s = re.sub(r'\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', s)
        s = re.sub(r'\\sqrt\{([^{}]*)\}', r'sqrt(\1)', s)
        s = re.sub(r'\^\{([^{}]*)\}', r'**(\1)', s)
    s = re.sub(r'\^(\d)', r'**\1', s)
    s = s.replace('{', '(').replace('}', ')')
    if re.search(r'[A-Za-z\\]', s.replace('sqrt', '').replace('pi', '')): return None
    if not re.search(r'\d', s): return None
    return s
bad = []; n = 0
for ln, seg in segs:
    for part in re.split(r'(?<!\\)[,;]\s*(?:\\quad)?|\\quad|\\qquad|\\text\{[^}]*\}', seg):
        tokens = re.split(r'(=|\\approx)', part)
        if len(tokens) < 3: continue
        vals = []
        for k in range(0, len(tokens), 2):
            py = tex2py(tokens[k])
            if py is None or py == '': vals.append(None); continue
            try: vals.append((tokens[k].strip(), parse_expr(py, transformations=T)))
            except Exception: vals.append(None)
        for k in range(len(vals) - 1):
            a, b = vals[k], vals[k + 1]
            if a is None or b is None: continue
            op = tokens[2 * k + 1]; n += 1
            try:
                da, db = complex(N(a[1], 30)), complex(N(b[1], 30))
            except Exception: continue
            if op == '=':
                ok = abs(da - db) <= 1e-9 * max(1, abs(da))
            else:
                shown = b[0] if re.search(r'\.\d', b[0]) else a[0]
                dec = len(shown.split('.')[-1]) if '.' in shown else 0
                ok = abs(da - db) <= 0.5 * 10 ** (-dec) + 1e-12
            if not ok: bad.append((ln, a[0], op, b[0], da, db))
print('numeric links checked', n, '| not equal', len(bad))
for b in bad: print('  line %d: %s %s %s   (%s vs %s)' % (b[0], b[1][:40], b[2], b[3][:40], b[4], b[5]))
