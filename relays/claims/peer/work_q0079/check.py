"""Exact dual-cusp shells. A,B are doubled coefficients in the m003 dual basis."""
from collections import Counter
import sys

def norm(a,b):
    return a*a+a*b+b*b  # 12 times norm squared

def shells(parity):
    # norm = (a+b/2)^2 + 3b^2/4, and symmetrically in a.
    # At norm <= 75 every coordinate has absolute value <= 10.
    return Counter(norm(a,b) for a in range(-10,11) for b in range(-10,11)
                   if (a%2,b%2)==parity and norm(a,b)<=75)

p=(0,1)
target=(0,0) if "--unshifted" in sys.argv else (1,1)
a,b=shells(p),shells(target)
if a!=b or min(a)!=1 or a[1]!=2:
    print("FAIL shifted shell isometry");sys.exit(1)
# (-a-b,b) is an integral involution preserving norm and swapping the
# two affine parity classes, hence the shell equality holds at all radii.
assert ((-p[0]-p[1])%2,p[1])==target
print("DECISIVE: exact affine cusp isometry matches all shell norms and multiplicities of both m003 spin characters")
print("DECISIVE: two shortest frequencies per twist, with squared length 1/12")
