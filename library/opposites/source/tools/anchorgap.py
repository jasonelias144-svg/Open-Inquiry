"""Gap between each figure's anchor (its \\label in the text) and its plate.
Usage: anchorgap.py BUILD.aux PDF   (anchor destination names from the .aux; their pages from the PDF's named destinations)."""
import fitz,re,sys,collections
aux=open(sys.argv[1]).read()
lab={}  # source id -> destination name
for m in re.finditer(r'\\newlabel\{fig:source-(\d+)\}\{\{[^}]*\}\{(\d+)\}\{[^}]*\}\{([^}]*)\}',aux):
    lab[int(m.group(1))]=m.group(3)
d=fitz.open(sys.argv[2]); names=d.resolve_names()
plates={}
for i,pg in enumerate(d,1):
    m=re.search(r'FIGURE\s+(\d+)\s*/\s*(CHAPTER|APPENDIX)',pg.get_text())
    if m: plates.setdefault(i,int(m.group(1)))
plate_pages=sorted(plates)
anchors=sorted((names[dest]['page']+1, sid) for sid,dest in lab.items() if dest in names)
gaps=[pp-ap for (ap,_),pp in zip(anchors,plate_pages)]
c=collections.Counter(gaps)
print(sys.argv[2].split('/')[-1],'anchors',len(anchors),'plates',len(plate_pages),'gap pages -> count:',dict(sorted(c.items())))
for (ap,sid),pp in zip(anchors,plate_pages):
    if pp-ap>=3: print('   figure',plates[pp],'anchor page',ap,'plate page',pp,'gap',pp-ap)
