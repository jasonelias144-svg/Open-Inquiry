# Every check Claude runs on the Revision 15 patch, in one place. All formula checks cover the whole book.
# Usage: python3 -I check15.py MASTER14 PATCHED REPORT_JSON
# Needs pandoc on PATH. Prints one line per check; exits 1 if any check fails.
import json, re, subprocess, sys, os, tempfile, unicodedata, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from normlib import norm
import fprop15
import overrides15 as OV

m14, m15, rep = sys.argv[1:4]
A = open(m14, encoding='utf8').read().split('\n')
B = open(m15, encoding='utf8').read().split('\n')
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
repaired = {r['line'] for r in R if any(k.startswith('repair') for k in r['kinds'])}
bad = [i + 1 for i in changed if norm(A[i]) != norm(B[i]) and (i + 1) not in repaired]
check('every changed line keeps its characters, apart from listed repairs', not bad, 'unlisted: %s' % bad[:20])
appL = '\n'.join(A[stop:])
quoted = [i + 1 for i in changed for s in re.split(r'(?<=[.;:])\s+', A[i]) if len(s) >= 40 and s in appL]
check('no sentence the atlas quotes is changed', not quoted, str(quoted[:10]))

rng = [B[i] for i in range(start, stop) if i not in code]
allspans = [m.group(1) for l in rng for m in re.finditer(r'\\\((.*?)\\\)', l)]
spans = sorted(set(allspans))
braces = [s for s in spans if (lambda t: t.count('{') != t.count('}'))(re.sub(r'\\[{}]', '', s))]
check('braces balance in every formula of the book', not braces, str(braces[:5]))
dbl = [s for s in spans if re.search(r'_\{[^{}]*\}_|\^\{[^{}]*\}\^|_[A-Za-z0-9]_|\^\^|__', s)]
check('no doubled subscript or superscript in the book', not dbl, str(dbl[:5]))
with tempfile.TemporaryDirectory() as d:
    md = os.path.join(d, 's.md')
    open(md, 'w', encoding='utf8').write('\n\n'.join('\\(' + s + '\\)' for s in spans))
    p = subprocess.run(['pandoc', '-f', 'markdown+tex_math_single_backslash', '-t', 'html', '--mathml', md, '-o', os.path.join(d, 's.html')],
                       capture_output=True, text=True)
    nfail = p.stderr.count('Could not convert TeX math')
check('pandoc reads every formula of the book', nfail == 0, '%d distinct formulas, %d failures %s' % (len(spans), nfail, p.stderr[:300]))
leftover = [s for s in spans if re.search(r'(?<![\\a-zA-Z])(sqrt|log_|log\b|lim_|min_|max_|span\||diag\()|\^(total|ext|other|cons)\b|\|[0-9a-z+−-]+>|<[0-9a-z]+\|', s)]
check('no function word or ket left raw inside any formula', not leftover, str(leftover[:5]))
nonascii = collections.Counter(c for f in allspans for c in f if ord(c) > 127)
check('no Unicode sign inside any formula of the book', not nonascii, str(nonascii.most_common(8)))
accw = [f for f in allspans if re.search(r'_\{?[0-9a-z]*_?\{?(dot|ddot|hat|bar|tilde)\}', f)]
check('no accent written as a word in a subscript', not accw, str(accw[:5]))
sq = [f for f in allspans if re.search(r'_\{[A-Za-z]\^\{', f)]
check('no square pulled into a subscript', not sq, str(sq[:5]))
setb = []
for f in allspans:
    for g in re.finditer(r'(?:(?<=[=(,\s])|^)\{([^{}]*,[^{}]*)\}', f):
        if not re.search(r'(\\[A-Za-z]+|[_^])$', f[:g.start()]): setb.append(f); break
setb += [f for f in allspans if re.search(r'(?<![\\_^A-Za-z])[(=,]\{[A-Za-z0-9]\}', f)]
check('no unescaped set braces in any formula', not setb, str(setb[:5]))
brk = [f for f in spans if (lambda g: g.count('(') != g.count(')'))(re.sub(r'\\[()\[\]{}]|\\(?:left|right)', '', f))
       and not re.fullmatch(r'[\[(][^\[\]]*,[^\[\]]*[\])]', f)]  # half-open intervals such as (0,\mu(x)]
check('round brackets balance in every formula, half-open intervals apart', not brk, str(brk[:6]))
units = [f for f in allspans if re.search(r'(?<=[0-9}])\s+(?:m/s|m\^\{2\}/s|kg|Pa|N\\cdot|J|W|Hz|m|s)(?:$|[\s,)^/])', f)
         or re.fullmatch(r'(?:N|J|C|V|W|m|s|kg|Pa)(?:\s*(?:\\cdot|/|\s)\s*(?:N|J|C|V|W|m|s|kg|Pa)(?:\^\{?-?\d\}?)?)+(?:=.*)?', f)]
check('no unit typed inside any formula', not units, str(units[:5]))
art = [f for f in allspans if re.search(r'(?:,|\s)\s*(?:a|an|the|is|to|by|and|of)$', f) or re.search(r'(?<![\\A-Za-z])(?:is|to|by)\d', f)]
check('no article or word swallowed at the end of a formula', not art, str(art[:5]))
adj = [i + 1 for i in range(start, stop) if i not in code and re.search(r'\\\) \\\(', B[i])]
check('no formula broken in two by a space', not adj, str(adj[:10]))
glue = [i + 1 for i in range(start, stop) if i not in code and re.search(r'(?<![\\A-Za-z])[a-z]{3,}\\\(|\\\)[A-Za-z]{2,}', B[i])]
check('no word glued to a formula', not glue, str(glue[:10]))
# what is left outside markup: mathematical signs, single Greek letters
SYM = set('=≠≤≥∈∉⊆⊂⊇⊃↦≈∼≡⇒⇔×∘⊕⊗∀∃¬∧∨∂∇√Σ∏∫∞⟨⟩‖⊥†∅∓ℏℝℕℤℚℂ∪∩↔←↝⇀')
left = collections.Counter(); lex = {}
inb = False
for i in range(start, stop):
    if i in code or i in disp: continue
    t = re.sub(r'\\\(.*?\\\)|\\\[.*?\\\]|https?://\S+|`[^`]*`', ' ', B[i])
    words = t.split()
    for k, w in enumerate(words):
        core = re.sub(r'^[(“"\[]+|[.,;:!?”")\]]+$|\.\[\d+\]$', '', w)
        if not any(ch in SYM or re.match('[α-ωΑ-Ω]', ch) for ch in core): continue
        # deliberate text: numbers, units, conventions (0=yin), measure positions, = between units
        if fprop15.is_number(core) or fprop15.is_unit(core) or fprop15.is_convention(core) or re.fullmatch(r'\d+\.\d+→\d+\.\d+', core): continue
        if core == '=' and 0 < k < len(words) - 1: continue
        if core in OV.KEEP.get(i + 1, ()): continue  # kept by hand, with its reason in overrides15.py
        for ch in core:
            if ch in SYM or re.match('[α-ωΑ-Ω]', ch): left[ch] += 1; lex.setdefault(ch, (i + 1, w))
check('no mathematical sign or Greek letter left outside markup', not left, str([(k, v, lex[k][0]) for k, v in left.most_common(10)]))
print('RESULT', 'all checks pass' if not fails else 'FAILED: ' + ', '.join(fails))
sys.exit(1 if fails else 0)
