#!/usr/bin/env python3
"""linediff.py CHANGES.tsv [from to]: show each changed line as its changed spans only."""
import csv, difflib, sys
csv.field_size_limit(10**8)
rows=list(csv.reader(open(sys.argv[1],encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))[1:]
lo,hi=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (0,10**9)
for ln,rws,a,b in rows:
    if not lo<=int(ln)<=hi: continue
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
    parts=[]
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op!='equal':
            ctx=a[max(0,i1-25):i1]
            parts.append(f'…{ctx}[{a[i1:i2]} → {b[j1:j2]}]')
    print(f'{ln} ({rws}): '+' '.join(parts))
