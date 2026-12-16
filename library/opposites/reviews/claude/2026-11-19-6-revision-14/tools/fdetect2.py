# A broader detector of formulas outside markup (Claude, Revision 13 review).
import re,sys,json
L=open(sys.argv[1],encoding='utf8').read().split('\n')
start=next(i for i,l in enumerate(L) if l.strip()=='CHAPTER 1'); stop=next(i for i,l in enumerate(L) if l.strip()=='APPENDIX L')
REL=r'=≠≤≥<>∈∉⊆⊂⊇⊃→↦≈≡'
P={
 'relation': re.compile(r"[\w)\]}′'²³⁴⁻¹ⁿ₀-₉α-ωΑ-Ωℏ*]\s?[%s]\s?[\w(\[{−\-|α-ωΑ-Ω√∫∑]" % REL),
 'script': re.compile(r"[A-Za-zα-ωΑ-Ω)][²³⁴⁻¹ⁿ₀-₉ᵢⱼₖₙ]"),
 'joined-script': re.compile(r"⟦M⟧['′]?[²³⁴⁻¹ⁿ₀-₉ᵢⱼₖₙ=+−/^_]"),
 'raw': re.compile(r"(?<![\w/.:\\])[A-Za-zα-ωΑ-Ω]{1,3}[_^][A-Za-z0-9{(α-ω]"),
}
disp=False; hits={k:[] for k in P}
for i in range(start,stop):
    s=L[i]
    if disp:
        if '\\]' in s: disp=False; s=s.split('\\]',1)[1]
        else: continue
    if '\\[' in s and '\\]' not in s.split('\\[',1)[1]: disp=True; s=s.split('\\[',1)[0]
    s=re.sub(r'\\\[.*?\\\]','⟦D⟧',s); s=re.sub(r'\\\(.*?\\\)','⟦M⟧',s); s=re.sub(r'https?://\S+','⟦U⟧',s)
    if s.startswith('|') and set(s)<=set('|-: '): continue
    for k,p in P.items():
        for m in p.finditer(s):
            hits[k].append((i+1,s[max(0,m.start()-35):m.end()+35])); 
alllines=sorted({n for k in hits for n,_ in hits[k]})
for k in hits: print(k,len(hits[k]),'hits on',len({n for n,_ in hits[k]}),'lines')
print('lines in all',len(alllines))
json.dump({'lines':alllines,'hits':hits},open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
