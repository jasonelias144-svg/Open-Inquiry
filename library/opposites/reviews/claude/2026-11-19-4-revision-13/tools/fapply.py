import json,sys,os,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from overrides import O
master,prop,out_master,out_report=sys.argv[1:5]
L=open(master,encoding='utf8').read().split('\n')
P={o['line']:o for o in json.load(open(prop,encoding='utf8'))}
rep=[]
for n,o in P.items():
    new=o['new']
    for a,b,kind in O.get(n,[]):
        assert a in new, (n,a)
        new=new.replace(a,b); rep.append((n,kind,a,b))
    assert L[n-1]==o['old']
    L[n-1]=new
open(out_master,'w',encoding='utf8').write('\n'.join(L))
json.dump(rep,open(out_report,'w'),ensure_ascii=False,indent=0)
print('applied',len(P),'lines;',len(rep),'hand corrections;',sum(1 for r in rep if r[1].startswith('repair')),'repairs')
