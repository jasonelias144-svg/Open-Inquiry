"""Strict plate check: pair each figure's anchor (fig:source-N in the .aux, page from the PDF's
named destination) with the page whose text carries "FIGURE N /", by figure number, and compare
both pages with a reference TSV (figure, anchor_page, plate_page, gap).
The anchor id N is the pipeline's source number (numbered plates: PDF page + 12; pilot plates:
page index + 1); the printed figure number is read from the plate PDFs themselves.
Usage: platematch.py BUILD.aux PDF REFERENCE.tsv NUMBERED_PLATES.pdf PILOT_PLATES.pdf"""
import fitz,re,sys,collections,csv
aux=open(sys.argv[1]).read()
src2fig={}
for k,pg in enumerate(fitz.open(sys.argv[4]),1):
    src2fig[k+12]=int(re.search(r'FIGURE\s+(\d+)',pg.get_text(),re.I).group(1))
for k,pg in enumerate(fitz.open(sys.argv[5]),1):
    src2fig[k]=int(re.search(r'Figure\s+(\d+)',pg.get_text(),re.I).group(1))
assert sorted(src2fig.values())==list(range(1,117)),sorted(src2fig.values())
lab={src2fig[int(m.group(1))]:m.group(3) for m in re.finditer(r'\\newlabel\{fig:source-(\d+)\}\{\{[^}]*\}\{(\d+)\}\{[^}]*\}\{([^}]*)\}',aux)}
d=fitz.open(sys.argv[2]); names=d.resolve_names()
plate={};dup=[]
for i,pg in enumerate(d,1):
    for m in re.finditer(r'FIGURE\s+(\d+)\s*/\s*(?:CHAPTER|APPENDIX)',pg.get_text()):
        n=int(m.group(1))
        if n in plate and plate[n]!=i: dup.append(n)
        plate.setdefault(n,i)
anchor={n:names[dst]['page']+1 for n,dst in lab.items() if dst in names}
ref={}
for r in csv.DictReader((l for l in open(sys.argv[3]) if not l.startswith('#')),delimiter='\t'):
    ref[int(r['figure'])]=(int(r['anchor_page']),int(r['plate_page']))
print('labels',len(lab),'anchors resolved',len(anchor),'plates',len(plate),'duplicate plate text',dup)
gaps=collections.Counter(); bad=[]
for n in range(1,117):
    a,p=anchor.get(n),plate.get(n)
    if a is None or p is None: bad.append((n,'missing',a,p)); continue
    gaps[p-a]+=1
    if p<=a: bad.append((n,'plate not after anchor',a,p))
    if ref.get(n)!=(a,p): bad.append((n,'differs from reference',(a,p),ref.get(n)))
order=[plate[n] for n in range(1,117) if n in plate]
print('plates in figure order:',order==sorted(order))
print('gap counts:',dict(sorted(gaps.items())))
print('problems:',len(bad))
for b in bad[:20]: print('  ',b)
