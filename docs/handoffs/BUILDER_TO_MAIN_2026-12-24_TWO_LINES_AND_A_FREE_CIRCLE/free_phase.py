"""Dimension 2, the orbit of order n: the states are the common point times a character v of order n; the runs that bring a state back are the matrices M in GL(2,Z) with M v = v.
If the states carry the moves exactly, what is left of the phase is a character of that group. Its continuous part has the rank of the group's first homology. Exact, on the graph of the orbit."""
from fractions import Fraction as Q
from math import gcd
import sys
def rank(rows,p=1000003):
    rows=[r[:] for r in rows]; rk=0; n=len(rows[0]) if rows else 0
    for c in range(n):
        k=next((i for i in range(rk,len(rows)) if rows[i][c]%p),None)
        if k is None: continue
        rows[rk],rows[k]=rows[k],rows[rk]; inv=pow(rows[rk][c],p-2,p); rows[rk]=[x*inv%p for x in rows[rk]]
        for i in range(len(rows)):
            if i!=rk and rows[i][c]%p: f=rows[i][c]; rows[i]=[(x-f*y)%p for x,y in zip(rows[i],rows[rk])]
        rk+=1
    return rk
G={"L":(1,1,0,1),"R":(1,0,1,1),"P":(0,1,1,0)}
def mm(a,b): return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])
def inv(a): d=a[0]*a[3]-a[1]*a[2]; return (a[3]*d,-a[1]*d,-a[2]*d,a[0]*d)
REL=["PP","PLPr","LrLRlR","LrLLrLLrLLrL"]                             # GL(2,Z): P^2, P L P = R, the braid relation, (L R^-1 L)^4
for w in REL:
    m=(1,0,0,1)
    for c in w: m=mm(m,G[c] if c.isupper() else inv(G[c.upper()]))
    assert m==(1,0,0,1),w
def betti(n):
    V=[(a,b) for a in range(n) for b in range(n) if gcd(gcd(a,b),n)==1]; ix={v:i for i,v in enumerate(V)}; N=len(V); E={c:i for i,c in enumerate("LRP")}
    act=lambda m,v:((m[0]*v[0]+m[1]*v[1])%n,(m[2]*v[0]+m[3]*v[1])%n); rows=[]
    for w in REL:
        for v in V:
            r=[0]*(3*N); x=v
            for c in reversed(w):                                     # the word acts from the right letter on
                if c.isupper(): r[3*ix[x]+E[c]]+=1; x=act(G[c],x)
                else: x=act(inv(G[c.upper()]),x); r[3*ix[x]+E[c.upper()]]-=1
            assert x==v; rows.append(r)
    return N,3*N-rank(rows)-(N-1)
if __name__=="__main__":
    for n in range(1,int(sys.argv[1])+1): N,b=betti(n); print("n = %2d  states %4d  free phases %d"%(n,N,b),flush=True)
