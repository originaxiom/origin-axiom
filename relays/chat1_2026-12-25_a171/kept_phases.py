#!/usr/bin/env python3
"""P-928, first question, blind (this seat): a split that no place feels. Exact, whole numbers only.
G = < a, b, T | T a T = H(a), T b T = H(b), T T = 1 >, H odd (determinant -1). The special points are kept by T and by l T (l the loop round
both records; main's B2074). A flat field rho in SU(5) is felt at no place just if rho(T) = rho(l T) = 1 (the centre has no other element of order
two). Then rho(l) = 1, so rho(a), rho(b) commute, and rho(H(w)) = rho(w): rho is a field on Z^2 / (H - 1), of order |det(H - 1)| = trace."""
from itertools import product
from math import gcd
F = ((1, 1), (1, 0)); L = ((1, 1), (0, 1))
mul = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def smith(M):
    g = gcd(gcd(M[0][0], M[0][1]), gcd(M[1][0], M[1][1])); d = abs(M[0][0] * M[1][1] - M[0][1] * M[1][0]); return (g, d // g) if g else (0, 0)
def can(n):                                  # (x, x, x, y, y) in SU(5), x != y, both n-th roots of one: x = 2s, y = -3s
    return any((3 * p + 2 * q) % n == 0 and p != q for p in range(n) for q in range(n))
seen, bad, by = 0, [], {}
for n in range(1, 13):
    for w in product("FL", repeat=n):
        if w.count("F") % 2 == 0: continue
        H = ((1, 0), (0, 1))
        for c in w: H = mul(H, F if c == "F" else L)
        t = H[0][0] + H[1][1]; assert H[0][0] * H[1][1] - H[0][1] * H[1][0] == -1
        g, e = smith(((H[0][0] - 1, H[0][1]), (H[1][0], H[1][1] - 1))); assert g * e == t; seen += 1
        by.setdefault((t, g, e), "".join(w))
        if not can(e): bad.append((t, g, e))
print("odd runs of up to twelve steps:", seen, "; the group of kept phases always has as many elements as the trace")
print("no split felt at no place: (trace, g, e) =", sorted(set(bad)))
print("roots of order n that allow it, n up to 30, fail only:", [n for n in range(1, 31) if not can(n)])
print("the least runs, by trace: (trace, group Z/g x Z/e) first word", sorted((k, v) for k, v in by.items() if k[0] <= 8))
for w in ("FFF", "FFFFF", "FFFFFFF", "LFLFLF", "LLFLFLF", "LLFFFFF", "LFFLFFF"):
    H = ((1, 0), (0, 1))
    for c in w: H = mul(H, F if c == "F" else L)
    print("  ", w, "trace", H[0][0] + H[1][1], "group", smith(((H[0][0] - 1, H[0][1]), (H[1][0], H[1][1] - 1))))
# charges: under (x^3, y^2) with x = 2s, y = -3s: which of the sixteen share a phase with the constant, for order n
for n in (2, 3, 4, 6, 11):
    st = {"nu": 0, "d'": 2, "L": -3, "u'": 4, "Q": -1, "e'": -6}
    print("order", n, "phases of the even half (d', L from the five-bar taken as opposite):", {k: v % n for k, v in st.items()})
