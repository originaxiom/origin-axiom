#!/usr/bin/env python3
"""The decisive script of the card that refiles Q0016 (P-879; main's M236). Data-free; standard library and numpy.

    python3 relays/chat1_2027-01-02_q0016_refile/m3_by_example.py              # decisive: exit 0 when the claim holds
    python3 relays/chat1_2027-01-02_q0016_refile/m3_by_example.py --control    # the failing control: must exit 1

THE CLAIM. For M3's floor F (defined below): (A) with one Higgs read alike in both sectors, H_u = H_d = h.sigma, the
statement rho >= F is false, by an example in whole numbers and by a family with a proof; (B) with H_u = conj(h).sigma,
H_d = h.sigma no violation is found in 120 000 draws of the sampler defined below.

PART A, exact. Gaussian integers as pairs of ints; no rounding anywhere but in the printed value of F.
  For h with h.h = 0, H = h.sigma has H^2 = 0 and rank 1, H = u v^T. For M = p q^T,
  Y_ab = Tr(sigma_a H sigma_b M)/2 = (q^T sigma_a u)(v^T sigma_b p)/2, of rank 1: rho = 0. Its left vector,
  (q^T sigma_a u)_a, does not know p, so with the same q in both sectors |V33| = 1, and s_L = 0, t = 0.
  Then S = sin(arccos(1/3)/2) = 1/sqrt(3) and F = S^2/(2(1+2S)) = (2 sqrt(3) - 3)/6 = 0.0773...
PART B, by draws: the six modes are written out in sample().

FIRST RUN (first_run_out.txt): verdict FAILS by this script's own bar. In floating point |V33| comes out 1 - 1e-16, its
arccos is 1.5e-8 and not 0, and F misses its exact value by 1.2e-9; the bar was 1e-9 and is 1e-7. Nothing else changed.
"""
import itertools
import sys

import numpy as np

# ---------- part A: exact, over the Gaussian integers
Z, O, I_ = (0, 0), (1, 0), (0, 1)
neg = lambda x: (-x[0], -x[1])
add = lambda x, y: (x[0] + y[0], x[1] + y[1])
mul = lambda x, y: (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])
conj = lambda x: (x[0], -x[1])
PAULI = (((Z, O), (O, Z)), ((Z, neg(I_)), (I_, Z)), ((O, Z), (Z, neg(O))))


def mm(A, B):
    return tuple(tuple(add(mul(A[i][0], B[0][j]), mul(A[i][1], B[1][j])) for j in (0, 1)) for i in (0, 1))


def higgs(h):
    return tuple(tuple(add(add(mul(h[0], PAULI[0][i][j]), mul(h[1], PAULI[1][i][j])), mul(h[2], PAULI[2][i][j]))
                       for j in (0, 1)) for i in (0, 1))


def twoY(H, M):
    """2 Y_ab = Tr(sigma_a H sigma_b M)"""
    out = []
    for a in range(3):
        row = []
        for b in range(3):
            T = mm(mm(PAULI[a], H), mm(PAULI[b], M))
            row.append(add(T[0][0], T[1][1]))
        out.append(tuple(row))
    return tuple(out)


def rank_one(Y):
    minors = all(add(mul(Y[i][k], Y[j][l]), neg(mul(Y[i][l], Y[j][k]))) == Z
                 for i, j in itertools.combinations(range(3), 2) for k, l in itertools.combinations(range(3), 2))
    return minors and any(x != Z for r in Y for x in r)


def parallel(x, y):
    """two non-zero vectors over the Gaussian integers span one line"""
    return all(add(mul(x[i], y[j]), neg(mul(x[j], y[i]))) == Z for i, j in itertools.combinations(range(len(x)), 2))


def column(Y):
    return next(c for c in zip(*Y) if any(x != Z for x in c))


def row(M):
    return next(r for r in M if any(x != Z for x in r))


def det2(M):
    return add(mul(M[0][0], M[1][1]), neg(mul(M[0][1], M[1][0])))


def exact(h, Mu, Md, alike=True):
    """the four facts that make (rho, |V33|, s_L, t) = (0, 1, 0, 0): each True or False"""
    hh = add(add(mul(h[0], h[0]), mul(h[1], h[1])), mul(h[2], h[2]))
    hu = h if alike else tuple(conj(x) for x in h)
    Yu, Yd = twoY(higgs(hu), Mu), twoY(higgs(h), Md)
    both = rank_one(Yu) and rank_one(Yd)
    return {"rho = 0": both, "|V33| = 1": both and parallel(column(Yu), column(Yd)),
            "s_L = 0": det2(Mu) == Z and det2(Md) == Z and parallel(row(Mu), row(Md)), "t = 0": hh == Z}


EXAMPLE = ((O, I_, Z), ((O, Z), (Z, Z)), ((O, Z), (O, Z)))      # h = (1, i, 0), M_u = [1 0; 0 0], M_d = [1 0; 1 0]


def family(n, seed):
    """n integer members: h = (m^2 - k^2, i (m^2 + k^2), 2 m k), M_f = p_f q^T with one q"""
    r = np.random.default_rng(seed)
    g = lambda: (int(r.integers(-9, 10)), int(r.integers(-9, 10)))
    good = made = 0
    while made < n:
        m, k, p1, p2, q = g(), g(), (g(), g()), (g(), g()), (g(), g())
        if (m == Z and k == Z) or any(all(x == Z for x in v) for v in (p1, p2, q)):
            continue
        h = (add(mul(m, m), neg(mul(k, k))), mul(I_, add(mul(m, m), mul(k, k))), mul((2, 0), mul(m, k)))
        good += all(exact(h, *(tuple(tuple(mul(x, y) for y in q) for x in p) for p in (p1, p2))).values())
        made += 1
    return good


# ---------- part B: by draws
SIG = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]


def floor(t, sL, a):
    gap = np.arccos(min(1.0, (1 + sL) / (3 - sL))) - np.arccos(min(1.0, a))
    S = np.sin(gap / 2) if gap > 0 else 0.0
    if t <= S / (2 * (1 + S)):
        return S * S / (2 * (1 + 2 * S))
    return S * t / (1 + 2 * t) if t <= S else t * t / (1 + 2 * t)


def evaluate(h, Mu, Md, alike):
    """rho, F, t, |V33|"""
    Y = [0.5 * np.einsum("aij,jk,bkl,li->ab", np.array(SIG), np.tensordot(g, np.array(SIG), 1), np.array(SIG), M)
         for g, M in ((h if alike else np.conj(h), Mu), (h, Md))]
    (Uu, su, _), (Ud, sd, _) = (np.linalg.svd(y) for y in Y)
    ru, rd = (np.linalg.svd(M)[2][0].conj() for M in (Mu, Md))
    r = min(1.0, abs(h @ h) / np.vdot(h, h).real)
    t, a = r / (1 + np.sqrt(1 - r * r)), abs(np.vdot(Uu[:, 0], Ud[:, 0]))
    return max(su[1] / su[0], sd[1] / sd[0]), floor(t, abs(ru[0] * rd[1] - ru[1] * rd[0]), a), t, a


def sample(rng, mode):
    """G: entries x + iy with x, y standard normal. SVD factors u, v^dagger of a G matrix where a mode names them.
    0: h, M_u, M_d all G.  1: h = e1 + i e2 + 10^U(-6,-1) G, e1, e2 random real orthonormal.  2: h = real normal +
    i 10^U(-6,-1) real normal.  3: both M with singular values (1, 10^U(-6,-1)).  4, 5: both M with singular values
    (1, U(0,0.3)), their v^dagger equal (4) or with its rows exchanged in M_d (5), so that s_L is 0 or 1"""
    G = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)
    h, Mu, Md = G(3), G(2, 2), G(2, 2)
    if mode == 1:
        q, _ = np.linalg.qr(rng.normal(size=(3, 2)))
        h = q[:, 0] + 1j * q[:, 1] + 10 ** rng.uniform(-6, -1) * G(3)
    elif mode == 2:
        h = rng.normal(size=3) + 1j * 10 ** rng.uniform(-6, -1) * rng.normal(size=3)
    elif mode == 3:
        Mu, Md = ((lambda s: s[0] @ np.diag([1, 10 ** rng.uniform(-6, -1)]) @ s[2])(np.linalg.svd(M)) for M in (Mu, Md))
    elif mode > 3:
        (u, _, vh), (u2, _, _) = np.linalg.svd(Mu), np.linalg.svd(Md)
        Mu = u @ np.diag([1, rng.uniform(0, 0.3)]) @ vh
        Md = u2 @ np.diag([1, rng.uniform(0, 0.3)]) @ (vh if mode == 4 else vh[::-1])
    return h, Mu, Md


def draws(n, seed, times=1.0):
    rng = np.random.default_rng(seed)
    bad = {False: 0, True: 0}
    for k in range(n):
        s = sample(rng, k % 6)
        for alike in bad:
            rho, F, _, _ = evaluate(*s, alike)
            bad[alike] += rho < times * F - 1e-9
    return bad


def main(control):
    ex = exact(*EXAMPLE, alike=not control)
    fam = family(500, 1)
    F = (2 * 3 ** 0.5 - 3) / 6
    num = evaluate(*(np.array([[complex(*x) for x in r] for r in m] if isinstance(m[0][0], tuple) else
                              [complex(*x) for x in m]) for m in EXAMPLE), not control)
    bad = draws(6000 if control else 120000, 20270102, 4.0 if control else 1.0)
    tag = "control: " if control else "DECISIVE: "
    print(tag + "A, one Higgs alike: h = (1, i, 0), M_u = [1 0; 0 0], M_d = [1 0; 1 0]: " +
          ", ".join("%s %s" % kv for kv in ex.items()))
    print(tag + "A: there F = (2 sqrt(3) - 3)/6 = %.6f; in floating point rho %.6f, F %.6f" % (F, num[0], num[1]))
    print(tag + "A: of 500 integer members of the family, rho = 0, |V33| = 1, s_L = 0 and t = 0 exactly on %d" % fam)
    print(tag + "B, the conjugate reading: %d draws, %d below F - 1e-9" % (6000 if control else 120000, bad[False]))
    print(tag + "the same draws with one Higgs alike: %d below F - 1e-9" % bad[True])
    ok = all(ex.values()) and fam == 500 and abs(num[1] - F) < 1e-7 and num[0] < 1e-9 and bad[False] == 0
    print(tag + "verdict: %s" % ("the claim holds" if ok else "the claim FAILS"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:] == ["--control"]))
