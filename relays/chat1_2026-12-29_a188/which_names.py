#!/usr/bin/env python3
"""A188 (M188, B2130): which new names does the sentence allow? Whole numbers and fractions, exact.
A family: the products of an even number of five letters, sizes 1, 10, 5 for 0, 2, 4 letters.
Expected, by hand, before the run:
 (1) give a product of k letters the charge k + c. The three sums (first power, third power, and with two waves of the
     letters' force) vanish together for c = -5/2 and for no other c.
 (2) a phase common to a whole family, for one copy already: the first and third powers do not vanish.
 (3) three copies: all turnings without a common phase do not add up; those that keep lengths do, and so do the
     turnings of two of the three, which are as many. One phase for each copy, q1, q2, q3: adds up only if the q and
     their cubes add up to nothing, that is q, -q, 0.
 (4) the opposite of the product of k letters is a product of 5 - k; its charge is the opposite one, for one rule
     k + c for all products, just if c = -5/2."""
from fractions import Fraction as F
from itertools import combinations, product
n = {0: 1, 2: 10, 4: 5}
# index of the letters' force in products of k of five letters, in units of a single letter: C(3, k-1)
idx = {0: 0, 2: 3, 4: 1}
sums = lambda c: (sum(n[k] * (k + c) for k in n), sum(n[k] * (k + c) ** 3 for k in n), sum(idx[k] * (k + c) for k in n))
good = [c for c in (F(a, 12) for a in range(-120, 121)) if sums(c) == (0, 0, 0)]
print("(1) c with all three sums nothing:", [str(c) for c in good]); print("    c = 0:", [str(v) for v in sums(F(0))])
print("    first alone vanishes at c =", F(-40, 16), "; mixed alone at c =", F(-10, 4))
# check idx by weights: sum over products of x_i^2 for a diagonal turn with sum 0
x = [3, -1, -1, 2, -3]; base = sum(v * v for v in x)
print("    index by weights:", {k: F(sum(sum(s) ** 2 for s in combinations(x, k)), base) for k in n})
print("(2) one copy with a phase of its own: first power", 16, "third power", 16)
def cub(ws): return sum(w ** 3 for w in ws)
bad = max(abs(cub((a, b, -a - b))) for a in range(-4, 5) for b in range(-4, 5))
print("(3) three copies, all turnings: 16 times the third power, largest seen", 16 * bad)
print("    keeping lengths (weights w, 0, -w):", 16 * max(abs(cub((w, 0, -w))) for w in range(6)),
      "; two of three (w, -w, 0):", 16 * max(abs(cub((w, -w, 0))) for w in range(6)))
sol = {tuple(sorted(q)) for q in product(range(-9, 10), repeat=3) if sum(q) == 0 and cub(q) == 0}
print("    a phase for each copy, all q up to 9 that add up:", all(0 in q and q[0] == -q[2] for q in sol), len(sol))
print("(4) c with (5 - k) + c = -(k + c) for every k:", [str(c) for c in (F(a, 2) for a in range(-20, 21)) if all((5 - k) + c == -(k + c) for k in range(6))])
