#!/usr/bin/env python3
"""M54: small counts for EXPECT.md. Exact. python3 count.py"""
import itertools
from math import comb
from fractions import Fraction
# the smallest knot of SU(5): the letters fall into 2 + 1 + 1 + 1 of an SU(2); a doublet has one wave, a singlet none
def knot(k): return comb(3, k - 1) if k >= 1 else 0
def cube(k): h = (1, 1, 1, 1, -4); return Fraction(sum(sum(h[i] for i in s) ** 3 for s in itertools.combinations(range(5), k)), sum(x ** 3 for x in h))
print("k letters: waves in the smallest knot, sum of cubes:", {k: (knot(k), int(cube(k))) for k in range(6)}, "; alike in odd and even:", all((knot(k) - cube(k)) % 2 == 0 for k in range(6)))
one = sum(knot(k) for k in (0, 2, 4)); print("one family: %d waves; three with a direction: %d; a loop on which r of the three directions change sign: %s" % (one, 3 * one, {r: one * r for r in range(4)}))
# the arrow: at a special point it is x or -x, of degree 1 or -1. A wave sits there with the hand of that sign, and T leaves it just if (its own sign) x (T on what is beside) is right
for beside, dim, t in (("nothing beside", 1, 1), ("a direction beside", 3, -1)):
    print("%s: kept at the point of degree +1: %d, at the point of degree -1: %d (of the other hand); net %d" % (beside, dim if t == 1 else 0, dim if t == -1 else 0, dim * t))
