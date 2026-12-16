"""Revision 18: find brace groups in formulas that are not the argument of a command, a script or an environment.
TeX prints such a group's content without the braces, so set braces written { } instead of \\{ \\} vanish."""
import re,sys
ARGN={'frac':2,'dfrac':2,'tfrac':2,'binom':2,'dbinom':2,'tbinom':2,'sqrt':1,'text':1,'mathrm':1,'mathbf':1,'mathsf':1,
      'boldsymbol':1,'mathbb':1,'mathcal':1,'mathfrak':1,'mathit':1,'mathtt':1,'operatorname':1,'hat':1,'bar':1,'tilde':1,
      'dot':1,'ddot':1,'vec':1,'check':1,'breve':1,'acute':1,'grave':1,'mathring':1,'overline':1,'underline':1,
      'widehat':1,'widetilde':1,'overrightarrow':1,'overleftarrow':1,'begin':1,'end':1,'pmb':1,'textbf':1,'textit':1,
      'textrm':1,'textsf':1,'texttt':1,'emph':1,'mbox':1,'hbox':1,'boxed':1,'cancel':1,'phantom':1,'label':1,'tag':1,
      'overset':2,'underset':2,'stackrel':2,'underbrace':1,'overbrace':1,'xrightarrow':1,'xleftarrow':1,'pmod':1,
      'substack':1,'genfrac':6,'color':1,'hspace':1,'vspace':1,'ket':1,'bra':1,'braket':1,'bm':1,'mathop':1,
      'mathrel':1,'mathbin':1,'mathord':1,'mathopen':1,'mathclose':1,'left':0,'right':0}
def group_end(f,i):
    d=0
    for j in range(i,len(f)):
        if f[j]=='\\': continue
        if f[j]=='{' and (j==0 or f[j-1]!='\\'): d+=1
        elif f[j]=='}' and (j==0 or f[j-1]!='\\'):
            d-=1
            if d==0: return j
    return len(f)-1
def scan(f,out,top=True):
    i=0; n=len(f); pend=0; first_arg_of_begin=False
    while i<n:
        c=f[i]
        if c=='\\':
            m=re.match(r'\\([A-Za-z]+)',f[i:])
            if m:
                name=m.group(1); i+=len(m.group(0)); pend=ARGN.get(name,0)
                if name=='begin': first_arg_of_begin=True
                continue
            i+=2; continue
        if c in '_^': pend=1; i+=1; continue
        if c=='{':
            j=group_end(f,i)
            inner=f[i+1:j]
            if pend>0:
                pend-=1
                if first_arg_of_begin and pend==0:
                    first_arg_of_begin=False
                    # array/tabular column spec may follow
                    if inner in ('array','tabular','aligned','alignedat','matrix'): pend=1 if inner in ('array','tabular','alignedat') else 0
            else:
                out.append(f[i:j+1])
            scan(inner,out,False)
            i=j+1; continue
        if c in ' ': i+=1; continue
        if pend>0 and c not in '[':
            # a single-token argument, as in \frac1{x} or \frac K{x}
            pend-=1; i+=1; continue
        if c=='[': 
            # optional argument: skip to ]
            k=f.find(']',i)
            if pend and k>0: i=k+1; continue
        pend=0
        i+=1
L=open(sys.argv[1],encoding='utf-8').read().split('\n')
inl=re.compile(r'\\\((.+?)\\\)')
indisp=False; hits=[]
for k,l in enumerate(L,1):
    if l=='\\[': indisp=True; continue
    if l=='\\]': indisp=False; continue
    segs=[l] if indisp else [m.group(1) for m in inl.finditer(l)]
    for f in segs:
        b=[]; scan(f,b)
        b=[x for x in b if x!='{}']
        if b: hits.append((k,f,b))
for k,f,b in hits: print(k,'|',f[:140],'|',b[:3])
print(len(hits),'formulas with bare brace groups',file=sys.stderr)
