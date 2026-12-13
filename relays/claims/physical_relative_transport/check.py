"""Finite producer controls for the relative transporter proof."""
from itertools import product
import sys

I = (1, 0, 0, 1)
A = (1, 5, 0, 1)
B = (1, 0, 5, 1)


def check(ok, msg):
    if not ok:
        sys.exit("FAIL: " + msg)


def mul(x, y, m=125):
    a, b, c, d = x
    e, f, g, h = y
    return ((a*e+b*g) % m, (a*f+b*h) % m, (c*e+d*g) % m, (c*f+d*h) % m)


def inv(x):
    a, b, c, d = x
    return (d, -b, -c, a)


def conj(g, x, m=125):
    return mul(mul(g, x, m), inv(g), m)


def move(g, q):
    return frozenset(conj(g, x) for x in q)


def base():
    group = [x for x in product(range(5), repeat=4)
             if (x[0]*x[3]-x[1]*x[2]) % 5 == 1]
    subs = set()
    for g in group:
        powers = [I]
        for _ in range(5):
            powers.append(mul(g, powers[-1], 5))
        if powers[-1] == I and g != I:
            subs.add(frozenset(powers))
    check(len(group) == 120 and len(subs) == 6, "base census")
    for s in subs:
        check(any(frozenset(conj(g, h, 5) for h in s) != s for g in group),
              "normal order-five subgroup")


def main():
    check(sys.argv[1:] in ([], ["--reverse-product"]), "unknown argument")
    base()
    t, = [v for v in range(2, 125, 5) if (v*v+1) % 125 == 0]
    i, j = (t, 0, 0, -t), (0, 1, -1, 0)
    k = mul(i, j)
    o = frozenset(tuple(s*v % 125 for v in x) for x in (i, j, k) for s in (-1, 1))
    w = tuple(sum(row)*63 % 125 for row in zip(I, i, j, k))
    check(mul(w, inv(w)) == I and move(w, o) == o and conj(w, i) == mul(I, j),
          "normalizer cycle")
    lifts = {}
    for a, b, c in product(range(1, 125, 5), range(0, 125, 5), range(0, 125, 5)):
        g = (a, b, c, (1+b*c)*pow(a, -1, 125) % 125)
        lifts[move(g, o)] = g
    check(len(lifts) == 15625, "kernel collision")

    def transport(x, y):
        return mul(lifts[y], inv(lifts[x]))

    def apply(x, y, z):
        return move(transport(x, y), z)

    ab, ba = mul(A, B), mul(B, A)
    check(mul(ab, inv(ba)) == (26, 0, 0, 101), "commutator")
    check(all((x-y) % 25 == 0 for x, y in zip(ab, ba)), "coarse order")
    a, b = move(A, o), move(B, o)
    actual = apply(o, b, a) if sys.argv[1:] else apply(o, a, b)
    check(actual == move(ab, o) and actual != move(ba, o), "reversed relative action")

    for x in lifts:
        copy = apply(o, x, o)
        reset = apply(copy, o, x)
        recovered = apply(o, copy, reset)
        blank = apply(recovered, o, copy)
        check((copy, reset, recovered, blank) == (x, o, x, o), "copy and undo")
        y = move(A, x)
        z = move(B, y)
        check(transport(x, y) == A and transport(y, z) == B and
              mul(transport(y, z), transport(x, y)) == transport(x, z), "composition")
        for g in (w, B):
            check(transport(move(g, x), move(g, y)) == conj(g, transport(x, y)),
                  "common rebasing")
    print("DECISIVE: mod 5 order-five subgroups=6 normal=0")
    print("DECISIVE: mod 125 distinct children over one mod 5 support=15625")
    print("DECISIVE: composition, rebasing, copy, reset, recovery and undo=15625/15625")
    print("DECISIVE: order invisible at 25, commutator at 125=diag(26,101)")


if __name__ == "__main__":
    main()
