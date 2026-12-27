"""What the argument says of the three strengths, in letters (EXPECT_ONE_SENTENCE).
Exact, standard library only; no measured number.  python3 one_sentence.py [--control]

Three ticks: the flat space with the turns a, b (each a half turn with a shift by a half along its axis),
and T, x to -x.  Shifts by whole steps are a a, b b, c c, so a sign on the records is +1 on them.
For each wave vector k (whole numbers; the lengths only say how heavy it is) the waves e(kx) times a form times
a label, over all k with turned signs, are counted for each of the four signs."""
import sys
from fractions import Fraction as F
from itertools import combinations, product

CONTROL = "--control" in sys.argv[1:]
H = F(1, 2)


def mul(g, h):                       # g after h; x -> r x + s, r a diagonal of signs
    return (tuple(p*q for p, q in zip(g[0], h[0])), tuple(p*t+s for p, t, s in zip(g[0], h[1], g[1])))


E = ((1, 1, 1), (F(0),)*3)
A, B = ((1, -1, -1), (H, H, F(0))), ((-1, 1, -1), (F(0), H, H))
T = ((-1, -1, -1), (F(0),)*3)
C = mul(A, B)
TURNS = [(E, 0, 0, 1), (A, 1, 0, 1), (B, 0, 1, 1), (C, 1, 1, 1)]
GROUP = TURNS + [(mul(g, T), i, j, -1) for g, i, j, _ in TURNS]
SIGNS = list(product((1, -1), repeat=2))


def check_group():
    whole = lambda s: all(x.denominator == 1 for x in s)
    for g in (A, B, C):
        s = mul(g, g)
        assert s[0] == (1, 1, 1) and whole(s[1]) and any(s[1])       # a shift, and never nothing: no axis
        c = mul(mul(T, g), T)
        assert c[0] == g[0] and whole(tuple(x-y for x, y in zip(c[1], g[1])))
    cen = {tuple(F(p, 2) for p in t) for t in product((0, 1), repeat=3)}   # the places that a turn x -> t - x keeps
    n = 0
    while cen:
        z = cen.pop()
        n += 1
        for g, *_ in TURNS:
            cen.discard(tuple((r*x+s) % 1 for r, x, s in zip(g[0], z, g[1])))
    return n


def e(q):                            # e(q) for q a multiple of 1/2
    return 1 if (2*q) % 2 == 0 else -1


def forms(r, parity):
    """trace of a diagonal turn on the forms of odd (1) or even (0) degree; None: functions only"""
    if parity is None:
        return 1
    t = 0
    for p in range(4):
        if p % 2 == parity:
            for c in combinations(range(3), p):
                m = 1
                for i in c:
                    m *= r[i]
                t += m
    return t


def label(g, i, j, det, how, sign):
    r = g[0]
    if how == "direction":
        return sum(r)                # line 10 as it stands; T takes it over
    if how == "signs":               # its plainer reading: any sign on the records but none; T takes them over
        return det*sum((u**i)*(v**j) for u, v in SIGNS if (u, v) != (1, 1))
    return 1


def count(k, sign, parity, how):
    """how many waves at |k|, invariant under all, with the sign (u, v) on the records"""
    orbit = {tuple(s*x for s, x in zip(g[0][0], k)) for g in GROUP}
    tot = 0
    for g, i, j, det in GROUP:
        r, s = g
        tr = sum(e(sum(x*y for x, y in zip(q, s))) for q in orbit if tuple(a*b for a, b in zip(r, q)) == q)
        if tr:
            tot += (sign[0]**i)*(sign[1]**j)*tr*forms(r, parity)*label(g, i, j, det, how, sign)
    assert tot % 8 == 0
    return tot//8


def spectrum(N, parity, how):
    bad = 0
    for k in product(range(N+1), repeat=3):
        if any(k):
            bad += len({count(k, s, parity, how) for s in SIGNS}) > 1
    return bad, [count((0, 0, 0), s, parity, how) for s in SIGNS]


def shares():
    """index of each part, as (1, 2, 3); the sign sits on the two letters of the doublet"""
    def ind(c, w, y):                # colours, weak dimension, hypercharge; one hand
        t = lambda n: {1: F(0), 2: H, 3: H}[n]
        return (F(3, 5)*c*w*y*y, c*t(w), w*t(c))
    add = lambda *v: tuple(map(sum, zip(*v)))
    five = {1: ind(3, 1, F(1, 3)), -1: ind(1, 2, F(-1, 2))}
    ten = {1: add(ind(3, 1, F(-2, 3)), ind(1, 1, F(1))), -1: ind(3, 2, F(1, 6))}
    force = {1: (F(0), F(2), F(3)), -1: add(ind(3, 2, F(-5, 6)), ind(3, 2, F(5, 6)))}
    for f, whole in ((five, H), (ten, 3*H), (force, F(5))):
        assert add(f[1], f[-1]) == (whole,)*3
    d = lambda v: (v[0]-v[1], v[1]-v[2])
    m = d(add(five[-1], ten[-1]))
    light = tuple(F(-11, 3)*x for x in force[1])                    # the force's own light waves
    dbl = tuple(F(1, 3)*x for x in ind(1, 2, H))                    # one light complex doublet
    r = lambda v: d(v)[1]/d(v)[0]
    return d(force[-1]), d(force[1]), m, r(light), r(add(light, dbl))


def main():
    N = 12
    f1, f0, m, r, rd = shares()
    print("special places on three ticks:", check_group())
    print("differences (1 less 2, 2 less 3): the force with the sign", *map(str, f1), " without", *map(str, f0),
          " matter with the sign", *map(str, m))
    print("r from the force alone:", r, "  with one doublet beside:", rd)
    ok = r == H and rd == F(115, 218) and m == (F(-8, 5), F(1)) and f1 == (2, 1)
    for how in ("direction", "signs"):
        for parity in ((None,) if CONTROL else (1, 0)):
            bad, zero = spectrum(N, parity, how if parity is not None else "one")
            name = {1: "one hand", 0: "the other", None: "functions, as the force has"}[parity]
            print(f"label by {how}, {name}: levels {(N+1)**3-1}, not alike for the four signs {bad}; at nought {zero}")
            ok &= bad == 0 and zero == ([3]*4 if parity == 1 else [0]*4)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
