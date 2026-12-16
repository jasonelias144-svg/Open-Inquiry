"""Pages whose text block ends high: body-text pages (not plates, chapter openers, part pages) whose last text line sits above 60% of the page height."""
import fitz,re,sys
for p in sys.argv[1:]:
    d=fitz.open(p); short=[]
    for i,pg in enumerate(d,1):
        t=pg.get_text()
        if re.search(r'FIGURE\s+\d+\s*/\s*(CHAPTER|APPENDIX)',t): continue
        blocks=[b for b in pg.get_text('blocks') if b[4].strip()]
        if len(blocks)<3: continue
        body=[b for b in blocks if 60<b[1]<730]   # exclude running head and folio
        if not body: continue
        bottom=max(b[3] for b in body)
        nxt=d[i].get_text() if i<len(d) else ''
        if bottom<0.60*pg.rect.height:
            ls=[l for l in nxt.split('\n') if l.strip()][:3]
            short.append((i,round(bottom),'next: '+' | '.join(ls)[:60]))
    print(p.split('/')[-1],'short pages:',len(short))
    for s in short[:25]: print('  ',s)
