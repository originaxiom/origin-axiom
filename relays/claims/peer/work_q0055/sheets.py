"""Check the reduction map using the exact definition of S_eta in Q0055."""
from itertools import product
import sys


def value(v,p):
    a,b,c = v
    return a*a+b*b+c*c-p*a*b*c


def member(v,p,k,eta):
    return any(x%p for x in v) and (value(v,p)-eta*p**(k-2))%p**(k-1)==0


def main():
    p,k,eta = 5,4,1
    u = (51,7,0)
    v = tuple(x%25 for x in u)
    if not member(u,p,k,eta) or member(v,p,k-1,eta) or not member(v,p,k-1,0):
        return False
    print("DECISIVE: point 51 7 0 on sheet one reduces to 1 7 0 on sheet zero only")
    # All primitive base points, every eta and every possible next digit.
    # For general odd p, the linear term is 2 v dot d (mod p); its
    # surjectivity gives p^2 solutions for each RHS.
    for p in (3,5,7):
        digits = list(product(range(p),repeat=3))
        bases = [v for v in digits if member(v,p,2,0)]
        for v in bases:
            counts = [0]*p
            for d in digits:
                w = tuple(a+p*b for a,b in zip(v,d))
                counts[value(w,p)//p%p] += 1
            if counts != [p*p]*p:
                return False
        print("DECISIVE: prime",p,"smooth nonzero bases",len(bases),"lifts per next digit",p*p)
    # Control replaces the faulty same-sheet target with its correct zero target.
    return not member(v=(1,7,0),p=5,k=3,eta=0 if '--zero-target' in sys.argv else 1)


if __name__ == '__main__' and not main():
    print("FAIL proposed target is no longer contradicted")
    sys.exit(1)
