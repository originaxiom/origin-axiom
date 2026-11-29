"""Distinguish a cubic exclusion from failure of single-valued dependence.

If e bounds the error of ANY cubic at all five nodes, their fourth divided
difference has magnitude <= e*sum_i 1/product_{j!=i}|c_i-c_j|.
For f(c)=sqrt(20+16c), that difference equals f''''(xi)/24, of magnitude
20/(5+4xi)^(7/2) >= 20/2187 for c<=1. Transfer the bound to the five
published decimal ordinates via a rational enclosure of their difference
from f. The distinct nodes also admit a unique degree-at-most-four
interpolant for ANY ordinates. Neither argument assumes a spectral law
at any new level.
"""
from fractions import Fraction as F
from math import factorial, prod
import sys


def atan_bounds(n):
    terms=[F((-1)**k,(2*k+1)*n**(2*k+1)) for k in range(17)]
    return sum(terms[:-1]),sum(terms)


def cosine_bounds(m):
    # Machin identity, then alternating cosine series through degrees 22/24.
    a,b=atan_bounds(5)
    c,d=atan_bounds(239)
    lo,hi=(16*a-4*d)/m,(16*b-4*c)/m
    def partial(x,count):
        return sum((-1)**k*x**(2*k)/factorial(2*k) for k in range(count))
    return partial(hi,12),partial(lo,13)


def main():
    rows=[(3,"5.291502622129185"),(5,"5.739710089368556"),
          (7,"5.866472695448171"),(9,"5.919044004953382"),(25,"5.989477040696587")]
    xs=[cosine_bounds(m) for m,_ in rows]
    weights=[]
    for i,(lo,hi) in enumerate(xs):
        gaps=[max(lo-v,u-hi) for j,(u,v) in enumerate(xs) if j!=i]
        if min(gaps)<=0:
            print("FAIL distinct nodes");return 1
        weights.append(1/prod(gaps))
    error=F(0)
    for (_,value),(lo,hi) in zip(rows,xs):
        y=F(value)
        if "--linear" in sys.argv:
            y=1+lo+hi
        # Positive denominator y+f(c) >= 5 even for the changed input.
        error=max(error,max(abs(y*y-20-16*x) for x in (lo,hi))/5)
    bound=F(20,2187)/sum(weights)-error
    if error>=F(1,10**13) or bound<=F(1,10**10):
        print("FAIL square-root agreement or cubic error bound");return 1
    print("DECISIVE: all five printed rates within one ten-trillionth of a function of cosine alone")
    print("DECISIVE: uniform cubic error lower bound in units of one trillionth",int(bound*10**12))
    return 0


if __name__=="__main__":
    sys.exit(main())
