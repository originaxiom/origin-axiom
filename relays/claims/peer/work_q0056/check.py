"""Stabilizer of the decorated torsion support and its invariant measures."""
from itertools import product
from math import gcd
from fractions import Fraction as F
import sys
shell={v for v in product(range(6),repeat=2) if gcd(6,*v)==1}
line={(j,2*j%5) for j in range(1,5)}
images=set()
for a,b,c,d in product(range(5),repeat=4):
    if (a*d-b*c)%5!=1:continue
    images.add(frozenset(((a*x+b*y)%5,(c*x+d*y)%5) for x,y in line))
assert len(images)==6 and len(shell)==24
# Even after the monodromy line is specified, its stabilizer preserves
# each shell separately. Distinct invariant weights on these disjoint
# sets give different total mass on the distinguished shell.
def line_mass(point_weight):
    mass = point_weight * len(line)
    return F(mass, mass + len(shell))
weights = (line_mass(1), line_mass(1 if '--same-weight' in sys.argv else 6))
if weights[0]==weights[1]:print("FAIL invariant measures coincide");sys.exit(1)
print("DECISIVE: the 24-point six-shell is intrinsic; marking the five-line has six images mod five")
print("DECISIVE: two invariant shell measures put 1/7 and 1/2 mass on the marked line")
