"""Revision 18: turn Claude's decisions into edit lists for apply18.py (line, old, new, why)."""
import csv,re,collections
L=open('m17.txt',encoding='utf-8').read().split('\n')
P={r['id']:r for r in csv.DictReader(open('proposals_frozen.tsv'),delimiter='\t')}
def write(name,rows):
    with open(name,'w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n',quoting=csv.QUOTE_NONE,escapechar=None)
        f.write('line\told\tnew\twhy\n')
        for r in rows: f.write('\t'.join(map(str,r))+'\n')
# V: decisions
rows=[]; byline=collections.defaultdict(list)
for d in csv.DictReader(open('decisions18_V.tsv'),delimiter='\t'):
    if d['action']=='R': continue
    p=P[d['id']]; n=int(p['line']); new=p['proposed'] if d['action']=='A' else d['new']
    why=d['reason'] or 'V: vector or tensor set as in the chapter\'s displays'
    if not why.startswith('V'): why='V: '+why
    if p['kind']=='display':
        old,newf=p['old'],new
    else:
        old,newf='\\('+p['old']+'\\)','\\('+new+'\\)'
    byline[n].append([n,old,newf,why])
for d in csv.DictReader(open('extras18_V.tsv'),delimiter='\t'):
    byline[int(d['line'])].append([int(d['line']),d['old'],d['new'],'V: '+d['reason']])
# make each old unique on its line: widen to the right (then left) until unique; merge identical duplicates
for n,eds in byline.items():
    line=L[n-1]; out=[]
    # group by old text
    seen=collections.defaultdict(list)
    for e in eds: seen[e[1]].append(e)
    for old,group in seen.items():
        cnt=line.count(old)
        if cnt==0: raise SystemExit(f'line {n}: not found: {old}')
        if cnt==1:
            if len(group)>1 and len({g[2] for g in group})>1: raise SystemExit(f'line {n}: conflicting edits for {old}')
            out.append(group[0]); continue
        # several occurrences: the decisions must cover each occurrence in order
        if len(group)!=cnt: raise SystemExit(f'line {n}: {cnt} occurrences of {old} but {len(group)} decisions')
        starts=[m.start() for m in re.finditer(re.escape(old),line)]
        for k,(s,g) in enumerate(zip(starts,group)):
            # widen with following text until unique
            for extra in range(1,400):
                cand=line[s:s+len(old)+extra]
                if line.count(cand)==1: break
            out.append([n,cand,g[2]+cand[len(old):],g[3]])
    rows+=out
rows.sort(key=lambda r:(r[0],L[r[0]-1].index(r[1])))
write('edits18_V.tsv',rows)
print('V edits',len(rows),'on',len({r[0] for r in rows}),'lines')
# N: reciprocal map
N=[(8676,r'define \(R(x)=1/x\). Then \(R(R(x))=x\), so \(R^{-1}=R\).',r'define \(R_{1}(x)=1/x\). Then \(R_{1}(R_{1}(x))=x\), so \(R_{1}^{-1}=R_{1}\).','N: the reciprocal map of Definition 18.5.1 with K=1; R names relations in this chapter'),
(8678,r'More generally, for positive dimensionless \(a\) and \(b\),',r'More generally, for positive dimensionless \(a\) and \(b\), with \(K=ab\) as in Definition 18.5.1,','N: one notation for the reciprocal map (R_K)'),
(8681,r'R_{ab}(x)=\frac{ab}{x},',r'R_K(x)=\frac{K}{x},','N: one notation for the reciprocal map (R_K)'),
(8683,r'R_{ab}(R_{ab}(x))=x',r'R_K(R_K(x))=x','N: one notation for the reciprocal map (R_K)'),
(8692,r'\log(R_{ab}(x))',r'\log(R_K(x))','N: one notation for the reciprocal map (R_K)'),
(8703,r'\(R_{ab}\) also fixes',r'\(R_K\) also fixes','N: one notation for the reciprocal map (R_K)'),
(9200,r'For positive dimensionless \(a,b\) and \(x>0\),',r'For positive dimensionless \(a,b\), \(K=ab\) and \(x>0\),','N: one notation for the reciprocal map (R_K)'),
(9203,r'R_{ab}(x)=\frac{ab}{x},',r'R_K(x)=\frac{K}{x},','N: one notation for the reciprocal map (R_K)'),
(9205,r'R_{ab}^2=\operatorname{id}_{(0,\infty)}.',r'R_K^2=\operatorname{id}_{(0,\infty)}.','N: one notation for the reciprocal map (R_K)'),
(9382,r'the map \(R_{ab}(x)=ab/x\) fixes',r'the map \(R_K(x)=K/x\) with \(K=ab\) fixes','N: one notation for the reciprocal map (R_K)'),
(9385,r'\log R_{ab}(x)-c',r'\log R_K(x)-c','N: one notation for the reciprocal map (R_K)'),
(10128,r'Let \(R(x)=1/x\) on the positive domain.',r'Let \(R_{1}(x)=1/x\) on the positive domain.','N: the reciprocal map of Definition 18.5.1 with K=1, as recalled in 27.3'),
(10139,r'(L\circ R\circ L^{-1})(y)',r'(L\circ R_{1}\circ L^{-1})(y)','N: the reciprocal map with K=1')]
write('edits18_N.tsv',N); print('N edits',len(N))
# B: set braces that did not print
B=[(15338,r'\Gamma={z:|z|=r_{*}}',r'\Gamma=\{z:|z|=r_{*}\}'),(15507,r'\Gamma={z:|z|=r_{*}}',r'\Gamma=\{z:|z|=r_{*}\}'),
   (29716,r'\Gamma={z:|z|=r_{*}}',r'\Gamma=\{z:|z|=r_{*}\}'),(16514,r'C={|x+v/\omega_{0}|\leq b}',r'C=\{|x+v/\omega_{0}|\leq b\}'),
   (17923,r'\({g:\mu_{F}(g)>0}\)',r'\(\{g:\mu_{F}(g)>0\}\)'),(17923,r'\({g:\mu_{F}(g)=1}\)',r'\(\{g:\mu_{F}(g)=1\}\)'),
   (19081,r'B_{1}\in{\pm1}',r'B_{1}\in\{\pm1\}'),(20291,r'{e_{x}:x\in X}',r'\{e_{x}:x\in X\}'),
   (32441,r'\chi_{A}:X\to{0,1}',r'\chi_{A}:X\to\{0,1\}')]
B=[(n,o,nw,'B: set braces written { } did not print; now \\{ \\}') for n,o,nw in B]
write('edits18_B.tsv',B); print('B edits',len(B))
# S: scripts written ^( ) or _( ) raised or lowered only the parenthesis
S=[(14755,r'2^(-n)',r'2^{-n}'),(21647,r'e^(\alpha(t-t_{0}))',r'e^{\alpha(t-t_{0})}'),(21647,r'e^(-\alpha(t-t_{0}))',r'e^{-\alpha(t-t_{0})}'),
   (23000,r'\xi_-^(-2)',r'\xi_-^{-2}'),(23030,r"B'(\xi_{0}'^-)^(\beta/\nu)",r"B'(\xi_{0}'^-)^{\beta/\nu}"),(23030,r'=B(\xi_{0}^-)^(\beta/\nu)',r'=B(\xi_{0}^-)^{\beta/\nu}'),
   (23057,r'\xi_-^(\beta/\nu)',r'\xi_-^{\beta/\nu}'),(28610,r'3t^(-3)',r'3t^{-3}'),(28610,r'a(t)^(3/2)b(t)',r'a(t)^{3/2}b(t)'),
   (28610,r'3\cdot2^(3/2)',r'3\cdot2^{3/2}'),(28643,r'3t^(-1)(1-t)',r'3t^{-1}(1-t)'),(29791,r'(-1)^(n+1)',r'(-1)^{n+1}'),
   (17447,r'2c_(i+1)',r'2c_{i+1}')]
S=[(n,o,nw,'S: a script written with ( ) raised or lowered only the parenthesis') for n,o,nw in S]
write('edits18_S.tsv',S); print('S edits',len(S))
