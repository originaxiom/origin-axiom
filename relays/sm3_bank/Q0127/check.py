"""sm3 (fam1-v1-unset-06): banking recomputation for Q0127, the parts the card defines (standard library, numpy).

SL(2, F_5) by enumeration: every (L, C) with C^3 = I, X = C L C^-1, R^-1 = C^2 L C^-2, sorted by X R^-1 = +C or -C
and the order of <L, R>. Weil(5, r) with the card's G_r, L_5, S_5, P_inv and fibre lift; the 24 Weyl operators; the
r in {1, 4} vs {2, 3} invariants. The base blocks B_{m, c_2} over Q_216 are not defined on the card, so nothing on
B_{0,1}^act (x) Weil(5, r) is computed. Residuals are printed as bounds only. Plain run: DECISIVE lines, exit 0.
--control plants L_5 = diag(z^(r j^2)) (the factor 3 dropped); the Weil identities then fail and the run exits 1.
"""
import sys
from itertools import product
import numpy as np

Z5 = np.exp(2j * np.pi / 5)
S5R = 5 ** 0.5


def bound(x):
    for n in (12, 10, 8):
        if x < 10.0 ** -n:
            return "below 1e-%d" % n
    return "above 1e-8"


# ---------- SL(2, F_5)
def mul(A, B):
    a, b, c, d = A
    e, f, g, h = B
    return ((a * e + b * g) % 5, (a * f + b * h) % 5, (c * e + d * g) % 5, (c * f + d * h) % 5)


def inv(A):
    a, b, c, d = A
    return (d % 5, (-b) % 5, (-c) % 5, a % 5)


I2 = (1, 0, 0, 1)
MI2 = (4, 0, 0, 4)


def gen_order(gens):
    seen, todo = {I2}, [I2]
    while todo:
        g = todo.pop()
        for s in gens:
            n = mul(g, s)
            if n not in seen:
                seen.add(n)
                todo.append(n)
    return len(seen)


def sl2_part():
    G = [m for m in product(range(5), repeat=4) if (m[0] * m[3] - m[1] * m[2]) % 5 == 1]
    Cs = [C for C in G if mul(mul(C, C), C) == I2]
    bos_max, spin_full, bos_full, n_lifts = 0, 0, 0, 0
    for L in G:
        for C in Cs:
            Ci = inv(C)
            X = mul(mul(C, L), Ci)
            Rinv = mul(mul(mul(C, C), L), mul(Ci, Ci))
            XR = mul(X, Rinv)
            o = gen_order([L, inv(Rinv)])
            if XR == C:
                bos_max = max(bos_max, o)
                if o == 120:
                    bos_full += 1
            elif XR == tuple((-x) % 5 for x in C):
                if o == 120:
                    spin_full += 1
            if o == 120:
                n_lifts += 1
    return len(G), len(Cs), bos_max, spin_full, bos_full, n_lifts


# ---------- Weil(5, r)
def weil(r, control=False):
    j = np.arange(5)
    G = sum(Z5 ** ((-3 * r * b * b) % 5) for b in range(5))
    L5 = np.diag(Z5 ** (((1 if control else 3) * r * j * j) % 5))
    S5 = (G / 5) * Z5 ** ((r * np.outer(j, j)) % 5)
    S5i = (G / 5) * Z5 ** ((-r * np.outer(j, j)) % 5)
    P = np.zeros((5, 5))
    P[(-j) % 5, j] = 1
    return G, L5, S5, S5i, P


def fibre(r, control=False):
    G, L5, S5, S5i, P = weil(r, control)
    Li = np.linalg.inv(L5)
    Lf = L5
    Rf = S5 @ Li @ S5i
    Cf = Li @ S5i
    Xf = Cf @ Lf @ Cf @ Cf
    I5 = np.eye(5)
    res = max(np.abs(np.linalg.matrix_power(S5 @ L5, 3) - I5).max(), np.abs(S5 @ S5 - P).max(),
              np.abs(S5 @ S5i - I5).max(), np.abs(np.linalg.matrix_power(Cf, 3) - I5).max(),
              np.abs(Cf @ Lf @ Cf @ Cf - Xf).max(), np.abs(Cf @ Xf @ Cf @ Cf - np.linalg.inv(Rf)).max(),
              np.abs(Cf @ np.linalg.inv(Rf) @ Cf @ Cf - Lf).max(), np.abs(Xf @ np.linalg.inv(Rf) - P @ Cf).max(),
              abs(G * G - 5))
    return G, L5, S5, P, Lf, Rf, Cf, res


def weyl24(control=False):
    G, L5, S5, S5i, P = weil(1, control)
    j = np.arange(5)
    Xs = np.zeros((5, 5))
    Xs[(j + 1) % 5, j] = 1
    Zc = np.diag(Z5 ** j)
    D = {(a, b): Z5 ** ((3 * a * b) % 5) * np.linalg.matrix_power(Xs, a) @ np.linalg.matrix_power(Zc, b)
         for a in range(5) for b in range(5) if (a, b) != (0, 0)}
    total = sum(D.values())
    sum_ok = np.abs(total + (np.eye(5) - 5 * P)).max()
    # Ad by the Weil generators: each D(v) to a D(w) with phase 1
    def ad(U):
        img = {}
        for v, M in D.items():
            A = U @ M @ np.linalg.inv(U)
            hit = [w for w, N in D.items() if np.abs(A - N).max() < 1e-10]
            img[v] = hit[0] if len(hit) == 1 else None
        return img
    adL, adS = ad(L5), ad(S5)
    phase1 = all(v is not None for v in adL.values()) and all(v is not None for v in adS.values())
    orb, todo = {(1, 0)}, [(1, 0)]
    while todo:
        v = todo.pop()
        for m in (adL, adS):
            w = m.get(v)
            if w is not None and w not in orb:
                orb.add(w)
                todo.append(w)
    Lf, Rf = L5, S5 @ np.linalg.inv(L5) @ S5i
    adLR = ad(Lf @ Rf)
    strict = sum(1 for v, w in adLR.items() if w == v)
    anti = sorted(v for v, w in adLR.items() if w == ((-v[0]) % 5, (-v[1]) % 5))
    on_line = all(b == (3 * a) % 5 for a, b in anti)
    # Ad(C_fib) on the even and odd 12: D(v) + D(-v) and D(v) - D(-v)
    Cf = np.linalg.inv(L5) @ S5i
    dims = []
    reps = sorted({min(v, ((-v[0]) % 5, (-v[1]) % 5)) for v in D})
    for sgn in (1, -1):
        basis = [D[v] + sgn * D[((-v[0]) % 5, (-v[1]) % 5)] for v in reps]
        Bm = np.array([b.ravel() for b in basis]).T
        Q, _ = np.linalg.qr(Bm)
        A = np.array([(Cf @ b @ np.linalg.inv(Cf)).ravel() for b in [q.reshape(5, 5) for q in Q.T]]).T
        M = Q.conj().T @ A
        ev = np.linalg.eigvals(M)
        w = np.exp(2j * np.pi / 3)
        dims.append([int(np.sum(np.abs(ev - w ** q) < 1e-8)) for q in range(3)])
    return sum_ok, phase1, len(orb), strict, anti, on_line, dims


def ext_even(L):
    """the action of L on Ext^0 + Ext^2 + Ext^4 of C^5 (dimension 1 + 10 + 5 = 16), by compound matrices"""
    from itertools import combinations
    blocks = [np.ones((1, 1))]
    for kk in (2, 4):
        idx = list(combinations(range(5), kk))
        M = np.array([[np.linalg.det(L[np.ix_(r, c)]) for c in idx] for r in idx])
        blocks.append(M)
    n = sum(b.shape[0] for b in blocks)
    E = np.zeros((n, n), dtype=complex)
    o = 0
    for b in blocks:
        E[o:o + b.shape[0], o:o + b.shape[0]] = b
        o += b.shape[0]
    return E


def galois(control=False):
    out = {}
    Bp = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1], [0, 0, 1], [0, 1, 0]], dtype=complex) / np.array([1, 2 ** .5, 2 ** .5])
    Bm = np.array([[0, 0], [1, 0], [0, 1], [0, -1], [-1, 0]], dtype=complex) / 2 ** .5
    for r in (1, 2, 3, 4):
        G, L5, S5, P, Lf, Rf, Cf, _ = fibre(r, control)
        Lp, Lm = Bp.conj().T @ L5 @ Bp, Bm.conj().T @ L5 @ Bm
        rat = lambda M: complex(np.trace(M @ M) / np.trace(M) ** 2)
        E_L, E_LR = ext_even(Lf), ext_even(Lf @ Rf)
        out[r] = dict(G=complex(G), ratio_W=complex(np.trace(L5 @ L5) / np.trace(L5) ** 2), ratio_p=rat(Lp), ratio_m=rat(Lm),
                      trE_L=complex(np.trace(E_L)), trE_LR=complex(np.trace(E_LR)), dimE=E_L.shape[0])
    return out


def main(control):
    nG, nC, bos_max, spin_full, bos_full, n_lifts = sl2_part()
    print("DECISIVE: SL(2, F_5) has %d elements, %d with C^3 = I; over all (L, C): bosonic X R^-1 = +C generates at most %d "
          "elements; pairs with |<L, R>| = 120: %d, of them spinorial (X R^-1 = -C) %d, bosonic %d"
          % (nG, nC, bos_max, n_lifts, spin_full, bos_full))
    worst = max(fibre(r, control)[7] for r in (1, 2, 3, 4))
    print("DECISIVE: Weil(5, r), r = 1..4: (S_5 L_5)^3 = I, S_5^2 = P_inv, C_fib^3 = I, the C-equivariance of (L, X, R^-1), "
          "X_fib R_fib^-1 = P_inv C_fib and G_r^2 = 5: %s" % bound(worst))
    sum_ok, phase1, norb, strict, anti, on_line, dims = weyl24(control)
    print("DECISIVE: Weyl-24: sum D(v) = -(I - 5 P_inv) %s; Ad(L_5), Ad(S_5) map D's to D's with phase 1 %s; one orbit of "
          "size %d; L R fixes %d strictly and negates %s, on b = 3a %s; Ad(C_fib) eigenspaces on the even and odd 12: %s"
          % (bound(sum_ok), phase1, norb, strict, anti, on_line, dims))
    gal = galois(control)
    s5 = 5 ** 0.5
    want = {1: (-s5, s5 / 5, (7 - 3 * s5) / 2, (5 - s5) / 2), 4: (-s5, s5 / 5, (7 - 3 * s5) / 2, (5 - s5) / 2),
            2: (s5, -s5 / 5, (7 + 3 * s5) / 2, (5 + s5) / 2), 3: (s5, -s5 / 5, (7 + 3 * s5) / 2, (5 + s5) / 2)}
    gdev = max(max(abs(gal[r]["G"] - want[r][0]), abs(gal[r]["ratio_W"] - want[r][1]), abs(gal[r]["trE_L"] - want[r][2]),
                   abs(gal[r]["trE_LR"] - want[r][3])) for r in gal)
    print("DECISIVE: classes: G_r, tr(L^2)/(tr L)^2 on Weil(5, r), tr L and tr L R on Ext^even (dimension %d) equal "
          "-sqrt 5, +sqrt(5)/5, (7 - 3 sqrt 5)/2, (5 - sqrt 5)/2 for r = 1, 4 and their sqrt 5 -> -sqrt 5 conjugates for r = 2, 3: %s; "
          "on W_+ r = 1 vs 2: %s vs %s; on W_- %s vs %s"
          % (gal[1]["dimE"], bound(gdev), np.round(gal[1]["ratio_p"].real, 9) + 0.0, np.round(gal[2]["ratio_p"].real, 9) + 0.0,
             np.round(gal[1]["ratio_m"].real, 9) + 0.0, np.round(gal[2]["ratio_m"].real, 9) + 0.0))
    ok = (nG == 120 and bos_max <= 6 and spin_full == 240 and bos_full == 0 and worst < 1e-10 and sum_ok < 1e-10 and phase1
          and norb == 24 and strict == 0 and len(anti) == 4 and on_line and dims == [[4, 4, 4], [4, 4, 4]] and gdev < 1e-10)
    print("DECISIVE: the fibre-level statements hold: %s; the statements on B_{0,1}^act (x) Weil(5, r) and on O_27 (x) "
          "Weil(5, 1) are not decided (the base blocks are not defined on the card)" % ok)
    return ok


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
