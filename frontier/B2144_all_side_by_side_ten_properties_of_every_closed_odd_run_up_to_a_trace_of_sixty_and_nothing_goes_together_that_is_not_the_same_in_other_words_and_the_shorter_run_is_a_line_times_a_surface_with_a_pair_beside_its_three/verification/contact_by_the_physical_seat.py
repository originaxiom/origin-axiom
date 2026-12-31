"""Primitive propagation controls. Exact integer contacts and rational weights."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import sys


def need(ok,label):
    if not ok:
        print("FAILED:",label)
        raise SystemExit(1)


def rotations(w):
    return [w[i:]+w[:i] for i in range(len(w))]


def lifts(x):
    u=''.join('lr'[i%2]*d for i,d in enumerate(x*(1+len(x)%2)))
    return [u] if len(x)%2 else [u,u.translate(str.maketrans('lr','rl'))]


@lru_cache(None)
def raw(u,v):
    # In the two-sided periodic comparison, sort by the first mismatch
    # just after an opposite pair. Duplicating periods suffices here via
    # the product bound on a common cycle.
    n,m=len(u),len(v)
    x=u*(m+2)
    y=v*(n+2)
    ans=0
    for i,a in enumerate(u):
        for j,b in enumerate(v):
            if a!=b:
                r=1
                while x[i+r]==y[j+r]:
                    r+=1
                ans+=x[i+r]==b
    return ans


@lru_cache(None)
def contact(c,d):
    return F(sum(raw(u,v)+raw(u,v[::-1].translate(str.maketrans('lr','rl')))
                 for u in lifts(c) for v in lifts(d)),4)


def check_seams(wrong):
    lists=[s for n in range(1,4) for s in product((1,2,3),repeat=n)]
    count=0
    for a,b,d in product(lists[:12],lists[:12],lists):
        val=contact(a+b,d)-contact(a,d)-contact(b,d)
        need(abs(val)<=(0 if wrong else 4)*len(d),"missed seam")
        count+=1
    print("DECISIVE: seam comparisons",count)


def check_signal():
    # The two test baths put a single opposing track at (1,) and (12,).
    # Use log base 2 for exact weights. No claim of stationarity for them.
    P,Q=(1,),(12,)
    def delta(c):
        return contact(c,Q)-contact(c,P)
    need(abs(delta(P)-delta(Q))>2*(8+1),"insufficient amplification")
    count=0
    for m in range(1,8):
        for u in product((1,2),repeat=m):
            need(max(abs(delta(P+u)),abs(delta(Q+u)))>1,"two quiet outputs")
            count+=1
    print("DECISIVE: disjoint extension pairs",count)
    # Count powers and rotation multiplicity independently on two alphabets.
    count=0
    for r in (2,3):
        for n in range(2,7):
            words=list(product(range(1,r+1),repeat=n))
            weights={}
            for x in words:
                h=contact(x,(2,))
                need(h.denominator==1,"fractional test power")
                weights[x]=F(1,2**h.numerator)
            total=sum(weights.values())
            prim=sum(v for x,v in weights.items() if len(set(rotations(x)))==n)
            orbit=sum(v for x,v in weights.items() if x==min(rotations(x))
                      and len(set(rotations(x)))==n)
            need(prim==n*orbit,"orbit to word")
            # Largest last coordinate conditional, by rotation all coordinates.
            p=max(v/sum(weights[x[:-1]+(a,)] for a in range(1,r+1))
                  for x,v in weights.items())
            bound=sum(p**(n-d) for d in range(1,n//2+1) if n%d==0)
            need(total-prim<=bound*total,"periodic tail")
            count+=1
    print("DECISIVE: weighted primitive controls",count)


if __name__=="__main__":
    need(sys.argv[1:] in ([],['--zero-seam']),"usage")
    check_seams(bool(sys.argv[1:]))
    check_signal()
