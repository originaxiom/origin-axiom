#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0270 (fam3-v1-high-01; refiles the exact theorems of Q0030): the Klein-four section and its
3-adic height, the layers of the tower's groups to modulo 2187, the diagonal Weil bundles' index, and the curved normal form's vanishing mixed
derivatives. This seat's own code (numpy, sympy, mpmath); nothing of the producer's is read or run, nor any code of B2013 to B2017.

    python3 relays/chat1_2026-12-24_peer_q0270/q0270_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-24_peer_q0270/q0270_check.py --control    # each plant in turn; exits 1 if all are caught

THE CONDITION, written before the first run (definitions are the card's). The card holds where this seat checks it iff:
  H1. For k = 3 to 6, in a = x/3: the four even sign changes keep O_{3^k}, L and R normalise them; every point is one sign change of exactly one
      point with a_1 = a_2 = 1 mod 3; those points are 2 x 9^(k-2) in number, one for each (a_3 mod 3 in {1, 2}, b_1, b_2 mod 3^(k-2)).
      BY HAND: K_k acts trivially modulo 9, so it keeps a mod 3, and no sign change but the identity does; so K_k acts faithfully on the
      quotient by the sign changes.
  H2. The height a_3 = eps + 3 Phi(b_1, b_2) solves the quadric; the Taylor coefficients of a_3 in (a_1 - 1, a_2 - 1) are 3-adic integers to
      total degree 6 for both eps (BY HAND to every degree: they involve only the square root of 9 u - 4 v, u and v polynomials, of value 1 at
      the base point, and halves). So the coefficient of b^alpha in Phi has 3-adic valuation at least |alpha| - 1.
  H3. 2 d + 1 - v_3(d!) = 3, 5, 6, 8, 10, 11 for d = 1 to 6, so 4 and 7 are missing.
  H4. ker(G_7 -> G_2), by sifting on the 472392 points of O_2187, has layers of ranks 2, 2, 3, 7, 7 at k = 3 to 7, so |G_7| = 24 x 3^21 =
      251048476872; cubing sends the layer 3 onto the layer 4 (rank 2) and the layer 6 onto the layer 7 (rank 7).
  H5. For N = 3^m, m = 1, 2, 3, and k = 3, 4, 5: G = C_tr (x) g_3 has G^3 = 1 and d_1 - d_2 = 6; O_27 (x) Weil(3): (72, 75, 69); O_27 (x) Weil(5): (118, 121,
      121), index 0; at r = 0 the index is 0. On O_27 (x) Weil(N), N = 3, 5, 9, exactly modulo a prime with the roots of unity needed: W_+(L) commutes
      with W_-(R) and with W_-(L^-1).
  H6. At 60 digits: tr J = 5 on RL and 18 on RRLL at the card's fixed points, det J = 1; along the normal form both mixed second derivatives of
      V_per vanish (below 1e-45) for both; along the eigenvectors alone RRLL's holomorphic one is ln 2 (276 - 52 i), and RL's are 0 too.
PLANTS: the undivided valuation 2 d + 1 (H3); the third power of L in place of a cube in the layer map (H4, at k = 4 only); r = 2 called r = 1 in the
index (H5); the normal form's second-order term left out on RRLL (H6).
NOT CHECKED: "bijective Lazard cubing" beyond ranks; the trace moments (their values are not on the card); the card's countercheck and seals.
"""
import itertools
import math
import os
import sys

import mpmath as mp
import numpy as np
import sympy as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tower import Filtered, Tower, kernel  # noqa: E402

mp.mp.dps = 60


def h1():
    ok = True
    for k in range(3, 7):
        T = Tower(k)
        a = T.pts // 3
        n = 3 ** (k - 1)
        V = []
        for s in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)):
            V.append(T.perm(3 * ((a * np.array(s)) % n)))
        keys = {v.tobytes() for v in V}
        ok &= len(keys) == 4 and all(T.o(g, v, T.inv(g)).tobytes() in keys for g in (T.L, T.R) for v in V)
        S = np.flatnonzero((a[:, 0] % 3 == 1) & (a[:, 1] % 3 == 1))
        ok &= len(S) == 2 * 9 ** (k - 2) and len(np.unique(np.concatenate([v[S] for v in V]))) == T.size == 4 * len(S)
        lab = {(int(x[2] % 3), int((x[0] - 1) // 3), int((x[1] - 1) // 3)) for x in a[S]}
        ok &= len(lab) == len(S) and {q[0] for q in lab} == {1, 2}
    return bool(ok)


def h2():
    x, y, t = sp.symbols("x y t")
    ok = True
    for sg, eps in ((-1, 1), (1, 2)):
        a1, a2 = 1 + t * x, 1 + t * y
        a3 = (3 * a1 * a2 + sg * sp.sqrt(9 * a1 ** 2 * a2 ** 2 - 4 * a1 ** 2 - 4 * a2 ** 2)) / 2
        ok &= sp.simplify(a3.subs(t, 0)) == eps and sp.simplify(sp.expand(a1 ** 2 + a2 ** 2 + a3 ** 2 - 3 * a1 * a2 * a3)) == 0
        ser = sp.Poly(sp.expand(sp.series(a3, t, 0, 7).removeO()), t, x, y)
        ok &= all(sp.Rational(c).q % 3 != 0 for c in ser.coeffs()) and ser.degree(t) == 6
    return bool(ok)


def h3(plant=None):
    v3 = lambda n: 0 if n % 3 else 1 + v3(n // 3)
    w = [2 * d + 1 - (0 if plant == "undivided" else v3(math.factorial(d))) for d in range(1, 7)]
    return w == [3, 5, 6, 8, 10, 11] and [k for k in range(3, 9) if k not in w] == [4, 7]


def layers(k, plant=None):
    T = Tower(k)
    n, gens = kernel(T, 2)
    seen, u = set(), []
    for g in gens:
        if g.tobytes() not in seen:
            seen.add(g.tobytes())
            u.append(g)
    F = Filtered(T, u, 2, (T.L, T.R))
    lay = F.layers()

    def cubing(j):
        """the rank at level j + 1 of the cubes of the basis elements of layer j"""
        rows = []
        for (l, b, _, _) in F.basis:
            if l == j:
                c = T.pw(b, 3) if plant != "L^3" else T.o(b, T.pw(T.L, 0))
                rows.append(T.vector(c, j + 1) if T.level(c) >= j else np.zeros(3 * T.size, dtype=np.int8))
        return rank3(np.array(rows))
    return T.size, n, lay, n * F.order, cubing


def rank3(M):
    M, r = M.copy() % 3, 0
    for i in range(M.shape[0]):
        nz = np.flatnonzero(M[i])
        if not len(nz):
            continue
        c = nz[0]
        if M[i, c] == 2:
            M[i] = (2 * M[i]) % 3
        for j in range(i + 1, M.shape[0]):
            if M[j, c]:
                M[j] = (M[j] - M[j, c] * M[i]) % 3
        r += 1
    return r


def h4(plant=None):
    if plant:
        T = layers(4, plant)
        return T[4](3) == 2
    size, n, lay, order, cubing = layers(7)
    rep = (size, n, lay, order, cubing(3), cubing(6))
    return rep == (472392, 24, {3: 2, 4: 2, 5: 3, 6: 7, 7: 7}, 251048476872, 2, 7) and order == 24 * 3 ** 21, rep


def weil(N, r, zeta, inverse, conj):
    """the card's matrices over any ring: zeta a list of the N-th roots, inverse the inversion of a scalar"""
    i2 = (N + 1) // 2
    L = np.array([[zeta[(r * i2 * j * j) % N] if i == j else 0 for j in range(N)] for i in range(N)])
    if r % N == 0:
        one = np.array([[1 if i == j else 0 for j in range(N)] for i in range(N)])
        return one, one, one, one
    g = sum(zeta[(-r * i2 * b * b) % N] for b in range(N))
    S = np.array([[inverse(g) * zeta[(r * a * c) % N] for c in range(N)] for a in range(N)])
    Sd = np.array([[inverse(conj_g(N, r, zeta, i2)) * zeta[(-r * a * c) % N] for a in range(N)] for c in range(N)])
    Ld = np.array([[zeta[(-r * i2 * j * j) % N] if i == j else 0 for j in range(N)] for i in range(N)])
    return L, Ld, S, Sd


def conj_g(N, r, zeta, i2):
    return sum(zeta[(r * i2 * b * b) % N] for b in range(N))


def h5(plant=None):
    fix = {}
    for k in (3, 4, 5):
        T = Tower(k)
        fix[k] = (T.size, int((T.C == T.id).sum()), int((T.o(T.C, T.C) == T.id).sum()))
    w = np.exp(2j * np.pi / 3)

    def dims(k, N, r):
        z = [np.exp(2j * np.pi * a / N) for a in range(N)]
        L, Ld, S, Sd = weil(N, r, z, lambda x: 1 / x, None)
        if r % N == 0:
            g = np.eye(N, dtype=complex)
        else:
            R = S @ Ld @ Sd
            g = S @ S @ np.conj(R.T) @ L
        n, f1, f2 = fix[k]
        t = [n * N, f1 * np.trace(g), f2 * np.trace(g @ g)]
        cube = np.abs(g @ g @ g - np.eye(N)).max() < 1e-9
        d = [sum(w ** (-q * j) * t[j] for j in range(3)) / 3 for q in range(3)]
        assert all(abs(x - round(x.real)) < 1e-6 for x in d)
        return [round(x.real) for x in d], cube
    r1 = 2 if plant == "r = 2" else 1
    table = {(k, 3 ** m): dims(k, 3 ** m, r1) for k in (3, 4, 5) for m in (1, 2, 3)}
    ok = all(d[1] - d[2] == 6 and c for d, c in table.values()) and table[(3, 3)][0] == [72, 75, 69]
    d5 = dims(3, 5, r1)
    ok &= d5 == ([118, 121, 121], True) and all(dims(3, N, 0)[0][1] == dims(3, N, 0)[0][2] for N in (3, 5))
    if plant:
        return ok
    com = {}
    T = Tower(3)
    for N in (3, 5, 9):
        l = 3 * N // math.gcd(3, N)
        p = next(q for q in range(10 ** 6 // l * l + 1, 10 ** 7, l) if sp.isprime(q))
        z = next(x for x in (pow(a, (p - 1) // N, p) for a in range(2, 99)) if all(pow(x, N // f, p) != 1 for f in sp.primefactors(N)))
        zs = [pow(z, a, p) for a in range(N)]
        L, Ld, S, Sd = weil(N, 1, zs, lambda x: pow(int(x) % p, -1, p), None)
        L, Ld, S, Sd = (np.array(M, dtype=object) % p for M in (L, Ld, S, Sd))
        L, Ld, S, Sd = (M.astype(np.int64) for M in (L, Ld, S, Sd))
        mul = lambda *Ms: __import__("functools").reduce(lambda A, B: A @ B % p, Ms)
        R, Rd = mul(S, Ld, Sd), mul(S, L, Sd)
        g = mul(S, S, Rd, L)
        gi = mul(g, g)
        assert (mul(g, gi) == np.eye(N, dtype=np.int64)).all()
        P = lambda q: (lambda A: (A.__setitem__((q, np.arange(T.size)), 1), A)[1])(np.zeros((T.size, T.size), dtype=np.int64))
        G, Gi, LT, LTi, RT = np.kron(P(T.C), g), np.kron(P(T.inv(T.C)), gi), np.kron(P(T.L), L), np.kron(P(T.inv(T.L)), Ld), np.kron(P(T.R), R)
        sym = lambda A: (A + mul(G, A, Gi) + mul(Gi, A, G)) % p
        Wp, Wm, Wi = sym(LT), sym(RT), sym(LTi)
        com[N] = bool((mul(Wp, Wm) == mul(Wm, Wp)).all() and (mul(Wp, Wi) == mul(Wi, Wp)).all())
    return ok and all(com.values()), {str(q): d[0] for q, d in table.items()}, d5[0], com, {N: dims(3, N, 2)[0] for N in (3, 9)}


class Jet:
    """a + b xi + c eta + d xi eta, modulo xi^2 and eta^2"""

    def __init__(s, a, b=0, c=0, d=0):
        s.v = [mp.mpc(q) for q in (a, b, c, d)]

    def __add__(s, t):
        t = t if isinstance(t, Jet) else Jet(t)
        return Jet(*[x + y for x, y in zip(s.v, t.v)])
    __radd__ = __add__

    def __mul__(s, t):
        t = t if isinstance(t, Jet) else Jet(t)
        a, b, c, d = s.v
        e, f, g, h = t.v
        return Jet(a * e, a * f + b * e, a * g + c * e, a * h + d * e + b * g + c * f)
    __rmul__ = __mul__

    def inv(s):
        a, b, c, d = s.v
        return Jet(1 / a, -b / a ** 2, -c / a ** 2, -d / a ** 2 + 2 * b * c / a ** 3)


FL = lambda u, v: ((u * (v * v + 1).inv(), u * v * (v * v + 1).inv()), v * v * (v * v + 1).inv())
FR = lambda u, v: ((u * v * (u * u + 1).inv(), v * (u * u + 1).inv()), (u * u + 1).inv())


def mixed(w):
    """d^2 D / d xi d eta and d^2 D / d xi d conj(eta), D the Bloch-Wigner function, along the holomorphic jet w"""
    a, b, c, d = w.v
    la, lb = mp.log(abs(a)), mp.log(abs(1 - a))
    D1 = (-la / (1 - a) - lb / a) / 2j
    D2 = (-la / (1 - a) ** 2 + lb / a ** 2) / 2j
    ac = mp.conj(a)
    D11 = (-1 / (2 * ac * (1 - a)) + 1 / (2 * (1 - ac) * a)) / 2j
    return D2 * b * c + D1 * d, D11 * b * mp.conj(c)


def h6(plant=None):
    s3 = mp.sqrt(3)
    z2 = mp.sqrt(2) * (1 + 1j)
    y2 = mp.sqrt(mp.mpc(2, 2))
    x2 = -y2 * z2 ** 3 / 8
    cases = {"RL": ((1 - 1j * s3) / 2, mp.mpc(1)), "RRLL": (x2 / z2, y2 / z2)}
    out, ok = {}, True
    for word, (u0, v0) in cases.items():
        def run(ju, jv, seq):
            h = o = mp.mpc(0)
            for q in seq:
                (ju, jv), w = (FL if q == "L" else FR)(ju, jv)
                m = mixed(w)
                h, o = h + m[0], o + m[1]
            return ju, jv, h, o
        good = None
        for seq in (word, word[::-1]):                                       # the word read from either end; the card's point must be fixed
            a, b, _, _ = run(Jet(u0), Jet(v0), seq)
            if abs(a.v[0] - u0) + abs(b.v[0] - v0) < mp.mpf(10) ** -50:
                good = seq
                break
        if good is None:
            return False, {"no fixed point": word}
        a, b, _, _ = run(Jet(u0, 1, 0), Jet(v0, 0, 1), good)
        Jm = mp.matrix([[a.v[1], a.v[2]], [b.v[1], b.v[2]]])
        tr, det = Jm[0, 0] + Jm[1, 1], Jm[0, 0] * Jm[1, 1] - Jm[0, 1] * Jm[1, 0]
        sq = mp.sqrt(tr ** 2 - 4)
        lam = ((tr + sq) / 2, (tr - sq) / 2)
        e = [(Jm[0, 1], x - Jm[0, 0]) for x in lam]
        a, b, hl, ol = run(Jet(u0, e[0][0], e[1][0]), Jet(v0, e[0][1], e[1][1]), good)
        D2F = mp.matrix([a.v[3], b.v[3]])
        P11 = mp.lu_solve(mp.eye(2) - Jm, D2F)
        if plant and word == "RRLL":
            P11 = mp.matrix([0, 0])
        a, b, hn, on = run(Jet(u0, e[0][0], e[1][0], P11[0]), Jet(v0, e[0][1], e[1][1], P11[1]), good)
        small = lambda x: abs(x) < mp.mpf(10) ** -45
        ok &= small(tr - {"RL": 5, "RRLL": 18}[word]) and small(det - 1) and small(hn) and small(on)
        lin = mp.log(2) * mp.mpc(276, -52) if word == "RRLL" else 0
        ok &= small(hl - lin) and (word == "RRLL" or small(ol))
        out[word] = dict(read=good, linear=(mp.nstr(hl / mp.log(2), 12), mp.nstr(ol, 5)), curved=(mp.nstr(abs(hn), 3), mp.nstr(abs(on), 3)))
    return bool(ok), out


def main():
    if "--control" in sys.argv:
        got = {"undivided valuation": not h3("undivided"), "no cube": not h4("L^3"), "r = 2 called 1": not h5("r = 2"), "no second-order term": not h6("flat")[0]}
        print("CONTROL: each planted fault fails its line:", all(got.values()), got)
        return 1 if all(got.values()) else 0
    a5, a6, a4 = h5(), h6(), h4()
    print("  report: layers: points, |G_2|, ranks, |G_7|, cubing ranks:", a4[1])
    print("  report: Weil bundles (k, N): sector dimensions:", a5[1], "| N = 5:", a5[2], "| commuting:", a5[3], "| r = 2:", a5[4])
    print("  report: normal form:", a6[1])
    r = {"H1": h1(), "H2": h2(), "H3": h3(), "H4": a4[0], "H5": a5[0], "H6": a6[0]}
    for k, v in r.items():
        print("DECISIVE: %s holds: %s" % (k, bool(v)))
    print("DECISIVE: VERDICT: the card holds where this seat checks it (H1 to H6): %s" % all(r.values()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
