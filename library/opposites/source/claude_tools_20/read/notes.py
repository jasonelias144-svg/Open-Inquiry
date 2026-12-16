import re,sys,collections
L=open(sys.argv[1],encoding='utf-8').read().split('\n')
# split by chapter
chap=None; body=collections.defaultdict(list); notes=collections.defaultdict(dict); innotes=False
noteText=collections.defaultdict(list)
for i,l in enumerate(L,1):
    m=re.match(r'^CHAPTER (\d+)$',l) or re.match(r'^APPENDIX ([A-Z])$',l)
    if m: chap=m.group(1); innotes=False; continue
    if chap is None: continue
    if l.strip()=='SOURCE NOTES': innotes=True; continue
    if innotes:
        m=re.match(r'^\[(\d+)\] (.*)',l)
        if m: notes[chap][int(m.group(1))]=(i,m.group(2)); noteText[int(m.group(1))].append((chap,i,m.group(2)[:60]))
        continue
    for m in re.finditer(r'(?<![\\\w])\[(\d+)\]',l):
        body[chap].append((int(m.group(1)),i))
for c in body:
    cited=set(n for n,_ in body[c]); listed=set(notes[c])
    if cited-listed or listed-cited:
        print('CH',c,'cited not listed:',sorted(cited-listed),[i for n,i in body[c] if n in cited-listed][:8],'listed not cited:',sorted(listed-cited))
for c in notes:
    if c not in body: print('CH',c,'notes but no citations',sorted(notes[c]))
# global consistency: same number -> same source?
print('--- number reuse')
for n in sorted(noteText):
    heads=set(t[2][:30] for t in noteText[n])
    if len(heads)>1: print(n,len(noteText[n]),sorted(heads)[:4])
