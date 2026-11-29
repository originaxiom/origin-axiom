"""Rational exchange of the two class sums under a nonsquare determinant."""
import sys
from itertools import product
from sympy import Matrix, eye, zeros

lines = [(1,t) for t in range(5)] + [(0,1)]
def signed_action(a,b,c,d):
    action=zeros(6)
    for col,(x,y) in enumerate(lines):
        u,v=(a*x+b*y)%5,(c*x+d*y)%5
        scale = u or v
        ray=(u*pow(scale,-1,5)%5,v*pow(scale,-1,5)%5)
        action[lines.index(ray),col] = 1 if scale in (1,4) else -1
    return action

ell=Matrix([[1,1],[0,1]])
conjugates=set()
for a,b,c,d in product(range(5),repeat=4):
    if (a*d-b*c)%5==1:
        g=Matrix([[a,b],[c,d]])
        adj=Matrix([[d,-b],[-c,a]])
        conjugates.add(tuple(int(x)%5 for x in g*ell*adj))
assert len(conjugates)==12
k=sum((signed_action(*m) for m in conjugates),zeros(6))
assert k==k.T and k*k-4*k-16*eye(6)==zeros(6)
scale=4 if "--square" in sys.argv else 2
outer=signed_action(scale,0,0,1)
other=outer*k*outer.T
if other!=4*eye(6)-k or other==k:
    print("FAIL class-sum exchange")
    sys.exit(1)
assert k.trace()==12 and outer.T*outer==eye(6)
print("DECISIVE: nonsquare determinant exchanges the two rationally conjugate three-dimensional eigenspaces")
print("DECISIVE: exchanged central sums add to four times the identity")

# A nearby rational ratio passes even when both energy fractions must
# agree to the printed tolerance. This tests the implication to equality.
from fractions import Fraction

for target in (Fraction(1,4), Fraction(7,23)):
    ratio = target + Fraction(1,10**40)
    energies = (1/(1+ratio), ratio/(1+ratio))
    expected = (1/(1+target), target/(1+target))
    errors = [abs(ratio-target)] + [abs(a-b) for a,b in zip(energies,expected)]
    assert 0 < max(errors) < Fraction(1,10**38)
print("DECISIVE: both ratio-and-fraction tolerance checks admit exact unequal rational values")
