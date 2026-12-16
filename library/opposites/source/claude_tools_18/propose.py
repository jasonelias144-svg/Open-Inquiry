"""Revision 18: propose bold forms for vector and tensor letters, for Claude to read one by one.
For each chapter that sets a letter in bold (\\mathbf, \\boldsymbol) or sans-serif (\\mathsf) somewhere, every
formula of that chapter (inline \\( \\) and display lines) is scanned for the same letter written plain, outside
subscripts, superscripts and text. Each such formula gets a proposal with those letters styled as in the chapter.
Output TSV: id, line, chapter, kind (inline/display), letters, old formula, proposed formula, context."""
import re,sys,collections
L=open(sys.argv[1],encoding='utf-8').read().split('\n')
chap_of=[]; c=None
for l in L:
    m=re.match(r'^CHAPTER (\d+)$',l)
    if m: c=int(m.group(1))
    if re.match(r'^APPENDIX [A-Z]$',l): c='App'+l.split()[1]
    chap_of.append(c)
brx=re.compile(r'\\(mathbf|boldsymbol|mathsf|bm)\s*(\{\\?[A-Za-z]+\}|\\[A-Za-z]+|[A-Za-z])')
style=collections.defaultdict(dict)   # chapter -> letter -> command
for i,l in enumerate(L):
    for m in brx.finditer(l):
        let=m.group(2).strip('{}')
        if m.group(1)=='bm': continue
        style[chap_of[i]].setdefault(let,m.group(1))
SKIPARG={'text','operatorname','mathrm','mathbb','mathbf','mathsf','boldsymbol','bm','mathcal','mathit','label','textrm','emph','textbf','mathfrak','mbox','hbox','textit','tag','ket','bra'}
def scan(f,st):
    """Return list of (start,end,letter) plain candidates in formula f."""
    out=[]; i=0; n=len(f); script=0; depth=0; skipdepth=None; scriptdepth=[]
    while i<n:
        ch=f[i]
        if ch=='\\':
            m=re.match(r'\\([A-Za-z]+)',f[i:])
            if m:
                name=m.group(1); j=i+len(m.group(0))
                if name in SKIPARG:
                    # skip its argument: a brace group, or a single token
                    k=j
                    while k<n and f[k]==' ': k+=1
                    if k<n and f[k]=='{':
                        d=0
                        while k<n:
                            if f[k]=='{': d+=1
                            elif f[k]=='}':
                                d-=1
                                if d==0: break
                            k+=1
                        i=k+1; continue
                    elif k<n and f[k]=='\\':
                        mm=re.match(r'\\[A-Za-z]+',f[k:]); i=k+(len(mm.group(0)) if mm else 2); continue
                    else:
                        i=k+1; continue
                tok='\\'+name
                if tok in st and not script and (j>=n or not f[j].isalpha()):
                    out.append((i,j,tok))
                i=j; script=0; continue
            i+=2; continue
        if ch in '_^':
            # skip the script argument
            k=i+1
            while k<n and f[k]==' ': k+=1
            if k<n and f[k]=='{':
                d=0
                while k<n:
                    if f[k]=='{': d+=1
                    elif f[k]=='}':
                        d-=1
                        if d==0: break
                    k+=1
                i=k+1; continue
            elif k<n and f[k]=='\\':
                mm=re.match(r'\\[A-Za-z]+',f[k:]); i=k+(len(mm.group(0)) if mm else 2); continue
            else:
                i=k+1; continue
        if ch.isalpha() and ch in st:
            out.append((i,i+1,ch))
        i+=1
    return out
def styled(f,cands,st):
    s=f
    for a,b,let in sorted(cands,reverse=True):
        cmd=st[let]
        rep='\\'+cmd+(let if let.startswith('\\') else ' '+let)
        nxt=s[b:b+1]
        if not let.startswith('\\') and nxt and (nxt.isalnum()):
            rep='\\'+cmd+'{'+let+'}'
        s=s[:a]+rep+s[b:]
    return s
inl=re.compile(r'\\\((.+?)\\\)')
rows=[]; k=0
indisp=False
for i,l in enumerate(L):
    ch=chap_of[i]
    if l=='\\[': indisp=True; continue
    if l=='\\]': indisp=False; continue
    if ch not in style: continue
    st=style[ch]
    if indisp:
        segs=[(l,0,'display')]
    else:
        segs=[(m.group(1),m.start(1),'inline') for m in inl.finditer(l)]
    for f,pos,kind in segs:
        cands=scan(f,st)
        if not cands: continue
        k+=1
        new=styled(f,cands,st)
        ctx=l[max(0,pos-80):pos].replace('\t',' ')[-80:]+' ⟦'+f+'⟧ '+l[pos+len(f):pos+len(f)+50].replace('\t',' ')
        rows.append((k,i+1,ch,kind,''.join(sorted(set(c[2] for c in cands))),f,new,ctx if kind=='inline' else ''))
print('id\tline\tchapter\tkind\tletters\told\tproposed\tcontext')
for r in rows: print('\t'.join(map(str,r)))
print(len(rows),'formulas;',collections.Counter(r[3] for r in rows),file=sys.stderr)
