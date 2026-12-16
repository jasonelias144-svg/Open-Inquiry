"""Claude, Revision 16: apply claim labels to Master 15.

Usage: python3 -I apply16.py MASTER15 decisions16.tsv repairs16.tsv edits16.tsv OUT REPORT.json

Steps, in order:
1. Repairs: exact one-for-one text replacements on named lines (REPAIRS).
2. Anchors: each decision names a paragraph start (@line) or an exact text
   that must occur once between CHAPTER 1 and APPENDIX A, inside prose.
3. Numbering: one counter per section, both kinds, in reading order.
4. Insertion: the label goes on its own line directly before the anchor.
   At a paragraph start it joins that paragraph; mid-paragraph the
   paragraph is split before the anchor sentence.
5. Renames: a decision note "replaces:<old label>" removes "<old label>. "
   at its anchor and changes every other "<old label>" to the new label.
6. Edits: further exact replacements (key, Appendix G locations), applied
   last, each required to match exactly once. "{L:<note>}" in an edit's
   new text is filled with the label numbered for the decision whose note
   is <note>.
"""
import sys, re, json
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from paras import index

master, dec_p, rep_p, edit_p, out_p, rep_out = sys.argv[1:7]
L = open(master, encoding='utf-8').read().split('\n')
report = {'repairs': [], 'labels': [], 'renames': [], 'edits': []}

# 1. repairs
for row in open(rep_p, encoding='utf-8'):
    if row.startswith('#') or not row.strip():
        continue
    ln, old, new, why = row.rstrip('\n').split('\t')
    i = int(ln) - 1
    assert L[i].count(old) == 1, ('repair', ln, old)
    L[i] = L[i].replace(old, new)
    report['repairs'].append({'line': int(ln), 'old': old, 'new': new, 'why': why})
tmp = out_p + '.repaired'
open(tmp, 'w', encoding='utf-8').write('\n'.join(L))
P = index(tmp)
start = {p['a']: p for p in P}
s0 = L.index('CHAPTER 1'); e0 = L.index('APPENDIX A')

def para_at(line1):
    for p in P:
        if p['a'] <= line1 <= p['b']:
            return p
    return None

# 2. anchors
decs = []
for row in open(dec_p, encoding='utf-8'):
    if row.startswith('#') or not row.strip():
        continue
    kind, g, anchor, note = row.rstrip('\n').split('\t')
    assert kind in ('D', 'R'), row
    if anchor.startswith('@'):
        ln = int(anchor[1:])
        p = start.get(ln)
        assert p and p['kind'] == 'prose', ('anchor is not a prose paragraph start', anchor, note)
        assert not re.match(r'^\s*([-*+]|\d+\.)\s', L[ln - 1]), ('list item', anchor)
        pos = (ln - 1, 0)
    else:
        # the anchor may run across a line break; spaces in it match any whitespace
        pat = re.compile(r'\s+'.join(re.escape(w) for w in anchor.split()))
        hits = []
        for p in P:
            if p['kind'] != 'prose' or not (s0 < p['a'] <= e0):
                continue
            body = '\n'.join(L[p['a'] - 1:p['b']])
            for m in pat.finditer(body):
                k = m.start(); ln = p['a'] - 1
                while k > len(L[ln]):
                    k -= len(L[ln]) + 1; ln += 1
                hits.append((ln, k, p))
        assert len(hits) == 1, ('text anchor must occur once in the chapters', anchor, len(hits))
        i, off, p = hits[0]
        if off == len(L[i]):
            i, off = i + 1, 0
        pos = (i, off)
    decs.append({'kind': kind, 'g': g, 'pos': pos, 'sec': p['sec'], 'pstart': p['a'] - 1, 'note': note})
positions = [d['pos'] for d in decs]
assert len(set(positions)) == len(positions), 'two labels at one place'

# 3. numbering
decs.sort(key=lambda d: d['pos'])
count = {}
for d in decs:
    assert d['sec'] and not d['sec'].endswith('.0'), ('label outside a numbered section', d)
    count[d['sec']] = count.get(d['sec'], 0) + 1
    num = f"{d['sec']}.{count[d['sec']]}"
    word = 'Definition' if d['kind'] == 'D' else 'Result'
    d['name'] = f"{word} {num}"
    d['label'] = f"**{word} {num}" + (f" ({d['g']})" if d['g'] else '') + '.**'

# 5 (prepare). renames: strip the old label at the anchor before inserting
renames = []
for d in decs:
    m = re.search(r'replaces:(.+)$', d['note'])
    if m:
        old = m.group(1).strip()
        i, off = d['pos']
        assert off == 0 and L[i].startswith(old + '. '), ('rename anchor', old)
        L[i] = L[i][len(old) + 2:]
        renames.append((old, d['name']))

# 4. insertion, from the end so positions stay valid
for d in sorted(decs, key=lambda d: d['pos'], reverse=True):
    i, off = d['pos']
    if off == 0 and i == d['pstart']:
        L[i:i] = [d['label']]
    elif off == 0:
        L[i:i] = ['', d['label']]
    else:
        left, right = L[i][:off].rstrip(), L[i][off:]
        assert left, d
        L[i:i + 1] = [left, '', d['label'], right]
    report['labels'].append({'label': d['label'], 'kind': d['kind'], 'g': d['g'], 'line15': i + 1,
                             'split': not (off == 0 and i == d['pstart']), 'note': d['note']})
report['labels'].reverse()

# 5. renames elsewhere
text = '\n'.join(L)
for old, new in renames:
    n = text.count(old)
    text = text.replace(old, new)
    report['renames'].append({'old': old, 'new': new, 'other_occurrences': n})

# 6. edits
names = {d['note']: d['name'] for d in decs}
for row in open(edit_p, encoding='utf-8'):
    if row.startswith('#') or not row.strip():
        continue
    old, new, why = row.rstrip('\n').split('\t')
    old = old.replace('\\n', '\n'); new = new.replace('\\n', '\n')
    new = re.sub(r'\{L:([^}]+)\}', lambda m: names[m.group(1)], new)
    assert text.count(old) == 1, ('edit must match once', old[:80])
    text = text.replace(old, new)
    report['edits'].append({'old': old, 'new': new, 'why': why})

# 7. Appendix G: each register entry's Location line names its labelled results
byg = {}
for d in decs:
    if d['g']:
        byg.setdefault(d['g'], []).append(d['name'])
lines = text.split('\n')
gstart = lines.index('APPENDIX G'); gend = lines.index('APPENDIX H')
report['register_links'] = {}
cur = None
for k in range(gstart, gend):
    m = re.match(r'^(G\d\d) — ', lines[k])
    if m:
        cur = m.group(1)
    elif lines[k].startswith('Location: ') and cur:
        if cur in byg:
            names = byg[cur]
            res = [n.split(' ', 1)[1] for n in names]
            add = ('Result ' + res[0]) if len(res) == 1 else ('Results ' + ', '.join(res[:-1]) + ' and ' + res[-1])
            assert lines[k].endswith('.'), lines[k]
            lines[k] = lines[k][:-1] + '; ' + add + '.'
            report['register_links'][cur] = add
        cur = None
text = '\n'.join(lines)
missing = sorted(set(f'G{i:02d}' for i in range(1, 23)) - set(byg))
report['register_without_label'] = missing

open(out_p, 'w', encoding='utf-8').write(text)
report['counts'] = {'Definition': sum(d['kind'] == 'D' for d in decs),
                    'Result': sum(d['kind'] == 'R' for d in decs),
                    'register': sorted({d['g'] for d in decs if d['g']}),
                    'splits': sum(x['split'] for x in report['labels'])}
json.dump(report, open(rep_out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(report['counts']))
