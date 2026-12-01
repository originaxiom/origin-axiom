"""Peer check of Q0153 (stated commit a2a97a6fc; the record's commit is in the note), by fam1-v1-unset-03, the web seat:
the prime-level twisted Epstein sums on P^1(F_p), their cusp coefficients, the P^1(F_5) orbits, the dyadic ratio, the
critical census at i and rho, and the SL(2, Z) covariance. This seat's files show no earlier contact with this card.

DEFINITIONS, the card's (lines 34 to 41, unmasked). Z_1(tau, s) = (1/2) sum' y^s / |m + n tau|^(2s) = zeta(2s)
E(tau, s);
P^1(F_p) = {ell_inf, ell_0, ..., ell_{p-1}}, L_inf = {n = 0 mod p}, L_j = {m + j n = 0 mod p}; chi_ell = p 1_L - 1;
Z_chi(tau, s) = (1/2) sum' chi(m, n) y^s / |m + n tau|^(2s); E_{ell_0}(tau, 3) = Z_{chi_{ell_0}}(tau, 3) / ((-31/32)
zeta(6)) (read at p = 2, "dyadic"); V_p(tau, s) = sum_ell (Z_chi_ell - mean)^2; (gamma^* chi)(m', n') = chi(a m' - b n',
-c m' + d n') for gamma = [[a, b], [c, d]]; L = [[1, 1], [0, 1]], L R = [[1, 1], [1, 2]].
THIS SEAT'S DERIVATION (written before any run). Substituting m' = d m + b n, n' = c m + a n in Z_chi(gamma tau) gives
Z_chi(gamma tau, s) = Z_{gamma^* chi}(tau, s) with the card's gamma^*. The card writes the covariance the other way:
Z_{gamma^* chi}(gamma tau, s) = Z_chi(tau, s). The two agree when gamma^2 maps each line to itself (gamma = S; T at p =
2) and differ otherwise: T at p = 3 maps ell_0 to ell_2, and Z_{ell_2}(tau + 1) = 3^(1 - s) Z_1((tau - 1)/3) - Z_1(tau),
while Z_{ell_0}(tau) = 3^(1 - s) Z_1(tau/3) - Z_1(tau). Both forms are computed here on the same configurations.
Z_1 is computed by the Chowla-Selberg expansion, Z_1 = zeta(2s) y^s + sqrt(pi) Gamma(s - 1/2) zeta(2s - 1) / Gamma(s)
y^(1 - s) + (4 pi^s sqrt(y) / Gamma(s)) sum_k k^(s - 1/2) sigma_{1 - 2s}(k) K_{s - 1/2}(2 pi k y) cos(2 pi k x), at a
point first moved into the fundamental domain; Z_chi by the card's sublattice formulas, which G0 tests against brute
force.

CONDITION (written before any run; each G holds or the verdict is False):
G0 Z_1(i, 2) = 2 zeta(2) beta(2) and Z_1(i, 3) = 2 zeta(3) beta(3) (beta Dirichlet's, Catalan at 2) to 1e-40; for
   p in {2, 3, 5}, s in {2, 3}, every line, at tau in {i, rho, 1/4 + 3i/2, 0.13 + 1.37i}, the brute-force zero-mean sum
   of chi(m, n) y^s / |m + n tau|^(2s) over |m|, |n| <= 1000 (float64) equals the card's p^(1 - s) Z_1(p tau, s) -
   Z_1(tau, s) (ell_inf) and p^(1 - s) Z_1((tau - j)/p, s) - Z_1(tau, s) (ell_j) to relative 1e-7.
G1 sympy, from Z_1's [y^s] coefficient zeta(2s): the [y^s]/zeta(2s) ratios are p - 1 on ell_inf and -(1 - p^(1 - 2s))
   on each ell_j, summing to -(1 - p^(2 - 2s)); they equal the card's -7/8, -31/32; -26/27, -242/243; -124/125,
   -3124/3125 and -3/4, -15/16; -8/9, -80/81; -24/25, -624/625. Numerically, at tau = 20i the brute-force Z_chi minus
   ratio x zeta(2s) y^s minus its y^(1 - s) term ((p^(2 - 2s) - 1) c y^(1 - s) on ell_inf, 0 on ell_j) is below 1e-6.
   At p = 2, s = 3 the ell_0 ratio is -31/32.
G2 under the card's gamma^*, on P^1(F_5): L's orbits have sizes [1, 5] and fix ell_inf alone; L R's have sizes [1, 5]
   and fix ell_2 alone.
G3 R(tau) = (E_{ell_0}(tau, 3) - E(tau, 3)) / (E(tau, 3) - E(tau, 2)) at 50 digits: floor(10^9 R) = 4182692867 at
   tau = i and -1255263740 at tau = 1/4 + 3i/2.
G4 for the 8 potentials Z_1(., 2), Z_1(., 3), V_p(., s) (p in {2, 3, 5}, s in {2, 3}), at 50 digits: the gradient is
   below 1e-20 at i and rho; the Hessian (mpmath diff) has eigenvalues of opposite sign at i and two positive equal
   ones (relative difference below 1e-15) at rho; V_2(rho, s) < 1e-40; V_3(rho, s) and V_5(rho, s) > 1e-6;
   F(rho) < F(i).
G5 Z_chi(gamma tau, s) = Z_{gamma^* chi}(tau, s) to 1e-35 for gamma in {S, T, T^-1, S T, L R, [[2, 1], [1, 1]]}, every
   p, line and s, at tau = 0.13 + 1.37i (156 configurations).
THE CARD'S COVARIANCE, judged apart: on the same 156 configurations, Z_{gamma^* chi}(gamma tau, s) = Z_chi(tau, s) to
1e-35. If it fails on any, the finding is "fault" (the card's covariance as written), whatever G0 to G5 give.
Reported, not judged: a search for critical points of the 8 potentials on F cut at y <= 3 (the card samples 72 points
only): tangential sign changes along the three mirror arcs (i and rho left out) and gradient sign changes on an interior
15 x 15 grid, refined by Newton; which configurations break the card's form.

PLANTS (one wrong input per condition; --plant G# runs that one alone and exits 1 if caught; --control runs all and
exits 1 if every plant is caught): G0 (tau + j)/p in place of (tau - j)/p. G1 p^(-s) in place of p^(1 - s). G2 the
action (a m' + b n', c m' + d n'). G3 E_{ell_0}'s normaliser +31/32. G4 V_p without its mean. G5 gamma^-1 tau in place
of gamma tau.

NOT CHECKED HERE: "-31/1024" (its "half-period scaling" is not defined in the card's visible text); the card's 72
sampled points (not listed); its 10^(-75) and 10^(-140) precisions (50 digits here); its countercheck, script,
controls, seals; B1607, B1953, B1955, B1992, B2008, P-630, P-882; 'already on main'.

PRIOR, before the run: the sublattice formulas and the [y^s] ratios follow from the definitions by hand (done before
writing this); rho's minimum of Z_1 is classical (Rankin, Cassels, Ennola, Diananda); V_2(rho) = 0 follows from rho's
order-3 stabiliser permuting the three lines of P^1(F_2); the card's two E2 numbers, the Hessians and the covariance
outcome unknown here before the run. This seat's PEER_Q0140 and Q0126 used fundamental-domain reduction. Not blind to
the mass ratios (W-L1); nothing here uses them.

Decisive lines print booleans, integers and exact rationals only. Standard library, numpy, mpmath and sympy.
"""
import itertools
import sys
from fractions import Fraction

import mpmath as mp
import numpy as np
import sympy as sp

PLANTS = ("G0", "G1", "G2", "G3", "G4", "G5")
ARGS = sys.argv[1:]
PLANT = ARGS[1] if len(ARGS) == 2 and ARGS[0] == "--plant" and ARGS[1] in PLANTS else None
CONTROL = ARGS == ["--control"]
if ARGS and not PLANT and not CONTROL:
    sys.exit("usage: q0153_check.py [--plant G#] [--control]")

mp.mp.dps = 50
PRIMES = (2, 3, 5)
SS = (2, 3)


def reduce_fd(t):
    for _ in range(200):
        t = t - mp.nint(t.real)
        if abs(t) < 1:
            t = -1 / t
        else:
            break
    return t


def sigma(k, e):
    return sum(mp.mpf(d) ** e for d in range(1, k + 1) if k % d == 0)


def z1(tau, s):
    t = reduce_fd(mp.mpc(tau))
    x, y = t.real, t.imag
    s = mp.mpf(s)
    out = mp.zeta(2 * s) * y ** s + mp.sqrt(mp.pi) * mp.gamma(s - mp.mpf(1) / 2) * mp.zeta(2 * s - 1) / \
        mp.gamma(s) * y ** (1 - s)
    pref = 4 * mp.pi ** s * mp.sqrt(y) / mp.gamma(s)
    k = 1
    eps = mp.mpf(10) ** (-mp.mp.dps - 5)
    while True:
        term = mp.mpf(k) ** (s - mp.mpf(1) / 2) * sigma(k, 1 - 2 * s) * mp.besselk(s - mp.mpf(1) / 2, 2 * mp.pi * k * y)
        out += pref * term * mp.cos(2 * mp.pi * k * x)
        if abs(pref * term) < eps * abs(out) and k > 3:
            break
        k += 1
    return out


def lines(p):
    return ["inf"] + list(range(p))


def zchi(tau, s, p, ell, plant=None):
    tau = mp.mpc(tau)
    if ell == "inf":
        g = p * tau
    else:
        g = (tau + ell) / p if plant == "G0" else (tau - ell) / p
    return mp.mpf(p) ** (1 - s) * z1(g, s) - z1(tau, s)


def in_line(p, ell, m, n):
    return (n % p == 0) if ell == "inf" else ((m + ell * n) % p == 0)


def brute(tau, s, p, N=1000):
    """{ell: zero-mean brute-force sum} for one tau, s, p (float64)"""
    tau = complex(tau)
    r = np.arange(-N, N + 1)
    M, Nn = np.meshgrid(r, r, indexing="ij")
    den = np.abs(M + Nn * tau) ** (2 * s)
    den[N, N] = np.inf
    f = tau.imag ** s / den
    out = {}
    for ell in lines(p):
        mask = (Nn % p == 0) if ell == "inf" else ((M + ell * Nn) % p == 0)
        chi = p * mask.astype(float) - 1.0
        out[ell] = 0.5 * float(np.sum(chi * f))
    return out


RHO = mp.mpc(mp.mpf(1) / 2, mp.sqrt(3) / 2)
TAUS = [mp.mpc(0, 1), RHO, mp.mpc(mp.mpf(1) / 4, mp.mpf(3) / 2), mp.mpc(mp.mpf("0.13"), mp.mpf("1.37"))]


def g0(plant=None):
    beta2 = mp.catalan
    beta3 = mp.pi ** 3 / 32
    closed = abs(z1(mp.mpc(0, 1), 2) - 2 * mp.zeta(2) * beta2) < mp.mpf(10) ** -40 and \
        abs(z1(mp.mpc(0, 1), 3) - 2 * mp.zeta(3) * beta3) < mp.mpf(10) ** -40
    worst, bad = 0.0, []
    for tau in TAUS:
        for s in SS:
            for p in PRIMES:
                b = brute(tau, s, p)
                for ell in lines(p):
                    v = float(zchi(tau, s, p, ell, plant))
                    rel = abs(b[ell] - v) / max(1.0, abs(v))
                    worst = max(worst, rel)
                    if rel > 1e-7:
                        bad.append((str(complex(tau)), s, p, ell))
    return closed and not bad, dict(closed=closed, worst=worst, bad=bad[:6], nbad=len(bad))


def g1(plant=None):
    want = {(2, 2): (-sp.Rational(7, 8), -sp.Rational(3, 4)), (2, 3): (-sp.Rational(31, 32), -sp.Rational(15, 16)),
            (3, 2): (-sp.Rational(26, 27), -sp.Rational(8, 9)), (3, 3): (-sp.Rational(242, 243), -sp.Rational(80, 81)),
            (5, 2): (-sp.Rational(124, 125), -sp.Rational(24, 25)),
            (5, 3): (-sp.Rational(3124, 3125), -sp.Rational(624, 625))}
    ok = True
    table = {}
    for (p, s), (wj, wsum) in want.items():
        P = sp.Integer(p)
        fac = P ** (-s) if plant == "G1" else P ** (1 - s)
        r_inf = fac * P ** s - 1                         # Im(p tau) = p y
        r_j = fac * P ** (-s) - 1                        # Im((tau - j)/p) = y/p
        tot = r_inf + p * r_j
        table[(p, s)] = (r_inf, r_j, tot)
        ok = ok and r_inf == p - 1 and r_j == wj and tot == wsum and r_j == -(1 - P ** (1 - 2 * s)) and \
            tot == -(1 - P ** (2 - 2 * s))
    dy = table[(2, 3)][1] == -sp.Rational(31, 32)
    num_ok = True
    y = 20.0
    for s in SS:
        c = float(mp.sqrt(mp.pi) * mp.gamma(s - mp.mpf(1) / 2) * mp.zeta(2 * s - 1) / mp.gamma(s))
        zs = float(mp.zeta(2 * s))
        for p in PRIMES:
            b = brute(1j * y, s, p)
            r_inf, r_j, _ = table[(p, s)]
            res_inf = b["inf"] - float(r_inf) * zs * y ** s - (p ** (2 - 2 * s) - 1) * c * y ** (1 - s)
            num_ok = num_ok and abs(res_inf) < 1e-6 and \
                all(abs(b[j] - float(r_j) * zs * y ** s) < 1e-6 for j in range(p))
    return ok and dy and num_ok, dict(table={k: tuple(str(x) for x in v) for k, v in table.items()}, dy=dy,
                                      num=num_ok)


def act(g, p, ell, plant=None):
    """the line gamma^* maps ell to, by the card's rule, found by testing the transformed indicator on F_p^2"""
    a, b, c, d = g
    pts = [(m, n) for m in range(p) for n in range(p)]
    if plant == "G2":
        image = {(m, n) for m, n in pts if in_line(p, ell, a * m + b * n, c * m + d * n)}
    else:
        image = {(m, n) for m, n in pts if in_line(p, ell, a * m - b * n, -c * m + d * n)}
    hits = [l2 for l2 in lines(p) if {(m, n) for m, n in pts if in_line(p, l2, m, n)} == image]
    return hits[0] if len(hits) == 1 else None


def orbits(g, p, plant=None):
    seen, out = set(), []
    for ell in lines(p):
        if ell in seen:
            continue
        orb, cur = [], ell
        while cur not in orb:
            orb.append(cur)
            cur = act(g, p, cur, plant)
        seen |= set(orb)
        out.append(orb)
    return sorted(len(o) for o in out), sorted(str(o[0]) for o in out if len(o) == 1)


def g2(plant=None):
    oL = orbits((1, 1, 0, 1), 5, plant)
    oLR = orbits((1, 1, 1, 2), 5, plant)
    ok = oL == ([1, 5], ["inf"]) and oLR == ([1, 5], ["2"])
    return ok, dict(L=oL, LR=oLR)


def ratio_r(tau, plant=None):
    norm = (mp.mpf(31) / 32 if plant == "G3" else -mp.mpf(31) / 32) * mp.zeta(6)
    E = lambda s: z1(tau, s) / mp.zeta(2 * s)
    El0 = zchi(tau, 3, 2, 0) / norm
    return (El0 - E(3)) / (E(3) - E(2))


def g3(plant=None):
    r1 = ratio_r(mp.mpc(0, 1), plant)
    r2 = ratio_r(mp.mpc(mp.mpf(1) / 4, mp.mpf(3) / 2), plant)
    f1, f2 = int(mp.floor(mp.re(r1) * 10 ** 9)), int(mp.floor(mp.re(r2) * 10 ** 9))
    ok = f1 == 4182692867 and f2 == -1255263740 and abs(mp.im(r1)) < mp.mpf(10) ** -30
    return ok, dict(f1=f1, f2=f2)


def potential(name, s, plant=None):
    if name == "Z1":
        return lambda x, y: mp.re(z1(mp.mpc(x, y), s))
    p = name

    def V(x, y):
        tau = mp.mpc(x, y)
        base = z1(tau, s)
        vals = [mp.re(mp.mpf(p) ** (1 - s) * z1(p * tau if ell == "inf" else (tau - ell) / p, s) - base)
                for ell in lines(p)]
        mean = 0 if plant == "G4" else sum(vals) / len(vals)
        return sum((v - mean) ** 2 for v in vals)
    return V


POTS = [("Z1", 2), ("Z1", 3)] + [(p, s) for p in PRIMES for s in SS]


def hess(F, x, y):
    gx = mp.diff(F, (x, y), (1, 0))
    gy = mp.diff(F, (x, y), (0, 1))
    hxx = mp.diff(F, (x, y), (2, 0))
    hyy = mp.diff(F, (x, y), (0, 2))
    hxy = mp.diff(F, (x, y), (1, 1))
    tr, dt = hxx + hyy, hxx * hyy - hxy ** 2
    disc = mp.sqrt(max((hxx - hyy) ** 2 + 4 * hxy ** 2, 0))
    return (gx, gy), ((tr - disc) / 2, (tr + disc) / 2), dt


def g4(plant=None):
    rows, ok = [], True
    for name, s in POTS:
        F = potential(name, s, plant)
        gi, ei, _ = hess(F, mp.mpf(0), mp.mpf(1))
        gr, er, _ = hess(F, RHO.real, RHO.imag)
        Fi, Fr = F(mp.mpf(0), mp.mpf(1)), F(RHO.real, RHO.imag)
        grad0 = max(abs(v) for v in gi + gr) < mp.mpf(10) ** -20
        saddle = ei[0] < 0 < ei[1]
        iso = er[0] > 0 and abs(er[1] - er[0]) < mp.mpf(10) ** -15 * abs(er[1])
        below = Fr < Fi
        vr = None
        if name != "Z1":
            vr = (Fr < mp.mpf(10) ** -40) if name == 2 else (Fr > mp.mpf(10) ** -6)
        good = grad0 and saddle and iso and below and (vr is None or vr)
        ok = ok and good
        rows.append((str(name), s, grad0, saddle, iso, below, vr))
    return ok, dict(rows=rows)


GAMMAS = {"S": (0, -1, 1, 0), "T": (1, 1, 0, 1), "T^-1": (1, -1, 0, 1), "ST": (0, -1, 1, 1), "LR": (1, 1, 1, 2),
          "[[2,1],[1,1]]": (2, 1, 1, 1)}


def mob(g, tau):
    a, b, c, d = g
    return (a * tau + b) / (c * tau + d)


def g5(plant=None):
    tau = mp.mpc(mp.mpf("0.13"), mp.mpf("1.37"))
    tol = mp.mpf(10) ** -35
    mine_bad, card_bad, n = [], [], 0
    for gname, g in GAMMAS.items():
        a, b, c, d = g
        ginv = (d, -b, -c, a)
        for p in PRIMES:
            for ell in lines(p):
                img = act(g, p, ell)
                for s in SS:
                    n += 1
                    gt = mob(ginv, tau) if plant == "G5" else mob(g, tau)
                    if abs(zchi(gt, s, p, ell) - zchi(tau, s, p, img)) > tol:
                        mine_bad.append((gname, p, str(ell), s))
                    if abs(zchi(mob(g, tau), s, p, img) - zchi(tau, s, p, ell)) > tol:
                        card_bad.append((gname, p, str(ell), s))
    return not mine_bad, dict(n=n, mine_bad=mine_bad, card_bad=card_bad)


def search(F, steps=24):
    """critical points of F on {0 <= x <= 1/2, |tau| >= 1, y <= 3}: arcs by tangential sign changes, interior on a
    grid"""
    found = []
    with mp.workdps(20):
        def refine(x, y, fix=None):
            for _ in range(40):
                gx = mp.diff(F, (x, y), (1, 0))
                gy = mp.diff(F, (x, y), (0, 1))
                if fix == "x":
                    hyy = mp.diff(F, (x, y), (0, 2))
                    y -= gy / hyy
                    continue
                hxx, hyy, hxy = (mp.diff(F, (x, y), o) for o in ((2, 0), (0, 2), (1, 1)))
                dt = hxx * hyy - hxy ** 2
                if dt == 0:
                    break
                x, y = x - (hyy * gx - hxy * gy) / dt, y - (hxx * gy - hxy * gx) / dt
            return x, y
        for x0 in (mp.mpf(0), mp.mpf(1) / 2):
            ys = [mp.mpf(1) + (mp.mpf(2) * k) / steps if x0 == 0 else mp.sqrt(3) / 2 + (3 - mp.sqrt(3) / 2) * k / steps
                  for k in range(1, steps + 1)]                 # the end at i or rho left out
            ds = [mp.diff(F, (x0, y), (0, 1)) for y in ys]
            for k in range(len(ys) - 1):
                if ds[k] * ds[k + 1] < 0:
                    found.append(("x = %s" % x0, refine(x0, (ys[k] + ys[k + 1]) / 2, "x")))
        ths = [mp.pi / 3 + (mp.pi / 6) * k / steps for k in range(1, steps)]     # rho and i left out
        tang = [mp.diff(lambda t: F(mp.cos(t), mp.sin(t)), th) for th in ths]
        for k in range(len(ths) - 1):
            if tang[k] * tang[k + 1] < 0:
                th = (ths[k] + ths[k + 1]) / 2
                found.append(("|tau| = 1", (mp.cos(th), mp.sin(th))))
        xs = [mp.mpf(k) / (2 * steps) for k in range(1, steps)]
        yv = [mp.mpf(1) + mp.mpf(2) * k / steps for k in range(1, steps)]
        G = {}
        for i, x in enumerate(xs):
            for j, y in enumerate(yv):
                if abs(mp.mpc(x, y)) > 1:
                    G[(i, j)] = (mp.diff(F, (x, y), (1, 0)), mp.diff(F, (x, y), (0, 1)))
        for i in range(len(xs) - 1):
            for j in range(len(yv) - 1):
                cs = [G.get((i + a, j + b)) for a in (0, 1) for b in (0, 1)]
                if None in cs:
                    continue
                sx = {mp.sign(c[0]) for c in cs}
                sy = {mp.sign(c[1]) for c in cs}
                if len(sx) > 1 and len(sy) > 1:
                    found.append(("interior", refine((xs[i] + xs[i + 1]) / 2, (yv[j] + yv[j + 1]) / 2)))
    return [(w, (float(x), float(y))) for w, (x, y) in found]


CHECKS = {"G0": g0, "G1": g1, "G2": g2, "G3": g3, "G4": g4, "G5": g5}


def main():
    if PLANT:
        held = CHECKS[PLANT](PLANT)[0]
        print("DECISIVE: plant %s alone, its check holds: %s" % (PLANT, held))
        sys.exit(1 if not held else 0)
    if CONTROL:
        caught = {k: not CHECKS[k](k)[0] for k in PLANTS}
        print("CONTROL: plants %s; each planted check fails: %s (%s)" % (list(PLANTS), all(caught.values()), caught))
        sys.exit(1 if all(caught.values()) else 0)
    res = {k: CHECKS[k]() for k in PLANTS}
    v = {k: r[0] for k, r in res.items()}
    r = {k: res[k][1] for k in PLANTS}
    print("DECISIVE: G0 closed forms at i %s; brute force against the sublattice formulas, failures %d: %s"
          % (r["G0"]["closed"], r["G0"]["nbad"], v["G0"]))
    print("DECISIVE: G1 [y^s]/zeta(2s) (inf, ell_j, sum) %s; ell_0 at p = 2, s = 3 is -31/32 %s; at tau = 4i %s: %s"
          % (r["G1"]["table"], r["G1"]["dy"], r["G1"]["num"], v["G1"]))
    print("DECISIVE: G2 P^1(F_5) orbit sizes and fixed lines, L %s, L R %s: %s" % (r["G2"]["L"], r["G2"]["LR"],
                                                                                    v["G2"]))
    print("DECISIVE: G3 floor(10^9 R) at i %d, at 1/4 + 3i/2 %d: %s" % (r["G3"]["f1"], r["G3"]["f2"], v["G3"]))
    print("DECISIVE: G4 (potential, s, gradient 0, saddle at i, isotropic minimum at rho, F(rho) < F(i), V at rho) "
          "%s: %s"
          % (r["G4"]["rows"], v["G4"]))
    print("DECISIVE: G5 Z_chi(gamma tau) = Z_{gamma^* chi}(tau) on %d configurations, failures %d: %s"
          % (r["G5"]["n"], len(r["G5"]["mine_bad"]), v["G5"]))
    cb = r["G5"]["card_bad"]
    print("DECISIVE: the card's form Z_{gamma^* chi}(gamma tau) = Z_chi(tau) fails on %d of %d: %s"
          % (len(cb), r["G5"]["n"], "fault" if cb else "holds"))
    print("  G0 worst relative difference %.3g" % r["G0"]["worst"])
    print("  the card's form fails on (gamma, p, line, s): %s" % cb)
    for name, s in POTS:
        print("  critical points of %s at s = %d on F, y <= 3: %s" % (name, s, search(potential(name, s), 16)))
    print("VERDICT: G0 to G5 hold: %s; the card's covariance as written holds: %s" % (all(v.values()), not cb))


if __name__ == "__main__":
    main()
