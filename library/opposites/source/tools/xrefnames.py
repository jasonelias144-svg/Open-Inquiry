"""Compare the figure names in the plates' cross-reference lines with the figure titles.
Usage: python3 -I xrefnames.py figures/groups_print
Prints how many entries there are, how many figures are named in more than one
way, and how many entries equal the figure's title in capitals."""
import sys, re, glob, os
from collections import defaultdict
titles, refs = {}, []
for f in sorted(glob.glob(os.path.join(sys.argv[1], '*.tex'))):
    s = open(f, encoding='utf-8').read()
    for m in re.finditer(r'\\figurehead\{(\d+)\}\{[^}]*\}\{([^}]*)\}', s):
        titles[int(m.group(1))] = m.group(2)
    for m in re.finditer(r'\\xref\{([^}]*)\}', s):
        for part in re.split(r'\\quad\s*/\s*\\quad', m.group(1)):
            mm = re.match(r'\s*FIGURE (\d+): (.*?)\s*$', part)
            if mm:
                refs.append((os.path.basename(f), int(mm.group(1)), mm.group(2)))
names = defaultdict(set)
for f, n, nm in refs:
    names[n].add(nm)
print('entries', len(refs), '| figures referred to', len(names),
      '| named more than one way', sum(1 for n in names if len(names[n]) > 1),
      '| entries equal to the title in capitals', sum(1 for f, n, nm in refs if titles.get(n, '').upper() == nm))
for n in sorted(names):
    if len(names[n]) > 1:
        print(f'FIGURE {n} ({titles.get(n, "?")}): ' + ' | '.join(sorted(names[n])))
