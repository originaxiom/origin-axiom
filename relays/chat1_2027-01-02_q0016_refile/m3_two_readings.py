#!/usr/bin/env python3
"""The decisive script of the card that refiles Q0016 (P-879; main's M236). Data-free; standard library and numpy.

    python3 relays/chat1_2027-01-02_q0016_refile/m3_two_readings.py              # decisive: exit 0 when the claim holds
    python3 relays/chat1_2027-01-02_q0016_refile/m3_two_readings.py --control    # the failing control: must exit 1

THE CLAIM. For M3's floor F (defined below): (A) with one vector h read alike in both sectors, H_u = H_d = h.sigma, the
statement rho >= F is false, by an example in whole numbers and by a family with a proof; (B) with H_u = conj(h).sigma,
H_d = h.sigma no violation is found in the draws defined below, 120 000 general ones and 1 000 000 aimed at the part
t <= S, the only part of the floor in which the alignment |V33| counts.

PART A, exact. Gaussian integers as pairs of ints; no rounding anywhere but in the printed value of F.
  For h with h.h = 0, H = h.sigma has H^2 = 0 and rank 1, H = u v^T. For M = p q^T,
  Y_ab = Tr(sigma_a H sigma_b M)/2 = (q^T sigma_a u)(v^T sigma_b p)/2, of rank 1: rho = 0. Its left vector,
  (q^T sigma_a u)_a, does not know p, so with the same q in both sectors |V33| = 1, and s_L = 0, t = 0.
  Then S = sin(arccos(1/3)/2) = 1/sqrt(3) and F = S^2/(2(1+2S)) = (2 sqrt(3) - 3)/6 = 0.0773...
PART B, by draws: the samplers are written out in general() and aimed(); arrays of draws, the last axes the matrix.

It replaces m3_by_example.py, whose part A is taken over unchanged. A cold reader found that of its 120 000 draws
only 121 have t <= S in the conjugate reading. The first aim of this script gave 2 205 of a million
(second_run_out.txt) and missed its own bar of 10 000; the aim below was tuned on another seed (aim.py). In floating
point |V33| can come out 1 - 1e-16, its arccos 1.5e-8 and not 0, and F then misses its exact value by about 1e-9:
hence the bar of 1e-7 for the printed value. The exact counts are printed beside the decisive lines and not in them:
they can move by a few with the machine's linear algebra.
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
SIG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)


def evaluate(h, Mu, Md, alike):
    """rho, F, t, S, |V33| for arrays h (n, 3), M_u, M_d (n, 2, 2)"""
    tops, rho = [], 0.0
    for g, M in ((h if alike else h.conj(), Mu), (h, Md)):
        H = np.einsum("nk,kij->nij", g, SIG)
        U, s, _ = np.linalg.svd(0.5 * np.einsum("aij,njk,bkl,nli->nab", SIG, H, SIG, M, optimize=True))
        tops.append(U[:, :, 0])
        rho = np.maximum(rho, s[:, 1] / s[:, 0])
    a = np.minimum(1, abs(np.einsum("na,na->n", tops[0].conj(), tops[1])))
    ru, rd = (np.linalg.svd(M)[2][:, 0].conj() for M in (Mu, Md))
    sL = np.minimum(1, abs(ru[:, 0] * rd[:, 1] - ru[:, 1] * rd[:, 0]))
    r = np.minimum(1, abs((h * h).sum(1)) / (abs(h) ** 2).sum(1))
    t = r / (1 + np.sqrt(1 - r * r))
    S = np.sin(np.maximum(0, np.arccos((1 + sL) / (3 - sL)) - np.arccos(a)) / 2)
    F = np.where(t <= S / (2 * (1 + S)), S * S / (2 * (1 + 2 * S)),
                 np.where(t <= S, S * t / (1 + 2 * t), t * t / (1 + 2 * t)))
    return rho, F, t, S, a


def tools(rng):
    G = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)
    P = lambda n, lo, hi: 10 ** rng.uniform(lo, hi, size=n)

    def null(n, lo, hi):
        q, _ = np.linalg.qr(rng.normal(size=(n, 3, 2)))
        return q[:, :, 0] + 1j * q[:, :, 1] + P(n, lo, hi)[:, None] * G(n, 3)
    return G, P, null


def general(rng, n):
    """six modes, n draws each: see the card. G: entries x + iy, x and y standard normal"""
    G, P, null = tools(rng)

    def with_second(M, s2, vh=None):
        u, _, v = np.linalg.svd(M)
        v = v if vh is None else vh
        return u[:, :, :1] * v[:, :1] + s2[:, None, None] * u[:, :, 1:] * v[:, 1:]
    for mode in range(6):
        h, Mu, Md = G(n, 3), G(n, 2, 2), G(n, 2, 2)
        if mode == 1:
            h = null(n, -6, -1)
        elif mode == 2:
            h = rng.normal(size=(n, 3)) + 1j * P(n, -6, -1)[:, None] * rng.normal(size=(n, 3))
        elif mode == 3:
            Mu, Md = with_second(Mu, P(n, -6, -1)), with_second(Md, P(n, -6, -1))
        elif mode > 3:
            vh = np.linalg.svd(Mu)[2]
            Mu = with_second(Mu, rng.uniform(0, 0.3, n))
            Md = with_second(Md, rng.uniform(0, 0.3, n), vh if mode == 4 else vh[:, ::-1])
        yield h, Mu, Md


def aimed(rng, n, blocks):
    """near a null h and with nearly one right vector: h = e1 + i e2 + 10^U(-3,0) g; M_f = p_f w_f^T + x_f e^(i phi_f)
    p'_f w'_f^T, x_f from U(0,1), phi_f from U(0, 2 pi), v' = (-conj(v_2), conj(v_1)); p_f, w_u of entries G scaled to
    length 1, w_d = w_u + 10^U(-3,0) y scaled to length 1, y of entries G"""
    G, P, null = tools(rng)
    unit = lambda x: x / np.linalg.norm(x, axis=1)[:, None]
    other = lambda v: np.stack([-v[:, 1].conj(), v[:, 0].conj()], 1)
    for _ in range(blocks):
        wu, out = unit(G(n, 2)), []
        for w in (wu, unit(wu + P(n, -3, 0)[:, None] * G(n, 2))):
            p, x = unit(G(n, 2)), rng.uniform(0, 1, n) * np.exp(2j * np.pi * rng.uniform(size=n))
            out.append(p[:, :, None] * w[:, None, :] + x[:, None, None] * other(p)[:, :, None] * other(w)[:, None, :])
        yield (null(n, -3, 0),) + tuple(out)


def count(draws, times=1.0):
    """for each reading: draws, those with t <= S, those below times F - 1e-9, and these with t <= S"""
    c = {False: np.zeros(4, int), True: np.zeros(4, int)}
    for s in draws:
        for alike in c:
            rho, F, t, S, _ = evaluate(*s, alike)
            low, part = rho < times * F - 1e-9, t <= S
            c[alike] += [len(t), (part & (S > 0)).sum(), low.sum(), (low & part).sum()]
    return c


def main(control):
    tag, times = ("control: ", 200.0) if control else ("DECISIVE: ", 1.0)
    ex, fam, F = exact(*EXAMPLE, alike=not control), family(500, 1), (2 * 3 ** 0.5 - 3) / 6
    arr = [np.array([[[complex(*x) for x in r] for r in m]]) for m in EXAMPLE[1:]]
    num = [float(x[0]) for x in evaluate(np.array([[complex(*x) for x in EXAMPLE[0]]]), *arr, not control)]
    print(tag + "A, one vector alike: h = (1, i, 0), M_u = [1 0; 0 0], M_d = [1 0; 1 0]: " +
          ", ".join("%s %s" % kv for kv in ex.items()))
    print(tag + "A: there F = (2 sqrt(3) - 3)/6 = %.6f; in floating point rho %.6f, F %.6f" % (F, num[0], num[1]))
    print(tag + "A: of 500 integer members of the family, rho = 0, |V33| = 1, s_L = 0 and t = 0 exactly on %d" % fam)
    c1 = count(general(np.random.default_rng(20270102), 20000), times)
    c2 = count(aimed(np.random.default_rng(20270103), 50000, 20), times)
    for name, c, part, low in (("general", c1, 100, 10), ("aimed", c2, 15000, 1000)):
        for alike, what in ((False, "the conjugate reading"), (True, "one vector alike")):
            n, p, v, vp = c[alike]
            print("counted: %s draws, %s: %d with t <= S, %d below the floor, %d of these with t <= S"
                  % (name, what, p, v, vp))
            print(tag + "B, %s draws, %s: %d draws; more than %d with t <= S: %s; %s"
                  % (name, what, n, part, p > part, "more than %d below the floor: %s" % (low, vp > low) if alike
                     else "below the floor: %s" % ("none" if v == 0 else "some")))
    okA = all(ex.values()) and fam == 500 and abs(num[1] - F) < 1e-7 and num[0] < 1e-9
    okB = c1[False][2] == 0 and c2[False][2] == 0 and c2[False][1] > 15000 and c2[True][3] > 1000
    print(tag + "part A: %s; part B: %s" % tuple("holds" if x else "FAILS" for x in (okA, okB)))
    if control:
        return 1 if not okA and not okB and c2[False][3] > 0 else 3      # each half has to fail by itself
    return 0 if okA and okB else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:] == ["--control"]))
