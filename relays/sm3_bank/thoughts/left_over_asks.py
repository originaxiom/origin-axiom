"""sm3: L L P, axis six (or n): every background that leaves SU(5), Spin(10) or E6 whole with three families; what is left over, and what its sums ask for.
A part is a one (phase x of T in 1/2n, sign s of both records) or, for SU(5) and f = 3, the two (y, y+n) with det b = -1.
usage: left_over_asks.py [n] [--control]   the control takes the mirror as window for the fivebars; then the known force itself does not balance"""
import sys, numpy as np
from fractions import Fraction as Fr
from itertools import combinations_with_replacement as cwr, combinations, product
from collections import Counter, defaultdict
CONTROL = "--control" in sys.argv; a_ = [z for z in sys.argv[1:] if z.isdigit()]; n = int(a_[0]) if a_ else 6; d = 2 * n
def c(x): x %= d; return int(n < 4 * x < 3 * n) - int(5 * n < 4 * x < 7 * n)
def fields(k, x, two):
    """(hand, dimension under the known force, twice its index, cubed index, weight as a tuple of k numbers); two: the last two phases are one piece"""
    F = []; e = np.eye(k, dtype=int); idx = range(k); P = list(combinations(idx, 2)); T = set(idx[-2:]) if two else set()
    ok = lambda S: len(T & set(S)) in (0, 2)                 # one leg in the piece of two: l leaves nothing, no hand
    one, pair = {5: ((10, 3, 1), (5, 1, -1)), 4: ((16, 4, 0), (10, 2, 0)), 3: ((27, 6, 0), None)}[k]
    for i in idx:
        if ok((i,)): F.append((c(x[i]),) + one + (e[i],))
    if k == 5:
        for i, j in P:
            if ok((i, j)): F.append(((-1 if CONTROL else 1) * c(x[i] + x[j]),) + pair + (e[i] + e[j],))
    if k == 4:
        for i, j in P[:3]: F.append((c(x[i] + x[j]),) + pair + (e[i] + e[j],))    # the ten is its own opposite: three pairs, not six
    for i, j in P:
        if ok((i, j)) and not (two and {i, j} == T): F.append((c(x[i] - x[j]), 1, 0, 0, e[i] - e[j]))
    return [f for f in F if f[0]]
def null(M, r):
    M = [[Fr(v) for v in w] for w in M]; piv = []; q = 0
    for j in range(r):
        p = next((i for i in range(q, len(M)) if M[i][j] != 0), None)
        if p is None: continue
        M[q], M[p] = M[p], M[q]; M[q] = [v / M[q][j] for v in M[q]]
        for i in range(len(M)):
            if i != q and M[i][j] != 0: M[i] = [u - M[i][j] * v for u, v in zip(M[i], M[q])]
        piv.append(j); q += 1
    out = []
    for f in (j for j in range(r) if j not in piv):
        v = [Fr(0)] * r; v[f] = Fr(1)
        for i, j in enumerate(piv): v[j] = -M[i][f]
        out.append(v)
    return out
def asks(k, x, s, two):
    F = fields(k, x, two); lab = [("two",) if two and i >= k - 2 else (x[i], s[i]) for i in range(k)]; G = sorted(set(lab), key=str)
    m = [lab.count(g) for g in G]; r = len(G)
    known = sum(h * u for h, D, t, u, w in F)
    lin = [[Fr(v) for v in m]]; S = lambda w, q: sum(int(w[i]) * q[G.index(lab[i])] for i in range(k)); E = np.eye(r, dtype=int)
    row = lambda f: [sum(f(h, D, t, w) * S(w, E[g]) for h, D, t, u, w in F) for g in range(r)]
    force2 = row(lambda h, D, t, w: h * t); grav = row(lambda h, D, t, w: h * D); lin += [force2, grav]; na = []
    for g in G:
        I = [i for i in range(k) if lab[i] == g]
        if g == ("two",) or len(I) < 2: continue
        H = np.zeros(k, int); H[I[0]], H[I[1]] = 1, -1; lin.append(row(lambda h, D, t, w: h * D * int(w @ H) ** 2))
        if len(I) == 2: na.append(("SU(2)", "doublets", sum(abs(h) * D for h, D, t, u, w in F if w @ H == 1)))
        else:
            H = np.zeros(k, int); H[I[0]] = H[I[1]] = 1; H[I[2]] = -2; na.append((f"SU({len(I)})", "cubed", sum(h * D * int(w @ H) ** 3 for h, D, t, u, w in F) // -6))
    P = lambda q: sum(h * D * S(w, q) ** 3 for h, D, t, u, w in F)
    K = null(lin, r); free = 0
    if K:
        pts = [q for z in product(range(-4, 5), repeat=len(K)) if any(z) and next(v for v in z if v) > 0 for q in [[sum(a * v[i] for a, v in zip(z, K)) for i in range(r)]] if P(q) == 0]
        free = 1 if pts else 0; R = np.random.default_rng(1)
        if all(P([sum(int(a) * v[i] for a, v in zip(z, K)) for i in range(r)]) == 0 for z in R.integers(-9, 10, (12, len(K)))): free = len(K)
        elif len(K) > 2 and any(all(P([a * u + b * v for u, v in zip(p, q)]) == 0 for a, b in ((1, 1), (1, -1), (1, 2), (2, 1))) for p, q in combinations(pts[:60], 2) if len(null([p, q], r)) == r - 2): free = 2
    return known, na, r - 1, free, Counter((h, D, tuple(int(v) for v in w)) for h, D, t, u, w in F)
def whole(k, x, s, two):
    one = [i for i in range(k - 2 * two)]
    if any(x[i] % d == 0 and s[i] == 1 for i in one): return False
    if k > 3 and any((x[i] + x[j]) % d == 0 and s[i] * s[j] == 1 for i, j in combinations(one, 2)): return False
    return not (two and (x[-1] + x[-2]) % d == 0 and False)
def main():
    ok = True; seen = 0; best = []
    for k, name in ((5, "SU(5)"), (4, "Spin(10)"), (3, "E6")):
        T = defaultdict(list)
        for two in ((False, True) if k == 5 else (False,)):
            m = k - 2 * two
            for z in cwr([(v, s) for v in range(d) for s in (1, -1)], m):
                x = [v for v, _ in z]; s = [v for _, v in z]
                for y in (range(n) if two else (None,)):
                    X = x + ([y, y + n] if two else [])
                    if sum(X) % d or np.prod(s) != (-1 if two else 1): continue
                    F = fields(k, X, two); D0 = {5: 10, 4: 16, 3: 27}[k]; N = sum(f[0] for f in F if f[1] == D0)
                    B = sum(f[0] for f in F if f[1] == 5) if k == 5 else N
                    if N != 3 or B * (-1 if CONTROL else 1) != 3 or not whole(k, X, s, two): continue
                    A = asks(k, X, s, two); seen += 1; ok &= A[0] == 0
                    T[(two, tuple(A[1]), A[2], A[3])].append((tuple(X), tuple(s), A))
        print(f"{name}, three whole families: {sum(map(len, T.values()))} ways")
        for (two, na, r, free), L in sorted(T.items(), key=str):
            sick = [z for z in na if (z[1] == "cubed" and z[2]) or (z[1] == "doublets" and z[2] % 2)]; need = r - free
            print("  ", "with the two" if two else "points alike", "| left over:", " x ".join([z[0] for z in na] + [f"{r} circles"]), "|", ", ".join(f"{z[0]} {z[1]} {z[2]}" for z in na) or "no bigger force", "| circles that may stay light", free, "| fields that take up a circle", need, "| further matter:", "yes" if sick else "no", "|", len(L), "ways, e.g. T", L[0][0], "signs", L[0][1])
            if not sick: best.append((need, name, L[0][0], L[0][1], len(L)))
    m = min((b[0] for b in best), default=None)
    print("DECISIVE: the known force balances in every way:", ok, "| ways", seen, "| no further matter in", sum(b[4] for b in best), "of them, with at the least", m, "fields that take up a circle:", [b[1:] for b in best if b[0] == m][:6])
    return ok and seen > 0
if __name__ == "__main__": sys.exit(0 if main() else 1)
