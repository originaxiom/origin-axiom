"""Three small counts behind SITTING_BACK.md. Exact, no data, a second or two."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from math import comb

# 1. A family: which part of it adds up by itself? (left-handed; colour, weak, charge, charge in sixths)
P = {"Q": (3, 2, 1), "u": (-3, 1, -4), "d": (-3, 1, 2), "L": (1, 2, -3), "e": (1, 1, 6)}
def adds_up(names):
    dim = lambda n: abs(P[n][0]) * P[n][1]
    ccc = sum((1 if P[n][0] == 3 else -1) * P[n][1] for n in names if abs(P[n][0]) == 3)
    ccy = sum(P[n][1] * P[n][2] for n in names if abs(P[n][0]) == 3)
    wwy = sum(abs(P[n][0]) * P[n][2] for n in names if P[n][1] == 2)
    yyy = sum(dim(n) * P[n][2] ** 3 for n in names)
    ggy = sum(dim(n) * P[n][2] for n in names)
    odd = sum(abs(P[n][0]) for n in names if P[n][1] == 2) % 2
    return not any((ccc, ccy, wwy, yyy, ggy, odd))
whole = [c for r in range(1, 6) for c in combinations(P, r) if adds_up(c)]
print("1. parts of one family that add up by themselves:", whole)
assert whole == [("Q", "u", "d", "L", "e")]

# 2. Charges in four dimensions that cancel together and never in pairs: the least number
def least(nmax, top):
    for n in range(1, nmax + 1):
        s = [c for c in combinations_with_replacement([x for x in range(-top, top + 1) if x], n)
             if sum(c) == 0 and sum(x ** 3 for x in c) == 0 and not any(-x in c for x in c)]
        if s:
            return n, min(s, key=lambda c: max(map(abs, c)))
print("2. fewest charges that cancel together and never in pairs:", least(5, 10))
assert least(5, 10)[0] == 5

# 3. The letters parted in a and b, and the charge that parts them forgotten: what of a family still finds no partner?
def left(N, k, families):
    a, b, R = N - k, k, {}
    lab = lambda p, n: 0 if p in (0, n) else p
    for p in range(a + 1):
        for q in range(b + 1):
            if (p + q) % 2:
                R[lab(p, a), lab(q, b)] = R.get((lab(p, a), lab(q, b)), 0) + 1
    rest = 0
    for (p, q), m in R.items():
        d = comb(a, p) * comb(b, q); c = (a - p if p else 0, b - q if q else 0)
        if c == (p, q):                                     # its own opposite: pairs with itself, or only two by two
            sign = (-1) ** ((p if p else 0) + (q if q else 0))
            rest += d * ((m * families) % 2) if sign < 0 else 0
        else:
            rest += d * max(0, m - R.get(c, 0)) * families
    return rest
print("3. states without a partner, for one, two and three families")
for N in (5, 7):
    for k in range(N // 2 + 1):
        print("   %d letters parted %d + %d: %s of %d a family" % (N, N - k, k, [left(N, k, f) for f in (1, 2, 3)], 2 ** (N - 1)))
assert [left(5, k, 1) for k in (1, 2)] == [0, 14]
