import re,sys,collections
L=open(sys.argv[1],encoding='utf-8').read().split('\n')
chap='front'; cal=collections.defaultdict(lambda: collections.defaultdict(list)); plain=collections.defaultdict(lambda: collections.defaultdict(list))
inline=re.compile(r'\\\((.*?)\\\)')
for i,l in enumerate(L,1):
    m=re.match(r'^(CHAPTER \d+|APPENDIX [A-Z])$',l)
    if m: chap=m.group(1)
    for m in re.finditer(r'\\mathcal\s*\{?([A-Z])',l): cal[chap][m.group(1)].append(i)
    for g in inline.finditer(l):
        s=g.group(1)
        s2=re.sub(r'\\(mathcal|mathbb|mathbf|mathrm|operatorname|text|mathsf)\s*\{[^}]*\}','',s)
        s2=re.sub(r'\\(mathcal|mathbb|mathbf|mathrm|mathsf)\s*[A-Za-z]','',s2)
        s2=re.sub(r'\\[A-Za-z]+','',s2)
        for m in re.finditer(r'(?<![A-Za-z])([A-Z])(?![A-Za-z])',s2):
            plain[chap][m.group(1)].append(i)
for c in cal:
    for X,v in cal[c].items():
        if X in plain[c]:
            print(c,X,'cal',len(v),v[:3],'plain',len(plain[c][X]),plain[c][X][:6])
