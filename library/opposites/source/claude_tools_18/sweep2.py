"""Revision 18, second sweep: inline formulas introduced by a vector noun ("velocity u", "unit vector e") whose
letters are plain, anywhere in Chapters 1-132 and the appendices, excluding formulas already decided."""
import re,sys,csv
L=open(sys.argv[1],encoding='utf-8').read().split('\n')
done=set()
for r in csv.DictReader(open(sys.argv[2]),delimiter='\t'): done.add((int(r['line']),r['old']))
for r in csv.DictReader(open(sys.argv[3]),delimiter='\t'): done.add((int(r['line']),'X'))
nouns=r'(?:velocity|velocities|position|positions|force|forces|field|fields|normal|unit vector|unit vectors|vector|vectors|displacement|momentum|acceleration|translation|tangent|torque|angular velocity|vorticity|current|gradient|direction|axis|origin|separation vector|stress|traction|impulse|polarization|spin|dipole moment)'
rx=re.compile(r'\b'+nouns+r'\s+(?:of\s+\w+\s+)?\\\((.+?)\\\)')
chap=None; out=[]
for i,l in enumerate(L,1):
    m=re.match(r'^CHAPTER (\d+)$',l)
    if m: chap=int(m.group(1))
    if re.match(r'^APPENDIX [A-Z]$',l): chap='App'+l.split()[1]
    for m in rx.finditer(l):
        f=m.group(1)
        if re.search(r'\\mathbf|\\boldsymbol|\\mathsf',f): continue
        if not re.search(r'(?<![\\A-Za-z])[A-Za-z]',re.sub(r'\\[A-Za-z]+','',f)): continue
        if (i,f) in done: continue
        out.append((i,chap,m.group(0)[:120],l[max(0,m.start()-60):m.end()+40]))
for o in out: print(o[0],o[1],'|',o[3])
print(len(out),'candidates',file=sys.stderr)
