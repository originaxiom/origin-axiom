"""After sm3's M44: can the changes of the letters stand in any number of further dimensions, and what stands on the tick's axis in each version? (SM seat.) Fractions and roots of one only. No value is compared with a measured one. python3 after_m44.py"""
import itertools
from fractions import Fraction as F
from math import comb, factorial
import sympy as sp
# 1. sums of powers of the charges, for whole-number charges of the five that add up to nothing. In D further dimensions the parts of degree D/2 + 1, D/2 - 1, ... have each to be nothing
Q = [(1, 2, -3, 0, 0), (3, -1, -1, -1, 0), (1, 1, 1, 1, -4), (2, 5, -4, -4, 1)]
half = lambda par: [c for m in range(par, 6, 2) for c in itertools.combinations(range(5), m)]
def power(states, k): return tuple(sum(F(v) ** k if k else F(1) for v in st) for st in states)
place = lambda par: [[sum(q[i] for i in c) for c in half(par)] for q in Q]; letter = lambda par: [[sum(q[i] for i in c) - q[a] for c in half(par) for a in range(5)] for q in Q]
def stands(parts, D): return all(all(sum(n * p for n, p in zip([m for m, _ in parts], col)) == 0 for col in zip(*[power(s, k) for _, s in parts])) for k in range(D // 2 + 1, -1, -2))
dims = range(2, 41, 2)
for par, name in ((0, "even"), (1, "odd")): print("1. the %s half, whole. Changes of the places (three of each) stand in D =" % name, [D for D in dims if stands([(3, place(par))], D)], "| of the letters:", [D for D in dims if stands([(1, letter(par))], D)], "| both, one hand:", [D for D in dims if stands([(3, place(par)), (1, letter(par))], D)], "| both, opposite hands:", [D for D in dims if stands([(3, place(par)), (-1, letter(par))], D)])
# 2. parts of the changes of the letters by their SU(5) pieces: anomaly in units of the five's
A = lambda reps: sum(sp.Integer(n) * a for n, a in reps); cube = lambda st, q: sum(F(v) ** 3 for v in st); five = lambda q: cube(q, q); q = Q[0]
ten = [q[i] + q[j] for i, j in itertools.combinations(range(5), 2)]; fbar = [-v for v in q]; sym = [-(q[i] + q[j]) for i, j in itertools.combinations_with_replacement(range(5), 2)]; prod = [u - v for u in ten for v in q]
pieces = {"5bar": cube(fbar, q), "5": five(q), "the 45 beside it": cube(prod, q) - five(q), "10bar": -cube(ten, q), "15bar": cube(sym, q)}; pieces = {k: int(v / five(q)) for k, v in pieces.items()}; none = [c for n in range(1, 6) for c in itertools.combinations(pieces, n) if sum(pieces[k] for k in c) == 0]
print("2. the pieces of the even half's 80 and their anomalies:", pieces, "| sum", sum(pieces.values()), "| parts without one:", none)
# 3. the tick with an axis of order three: net waves of the forms with a direction in the version in which T is e(j/3) times itself. T at a special point is a sixth of a turn with a mirror across; only its odd powers count, each with the trace of T on the directions
w = sp.exp(2 * sp.pi * sp.I / 3); tr = lambda k: 2 * sp.cos(sp.pi * k / 3) - 1
print("3. waves on the tick's axis, version by version: a direction", [sp.simplify(sp.expand_complex(sum(w ** (j * k) * tr(k) for k in (1, 3, 5)) / 3)) for j in range(3)], "| plain forms", [sp.simplify(sp.expand_complex(sum(w ** (j * k) for k in (1, 3, 5)) / 3)) for j in range(3)], "| and the same on three ticks, which is the tick done three times: a direction", tr(3), ", plain forms 1")
