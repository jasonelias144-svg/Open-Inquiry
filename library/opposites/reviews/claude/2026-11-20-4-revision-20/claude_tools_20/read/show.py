#!/usr/bin/env python3
"""show.py MASTER LINE[:needle] ... : print each line (around needle if given, 200 chars)."""
import sys
L=open(sys.argv[1],encoding='utf-8').read().split('\n')
for a in sys.argv[2:]:
    n,_,needle=a.partition(':'); n=int(n); s=L[n-1]
    if needle and needle in s:
        i=s.index(needle); s=('…' if i>100 else '')+s[max(0,i-100):i+len(needle)+100]
    elif len(s)>400: s=s[:400]+'…'
    print(f'{n}: {s}')
