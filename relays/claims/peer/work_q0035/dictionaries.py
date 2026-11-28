"""Compare the discrete determinant data against the signed cubic anomaly."""
from collections import Counter, defaultdict
from itertools import product
import sys


def main():
    counts=Counter()
    buckets=defaultdict(set)
    for q,u,d,l,e,n in product((1,-1),repeat=6):
        color=2*q+u+d
        weak=3*q+l
        cubic=6*q+3*u+3*d+2*l+e+n
        if "--omit-neutrino" in sys.argv:
            cubic-=n
        phases=tuple((9*v)%24 for v in (color,weak,cubic))
        residues=tuple(k for k in range(4) if (6*k+9*color)%24==0)
        if len(residues)!=1:
            return 1
        counts[(cubic==0,residues[0])]+=1
        buckets[phases].add(cubic)
        if (q,u,d,l,e,n)==(1,1,1,1,1,1) and (cubic,residues)!=(16,(2,)):
            print("FAIL full triplet dictionary",cubic,residues)
            return 1
    ambiguous=sum(0 in values and len(values)>1 for values in buckets.values())
    print("DECISIVE: number of cubic-free dictionaries",sum(counts[True,k] for k in range(4)))
    print("DECISIVE: cubic-free counts at counterterm residues zero through three",*[counts[True,k] for k in range(4)])
    print("DECISIVE: determinant phase triples admitting both zero and nonzero cubic anomaly",ambiguous)
    return 0


if __name__=="__main__":
    sys.exit(main())
