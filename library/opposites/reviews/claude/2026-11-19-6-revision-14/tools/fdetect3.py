# A third detector (Claude, Revision 14): digit subscripts written inline (x1, e1)
# and unmarked function forms (B(x,y), P(r)) outside markup, Chapter 1 to Appendix L.
import re,sys,json
L=open(sys.argv[1],encoding='utf8').read().split('\n')
start=next(i for i,l in enumerate(L) if l.strip()=='CHAPTER 1'); stop=next(i for i,l in enumerate(L) if l.strip()=='APPENDIX L')
P={
 'digit-sub': re.compile(r"(?<![\w\\/.:#-])[a-zα-ω][0-9](?![\w.%])"),
 'func': re.compile(r"(?<![\w\\/.:#-])[A-Za-zα-ωΑ-Ω]['′]?\([^()\s]{1,20}(?:,[^()\s]{1,20})*\)"),
}
disp=False; hits={k:[] for k in P}
for i in range(start,stop):
    s=L[i]
    if disp:
        if '\\]' in s: disp=False; s=s.split('\\]',1)[1]
        else: continue
    if '\\[' in s and '\\]' not in s.split('\\[',1)[1]: disp=True; s=s.split('\\[',1)[0]
    s=re.sub(r'\\\[.*?\\\]','⟦D⟧',s); s=re.sub(r'\\\(.*?\\\)','⟦M⟧',s); s=re.sub(r'https?://\S+','⟦U⟧',s)
    for k,p in P.items():
        for m in p.finditer(s):
            hits[k].append((i+1,m.group(0),s[max(0,m.start()-30):m.end()+30]))
for k in hits: print(k,len(hits[k]),'hits on',len({n for n,_,_ in hits[k]}),'lines')
print('lines in all',len({n for k in hits for n,_,_ in hits[k]}))
json.dump(hits,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
