# Claude's formula marker for the Master of A Mathematical Theory of Opposites.
# Proposes, for each candidate line, whole formula spans in \( \), joining
# any already-marked piece the formula touches. Writes a JSON of proposals;
# nothing is applied here. Run with python3 -I.
import re, sys, json, unicodedata

GREEK = {}
for name in ['alpha','beta','gamma','delta','epsilon','zeta','eta','theta','iota','kappa','lambda','mu','nu','xi','omicron','pi','rho','sigma','tau','upsilon','phi','chi','psi','omega']:
    lo = unicodedata.lookup('GREEK SMALL LETTER ' + name.upper().replace('LAMBDA', 'LAMDA'))
    up = unicodedata.lookup('GREEK CAPITAL LETTER ' + name.upper().replace('LAMBDA', 'LAMDA'))
    GREEK[lo] = '\\' + name
    if name not in ('alpha','beta','epsilon','zeta','eta','iota','kappa','mu','nu','omicron','rho','tau','chi'):
        GREEK[up] = '\\' + name.capitalize()
    else:
        GREEK[up] = up if False else {'alpha':'A','beta':'B','epsilon':'E','zeta':'Z','eta':'H','iota':'I','kappa':'K','mu':'M','nu':'N','omicron':'O','rho':'P','tau':'T','chi':'X'}[name]
GREEK.update({'ε': '\\varepsilon', 'φ': '\\varphi', 'ϕ': '\\phi', 'ϵ': '\\epsilon', 'ϑ': '\\vartheta', 'ϱ': '\\varrho', 'ς': '\\varsigma'})
OPS = {'≤': '\\leq ', '≥': '\\geq ', '≠': '\\neq ', '∈': '\\in ', '∉': '\\notin ', '⊆': '\\subseteq ', '⊂': '\\subset ',
       '⊇': '\\supseteq ', '⊃': '\\supset ', '∪': '\\cup ', '∩': '\\cap ', '×': '\\times ', '∘': '\\circ ', '→': '\\to ',
       '↦': '\\mapsto ', '←': '\\leftarrow ', '↔': '\\leftrightarrow ', '−': '-', '·': '\\cdot ', '…': '\\ldots ',
       '∞': '\\infty ', '∀': '\\forall ', '∃': '\\exists ', '¬': '\\neg ', '∧': '\\wedge ', '∨': '\\vee ', '⊕': '\\oplus ',
       '⊗': '\\otimes ', '∂': '\\partial ', '∇': '\\nabla ', '≈': '\\approx ', '∼': '\\sim ', '≡': '\\equiv ',
       '⇒': '\\Rightarrow ', '⇔': '\\Leftrightarrow ', '±': '\\pm ', '∓': '\\mp ', 'Σ': '\\Sigma ', '∏': '\\prod ',
       '∫': '\\int ', '⟨': '\\langle ', '⟩': '\\rangle ', '‖': '\\|', '⊥': '\\perp ', '†': '^{\\dagger}', '∅': '\\varnothing ',
       'ℏ': '\\hbar ', 'ℝ': '\\mathbb{R}', 'ℕ': '\\mathbb{N}', 'ℤ': '\\mathbb{Z}', 'ℚ': '\\mathbb{Q}', 'ℂ': '\\mathbb{C}', '′': "'", '∗': '*', '⊄': '\\not\\subset ', '𝔽': '\\mathbb{F}', '↑': '\\uparrow ', '↓': '\\downarrow ', '⇀': '\\rightharpoonup ', '↝': '\\leadsto ', '△': '\\triangle ', '⊔': '\\sqcup '}
SUB = dict(zip('₀₁₂₃₄₅₆₇₈₉₊₋ₙᵢⱼₖₘₜₓ', '0123456789+-nijkmtx'))
SUP = dict(zip('⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻ⁿᵀᵏⁱᵈ', '0123456789+-nTkid'))
OPNAMES = {'div','curl','grad','span','diag','rank','sgn','sign','Inv','Bij'}
UNITS = {'m','s','kg','g','mm','cm','km','Pa','kPa','MPa','N','W','J','rad','Hz','mol','ms'}
FUNCS = {'sin','cos','tan','log','ln','exp','arccos','arcsin','arctan','det','tr','min','max','sup','inf','lim','gcd','sinh','cosh','tanh','arg','dim','ker','deg','Pr'}
STOP = set('and or the of to in is it as at by be an on no not per via vs its for are was has can may one two all any new old yes if so do we he us up out off but nor yet get set see use who why how now our its'.split())
REL = set('=≠<>≤≥∈∉⊆⊂⊇⊃→↦≈∼≡⇒⇔')
ARITH = set('+−×∘/·^_⊕⊗|*') | set(SUB) | set(SUP)
MATHSYM = REL | ARITH | set('∀∃¬∧∨∂∇√Σ∏∫∞…⟨⟩‖⊥†∅±∓′\'ℏ') | set(GREEK) | set('ℝℕℤℚℂ')
OPEN, CLOSE = '([{', ')]}'

SKIP = lambda line, orig: False  # Revision 14: set by fapply14.py
CUR_LINE = [0]

def is_letterrun(t):
    return re.fullmatch(r"[A-Za-z]+", t) is not None

def tokenize(s):
    """Split s into tokens: PLACEHOLDER(i), letter-runs, digit-runs, single chars, spaces."""
    toks = []
    i = 0
    while i < len(s):
        m = re.match(r'\x00(\d+)\x00', s[i:])
        if m: toks.append(('M', int(m.group(1)))); i += m.end(); continue
        m = re.match(r'[A-Za-z]+', s[i:])
        if m: toks.append(('W', m.group(0))); i += m.end(); continue
        m = re.match(r'\d+(?:\.\d+)?', s[i:])
        if m: toks.append(('D', m.group(0))); i += m.end(); continue
        m = re.match(r' +', s[i:])
        if m: toks.append(('S', m.group(0))); i += m.end(); continue
        toks.append(('C', s[i])); i += 1
    return toks

def mathy(tok, prev, nxt):
    k, v = tok
    if k == 'M' or k == 'D': return True
    if k == 'C':
        if v in MATHSYM or v in OPEN or v in CLOSE: return True
        dec = unicodedata.normalize('NFD', v)
        if len(dec) == 2 and dec[0].isalpha() and unicodedata.combining(dec[1]): return True
        if v == '!' and prev is not None and (prev[0] == 'D' or (prev[0] == 'W' and len(prev[1]) == 1)): return True
        if unicodedata.combining(v): return True
        if v in ',:;': return None  # decided by context (inside brackets)
        if v in '.': return None
        return False
    if k == 'W':
        if v in FUNCS or v in OPNAMES: return True
        if v.lower() in STOP: return False
        if len(v) == 1: return True
        if nxt is not None and nxt == ('C', '(') and prev is not None and prev[0] == 'C' and (prev[1] in REL or prev[1] in ARITH):
            return True  # a named function written after an operator: =sign(x)
        if len(v) <= 3:
            adj = [x for x in (prev, nxt) if x is not None]
            return any((x[0] in 'MD') or (x[0] == 'C' and (x[1] in MATHSYM or x[1] in OPEN + CLOSE or x[1] in "'")) for x in adj)
        return None  # longer words: only inside braces of a set
    return None

def find_spans(s):
    """Return list of (start_tok, end_tok) spans (inclusive) that form formulas."""
    toks = tokenize(s)
    n = len(toks)
    flags = []
    for i, t in enumerate(toks):
        prev = toks[i - 1] if i > 0 and toks[i - 1][0] != 'S' else None
        nxt = toks[i + 1] if i + 1 < n and toks[i + 1][0] != 'S' else None
        flags.append(mathy(t, prev, nxt) if t[0] != 'S' else 'S')
    spans = []
    i = 0
    while i < n:
        if flags[i] is True:
            j = i; depth = 0; last_true = i; stack = []
            while j < n:
                t = toks[j]; f = flags[j]
                if t[0] == 'C' and t[1] in OPEN: depth += 1; stack.append(t[1])
                if t[0] == 'C' and t[1] in CLOSE: depth -= 1; stack = stack[:-1]
                if f is True: last_true = j; j += 1; continue
                if f is None and depth > 0 and (t[0] == 'C' or (stack and stack[-1] == '{')):
                    last_true = j; j += 1; continue  # punctuation inside brackets; names only inside set braces
                if f is None and t[1] == '.' and j + 1 < n and toks[j + 1][0] == 'D' and j > 0 and toks[j - 1][0] == 'D':
                    last_true = j; j += 1; continue
                if f == 'S':
                    # a space continues the formula only if an operator/relation is on one side
                    a = toks[last_true]; b = toks[j + 1] if j + 1 < n else None
                    def op(x): return x is not None and x[0] == 'C' and (x[1] in REL or x[1] in '+−×∘·⊕⊗∧∨⇒⇔')
                    def fn(x): return x is not None and x[0] == 'W' and (x[1] in FUNCS or x[1] in OPNAMES)
                    if b is not None and flags[j + 1] is True and (op(a) or op(b) or fn(a) or fn(b)):
                        j += 1; continue
                    if b is not None and depth > 0 and flags[j + 1] in (True, None):
                        j += 1; continue
                    break
                break
            spans.append((i, last_true))
            i = last_true + 1
        else:
            i += 1
    out = []
    for a, b in spans:
        seg = toks[a:b + 1]
        text = ''.join(x[1] if x[0] != 'M' else '\x00' for x in seg)
        has_rel = any(x[0] == 'C' and (x[1] in REL or x[1] in ARITH) for x in seg) or any(x[0] == 'M' for x in seg)
        only_m = all(x[0] in 'MS' for x in seg)
        # Revision 14: a lone function form, h(x) or sigma(x), is a formula too,
        # but only when its brackets balance.
        has_func = any(((x[0] == 'W' and len(x[1]) == 1) or (x[0] == 'C' and x[1] in GREEK))
                       and k + 1 < len(seg) and seg[k + 1] == ('C', '(') for k, x in enumerate(seg))
        if has_func and not has_rel:
            bal0 = 0; ok0 = True
            for x in seg:
                if x[0] == 'C' and x[1] in OPEN: bal0 += 1
                if x[0] == 'C' and x[1] in CLOSE: bal0 -= 1
                if bal0 < 0: ok0 = False
            if ok0 and bal0 == 0 and not only_m: has_rel = True
        if not has_rel or only_m: continue
        words = [x[1] for x in seg if x[0] == 'W']
        if words and all(w in UNITS for w in words) and not any(x[0] == 'M' for x in seg):
            has_relation = any(x[0] == 'C' and x[1] in REL for x in seg)
            if not has_relation or any(len(w) > 1 for w in words): continue
        # strip a trailing comma/period
        while seg and seg[-1][0] == 'C' and seg[-1][1] in ',.;:': b -= 1; seg = toks[a:b + 1]
        # balanced brackets?
        bal = 0; ok = True
        for x in seg:
            if x[0] == 'C' and x[1] in OPEN: bal += 1
            if x[0] == 'C' and x[1] in CLOSE: bal -= 1
            if bal < 0: ok = False
        out.append((a, b, ok and bal == 0))
    return toks, out

def to_tex(seg, marked):
    out = []
    k = 0
    while k < len(seg):
        t, v = seg[k]
        if t == 'M':
            out.append(marked[v]); k += 1; continue
        if t == 'S': out.append(' '); k += 1; continue
        if t == 'D': out.append(v); k += 1; continue
        if t == 'W':
            prevc = seg[k - 1] if k > 0 else None
            if prevc is not None and prevc[0] == 'C' and prevc[1] in '_^' and len(v) >= 2:
                out.append('{\\mathrm{' + v + '}}'); k += 1; continue
            if v in OPNAMES: out.append('\\operatorname{' + v + '}'); k += 1; continue
            if v == 'Re' and not (k + 1 < len(seg) and seg[k + 1] == ('C', '(')): out.append('\\mathrm{Re}'); k += 1; continue
            if v in FUNCS and v not in ('tr',): out.append('\\' + v + ' ')
            elif v == 'tr': out.append('\\operatorname{tr}')
            elif len(v) >= 2 and k + 1 < len(seg) and seg[k + 1] == ('C', '('): out.append('\\operatorname{' + v + '}')
            elif len(v) >= 4 or (v[0].isupper() and len(v) >= 3 and v[1:].islower()): out.append('\\mathrm{' + v + '}')
            else: out.append(v)
            k += 1; continue
        c = v
        if c in SUB:
            run = ''
            while k < len(seg) and seg[k][0] == 'C' and seg[k][1] in SUB: run += SUB[seg[k][1]]; k += 1
            out.append('_{' + run + '}'); continue
        if c in SUP:
            run = ''
            while k < len(seg) and seg[k][0] == 'C' and seg[k][1] in SUP: run += SUP[seg[k][1]]; k += 1
            out.append('^{' + run + '}'); continue
        if c == '√':
            out.append('\\sqrt'); k += 1
            # \sqrt applies to the following group: parenthesised group becomes braces
            if k < len(seg) and seg[k] == ('C', '('):
                depth = 0; inner = []; k += 1
                while k < len(seg):
                    if seg[k] == ('C', '('): depth += 1
                    if seg[k] == ('C', ')'):
                        if depth == 0: k += 1; break
                        depth -= 1
                    inner.append(seg[k]); k += 1
                out.append('{' + to_tex(inner, marked) + '}')
            elif k < len(seg):
                nxt = seg[k]; out.append('{' + to_tex([nxt], marked) + '}'); k += 1
            continue
        if c in '{}': out.append('\\' + c); k += 1; continue
        if c == '*':
            if out and out[-1].endswith('_'): out.append('{*}')
            else: out.append('^{*}')
            k += 1; continue
        if c == '^' and k + 1 < len(seg) and seg[k + 1] == ('C', '('):
            depth = 0; inner = []; k += 2
            while k < len(seg):
                if seg[k] == ('C', '('): depth += 1
                if seg[k] == ('C', ')'):
                    if depth == 0: k += 1; break
                    depth -= 1
                inner.append(seg[k]); k += 1
            out.append('^{' + to_tex(inner, marked) + '}'); continue
        if c == '⊥' and k > 0 and seg[k - 1][0] in 'WC' and seg[k - 1][1] not in ' ' and (k + 1 >= len(seg) or seg[k + 1][0] != 'W'):
            out.append('^{\\perp}'); k += 1; continue
        if c == 'Σ':
            rest = [x for x in seg[k + 1:] if x[0] != 'S']
            out.append('\\Sigma ' if (not rest or rest[0] == ('C', '=')) else '\\sum '); k += 1; continue
        if c in GREEK: out.append(GREEK[c] + ' ' if GREEK[c].startswith('\\') else GREEK[c]); k += 1; continue
        if unicodedata.combining(c):
            # combining accent on the previous base letter
            acc = {'̇': '\\dot', '̈': '\\ddot', '̂': '\\hat', '̄': '\\bar', '̃': '\\tilde'}.get(c)
            if acc and out:
                base = out.pop().rstrip()
                if re.fullmatch(r'[A-Za-z]{2,}', base): out.append(base[:-1] + acc + '{' + base[-1] + '}')
                else: out.append(acc + '{' + base + '}')
            k += 1; continue
        if c in OPS: out.append(OPS[c]); k += 1; continue
        if c in '%&#$': out.append('\\' + c); k += 1; continue
        # precomposed dotted letters
        dec = unicodedata.normalize('NFD', c)
        if len(dec) == 2 and dec[1] in '̇̈':
            out.append(('\\dot' if dec[1] == '̇' else '\\ddot') + '{' + dec[0] + '}'); k += 1; continue
        out.append(c); k += 1
    s = ''
    for piece in out:
        if s and re.search(r'\\[A-Za-z]+$', s) and re.match(r'[A-Za-z]', piece): s += ' '
        s += piece
    s = re.sub(r' +', ' ', s)
    s = re.sub(r'\\([A-Za-z]+) (?=[^A-Za-z])', r'\\\1', s)
    return s.strip()

def propose(line):
    marked = []
    def keep(m):
        marked.append(m.group(1)); return '\x00%d\x00' % (len(marked) - 1)
    # protect URLs and existing marked spans
    urls = []
    def ukeep(m):
        urls.append(m.group(0)); return '\x01%d\x01' % (len(urls) - 1)
    s = re.sub(r'https?://\S+', ukeep, line)
    s = re.sub(r'\\\((.*?)\\\)', keep, s)
    # table rows: process cells separately
    if s.startswith('|') and s.rstrip().endswith('|'):
        cells = re.split(r'(\s\|\s|^\|\s?|\s?\|$)', s)
        res = []; spans_all = []
        for c in cells:
            if re.fullmatch(r'\s\|\s|^\|\s?|\s?\|$', c or '') or c == '':
                res.append(c); continue
            r, sp = propose_plain(c, marked)
            res.append(r); spans_all += sp
        s2 = ''.join(res)
    else:
        s2, spans_all = propose_plain(s, marked)
    # restore untouched placeholders
    s2 = re.sub(r'\x00(\d+)\x00', lambda m: '\\(' + marked[int(m.group(1))] + '\\)', s2)
    s2 = re.sub(r'\x01(\d+)\x01', lambda m: urls[int(m.group(1))], s2)
    return s2, spans_all

def propose_plain(s, marked):
    toks, spans = find_spans(s)
    if not spans: return s, []
    pieces = []; last = 0; info = []
    for a, b, ok in spans:
        pieces.append(''.join(x[1] if x[0] != 'M' else '\x00%d\x00' % x[1] for x in toks[last:a]))
        seg = toks[a:b + 1]
        tex = to_tex(seg, marked)
        orig = ''.join(x[1] if x[0] != 'M' else '\\(' + marked[x[1]] + '\\)' for x in seg)
        if SKIP(CUR_LINE[0], orig):
            # Revision 14: a span judged to be text stays exactly as it was
            pieces.append(''.join(x[1] if x[0] != 'M' else '\x00%d\x00' % x[1] for x in seg))
        else:
            pieces.append('\\(' + tex + '\\)')
            info.append({'orig': orig, 'tex': tex, 'balanced': ok})
        last = b + 1
    pieces.append(''.join(x[1] if x[0] != 'M' else '\x00%d\x00' % x[1] for x in toks[last:]))
    return ''.join(pieces), info

if __name__ == '__main__':
    L = open(sys.argv[1], encoding='utf8').read().splitlines()
    lines = json.load(open(sys.argv[2]))
    todo = sorted(set(lines['outside']) | set(lines['touch']))
    out = []
    for n in todo:
        old = L[n - 1]
        new, info = propose(old)
        out.append({'line': n, 'old': old, 'new': new, 'spans': info})
    json.dump(out, open(sys.argv[3], 'w', encoding='utf8'), ensure_ascii=False, indent=0)
    changed = [o for o in out if o['old'] != o['new']]
    print('candidate lines', len(out), 'with a proposal', len(changed), 'spans', sum(len(o['spans']) for o in out),
          'unbalanced', sum(1 for o in out for s in o['spans'] if not s['balanced']))
