import sys, fitz, json, re, os
R=sys.argv[1]; pdf=sys.argv[2]; md=open(R+'/build/Complete_Master_math.md').read()
pairs=re.findall(r'\\label\{fig:source-(\d+)\}\s*\n\\TOOqueueplate\{(\d+)\}\{([^}]*)\}',md)
def norm(t): return re.sub(r'\s+',' ',t).strip()
d=fitz.open(pdf); texts=[norm(p.get_text()) for p in d]
cache={}
found={}
for n,pg,path in pairs:
    p=os.path.join(R,'build',path) if not os.path.isabs(path) else path
    if not os.path.exists(p): p=os.path.join(R,path.replace('../',''))
    if p not in cache: cache[p]=fitz.open(p)
    s=norm(cache[p][int(pg)-1].get_text())[:100]
    found[int(n)]=[i+1 for i,t in enumerate(texts) if s and s in t]
atlas={int(f['number']):int(f['page']) for f in json.load(open(R+'/atlas/Atlas_of_Figures_17.json'))['figures']}
bad=[(n,found[n],atlas.get(n)) for n in sorted(found) if found[n]!=[atlas.get(n)]]
print('plates',len(pairs),'figures matched to exactly the atlas page:',len(found)-len(bad))
print('mismatches',bad[:10])
order=[found[n][0] for n in sorted(found) if found[n]]
print('in reading order:',order==sorted(order),'distinct pages',len(set(order)))
fp=sorted(p for v in found.values() for p in v); ap=sorted(atlas.values())
print('set of plate pages equals set of atlas pages:',fp==ap)
# plates in the order they occur in the md, against atlas in figure-number order
seq=[found[int(n)][0] for n,_,_ in pairs]
print('md order gives increasing pages:',seq==sorted(seq))
print('atlas pages by figure number, increasing:',[atlas[k] for k in sorted(atlas)]==ap)
# printed folio on each plate page
