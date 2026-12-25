"""The hostile reader's own check of the draft's section 2, by a route of its own.

Route. A condition is "the polynomial P_m(x) = sum over states S of hand(S) * (sum of x_i over S)^m is zero on x_1+...+x_N = 0".
P_m is linear in the hands. A polynomial of degree m in N-1 variables is zero iff it is zero on the whole simplex of points
with whole coordinates >= 0 and sum <= m (these points are unisolvent). So no random points are used: the test is exact.
Part 1 solves for ALL hand vectors at once (a kernel), so no order of the axis is left out, however large.
Part 2 goes through the fields themselves, for a bound on the axis. Standard library only."""
import itertools
from fractions import Fraction

P = (1 << 61) - 1            # a prime; ranks mod P are lower bounds for ranks over Q

def states(N):
    return [S for r in range(0, N + 1, 2) for S in itertools.combinations(range(N), r)]

def simplex(n, m):
    if n == 0:
        yield ()
        return
    for a in range(m + 1):
        for rest in simplex(n - 1, m - a):
            yield (a,) + rest

def powers_asked(D):          # gravity's factor has every even degree: D/2+1, D/2-1, ... down to 1 or 0
    return list(range(D // 2 + 1, -1, -2))

def rows(N, m, idx):
    for p in simplex(N - 1, m):
        x = list(p) + [-sum(p)]
        yield [pow(sum(x[i] for i in S), m) if m else 1 for S in idx]

def kernel(N, D, idx):
    """exact kernel over Q by fractions, for small systems"""
    piv = {}
    n = len(idx)
    for m in sorted(powers_asked(D)):
        for r in rows(N, m, idx):
            r = [Fraction(v) for v in r]
            for c, q in piv.items():
                if r[c]:
                    f = r[c]
                    r = [a - f * b for a, b in zip(r, q)]
            c = next((j for j, v in enumerate(r) if v), None)
            if c is None:
                continue
            f = r[c]
            r = [v / f for v in r]
            for c2 in list(piv):
                if piv[c2][c]:
                    g = piv[c2][c]
                    piv[c2] = [a - g * b for a, b in zip(piv[c2], r)]
            piv[c] = r
            if len(piv) == n:
                return []
    free = [j for j in range(n) if j not in piv]
    out = []
    for f in free:
        v = [Fraction(0)] * n
        v[f] = Fraction(1)
        for c, q in piv.items():
            v[c] = -q[f]
        out.append(v)
    return out

print("PART 1. All hands at once (every axis). Kernel of the conditions on the hands of all states of the even half.")
for N in (3, 4, 5):
    idx = states(N)
    for D in (2, 4, 6, 8, 10, 12, 14):
        k = kernel(N, D, idx)
        note = ""
        if k and len(k) <= 2:
            note = "  basis: " + " | ".join("".join(str(int(a)) if a.denominator == 1 else "?" for a in v) for v in k)
        print(f"  N={N} D={D:2d} degrees {powers_asked(D)}: dimension of the allowed hands {len(k)}{note}")

def hand(k, M):
    k %= M
    return 1 if k == 0 else (-1 if 2 * k == M else 0)

def stands(N, D, ks, M, idx):
    h = [hand(sum(ks[i] for i in S), M) for S in idx]
    charged = any(h[j] for j, S in enumerate(idx) if S and (N != len(S)) and not (N == 2))
    for m in powers_asked(D):
        for r in rows(N, m, idx):
            if sum(a * b for a, b in zip(h, r) if a):
                return False, charged
    return True, charged

print()
print("PART 2. The fields T one by one: T^(2n) = 1, determinant 1, up to order of the things.")
print("  'c' something charged has a hand, 'o' nothing charged has one. Entries: (D: c, o).")
for n, Nmax in ((1, 9), (2, 7), (3, 6), (4, 5), (5, 5), (6, 5), (7, 5)):
    M = 2 * n
    for N in range(1, Nmax + 1):
        idx = states(N)
        res = {}
        for ks in itertools.combinations_with_replacement(range(M), N):
            if sum(ks) % M:
                continue
            for D in (2, 4, 6, 8, 10):
                if N >= 8 and D > 8:
                    continue
                ok, ch = stands(N, D, ks, M, idx)
                if ok:
                    a, b = res.get(D, (0, 0))
                    res[D] = (a + 1, b) if ch else (a, b + 1)
        tot = sum(a for D, (a, b) in res.items() if D > 2)
        allt = sum(a + b for D, (a, b) in res.items() if D > 2)
        print(f"  axis {n} N={N}: {res}   above two: charged {tot}, with the empty ones {allt}")
