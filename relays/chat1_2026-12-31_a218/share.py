"""A218: the share of near pairs that tell, exactly and by drawing."""
from fractions import Fraction as F
import random
# v equal and least for two of three, c more for the third: 3 * 2^-c / 7 ; the exception v(x^2-y^2) = 2c has share 2^-(2c-2) for c >= 2
s = sum(F(3, 7)/2**c*(1-(F(1, 4**(c-1)) if c > 1 else 0)) for c in range(1, 60)); print("sum:", float(s), "; 39/98 =", float(F(39, 98)))
v2 = lambda n: (n & -n).bit_length()-1 if n else 10**6
def rule(x, y, z): x, y, z = sorted((x, y, z), key=v2); return v2(x) == v2(y) < v2(z) and v2(x*x-y*y)-2*v2(x) != 2*(v2(z)-v2(x))
for seed in (1, 2, 3):
    r = random.Random(seed); N = 1000000; print("drawn:", sum(rule(r.getrandbits(40), r.getrandbits(40), r.getrandbits(40)) for _ in range(N))/N)
