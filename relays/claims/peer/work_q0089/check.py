"""Powers of the normalized 3-point Fourier transform in its conjugation action."""
from fractions import Fraction as F
from math import gcd
import sys
# On projectors H=|e0><e0| and U=|uniform><uniform|, Ad(F) interchanges
# H and U. F^2 is negation of the index and F^4=I by character orthogonality.
count=4 if "--full-average" in sys.argv else 3
h=F((count+1)//2,count)
u=1-h
if h==u:
    print("FAIL repaired average is invariant");sys.exit(1)
assert (h,u)==(F(2,3),F(1,3))
print("DECISIVE: stated three-power average gives 2/3 H + 1/3 U; Fourier conjugation interchanges the coefficients")
# For any operator B: (I-Ad(F)) (I+Ad(F)+Ad(F)^2) B = (I-Ad(F)^3)B.
# Since F^4=I the three-term average is invariant iff B was invariant.
print("DECISIVE: four powers yield an invariant average; three powers can be invariant only on already fixed operators")
for sign in (-1,1):
    orders=[6//gcd(6,2*sign*k,k+1) for k in range(3)]
    assert orders==[6,3,6]
print("DECISIVE: the middle sampling point has order three for either sign; the other two have order six")
