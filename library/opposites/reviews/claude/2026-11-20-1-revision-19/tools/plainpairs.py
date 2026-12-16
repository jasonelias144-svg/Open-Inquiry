"""Two-letter tokens in prose (outside formulas and displays) that mix a capital and a
lower-case letter, such as "Bu" or "nT": likely products of variables set as plain text.
Usage: python3 -I plainpairs.py master.txt"""
import sys, re
L = open(sys.argv[1], encoding='utf-8').read().split('\n')
disp = [False] * len(L); i = 0
while i < len(L):
    if L[i].strip().startswith('\\['):
        j = i
        while j < len(L) and not L[j].strip().endswith('\\]'):
            j += 1
        for k in range(i, min(j + 1, len(L))):
            disp[k] = True
        i = j + 1
    else:
        i += 1
SKIP = {'Ok','Mr','Dr','St','Jr','Mo','No','So','Do','Go','On','In','Of','Or','At','As','An','Is','It','If','Be','By','To','Up','Us','We','He','Me','My','Oh','Am','Hz','Pa','Ph','eV','Re','Im','Te','De','Ax','Ma','Li','Wu','Yi','Qi','Ji','Ch','Ah','Lu'}
for i, l in enumerate(L, 1):
    if disp[i - 1] or l.startswith(('[', '|')):
        continue
    s = re.sub(r'https?://\S+', '', l)
    s = re.sub(r'\\\((.*?)\\\)', ' M ', s)
    for m in re.finditer(r'(?<![\w\-’\'])([A-Z][a-z]|[a-z][A-Z])(?![\w\-’\'])', s):
        if m.group(1) in SKIP:
            continue
        print(i, m.group(1), s[max(0, m.start() - 30):m.end() + 20], sep='\t')
