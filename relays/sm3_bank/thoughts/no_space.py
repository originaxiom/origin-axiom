"""Which closings are no curved space (EXPECT_NO_SPACE).  python3 no_space.py [--control]
The group of the rows 1, n, k as it comes from the history, against the short form found by hand: the number of maps into S4 and S5."""
import sys
from itertools import permutations
import numpy as np

CONTROL = "--control" in sys.argv[1:]


def tables(d):
    P = np.array(list(permutations(range(d))))
    code = P @ (d**np.arange(d))
    find = np.full(code.max()+1, -1)
    find[code] = np.arange(len(P))
    mul = find[(P[:, P] @ (d**np.arange(d)))]          # (a b)(i) = a(b(i))
    one = int(np.where((P == np.arange(d)).all(1))[0][0])
    return mul, one


def power(mul, one, x, n):
    y = np.full_like(x, one)
    for _ in range(n):
        y = mul[y, x]
    return y


def by_history(mul, one, rows):
    g = len(mul)
    a, b = (z.ravel() for z in np.meshgrid(np.arange(g), np.arange(g), indexing="ij"))
    x, y = a, b
    for n in rows*2:
        x, y = y, mul[power(mul, one, y, n), x]
    return int(((x == a) & (y == b)).sum())


def by_hand(mul, one, n, k):
    N, K = n+(0 if CONTROL else 1), k+1
    g = len(mul)
    u, v = (z.ravel() for z in np.meshgrid(np.arange(g), np.arange(g), indexing="ij"))
    z = power(mul, one, u, K)
    ok = mul[z, power(mul, one, v, K)] == one
    u, v, z = u[ok], v[ok], z[ok]
    uv = mul[u, v]
    tot = 0
    for x in range(g):
        X = np.full_like(u, x)
        tot += int(((power(mul, one, X, N) == uv) & (power(mul, one, mul[z, X], N) == uv)).sum())
    return tot


bad = 0
for d in (4, 5):
    mul, one = tables(d)
    out = []
    for n in range(1, 6):
        for k in range(1, 6):
            p, q = by_history(mul, one, [1, n, k]), by_hand(mul, one, n, k)
            bad += p != q
            out.append(p)
    print(f"maps into S{d}, n and k from 1 to 5:", out)
print("cases in which the two forms differ:", bad, "of 50")
sys.exit(1 if bad else 0)
