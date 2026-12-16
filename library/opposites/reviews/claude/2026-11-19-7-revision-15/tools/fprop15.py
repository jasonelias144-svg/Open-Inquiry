# Claude's Revision 15 proposer for A Mathematical Theory of Opposites:
# one style for every symbol. For one line of prose it proposes markup for
#   - formulas written outside markup (any mathematical symbol, kets, norms),
#     joined to any marked piece they touch;
#   - letters that name mathematical objects ("the state x", "satisfies φ"),
#     with their signs, primes, accents and possessives;
#   - letters before a hyphen ("n-bit", "α-cut");
#   - named predicates and maps applied to arguments ("Red(d)").
# Numbers standing alone, units, conventions (0=yin), measure positions,
# labels (Appendix B, Part I, EX06), initials and articles stay text.
# Every decision is returned with its reason so it can be read.
import re, sys, os, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fmark

GR = 'α-ωΑ-Ωϕϵϑ'
GREEKCH = re.compile('[' + GR + ']')
SYM = set('ᵈ⇀↝↓↑△⊄⊔=≠<>≤≥∈∉⊆⊂⊇⊃→↦≈∼≡⇒⇔+−×∘^_⊕⊗∀∃¬∧∨∂∇√Σ∏∫∞⟨⟩‖⊥†∅±∓ℏℝℕℤℚℂ𝔽∣⋅∪∩↔←⊤⊢⊨∝≪≫⌊⌋⌈⌉') | set('⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻ⁿᵀᵏⁱ₀₁₂₃₄₅₆₇₈₉₊₋ₙᵢⱼₖₘₜₓ')
SUPSUB = set('⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻ⁿᵀᵏⁱ₀₁₂₃₄₅₆₇₈₉₊₋ₙᵢⱼₖₘₜₓ')
OPCH = set('=≠<>≤≥∈∉⊆⊂⊇⊃→↦≈∼≡⇒⇔+−×∘⊕⊗∧∨∪∩·⋅')
UNITW = {'m', 's', 'kg', 'g', 'mm', 'cm', 'km', 'Pa', 'kPa', 'MPa', 'N', 'W', 'J', 'rad', 'Hz', 'mol', 'ms', 'C', 'V', 'K', 'h', 'min'}
FUNCS = {'sin', 'cos', 'tan', 'log', 'ln', 'exp', 'arccos', 'arcsin', 'arctan', 'det', 'sinh', 'cosh', 'tanh'}
# words after which a capital letter is a label, not a variable
LABEL_BEFORE = {'Appendix', 'APPENDIX', 'Appendices', 'Part', 'PART', 'Parts', 'Figure', 'Table', 'Chapter', 'Section', 'Plan', 'plan',
                'Option', 'option', 'Exhibit', 'Pair', 'pair', 'Contrapunctus', 'Type', 'type', 'Model', 'Case', 'Scenario', 'Version',
                'Station', 'Room', 'Vitamin', 'vitamin', 'Group', 'Column', 'column', 'Row', 'middle'}
LABEL_AFTER = {'major', 'minor', 'sharp', 'flat', 'natural'}
ROMAN = re.compile(r'^(?:I|II|III|IV|V|VI|VII|VIII|IX|X|XI|XII|XIII|XIV|XV|XX)$')
# words that cannot follow the article "a"/"A": after them a/A is a letter
NOTART = set('is are was were has have had and or but nor with to in on at by of from for as then than while if when so gives does do did can cannot '
             'must may might will would should could equals lies lie changes contains belongs remains satisfies alone itself be also only '
             'within without into onto under over through via against among between outside inside beyond except unless whether '
             'takes sends maps leaves fixes preserves receives returns produces moves becomes stays holds denotes means implies '
             'exists equal minus plus times divided denote'.split())

NOTART_A = NOTART - {'divided', 'minus', 'plus', 'times', 'will', 'means', 'equal'}

def protect(line):
    store = []
    def keep(kind):
        def f(m):
            store.append((kind, m.group(0)))
            return '\x00%d\x00' % (len(store) - 1)
        return f
    s = re.sub(r'https?://\S+', keep('U'), line)
    s = re.sub(r'`[^`]*`', keep('C'), s)
    s = re.sub(r'\\\[.*?\\\]', keep('D'), s)
    s = re.sub(r'\\\(.*?\\\)', keep('M'), s)
    return s, store

def unprotect(s, store):
    return re.sub(r'\x00(\d+)\x00', lambda m: store[int(m.group(1))][1], s)

def ph_kinds(core, store):
    return [store[int(k)][0] for k in re.findall(r'\x00(\d+)\x00', core)]

def split_punct(ch):
    """chunk -> (lead, core, trail); brackets stay with the core when they balance in it."""
    lead = ''; trail = ''; core = ch
    m0 = re.fullmatch(r'([\[(][^\[\]()]*,[^\[\]()]*[\])])([.,;:]?)', ch)
    if m0: return '', m0.group(1), m0.group(2)
    while True:
        m = re.search(r'(\[\d+(?:[,–-]\d+)*\]|[.,;:?”"’]|(?<![A-Za-z0-9])!|\.\[\d+\])$', core)
        if m and core[:m.start()]:
            if m.group(0) == '’' and re.search(r"[A-Za-z" + GR + r"]’$", core) and False: break
            trail = m.group(0) + trail; core = core[:m.start()]; continue
        if core.endswith(')') and core.count('(') < core.count(')'):
            trail = ')' + trail; core = core[:-1]; continue
        if core.endswith(']') and core.count('[') < core.count(']'):
            trail = ']' + trail; core = core[:-1]; continue
        break
    while core and core[0] in '(“"[‘' and len(core) > 1:
        c = core[0]; close = {'(': ')', '[': ']', '“': '”', '"': '"', '‘': '’'}[c]
        if c in '([' and core.count(c) <= core.count(close): break
        lead += c; core = core[1:]
    return lead, core, trail

LETTER = re.compile(r"^([+−±]?)([A-Za-z" + GR + r"])([̂̇̈̄̃]?)(['′]*)$")
POSS = re.compile(r"^([A-Za-z" + GR + r"])(['’]s)$")
HYPH = re.compile(r"^([A-Za-z" + GR + r"])(['′]?)(-[a-z][a-z-]*)$")
PRED = re.compile(r"^([A-Z][A-Za-z]+)(\(.*\))$")

def letter_tex(sign, c, acc, primes):
    t = fmark.GREEK.get(c, c) if GREEKCH.match(c) else c
    if acc:
        t = {'̂': '\\hat', '̇': '\\dot', '̈': '\\ddot', '̄': '\\bar', '̃': '\\tilde'}[acc] + '{' + t + '}'
    t += "'" * len(primes)
    s = {'+': '+', '−': '-', '±': '\\pm ', '': ''}[sign]
    return s + t

KET_INNER = r"[^|⟨⟩\s<>]+"
def tex15(core, store):
    """TeX for a formula chunk, placeholders inlined. Kets, bras, norms first."""
    allm = []
    def ph(m):
        allm.append(store[int(m.group(1))][1][2:-2]); return '\x00%d\x00' % (len(allm) - 1)
    s = re.sub(r'\x00(\d+)\x00', ph, core.replace('sqrt(', '√(').replace('~', '∼'))
    def add(t):
        allm.append(t); return '\x00%d\x00' % (len(allm) - 1)
    def sub_tex(x):
        if x in ('+', '−', '-'): return {'−': '-'}.get(x, x)
        return fmark.to_tex(fmark.tokenize(x), allm)
    s = re.sub(r'⟨(' + KET_INNER + r')\|(' + KET_INNER + r')⟩', lambda m: add('\\langle ' + sub_tex(m.group(1)) + '\\vert ' + sub_tex(m.group(2)) + '\\rangle'), s)
    s = re.sub(r'\|(' + KET_INNER + r')⟩', lambda m: add('\\lvert ' + sub_tex(m.group(1)) + '\\rangle'), s)
    s = re.sub(r'⟨(' + KET_INNER + r')\|', lambda m: add('\\langle ' + sub_tex(m.group(1)) + '\\rvert'), s)
    s = re.sub(r'\|([0-9+−↑↓]+)>', lambda m: add('\\lvert ' + sub_tex(m.group(1)) + '\\rangle'), s)
    s = re.sub(r'<([0-9+−↑↓]+)\|', lambda m: add('\\langle ' + sub_tex(m.group(1)) + '\\rvert'), s)
    s = re.sub(r'\|\|([^|\s]+?)\|\|', lambda m: add('\\|' + sub_tex(m.group(1)) + '\\|'), s)
    s = re.sub(r'⟨([^⟨⟩|]+)⟩', lambda m: add('\\langle ' + sub_tex(m.group(1)) + '\\rangle'), s)
    return fmark.to_tex(fmark.tokenize(s), allm)


COMPOS = {'ab', 'gh', 'hk', 'mn', 'xz', 'uv', 'cx', 'ca', 'kt', 'iz', 'LW', 'AB', 'CR', 'CS', 'RS', 'SR', 'RT', 'TR', 'CRS', 'CP'}
MFUNCS = {'sqrt', 'log', 'ln', 'exp', 'sin', 'cos', 'tan', 'det', 'max', 'min'}
LABELPAT = re.compile(r"^(?:\[[A-Z]\.?\d+(?:\.\d+)*\]|[A-Z]\d+\.\d+|10\.\d{4,}/\S+|[A-Z]+\d+[A-Za-z]?(?:[–/-][A-Z]+\d+)*(?:–[A-Z]\d+)*|[a-z]\d+|[A-Z]\.\d+(?:\.\d+)*|\d+\.[A-Z]|\d+[sD]|[A-Z]-[A-Z]\d+|\d+[’']s|[IVX]+/[IVX]+|EX\d+[’']s|[A-Z]\d+[’']s)$")
def mathy(core):
    """A chunk made only of letters standing for objects, numbers and mathematical punctuation."""
    if LABELPAT.match(core): return False
    toks = re.findall(r"[A-Za-z]+|[" + GR + r"][\u0302\u0307\u0308\u0304\u0303]?|\d+(?:\.\d+)?|\x00\d+\x00|\S", core)
    var = False
    for t in toks:
        if re.fullmatch(r"[A-Za-z]|[" + GR + r"].?", t) or t in COMPOS: var = True; continue
        if t in MFUNCS or re.fullmatch(r"\d+(?:\.\d+)?|\x00\d+\x00", t): continue
        if t in ",(){}[]/*!'′+−-=^.|:…": continue
        return False
    if not var: return False
    if len(toks) == 1: return core in COMPOS
    if all(re.fullmatch(r"[A-Za-z]|[" + GR + r"].?", t) for t in toks) and any(GREEKCH.match(t) for t in toks):
        return True  # a product of letters, one of them Greek: nπ, ρQ, λΔx
    return any(t in ",(){}[]/*!'′^|" for t in toks) or re.search(r"\d[A-Za-z" + GR + r"]|[A-Za-z]\d", core) is not None

NUM1 = r'[+−±-]?(?:\d+(?:\.\d+)?|√\d+)(?:/(?:\d+|√\d+))?'
def is_number(core):
    return re.fullmatch(r'[(\[]?' + NUM1 + r'(?:,' + NUM1 + r')*[)\]]?', core) is not None

def is_unit(core):
    mb = re.fullmatch(r'\((.+)\)', core)
    if mb and (mb.group(1) in UNITW or is_unit(mb.group(1))): return True
    if re.search('[' + GR + r'√∞⟨⟩|]', core): return False
    words = re.findall(r'[A-Za-z]+', core)
    if not words or any(w not in UNITW for w in words): return False
    rest = re.sub(r'[A-Za-z0-9.()]', '', core)
    return set(rest) <= set('/·⋅²³⁻¹⁰⁴⁵⁶⁷⁸⁹=') and (rest != '' and rest != '=')

def is_convention(core):
    return (re.fullmatch(r'(?:[A-Za-z0-9□]+=[A-Za-z0-9]+,?)+', core) is not None and
            (re.search(r'=[A-Za-z]{3,}', core) is not None or re.fullmatch(r'(?:[A-Z][a-z]+|□|[01])=[01]+(?:,[□01]=[01]+)*', core) is not None))

def ltype(line):
    if re.match(r'^(CHAPTER|PART|APPENDIX)\b', line): return 'head'
    if re.match(r'^(\d+|[A-M])\.\d+(\.\d+)* ', line): return 'head'
    if re.match(r'^\[\d+\]', line): return 'bib'
    if line.startswith('|'): return 'table'
    return 'prose'

CTX = {'prev': '', 'next': ''}
CUR = [0]
FORCE = {}
KEEPR = []
STORE = [[]]  # last word of the line before, first word of the line after (wrapped prose)

def prev_word(chunks, i):
    for j in range(i - 1, -1, -1):
        c = chunks[j]
        if c.strip(): return c
    return CTX['prev']

def next_word(chunks, i):
    for j in range(i + 1, len(chunks)):
        c = chunks[j]
        if c.strip(): return c
    return CTX['next']

def bare(w):
    return re.sub(r'^[(“"\[‘]+|[.,;:!?”")\]’]+$', '', w)

def sentence_start(chunks, i):
    p = prev_word(chunks, i)
    p = re.sub(r'(?:\[\d+(?:[,–]\d+)*\])+$', '', p)  # a citation mark after the full stop
    p = re.sub(r'[”’"]+$', '', p)                      # a closing quotation mark
    return p == '' or re.search(r'[.!?:—|]$|^\d+(\.\d+)*$|^[–—]$', p) is not None

def classify_letter(line, chunks, i, core, lead, trail):
    """Return (mark?, reason) for a single-letter chunk."""
    lt = ltype(line)
    m = LETTER.match(core) or POSS.match(core)
    c = m.group(2) if LETTER.match(core) else m.group(1)
    sign = LETTER.match(core).group(1) if LETTER.match(core) else ''
    pw = bare(prev_word(chunks, i)); nw = bare(next_word(chunks, i))
    pw_raw = prev_word(chunks, i)
    if c in FORCE.get(CUR[0], ()): return True, 'letter (by hand)'
    for (a_, b_, letters_) in KEEPR:
        if a_ <= CUR[0] <= b_ and c in letters_: return False, 'label (by hand)'
    if c == 'I' and nw == 'Ching': return False, 'name I Ching'
    if lt == 'head': return False, 'heading'
    if lt == 'table' and re.search(r'(?:^|\|)\s*$', ''.join(chunks[:i])) and re.match(r'\s*\|', ''.join(chunks[i + 1:])) and not lead and not trail:
        return True, 'letter alone in a table cell'
    if lt == 'bib': return False, 'bibliography'
    if sign: return True, 'signed letter'
    if pw in LABEL_BEFORE: return False, 'label after ' + pw
    if nw in LABEL_AFTER: return False, 'note name'
    if re.fullmatch(r'[A-Z]', c) and trail == '.' and (
            re.fullmatch(r'[A-Z]\.', next_word(chunks, i) or '') or
            (re.fullmatch(r'[A-Z][a-z]+|[A-Z]\.', pw_raw or '') and pw_raw not in ('Pauli',) and re.fullmatch(r'[A-Z][a-z]+,?', next_word(chunks, i) or ''))):
        return False, 'initial'
    if ROMAN.match(c) and (ROMAN.match(bare(pw) or '') or ROMAN.match(nw or '') or '–' in (next_word(chunks, i) or '')): return False, 'roman numeral'
    if c in UNITW and re.search(r'\d$', pw_raw): return False, 'unit after number'
    mph = re.fullmatch(r'\x00(\d+)\x00', pw_raw or '')
    if c in UNITW and mph and re.search(r'(?:\d|\d\})\\\)$', STORE[0][int(mph.group(1))][1]): return False, 'unit after a formula ending in a number'
    if c in UNITW and pw in ('units', 'unit'): return False, 'unit after "units"'
    if c == 'A' and not lead and not trail and sentence_start(chunks, i) and re.fullmatch(r"[a-z][a-z’'-]*", nw or '') and nw not in NOTART:
        return False, 'article'
    if c == 'A' and not trail and lead in ('', '“') and re.fullmatch(r'[A-Z][A-Za-z]{2,}[’\']?s?', nw or '') and sentence_start(chunks, i):
        return False, 'article before a capitalised word'
    if c == 'a':
        if trail and trail[0] in ',.;:)': return True, 'letter a before punctuation'
        if nw in NOTART_A or nw == '': return True, 'letter a: ' + (nw or 'end')
        return False, 'article a'
    if c == 'I':
        if sentence_start(chunks, i) and nw in ('am', 'have', 'was', 'will', 'would', 'think', 'can'): return False, 'pronoun I'
    return True, 'letter'

HYPH2 = re.compile(r"^([A-Za-z" + GR + r"])(-[a-z][a-z-]*-)([A-Za-z" + GR + r"])$")
LONESYM = {'†': '\\dagger', '⊥': '\\perp', '∼': '\\sim', '⊕': '\\oplus', '⊗': '\\otimes', '∘': '\\circ', '×': '\\times'}
FUNCTEX = re.compile(r'\\(?:log|ln|sin|cos|tan|exp|det)$')

def pred_tex(name, args, store):
    """\operatorname{Name}(args); capitalised names and event labels inside are text, as the book's \text{Mira}."""
    a = args
    a = re.sub(r'(?<![A-Za-z\\])([A-Z][a-z]{2,})(?![A-Za-z])', lambda m: '\x05' + m.group(1) + '\x05', a)
    a = re.sub(r'(?<![A-Za-z\\])(e\d+)(?![A-Za-z0-9])', lambda m: '\x05' + m.group(1) + '\x05', a)
    t = tex15(a.replace('\x05', ''), store) if '\x05' not in a else None
    if t is None:
        pieces = re.split(r'(\x05[^\x05]*\x05)', a)
        out = []
        for pc in pieces:
            if pc.startswith('\x05'): out.append('\\text{' + pc.strip('\x05') + '}')
            elif pc: out.append(tex15(pc, store))
        t = ''.join(out)
    return '\\operatorname{' + name + '}' + t

def propose15(line, n, skip=lambda n, core: False, prev_line='', next_line=''):
    """Return (new_line, decisions)."""
    s, store = protect(line)
    STORE[0] = store; CUR[0] = n
    chunks = re.split(r'( +)', s)
    pl = re.sub(r'\\\(.*?\\\)', 'M', prev_line).split(); nl = re.sub(r'\\\(.*?\\\)', 'M', next_line).split()
    CTX['prev'] = pl[-1] if pl else ''; CTX['next'] = nl[0] if nl else ''
    lt = ltype(line)
    dec = []
    parts = [None] * len(chunks)   # (lead, tex, trail, kind) for formula chunks; kind 'existing' for markup alone
    glued = {}
    first = next((i for i, c in enumerate(chunks) if c.strip()), None)
    for i, ch in enumerate(chunks):
        if not ch.strip(): continue
        if i == first and ch == '>': continue  # blockquote marker
        lead, core, trail = split_punct(ch)
        if not core: continue
        kinds = ph_kinds(core, store)
        has_ph = bool(kinds)
        if has_ph and any(k != 'M' for k in kinds): continue
        if re.fullmatch(r'\x00\d+\x00', core):
            parts[i] = (lead, store[int(core.strip('\x00'))][1][2:-2], trail, 'existing'); continue
        if re.fullmatch(r'(?:\x00\d+\x00)+', core): continue
        plain = re.sub(r'\x00\d+\x00', '', core)
        rec = {'chunk': unprotect(core, store), 'line': n, 'at': len(unprotect(''.join(chunks[:i]), store)) + len(lead)}
        def put(kind, tex, reason, pre_trail=''):
            parts[i] = (lead, tex, pre_trail + trail, kind)
            rec.update(kind=kind, mark=True, reason=reason, tex=tex); dec.append(rec)
        def keep(kind, reason):
            rec.update(kind=kind, mark=False, reason=reason); dec.append(rec)
        if skip(n, unprotect(core, store)): keep('skip', 'kept by hand'); continue
        if lt in ('head', 'bib') and not any(c in SYM for c in plain): continue
        # a marked letter followed by -word or 's is already right
        if has_ph and re.fullmatch(r"(?:\x00\d+\x00)+(?:-[A-Za-z][\w-]*|['’]s)", core): continue
        # a word glued to markup: a lost space
        mg = re.fullmatch(r"([A-Za-z]{2,}:?)(\x00\d+\x00)", core)
        if mg and mg.group(1).rstrip(':') not in MFUNCS | FUNCS:
            glued[i] = (lead, mg.group(1), mg.group(2), trail)
            rec.update(kind='glued', mark=True, reason='space lost before markup', tex='(space)'); dec.append(rec); continue
        if not has_ph and re.fullmatch(r"[+−±]?[ẋẍẏż]['′]*", core):
            core = unicodedata.normalize('NFD', core)
        if LETTER.match(core) or POSS.match(core):
            mk, why = classify_letter(line, chunks, i, core, lead, trail)
            if mk:
                if POSS.match(core):
                    m = POSS.match(core); put('letter', letter_tex('', m.group(1), '', ''), why, m.group(2))
                else:
                    put('letter', letter_tex(*LETTER.match(core).groups()), why)
            else: keep('letter', why)
            continue
        if HYPH.match(core):
            m = HYPH.match(core); put('hyphen', letter_tex('', m.group(1), '', m.group(2)), 'letter before hyphen', m.group(3)); continue
        if HYPH2.match(core):
            m = HYPH2.match(core)
            parts[i] = (lead, letter_tex('', m.group(1), '', '') + '\x06' + m.group(2) + '\x06' + letter_tex('', m.group(3), '', ''), trail, 'hyphen2')
            rec.update(kind='hyphen', mark=True, reason='letters around a hyphenated word', tex=parts[i][1]); dec.append(rec); continue
        m = PRED.match(core)
        if m and (has_ph or re.fullmatch(r"\((?:[A-Za-z" + GR + r"0-9,′']+)\)", m.group(2))):
            put('predicate', pred_tex(m.group(1), m.group(2), store), 'named predicate or map'); continue
        if not has_ph:
            if is_number(plain): continue
            if is_unit(plain): keep('symbol', 'unit'); continue
            if is_convention(plain): keep('symbol', 'convention'); continue
            if re.fullmatch(r'\d+\.\d+→\d+\.\d+', plain): keep('symbol', 'measure position'); continue
            if plain in ('+', '−', '±', '<', '>', '='): keep('symbol', 'sign standing alone'); continue
            if re.fullmatch(r'[+−±]?\d+(?:/\d+)?(?:–\d+)?', plain): continue
            if LABELPAT.match(core): continue
            if plain in LONESYM: put('symbol', LONESYM[plain], 'symbol standing alone'); continue
        mw = re.fullmatch(r"(.*[^\s-])(-[a-z][a-z-]+)", core)
        if mw and not LABELPAT.match(core) and (any(c in SYM for c in re.sub(r'\x00\d+\x00', '', mw.group(1))) or mathy(mw.group(1))):
            put('symbol', tex15(mw.group(1), store), 'formula before a hyphenated word', mw.group(2)); continue
        if not any(c in SYM for c in plain) and mathy(core):
            put('mathy', tex15(core, store), 'letters with numbers or brackets'); continue
        if any(c in SYM for c in plain) or (has_ph and re.search(r'[A-Za-z' + GR + r'⊕⊗]', plain)):
            put('symbol', tex15(core, store), 'formula outside markup'); continue
        if core in FUNCS:
            parts[i] = (lead, '\\' + core, trail, 'function')
            rec.update(kind='function', mark=None, reason='function word'); dec.append(rec); continue
    # joins
    def is_f(j): return 0 <= j < len(parts) and parts[j] is not None and parts[j][3] not in ('function',)
    res = []; i = 0
    while i < len(chunks):
        if i in glued:
            lead, w, ph, trail = glued[i]
            res.append(lead + w + ' ' + ph + trail); i += 1; continue
        p_ = parts[i]
        if p_ is None or (p_[3] == 'existing' and not (i + 2 < len(chunks) and False)):
            if p_ is not None and p_[3] == 'existing':
                res.append(chunks[i]); i += 1; continue
            res.append(chunks[i]); i += 1; continue
        lead, tex, trail, kind = p_
        j = i
        while True:
            nxt = j + 2
            if trail or nxt >= len(chunks) or chunks[j + 1] != ' ': break
            if parts[nxt] is None:
                mn_ = re.fullmatch(r'(\d+(?:\.\d+)?)([.,;:)]?)', chunks[nxt])
                if mn_ and (kind == 'function' or FUNCTEX.search(tex)):
                    tex = tex + ' ' + mn_.group(1); trail = mn_.group(2); kind = 'symbol'; j = nxt
                    dec.append({'line': n, 'chunk': 'joined', 'kind': 'join', 'mark': True, 'reason': 'function with its argument', 'tex': tex})
                break
            l2, t2, tr2, k2 = parts[nxt]
            if l2: break
            if (kind == 'function' or FUNCTEX.search(tex)) and k2 != 'function':
                tex = tex + ' ' + t2; trail = tr2; kind = 'symbol'; j = nxt
                dec.append({'line': n, 'chunk': 'joined', 'kind': 'join', 'mark': True, 'reason': 'function with its argument', 'tex': tex}); continue
            if k2 == 'existing' and re.match(r'(?:e_\{|\\hat|\\mathbf)', t2) and kind in ('letter', 'mathy', 'symbol'):
                tex = tex + ' ' + t2; trail = tr2; j = nxt
                dec.append({'line': n, 'chunk': 'joined', 'kind': 'join', 'mark': True, 'reason': 'coefficient and unit vector', 'tex': tex}); continue
            break
        if kind == 'function':
            # a function word with no argument stays text
            res.append(chunks[i]); i += 1; continue
        if kind == 'hyphen2':
            a, mid, b = tex.split('\x06')
            res.append(lead + '\\(' + a + '\\)' + mid + '\\(' + b + '\\)' + trail); i = j + 1; continue
        res.append(lead + '\\(' + tex + '\\)' + trail)
        i = j + 1
    new = unprotect(''.join(res), store)
    return new, dec
