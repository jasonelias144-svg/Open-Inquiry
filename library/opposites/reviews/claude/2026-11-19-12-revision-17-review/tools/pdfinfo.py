"""Claude, Revision 17 review: page count, page size, font embedding and metadata of PDFs, and whether a
given text (read from TEXTFILE) appears in their text or metadata.
Usage: python3 -I pdfinfo.py TEXTFILE PDF [PDF ...]"""
import sys, fitz, re, json
ph=open(sys.argv[1]).read().lower()
for p in sys.argv[2:]:
    d=fitz.open(p)
    m=d.metadata
    sizes={(round(pg.rect.width),round(pg.rect.height)) for pg in d}
    fonts=set(); unemb=set()
    for i in range(len(d)):
        for f in d.get_page_fonts(i):
            fonts.add(f[3])
            if f[1] in ('', 'n/a') or f[2] in ('Type3',): pass
    # embedded check via xref ext
    for i in range(len(d)):
        for f in d.get_page_fonts(i):
            xref=f[0]
            try:
                ext=d.extract_font(xref)[1]
                if ext in ('n/a',''): unemb.add(f[3])
            except Exception: pass
    txt=''.join(pg.get_text() for pg in d)
    xmp=d.get_xml_metadata() or ''
    print(p.split('/')[-1], 'pages',len(d),'sizes',sizes,'author',repr(m.get('author')),'title',repr(m.get('title')),
          'fonts',len(fonts),'unembedded',sorted(unemb)[:5],'phrase_in_text',ph in txt.lower(),'phrase_in_meta',ph in (json.dumps(m)+xmp).lower(),
          'producer',m.get('producer'),'creator',m.get('creator'))
