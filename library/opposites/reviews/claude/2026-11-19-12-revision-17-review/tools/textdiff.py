"""Compare two PDFs' words in reading order, ignoring page breaks, running heads and page numbers."""
import sys, fitz, re, difflib
def words(p):
    d=fitz.open(p); out=[]
    for pg in d:
        lines=[l for l in pg.get_text().split('\n') if l.strip()]
        # drop bare page numbers and running heads (short all-caps or title lines at top/bottom)
        keep=[]
        for i,l in enumerate(lines):
            s=l.strip()
            if re.fullmatch(r'[0-9ivxlcdm]+',s): continue
            if (i<2 or i>=len(lines)-2) and (s.isupper() or s in ('A Mathematical Theory of Opposites',)): continue
            keep.append(s)
        out+=' '.join(keep).split()
    return out
a,b=words(sys.argv[1]),words(sys.argv[2])
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
ops=[o for o in sm.get_opcodes() if o[0]!='equal']
print('words',len(a),len(b),'diff blocks',len(ops))
for t,i1,i2,j1,j2 in ops[:int(sys.argv[3]) if len(sys.argv)>3 else 40]:
    print(t, '|', ' '.join(a[max(0,i1-4):i2+2])[:200], '||', ' '.join(b[max(0,j1-4):j2+2])[:200])
