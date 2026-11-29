"""Exact order-30 points partitioned by their least monodromy period."""
from collections import Counter
from itertools import product
from math import gcd
import sys

def move(v):
    x,y = v
    return (2*x+y)%30,(x+y)%30
points = {v for v in product(range(30),repeat=2) if gcd(*v,30)==1}
periods = Counter()
for v in points:
    w = move(v)
    period = 1
    while w != v:
        w = move(w)
        period += 1
    periods[period] += 1
    x,y = v
    # M mod 5 has repeated eigenvalue -1. Its eigenline is 3x+y=0.
    if (period==12) != ((3*x+y)%5==0):
        sys.exit("FAIL mod-five criterion")
expected = {12:96,60:480} if "--all-short" not in sys.argv else {12:576}
if dict(periods)!=expected:
    print("FAIL full-period distribution");sys.exit(1)
print("DECISIVE: 96 shortest points in eight 12-cycles, 480 other points in eight 60-cycles")
print("DECISIVE: period twelve iff reduction belongs to the negative-unit eigenline mod five")
