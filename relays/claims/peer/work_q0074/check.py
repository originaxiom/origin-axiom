"""Exact Ad(2T) shell equivalence from the order of t^3."""
from collections import defaultdict
from math import gcd
import sys
jset = [j for j in range(1,15) if j%5]
# |exp(2 pi i * m/n)-1| is strictly increasing for m/n in [0,1/2].
# Folding the reduced angle gives a complete exact ordering.
def shell(j, period):
    a=j%period
    return min(a,period-a)
period=30//gcd(30,3 if "--unsquared-angle" not in sys.argv else 1)
groups=defaultdict(list)
for j in jset:
    groups[shell(j,period)].append(j)
if list(sorted(groups.values())) != [[1,9,11],[2,8,12],[3,7,13],[4,6,14]]:
    print("FAIL chord classes");sys.exit(1)
print("DECISIVE: four ascending Ad(2T) chord shells, counts three each")
# Outside the twelve primitive five-part chords identify the degeneracy,
# including the fixed point at j=15.
assert [j for j in range(16) if shell(j,period)==0]==[0,10]
assert [j for j in range(16) if shell(j,period)==5]==[5,15]
print("DECISIVE: remaining chords 0 and 10 vanish; 5 and 15 attain modulus two")
