"""Exact controls. Only finite statements are checked here."""
from fractions import Fraction as F
from itertools import product
from math import gcd
import sys


def require(ok, why):
    if not ok:
        print("FAILED:", why)
        raise SystemExit(1)


def words(c):
    w = tuple(i % 2 for i, a in enumerate(c*(1+len(c)%2)) for j in range(a))
    return (w,) if len(c)%2 else (w, tuple(1-x for x in w))


def score(u, v):
    # Count changes of order around each orbit of the common shift.
    m,n = len(u),len(v)
    g = gcd(m,n)
    count = 0
    for s in range(g):
        order = [u[i%m] for i in range(m*n//g) if u[i%m]!=v[(i+s)%n]]
        count += sum(x!=order[j-1] for j,x in enumerate(order))
    return count


def cross(c,d,forward=False):
    total = 0
    for u,v in product(words(c),words(d)):
        total += score(u,v)
        if not forward:
            total += score(u,tuple(1-x for x in reversed(v)))
    return F(total,4)


def cyclic(c):
    return min(c[j:]+c[:j] for j in range(len(c)))


def run(drop):
    rows = sorted({cyclic(c) for m in range(1,5)
                   for c in product((1,2,3),repeat=m)})
    count = pairs = 0
    for c in rows:
        pairs += c < cyclic(c[::-1])
        require(cross(c,c)>=max(sum(c),len(c)**2),"diagonal floor")
        for d in rows:
            x = cross(c,d,drop)
            require(x==cross(c[::-1],d,drop)==cross(c,d[::-1],drop),
                    "opposite rows split")
            count += 1
    require(pairs>0,"no distinct pairs")
    print("DECISIVE: pairs tested and distinct reversal orbits",count,pairs)
    two = [[cross((i,),(j,)) for j in (1,2)] for i in (1,2)]
    require(two==[[1,2],[2,3]],"two types")
    q = sum(x*y*a for x,row in zip((2,-1),two)
            for y,a in zip((2,-1),row))
    require(q==-1,"signed price")
    print("DECISIVE: signed quadratic coefficient",q)
    cases = 0
    for m in (3,9,21):
        for weight in (lambda i:F(1,i*i),lambda i:F(1,2**i)):
            direct = sum(weight(i)*weight(j)*cross((i,),(j,))**2
                         for i,j in product(range(1,m+1),repeat=2))
            tails = [sum(weight(i) for i in range(h,m+1)) for h in range(1,m+1)]
            lower = sum((2*h-1)*b*b for h,b in enumerate(tails,1))
            require(lower<=direct<=4*lower,"tail square bound")
            require(sum(tails)**2<=lower*sum(F(1,2*h-1) for h in range(1,m+1)),
                    "weighted Cauchy")
            cases += 1
    print("DECISIVE: tail comparisons",cases)


if __name__ == "__main__":
    require(sys.argv[1:] in ([],["--omit-backward"]),"bad argument")
    run(bool(sys.argv[1:]))
