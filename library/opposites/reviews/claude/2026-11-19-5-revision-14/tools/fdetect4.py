# Digit subscripts lost inside existing markup (Claude, Revision 14): a letter or a
# Greek control word directly followed by a digit inside \( \) or \[ \], e.g. x1, \pi0.
import re,sys,json,collections
T=open(sys.argv[1],encoding='utf8').read()
L=T.split('\n')
start=next(i for i,l in enumerate(L) if l.strip()=='CHAPTER 1'); stop=next(i for i,l in enumerate(L) if l.strip()=='APPENDIX L')
off=[0]
for l in L: off.append(off[-1]+len(l)+1)
body=T[off[start]:off[stop]]
pat=re.compile(r"(?<![\\\w{}^_])((?:\\(?:alpha|beta|gamma|delta|varepsilon|theta|lambda|mu|nu|xi|pi|rho|sigma|tau|varphi|psi|omega|Phi|Psi|Omega|Gamma|Delta|Theta|Lambda|Sigma))|[A-Za-z])([0-9]+)(?![0-9.])")
hits=[]
for m in re.finditer(r'\\\((.*?)\\\)|\\\[(.*?)\\\]',body,re.S):
    inner=m.group(1) if m.group(1) is not None else m.group(2)
    base=m.start()+off[start]
    for h in pat.finditer(inner):
        # skip \mathrm{...}/\operatorname{...}/\text{...} contents and hex-like words
        pre=inner[:h.start()]
        if re.search(r'\\(?:mathrm|operatorname|text|mathsf|mathtt)\{[^}]*$',pre): continue
        line=T.count('\n',0,base)+1
        hits.append((line,h.group(0),inner[max(0,h.start()-25):h.end()+25].replace('\n',' ')))
print(len(hits),'hits on',len({h[0] for h in hits}),'lines')
print(collections.Counter(h[1] for h in hits).most_common(60))
json.dump(hits,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
