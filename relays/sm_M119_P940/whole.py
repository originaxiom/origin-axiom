"""M119, questions 1 and 2: the count on the whole, in eight dimensions, on spaces where the arrow HAS to vanish somewhere. Exact fractions. No data. python3 whole.py
On a space with two sides the measure keeps its sign just if the count is even. On (projective plane) x N, which is turned over, one field has the phase count(N) / 4 of a whole turn.
A ring here is made of classes that are nothing beyond a power: u on a four-sphere (weight 2), x on a two-sphere, h on a projective space. A bundle is its character, as a polynomial."""
import itertools
import random
from fractions import Fraction as F
random.seed(1190)
class Ring:
    def __init__(s, top, w): s.t, s.w = top, w
    def mul(s, a, b):
        r = {}
        for (m, x), (n, y) in itertools.product(a.items(), b.items()):
            e = tuple(i + j for i, j in zip(m, n))
            if all(i <= t for i, t in zip(e, s.t)): r[e] = r.get(e, 0) + x * y
        return r
    def num(s, v): return {(0,) * len(s.t): F(v)}
    def add(s, *L): r = {}; [r.__setitem__(m, r.get(m, 0) + x) for a in L for m, x in a.items()]; return r
    def adams(s, a, n): return {m: x * F(n) ** sum(i * j for i, j in zip(m, s.w)) for m, x in a.items()}                            # n = -1 is the opposite
    def line(s, c):
        x = {tuple(int(i == j) for j in range(len(c))): F(v) for i, v in enumerate(c) if v}; r, p = s.num(1), s.num(1)
        for n in range(1, 9): p = {m: y / n for m, y in s.mul(p, x).items()}; r = s.add(r, p)
        return r
    def two(s, E): sq, ad = s.mul(E, E), s.adams(E, 2); return {m: x / 2 for m, x in s.add(sq, {m: -x for m, x in ad.items()}).items()}
    def whole(s, a): return a.get(tuple(s.t), F(0))
def cls(R, i, e, v): m = [0] * len(R.t); m[i] = e; return {tuple(m): F(v)}
def lines(R, k, lo=0):
    """k line bundles that add up to nothing, on the classes of weight one"""
    c = [[random.randint(-1, 1) if w == 1 else 0 for w in R.w] for _ in range(k - 1)]; return c + [[-sum(v[i] for v in c) for i in range(len(R.w))]]
def spaces():
    """name, ring, roof, own spin (rank two), arrow (rank three), force (rank five)"""
    r = lambda: random.randint(-2, 2)
    R = Ring((1, 1), (2, 2)); k = r(); yield "8: S4 x S4", R, R.num(1), R.add(R.num(2), cls(R, 0, 1, -k)), R.add(R.num(3), cls(R, 0, 1, -4 * k)), R.add(R.num(5), cls(R, 0, 1, r()), cls(R, 1, 1, r()))
    R = Ring((1, 1, 1), (2, 1, 1)); k = r(); yield "8: S4 x S2 x S2", R, R.num(1), R.add(R.num(2), cls(R, 0, 1, -k)), R.add(R.num(3), cls(R, 0, 1, -4 * k)), R.add(*[R.line(c) for c in lines(R, 5)])
    R = Ring((2, 1, 1), (1, 1, 1)); yield "8: CP2 x S2 x S2", R, R.add(R.num(1), cls(R, 0, 2, F(-1, 8))), R.add(R.num(2), cls(R, 0, 2, F(-3, 4))), R.add(R.num(3), cls(R, 0, 2, -3)), R.add(*[R.line(c) for c in lines(R, 5)])
    R = Ring((3, 1), (1, 1)); yield "8: CP3 x S2", R, R.add(R.num(1), cls(R, 0, 2, F(-1, 6))), R.add(R.num(2), cls(R, 0, 2, -1)), R.add(R.num(3), cls(R, 0, 2, -4)), R.add(*[R.line(c) for c in lines(R, 5)])
    R = Ring((1, 1), (2, 1)); k, m, q = r(), r(), r(); c = lines(R, 3); c[2][1] -= 2 * q; yield "turned: P2 x S4 x S2", R, R.num(1), R.add(R.num(2), cls(R, 0, 1, -k)), R.add(R.num(3), cls(R, 0, 1, -4 * k)), R.add(R.mul(R.add(R.num(2), cls(R, 0, 1, -m)), R.line([0, q])), *[R.line(v) for v in c])
    R = Ring((3,), (1,)); yield "turned: P2 x CP3", R, R.add(R.num(1), cls(R, 0, 2, F(-1, 6))), R.add(R.num(2), cls(R, 0, 2, -1)), R.add(R.num(3), cls(R, 0, 2, -4)), R.add(*[R.line(c) for c in lines(R, 5)])
    R = Ring((2, 1), (1, 1)); yield "turned: P2 x CP2 x S2", R, R.add(R.num(1), cls(R, 0, 2, F(-1, 8))), R.add(R.num(2), cls(R, 0, 2, F(-3, 4))), R.add(R.num(3), cls(R, 0, 2, -3)), R.add(*[R.line(c) for c in lines(R, 5)])
tab = {}
for _ in range(400):
    for name, R, roof, own, arrow, E in spaces():
        five, ten = R.adams(E, -1), R.two(E); parts = {"five-bar alone": five, "ten alone": ten, "one family without the neutral state": R.add(five, ten), "one family with it": R.add(five, ten, R.num(1))}
        for what, M in parts.items():
            for kind, extra in (("forms", R.num(1)), ("with a direction", arrow)):
                n = R.whole(R.mul(R.mul(R.mul(roof, own), extra), M)); assert n.denominator == 1; tab.setdefault((name, what, kind), set()).add(F(n, 2) % 1 if name[0] == "8" else F(n, 4) % 1)
print("the phase of the measure on the whole, as a part of a whole turn (0: nothing is asked), over 400 random fields on each space\n")
print("%-24s %-38s %-16s %s" % ("space", "matter", "forms", "with a direction beside"))
for name in dict.fromkeys(k[0] for k in tab):
    for what in ("five-bar alone", "ten alone", "one family without the neutral state", "one family with it"): print("%-24s %-38s %-16s %s" % (name, what, *[", ".join(map(str, sorted(tab[name, what, kind]))) for kind in ("forms", "with a direction")]))
fam = {k: v for k, v in tab.items() if "family" in k[1]}; print("\nwhole families ask nothing on every space:", all(v == {0} for v in fam.values()), "| and the test can fail: the ten or the five-bar alone fail on", len({k[0] for k, v in tab.items() if "alone" in k[1] and v != {0}}), "of", len({k[0] for k in tab}), "spaces")
# the spin in all seven alone, without the history's own: spaces with two sides that have a spin
alone = {}
for _ in range(400):
    for top in ((3, 1), (1, 1, 1, 1)):
        R = Ring(top, (1,) * len(top)); roof = R.add(R.num(1), cls(R, 0, 2, F(-1, 6))) if top == (3, 1) else R.num(1); E = R.add(*[R.line(c) for c in lines(R, 5)]); alone.setdefault(top, set()).add(R.whole(R.mul(roof, R.add(R.adams(E, -1), R.two(E), R.num(1)))) % 2)
print("the spin in all seven alone, one family: remainders by two on CP3 x S2 and on four two-spheres:", [sorted(map(int, v)) for v in alone.values()])
