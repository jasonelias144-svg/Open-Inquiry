"""Single-letter variables written as plain text in prose (outside \\( \\), \\[ \\] and code).
Usage: python3 -I strayletters.py master.txt out.tsv"""
import sys, re
M = open(sys.argv[1], encoding='utf-8').read().split('\n')
out = []
disp = False; code = False
for i, l in enumerate(M, 1):
    s = l.strip()
    if s.startswith('```'): code = not code; continue
    if code: continue
    if s.startswith('\\['): disp = True
    if disp:
        if s.endswith('\\]'): disp = False
        continue
    t = re.sub(r'\\\(.*?\\\)', ' MATH ', l)
    t = re.sub(r'https?://\S+', ' ', t)
    if re.match(r'^(CHAPTER|APPENDIX|PART)\b', t): continue
    for m in re.finditer(r"(?<![\w'’\-/\\.&])([b-hj-zA-HJ-Z])(?![\w'’\-(&])", t):
        c = m.group(1)
        ctx = t[max(0, m.start()-30):m.end()+25]
        if re.search(r'\(\s*' + c + r'\s*\)', ctx): continue          # list markers (b)
        if c in 'AI' : continue
        out.append((i, c, ' '.join(ctx.split())))
    for m in re.finditer(r"(?<![\w'’\-])a(?=\s*(\||[.,;:)]\s|$))", t):
        ctx = t[max(0, m.start()-30):m.end()+10]
        out.append((i, 'a', ' '.join(ctx.split())))
with open(sys.argv[2], 'w', encoding='utf-8') as f:
    f.write('line\tletter\tcontext\n')
    for r in out: f.write('%d\t%s\t%s\n' % r)
print(len(out), 'stray letters')
