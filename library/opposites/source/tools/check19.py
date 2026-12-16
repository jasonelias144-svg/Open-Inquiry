"""Independent checks of Master 19 against Master 18 (shares no code with make19.py).
Usage: python3 -I check19.py MASTER18 MASTER19 PATCH_19.tsv READ_LOG.tsv [FIGURE_PAGE_LOCATORS.json]
Prints one line per check, PASS or FAIL with the first offending lines, and exits 1 on any FAIL.
Checks:
 C1  same line count; every changed line is listed in PATCH_19.tsv with both texts, and no other
 C2  every patch line names a read_log row that exists (0 = atlas page numbers)
 C3  inline formulas: \\( and \\) alternate on every changed line; braces balance inside each
 C4  no formula broken by the patch: no "\\)\\(" or "\\),\\(" adjacency on changed lines, no \\ldots
     run into a letter
 C5  no set, interval, tuple or list of numbers written as plain text in prose (citations such as
     ".[1,7]", reference lines, display blocks, Mermaid blocks and table cells holding only a list
     are allowed)
 C6  names of people inside formulas use \\text{...}; no plain {Mira...} or (Mira,...) outside formulas
 C7  no British spellings from the row 72 list (also after "re" or before "/") outside reference
     lines, web addresses and quoted titles
 C8  Appendix L: 116 L.2 entries and 116 L.4 rows, the two agree figure by figure (and with the
     locator file when given)
 C9  web addresses: none holds a space-split file name or a no-break space, and no line ends "URL ."
 C10 small rules: "BWV 1080" in prose only with a no-break space, no "0=yin", no "Chapter X, page" for an appendix, no "N,m",
     no "\\mathrm{Mira}", no \\operatorname{Sp|Li|Before|Sole}, register titles bold (22) with italic field labels (66), glossary headwords
     bold (119) and still in alphabetical order
 C11 game chapters (36, 39, 109): no choice letter C or D outside formulas
 C12 every Markdown emphasis marker pairs up on changed lines (even count of "**", of lone "*")"""
import sys, re, json

m18p, m19p, patchp, logp = sys.argv[1:5]
locp = sys.argv[5] if len(sys.argv) > 5 else None
A = open(m18p, encoding='utf-8').read().split('\n')
B = open(m19p, encoding='utf-8').read().split('\n')
fails = 0

def report(name, bad, limit=6):
    global fails
    if bad:
        fails += 1
        print('FAIL', name, '(%d)' % len(bad))
        for x in bad[:limit]:
            print('     ', str(x)[:220])
    else:
        print('PASS', name)

def regions(L):
    disp, fence = set(), set()
    d = f = False
    for i, l in enumerate(L, 1):
        s = l.strip()
        if l.startswith('```'):
            f = not f; fence.add(i); continue
        if f:
            fence.add(i); continue
        if s.startswith('\\['): d = True
        if d: disp.add(i)
        if d and s.endswith('\\]'): d = False
    return disp, fence

disp, fence = regions(B)
REF = re.compile(r'^(\[\d+\]|\[[A-M]\d\]) ')
INLINE = re.compile(r'\\\((.*?)\\\)')
URL = re.compile(r'https?://\S+')

def prose(l):
    """the line with inline formulas and URLs blanked out"""
    return URL.sub(' ', INLINE.sub(' M ', l))

# C1
changed = [i for i in range(1, min(len(A), len(B)) + 1) if A[i-1] != B[i-1]]
rows = [r.split('\t') for r in open(patchp, encoding='utf-8').read().split('\n')[1:] if r]
listed = {int(r[0]): r for r in rows}
bad = []
if len(A) != len(B): bad.append('line count %d -> %d' % (len(A), len(B)))
for i in changed:
    r = listed.get(i)
    if not r or r[2] != A[i-1] or r[3] != B[i-1]: bad.append('line %d changed but not listed exactly' % i)
for i in listed:
    if i not in changed: bad.append('line %d listed but not changed' % i)
report('C1 line count and patch list (%d lines changed)' % len(changed), bad)

# C2
nlog = len(open(logp, encoding='utf-8').read().rstrip('\n').split('\n'))
bad = []
for r in rows:
    for x in r[1].split(','):
        if not x.isdigit() or not (x == '0' or 2 <= int(x) <= nlog): bad.append((r[0], r[1]))
report('C2 every changed line names a read_log row (rows 2-%d)' % nlog, bad)

# C3
bad = []
for i in changed:
    l = B[i-1]
    toks = re.findall(r'\\\(|\\\)', l)
    if any(t != ('\\(' if k % 2 == 0 else '\\)') for k, t in enumerate(toks)) or len(toks) % 2:
        bad.append((i, 'delimiters', l[:120])); continue
    for f in INLINE.findall(l):
        g = re.sub(r'\\[{}]', '', f); depth = 0; ok = True
        for ch in g:
            depth += (ch == '{') - (ch == '}')
            if depth < 0: ok = False
        if depth or not ok: bad.append((i, 'braces', f[:100]))
report('C3 formula delimiters and braces on changed lines', bad)

# C4
bad = []
for i in changed:
    l = B[i-1]
    for pat in (r'\\\)\\\(', r'\\\),\\\(', r'\\\):\\\(', r'\\ldots[A-Za-z]'):
        if re.search(pat, l) and not re.search(pat, A[i-1]): bad.append((i, pat, l[:120]))
report('C4 no formula split or run together by the patch', bad)

# C5
NUM = r'[-\u2212]?\d+(?:\.\d+)?(?:/\d+)?'
PLAIN = [re.compile(p) for p in (
    r'(?<![\w\\])\((?:%s|\?)(?:,(?:%s|\?|\(%s(?:,%s)+\)))+\)' % (NUM, NUM, NUM, NUM),      # tuple
    r'(?<!\\)\{(?:%s|…)(?:,(?:%s|…))*\}' % (NUM, NUM),                                     # set
    r'(?:(?<=\s)|^)[\[(]%s,%s[\])]' % (NUM, NUM),                                           # interval
    r'(?<![\w.,/(\\\-{])%s(?:,%s){2,}(?![\w/)}\]])' % (NUM, NUM))]                         # list of 3+
bad = []
for i, l in enumerate(B, 1):
    if i in disp or i in fence or REF.match(l): continue
    t = prose(l)
    for p in PLAIN:
        for m in p.finditer(t):
            g = m.group(0)
            if re.fullmatch(r'\d{1,3}(,\d{3})+', g): continue
            if l.startswith('|'):
                cell = t[:m.start()].split('|')[-1].strip() == '' and t[m.end():].lstrip().startswith('|')
                if cell and re.fullmatch(r'[\d,]+', g): continue
            if re.fullmatch(r'[01]{2,}(,[01]{2,})+', g): continue
            after = t[m.end():m.end() + 6]
            if re.match(r', (or|and) ', after): continue
            bad.append((i, g, t[max(0, m.start() - 40):m.end() + 20]))
report('C5 no plain-text sets, intervals, tuples or number lists in prose', bad)

# C6
bad = []
for i, l in enumerate(B, 1):
    if re.search(r'\\mathrm\{(Mira|Sol|Rao)\}', l): bad.append((i, 'mathrm name', l[:100]))
    if i in disp or i in fence or REF.match(l): continue
    t = prose(l)
    if re.search(r'[{(][^{}()]*\b(Mira|Sol|Rao)\b[^{}()]*,[^{}()]*[})]|[{(][^{}()]*,[^{}()]*\b(Mira|Sol|Rao)\b[^{}()]*[})]', t):
        m = re.search(r'[{(][^{}()]*\b(Mira|Sol|Rao)\b[^{}()]*[})]', t)
        if m and ',' in m.group(0) and not re.search(r'\b(and|or|the|a|in|to|of)\b', m.group(0)):
            bad.append((i, 'plain name tuple', m.group(0)))
    if re.search(r'(?<!\\)\{(Mira|Sol|Rao)\}', t): bad.append((i, 'plain name set', t[:100]))
report('C6 names of people in formulas', bad)

# C7
BRIT = r'(labell(?:ed|ing)|cancell(?:ed|ing)|(?:centi|milli|kilo)?metres?|signalling|colours?|modell(?:ed|ing)|grey|catalogue|programme|centres?|licence)'
bad = []
for i, l in enumerate(B, 1):
    if REF.match(l): continue
    t = URL.sub(' ', re.sub(r'“[^”]*”', ' ', l))
    for m in re.finditer(r'(?<![\w])(?:re)?' + BRIT + r'(?![\w])', t, re.I):
        bad.append((i, m.group(0)))
report('C7 American spelling outside references and quoted titles', bad)

# C8
L0, L1 = B.index('APPENDIX L'), B.index('APPENDIX M')
two, four = {}, {}
for i in range(L0 + 1, L1):
    m = re.match(r'^Figure (\d+)\. .*, page (\d+)\.', B[i])
    if m: two[int(m.group(1))] = int(m.group(2))
    m = re.match(r'^\| (\d+) \| .* \| (\d+) \|$', B[i])
    if m and 1 <= int(m.group(1)) <= 116: four[int(m.group(1))] = int(m.group(2))
bad = []
if sorted(two) != list(range(1, 117)): bad.append('L.2 entries: %d' % len(two))
if sorted(four) != list(range(1, 117)): bad.append('L.4 rows: %d' % len(four))
bad += ['figure %d: L.2 page %s, L.4 page %s' % (k, two.get(k), four.get(k)) for k in range(1, 117) if two.get(k) != four.get(k)]
if locp:
    loc = {int(k): v for k, v in json.load(open(locp))['physical_pages'].items()}
    bad += ['figure %d: master %s, locator %s' % (k, two.get(k), loc.get(k)) for k in range(1, 117) if two.get(k) != loc.get(k)]
report('C8 Appendix L page numbers (L.2 = L.4%s)' % (' = locator file' if locp else ''), bad)

# C9
bad = []
for i, l in enumerate(B, 1):
    for m in re.finditer(r'(https?://\S+) (\S+)', l):
        if re.match(r'^[\w%./-]*\.(pdf|ly|html?)\b', m.group(2)) or (m.group(2)[:1].isdigit() and '/' in m.group(2)):
            bad.append((i, 'space-split address', m.group(1)[-40:] + ' ' + m.group(2)[:20]))
    for u in re.findall(r'https?://[^ \t]+', l):
        if '\u00a0' in u: bad.append((i, 'no-break space in address', u[-50:]))
    if re.search(r'https?://\S+ \.$', l): bad.append((i, 'line ends "URL ."'))
report('C9 web addresses', bad)

# C10
bad = []
for i, l in enumerate(B, 1):
    p = ''.join(x for x in re.split(r'(https?://\S+)', l) if not x.startswith('http'))
    if 'BWV1080' in p: bad.append((i, 'BWV1080'))
    if 'BWV 1080' in p: bad.append((i, 'BWV 1080 with an ordinary space'))
    if '0=yin' in l: bad.append((i, '0=yin'))
    if re.search(r'Chapter [A-M], page \d', l): bad.append((i, 'Chapter X, page'))
    if re.search(r'\d\)? ?N,m\b|N,m\\', l): bad.append((i, 'N,m'))
    if re.search(r'\\operatorname\{(Sp|Li|Before|Sole)\}', l): bad.append((i, 'relation name in \\operatorname'))
G0, G1, I0, I1 = B.index('APPENDIX G'), B.index('APPENDIX H'), B.index('APPENDIX I'), B.index('APPENDIX J')
titles = [l for l in B[G0:G1] if re.match(r'^\*\*G\d\d — .+\*\*$', l)]
plain_titles = [l for l in B[G0:G1] if re.match(r'^G\d\d — ', l)]
labels = [l for l in B[G0:G1] if re.match(r'^\*(Statement and conditions:|Status and support:|Location:)\*', l)]
plain_labels = [l for l in B[G0:G1] if re.match(r'^(Statement and conditions:|Status and support:|Location:)', l)]
heads = [re.match(r'^\*\*(.+?)\*\* — ', l).group(1) for l in B[I0:I1] if re.match(r'^\*\*(.+?)\*\* — ', l)]
plain_heads = [l for l in B[I0:I1] if re.match(r'^[A-Z][A-Za-z ()-]*? — ', l)]
if len(titles) != 22 or plain_titles: bad.append('register titles bold %d, plain %d' % (len(titles), len(plain_titles)))
if len(labels) != 66 or plain_labels: bad.append('register labels italic %d, plain %d' % (len(labels), len(plain_labels)))
if len(heads) != 119 or plain_heads: bad.append('glossary headwords bold %d, plain %d' % (len(heads), len(plain_heads)))
if heads != sorted(heads, key=str.lower): bad.append('glossary not alphabetical')
report('C10 small rules (BWV, yin/yang, appendix locators, units, register, glossary)', bad)

# C11
heads_all = [(i + 1, l) for i, l in enumerate(B) if re.match(r'^(CHAPTER|APPENDIX) ', l)]
def chapter(name):
    s = [i for i, l in heads_all if l == name][0]
    e = min([i for i, _ in heads_all if i > s] + [len(B) + 1])
    return range(s, e)
bad = []
for ch in ('CHAPTER 36', 'CHAPTER 39', 'CHAPTER 109'):
    for i in chapter(ch):
        if i in disp or i in fence: continue
        t = prose(B[i-1])
        for m in re.finditer(r'(?<![\w\\.\-/’\'])(CC|CD|DC|DD|C|D)(?![\w\-/’\'])', t):
            bad.append((ch, i, t[max(0, m.start() - 30):m.end() + 20]))
report('C11 game letters in Chapters 36, 39, 109', bad)

# C12
bad = []
for i in changed:
    l = INLINE.sub(' ', B[i-1])
    if l.count('**') % 2: bad.append((i, '**'))
    if len(re.findall(r'(?<!\*)\*(?!\*)', l)) % 2: bad.append((i, '*'))
report('C12 emphasis markers pair up on changed lines', bad)

print('RESULT:', 'all checks pass' if not fails else '%d checks fail' % fails)
sys.exit(1 if fails else 0)
