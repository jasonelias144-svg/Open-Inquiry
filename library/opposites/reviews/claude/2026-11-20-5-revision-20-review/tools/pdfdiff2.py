#!/usr/bin/env python3
"""pdfdiff2.py OLD.pdf NEW.pdf OUT.json: as pdfdiff.py, and for each difference also the new page,
the word indices on it, and up to 6 words of context before and after in the new text."""
import sys, json, difflib, fitz
def words(path):
    W = []; P = []
    for p in fitz.open(path):
        h = p.rect.height
        for b in p.get_text('blocks', sort=False):
            if b[6] != 0 or b[1] <= 50 or b[3] >= h - 40: continue
            for w in b[4].split(): W.append(w); P.append(p.number + 1)
    return W, P
A, PA = words(sys.argv[1]); B, PB = words(sys.argv[2])
sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
out = []
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal': continue
    jj = min(j1, len(B) - 1)
    out.append(dict(old_page=PA[min(i1, len(PA) - 1)], new_page=PB[jj], old=' '.join(A[i1:i2]), new=' '.join(B[j1:j2]),
                    before=' '.join(B[max(0, j1 - 6):j1]), after=' '.join(B[j2:j2 + 6])))
json.dump(out, open(sys.argv[3], 'w'), ensure_ascii=False)
print(len(out))
