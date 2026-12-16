"""Recompute Chapter 25-26: rotation orbits, the K and G actions on six-bit words (bottom-first strings)."""
from itertools import product
W=[''.join(p) for p in product('01',repeat=6)]
C=lambda x:''.join('1' if c=='0' else '0' for c in x)
R=lambda x:x[::-1]
S=lambda x:x[3:]+x[:3]
T=lambda x:x[5]+x[:5]
def comp(*fs):
    def g(x):
        for f in reversed(fs): x=f(x)
        return x
    return g
def Tk(k): return comp(*([T]*k)) if k else (lambda x:x)
fix=lambda f:sum(f(w)==w for w in W)
print('rotation fixed:',[fix(Tk(k)) for k in range(6)])
def orbits(maps):
    seen=set();out=[]
    for w in W:
        if w in seen: continue
        o={m(w) for m in maps}; seen|=o; out.append(sorted(o))
    return out
rot=orbits([Tk(k) for k in range(6)]); print('rotation orbits',len(rot), sorted(len(o) for o in rot))
K=[lambda x:x,C,R,S,comp(C,R),comp(C,S),comp(R,S),comp(C,R,S)]
print('K fixed',[fix(m) for m in K],'K orbits',len(orbits(K)))
G=[comp(*([C] if a else []), Tk(k), *([R] if b else [])) for a in (0,1) for k in range(6) for b in (0,1)]
imgs={tuple(m(w) for w in W) for m in G}; print('G distinct maps',len(imgs))
for k in range(6):
    print(k, fix(Tk(k)), fix(comp(Tk(k),R)), fix(comp(C,Tk(k))), fix(comp(C,Tk(k),R)))
go=orbits(G); print('G orbits',len(go))
for o in sorted(go,key=lambda o:o[0]):
    print(o[0], len(o), sorted({w.count('1') for w in o}))
x='101100'
for name,f in [('C',C),('R',R),('S',S),('T',T),('CR',comp(C,R)),('CS',comp(C,S)),('CRS',comp(C,R,S))]: print(name,f(x))
print('RT(100000)',comp(R,T)('100000'),'TR(100000)',comp(T,R)('100000'))
