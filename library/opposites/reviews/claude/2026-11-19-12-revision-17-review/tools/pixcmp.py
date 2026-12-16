import sys, fitz, os
a_root,b_root=sys.argv[1],sys.argv[2]; files=sys.argv[3:]
for f in files:
    A=fitz.open(os.path.join(a_root,f)); Bd=fitz.open(os.path.join(b_root,f))
    if len(A)!=len(Bd): print(f,'PAGE COUNT',len(A),len(Bd)); continue
    diffpages=[]
    for i in range(len(A)):
        pa=A[i].get_pixmap(dpi=100); pb=Bd[i].get_pixmap(dpi=100)
        if (pa.width,pa.height)!=(pb.width,pb.height) or pa.samples!=pb.samples: diffpages.append(i+1)
    ta=''.join(p.get_text() for p in A); tb=''.join(p.get_text() for p in Bd)
    print(f'{f}: pages {len(A)}, pixel-different pages {diffpages}, text same {ta==tb}')
