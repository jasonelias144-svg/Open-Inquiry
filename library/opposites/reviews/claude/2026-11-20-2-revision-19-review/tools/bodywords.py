"""Compare the words of two PDFs in reading order, ignoring running heads, folios and bare numbers.

python3 -I bodywords.py A.pdf B.pdf
Text in the top 50 pt and bottom 40 pt of each page is dropped (running head, folio);
words broken across lines with a hyphen are rejoined; tokens that are only digits are
dropped (page numbers in the contents and in Appendix L). Prints both word counts and
every place the two word sequences differ.
"""
import sys, re, difflib, fitz

def words(path):
    out = []
    for p in fitz.open(path):
        h = p.rect.height
        out.append('\n'.join(bl[4] for bl in p.get_text('blocks') if bl[1] > 50 and bl[3] < h - 40))
    t = re.sub(r'-\n(?=[a-z])', '', '\n'.join(out))
    return [w for w in t.split() if not w.isdigit()]

wa, wb = words(sys.argv[1]), words(sys.argv[2])
print('words', len(wa), len(wb))
n = 0
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, wa, wb, autojunk=False).get_opcodes():
    if op != 'equal':
        n += 1
        print(op, '|', ' '.join(wa[max(0, i1 - 4):i2 + 4])[:200], '||', ' '.join(wb[max(0, j1 - 4):j2 + 4])[:200])
print('differences', n)
