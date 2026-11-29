"""Mapping-torus cyclic-five control from the monodromy cokernel."""
from sympy import Matrix,eye
from math import gcd
import sys
m=Matrix([[2,1],[1,1]])
a=m**5-eye(2)
d1=gcd(*map(int,a))
d2=abs(int(a.det()))//d1
assert (d1,d2)==(11,11)
action = eye(2) if '--fixed' in sys.argv else m
roots = [t for t in range(11) if (action - t*eye(2)).det() % 11 == 0]
if roots != [5,9] or any(pow(t,5,11) != 1 for t in roots):
    print("FAIL deck spectrum on eleven-torsion", roots)
    sys.exit(1)
print("DECISIVE: cyclic five-cover torsion has Smith factors 11 and 11")
print("DECISIVE: deck generator acts with eigenlines 5 and 9 mod eleven; no nonzero fixed torsion")
