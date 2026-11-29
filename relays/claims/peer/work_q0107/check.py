"""Lifting in the corrected scaled Markoff coordinates on arbitrary unit sheets."""
from itertools import product
import sys
def moves(v,n,pow12):
    a,b,c=v
    p,q=b,c
    x,z=a,c
    for _ in range(pow12):
        p,q=q,(3*a*q-p)%n
        x,z=z,(3*b*z-x)%n
    return ((a,p,q),(x,b,z))
for n in (27,81):
    delta=n//3
    exponent=12*(n//27)
    for a,b,c in product((1,2,4,5,7,8),repeat=3):
        l,r=moves((a,b,c),n,exponent)
        expect_l=(a,(b+delta*a*c)%n,(c-delta*a*b)%n)
        expect_r=((a+delta*b*c)%n,b,(c-delta*a*b)%n)
        if '--dependent' in sys.argv:r=l
        if l!=expect_l or r!=expect_r:
            print("FAIL translated digit directions");sys.exit(1)
        assert ((a*c)*(b*c))%3!=0
    print("DECISIVE: independent top-digit translations for all tested unit triples modulo",n)
# The shear mod 27 is I+9aJ for L, with J(b,c)=(c,-b).
# Cubing I+3^s B gives I+3^(s+1) B mod 3^(s+2), s>=2.
# Thus these vectors remain a basis of the two-dimensional tangent
# kernel for all lifts of unit points, and preserve any fixed sheet value.
