"""Independent checks of Master 20 against Master 19 final (shares no code with make20.py).
Usage: python3 -I check20.py MASTER19FINAL MASTER20 CHANGES_20.tsv READ_LOG_20.tsv
Prints one line per check, PASS or FAIL with the first offending lines, and exits 1 on any FAIL.
Checks:
 D1  same line count; every changed line is listed in CHANGES_20.tsv with both texts, and no other
 D2  every listed line names read-log rows that exist (2-53), or G1
 D3  inline formulas: \\( and \\) alternate on every changed line, braces balance inside each,
     no "\\)\\(" or "\\),\\(" run-together, Markdown emphasis markers pair up, and every
     command on a changed line is one the book already uses (catches \\subseteqK)
 D4  whole book: no \\ln, no raw \\emph or \\L{}, no \\operatorname{sgn}, no
     doubled-bar norm "||", no \\Sigma used as a sum, no literal comma opening a script ("^{,"),
     no "not-P", no "MIT6", no "\\) mod", no clause comma inside a formula before " a ";
     and no \\mathcal H in Appendix L (G1)
 D5  J4: none of the phrases that point to the group's own texts remains
 D6  notes: every note [1]-[132] except [84] is called out in the text, at least once, outside
     the notes themselves; [101]-[120] exactly once
 D7  the plain-text variable a: none of the fifteen phrases of rows 18 and 48 remains
 D8  probability: no plain P(...) probability in the four places of row 33; B.8's P row lists no
     "probability notation"
 D9  Appendix L: 116 L.2 entries and 116 L.4 rows agree figure by figure (title, chapter or
     appendix, page); figures listed in ascending order in each family; register pages never
     decrease with the figure number, and the rows run in figure order; every L.3 figure list is sorted and names only figures
     whose L.2 entry lists that operation
 D10 Appendix F (F.8-F.10) and Chapter 101 (101.7-101.8): EX09's interval is K, the half-width in
     Chapter 101 is r, and no R remains as a half-width there
"""
import csv
import re
import sys

csv.field_size_limit(10 ** 8)
m19p, m20p, chp, logp = sys.argv[1:5]
A = open(m19p, encoding='utf-8').read().split('\n')
B = open(m20p, encoding='utf-8').read().split('\n')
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


# D1
bad = []
if len(A) != len(B):
    bad.append(f'line count {len(A)} -> {len(B)}')
rows = list(csv.reader(open(chp, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))[1:]
listed = {}
for r in rows:
    listed[int(r[0])] = r
changed = [i + 1 for i in range(min(len(A), len(B))) if A[i] != B[i]]
for n in changed:
    r = listed.get(n)
    if not r:
        bad.append(f'{n}: changed but not listed')
    elif r[2] != A[n - 1] or r[3] != B[n - 1]:
        bad.append(f'{n}: listed texts differ from the masters')
for n in listed:
    if n not in changed:
        bad.append(f'{n}: listed but unchanged')
report('D1 changed lines = CHANGES_20.tsv', bad)

# D2
logrows = {r[0] for r in list(csv.reader(open(logp, encoding='utf-8'), delimiter='\t'))[1:]}
bad = []
for n, r in listed.items():
    for x in r[1].split(','):
        if x != 'G1' and x not in logrows:
            bad.append(f'{n}: row {x}')
report('D2 every change names a read-log row', bad)

# D3
known = set(re.findall(r'\\[A-Za-z]+', '\n'.join(A)))
bad = []
for n in changed:
    s = B[n - 1]
    toks = re.findall(r'\\\(|\\\)', s)
    if any(t != ('\\(' if k % 2 == 0 else '\\)') for k, t in enumerate(toks)) or len(toks) % 2:
        bad.append(f'{n}: delimiters')
    for f in re.findall(r'\\\((.*?)\\\)', s):
        depth = 0
        for ch in re.sub(r'\\[{}]', '', f):
            depth += (ch == '{') - (ch == '}')
            if depth < 0:
                break
        if depth:
            bad.append(f'{n}: braces in {f[:40]}')
    if re.search(r'\\\)\\\(|\\\),\\\(', s):
        bad.append(f'{n}: run-together formulas')
    for cmd in set(re.findall(r'\\[A-Za-z]+', s)) - known:
        bad.append(f'{n}: command {cmd} occurs nowhere in Master 19 final')
    plain = re.sub(r'\\\(.*?\\\)', '', s)
    if plain.count('**') % 2 or (plain.replace('**', '').count('*') % 2 and not plain.lstrip().startswith('* ')):
        bad.append(f'{n}: emphasis markers')
report('D3 formulas and emphasis well formed on changed lines', bad)

# D4
text = '\n'.join(B)
pats = {
    r'\ln': r'\\ln(?![A-Za-z])', r'\emph': r'\\emph\{', r'\L{}': r'\\L\{\}',
    'sgn': r'\\operatorname\{sgn\}', '|| norm': r'\|\|[^|]*\|\|', r'\Sigma as sum': r'\\Sigma(_\{|\s*\\eta)',
    '^{,': r'[\^_]\{,', 'not-P': r'not-P', 'MIT6.': r'MIT6\.', r'\) mod': r'\\\) mod ',
    'comma in formula before a': r',\\\) a ',
}
bad = []
for name, p in pats.items():
    for i, s in enumerate(B, 1):
        if re.search(p, s):
            bad.append(f'{name} at {i}: {s[:80]}')
# G1: Appendix L writes the Hilbert space H (the book's \mathcal H elsewhere is the hexagram set)
l2 = B.index('L.2 Figures by family')
bad += [f'\\mathcal H in Appendix L at {i}' for i in range(l2 + 1, len(B) + 1) if '\\mathcal H' in B[i - 1]]
report('D4 whole-book notation rules', bad)

# D5
j4 = ["the project's", 'Codex', 'Method source', 'Pattern passages', 'Method and Pattern', 'Principle of Non-defeat',
      'practical sources', 'documented construction', 'correction record documents', "The source's practical aim",
      "The source's spiral", 'strategic caution', 'shared plan', 'project text', 'project copy']
bad = [f'{w} at {i}' for i, s in enumerate(B, 1) for w in j4 if w in s]
report('D5 no pointer to the group\'s own texts', bad)

# D6
note_lines = {i for i, s in enumerate(B, 1) if re.match(r'\[\d+\] ', s)}
called = {}
for i, s in enumerate(B, 1):
    if i in note_lines:
        continue
    for m in re.finditer(r'\[(\d+(?:,\d+)*)\]', s):
        for x in m.group(1).split(','):
            called[int(x)] = called.get(int(x), 0) + 1
bad = [f'[{n}] not called out' for n in range(1, 133) if n != 84 and not called.get(n)]
bad += [f'[{n}] called {called.get(n, 0)} times' for n in range(101, 121) if called.get(n, 0) != 1]
report('D6 every note called out', bad)

# D7
phrases = ['disabling a concerns', "violates a's", 'let a now', 'Doubling a reduces', 'keeping a fixed',
           'decreases of a down', 'with a fixed at 3', 'withdrawal from a supplies', 'when a still approaches',
           'fixed a fails', 'changing a matters', 'Depends on a?', 'Recovering a uses', 'changes a first',
           'as a approaches one', 'Action a enables']
bad = [f'{p} at {i}' for i, s in enumerate(B, 1) for p in phrases if p in s]
report('D7 the variable a is never plain text in the listed places', bad)

# D8
bad = []
for i, s in enumerate(B, 1):
    if re.search(r'(?<![\\\w])P\((X=|[+-],[+-]\)|s,t\\mid)', s) or re.search(r'(?<![\\\w])P_[AB]\(', s):
        bad.append(f'{i}: {s[:80]}')
    if s.startswith('| \\(P\\) |') and 'probability' in s:
        bad.append(f'{i}: B.8 row still lists probability')
report('D8 probability written \\Pr', bad)

# D9
bad = []
try:
    s2, s3, s4 = B.index('L.2 Figures by family'), B.index('L.3 Index by operation'), B.index('L.4 Complete figure register')
    ent, fam, ops, cur = {}, [], {}, None
    for i in range(s2, s3):
        if re.match(r'^L\.2\.\d ', B[i]):
            fam.append([])
        m = re.match(r'^Figure (\d+)\. (.*)\. ((?:Chapters? |Appendix ).*), page (\d+)\.$', B[i])
        if m:
            n = int(m.group(1))
            ent[n] = (m.group(2), m.group(3), int(m.group(4)))
            fam[-1].append(n)
            cur = n
        if B[i].startswith('Operations: ') and cur:
            ops[cur] = B[i][12:].rstrip('.')
    reg, order = {}, []
    for i in range(s4, len(B)):
        m = re.match(r'^\| (\d+) \| (.*?) \| (\w+) \| (\d+) \|$', B[i])
        if m:
            reg[int(m.group(1))] = (m.group(2), int(m.group(4)))
            order.append(int(m.group(1)))
    if order != sorted(order):
        bad.append('L.4 rows not in figure order')
    if sorted(ent) != list(range(1, 117)) or sorted(reg) != list(range(1, 117)):
        bad.append(f'counts L.2 {len(ent)} L.4 {len(reg)}')
    for n in range(1, 117):
        if n in ent and n in reg and (ent[n][0] != reg[n][0] or ent[n][2] != reg[n][1]):
            bad.append(f'Figure {n}: L.2 {ent[n]} vs L.4 {reg[n]}')
    for f in fam:
        if f != sorted(f):
            bad.append(f'family order {f[:8]}')
    pg = [reg[n][1] for n in range(1, 117) if n in reg]
    bad += [f'register page drops at Figure {k + 2}' for k in range(len(pg) - 1) if pg[k + 1] < pg[k]]
    for i in range(s3, s4):
        m = re.match(r'^\d+\. ([^:]+): .*Figures? ([\d, ]+)\.$', B[i])
        if m:
            nums = [int(x) for x in m.group(2).split(', ')]
            if nums != sorted(nums):
                bad.append(f'L.3 line {i + 1} not sorted')
            for n in nums:
                if m.group(1) not in ops.get(n, ''):
                    bad.append(f'L.3 {m.group(1)}: Figure {n} does not list it')
except ValueError as e:
    bad.append(str(e))
report('D9 Appendix L consistent', bad)

# D10
bad = []
f8 = B.index('F.8 Disturbance reserve under an explicit feedback')
blk = '\n'.join(B[f8:f8 + 90])
if r'\mathcal K' in blk or 'K=[-R,R]' not in blk:
    bad.append('Appendix F interval')
c7 = B.index('101.7 Executable Controls Can Have Different Continuation Effects')
c9 = B.index('101.9 Influence, Constraint, and the Conditions of Refusal')
for i in range(c7, c9):
    if re.search(r'(?<![A-Za-z\\])R(?![A-Za-z_])', B[i]) and 'resource ceiling \\(R\\)' not in B[i]:
        bad.append(f'{i + 1}: R in 101.7-101.8: {B[i][:70]}')
if 'r=b-\\frac{D}{\\omega_0}>0.' not in '\n'.join(B[c7:c9]):
    bad.append('101.7 does not define r')
report('D10 EX09 interval K and Chapter 101 half-width r', bad)

print('checks failed:', fails)
sys.exit(1 if fails else 0)
