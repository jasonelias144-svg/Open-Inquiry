"""Number tuples and number lists written in prose (outside inline formulas and display
blocks), with the proposed Master 19 form. Usage: python3 -I numtuples.py master.txt > out.tsv
Columns: line, kind, old, new.
kinds: tuple  "(1,0,1)" or "(4,(3,1))" or "(1,1,?,0)"  -> "\((1,0,1)\)"
       list   "0,4,8,12" (three or more numbers, may be fractions) -> "\(0,4,8,12\)"
       words  bit strings "00,01,10,11" -> "00, 01, 10, 11" (words stay text, as elsewhere)
Skips reference lines, table rows, URLs, thousands separators (1,000)."""
import sys, re
L = open(sys.argv[1], encoding='utf-8').read().split('\n')
disp = set(); d = False
for i, l in enumerate(L, 1):
    s = l.strip()
    if s.startswith('\\['): d = True
    if d: disp.add(i)
    if d and s.endswith('\\]'): d = False
MATH = re.compile(r'\\\(.*?\\\)|https?://\S+')
NUM = r'-?\d+(?:/\d+)?'
TUP = re.compile(r'\((?:' + NUM + r'|\?|\((?:' + NUM + r')(?:,' + NUM + r')+\))(?:,(?:' + NUM + r'|\?|\((?:' + NUM + r')(?:,' + NUM + r')+\)))+\)')
LST = re.compile(r'(?<![\w.,/(\\-])(' + NUM + r'(?:,' + NUM + r'){2,})(?![\w/)])')
for n, l in enumerate(L, 1):
    if n in disp or re.match(r'^(\[\d+\]|\[[A-M]\d\]|\|)', l): continue
    pos = 0
    for seg_start, seg_end in [(m.start(), m.end()) for m in MATH.finditer(l)] + [(len(l), len(l))]:
        seg = l[pos:seg_start]
        for m in TUP.finditer(seg):
            pre = seg[max(0, m.start() - 1):m.start()]
            print(n, 'tuple', m.group(0), '\\(' + m.group(0) + '\\)', sep='\t')
        seg2 = TUP.sub(' ', seg)
        for m in LST.finditer(seg2):
            t = m.group(1)
            if re.fullmatch(r'\d{1,3}(,\d{3})+', t): continue
            items = t.split(',')
            if all(re.fullmatch(r'[01]{2,}', x) for x in items):
                print(n, 'words', t, ', '.join(items), sep='\t')
            else:
                print(n, 'list', t, '\\(' + t + '\\)', sep='\t')
        pos = seg_end
