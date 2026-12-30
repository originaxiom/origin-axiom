#!/usr/bin/env python3
"""M207, after the cold reading of A203's draft: two of its points made again (its programs were not opened).
(1) Doubling: the table's walls x = 0, x = 1, |z - 1/2| = 1/2 and the exchange mirror x = 1/2, doubled: are they mirrors of the whole-number moves?
    A mirror a |z|^2 - b x + c = 0 (whole a, b, c without common part) is one if b^2 - 4 a c is 1, or 4 with b even.
(2) A neighbour of a rhythm: the ratio r/s a little beside; how far is it after one round, and on which side? Going toward the beginning.
    Expected: times det H and growth squared."""
from fractions import Fraction
from math import gcd, sqrt
def mirror(a, b, c):
    g = gcd(gcd(a, b), c); a, b, c = a//g, b//g, c//g; D = b*b - 4*a*c; return D == 1 or (D == 4 and b % 2 == 0)
walls = {"x = 0": (0, 1, 0), "x = 1": (0, 1, 1), "|z - 1/2| = 1/2": (1, 1, 0), "x = 1/2": (0, 2, 1)}
print("(1) doubled walls that are whole-number mirrors:", {k: mirror(a, 2*b, 4*c) for k, (a, b, c) in walls.items()})      # w = 2 z: a |w|^2/4 - b w_x/2 + c = 0
def mul(A, B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))
T = {"L": ((1, 1), (0, 1)), "F": ((1, 1), (1, 0))}
for w in ("F", "LF", "LLF", "LFF", "LLFLF", "FF"):
    H = ((1, 0), (0, 1))
    for ch in w: H = mul(H, T[ch])
    (a, b), (c, d) = H; det = a*d - b*c; t = a + d; D = t*t - 4*det; u = Fraction((a - d + sqrt(D))/(2*c)).limit_denominator(10**12); e = Fraction(1, 10**7)
    back = lambda x: (d*x - b)/(-c*x + a)                                    # one round toward the beginning undoes H on r/s
    s = sqrt(D); g = (t + s)/2; f = float((back(u + e) - back(u))/e); print("(2)", w.ljust(6), "neighbour times", round(f, 3), "| det times growth squared", round(det*g*g, 3))
