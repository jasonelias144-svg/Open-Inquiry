import sys, re, fitz, collections
doc = fitz.open(sys.argv[1])
W, H = doc[0].rect.width, doc[0].rect.height
print('pages', len(doc), 'size pt', round(W,1), round(H,1))
# typical text block from median of body pages
xs0=[];xs1=[];ys0=[];ys1=[]
for p in doc:
    b=[bl for bl in p.get_text('blocks') if bl[6]==0 and bl[4].strip()]
    if len(b)>5:
        xs0.append(min(x[0] for x in b)); xs1.append(max(x[2] for x in b))
        ys0.append(min(x[1] for x in b)); ys1.append(max(x[3] for x in b))
med=lambda a: sorted(a)[len(a)//2]
L,R,T,B=med(xs0),med(xs1),med(ys0),med(ys1)
print('median text block', [round(v,1) for v in (L,R,T,B)])
issues=collections.defaultdict(list)
pat_raw=re.compile(r'\\[a-zA-Z]{2,}|\$|\?\?|\{\}|\^\{|_\{|\\\(|\\\)')
for i,p in enumerate(doc,1):
    words=p.get_text('words')
    txt=p.get_text()
    if not txt.strip(): issues['blank'].append(i); continue
    if len(txt.strip())<120: issues['nearly empty'].append((i,txt.strip()[:60].replace('\n',' ')))
    for w in words:
        x0,y0,x1,y1,s=w[:5]
        if x1>R+6 or x0<L-6:
            issues['outside horizontal block'].append((i,s,round(x0),round(x1)))
        if y1>H-18 or y0<18:
            issues['near page edge'].append((i,s,round(y0)))
    for m in pat_raw.finditer(txt):
        issues['raw markup'].append((i,txt[max(0,m.start()-25):m.end()+15].replace('\n',' ')))
    if '\ufffd' in txt or '□' in txt: issues['replacement glyph'].append(i)
for k,v in issues.items():
    print('==',k,len(v)); 
    for x in v[:25]: print('  ',x)
