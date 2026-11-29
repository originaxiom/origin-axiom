"""The unlabelled primitive cusp set has three sheets already at modulus 27."""
from collections import Counter
from itertools import product
import sys

def f(p):
    x,y,z=p
    return x*x+y*y+z*z-x*y*z
n=27
primitive={v for v in product(range(0,n,3),repeat=3) if any(x%9 for x in v) and f(v)%n==0}
def eta(v):
    return f(v)//n%3
assert Counter(map(eta,primitive))=={0:72,1:72,2:72}
seed=(3,3,3)
orbit=[seed];seen={seed}
for x,y,z in orbit:
    for w in ((x,z,(x*z-y)%n),(z,y,(y*z-x)%n)):
        if w not in seen:
            seen.add(w);orbit.append(w)
assert seen=={v for v in primitive if eta(v)==0}
witness=(3,3,12)
target=seen if "--fixed-sheet" in sys.argv else primitive
if witness not in target or witness in seen:
    print("FAIL target no longer contains the counterexample");sys.exit(1)
print("DECISIVE: 216 primitive solutions on 3 sheets of 72; seed orbit exactly sheet zero")
print("DECISIVE: 3 3 12 lies in stated primitive set but has invariant next digit two")
v=(3,3,30)
assert f(v)%81==0 and f(v)//81%3==2 and f(seed)==0
# At either level a change of representative by n changes F by a multiple
# of 3n because every partial derivative vanishes modulo 3 on this cusp.
print("DECISIVE: at the first lifting step modulus 81, 3 3 30 also has next digit two")
