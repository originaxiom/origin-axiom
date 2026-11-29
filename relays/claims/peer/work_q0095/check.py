"""Inversion on the shortest order-thirty monodromy cycles."""
from math import gcd
from itertools import product
import sys
points={(a,b) for a,b in product(range(30),repeat=2) if gcd(a,b,30)==1}
def m(p):
    a,b=p
    return ((2*a+b)%30,(a+b)%30)
short=[]
while points:
    start=next(iter(points))
    orbit={start}
    v=m(start)
    while v!=start:
        orbit.add(v);v=m(v)
    points-=orbit
    if len(orbit)==12:short.append(frozenset(orbit))
partner=[]
for orb in short:
    inv=frozenset(((-a)%30,(-b)%30) for a,b in orb)
    partner.append(short.index(inv))
if '--same-orbit' in sys.argv:partner=list(range(len(short)))
if len(short)!=8 or any(i==j or partner[j]!=i for i,j in enumerate(partner)):
    print("FAIL inversion does not pair the short cycles");sys.exit(1)
print("DECISIVE: on 96 short points inversion exchanges four pairs of cycles without fixed cycles")
# -I requires exponent 2 mod 4 on the nonzero mod-3 component (M²=-I)
# but odd exponent on the short mod-5 component (M=-I on its eigenline).
print("DECISIVE: incompatibility of even and odd exponents excludes an internal inversion in any short cycle")
