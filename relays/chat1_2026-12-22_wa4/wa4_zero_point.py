#!/usr/bin/env python3
"""W-A4: frame C's coupling at w = 0, its law, the invariant part, the up wedge and the charges under tau -> tau + 1.
Data-free. The conditions, the expectations (A1 to A4, B1, B2, D1 to D3, E1, E2), the plants and the answer to part C are
in relays/cards/CHAT1_W-A4_the_zero_point_the_up_wedge_and_the_shift.md, committed at aeab00150 before this script.

This seat's own code, from the closed forms on the card: level-2 theta vectors, the channel norms by an Ewald sum, 40
digits. Main's B2029, B2030, B2032 and B2033 were not opened. The end's table is read from two JSON files given on the
command line (B1927's grid.json, B1667's the_canonical_cusp.json), used only for L_2 at the two base points.

    python3 -I -u wa4_zero_point.py <grid.json> <the_canonical_cusp.json>
"""
import itertools
import json
import os
import sys

import mpmath as mp
import numpy as np

mp.mp.dps = 40
HERE = os.path.dirname(os.path.abspath(__file__))
pi, I = mp.pi, mp.mpc(0, 1)
CHARGE = {"Q": 1, "u": -4, "d": 2, "L": -3, "e": 6}
SECT = {"up": ("Q", "u"), "down": ("Q", "d"), "lep": ("L", "e")}
PTS = [(a, b) for a in range(5) for b in range(5)]
PTS24 = [w for w in PTS if w != (0, 0)]
z5 = lambda k: mp.expjpi(mp.mpf(2) * (k % 5) / 5)


def say(*a):
    print(*a, flush=True)


# ---------------------------------------------------------------- the frame
def theta(a, b, T, u=0):
    c, n, tot, K = mp.mpf(a), 0, mp.mpc(0), int(mp.sqrt((mp.mp.dps + 10) * mp.log(10) / (pi * mp.im(T)))) + 4
    c0 = int(mp.nint(-c))
    for n in range(c0 - K, c0 + K + 1):
        tot += mp.exp(I * pi * T * (n + c) ** 2 + 2 * I * pi * (n + c) * (u + b))
    return tot


def th_const(t):
    h = mp.mpf(1) / 2
    return theta(h, 0, t), theta(0, 0, t), theta(0, h, t)


def t1prime(t):
    a, b, c = th_const(t)
    return pi * a * b * c


def th1(u, t):
    h = mp.mpf(1) / 2
    return -theta(h, h, t, u)


def vec(a, b, t):
    return theta(a, 2 * b, 2 * t), -I * theta(a + mp.mpf(1) / 2, 2 * b, 2 * t)


# eps C_s for s = 1, i, j, k (C in SU(2): i = diag(i, -i), j = [[0, 1], [-1, 0]], k = i j; eps = j)
EC = {"1": ((0, 1), (-1, 0)), "i": ((0, -I), (-I, 0)), "j": ((-1, 0), (0, -1)), "k": ((I, 0), (0, -I))}
HALF = {"1": (0, 0), "i": (0, mp.mpf(1) / 2), "j": (mp.mpf(1) / 2, 0), "k": (mp.mpf(1) / 2, mp.mpf(1) / 2)}


def residues(x, y, t):
    vx, vy, d = vec(*x, t), vec(*y, t), t1prime(t)
    return {s: sum(vx[m] * M[m][n] * vy[n] for m in range(2) for n in range(2)) / d for s, M in EC.items()}


def c_norm(r, s, t):
    """the regularised norm of the unit-residue section of twist zeta = r tau + s: int |f|^2 = 2 pi log(1/eps) + c"""
    A = mp.im(t)
    ze, t0, tot = r * t + s, pi / A, mp.mpf(0)
    K = int(mp.sqrt((mp.mp.dps + 8) * mp.log(10) / (pi * A * min(1, 1)))) + 3
    K2 = int(mp.sqrt((mp.mp.dps + 8) * mp.log(10) * A / pi)) + 4
    for m in range(-K, K + 1):
        for n in range(-K2 - int(abs(m * mp.re(t))) - 1, K2 + int(abs(m * mp.re(t))) + 2):
            k2 = abs(m * t + n + ze) ** 2
            tot += A * mp.exp(-t0 * k2) / k2
            if (m, n) != (0, 0):
                mu = m * t + n
                ch = mp.exp((pi / A) * (mp.conj(ze) * mu - ze * mp.conj(mu)))
                tot += mp.re(ch) * pi * mp.e1(pi * abs(mu) ** 2 / A)
    return tot - pi * mp.euler - 2 * pi * mp.log(pi) + 2 * pi * mp.log(A) + pi * mp.log(t0)


def a0_abs(r, s, t):
    ze = r * t + s
    h = mp.mpf(10) ** (-mp.mp.dps // 3)
    d = (th1(ze + h, t) - th1(ze - h, t)) / (2 * h) if False else mp.diff(lambda u: th1(u, t), ze)
    return abs(d / th1(ze, t) + 2 * I * pi * r)


def weights(q1, q2, a, b, t, L):
    """u_s = sqrt(N_s) R_s for the pair of twists q1 w, q2 w at w = a tau + b"""
    R = residues((q1 * a, q1 * b), (q2 * a, q2 * b), t)
    u = {}
    for s in EC:
        if abs(R[s]) < mp.mpf(10) ** (-mp.mp.dps + 12):
            u[s] = mp.mpc(0)
            continue
        r_, s_ = (q1 + q2) * a + HALF[s][0], (q1 + q2) * b + HALF[s][1]
        r_, s_ = r_ - mp.nint(r_), s_ - mp.nint(s_)
        N = 2 * pi * L + c_norm(r_, s_, t) - pi * a0_abs(r_, s_, t) ** 2 * mp.exp(-2 * L)
        if N <= 0:
            raise SystemExit("negative weight at %s" % ((q1, q2, a, b),))
        u[s] = mp.sqrt(N) * R[s]
    return u


def higgs(t):
    """the Serre derivative (weight -1/2) of the residues at w = 0"""
    a, b, c = th_const(t)
    d = pi * a * b * c
    return (-a ** 2 / d * (b ** 4 + c ** 4) / 12, c ** 2 / d * (a ** 4 + b ** 4) / 12, I * b ** 2 / d * (a ** 4 - c ** 4) / 12)


def build(u, s):
    """Y = u s^T + s u^T - (s.u) 1 + u_1 [s], generation order (j, i, k)"""
    o = (1, 0, 2)
    U, dot = (u["i"], u["j"], u["k"]), u["i"] * s[0] + u["j"] * s[1] + u["k"] * s[2]
    cr = ((0, -s[2], s[1]), (s[2], 0, -s[0]), (-s[1], s[0], 0))               # [s] n = s x n; det(a, s, b) = a.(s x b)
    return mp.matrix(3, 3) + mp.matrix([[U[p] * s[q] + s[p] * U[q] - (dot if p == q else 0) + u["1"] * cr[p][q]
                                         for q in o] for p in o])


def Y(sec, a, b, t, L, rd, charges=None):
    q1, q2 = charges or tuple(CHARGE[f] for f in SECT[sec])
    s = higgs(t)
    if rd == "St":
        s = tuple(mp.conj(x) for x in s)
    return build(weights(q1, q2, mp.mpf(a) / 5, mp.mpf(b) / 5, t, L), s)


def closed_zero(t, L, rd):
    a, b, c = th_const(t)
    d = pi * a * b * c
    f = lambda th: mp.sqrt(2 * pi * L - 2 * pi * mp.log(pi * abs(th) ** 2 / 2))
    u = {"1": mp.mpc(0), "i": -f(a) * a ** 2 / d, "j": -f(c) * c ** 2 / d, "k": I * f(b) * b ** 2 / d}
    s = higgs(t)
    if rd == "St":
        s = tuple(mp.conj(x) for x in s)
    return build(u, s)


nrm = lambda M: mp.sqrt(sum(abs(x) ** 2 for x in M))
rel = lambda M, N: nrm(M - N) / nrm(N)


def svr(M):
    v = sorted([abs(x) for x in mp.svd_c(M, compute_uv=False)], reverse=True)
    return [v[1] / v[0], v[2] / v[0]]


# the unitaries, generation order (j, i, k)
QT = mp.matrix([[0, 0, 1], [0, 1, 0], [-1, 0, 0]])                            # j -> new j = old k; new k = -old j
PS = mp.matrix([[0, 1, 0], [1, 0, 0], [0, 0, 1]])                             # i <-> j


# ---------------------------------------------------------------- the Weil space (double precision suffices)
zz = np.exp(2j * np.pi / 5)
psi = lambda k: zz ** (k % 5)
X5 = np.roll(np.eye(5), 1, axis=0).astype(complex)
Z5 = np.diag([psi(x) for x in range(5)])
D = lambda a, b: psi(3 * a * b) * np.linalg.matrix_power(X5, a % 5) @ np.linalg.matrix_power(Z5, b % 5)
P5 = np.array([[1.0 if (x + y) % 5 == 0 else 0.0 for y in range(5)] for x in range(5)])
E3, E2 = (np.eye(5) + P5) / 2, (np.eye(5) - P5) / 2
RHO = {"T": np.diag([psi(2 * x * x) for x in range(5)]),
       "S": np.array([[psi(x * y) for y in range(5)] for x in range(5)]) / np.sqrt(5)}
to_np = lambda M: np.array([[complex(M[i, j]) for j in range(3)] for i in range(3)])


def Oop(Ys, table=True, kappa=0):
    return sum(np.kron((psi(-a * b) if table else 1) * to_np(Ys[(a, b)]), D(a, b)) for a, b in PTS24) + \
        kappa * np.kron(to_np(Ys[(0, 0)]), np.eye(5))


def block(O, E):
    return np.einsum("ixjy,yx->ij", O.reshape(3, 5, 3, 5), E) / np.trace(E).real


def proj(O, E, F):
    A, B = np.kron(np.eye(3), E), np.kron(np.eye(3), F)
    return A @ O @ B


def l2_table(files, t):
    from scipy.interpolate import LinearNDInterpolator
    g, c = json.load(open(files[0]))["grid"], json.load(open(files[1]))["points"]
    pts = [p for p in list(g) + list(c) if "L_2" in p]
    XY = np.array([(s * p["tau"][0], p["tau"][1]) for p in pts for s in (1, -1)])
    V = np.array([p["L_2"] for p in pts for s in (1, -1)])
    return float(LinearNDInterpolator(XY, V)(float(mp.re(t)), float(mp.im(t))))


def lift(A, k):
    """the derivation of A on the exterior power k of C^5"""
    B = list(itertools.combinations(range(5), k))
    ix = {b: i for i, b in enumerate(B)}
    M = np.zeros((len(B), len(B)), complex)
    for col, b in enumerate(B):
        for pos, x in enumerate(b):
            for y in range(5):
                if A[y, x] == 0:
                    continue
                c = list(b)
                c[pos] = y
                if len(set(c)) < k:
                    continue
                sg = np.linalg.det(np.eye(k)[np.argsort(c)])
                M[ix[tuple(sorted(c))], col] += sg * A[y, x]
    return M


def invariants_10_10_5(gens):
    rows = [np.kron(np.kron(lift(g, 2), np.eye(10)), np.eye(5)) + np.kron(np.kron(np.eye(10), lift(g, 2)), np.eye(5)) +
            np.kron(np.eye(100), g) for g in gens]
    G = sum(r.conj().T @ r for r in rows)
    return int((np.linalg.eigvalsh(G) < 1e-8).sum())


def main():
    files = sys.argv[1:3]
    base = {"tau_1": mp.mpc("0.17", "1.45"), "tau_2": mp.mpc("-0.29", "1.08")}
    ends = {k: mp.mpf(repr(l2_table(files, t))) for k, t in base.items()}
    say("base points and ends (L_2 of the canonical table):", {k: (mp.nstr(base[k], 6), mp.nstr(ends[k], 8)) for k in base})
    store = {}

    say("\nA1. the closed form at w = 0")
    for k, t in base.items():
        L = ends[k]
        for rd in ("S", "St"):
            C, G = closed_zero(t, L, rd), Y("down", 0, 0, t, L, rd)
            lim = []
            for e in ("1e-3", "1e-4", "1e-5"):
                e = mp.mpf(e)
                lim.append(rel(Y("down", 5 * mp.mpf("0.3") * e, 5 * mp.mpf("0.7") * e, t, L, rd), C))
            say("  %s %-2s closed form against the general code %s | w -> 0: %s" % (
                k, rd, mp.nstr(rel(G, C), 3), [mp.nstr(x, 3) for x in lim]))
    # the older transcription
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(HERE), "chat1_2026-11-15_wf24"))
        sys.path.insert(0, os.path.join(os.path.dirname(HERE), "chat1_2026-11-15_wf26"))
        import wf24_run as W
        import wf26_run as V
        for k, t in base.items():
            c3 = [complex(v) for v in W.NS["av"](W.mp.mpc(mp.re(t), mp.im(t)))]
            for a, b in ((0, 0), (2, 4), (0, 3)):
                old = V.couplings(complex(t), a / 5, b / 5, float(ends[k]), c3)
                for sec, rd in (("down", "S"), ("down", "St"), ("up", "S")):
                    N, O_ = to_np(Y(sec, a, b, t, ends[k], rd)), np.array(old[(sec, rd)], complex)
                    c = np.vdot(N, O_) / np.vdot(N, N)
                    say("  the older transcription, %s (%d, %d) %-4s %-2s: agrees up to one constant (%.6f%+.6fi) to %.1e" % (
                        k, a, b, sec, rd, c.real, c.imag, np.abs(O_ - c * N).max() / np.abs(O_).max()))
    except Exception as ex:  # the cross-check only; its failure is printed, not hidden
        say("  the older transcription did not run:", repr(ex))

    say("\nA2. the law at all 25 points (largest relative residual over the points; the zero point's own)")
    for k, t in base.items():
        L, Lt = ends[k], ends[k] + mp.log(abs(t := base[k]))
        Lt = ends[k] + mp.log(abs(t))
        for sec in ("down", "lep"):
            sg = 1 if sec == "down" else -1
            for rd in ("S", "St"):
                Y0 = {w: Y(sec, w[0], w[1], t, L, rd) for w in PTS}
                YT = {w: Y(sec, w[0], w[1], t + 1, L, rd) for w in PTS}
                YS = {w: Y(sec, w[0], w[1], -1 / t, Lt, rd) for w in PTS}
                store[(k, sec, rd)] = (Y0, YT, YS)
                out = []
                for name, Yg, U, tr, ph in (("T", YT, QT, lambda a, b: (a, (a + b) % 5), lambda a, b: z5(-sg * a * a)),
                                            ("S", YS, PS, lambda a, b: (b, (-a) % 5), lambda a, b: z5(sg * 2 * a * b))):
                    Z0 = U * Y0[(0, 0)] * U.T
                    c = sum(mp.conj(x) * y for x, y in zip(Z0, Yg[(0, 0)])) / nrm(Z0) ** 2
                    r = {w: rel(c * ph(*w) * (U * Y0[tr(*w)] * U.T), Yg[w]) for w in PTS}
                    r1 = rel(I * c * Z0, Yg[(0, 0)])
                    out.append("%s: constant %s, worst of 24 %s, zero point %s, PL1 %s" % (
                        name, mp.nstr(c, 8), mp.nstr(max(r[w] for w in PTS24), 3), mp.nstr(r[(0, 0)], 3), mp.nstr(r1, 3)))
                say("  %s %-4s %-2s |tau| = %s, i tau = %s\n      %s\n      %s" % (
                    k, sec, rd, mp.nstr(abs(t), 8), mp.nstr(I * t, 8), out[0], out[1]))

    say("\nA3. the zero point across the sectors; its symmetry; its rank")
    for k, t in base.items():
        for rd in ("S", "St"):
            M = {s: Y(s, 0, 0, t, ends[k], rd) for s in SECT}
            say("  %s %-2s up - down %s, lepton - down %s, asymmetry %s, |det|/norm^3 %s" % (
                k, rd, mp.nstr(rel(M["up"], M["down"]), 3), mp.nstr(rel(M["lep"], M["down"]), 3),
                mp.nstr(rel(M["down"].T, M["down"]), 3), mp.nstr(abs(mp.det(M["down"])) / nrm(M["down"]) ** 3, 4)))

    say("\nA4. the invariant part, the ratio, the covariance, the separation; B1. the rest")
    for (k, sec, rd), (Y0, YT, YS) in store.items():
        if sec != "down":
            continue
        t = base[k]
        O = Oop(Y0)
        Ys = sum(psi(-a * b) * to_np(Y0[(a, b)]) for a, b in PTS24)
        Yz = to_np(Y0[(0, 0)])
        b3, b2 = block(O, E3), block(O, E2)
        inv = np.kron(b3, E3) + np.kron(b2, E2)
        r32 = np.vdot(b3, b2) / np.vdot(b3, b3)
        w, V_ = np.linalg.eigh(np.diag([0.0, 1, 1, 1, 1]))
        F1 = np.diag([1.0, 1, 0, 0, 1])                                             # PL3: T's eigenspaces (2x^2 = 0, 2)
        p3, p2 = block(O, F1), block(O, np.eye(5) - F1)
        pr = np.vdot(p3, p2) / np.vdot(p3, p3)
        say("  %s %-2s block on the 3 - Ysum/6: %.1e; on the 2 + Ysum/4: %.1e; ratio 2-block over 3-block %.6f%+.1ei "
            "(off proportional %.1e); PL3: ratio %.3f, off %.2f" % (
                k, rd, np.abs(b3 - Ys / 6).max() / np.abs(Ys).max(), np.abs(b2 + Ys / 4).max() / np.abs(Ys).max(), r32.real,
                r32.imag, np.abs(b2 - r32 * b3).max() / np.abs(b2).max(), pr.real, np.abs(p2 - pr * p3).max() / np.abs(p2).max()))
        for gen, Yg, U in (("T", YT, QT), ("S", YS, PS)):
            W_ = np.kron(to_np(mp.matrix(U)), RHO[gen])
            res = []
            for table, kap in ((True, 0), (True, 1), (True, 2.5), (False, 1)):
                A, B = Oop(Yg, table, kap), W_ @ Oop(Y0, table, kap) @ W_.conj().T
                c = np.vdot(B, A) / np.vdot(B, B)
                res.append(np.abs(A - c * B).max() / np.abs(A).max())
            say("      %s-covariance of O + kappa Y(0) x 1: kappa 0: %.1e, 1: %.1e, 2.5: %.1e; PL2 without the table: %.2f" % (gen, *res))
        rat = lambda M: (lambda s: (s[1] / s[0], s[2] / s[0]))(np.linalg.svd(M, compute_uv=False))
        cs = abs(np.vdot(Ys, Yz)) / np.linalg.norm(Ys) / np.linalg.norm(Yz)
        d3, d2 = rat(Ys / 6 + Yz), rat(-Ys / 4 + Yz)
        say("      Ysum and Y(0): |cosine| %.6f; norm of Ysum over Y(0) %.4f; at kappa = 1 the family ratios on the 3 (%.5f, %.5f), "
            "on the 2 (%.5f, %.5f)" % (cs, np.linalg.norm(Ys) / np.linalg.norm(Yz), *d3, *d2))
        rest = O - inv
        n2 = np.linalg.norm(O) ** 2
        say("      B1: share of |O|^2: invariant %.4f, (8,1) %.4f, (1,3) %.4f, mixing 3 and 2 %.1e; largest single point's share "
            "of the plain norm %.3f" % (np.linalg.norm(inv) ** 2 / n2, np.linalg.norm(proj(rest, E3, E3)) ** 2 / n2,
                                        np.linalg.norm(proj(rest, E2, E2)) ** 2 / n2,
                                        (np.linalg.norm(proj(O, E3, E2)) ** 2 + np.linalg.norm(proj(O, E2, E3)) ** 2) / n2,
                                        max(np.linalg.norm(to_np(Y0[w])) ** 2 for w in PTS24) / sum(
                                            np.linalg.norm(to_np(Y0[w])) ** 2 for w in PTS24)))
    for k in base:
        for rd in ("S", "St"):
            Yd, Yl = store[(k, "down", rd)][0], store[(k, "lep", rd)][0]
            Sd = sum(psi(-a * b) * to_np(Yd[(a, b)]) for a, b in PTS24)
            Sl = sum(psi(a * b) * to_np(Yl[(a, b)]) for a, b in PTS24)
            r = max(min(np.abs(psi(m) * to_np(Yl[w]).T - to_np(Yd[w])).max() for m in range(5)) / np.abs(to_np(Yd[w])).max()
                    for w in PTS24)
            say("  %s %-2s the frame's own lepton coupling is the down one transposed, up to a fifth root, at every point: %.1e; "
                "its phased sum against Ysum^T: %.1e" % (k, rd, r, np.abs(Sl.T - Sd).max() / np.abs(Sd).max()))

    say("\nB2. the invariant operator (1/6 on the 3, -1/4 on the 2) on each leg of 10 . 5bar . 5bar_H")
    A = E3 / 6 - E2 / 4
    ev = lambda M: sorted(set(np.round(np.linalg.eigvalsh((M + M.conj().T) / 2), 10)))
    say("  on W: %s; on the 10: %s; on the 5bar (exterior power 4): %s" % (ev(A), ev(lift(A, 2)), ev(lift(A, 4))))
    al, be = 1 / 6, -1 / 4
    legs = {"5bar": (-al, -be), "10": (al + be, 2 * be), "Higgs": (-be, -be)}
    for n, (d_, e_) in legs.items():
        say("   leg %-5s: down %+.6f, lepton %+.6f, lepton over down %+.4f" % (n, d_, e_, e_ / d_))
    say("   the three legs' sum: down %.1e, lepton %.1e" % (sum(v[0] for v in legs.values()), sum(v[1] for v in legs.values())))

    say("\nD. the up sector")
    for k, t in base.items():
        for rd in ("S", "St"):
            Z0 = Y("up", 0, 0, t, ends[k], rd)
            asym = [rel(M.T, M) for M in (Y("up", a, b, t, ends[k], rd) for a, b in PTS24)]
            say("  D1 %s %-2s asymmetry |Y^T - Y|/|Y|: at w = 0 %s; at the 24 points from %s to %s" % (
                k, rd, mp.nstr(rel(Z0.T, Z0), 3), mp.nstr(min(asym), 4), mp.nstr(max(asym), 4)))
            worst = mp.mpf(0)
            for a, b in PTS24:
                M = Y("up", a, b, t, ends[k], rd, charges=(10, 5))
                c = sum(mp.conj(x) * y for x, y in zip(Z0, M)) / nrm(Z0) ** 2
                worst = max(worst, rel(c * Z0, M), abs(abs(c) - 1))
            say("  D2 %s %-2s charges (10, 5): against a phase times Y(0), worst of 24 points %s" % (k, rd, mp.nstr(worst, 3)))
    say("  D2 the T-phase of the pair (1 + 3c', -4 + 3c') in units of 1/25, a = 1: %s" % {
        c: (-((1 + 3 * c) ** 2 + (-4 + 3 * c) ** 2)) % 25 for c in range(5)}, "(level 5 needs a multiple of 5)")
    B = []
    for i in range(5):
        for j in range(5):
            if i < j:
                for M in (np.array([[1.0 if (p, q) == (i, j) else -1.0 if (p, q) == (j, i) else 0 for q in range(5)] for p in range(5)], complex),
                          1j * np.array([[1.0 if (p, q) in ((i, j), (j, i)) else 0 for q in range(5)] for p in range(5)], complex)):
                    B.append(M)
    B += [1j * np.diag([1.0 if p == i else -1.0 if p == i + 1 else 0 for p in range(5)]).astype(complex) for i in range(4)]
    ew, U5 = np.linalg.eigh(P5)
    U5 = U5[:, ::-1]                                                            # the 3 first, then the 2
    rot = [U5 @ M @ U5.conj().T for M in B]
    com = [M for M in rot if np.abs(P5 @ M - M @ P5).max() < 1e-12]
    say("  D3 invariants in 10 x 10 x 5: under su(5) (%d generators) %d; under the centraliser of P (%d generators) %d" % (
        len(rot), invariants_10_10_5(rot), len(com), invariants_10_10_5(com)))

    say("\nE. the shift tau -> tau + 1")
    ei = [mp.mpf(0), mp.mpf(1) / 4, mp.mpf(3) / 4]
    say("  E1 eigenvalues of Q as turns:", sorted(round(float(np.angle(x) / (2 * np.pi)) % 1, 6) for x in np.linalg.eigvals(to_np(QT))))
    mp.mp.dps = 700
    h = 1 / mp.sqrt(2)
    # eigenvectors of Q in the order (j, i, k): e0 = i (0), and (j -+ i k)/sqrt 2
    vecs = {}
    for name, v in (("i", (0, 1, 0)), ("j+ik", (h, 0, I * h)), ("j-ik", (h, 0, -I * h))):
        v = mp.matrix(v)
        lam = (QT * v)[0 if name != "i" else 1] / v[0 if name != "i" else 1]
        vecs[name] = (v, mp.arg(lam) / (2 * pi) % 1)
    say("  E1 eigenvectors:", {n: mp.nstr(p, 4) for n, (v, p) in vecs.items()})
    for rd in ("S", "St"):
        c0 = mp.mpf(1) / 4 if rd == "S" else mp.mpf(0)
        Ms, sv = [], []
        for y in (100, 200):
            M = closed_zero(mp.mpc("0.17", y), mp.mpf(3), rd)
            Ms.append(M)
            sv.append(sorted([abs(x) for x in mp.svd_c(M, compute_uv=False)], reverse=True))
        line = []
        for n1, (v1, p1) in vecs.items():
            for n2, (v2, p2) in vecs.items():
                e = [(v1.H * M * v2)[0] for M in Ms]
                s_ = -mp.log(abs(e[1]) / abs(e[0])) / (2 * pi * 100) if min(abs(x) for x in e) > mp.mpf(10) ** (-600) else mp.nan
                line.append("<%s|Y|%s> power %s, charge %s" % (n1, n2, mp.nstr(s_, 4), mp.nstr((p1 - p2 + c0) % 1, 4)))
        say("  E2 reading %-2s" % rd)
        for x in line:
            say("     ", x)
        pw = [-mp.log(b / a) / (2 * pi * 100) for a, b in zip(*sv)]
        say("      the singular values' powers of |q|: %s; relative to the largest %s" % (
            [mp.nstr(x, 4) for x in pw], [mp.nstr(x - pw[0], 4) for x in pw]))


if __name__ == "__main__":
    main()
