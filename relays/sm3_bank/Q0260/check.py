"""sm3 (fam1-v1-unset-06): banking recomputation for Q0260, on my code for Q0099 (SL_2(F_5), Weil_5 and its even exterior module, the
up and down/lepton contractions, the minimal level 30).

SL_2(F_5) in integer arithmetic; Weil_5(r) from T_r and S_r as the card writes them (numpy, tolerance 1e-12); Lambda^k
rho by k x k minors; the multiplets in P's eigenbasis.
Reading the card leaves unstated: a multiplet's rank is that of the contraction restricted to the 6Y-neutral slots
(u^c, Q, H), (Q, d^c, H-bar), (e^c, L, H-bar), as a matrix from the multiplet to the other two slots.
Plain run: DECISIVE lines, exit 0. --control drops the Gauss-sum normalisation of S_r (S_r = zeta^(-r x y), unnormalised);
the determinants are then not 1, exit 1.
"""
import sys, itertools
from math import gcd
import numpy as np

TOL = 1e-12
Z5 = np.exp(2j * np.pi / 5)


def sl2(p):
    return [(a, b, c, d) for a in range(p) for b in range(p) for c in range(p) for d in range(p) if (a * d - b * c) % p == 1]


def mul(g, h, p):
    a, b, c, d = g
    e, f, k, l = h
    return ((a * e + b * k) % p, (a * f + b * l) % p, (c * e + d * k) % p, (c * f + d * l) % p)


def inv(g, p):
    a, b, c, d = g
    return (d % p, (-b) % p, (-c) % p, a % p)


def perfect(p):
    G = sl2(p)
    comm = {mul(mul(inv(g, p), inv(h, p), p), mul(g, h, p), p) for g in G for h in G}
    H, front = set(comm), list(comm)
    while front:
        new = []
        for x in front:
            for y in comm:
                z = mul(x, y, p)
                if z not in H:
                    H.add(z)
                    new.append(z)
        front = new
    return len(H) == len(G), len(G)


def weil(r, control=False):
    x = np.arange(5)
    T = np.diag(Z5 ** ((3 * r * x * x) % 5))
    G = sum(Z5 ** ((3 * r * b * b) % 5) for b in range(5))
    S = Z5 ** ((-r * np.outer(x, x)) % 5)
    return T, (S if control else S / G)


def key(M):
    return tuple(np.round(M.ravel().real * 1e8).astype(np.int64).tolist()) + tuple(np.round(M.ravel().imag * 1e8).astype(np.int64).tolist())


def generate(gens):
    E = np.eye(5, dtype=complex)
    seen, front, out = {key(E)}, [E], [E]
    while front and len(out) < 1000:
        new = []
        for A in front:
            for g in gens:
                B = g @ A
                k = key(B)
                if k not in seen:
                    seen.add(k)
                    new.append(B)
                    out.append(B)
        front = new
    return out


def wedge(M, k):
    idx = list(itertools.combinations(range(5), k))
    return np.array([[np.linalg.det(M[np.ix_(I, J)]) for J in idx] for I in idx]), idx


def perm_sign(seq):
    seq = list(seq)
    if len(set(seq)) < len(seq):
        return 0
    s = 1
    for i in range(len(seq)):
        for j in range(i + 1, len(seq)):
            if seq[i] > seq[j]:
                s = -s
    return s


def generic(Cup, Cdn):
    """the contractions under random complex matrices of determinant 1, and under one of determinant 2"""
    rng = np.random.default_rng(5)
    worst, off = 0.0, None
    for k in range(9):
        A = rng.normal(size=(5, 5)) + 1j * rng.normal(size=(5, 5))
        A = A / np.linalg.det(A) ** 0.2 * (2 ** 0.2 if k == 8 else 1)
        W2, W4 = wedge(A, 2)[0], wedge(A, 4)[0]
        up = np.einsum("abh,aA,bB,hH->ABH", Cup, W2, W2, A)
        dn = np.einsum("amn,aA,mM,nN->AMN", Cdn, W2, W4, W4)
        if k == 8:
            off = (np.abs(up - 2 * Cup).max() < 1e-9, np.abs(dn - 4 * Cdn).max() < 1e-8)
        else:
            worst = max(worst, np.abs(up - Cup).max(), np.abs(dn - Cdn).max())
    return worst < 1e-8, off


def main(control):
    perf, order = perfect(5)
    b2, b4 = list(itertools.combinations(range(5), 2)), list(itertools.combinations(range(5), 4))
    Cup = np.array([[[perm_sign(b2[a] + b2[b] + (h,)) for h in range(5)] for b in range(10)] for a in range(10)], float)
    iota = np.array([[perm_sign((k,) + b4[m]) for m in range(5)] for k in range(5)], float)
    Cdn = np.array([[[iota[b2[a][0], n] * iota[b2[a][1], m] - iota[b2[a][1], n] * iota[b2[a][0], m] for n in range(5)]
                     for m in range(5)] for a in range(10)])
    grp_ok, det_ok, inv_ok = True, True, True
    for r in (1, 2):
        T, S = weil(r, control)
        G = generate([T, S])
        grp_ok &= len(G) == 120 and all(np.allclose(g @ g.conj().T, np.eye(5), atol=TOL) for g in G)
        det_ok &= all(abs(np.linalg.det(g) - 1) < TOL for g in G)
        for g in G:
            W2, _ = wedge(g, 2)
            W4, _ = wedge(g, 4)
            up = np.einsum("abh,aA,bB,hH->ABH", Cup, W2, W2, g)
            dn = np.einsum("amn,aA,mM,nN->AMN", Cdn, W2, W4, W4)
            inv_ok &= np.abs(up - Cup).max() < TOL and np.abs(dn - Cdn).max() < TOL
    print("DECISIVE: SL_2(F_5) of order %d is perfect: %s; Weil_5(r) for r = 1, 2 generates a group of 120 unitary matrices: "
          "%s, every determinant 1 to 1e-12: %s; C_up and C_down invariant under all 120 elements (Lambda^k by minors) to "
          "1e-12: %s" % (order, perf, grp_ok, det_ok, inv_ok))

    gen, off = generic(Cup, Cdn)
    print("DECISIVE: C_up and C_down are invariant under 8 random complex matrices of determinant 1, so under all of SL(5): %s; "
          "under one of determinant 2 they scale by 2 and by 4: %s" % (gen, all(off)))

    # P, 6Y, the even module's hypercharges, the linear triples
    P = np.zeros((5, 5))
    for x in range(5):
        P[(-x) % 5, x] = 1
    T, S = weil(1)
    rhoP = np.linalg.matrix_power(S, 2)
    Y6 = (np.eye(5) - 5 * P) / 2
    ev = np.round(np.linalg.eigvalsh(Y6), 9)
    plus = [np.eye(5)[0], (np.eye(5)[1] + np.eye(5)[4]) / np.sqrt(2), (np.eye(5)[2] + np.eye(5)[3]) / np.sqrt(2)]
    minus = [(np.eye(5)[1] - np.eye(5)[4]) / np.sqrt(2), (np.eye(5)[2] - np.eye(5)[3]) / np.sqrt(2)]
    Q = np.array(plus + minus).T
    y = [-2, -2, -2, 3, 3]
    hyp = {}
    for k in (0, 2, 4):
        for I in itertools.combinations(range(5), k):
            v = sum(y[i] for i in I)
            hyp[v] = hyp.get(v, 0) + 1
    tr1 = sum(v * n for v, n in hyp.items())
    tr3 = sum(v ** 3 * n for v, n in hyp.items())
    lin = sum(1 for t in itertools.product([-2] * 3 + [3] * 2 + [2] * 3 + [-3] * 2, repeat=3) if sum(t) == 0)
    print("DECISIVE: rho(-I) = P (S_1^2 = P to 1e-12: %s); 6Y = (I - 5P)/2 has eigenvalues %s; on Lambda^0 + Lambda^2 + "
          "Lambda^4 the hypercharges are %s, Tr 6Y = %d, Tr (6Y)^3 = %d; linear triples of (Weil_5 + Weil_5^*) with 6Y = 0: "
          "%d of 1000" % (np.abs(rhoP - P).max() < TOL, sorted(ev.tolist()), dict(sorted(hyp.items())), tr1, tr3, lin))

    # the multiplets in P's eigenbasis
    W2Q, i2 = wedge(Q, 2)
    W4Q, i4 = wedge(Q, 4)
    up = np.einsum("abh,aA,bB,hH->ABH", Cup, W2Q, W2Q, Q)
    dn = np.einsum("amn,aA,mM,nN->AMN", Cdn, W2Q, W4Q, W4Q)
    y2 = [sum(y[i] for i in I) for I in i2]
    y4 = [sum(y[i] for i in I) for I in i4]
    sel = lambda ys, v: [i for i, x in enumerate(ys) if x == v]
    uc, Qs, H = sel(y2, -4), sel(y2, 1), [3, 4]
    dc, Hb, ec, Lm = sel(y4, 2), sel(y4, -3), sel(y2, 6), sel(y4, -3)
    ru = np.linalg.matrix_rank(up[np.ix_(uc, Qs, H)].reshape(len(uc), -1), tol=1e-9)
    rd = np.linalg.matrix_rank(np.transpose(dn[np.ix_(Qs, dc, Hb)], (1, 0, 2)).reshape(len(dc), -1), tol=1e-9)
    rl = np.linalg.matrix_rank(np.transpose(dn[np.ix_(ec, Lm, Hb)], (1, 0, 2)).reshape(len(Lm), -1), tol=1e-9)
    neutral = all(abs(y2[a] + y2[b] + y[h]) == 0 for a in uc for b in Qs for h in H) and \
        all(y2[a] + y4[m] + y4[n] == 0 for a in Qs for m in dc for n in Hb) and \
        all(y2[a] + y4[m] + y4[n] == 0 for a in ec for m in Lm for n in Hb)
    lv = []
    for N in range(2, 121):
        c1 = sum(1 for a in range(N) for b in range(N) if (a, b) != (0, 0) and (2 * a) % N == 0 and (2 * b) % N == 0) == 3
        ps = [p for p in range(3, N + 1, 2) if N % p == 0 and all(p % q for q in range(2, p))]
        c2 = any(p == 3 for p in ps)          # dim Weil_p = 3 (whole, or a half (p +- 1)/2) with SL_2(F_p) not perfect
        c3 = any(((q + 1) // 2, (q - 1) // 2) == (3, 2) for q in ps)
        if c1 and c2 and c3:
            lv.append(N)
    def least(use):
        return next(N for N in range(2, 121) if all(cond(N)[i] for i in use))

    def cond(N):
        two = sum(1 for a in range(N) for b in range(N) if (a, b) != (0, 0) and (2 * a) % N == 0 and (2 * b) % N == 0) == 3
        ps = [p for p in range(3, N + 1, 2) if N % p == 0 and all(p % q for q in range(2, p))]
        return two, 3 in ps, 5 in ps
    div = all(cond(N) == (N % 2 == 0, N % 3 == 0, N % 5 == 0) for N in range(2, 121))
    drop = [least(u) for u in ((1, 2), (0, 2), (0, 1))]
    p3 = perfect(3)[0]
    print("DECISIVE: the three conditions are 2 | N, 3 | N, 5 | N at every N in 2..120: %s; SL_2(F_3) perfect: %s; the least N with "
          "one condition dropped: %s" % (div, p3, drop))
    o30 = len(sl2(2)) * len(sl2(3)) * len(sl2(5))
    print("DECISIVE: in P's eigenbasis the 6Y-neutral contractions (u^c, Q, H), (Q, d^c, H-bar), (e^c, L, H-bar): %s, multiplet "
          "ranks [%d, %d, %d]; levels 2..120 meeting (i) to (iii): %s, minimal %s; |SL_2(Z/30)| = %d"
          % (neutral, ru, rd, rl, lv, lv[0] if lv else None, o30))
    return det_ok


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
