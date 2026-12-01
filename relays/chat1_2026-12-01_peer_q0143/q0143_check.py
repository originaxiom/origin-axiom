"""Peer check of Q0143 (card at 679438cd7), by fam1-v1-unset-03, the web seat.

Q0143 refiles Q0021, which this seat checked on 2026-11-28 (PEER_Q0021: G_T's order, scalars and determinant, and
the 64-dictionary counts, in exact monomial arithmetic). This check is new code: G_T closed numerically as complex
matrices, the counts recomputed, and two parts PEER_Q0021 left unchecked: the Halphen-Serre triplet rho_H and its
unitary equivalence to rho_T, and the uniform-scalar realizability in SU(3) x SU(2) x U(1)_Y.

DEFINITIONS, the card's (its definitions field, unmasked). rho_u(t) = [[i, 0, 0], [0, 0, 1], [0, 1, 0]], rho_u(s) =
[[0, 0, -i], [0, -i, 0], [-i, 0, 0]], chi_eta(t) = exp(2 pi i / 24), chi_eta(s) = exp(-i pi / 4), rho_T = chi_eta^21
rho_u, G_T = <rho_T(t), rho_T(s)>, Z its scalars. Fields (Q, u^c, d^c, L, e^c, nu^c), s in {+-1}^6, w_SU3 = (2, 1, 1,
0, 0, 0), w_SU2 = (3, 0, 0, 1, 0, 0), w_grav = (6, 3, 3, 2, 1, 1), n_G = 9 sum w_G s_f mod 24 ("G-free" when 0),
m_det = -9 (2 s_Q + s_u + s_d) mod 24, 6 K_W = m_det mod 24, F_c's exponent 3 sum w_G s_f mod 4 (free on Z when 0 for
G = SU3, SU2 and gravity together, as PEER_Q0021 read it), F_S's cubic A = sum w_grav s_f (free when 0); I-31 is all
s_f = +1; "without nu^c" drops nu^c's term. The triplet c(tau) = (-theta_2^2 (theta_3^4 + theta_4^4), theta_4^2
(theta_2^4 + theta_3^4), i theta_3^2 (theta_2^4 - theta_4^4)) / (24 eta^3), with c(tau + 1) = R_T c(tau) and
c(-1/tau) = tau^(3/2) exp(-3 pi i / 4) R_S c(tau) (principal branch), rho_H(t) = R_T, rho_H(s) = exp(-3 pi i / 4) R_S.
Thetas summed directly, theta_2 = sum exp(i pi tau (n + 1/2)^2), theta_3 = sum exp(i pi tau n^2), theta_4 = sum
(-1)^n exp(i pi tau n^2) (no branch of q^(1/4)); eta(tau) = exp(i pi tau / 12) prod (1 - exp(2 pi i n tau)).

THIS SEAT'S READING of the uniform scalar (the card does not define it beyond its words): an element (omega^a I_3,
(-1)^b I_2, exp(2 pi i x Y)) of SU(3) x SU(2) x U(1)_Y acting on each field f of the dictionary s as z^(s_f), z = i^k
in mu_4; on f its phase is exp(2 pi i (a t_f / 3 + b d_f / 2 + x Y_f)), with triality t = (1, -1, -1, 0, 0, 0), doublet
d = (1, 0, 0, 1, 0, 0) and Y = (1/6, -2/3, 1/3, -1/2, 1, 0). Any solution has x Y_f in (1/12) Z for every field, so x
in (1/12) Z from e^c (Y = 1); x is searched exactly over (1/144) Z in [0, 6), a in Z/3, b in Z/2, k in Z/4.
"Nontrivial" is k != 0. Reported, not in the verdict: the reading with z on every field, whatever s.

CONDITION (written before any run; each H holds or the verdict is False):
H1 |G_T| = 96; its scalars are exactly mu_4; det rho_T(g) = chi_eta(g)^9 for g = t, s; and the relations rho(s)^2 =
   (rho(s) rho(t))^3 and rho(s)^8 = I hold (closure numerical at 50 digits, elements keyed to 12 digits).
H2 at 50 digits: R_T and R_S solved by least squares from 5 points of H (tau = i, 1/2 + i, -1/3 + 6i/5, 1/5 + 9i/10,
   2/7 + 3i/2), each fit's residual below 1e-30; a second set of 5 points (3/4 + i, -1/4 + 4i/5, 2/5 + 7i/5, i 6/5,
   -3/5 + i) gives the same matrices to 1e-30; R_T and rho_H(s) unitary to 1e-30; the intertwiners U (U rho_T(g) =
   rho_H(g) U for g = t, s) form a space of dimension exactly 1 (singular values below 1e-30: one), and its generator,
   scaled, is unitary with ||U rho_T(g) U^H - rho_H(g)|| < 1e-30 on t and s.
H3 the counts: 16 of 64 SU3-free; 0 of 64 SU2-free, its values exactly {6, 12, 18}; 4 of the 16 gravity-free, and 0
   of 16 without nu^c; 8 of 64 free on Z in F_c; 4 of 64 cubic-free; I-31: n_SU3 = 12, K_W = 2 mod 4 (the solutions
   of 6 K_W = m_det mod 24 lie in that class), free on Z in F_c, A = 16.
H4 with this seat's reading: no dictionary of the 64 admits a nontrivial z, with nu^c or without it; on I-31 the
   largest order of z realised is 1.

PLANTS (one wrong input per condition; --plant H# runs that one and exits 1 if caught; --control runs all and exits 1
if every plant is caught): H1 chi_eta^20 in place of chi_eta^21. H2 tau^(1/2) in place of tau^(3/2) in the S law.
H3 nu^c's gravity weight 0 (the "without nu^c" weights used as the main ones). H4 U(1)_Y's charges replaced by 1 on
every field (as U(1)_psi gives on the 16).

NOT CHECKED HERE: the card's E_6 U(1)_psi contrast (Q_psi = +1 on the 16; PEER_Q0133's check found psi = 1 on the
16 weights, a different card); the card's comparison with SM-C11 (fam1-v1-unset-04, origin/sm/cards), its "0
discrepancies"; its zero-float-literal claim; its controls and seal chain; B1674, B1689, B1730, B1974 themselves.

PRIOR, by hand, before the run: H1 and H3 hold (PEER_Q0021 found every count and the order, scalars and determinant).
R_T = e^(i pi/4) (+) [[0, e^(i pi/4)], [e^(-3i pi/4), 0]] by the theta shifts, with rho_T(t)'s eigenvalues
{e^(i pi/4), e^(7i pi/4), e^(3i pi/4)}; R_S, U and H4 unknown (H4 with nu^c holds at once: nu^c's phase is 1).
WHAT THIS SEAT KNEW BEFORE: PEER_Q0021 (its own note and script); the card via the mask (no masked line); the card
verifies SM-C11 of fam1-v1-unset-04, this seat's family. Not blind to the mass ratios (W-L1); nothing here uses them.

Decisive lines print booleans, counts and exact values only.
"""
import itertools
import math
import sys

import mpmath as mp

mp.mp.dps = 50
PLANT = sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == "--plant" else None
CONTROL = len(sys.argv) > 1 and sys.argv[1] == "--control"

I = mp.mpc(0, 1)


def zeta24(k):
    return mp.exp(2 * mp.pi * I * k / 24)


RHO_U_T = mp.matrix([[I, 0, 0], [0, 0, 1], [0, 1, 0]])
RHO_U_S = mp.matrix([[0, 0, -I], [0, -I, 0], [-I, 0, 0]])
CHI_T = zeta24(1)
CHI_S = mp.exp(-I * mp.pi / 4)


def rho_T(power=21):
    return (CHI_T ** power) * RHO_U_T, (CHI_S ** power) * RHO_U_S


def mnorm(A):
    return max(abs(A[i, j]) for i in range(A.rows) for j in range(A.cols))


def key(M):
    return tuple((int(mp.nint(M[i, j].real * 10 ** 12)), int(mp.nint(M[i, j].imag * 10 ** 12)))
                 for i in range(3) for j in range(3))


# ---------------- H1
def h1(plant=None):
    T, S = rho_T(20 if plant == "H1" else 21)
    seen = {key(mp.eye(3)): mp.eye(3)}
    frontier = [mp.eye(3)]
    while frontier and len(seen) <= 2000:
        nxt = []
        for g in frontier:
            for h in (T, S):
                p = g * h
                k = key(p)
                if k not in seen:
                    seen[k] = p
                    nxt.append(p)
        frontier = nxt
    order = len(seen)
    scal = []
    for g in seen.values():
        off = max(abs(g[i, j]) for i in range(3) for j in range(3) if i != j)
        if off < mp.mpf(10) ** -30 and abs(g[0, 0] - g[1, 1]) < mp.mpf(10) ** -30 and abs(g[0, 0] - g[2, 2]) < mp.mpf(
                10) ** -30:
            scal.append(g[0, 0])
    mu4 = [mp.mpc(1), I, mp.mpc(-1), -I]
    scal_ok = len(scal) == 4 and all(min(abs(z - w) for w in scal) < mp.mpf(10) ** -30 for z in mu4)
    det_ok = abs(mp.det(T) - CHI_T ** 9) < mp.mpf(10) ** -40 and abs(mp.det(S) - CHI_S ** 9) < mp.mpf(10) ** -40
    rel1 = mnorm(S * S - (S * T) ** 3) < mp.mpf(10) ** -40
    rel2 = mnorm(S ** 8 - mp.eye(3)) < mp.mpf(10) ** -40
    ok = order == 96 and scal_ok and det_ok and rel1 and rel2
    return ok, (order, len(scal), det_ok, rel1, rel2)


# ---------------- H2
def eta(tau):
    q2 = mp.exp(2 * mp.pi * I * tau)
    p = mp.mpc(1)
    n = 1
    while True:
        term = q2 ** n
        p *= (1 - term)
        if abs(term) < mp.mpf(10) ** -60:
            break
        n += 1
    return mp.exp(mp.pi * I * tau / 12) * p


def thetas(tau):
    t2 = t3 = t4 = mp.mpc(0)
    for n in range(-60, 61):
        e2 = mp.exp(mp.pi * I * tau * (n + mp.mpf(1) / 2) ** 2)
        e3 = mp.exp(mp.pi * I * tau * n * n)
        t2 += e2
        t3 += e3
        t4 += (-1) ** (n % 2) * e3
    return t2, t3, t4


def cvec(tau):
    t2, t3, t4 = thetas(tau)
    e3 = 24 * eta(tau) ** 3
    return mp.matrix([-t2 ** 2 * (t3 ** 4 + t4 ** 4) / e3, t4 ** 2 * (t2 ** 4 + t3 ** 4) / e3,
                      I * t3 ** 2 * (t2 ** 4 - t4 ** 4) / e3])


def fit(points, plant=None):
    """R_T and R_S by least squares over the points; return them and the fits' residuals."""
    n = len(points)
    C = mp.matrix(3, n)
    CT = mp.matrix(3, n)
    CS = mp.matrix(3, n)
    for j, tau in enumerate(points):
        c = cvec(tau)
        ct = cvec(tau + 1)
        cs = cvec(-1 / tau)
        w = mp.exp(mp.mpf(1) / 2 * mp.log(tau)) if plant == "H2" else mp.exp(mp.mpf(3) / 2 * mp.log(tau))
        for i in range(3):
            C[i, j] = c[i]
            CT[i, j] = ct[i]
            CS[i, j] = cs[i] / (w * mp.exp(-3 * mp.pi * I / 4))
    # R C = C'  ->  R = C' C^H (C C^H)^-1
    G = C * C.H
    RT = CT * C.H * mp.inverse(G)
    RS = CS * C.H * mp.inverse(G)
    res = max(mnorm(RT * C - CT), mnorm(RS * C - CS))
    return RT, RS, res


def h2(plant=None, report=None):
    P1 = [I, mp.mpf(1) / 2 + I, -mp.mpf(1) / 3 + 6 * I / 5, mp.mpf(1) / 5 + 9 * I / 10, mp.mpf(2) / 7 + 3 * I / 2]
    P2 = [mp.mpf(3) / 4 + I, -mp.mpf(1) / 4 + 4 * I / 5, mp.mpf(2) / 5 + 7 * I / 5, 6 * I / 5, -mp.mpf(3) / 5 + I]
    RT, RS, r1 = fit(P1, plant)
    RT2, RS2, r2 = fit(P2, plant)
    tiny = mp.mpf(10) ** -30
    same = mnorm(RT - RT2) < tiny and mnorm(RS - RS2) < tiny
    HT = RT
    HS = mp.exp(-3 * mp.pi * I / 4) * RS
    unit = mnorm(HT * HT.H - mp.eye(3)) < tiny and mnorm(HS * HS.H - mp.eye(3)) < tiny
    T, S = rho_T()
    # intertwiner: U T - HT U = 0, U S - HS U = 0, U as a 9-vector (row-major)
    M = mp.matrix(18, 9)
    for blk, (A, B) in enumerate([(T, HT), (S, HS)]):
        for i in range(3):
            for j in range(3):
                row = blk * 9 + i * 3 + j
                # (U A)[i, j] = sum_k U[i, k] A[k, j];  (B U)[i, j] = sum_k B[i, k] U[k, j]
                for k in range(3):
                    M[row, i * 3 + k] += A[k, j]
                    M[row, k * 3 + j] -= B[i, k]
    U_, sv, V_ = mp.svd_c(M)  # M = U_ diag(sv) V_, so V_'s rows are the conjugated right singular vectors
    svs = sorted([abs(sv[i]) for i in range(len(sv))])
    null = sum(1 for x in svs if x < tiny)
    idx = min(range(len(sv)), key=lambda i: abs(sv[i]))
    v = mp.matrix([V_[idx, k].conjugate() for k in range(9)])
    U = mp.matrix(3, 3)
    for i in range(3):
        for j in range(3):
            U[i, j] = v[i * 3 + j]
    G = U.H * U
    c = G[0, 0].real
    unit_U = mnorm(G - c * mp.eye(3)) < tiny * abs(c)
    U = U / mp.sqrt(c)
    eq = max(mnorm(U * T * U.H - HT), mnorm(U * S * U.H - HS))
    ok = r1 < tiny and r2 < tiny and same and unit and null == 1 and unit_U and eq < tiny
    if report is not None:
        report["H2"] = (r1, r2, mnorm(RT - RT2), null, svs[:2], eq)
        hand = mp.matrix([[mp.exp(I * mp.pi / 4), 0, 0], [0, 0, mp.exp(I * mp.pi / 4)],
                          [0, mp.exp(-3 * I * mp.pi / 4), 0]])
        report["H2 R_T against the hand form"] = mnorm(RT - hand)
    return ok, null


# ---------------- H3
W3 = (2, 1, 1, 0, 0, 0)
W2 = (3, 0, 0, 1, 0, 0)
WG = (6, 3, 3, 2, 1, 1)
WG0 = (6, 3, 3, 2, 1, 0)


def h3(plant=None, report=None):
    wg = WG0 if plant == "H3" else WG
    dicts = list(itertools.product((1, -1), repeat=6))

    def n(w, s):
        return (9 * sum(a * b for a, b in zip(w, s))) % 24

    su3 = [s for s in dicts if n(W3, s) == 0]
    su2_vals = sorted(set(n(W2, s) for s in dicts))
    su2_free = sum(1 for s in dicts if n(W2, s) == 0)
    grav = sum(1 for s in su3 if n(wg, s) == 0)
    grav0 = sum(1 for s in su3 if n(WG0, s) == 0)
    fc = sum(1 for s in dicts if all((3 * sum(a * b for a, b in zip(w, s))) % 4 == 0 for w in (W3, W2, wg)))
    cubic = sum(1 for s in dicts if sum(a * b for a, b in zip(wg, s)) == 0)
    i31 = (1,) * 6
    m_det = (-9 * (2 + 1 + 1)) % 24
    kw = sorted(set(k % 4 for k in range(24) if (6 * k - m_det) % 24 == 0))
    i31_fc = all((3 * sum(w)) % 4 == 0 for w in (W3, W2, wg))
    A31 = sum(wg)
    vals = (len(su3), su2_free, su2_vals, grav, grav0, fc, cubic, n(W3, i31), kw, i31_fc, A31)
    ok = vals == (16, 0, [6, 12, 18], 4, 0, 8, 4, 12, [2], True, 16)
    if report is not None:
        report["H3"] = vals
    return ok, vals


# ---------------- H4
TRI = (1, -1, -1, 0, 0, 0)
DBL = (1, 0, 0, 1, 0, 0)


HYP6 = (1, -4, 2, -3, 6, 0)  # 6 Y


def realisable_orders(s, fields, hyp6, uniform=False):
    """Orders of z = i^k realised: phases in units of 1/864, x = m / 144 over [0, 6)."""
    orders = set()
    for k in range(4):
        found = False
        for a in range(3):
            for b in range(2):
                for m in range(144 * 6):
                    if all((a * TRI[f] * 288 + b * DBL[f] * 432 + m * hyp6[f]
                            - k * (1 if uniform else s[f]) * 216) % 864 == 0 for f in fields):
                        found = True
                        break
                if found:
                    break
            if found:
                break
        if found:
            orders.add(4 // math.gcd(4, k) if k else 1)
    return orders


def h4(plant=None, report=None):
    hyp = (6,) * 6 if plant == "H4" else HYP6
    dicts = list(itertools.product((1, -1), repeat=6))
    with_nu = [s for s in dicts if max(realisable_orders(s, range(6), hyp)) > 1]
    without = [s for s in dicts if max(realisable_orders(s, range(5), hyp)) > 1]
    i31 = max(realisable_orders((1,) * 6, range(6), hyp))
    if report is not None:
        report["H4 uniform-z reading"] = (max(realisable_orders((1,) * 6, range(6), hyp, True)),
                                         max(realisable_orders((1,) * 6, range(5), hyp, True)))
    ok = len(with_nu) == 0 and len(without) == 0 and i31 == 1
    return ok, (len(with_nu), len(without), i31)


ONE = {"H1": lambda p: h1(p)[0], "H2": lambda p: h2(p)[0], "H3": lambda p: h3(p)[0], "H4": lambda p: h4(p)[0]}


def main():
    if PLANT:
        held = ONE[PLANT](PLANT)
        print("DECISIVE: plant %s alone, its check holds: %s" % (PLANT, held))
        sys.exit(1 if not held else 0)
    if CONTROL:
        caught = {k: not ONE[k](k) for k in ONE}
        print("CONTROL: plants %s; each planted check fails: %s (%s)" % (sorted(caught), all(caught.values()), caught))
        sys.exit(1 if all(caught.values()) else 0)
    rep = {}
    v1, d1 = h1()
    print("DECISIVE: H1 |G_T| = %d, scalars %d (mu_4: %s), det = chi_eta^9 %s, s^2 = (s t)^3 %s, s^8 = I %s: %s"
          % (d1[0], d1[1], d1[1] == 4, d1[2], d1[3], d1[4], v1))
    v2, null = h2(None, rep)
    r1, r2, dRT, _, sv2, eq = rep["H2"]
    print("  H2 fit residuals %s, %s; point sets differ by %s; least singular values %s, %s; ||U rho_T U^H - rho_H|| %s"
          % (mp.nstr(r1, 3), mp.nstr(r2, 3), mp.nstr(dRT, 3), mp.nstr(sv2[0], 3), mp.nstr(sv2[1], 3), mp.nstr(eq, 3)))
    print("  H2 R_T against the hand form, max entry difference %s" % mp.nstr(rep["H2 R_T against the hand form"], 3))
    print("DECISIVE: H2 R_T, R_S fitted below 1e-30 on two point sets and equal, rho_H unitary, intertwiners of "
          "dimension %d, U unitary with U rho_T U^H = rho_H below 1e-30: %s" % (null, v2))
    v3, d3 = h3(None, rep)
    print("DECISIVE: H3 SU3-free %d of 64, SU2-free %d (values %s), gravity-free %d of 16 (%d without nu^c), F_c "
          "free %d of 64, cubic-free %d of 64; I-31 n_SU3 %d, K_W mod 4 in %s, F_c free %s, A %d: %s"
          % (d3 + (v3,)))
    v4, d4 = h4(None, rep)
    print("DECISIVE: H4 dictionaries with a nontrivial uniform scalar: %d with nu^c, %d without; I-31's largest order "
          "%d: %s" % (d4 + (v4,)))
    print("  reading, not in the verdict: z on every field whatever s, I-31's largest order with nu^c %d, without %d"
          % rep["H4 uniform-z reading"])
    print("VERDICT: H1 to H4 hold: %s" % all([v1, v2, v3, v4]))


if __name__ == "__main__":
    main()
