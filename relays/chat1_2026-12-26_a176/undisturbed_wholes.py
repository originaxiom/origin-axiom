#!/usr/bin/env python3
"""W-R1, third step, after the first two runs. While writing it up I saw that E5 and E6 say too much: a list of answers always exists if one piece is there
just once (the answer 'the whole is in that piece' settles all). What holds: no list if the whole IS in a piece that is there three times or more.
So the other reading of 'outcome' as well: a state of the whole, all parts together, that every move leaves as it is (up to a number).
Expected before this run: two parts, one such state; four parts, a whole plane of them, so endlessly many; six, more. If to exchange two parts is a
move as well: two parts one, four none, six one, eight one, ten none, twelve two. Odd numbers of parts: none ever.
Characters of the moves: the 24 rotations of the cube, doubled. Whole numbers."""
from fractions import Fraction as F
from math import comb
# the doubled group by classes: (size, trace on a common point squared where needed) as (size, angle of the half-turn count): use exact traces
import sympy as sp
r2 = sp.sqrt(2)
cl = [(1, 2), (1, -2), (6, 0), (8, 1), (8, -1), (6, r2), (6, -r2), (12, 0)]     # sizes, trace on one part; sixes: half-turns about the axes, quarter-turns, half-turns about edges
sign = [1, 1, 1, 1, 1, -1, -1, -1]                                              # the one other number a state may take up: minus one for quarter-turns and edge half-turns
assert sum(s for s, _ in cl) == 48
def U(n, x):                                                                     # character of the symmetric piece of n parts
    a, b = sp.Integer(1), sp.Integer(x)if isinstance(x, int) else x
    if n == 0: return a
    for _ in range(n - 1): a, b = b, sp.expand(x * b - a)
    return b
def mean(vals): return sp.nsimplify(sp.expand(sum(s * v for (s, _), v in zip(cl, vals)) / sp.Integer(48)))
for n in range(1, 15):
    plain = [sp.expand(sp.Integer(1) * x ** n) for _, x in cl]; sym = [U(n, x) for _, x in cl]
    a, b = mean(plain), mean([p * s for p, s in zip(plain, sign)]); c, d = mean(sym), mean([p * s for p, s in zip(sym, sign)])
    extra = 1 if n == 2 else 0                                                    # two parts: the state that changes its sign when they are exchanged
    print(f"{n:2d} parts: states left by every move, by the number they take up: {a} and {b} | exchange a move as well: {c} and {d}" + (" and the opposite pair, 1" if extra else ""))
