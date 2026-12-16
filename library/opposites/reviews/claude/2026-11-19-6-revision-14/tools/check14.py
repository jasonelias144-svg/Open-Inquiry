# Every check Claude runs on the Revision 14 patch, in one place.
# Usage: python3 -I check14.py MASTER13 PATCHED REPORT_JSON
# Needs pandoc on PATH. Prints one line per check; exits 1 if any check fails.
import json, re, subprocess, sys, os, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from normlib import norm

m13, m14, rep = sys.argv[1:4]
A = open(m13, encoding='utf8').read().split('\n')
B = open(m14, encoding='utf8').read().split('\n')
R = json.load(open(rep, encoding='utf8'))
fails = []
def check(name, ok, detail=''):
    print(('PASS ' if ok else 'FAIL ') + name + (': ' + detail if detail else ''))
    if not ok: fails.append(name)

check('same number of lines', len(A) == len(B), '%d vs %d' % (len(A), len(B)))
start = next(i for i, l in enumerate(A) if l.strip() == 'CHAPTER 1')
stop = next(i for i, l in enumerate(A) if l.strip() == 'APPENDIX L')
changed = [i for i in range(len(A)) if A[i] != B[i]]
check('changes only between Chapter 1 and Appendix L', all(start < i < stop for i in changed), '%d lines changed' % len(changed))

code, disp = set(), set(); inb = ind = False
for i, l in enumerate(A):
    if l.startswith('```'): inb = not inb; code.add(i); continue
    if inb: code.add(i); continue
    if ind:
        disp.add(i)
        if '\\]' in l: ind = False
        continue
    if '\\[' in l and '\\]' not in l.split('\\[', 1)[1]: ind = True; disp.add(i)
check('code blocks and multi-line displays untouched', not (set(changed) & (code | disp)))

# characters: every changed line equal after normalising, unless it carries a listed repair
repaired = {r['line'] for r in R if any(k.startswith('repair') for k in r['kinds'])}
bad = [i + 1 for i in changed if norm(A[i]) != norm(B[i]) and (i + 1) not in repaired]
check('every changed line keeps its characters, apart from listed repairs', not bad, 'unlisted: %s' % bad[:20])

# atlas quotations
appL = '\n'.join(A[stop:])
quoted = [i + 1 for i in changed for s in re.split(r'(?<=[.;:])\s+', A[i]) if len(s) >= 40 and s in appL]
check('no sentence the atlas quotes is changed', not quoted, str(quoted[:10]))

# formulas on changed lines
spans = sorted({m.group(1) for i in changed for m in re.finditer(r'\\\((.*?)\\\)', B[i])})
braces = [s for s in spans if (lambda t: t.count('{') != t.count('}'))(re.sub(r'\\[{}]', '', s))]
check('braces balance in every formula on changed lines', not braces, str(braces[:5]))
dbl = [s for s in spans if re.search(r'_\{[^{}]*\}_|\^\{[^{}]*\}\^|_[A-Za-z0-9]_|\^\^|__', s)]
check('no doubled subscript or superscript', not dbl, str(dbl[:5]))
with tempfile.TemporaryDirectory() as d:
    md = os.path.join(d, 's.md')
    open(md, 'w', encoding='utf8').write('\n\n'.join('\\(' + s + '\\)' for s in spans))
    p = subprocess.run(['pandoc', '-f', 'markdown+tex_math_single_backslash', '-t', 'html', '--mathml', md, '-o', os.path.join(d, 's.html')],
                       capture_output=True, text=True)
    nfail = p.stderr.count('Could not convert TeX math')
check('pandoc reads every formula on changed lines', nfail == 0, '%d distinct formulas, %d failures' % (len(spans), nfail))
leftover = [s for s in spans if re.search(r'(?<![\\a-zA-Z])(sqrt|log_|lim_|min_|max_|span\||diag\()|\^(total|ext|other|cons)\b|\|[0-9a-z+−-]+>|<[0-9a-z]+\|', s)]
check('no function word or ket left raw inside a formula', not leftover, str(leftover[:5]))

import unicodedata
allspans = [m.group(1) for l in B for m in re.finditer(r'\\\((.*?)\\\)', l)]
comb = [f for f in allspans if any(unicodedata.combining(c) for c in f) or re.search(r'[ŷẋẍ]', f)]
check('no accent typed as a combining mark inside any formula of the book', not comb, str(comb[:5]))
accw = [f for f in allspans if re.search(r'_\{?[0-9a-z]*_?\{?(dot|ddot|hat|bar|tilde)\}', f)]
check('no accent written as a word in a subscript anywhere in the book', not accw, str(accw[:5]))

SS = '⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻ⁿᵀᵏⁱ₀₁₂₃₄₅₆₇₈₉₊₋ₙᵢⱼₖₘₜₓ'
uni = [f for f in allspans if any(c in SS for c in f)]
check('no Unicode superscript or subscript inside any formula of the book', not uni, str(uni[:5]))
sq = [f for f in allspans if re.search(r'_\{[A-Za-z]\^\{', f)]
check('no square pulled into a subscript anywhere in the book', not sq, str(sq[:5]))
setb = []
for f in allspans:
    for g in re.finditer(r'(?:(?<=[=(,\s])|^)\{([^{}]*,[^{}]*)\}', f):
        if not re.search(r'(\\[A-Za-z]+|[_^])$', f[:g.start()]): setb.append(f); break
check('no unescaped set braces in any formula of the book', not setb, str(setb[:5]))
units = [f for f in allspans if re.search(r'(?<=[0-9}])\s+(?:m/s|m\^\{2\}/s|kg|Pa|N\\cdot|J|W|Hz|m|s)(?:$|[\s,)^/])', f)]
check('no unit typed inside any formula of the book', not units, str(units[:5]))

print('RESULT','all checks pass' if not fails else 'FAILED: ' + ', '.join(fails))
sys.exit(1 if fails else 0)
