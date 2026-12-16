"""For each figure plate: its page, the page where its chapter's text resumes or ends, and whether it is the chapter's last page."""
import fitz,re,sys
def analyse(p):
    d=fitz.open(p); n=len(d)
    plate={}; chap_start={}
    for i,pg in enumerate(d,1):
        t=pg.get_text()
        m=re.search(r'FIGURE\s+(\d+)\s*/\s*(CHAPTER\s+(\d+)|APPENDIX\s+([A-M]))',t)
        if m: plate[int(m.group(1))]=(i,m.group(3) or m.group(4))
        ls=[l.strip() for l in t.split('\n') if l.strip()]
        if ls and re.fullmatch(r'Chapter (\d+)',ls[0]): chap_start[int(ls[0].split()[1])]=i
        if ls and re.fullmatch(r'Appendix ([A-M])',ls[0]): chap_start[ls[0].split()[1]]=i
    return d,plate,chap_start
res={}
for p in sys.argv[1:]:
    d,plate,cs=analyse(p)
    starts=sorted(cs.values())
    out={}
    for f,(pg,ch) in plate.items():
        key=int(ch) if ch.isdigit() else ch
        s=cs.get(key)
        nxt=min([x for x in starts if x>(s or 0)] or [len(d)+1])
        # pages of the chapter body before the plate, after the plate
        out[f]=(pg, pg-(s or pg), nxt-1-pg)   # (plate page, pages after chapter start, chapter pages after plate)
    res[p]=out
a,b=list(res.values())
names=[x.split('/')[-1] for x in res]
for nm,o in zip(names,(a,b)):
    atend=sum(1 for v in o.values() if v[2]==0)
    print(f'{nm}: plates {len(o)}; plate is the last page before the next chapter: {atend}; mean pages after chapter start {sum(v[1] for v in o.values())/len(o):.1f}')
diff=[(f,a[f][0],b[f][0]) for f in sorted(a) if a[f][0]!=b[f][0]]
print('figures on different pages:',len(diff)); print(diff[:15])
