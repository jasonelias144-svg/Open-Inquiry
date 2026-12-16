"""Claude, Revision 17: checks on Master 17 against Master 16. Written separately from apply17.py.

Usage: python3 -I check17.py MASTER16 MASTER17 REPORT.json EDITS.tsv [EDITS.tsv ...]

1. Nothing changed outside the edits: every line of Master 16 that no edit names
   appears unchanged and in order in Master 17, and each edited line, rebuilt here
   with difflib from its edits, equals what Master 17 holds in its place.
2. Labels: every label is well formed, lies in the section its number names, and
   the labels of each section are numbered 1, 2, 3 in reading order.
3. Every "Definition s.n.k" and "Result s.n.k" mentioned in the text exists.
4. The forms Revision 17 retires are gone: the second converse notation, R_{a,b}
   and rho_K, r^{*}, fixed state/word/value/input, coarse-graining; "state space"
   remains only in Chapters 67, 77 and 78; Cov only as the coverage flag of 40.5,
   the covariance of Chapter 85 and its Appendix B row.
5. "restriction" remains only on lines Claude sorted as the set sense (or kept on
   purpose), and every limiting-condition line changed.
6. The retired labels are gone, the renumbered ones exist, the label counts are
   184 definitions and 159 results, and the glossary has its new entry in order.
Any failure is listed; the exit code is the number of failed checks.
"""
import csv, difflib, json, re, sys

m16p, m17p, rep_p, *edit_files = sys.argv[1:]
A = open(m16p, encoding='utf-8').read().split('\n')
B = open(m17p, encoding='utf-8').read().split('\n')
DELETE = '<DELETE-LINE>'
fails = {}
def fail(check, msg):
    fails.setdefault(check, []).append(msg)

edits = {}
for p in edit_files:
    for r in csv.DictReader(open(p, encoding='utf-8'), delimiter='\t'):
        edits.setdefault(int(r['line']), []).append((r['old'], r['new']))

# 1. rebuild every edited line independently and walk both masters together
def rebuild(line, eds):
    if any(new == DELETE for _, new in eds):
        return None
    parts = []
    for old, new in eds:
        at = line.index(old)
        ops = [o for o in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes() if o[0] != 'equal']
        i1, i2 = min(o[1] for o in ops), max(o[2] for o in ops)
        j1, j2 = min(o[3] for o in ops), max(o[4] for o in ops)
        parts.append((at + i1, at + i2, new[j1:j2]))
    parts.sort()
    for x, y in zip(parts, parts[1:]):
        if y[0] < x[1]:
            raise ValueError('overlap')
    for a, b, rep in reversed(parts):
        line = line[:a] + rep + line[b:]
    return line

origin = []          # Master 17 line index -> Master 16 line number
j = 0
for n, line in enumerate(A, 1):
    if n in edits:
        seg = rebuild(line, edits[n])
        if seg is None:
            continue
        seg_lines = seg.split('\n')
        if B[j:j + len(seg_lines)] != seg_lines:
            fail(1, f'line {n}: Master 17 differs from its rebuilt edit'); break
        origin += [n] * len(seg_lines); j += len(seg_lines)
    else:
        if j >= len(B) or B[j] != line:
            fail(1, f'line {n}: unedited line changed or missing'); break
        origin.append(n); j += 1
if j != len(B) and 1 not in fails:
    fail(1, f'Master 17 has {len(B) - j} unexplained extra lines')
origin += [None] * (len(B) - len(origin))   # after a check-1 failure the mapping is partial

# 2. labels
label_rx = re.compile(r'^\*\*(Definition|Result) (\d+)\.(\d+)\.(\d+)(?: \(G\d\d\))?\.\*\*$')
sec_rx = re.compile(r'^(\d+)\.(\d+) \S')
sec, counters, labels = None, {}, {}
in_body = False
for i, l in enumerate(B):
    if l == 'CHAPTER 1': in_body = True
    if l == 'APPENDIX A': in_body = False
    m = sec_rx.match(l)
    if m and in_body: sec = (int(m.group(1)), int(m.group(2)))
    if l.startswith('**Definition') or l.startswith('**Result'):
        m = label_rx.match(l)
        if not m:
            fail(2, f'M17 line {i+1}: malformed label {l!r}'); continue
        kind, s, nn, k = m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4))
        if (s, nn) != sec:
            fail(2, f'M17 line {i+1}: {kind} {s}.{nn}.{k} lies in section {sec}')
        counters[(s, nn)] = counters.get((s, nn), 0) + 1
        if k != counters[(s, nn)]:
            fail(2, f'M17 line {i+1}: {kind} {s}.{nn}.{k} should be number {counters[(s, nn)]}')
        labels[(kind, f'{s}.{nn}.{k}')] = i + 1

# 3. references
ref_rx = re.compile(r'\b(Definitions?|Results?) (\d+\.\d+\.\d+)((?:(?:,| and|, and) \d+\.\d+\.\d+)*)')
for i, l in enumerate(B):
    if label_rx.match(l): continue
    for m in ref_rx.finditer(l):
        kind = 'Definition' if m.group(1).startswith('Definition') else 'Result'
        for num in [m.group(2)] + re.findall(r'\d+\.\d+\.\d+', m.group(3)):
            if (kind, num) not in labels:
                fail(3, f'M17 line {i+1}: {kind} {num} does not exist')

# 4. retired forms
chap_of = []
c = None
for l in B:
    m = re.match(r'^CHAPTER (\d+)$', l)
    if m: c = int(m.group(1))
    if re.match(r'^APPENDIX [A-Z]$', l): c = 'app'
    chap_of.append(c)
retired = [(r'\\mathrm\{op\}', 'second converse notation'), (r'R_\{a,b\}', 'R_{a,b}'),
           (r'\\rho_\{?[KJ]', 'rho_K'), (r'r\^\{\*\}', 'r^{*}'), (r'(?<![\w^_{])r\*', 'r*'),
           (r'(?<![\w-])[Ff]ixed[ -](?:state|input|value|word)s?(?![\w-])', 'fixed state/input/value/word'),
           (r'[Cc]oarse-grain', 'coarse-graining')]
for i, l in enumerate(B):
    for rx, name in retired:
        if re.search(rx, l):
            if name == 'fixed state/input/value/word' and l.startswith('Fixed point —'):
                continue  # the glossary names the words the text avoids
            if name == 'coarse-graining' and l.startswith('Aggregation —'):
                continue
            fail(4, f'M17 line {i+1}: retired form {name}')
    if re.search(r'state space', l, re.I) and chap_of[i] not in (67, 77, 78) and not l.startswith('Carrier —'):
        fail(4, f'M17 line {i+1}: "state space" outside Chapters 67, 77, 78')
    if re.search(r'Cov\b', l):
        ok = (chap_of[i] == 40 and '\\mathrm{Cov}' in l) or (chap_of[i] == 85 and '\\operatorname{Cov}' in l) \
             or l.startswith('| \\(\\mathrm{Cov}\\) |')
        if not ok or re.search(r'(?<![\\a-z{])Cov\b', l.replace('\\mathrm{Cov}', '').replace('\\operatorname{Cov}', '')):
            fail(4, f'M17 line {i+1}: Cov outside its declared uses')

# 5. restriction
keep_set = {1252, 1389, 1400, 1718, 1725, 1733, 1749, 3291, 4413, 4419, 4440, 5548, 5561, 6065, 6092, 6125,
            6195, 6519, 8730, 8732, 8799, 9192, 9201, 9213, 9291, 10125, 10148, 11909, 12772, 13838, 28310,
            28943, 29958, 31645, 31706, 31949, 32673, 32956, 33881, 34097, 34487, 34575, 34790, 34889, 34949,
            34995, 35293, 35476,
            18399, 28320, 28340, 29993, 26799, 27370, 27372, 35122, 35430,
            34419}  # 34419: the glossary's Constraint entry names the word it avoids
change_set = {2800, 2978, 4758, 5319, 6328, 11517, 14393, 16340, 16603, 16625, 16706, 17081, 17119, 17206,
              17346, 20062, 21974, 25263, 25681, 25703, 25705, 25719, 25883, 26437, 27003, 28530, 30591, 30602,
              30612, 31385, 31692, 32621}
rrx = re.compile(r'(?<![\w-])[Rr]estrictions?(?![\w-])')
for i, l in enumerate(B):
    if rrx.search(l) and origin[i] is not None and origin[i] not in keep_set:
        if not (origin[i] == 31385 and 'restriction' not in l):
            fail(5, f'M17 line {i+1} (M16 {origin[i]}): "restriction" on a line not sorted as kept')
changed_lines = {origin[i] for i in range(len(B))}
for n in change_set:
    if any(rrx.search(B[i]) for i in range(len(B)) if origin[i] == n) and n != 28320:
        fail(5, f'M16 line {n}: limiting-condition "restriction" still present')

# 6. retired labels, counts, glossary
for gone in [('Definition', '21.2.1'), ('Definition', '27.3.1'), ('Definition', '43.2.1'),
             ('Definition', '52.2.2'), ('Result', '44.2.3'), ('Result', '27.3.2')]:
    if gone in labels: fail(6, f'{gone} should be gone')
for there in [('Result', '27.3.1'), ('Definition', '44.2.1'), ('Result', '44.2.2'), ('Definition', '52.3.2'),
              ('Definition', '15.4.1'), ('Definition', '34.7.1'), ('Definition', '20.5.1'), ('Definition', '24.7.1'),
              ('Definition', '24.7.2'), ('Definition', '18.5.1')]:
    if there not in labels: fail(6, f'{there} missing')
nd = sum(1 for k in labels if k[0] == 'Definition'); nr = sum(1 for k in labels if k[0] == 'Result')
if (nd, nr) != (184, 159): fail(6, f'label counts {nd} definitions, {nr} results; expected 184, 159')
heads = [l.split(' — ')[0] for l in B if re.match(r'^[A-Z][^|]{0,60} — ', l) and B.index(l) > 34360]
if 'Admissible' not in heads: fail(6, 'glossary entry Admissible missing')
else:
    k = heads.index('Admissible')
    if not (heads[k - 1] == 'Action' and heads[k + 1] == 'Agency'): fail(6, 'Admissible out of order')

report = {'checks_failed': sorted(fails), 'failures': fails, 'labels': {'definitions': nd, 'results': nr},
          'm17_lines': len(B), 'edited_m16_lines': len(edits)}
json.dump(report, open(rep_p, 'w'), indent=1)
for k in range(1, 7):
    print(f'check {k}:', 'ok' if k not in fails else f'FAIL ({len(fails[k])}) ' + '; '.join(fails[k][:5]))
sys.exit(len(fails))
