"""Exact tests of disjoint crossing witnesses and finite nonlinear equilibria."""
from fractions import Fraction as F
from itertools import product
from math import exp, log, fsum
import sys


def check(ok, why):
    if not ok:
        print("FAILED:",why)
        raise SystemExit(1)


def contact(c,d):
    # Compress each simultaneous periodic comparison into changes of sign.
    def phases(x):
        u=tuple(j%2 for j,m in enumerate(x*(1+len(x)%2)) for _ in range(m))
        return [u] if len(x)%2 else [u,tuple(1-t for t in u)]
    def count(u,v):
        from math import gcd
        p,q=len(u),len(v)
        g=gcd(p,q)
        s=0
        for j in range(g):
            h=[u[i%p]-v[(i+j)%q] for i in range(p*q//g)]
            nz=[z for z in h if z]
            s+=sum(z!=nz[t-1] for t,z in enumerate(nz))
        return s
    return F(sum(count(u,v) for u in phases(c)
                 for v in phases(d)+phases(d[::-1])),4)


def recover(y):
    # y_i has not been divided by two.
    v=[(a-b)/2 for a,b in zip(y,[0]+y)]
    result=[]
    tail=0
    for g in reversed(v):
        cur=g-2*tail
        result.append(cur)
        tail+=cur
    return result[::-1]


def exact():
    n=13
    C=[[contact((2*i,),(2*j-1,)) for j in range(1,n+1)]
        for i in range(1,n+1)]
    for size in range(1,n+1):
        for j in range(size):
            y=[row[j] for row in C[:size]]
            check(recover(y)==[int(t==j) for t in range(size)],"disjoint inverse")
    print("DECISIVE: disjoint inverse columns",n*(n+1)//2)
    # Infinite signed geometric tail evaluated as finite prefix plus exact remainder.
    r=F(-1,2)
    for i in range(1,16):
        z=sum(contact((3*i,),(3*j+1,))*(1-r)*r**j for j in range(i))
        check(z+6*i*r**i==0,"shifted blind tail")
    print("DECISIVE: displaced witness zero rows",15)


def rest(height,mmax,recip,wrong):
    def canonical(c):
        return min(c[j:]+c[:j] for j in range(len(c)))
    cat=sorted({canonical(c) for m in range(1,mmax+1)
                for c in product(range(1,2*height+1),repeat=m)})
    A=[[float(contact(c,d)) for d in cat] for c in cat]
    inputs=[len(set(c))==1 and c[0]%2==1 for c in cat]
    b=[i for i,flag in enumerate(inputs) if not flag]
    prices=[(1/sum(c==c[j:]+c[:j] for j in range(len(c))) if recip else 1.)
            for c in cat]
    z=[p*(0.6+0.025*c[0])**len(c) if h else p
       for p,h,c in zip(prices,inputs,cat)]
    k=0.4/max(map(sum,A))
    x=z[:]
    for _ in range(300):
        y=[price*exp(-k*fsum(a*v for a,v in zip(row,x))) for price,row in zip(z,A)]
        if max(abs(u-v) for u,v in zip(y,x))<2.e-15:
            x=y
            break
        x=y
    else:
        raise RuntimeError("no convergence")
    out=[]
    for r in range(1,height+1):
        i=cat.index((2*r,))
        bg=fsum(A[i][j]*x[j] for j in b)
        out.append(log(prices[i]/x[i])/k-(0 if wrong else bg))
    truth=[fsum(len(c)*v for c,v,h in zip(cat,x,inputs) if h and c[0]==j)
           for j in range(1,2*height,2)]
    check(max(abs(a-b) for a,b in zip(recover(out),truth))<2.e-9,
          "cross-return with responding background")
    return len(cat)


if __name__=="__main__":
    check(sys.argv[1:] in ([],["--forget-background"]),"usage")
    exact()
    print("DECISIVE: re-equilibrated full catalogue sizes",*(rest(s,m,r,bool(sys.argv[1:]))
          for s,m in [(2,3),(4,2),(6,2)] for r in [0,1]))
