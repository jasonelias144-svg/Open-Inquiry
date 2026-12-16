import re,sys,collections
L=open(sys.argv[1],encoding='utf-8').read().split('\n')
chap='front'; seen=collections.defaultdict(lambda: collections.defaultdict(list))
base=r'(\\[A-Za-z]+|[A-Za-z])'
pat=re.compile(base+r'_(?:\{\\mathrm\s*\{?([A-Za-z]{1,4})\}?\}|\\mathrm\{([A-Za-z]{1,4})\}|\{\\text\{([A-Za-z]{1,4})\}\}|\{([A-Za-z])\}|([A-Za-z])(?![A-Za-z]))')
for i,l in enumerate(L,1):
    m=re.match(r'^(CHAPTER \d+|APPENDIX [A-Z])$',l)
    if m: chap=m.group(1)
    for m in pat.finditer(l):
        b=m.group(1)
        if b in ('\\mathrm','\\text','\\operatorname','\\sum','\\prod','\\int','\\lim','\\max','\\min','\\sup','\\inf','\\bigcup','\\bigcap','\\log','\\mathbf','\\mathcal','\\mathbb'): continue
        if m.group(2) or m.group(3) or m.group(4): s=(m.group(2) or m.group(3) or m.group(4)); sty='rm'
        else: s=m.group(5) or m.group(6); sty='it'
        seen[chap][(b,s)].append((sty,i))
for c in seen:
    for (b,s),v in seen[c].items():
        st=set(x for x,_ in v)
        if len(st)>1:
            print(c,b+'_'+s,'rm:',[i for x,i in v if x=='rm'][:5],'it:',[i for x,i in v if x=='it'][:5])
