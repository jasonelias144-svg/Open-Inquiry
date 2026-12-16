import re,sys
raw=re.compile(r'(?<![\w\\])[A-Za-zα-ωΑ-Ωℝ]{1,3}[_^*′\']?\d?\s?(=|≠|≤|≥|⊆|⊂|∈|∉|↦|→|<|>)\s?[\w{(−\-|]')
pat=re.compile(r'[=+−|²³/^_<>≤≥∘⊆]\\\(|\\\)[=+−|²³/^_<>≤≥∘⊆]')
L=open(sys.argv[1]).read().splitlines(); disp=False; n=t=0
stop=len(L)
if len(sys.argv)>2: stop=next(i for i,l in enumerate(L) if l.strip()==sys.argv[2])
start=next(i for i,l in enumerate(L) if l.strip()=='CHAPTER 1')
for l in L[start:stop]:
    if pat.search(l): t+=1
    s=l
    if disp:
        if '\\]' in s: disp=False; s=s.split('\\]',1)[1]
        else: continue
    if '\\[' in s and '\\]' not in s.split('\\[',1)[1]: disp=True; s=s.split('\\[',1)[0]
    s=re.sub(r'\\\(.*?\\\)|\\\[.*?\\\]|https?://\S+','',s)
    if s.startswith('|') and set(s)<=set('|- '): continue
    if raw.search(s): n+=1
print('formula outside markup',n,'| marked touching unmarked',t)
