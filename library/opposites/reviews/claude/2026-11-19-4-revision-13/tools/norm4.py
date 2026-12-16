import sys,difflib,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from normlib import norm
a=open(sys.argv[1],encoding='utf8').read().splitlines(); b=open(sys.argv[2],encoding='utf8').read().splitlines()
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
ins=[];dele=[];rep_ok=0;rep_bad=[]
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op=='equal': continue
    if op=='insert': ins.append((j1+1,j2)); continue
    if op=='delete': dele.append((i1+1,i2)); continue
    if norm(' '.join(a[i1:i2]))==norm(' '.join(b[j1:j2])): rep_ok+=(i2-i1)
    else: rep_bad.append((i1+1,i2,j1+1,j2))
print('inserted blocks',len(ins),'lines',sum(e-s+1 for s,e in ins))
for s,e in ins: print('  insert new lines',s,'-',e,'|',b[s-1][:90])
print('deleted blocks',len(dele),'lines',sum(e-s+1 for s,e in dele))
for s,e in dele: print('  delete old lines',s,'-',e,'|',a[s-1][:90])
print('replaced old lines equal after normalising',rep_ok,'| blocks not equal',len(rep_bad))
for i1,i2,j1,j2 in rep_bad[:int(sys.argv[3]) if len(sys.argv)>3 else 30]:
    x=norm(' '.join(a[i1-1:i2])); y=norm(' '.join(b[j1-1:j2]))
    d=[(t,x[p:q],y[r:s]) for t,p,q,r,s in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes() if t!='equal']
    print(' ',i1,'-',i2,'->',j1,'-',j2,d[:6])
