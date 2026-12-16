"""Lists of numbers written in prose (outside formulas) with no space after the commas.
Usage: python3 -I numlists.py master.txt
Skips reference lines, table rows, URLs, formulas and thousands separators
(1,000). Prints line and list; the last line gives the count, and the count
of lists written with a space after each comma."""
import sys, re
L = open(sys.argv[1], encoding='utf-8').read().split('\n')
tight, spaced = [], 0
for i, l in enumerate(L, 1):
    if l.startswith(('[', '|')):
        continue
    s = re.sub(r'https?://\S+', '', l)
    s = re.sub(r'\\\((.*?)\\\)', ' M ', s)
    s = re.sub(r'\\\[.*?\\\]', ' ', s)
    for m in re.finditer(r'(?<![\w.,/])(\d+(?:/\d+)?(?:,\d+(?:/\d+)?){2,})(?![\w/])', s):
        if re.fullmatch(r'\d{1,3}(,\d{3})+', m.group(1)):
            continue
        tight.append((i, m.group(1)))
    spaced += len(re.findall(r'(?<![\w.,/])\d+(?:/\d+)?(?:, \d+(?:/\d+)?){2,}', s))
for t in tight:
    print(*t, sep='\t')
print(f'{len(tight)} tight lists; {spaced} spaced lists', file=sys.stderr)
