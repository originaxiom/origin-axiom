"""M84: what is at a turning place (EXPECT_M84).  Whole numbers and fractions, standard library only.
python3 turning_place.py [--control]     the control takes a sign that the turn does not keep
"""
import sys
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

CONTROL = "--control" in sys.argv[1:]
H = F(1, 2)
SIGNS = [(1, 0), (0, 1), (1, 1)]                  # exponents: the sign of (m, n) is (-1)^(p m + q n)


def signs_and_places(B):
    """every N with N N = -1 and entries up to B"""
    seen, bad = 0, 0
    pattern = Counter()
    for a in range(-B, B+1):
        for b in range(-B, B+1):
            if b == 0 or (a*a+1) % b:
                continue
            c = -(a*a+1)//b
            if abs(c) > B:
                continue
            seen += 1
            N = lambda v: (a*v[0]+b*v[1], c*v[0]-a*v[1])
            on = lambda s, v: (s[0]*v[0]+s[1]*v[1]) % 2
            kept = [s for s in SIGNS if all(on(s, N(v)) == on(s, v) for v in ((1, 0), (0, 1)))]
            places = [(F(p, 2), F(q, 2)) for p, q in product((0, 1), repeat=2)]
            move = lambda x: tuple(t % 1 for t in N(x))
            stay = [x for x in places if move(x) == x]
            bad += len(kept) != 1 or len(stay) != 2
            if len(kept) != 1:
                continue
            s = kept[0]
            # the half turn about x is the one about 0 with a shift by 2x; the quarter turn about x with one by x - N x
            half = {x: on(s, tuple(int(2*t) for t in x)) for x in places}
            quarter = [on(s, tuple(int(p-q) for p, q in zip(x, N(x)))) for x in stay]
            pattern[(tuple(half[x] for x in stay), tuple(half[x] for x in places if x not in stay), tuple(sorted(quarter)))] += 1
    return seen, bad, pattern


# the flat space: g (x, y, t) = (-y, x, -t), and shifts by whole steps; the sign (1, 1) is the one that g keeps
def turn(n, v):
    for _ in range(n % 4):
        v = (-v[1], v[0], -v[2])
    return v


def matrix(n):
    cols = [turn(n, tuple(int(i == j) for i in range(3))) for j in range(3)]
    return [[cols[j][i] for j in range(3)] for i in range(3)]


def minors(m, p):
    det = lambda q: {0: lambda: 1, 1: lambda: q[0][0], 2: lambda: q[0][0]*q[1][1]-q[0][1]*q[1][0],
                     3: lambda: sum(q[0][i]*(q[1][(i+1) % 3]*q[2][(i+2) % 3]-q[1][(i+2) % 3]*q[2][(i+1) % 3]) for i in range(3))}[p]()
    return sum(det([[m[i][j] for j in c] for i in c]) for c in combinations(range(3), p))


def waves(k, parity, label):
    """how many waves over the four vectors that k is turned into; g with no factor of its own on the letters"""
    orbit = {turn(n, k) for n in range(4)}
    tot = 0
    for n in range(4):
        m = matrix(n)
        fixed = sum(turn(n, q) == q for q in orbit)
        t = sum(minors(m, p) for p in range(4) if p % 2 == parity)
        tot += fixed*t*(sum(m[i][i] for i in range(3)) if label else 1)
    assert tot % 4 == 0
    return tot//4


def count(sign, label, B):
    """even less odd, over all levels; k is a whole vector, or one with halves along the records if they carry the sign"""
    s = [F(x, 2) for x in sign]
    net, uneven = 0, 0
    done = set()
    r = range(-B, B+1)
    for i, j, t in product(r, r, r):
        k = (i+s[0], j+s[1], F(t))
        if k in done:
            continue
        done |= {turn(n, k) for n in range(4)}
        d = waves(k, 0, label)-waves(k, 1, label)
        net += d
        uneven += d != 0 and any(k)
    return net, uneven


def main():
    seen, bad, pattern = signs_and_places(30)
    print(f"turns N with N N = -1, entries up to 30: {seen}; not (one sign kept, two places kept): {bad}")
    for (stay, go, q), n in pattern.items():
        print(f"  {n} of them: the sign at the two places kept {stay}, at the two exchanged {go}; the turn itself at the two kept {q}")
    B = 5
    kept = (1, 0) if CONTROL else (1, 1)
    if CONTROL:
        k = (H, F(0), F(0))
        ok = all((a-b).denominator == 1 for a, b in zip(turn(1, k), k))
        print("a sign that the turn does not keep: does the turn carry its waves to waves of the same sign?", ok)
        return 0 if ok else 1
    # two turning places, t = 0 and t = 1/2, so that each count is twice that of one
    plain0, u0 = count((0, 0), False, B)
    plain1, u1 = count(kept, False, B)
    dir0, u2 = count((0, 0), True, B)
    dir1, u3 = count(kept, True, B)
    print("net count at one turning place (even less odd; levels away from nought that are uneven:", u0+u1+u2+u3, ")")
    print("  no label:       letters without the sign", F(plain0, 2), "  with it", F(plain1, 2))
    print("  a direction:    letters without the sign", F(dir0, 2), "  with it", F(dir1, 2))
    # any sign but none: the two that are exchanged have no trace; what is left is the kept one, put on top of the letter's own
    print("  any sign but none, the two exchanged add nothing: without the sign", F(plain1, 2), "  with it", F(plain0, 2))
    good = (bad == 0 and list(pattern) == [((0, 0), (1, 1), (0, 1))] and u0+u1+u2+u3 == 0
            and (plain0, plain1, dir0, dir1) == (2, 0, -2, 0))
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
