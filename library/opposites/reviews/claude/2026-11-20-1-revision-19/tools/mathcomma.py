"""Inline formulas that hold two clauses joined by a prose comma: \\( A=..., B=... \\) or \\( \\mathbb R, M=... \\).
In math the source space after the comma is dropped, so the page reads 'A = {a,b,c},B = ...'.
Usage: python3 -I mathcomma.py master.txt out.tsv"""
import sys, re
M = open(sys.argv[1], encoding='utf-8').read().split('\n')
out = []
for i, l in enumerate(M, 1):
    for m in re.finditer(r'\\\((.*?)\\\)', l):
        s = m.group(1)
        # split at top-level commas (not inside braces/parentheses/brackets)
        depth = 0; parts = []; cur = ''
        for ch in s:
            if ch in '{([': depth += 1
            elif ch in '})]': depth -= 1
            if ch == ',' and depth == 0:
                parts.append(cur); cur = ''
            else:
                cur += ch
        parts.append(cur)
        if len(parts) < 2: continue
        # a clause: a part with a relation sign, or a lone set name before a relation part
        rel = [bool(re.search(r'=|\\in\b|\\le|\\ge|<|>|\\subseteq|\\ne', p)) for p in parts]
        if sum(rel) >= 2 and all(re.match(r'\s', p) for p in parts[1:]):
            out.append((i, s))
        elif re.match(r'^\s*\\mathbb\s*\{?[A-Z]\}?\s*$', parts[0]) and rel[1]:
            out.append((i, s))
with open(sys.argv[2], 'w', encoding='utf-8') as f:
    f.write('line\tformula\n')
    for r in out: f.write('%d\t%s\n' % r)
print(len(out), 'formulas with clause commas')
