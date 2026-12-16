#!/usr/bin/env python3
"""noteindent2.py PDF_A PDF_B: per source note "[N]", is its first line indented (> 6pt from
the leftmost text line of its column on that page)? Compare the two PDFs note by note."""
import re, sys
import fitz
def status(path):
    out = {}
    for p in fitz.open(path):
        lines = [l for b in p.get_text('dict')['blocks'] if b.get('type') == 0 for l in b['lines']]
        if not lines:
            continue
        left = min(l['bbox'][0] for l in lines)
        for l in lines:
            t = ''.join(s['text'] for s in l['spans']).lstrip()
            m = re.match(r'\[(\d+)\] ', t)
            if m and len(t) > 30 and int(m.group(1)) not in out:
                out[int(m.group(1))] = l['bbox'][0] - left > 6
    return out
a, b = status(sys.argv[1]), status(sys.argv[2])
common = sorted(set(a) & set(b))
changed = [n for n in common if a[n] != b[n]]
print(f'notes compared {len(common)}; indented A {sum(a[n] for n in common)}, B {sum(b[n] for n in common)}; changed {len(changed)}: {changed[:20]}')
