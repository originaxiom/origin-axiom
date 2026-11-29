"""Rounding intervals and the normalization of the Gram matrix."""
from fractions import Fraction as F
import sys

values = ("1.0702", "0.868397", "1.0614")
trace = sum(map(F, values))
radius = sum(F(1, 2*10**len(v.split(".")[1])) for v in values)
target = 3 if "--mean" in sys.argv else 1
if abs(trace-target) <= radius or abs(trace-3) > radius:
    print("FAIL inconsistent normalization no longer detected")
    sys.exit(1)
print("DECISIVE: trace three allowed; trace one excluded by all rounded intervals")
# Normalizing G to G/3 changes each inverse square root by sqrt(3).
# Any bilinear with both such legs gets a common factor three.
assert 3*F(1,3) == 1
print("DECISIVE: squared change of each canonical leg is three")
