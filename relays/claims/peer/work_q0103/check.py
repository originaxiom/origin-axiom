"""Lift the exceptional LR fixed line from F_5 to Z/25, retaining projective scale."""
from itertools import product
import sys
def fixed(p,n):
    x,y=p
    a,b=2*x+y,x+y
    return (x*b-y*a)%n==0
def lines(n):
    return [(1,t) for t in range(n)]+[(t,1) for t in range(0,n,5)]
base=[v for v in lines(5) if fixed(v,5)]
assert base==[(1,2)]
mod=5 if '--field-only' in sys.argv else 25
lifts=[v for v in lines(mod) if fixed(v,mod)]
if lifts:
    print("FAIL lifted fixed-line exclusion",lifts);sys.exit(1)
print("DECISIVE: LR fixes exactly [1:2] mod five and no primitive projective line mod 25")
print("DECISIVE: t=2+5u gives t²+t-1 congruent to five mod 25; no line at any higher power")
