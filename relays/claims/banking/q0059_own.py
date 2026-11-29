#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0059: an own check of the card's defined counting, sharing nothing with the
producer's code.
  K the Kawamura parity P_5 = diag(-1, -1, -1, +1, +1) on 10_H = 5 + 5bar: the components each sign keeps.
  E E_8's 240 roots in the even coordinate system; a simple system by a generic linear functional; the highest root and the
    simple root whose mark in it is 5; the Z_5 grading of the 248 by that root's coefficient mod 5 (the 8 Cartan in grade
    0); the grade dimensions; the grade-0 roots forming A_4 x A_4 (40 roots).
The 40 -> 16 filtering of B1253's trilinears and the Frame C side are not recomputed (the card does not give them).
    python3 relays/claims/banking/q0059_own.py                 the decisive run
    python3 relays/claims/banking/q0059_own.py --plant-mark    the failing control: grade by the root whose mark is 3,
                                                               which must not give 48 + 4 x 50
Exit 0 when the values come out as the card states; 1 otherwise."""
import sys
from itertools import combinations, product
from fractions import Fraction
import numpy as np

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-mark"]):
    print("usage: no argument, or --plant-mark"); sys.exit(2)
MARK = 3 if ARGS == ["--plant-mark"] else 5
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got))
    if not good:
        ok = False

P5 = [-1, -1, -1, 1, 1]
keep_plus = sum(1 for s in P5 + P5 if s == 1)
keep_minus = sum(1 for s in P5 + P5 if s == -1)
show("K components of 10_H = 5 + 5bar kept by +P_5 and by -P_5", (keep_plus, keep_minus), (keep_plus, keep_minus) == (4, 6))

roots = []
for i, j in combinations(range(8), 2):
    for si, sj in product((1, -1), repeat=2):
        v = [0] * 8; v[i], v[j] = si, sj; roots.append(tuple(Fraction(x) for x in v))
for signs in product((1, -1), repeat=8):
    if signs.count(-1) % 2 == 0:
        roots.append(tuple(Fraction(s, 2) for s in signs))
f = np.array([1.0, 2.13, 3.71, 5.29, 7.83, 11.17, 13.59, 17.41])
pos = [r for r in roots if float(np.dot(f, [float(x) for x in r])) > 0]
def add(a, b): return tuple(x + y for x, y in zip(a, b))
posset = set(pos)
simple = [r for r in pos if not any(add(a, b) == r for a in pos for b in pos)]
S = np.array([[float(x) for x in r] for r in simple])
def coeffs(r):
    c = np.linalg.solve(S.T, np.array([float(x) for x in r]))
    return np.round(c).astype(int)
height = lambda r: int(coeffs(r).sum())
theta = max(pos, key=height)
marks = coeffs(theta)
node = int(np.where(marks == MARK)[0][0]) if MARK in marks else None
grades = [0] * 5
grade0_roots = 0
for r in roots:
    g = int(coeffs(r)[node]) % 5
    grades[g] += 1
    if g == 0:
        grade0_roots += 1
grades[0] += 8
show("E simple roots; marks of the highest root; grading by the mark-%d node: dimensions of grades 0..4; grade-0 roots"
     % MARK, (len(simple), sorted(marks.tolist()), grades, grade0_roots),
     len(simple) == 8 and grades == [48, 50, 50, 50, 50] and grade0_roots == 40)
sys.exit(0 if ok else 1)
