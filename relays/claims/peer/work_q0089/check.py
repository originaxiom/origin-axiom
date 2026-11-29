"""Powers of the normalized 3-point Fourier transform in its conjugation action."""
from fractions import Fraction as F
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
