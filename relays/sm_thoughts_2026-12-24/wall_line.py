"""THE_WALL_IN_ONE_LINE.md on random cases, exact. python3 wall_line.py"""
import itertools, random
from fractions import Fraction as F
s = lambda x: 0 if x % 1 in (0, F(1, 2)) else 1 if x % 1 < F(1, 2) else -1
Y = {"Q": 1, "u": -4, "d": 2, "e": 6, "L": -3}; M = {"Q": 6, "u": 3, "d": 3, "e": 1, "L": 2}
def bad(n): return any((2 * n["Q"] - n["u"] - n["d"], 2 * n["Q"] - 4 * n["u"] + 2 * n["d"], n["Q"] - n["L"], sum(M[k] * Y[k] * n[k] for k in Y), sum(M[k] * Y[k] ** 3 * n[k] for k in Y)))
assert all(len(set(n)) == 1 for n in itertools.product(range(-2, 3), repeat=5) if not bad(dict(zip(Y, n)))); print("consistent means that the five net numbers are equal (entries to 2)")
net = lambda c, r: {k: sum(g * s(y * r * t) for t, g in c) for k, y in Y.items()}; rnd = random.Random(901); both = 0
for _ in range(20000):
    c = [(F(rnd.randrange(240), 240), rnd.choice((1, -1))) for _ in range(rnd.randint(1, 9))]; a, b = net(c, 1), net(c, 3); assert a["L"] == -b["Q"] and a["e"] == b["d"]
    if not bad(a) and not bad(b): both += 1; assert not any(a.values()) and not any(b.values())
print("20000 random collections of 1 to 9 copies: L(1) = -Q(3) and e(1) = d(3) in all;", both, "consistent on the run and on the run done three times, and nothing stands on any of them")
