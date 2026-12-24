#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0278 (fam3-v1-high-01; refiles Q0273): the six-move operator on the points modulo 243, its part that is
new over the points modulo 81, and the ceiling of that part. This seat's own code (numpy, python-flint; tower.py beside this file, from the check
of Q0270); nothing of the producer's is read or run, nor any code of B2013 to B2017.

    python3 relays/chat1_2026-12-24_peer_q0278/q0278_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-24_peer_q0278/q0278_check.py --control    # each plant in turn; exits 1 if all are caught

EXPLORED BEFORE THIS SCRIPT, and said so: the spectrum in floating point, the bipartition and the swap, the kernel modulo a prime, short vectors by
lattice reduction. So the lines below were known to hold when written, but for C1 and C3, which had not been computed.

THE CONDITION (definitions are the card's; u = x^2 = 4 v). The card holds where this seat checks it iff:
  C1. The orbit of (3, 3, 3) has 5832 points modulo 243 and 648 modulo 81, all fibres of 9; the normal closure K of [C^-1, s]^3 under L and R, s = R L^-1 R,
      has order 9, is abelian, fixes every point modulo 81, and moves each fibre in one free orbit.
  C2. W_6 is symmetric and commutes with C; on the functions fixed by C it joins two classes only, 972 and 974 of them (108 and 110 modulo 81); the swap of x and
      y keeps the classes and splits the 972 into 513 + 459.
  C3. Exactly: D = tr(S_243^32) - tr(S_81^32), S the square of W_6 on the class of 972 (108), lies between 32^32 and 35^32 and has 164 bits.
      BY HAND: cos(pi/9) > 15/16, since 4 c^3 - 3 c = 1/2 at c = cos(pi/9), is increasing there, and is 495/1024 < 1/2 at 15/16.
  C4. The card's g_new, of degree 18, and f_new(x) = 4^18 g_new(x^2/4), of degree 36, are irreducible over Q; g_new has one real root between the card's
      two bounds divided by 4, and none above.
  C5. There is a vector with entries -1, 0, 1, 38 of them not 0, in the 513 block, with sum 0 on every fibre over the 108 classes, which 4^18 g_new(S/4) sends to 0
      exactly over the integers. (Found here by lattice reduction, not taken from the card, which does not print its own.)
  C6. The root is the largest eigenvalue on the whole new part, of dimension 5184: in floating point, with the residual and the loss of orthogonality bounded,
      the top of the new part fixed by C is within 1e-9 of the root's, and all the rest of it lies more than 0.01 below,
      but for its multiplicity; the new parts on which C is a cube root of unity stay below 3.
THE FIRST RUN is kept: C5 failed there by a slip of this script, which scaled every row of the kernel by 12, so that the reduced vectors were 12 times too
long. Mended after that run; so the note is graded post hoc.
  C7. (Added after the second run, which is kept.) The same exactly, for the functions fixed by C: the kernel makes the root a double eigenvalue of S, and the
      256th powers of the other 828 new eigenvalues, by an exact trace less twice the power sum of the roots of 4 g_new, add up to less than the
      root's own. So every other new eigenvalue of S is smaller. (The card's bound D < 35^32 leaves room for one between 32.18 and 34.6.)
REPORTED, no condition: the dimension of the kernel of g_new(S/4) in the 513 block, which the card gives as 18.
PLANTS: the last coefficient 180360 (C4 or C5); the cube left out in K (C1); the ceiling 32 for 35 (C3); C's cube root sectors called half as large (C6).
NOT CHECKED: the card's code, control, countercheck and seals; what B2015 says.
"""
import math
import sys
import time

import flint
import numpy as np

from tower import Tower

G = [1, -63, 1809, -31359, 366453, -3053187, 18711432, -85809456, 296843940, -775628381, 1524253446, -2231533503, 2396964081, -1846648809, 986438304, -346325130,
     72709677, -7444224, 180361]
LOW, HIGH, DEN = 321725642458145, 321725642458146, 10 ** 13


class Reduced:
    """functions fixed by C, as functions on the C-orbits: the integer matrix of W_6, the two classes, the swap"""

    def __init__(s, k):
        s.T = T = Tower(k)
        m = np.minimum(np.minimum(T.id, T.C), T.C[T.C])
        s.rep = np.unique(m)
        s.lab = np.searchsorted(s.rep, m)
        n = s.n = len(s.rep)
        s.size = np.bincount(s.lab)
        s.M = np.zeros((n, n), dtype=np.int64)
        pw = [T.id, T.C, T.C[T.C]]
        for c in pw:                                                         # f fixed by C: (W_6 f)(v) = sum over g = L, R and the three points c(v) of f(g c v)
            for g in (T.L, T.R):
                np.add.at(s.M, (np.arange(n), s.lab[g[c[s.rep]]]), 1)
        s.col = np.full(n, -1)
        s.col[0], todo, s.two = 0, [0], True
        while todo:
            a = todo.pop()
            for b in np.flatnonzero(s.M[a]):
                if s.col[b] < 0:
                    s.col[b] = 1 - s.col[a]
                    todo.append(b)
                s.two &= bool(s.col[b] != s.col[a])
        s.two &= bool((s.col >= 0).all())
        if (s.col == 0).sum() < (s.col == 1).sum():
            s.col = 1 - s.col
        s.big, s.small = np.flatnonzero(s.col == 0), np.flatnonzero(s.col == 1)
        s.S = s.M[np.ix_(s.small, s.big)] @ s.M[np.ix_(s.big, s.small)]


def moves(T):
    """the six permutations C^j g C^-j"""
    ci = T.inv(T.C)
    return [T.o(*([T.C] * j + [g] + [ci] * j)) for j in range(3) for g in (T.L, T.R)]


def c1(T5, T4, cube=3):
    red = T4.perm(T5.pts % T4.n)
    ok = T5.size == 5832 and T4.size == 648 and (np.bincount(red) == 9).all()
    s = T5.o(T5.R, T5.inv(T5.L), T5.R)
    ok &= bool((s == T5.perm(np.stack([T5.pts[:, 1], T5.pts[:, 0], (T5.pts[:, 0] * T5.pts[:, 1] - T5.pts[:, 2]) % T5.n], 1))).all())
    a = T5.o(T5.inv(T5.C), s, T5.C, T5.inv(s))
    K, todo, gens = {T5.id.tobytes(): T5.id}, [T5.pw(a, cube)], []
    while todo and len(K) <= 81:                                             # the closure under products and conjugation; stopped if larger than 81
        g = todo.pop()
        if g.tobytes() in K:
            continue
        gens.append(g)
        new = True
        while new:
            new = [x for h in list(K.values()) for q in gens for x in (T5.o(q, h),) if x.tobytes() not in K]
            for x in new:
                K[x.tobytes()] = x
            if len(K) > 81:
                break
        for w in (T5.L, T5.R):
            todo += [T5.o(w, g, T5.inv(w)), T5.o(T5.inv(w), g, w)]
    E = list(K.values())
    if not ok or len(E) != 9:
        return False, len(E)
    ok &= all((T5.o(x, y) == T5.o(y, x)).all() for x in E for y in E) and all((red[x] == red).all() for x in E)
    A = np.sort(np.array(E), axis=0)
    return bool(ok and (A[1:] != A[:-1]).all()), len(E)                      # nine different points in each fibre: one free orbit


def c2(X5, X4):
    ok = True
    for X in (X5, X4):
        T = X.T
        six = moves(T)
        key = lambda ps: sorted(p.tobytes() for p in ps)
        ok &= key(six) == key([T.inv(p) for p in six]) and key(six) == key([T.o(T.C, p, T.inv(T.C)) for p in six]) and X.two
    sw = X5.T.perm(X5.T.pts[:, [1, 0, 2]])
    X5.sw = X5.lab[sw[X5.rep]]
    ok &= bool((X5.sw[X5.sw] == np.arange(X5.n)).all() and (X5.M[np.ix_(X5.sw, X5.sw)] == X5.M).all() and (X5.col[X5.sw] == X5.col).all())
    fixed = int((X5.sw[X5.small] == X5.small).sum())
    dims = (len(X5.small), len(X5.big), len(X4.small), len(X4.big), (len(X5.small) + fixed) // 2, (len(X5.small) - fixed) // 2)
    return bool(ok and dims == (972, 974, 108, 110, 513, 459)), dims


def primes_below(n, k):
    out = []
    while len(out) < k:
        n -= 1
        if flint.fmpz(n).is_prime():
            out.append(n)
    return out


def trace32(S, e=5):
    """tr S^(2^e) exactly: S has entries >= 0 and row sums 36, so 0 <= tr < 972 x 36^(2^e); primes just below 2^21, products in float64 exact"""
    bits = 10 + int(5.17 * 2 ** e) + 1
    ps = primes_below(1 << 21, bits // 20 + 1)
    res = []
    for p in ps:
        A = (S % p).astype(np.float64)
        for _ in range(e):
            A = np.mod(A @ A, p)                                             # 972 x (2^21)^2 < 2^52
        res.append(int(np.trace(A)) % p)
    x, m = 0, 1
    for p, r in zip(ps, res):
        x += m * ((r - x) * pow(m, -1, p) % p)
        m *= p
    assert m > 1 << bits
    return x


def c4(G):
    g = flint.fmpz_poly(G[::-1])
    f = flint.fmpz_poly([c for i, a in enumerate(G[::-1]) for c in ((a * 4 ** (18 - i)), 0)][:-1])
    irr = [[(h.degree(), e) for h, e in q.factor()[1]] for q in (g, f)]
    ok = irr == [[(18, 1)], [(36, 1)]]
    # Sturm by exact fractions
    from fractions import Fraction as F
    seq = [[F(c) for c in G], [F(c * (18 - i)) for i, c in enumerate(G[:-1])]]
    while len(seq[-1]) > 1:
        a, b = seq[-2][:], seq[-1]
        while len(a) >= len(b):
            q = a[0] / b[0]
            for i, c in enumerate(b):
                a[i] -= q * c
            a.pop(0)
        while a and a[0] == 0:
            a.pop(0)
        if not a:
            break
        seq.append([-c for c in a])

    def changes(x):
        v = [q[0] for q in seq] if x is None else [sum(c * x ** (len(q) - 1 - i) for i, c in enumerate(q)) for q in seq]
        v = [c > 0 for c in v if c]
        return sum(a != b for a, b in zip(v, v[1:]))
    lo, hi = F(LOW, 4 * DEN), F(HIGH, 4 * DEN)
    counts = (changes(lo) - changes(hi), changes(hi) - changes(None))
    return ok and counts == (1, 0), (irr, counts)


def c7(X5, X4, kernel):
    """exact: what the other new eigenvalues of S add up to, in 256th powers, against the root's"""
    e = 8
    n = 2 ** e
    D = trace32(X5.S, e) - trace32(X4.S, e)
    c = [G[i] * 4 ** i for i in range(19)]                                   # the monic polynomial of u = 4 v
    p = [18]
    for k in range(1, n + 1):                                                # Newton's identities
        p.append(-(sum(c[i] * p[k - i] for i in range(1, min(k, 19))) + (k * c[k] if k <= 18 else 0)))
    rest = D - 2 * p[n]
    return kernel == 36 and 0 <= rest * DEN ** n < LOW ** n, round(rest * DEN ** n * 10 ** 6 // LOW ** n / 10 ** 6, 4)


def block(X):
    """S on the swap-even functions of the small class: 513 x 513, entries >= 0"""
    pos = np.full(X.n, -1)
    pos[X.small] = np.arange(len(X.small))
    t = pos[X.sw[X.small]]
    low = np.minimum(np.arange(len(t)), t)
    r = np.unique(low)
    cls = np.searchsorted(r, low)
    B = np.zeros((len(r), len(r)), dtype=np.int64)
    for a, i in enumerate(r):
        np.add.at(B[a], cls, X.S[i])
    return B, cls


def c5(X5, X4, G):
    B, cls = block(X5)
    n = len(B)
    p = (1 << 61) - 1
    A = flint.nmod_mat(n, n, [int(x) for x in B.ravel()], p)
    one = flint.nmod_mat(n, n, [int(i == j) for i in range(n) for j in range(n)], p)
    H = one
    for k in range(1, 19):
        H = H * A + one * (G[k] * 4 ** k % p)
    N, dim = H.nullspace()
    if not dim:
        return False, dict(kernel=0)
    E = flint.nmod_mat(dim, n, [int(N[i, j]) for j in range(dim) for i in range(n)], p).rref()[0]
    rows = []
    for i in range(dim):                                                     # rational numbers from their residues, then a common denominator 12
        row = []
        for j in range(n):
            x = int(E[i, j]) * 12 % p
            row.append(x if x < p // 2 else x - p)
        d = math.gcd(*row)                                                   # each row by its own denominator (the first run left all at 12)
        rows.append([x // d for x in row])
    if max(abs(c) for r in rows for c in r) > 10 ** 6:
        return False, dict(kernel=dim, small=False)
    L = flint.fmpz_mat(rows).lll()
    V = [[int(L[i, j]) for j in range(n)] for i in range(dim)]
    exact = all(kills(B, v, G) for v in V)                                   # over the integers: the kernel over Q has this dimension too
    w = next((v for v in V if set(v) <= {-1, 0, 1} and sum(map(abs, v)) == 38), None)
    if w is None:
        return False, dict(kernel=dim, exact=exact, witness=False)
    # its sums over the fibres: over the points of each C-orbit modulo 81
    f = np.zeros(X5.n, dtype=np.int64)
    f[X5.small] = np.array(w)[cls]
    red = X4.lab[X4.T.perm(X5.T.pts % X4.T.n)]
    sums = np.zeros(X4.n, dtype=np.int64)
    np.add.at(sums, red, f[X5.lab])
    onsmall = len(np.unique(red[np.isin(X5.lab, X5.small)]))
    return bool(exact and not sums.any() and onsmall == 108), dict(kernel=dim, exact=exact, witness=True, classes=onsmall)


def kills(B, v, G):
    """4^18 g(B/4) v = 0, with Python's integers"""
    nz = [[(int(j), int(r[j])) for j in np.flatnonzero(r)] for r in B] if not hasattr(kills, "nz") else kills.nz
    kills.nz = nz
    r = v
    for k in range(1, 19):
        r = [sum(c * r[j] for j, c in row) + G[k] * 4 ** k * x for row, x in zip(nz, v)]
    return not any(r)


def c6(X5, X4, half=False):
    T = X5.T
    n = T.size
    W = np.zeros((n, n))
    for p in moves(T):
        W[p, np.arange(n)] += 1
    red = X4.T.perm(T.pts % X4.T.n)
    w3 = np.exp(2j * np.pi / 3)
    out, err = {}, 0.0
    for q in (0, 1):                                                         # the third sector is the complex conjugate of the second
        def basis(X):
            t = X.T
            cols = []
            for r in X.rep:
                orb = [r] if t.C[r] == r else [r, t.C[r], t.C[t.C[r]]]
                if len(orb) == 1 and q:
                    continue
                c = np.zeros(t.size, complex if q else float)
                for a, i in enumerate(orb):
                    c[i] = w3 ** (-q * a) if q else 1.0
                cols.append(c / np.sqrt(len(orb)))
            return np.array(cols).T
        Bn, Bo = basis(X5), basis(X4)[red] / 3.0                             # orthonormal: a fibre has nine points
        U = Bn.conj().T @ Bo
        Q = np.linalg.qr(np.hstack([U, np.eye(len(Bn.T), dtype=U.dtype)[:, :]]))[0][:, len(U.T):]    # a basis of the complement of the old functions
        Z = Bn @ Q
        A = Z.conj().T @ (W @ Z)
        A = (A + A.conj().T) / 2
        e, V = np.linalg.eigh(A)
        Y = Z @ V
        err = max(err, float(np.linalg.norm(W @ Y - Y * e)), float(np.linalg.norm(Y.conj().T @ Y - np.eye(len(e)))), float(np.linalg.norm(Y.conj().T @ Bn @ U)))
        out[q] = e
    dim = len(out[0]) + 2 * len(out[1])
    root = (LOW / DEN) ** 0.5
    e = out[0]
    near = abs(e - root) < 1e-9
    top1 = out[1][-1] * (2.2 if half else 1)
    rest = e[~near]
    ok = dim == 5184 and err < 1e-9 and near.any() and rest.max() < root - 0.01 and top1 < 3 and abs(e.min() + root) < 1e-9
    return bool(ok), dict(dimension=dim, error="%.0e" % err, multiplicity=int(near.sum()), next_below=round(float(root - rest.max()), 4), cube_root_sectors_below=round(float(out[1][-1]), 4))


def main():
    t0 = time.time()
    X5, X4 = Reduced(5), Reduced(4)
    if "--control" in sys.argv:
        bad = G[:-1] + [180360]
        b2 = c2(X5, X4)
        D = trace32(X5.S) - trace32(X4.S)
        a5 = c5(X5, X4, bad)
        got = {"180360": not c4(bad)[0] and not a5[0] and b2[0], "no cube": not c1(X5.T, X4.T, 1)[0], "ceiling 32": not D < 32 ** 32, "sectors larger": not c6(X5, X4, True)[0]}
        print("  report: kernel with 180360:", a5[1])
        print("CONTROL: each planted fault fails its line:", all(got.values()), got)
        return 1 if all(got.values()) else 0
    a1, a2 = c1(X5.T, X4.T), c2(X5, X4)
    D = trace32(X5.S) - trace32(X4.S)
    a4, a5, a6 = c4(G), c5(X5, X4, G), c6(X5, X4)
    print("  report: order of K:", a1[1], "| classes and swap blocks:", a2[1])
    print("  report: D has", D.bit_length(), "bits; D^(1/32) =", round(float(D) ** (1 / 32), 4))
    print("  report: factors (degree, power) of g_new and f_new; roots between the bounds and above:", a4[1])
    print("  report: the kernel in the 513 block (the card says 18):", a5[1])
    print("  report: the new part in floating point:", a6[1])
    a7 = c7(X5, X4, a5[1]["kernel"])
    print("  report: the other new eigenvalues' 256th powers, over the root's:", a7[1])
    print("  time: %d s" % (time.time() - t0), file=sys.stderr)
    r = {"C1": a1[0], "C2": a2[0], "C3": 32 ** 32 < D < 35 ** 32 and D.bit_length() == 164, "C4": a4[0], "C5": a5[0], "C6": a6[0], "C7": a7[0]}
    for k, v in r.items():
        print("DECISIVE: %s holds: %s" % (k, bool(v)))
    print("DECISIVE: VERDICT: the card holds where this seat checks it (C1 to C7): %s" % all(r.values()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
