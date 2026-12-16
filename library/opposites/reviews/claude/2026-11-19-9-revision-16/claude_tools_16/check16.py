"""Claude, Revision 16: checks on Master 16 against Master 15.

Usage: python3 -I check16.py MASTER15 MASTER16 REPORT.json

1. Every difference between Master 15 and Master 16 is one of: a label line,
   a paragraph split before a label (the joined text unchanged), a listed
   repair, a listed rename, the key paragraph, the Section 20.3 sentence, or
   an Appendix G location suffix. Anything else fails.
2. Every label has the form **Definition s.n.** or **Result s.n (Gnn).**,
   stands on its own line after a blank line and before a prose line, lies in
   the section its number names, and the numbers in each section run 1, 2, 3
   in reading order.
3. Every register entry G01-G22 has a labelled result, and its Location line
   names exactly those labels.
4. Every reference to a label in the text names a label that exists, and no
   old "Proposition 20.A/20.B/21.A" remains.
"""
import sys, re, json, subprocess
m15, m16, rep_p = sys.argv[1:4]
R = json.load(open(rep_p, encoding='utf-8'))
A = open(m15, encoding='utf-8').read().split('\n')
B = open(m16, encoding='utf-8').read().split('\n')
LAB = re.compile(r'^\*\*(Definition|Result) (\d+)\.(\d+)\.(\d+)( \((G\d\d)\))?\.\*\*$')
fails = []
def fail(*a):
    fails.append(' '.join(str(x) for x in a))

# 1. classify every difference, word by word. The texts are compared as
# sequences of words, one per line, so that a paragraph split (which only adds
# line breaks) shows no difference; the label lines are taken out first.
import os, tempfile
renames = [(x['old'], x['new']) for x in R['renames']]
edits = [(e['old'], e['new']) for e in R['edits']]
links = R['register_links']
def norm(s):
    return ' '.join(s.split())
Bt = [l for l in B if not LAB.match(l)]
tmpd = tempfile.mkdtemp()
fa, fb = os.path.join(tmpd, 'a'), os.path.join(tmpd, 'b')
open(fa, 'w', encoding='utf-8').write('\n'.join('\n'.join(A).split()) + '\n')
open(fb, 'w', encoding='utf-8').write('\n'.join('\n'.join(Bt).split()) + '\n')
out = subprocess.run(['diff', fa, fb], capture_output=True, text=True).stdout
hunks = re.split(r'(?m)^(?=\d+(?:,\d+)?[acd]\d+(?:,\d+)?$)', out)
kinds = {}
def ok_kind(o, n):
    for r in R['repairs']:
        ro, rn = norm(r['old']), norm(r['new'])
        if o and o in ro and ro.replace(o, n, 1) == rn:
            return 'repair'
    oo = o
    for old, new in renames:
        oo = oo.replace(old + '. ', '').replace(old, new) if oo.startswith(old + '.') else oo.replace(old, new)
    if oo == n and o != n:
        return 'rename'
    for old, new in renames:      # the old label taken out at its anchor
        if o == norm(old) + '.' and n == '':
            return 'old label removed at its anchor'
    for eo, en in edits:
        if (o == '' and n and n in norm(en) and norm(eo) == '') or (o in norm(eo) and n in norm(en) and (o or n)):
            return 'edit'
    if re.fullmatch(r'(.*?)(; Results? [0-9.]+(?:(?:, | and )[0-9.]+)*\.)', n):
        mm = re.fullmatch(r'(.*?)(; Results? [0-9.]+(?:(?:, | and )[0-9.]+)*\.)', n)
        if (mm.group(1) + '.' == o) and mm.group(2)[2:-1] in links.values():
            return 'register link'
    return None
for h in hunks:
    if not h.strip():
        continue
    head, *body = h.rstrip('\n').split('\n')
    o = ' '.join(l[2:] for l in body if l.startswith('< '))
    n = ' '.join(l[2:] for l in body if l.startswith('> '))
    k = ok_kind(o, n)
    if k:
        kinds[k] = kinds.get(k, 0) + 1
    else:
        fail('unexplained difference (word', head + ')', '|', o[:200], '|', n[:200])
print('word differences explained:', kinds)
# paragraph breaks: Master 16 (labels out) has those of Master 15, plus one per split, plus the key paragraph
def breaks(L):
    return sum(1 for i in range(1, len(L)) if not L[i].strip() and L[i - 1].strip())
nsplit = R['counts']['splits']
print('paragraph breaks: Master 15', breaks(A), '| Master 16 without labels', breaks(Bt), '| splits', nsplit)
if breaks(Bt) != breaks(A) + nsplit + 1:
    fail('paragraph breaks do not add up')

# 2. labels: form, place, numbering
sec = None; seen = {}; labels = []
in_chapters = False
for i, l in enumerate(B):
    if l == 'CHAPTER 1':
        in_chapters = True
    if l == 'APPENDIX A':
        in_chapters = False
    m = re.match(r'^(\d+)\.(\d+) \S', l)
    if in_chapters and m and (i == 0 or not B[i - 1].strip()):
        sec = f'{m.group(1)}.{m.group(2)}'
    if l.startswith('**Definition') or l.startswith('**Result'):
        mm = LAB.match(l)
        if not mm:
            fail('malformed label', i + 1, l); continue
        if not in_chapters:
            fail('label outside the chapters', i + 1, l)
        s = f'{mm.group(2)}.{mm.group(3)}'
        if s != sec:
            fail('label number does not match its section', i + 1, l, sec)
        n = int(mm.group(4)); seen[s] = seen.get(s, 0) + 1
        if n != seen[s]:
            fail('numbering out of order', i + 1, l)
        if B[i - 1].strip():
            fail('no blank line before label', i + 1)
        nxt = B[i + 1]
        if not nxt.strip() or nxt.startswith(('|', '\\[', '```', '#', '- ')):
            fail('label not followed by a prose line', i + 1, nxt[:40])
        labels.append((mm.group(1), s, n, mm.group(6), i + 1))
names = {f'{k} {s}.{n}' for k, s, n, g, _ in labels}
print('labels:', len(labels), {k: sum(1 for x in labels if x[0] == k) for k in ('Definition', 'Result')})

# 3. register
byg = {}
for k, s, n, g, _ in labels:
    if g:
        byg.setdefault(g, []).append(f'{s}.{n}')
for gi in range(1, 23):
    g = f'G{gi:02d}'
    if g not in byg:
        fail('register entry without a label', g); continue
    txt = '\n'.join(B)
    m = re.search(rf'^{g} — .*?^Location: (.*)$', txt, re.M | re.S)
    loc = m.group(1)
    for x in byg[g]:
        if x not in loc:
            fail('Location line does not name', g, x)
print('register entries labelled:', len(byg))

# 4. references to labels in the text
body = '\n'.join(l for l in B if not LAB.match(l))
for m in re.finditer(r'\b(Definition|Result)s? (\d+\.\d+\.\d+)', body):
    if f'{m.group(1)} {m.group(2)}' not in names:
        fail('reference to a missing label', m.group(0))
for m in re.finditer(r'\bResults (\d+\.\d+\.\d+) and (\d+\.\d+\.\d+)', body):
    for x in m.groups():
        if f'Result {x}' not in names:
            fail('reference to a missing label', x)
for old in ('Proposition 20.A', 'Proposition 20.B', 'Proposition 21.A'):
    if old in body:
        fail('old label left', old)
print('FAILURES:', len(fails))
for f in fails[:40]:
    print('  ', f)
sys.exit(1 if fails else 0)
