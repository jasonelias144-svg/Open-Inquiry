"""Word diff of two PDFs in reading order, ignoring page breaks, page numbers and running heads
(the book title, and "Chapter N. Title" / "Appendix X. Title" lines in a page's first or last three lines).
Usage: textdiff2.py A.pdf B.pdf [MAXBLOCKS]"""
import sys, fitz, re, difflib
HEAD=re.compile(r'^(A MATHEMATICAL THEORY OF OPPOSITES|(Chapter \d+|Appendix [A-M])\.\s.+|[0-9ivxlcdm]+)$')
def words(p):
    out=[]
    for pg in fitz.open(p):
        lines=[l.strip() for l in pg.get_text().split('\n') if l.strip()]
        n=len(lines)
        out+=' '.join(l for i,l in enumerate(lines) if not ((i<3 or i>=n-3) and HEAD.match(l))).split()
    return out
a,b=words(sys.argv[1]),words(sys.argv[2])
ops=[o for o in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if o[0]!='equal']
print('words',len(a),len(b),'diff blocks',len(ops))
for t,i1,i2,j1,j2 in ops[:int(sys.argv[3]) if len(sys.argv)>3 else 40]:
    print(t,'|',' '.join(a[max(0,i1-5):i2+3])[:220],'||',' '.join(b[max(0,j1-5):j2+3])[:220])
