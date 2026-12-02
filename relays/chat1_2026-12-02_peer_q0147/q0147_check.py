#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0147 (fam3-v1-high-02; roadmap step 5, the curved cusp's mirror wall), in
part: a second computation in this seat's own code (mpmath). It imports nothing of main's or of the producer's code and
reads no file of the producer's (its frozen certificate is not opened). Nothing is compared with any measured value.

    python3 relays/chat1_2026-12-02_peer_q0147/q0147_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-02_peer_q0147/q0147_check.py --control    # every plant at once; exits 1 if all caught
    python3 relays/chat1_2026-12-02_peer_q0147/q0147_check.py --plant P2   # one plant alone; exits 1 if caught

THE CARD, as this seat's masked copy shows it (its definitions are unmasked): at tau_c = 2 i sqrt(3), Lame's equation
y'' + (wp(z | tau_c)/4 + c_star) y = 0 with c_star = 0.6906751175680207382202541909713659 is the Fuchsian one (real
monodromy), its traces (x, y, z) = (2.13324570636365858, 5.74908397764583818, 6.13210435541854401) obey
x^2 + y^2 + z^2 - x y z = 0; the conformal factors exp(phi) = |u'|/Im u at z_k^(s) = (s k + (k + 1) tau_c)/6 are
[1.102275607927251, 0.795031802667754, 0.726056374961621] for s = +-1 and [1.102275607927251, 0.795177787694450,
0.726076557371520] for s = 0; from the Gramian K_L (k00, k11, k01, k12 given) and the pencils A_a^(s), the Bargmann
invariant B(s) is +0.000203839384... at s = +1, its negative at s = -1, and zero at s = 0 and on the mirror-even pair;
cond(K_L) = 2.092352908 and ||[K_L, J_3^(+1)]||_F = 0.968375551.

DEFINITIONS, the card's: wp for the lattice (1, tau_c); the monodromy from z_0 = (1 + tau_c)/2 along z_0 -> z_0 + 1
(M_A) and z_0 -> z_0 + tau_c (M_B), straight paths; x = tr M_A, y = tr M_B, z = tr(M_A M_B) (read: the trace of the
product, up to the common sign of a lift, so absolute values are compared). exp(phi) = |u'|/Im u for u a ratio of
solutions in a basis where the monodromy is real; here exp(phi) = 2 sqrt(|det H|) |W| / |Y H Y^dag|, H the
monodromy-invariant hermitian form, W the Wronskian, Y the solution pair (path-independent). psi_j(z) = sum_{n=-10}^{10}
exp(3 i pi tau (n + j/3)^2 + 2 pi i (3n + j) z); J_1(z) = theta_1(pi z | tau); S(z; p) = J_1'(0) J_1(z + p) / (2 pi
J_1(z) J_1(p)); Psi^(s)_jk = psi_j(z_k^(s)) (read); K_R^(s) = diag(exp(-phi(z_k^(s)))); P_cyc, J_3^(s), p^(s), A_1..A_3
as the card states; W_a = K_L^(-1/2) A_a K_R^(-1/2), H_a = W_a W_a^dag, U_a its eigenvectors ascending, V = U_1^dag U_2,
B = Im(V_00 V_11 conj(V_01) conj(V_10)); B_even from H_a^(+1) + H_a^(-1). K_L read as [[k00, k01, k01], [k01, k11, k12],
[k01, k12, k11]] (real symmetric, j <-> -j invariant), with the card's four entries.

WHAT THIS SEAT KNEW BEFORE: Lame's equation and uniformising accessory parameters near 0.6907 on other moduli, from its
own October work (relays/chat1_2026-10-23_attack/, chat1_2026-10-28_exact_end/, B1667's newton walk) and its P-589 (c)
cards; main's canonical-end tables (B1667, B1927), which hold accessory parameters at their points (tau_c is not one of
them); Q0098's earlier masked card (not checked). Nothing of this card's traces, conformal factors or Bargmann values
was computed before. Not blind to the mass ratios (W-L1); nothing here uses them.

THE CONDITION, written before this script's first run. The card holds where this seat checks it if and only if P1 to
P4 all hold (30 digits; ODE by mpmath's Taylor integrator):
  P1. At c_star: |Im| of x, y, z below 1e-15; |x|, |y|, |z| equal the card's within 1e-15 (relative); the Markoff sum
      x^2 + y^2 + z^2 - x y z within 1e-12 of 0; and at c_star +- 1e-6 the largest |Im| of the three above 1e-9 (c_star
      is where the monodromy turns real).
  P2. The nine conformal factors equal the card's within 1e-12 (relative).
  P3. With the card's K_L: cond(K_L) = 2.092352908 and ||[K_L, J_3^(+1)]||_F = 0.968375551 within 5e-9; B(+1) =
      0.000203839384 within 1e-9 (relative); |B(+1) + B(-1)|, |B(0)| and |B_even| below 1e-25.
  P4. The identity B^2 = det(i[H_1, H_2])^2 / (4 disc(H_1) disc(H_2)), disc the product of the squared eigenvalue
      differences, at s = +1 and s = -1, within 1e-20 (relative).
  A failure is a fault in the card as this seat reads it, or in this seat's reading or computation; the note says which.
Information: the Wronskians (1), the Laurent constant of wp and the residual of wp'^2 = 4 wp^3 - g2 wp - g3.

PRIOR, by hand: P1 likely (the card's traces satisfy the Markoff relation as printed); P2 and P3 uncertain (they rest on
readings of Psi, K_L's pattern and the order of the product M_A M_B); P4 holds as an identity for 3 x 3 hermitian pairs.

RUN 2 (after run 1, before its run): run 1 integrated Lame's equation with mpmath's odefun and was stopped by this seat
after about 15 minutes, having printed only the two information lines, as too slow for main's 30-minute limit. Run 2
integrates by Taylor series in steps: wp's coefficients at each centre from wp'' = 6 wp^2 - g2/2 (wp and wp' from theta
functions), the solutions' from the equation, order 80, each step within 0.3 of the distance to the nearest pole.
Nothing else changes; the condition stands as written. RUN 3 (after run 2, before its run): run 2 stopped at P4 on an
unpacking error (H_1, H_2 taken from the three pencils of a mirror value); fixed in that one line. Nothing else changes.

PLANTS (--control: all at once; --plant P#: one alone; exit 1 if caught): P1 c_star + 1e-6 used as c_star; P2 the
invariant form replaced by a non-invariant one (H + 0.01 I); P3 K_L's k12 sign flipped; P4 the discriminant of H_1
halved.

NOT CHECKED: K_L's entries themselves (the area integral of the curved metric), the Gauss-Bonnet area, the collar L_2,
the Rayleigh shift (17 %), the 72-trial GL(3, C)^4 invariance, the four replacement countermodels, the certificate.
"""
import sys

import mpmath as mp

PARTS = ["P1", "P2", "P3", "P4"]
if "--control" in sys.argv:
    PLANT = set(PARTS)
elif "--plant" in sys.argv:
    PLANT = {sys.argv[sys.argv.index("--plant") + 1]}
else:
    PLANT = set()
mp.mp.dps = 30
TAU = 2j * mp.sqrt(3)
Q0 = mp.exp(1j * mp.pi * TAU)
_QQ = Q0 ** 2
E2 = 1 - 24 * mp.nsum(lambda n: n * _QQ ** n / (1 - _QQ ** n), [1, mp.inf])
CSTAR = mp.mpf("0.6906751175680207382202541909713659")
TRACES = [mp.mpf("2.13324570636365858"), mp.mpf("5.74908397764583818"), mp.mpf("6.13210435541854401")]
PHI_PM = [mp.mpf(v) for v in ("1.102275607927251", "0.795031802667754", "0.726056374961621")]
PHI_0 = [mp.mpf(v) for v in ("1.102275607927251", "0.795177787694450", "0.726076557371520")]
K = {"k00": mp.mpf("1.311524477810308"), "k11": mp.mpf("0.626985506236556"), "k01": mp.mpf("0.007494857811598"),
     "k12": mp.mpf("0.000075024558686")}
Z0 = (1 + TAU) / 2


def say(text):
    print("DECISIVE: " + text, flush=True)


def wp(z):
    t0 = mp.jtheta(1, mp.pi * z, Q0)
    t1 = mp.jtheta(1, mp.pi * z, Q0, 1)
    t2 = mp.jtheta(1, mp.pi * z, Q0, 2)
    return -mp.pi ** 2 * (t2 * t0 - t1 ** 2) / t0 ** 2 - mp.pi ** 2 * E2 / 3


def wp1(z):
    t = [mp.jtheta(1, mp.pi * z, Q0, d) for d in range(4)]
    return -mp.pi ** 3 * (t[3] * t[0] ** 2 - 3 * t[2] * t[1] * t[0] + 2 * t[1] ** 3) / t[0] ** 3


_E = [None]


def g2():
    if _E[0] is None:
        e1, e2, e3 = wp(mp.mpf(1) / 2), wp(TAU / 2), wp((1 + TAU) / 2)
        _E[0] = -4 * (e1 * e2 + e2 * e3 + e3 * e1)
    return _E[0]


def pole_distance(z):
    n = int(mp.nint(mp.im(z) / mp.im(TAU)))
    best = mp.inf
    for nn in (n - 1, n, n + 1):
        for m in range(int(mp.floor(mp.re(z))) - 1, int(mp.floor(mp.re(z))) + 3):
            best = min(best, abs(z - (m + nn * TAU)))
    return best


def step(c, a, h, Y, N=80):
    """the solutions (y, y') of two columns, from a to a + h by Taylor series"""
    p = [wp(a), wp1(a)]
    G = g2()
    for n in range(N - 1):
        conv = mp.fsum(p[k] * p[n - k] for k in range(n + 1))
        p.append((6 * conv - (G / 2 if n == 0 else 0)) / ((n + 2) * (n + 1)))
    qk = [pk / 4 for pk in p]
    qk[0] += c
    out = mp.matrix(2, 2)
    for col in range(2):
        y = [Y[0, col], Y[1, col]]
        for n in range(N - 1):
            y.append(-mp.fsum(qk[k] * y[n - k] for k in range(n + 1)) / ((n + 2) * (n + 1)))
        out[0, col] = mp.fsum(y[n] * h ** n for n in range(N + 1))
        out[1, col] = mp.fsum(n * y[n] * h ** (n - 1) for n in range(1, N + 1))
    return out


def transport(c, z1, z0=Z0):
    """the fundamental matrix [[y1, y2], [y1', y2']] at z1, from the identity at z0, along the straight path"""
    Y = mp.eye(2)
    a = z0
    while abs(z1 - a) > mp.mpf(10) ** (-mp.mp.dps + 5):
        hmax = mp.mpf("0.3") * pole_distance(a)
        h = z1 - a
        if abs(h) > hmax:
            h = h / abs(h) * hmax
        Y = step(c, a, h, Y)
        a = a + h
    return Y


def monodromy(c):
    MA = transport(c, Z0 + 1)
    MB = transport(c, Z0 + TAU)
    return MA, MB


def invariant_form(MA, MB):
    """the hermitian H with M H M^dag = H for both (solutions as a row Y, continued as Y -> Y M); solved for
    H = a E11 + b (E12 + E21) + d (i E12 - i E21) + e E22 by least squares"""
    def eqs(M):
        rows = []
        basis = [mp.matrix([[1, 0], [0, 0]]), mp.matrix([[0, 1], [1, 0]]), mp.matrix([[0, 1j], [-1j, 0]]),
                 mp.matrix([[0, 0], [0, 1]])]
        cols = []
        for Bm in basis:
            D = M * Bm * M.H - Bm
            cols.append([D[i, j] for i in range(2) for j in range(2)])
        for r in range(4):
            rows.append([cols[k][r] for k in range(4)])
        return rows, basis
    rA, basis = eqs(MA)
    rB, _ = eqs(MB)
    A = mp.matrix(rA + rB)
    Ar = mp.matrix([[mp.re(A[i, j]) for j in range(4)] for i in range(8)] +
                   [[mp.im(A[i, j]) for j in range(4)] for i in range(8)])
    U, S, Vh = mp.svd_r(Ar)
    v = [Vh[3, j] for j in range(4)]
    H = sum((v[k] * basis[k] for k in range(4)), mp.zeros(2, 2))
    return H, S[3] / S[0]


def phi_factor(z, c, H, plant=False):
    if plant:
        H = H + mp.mpf("0.01") * mp.eye(2)
    M = transport(c, z)
    Wr = mp.det(M)
    Y = mp.matrix([[M[0, 0], M[0, 1]]])                 # the row (y1(z), y2(z))
    h = (Y * H * Y.H)[0, 0]
    return 2 * mp.sqrt(abs(mp.det(H))) * abs(Wr) / abs(h), Wr


def zk(s, k):
    return (s * k + (k + 1) * TAU) / 6


def psi(j, z):
    return mp.fsum(mp.exp(3j * mp.pi * TAU * (n + mp.mpf(j) / 3) ** 2 + 2j * mp.pi * (3 * n + j) * z)
                   for n in range(-10, 11))


def J1(z, d=0):
    return mp.jtheta(1, mp.pi * z, Q0, d) * (mp.pi ** d)


def szego(z, p):
    return J1(0, 1) * J1(z + p) / (2 * mp.pi * J1(z) * J1(p))


def KL(plant=False):
    k12 = -K["k12"] if plant else K["k12"]
    return mp.matrix([[K["k00"], K["k01"], K["k01"]], [K["k01"], K["k11"], k12], [K["k01"], k12, K["k11"]]])


def msqrt_inv(Km):
    E, Q = mp.eigsy(Km)
    D = mp.diag([1 / mp.sqrt(e) for e in E])
    return Q * D * Q.T


def pencils(s, phis, Km):
    Pc = mp.matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
    if s == 0:
        p = (1 + TAU) / 2
        J3 = Pc
        shifts = [lambda z: -z, lambda z: z + mp.mpf(1) / 2, lambda z: z]
    else:
        p = (s + TAU) / 6
        J3 = mp.diag([1, mp.exp(2j * mp.pi * s / 3), mp.exp(4j * mp.pi * s / 3)]) * Pc
        shifts = [lambda z: -z - mp.mpf(s) / 12, lambda z: z + mp.mpf(1) / 2, lambda z: z + mp.mpf(s) / 6]
    zs = [zk(s, k) for k in range(3)]
    Psi = mp.matrix([[psi(j, zs[k]) for k in range(3)] for j in range(3)])
    A = []
    for a in range(3):
        Dg = mp.diag([szego(shifts[a](zs[k]), p) for k in range(3)])
        A.append((Psi if a == 0 else J3 * Psi) * Dg)
    Ki = msqrt_inv(Km)
    Kr = mp.diag([mp.sqrt(phis[k]) for k in range(3)])        # K_R^(-1/2) = diag(exp(phi/2))
    W = [Ki * Aa * Kr for Aa in A]
    return [Wa * Wa.H for Wa in W]


def bargmann(H1, H2):
    E1, U1 = mp.eighe(H1)
    E2_, U2 = mp.eighe(H2)
    o1 = sorted(range(3), key=lambda i: mp.re(E1[i]))
    o2 = sorted(range(3), key=lambda i: mp.re(E2_[i]))
    U1 = mp.matrix([[U1[r, o1[c]] for c in range(3)] for r in range(3)])
    U2 = mp.matrix([[U2[r, o2[c]] for c in range(3)] for r in range(3)])
    V = U1.H * U2
    B = mp.im(V[0, 0] * V[1, 1] * mp.conj(V[0, 1]) * mp.conj(V[1, 0]))
    ev1 = sorted(mp.re(E1[i]) for i in range(3))
    ev2 = sorted(mp.re(E2_[i]) for i in range(3))
    return B, ev1, ev2


def disc(ev):
    return ((ev[0] - ev[1]) * (ev[0] - ev[2]) * (ev[1] - ev[2])) ** 2


def main():
    res = {}
    z = mp.mpf("1e-8")
    print("  (information) wp(z) - 1/z^2 at z = 1e-8: %s" % mp.nstr(abs(wp(z) - 1 / z ** 2), 3), flush=True)
    e1, e2, e3 = wp(mp.mpf(1) / 2), wp(TAU / 2), wp((1 + TAU) / 2)
    g2, g3 = -4 * (e1 * e2 + e2 * e3 + e3 * e1), 4 * e1 * e2 * e3
    zt = mp.mpc("0.3", "0.7")
    print("  (information) wp'^2 - (4 wp^3 - g2 wp - g3) at 0.3 + 0.7i: %s"
          % mp.nstr(abs(mp.diff(wp, zt) ** 2 - (4 * wp(zt) ** 3 - g2 * wp(zt) - g3)), 3), flush=True)
    c = CSTAR + (mp.mpf("1e-6") if "P1" in PLANT else 0)
    MA, MB = monodromy(c)
    tr = [MA[0, 0] + MA[1, 1], MB[0, 0] + MB[1, 1]]
    P = MA * MB
    tr.append(P[0, 0] + P[1, 1])
    im = max(abs(mp.im(t)) for t in tr)
    rel = max(abs(abs(t) / T - 1) for t, T in zip(tr, TRACES))
    x, y, zz = tr
    markoff = abs(x ** 2 + y ** 2 + zz ** 2 - x * y * zz)
    off = []
    for d in (mp.mpf("1e-6"), -mp.mpf("1e-6")):
        A2, B2 = monodromy(CSTAR + d)
        t2 = [A2[0, 0] + A2[1, 1], B2[0, 0] + B2[1, 1], (A2 * B2)[0, 0] + (A2 * B2)[1, 1]]
        off.append(max(abs(mp.im(t)) for t in t2))
    res["P1"] = bool(im < 1e-15 and rel < 1e-15 and markoff < 1e-12 and min(off) > 1e-9)
    say("P1 at c_star: max |Im tr| %.1e; max relative difference from the card's |traces| %.1e; Markoff residual %.1e; "
        "at c_star +- 1e-6, max |Im tr| %.1e and %.1e: %s" % (float(im), float(rel), float(markoff), float(off[0]),
                                                             float(off[1]), res["P1"]))
    print("  (information) det M_A - 1 = %.1e, det M_B - 1 = %.1e" % (float(abs(mp.det(MA) - 1)),
                                                                     float(abs(mp.det(MB) - 1))), flush=True)
    if "P1" in PLANT:
        MA, MB = monodromy(CSTAR)
    H, sv = invariant_form(MA, MB)
    print("  (information) the invariant form: null singular value ratio %.1e, det %s" % (float(sv),
                                                                                       mp.nstr(mp.det(H), 5)),
          flush=True)
    phis = {}
    worst = 0
    for s, ref in ((1, PHI_PM), (-1, PHI_PM), (0, PHI_0)):
        vals = []
        for k in range(3):
            f, Wr = phi_factor(zk(s, k), CSTAR, H, plant="P2" in PLANT)
            vals.append(f)
        phis[s] = vals
        worst = max(worst, max(abs(v / r - 1) for v, r in zip(vals, ref)))
    res["P2"] = bool(worst < 1e-12)
    say("P2 the nine conformal factors against the card's: max relative difference %.1e: %s"
        % (float(worst), res["P2"]))
    Km = KL(plant="P3" in PLANT)
    ev = sorted(mp.eigsy(Km)[0])
    cond = ev[-1] / ev[0]
    J3 = mp.diag([1, mp.exp(2j * mp.pi / 3), mp.exp(4j * mp.pi / 3)]) * mp.matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
    Cm = Km * J3 - J3 * Km
    fro = mp.sqrt(mp.fsum(abs(Cm[i, j]) ** 2 for i in range(3) for j in range(3)))
    Hs = {s: pencils(s, phis[s], Km) for s in (1, -1, 0)}
    Bp, ev1p, ev2p = bargmann(Hs[1][0], Hs[1][1])
    Bm, ev1m, ev2m = bargmann(Hs[-1][0], Hs[-1][1])
    B0, _, _ = bargmann(Hs[0][0], Hs[0][1])
    Be, _, _ = bargmann(Hs[1][0] + Hs[-1][0], Hs[1][1] + Hs[-1][1])
    res["P3"] = bool(abs(cond - mp.mpf("2.092352908")) < 5e-9 and abs(fro - mp.mpf("0.968375551")) < 5e-9
                     and abs(Bp / mp.mpf("0.000203839384") - 1) < 1e-9 and abs(Bp + Bm) < 1e-25 and abs(B0) < 1e-25
                     and abs(Be) < 1e-25)
    say("P3 cond(K_L) %s; ||[K_L, J_3]||_F %s; B(+1) %s (the card's 0.000203839384); |B(+1) + B(-1)| %.1e; |B(0)| "
        "%.1e; |B_even| %.1e: %s" % (mp.nstr(cond, 10), mp.nstr(fro, 10), mp.nstr(Bp, 12), float(abs(Bp + Bm)),
                                    float(abs(B0)), float(abs(Be)), res["P3"]))
    worst4 = 0
    for s, Bv, e1v, e2v in ((1, Bp, ev1p, ev2p), (-1, Bm, ev1m, ev2m)):
        H1, H2 = Hs[s][0], Hs[s][1]
        C = 1j * (H1 * H2 - H2 * H1)
        d1 = disc(e1v) / (2 if "P4" in PLANT else 1)
        rhs = mp.re(mp.det(C)) ** 2 / (4 * d1 * disc(e2v))
        worst4 = max(worst4, abs(Bv ** 2 / rhs - 1))
    res["P4"] = bool(worst4 < 1e-20)
    say("P4 B^2 = det(i[H_1, H_2])^2 / (4 disc disc) at s = +-1: max relative difference %.1e: %s"
        % (float(worst4), res["P4"]))
    if PLANT:
        caught = {p: not res[p] for p in sorted(PLANT)}
        print("CONTROL: plants caught %s" % caught)
        return 1 if all(caught.values()) else 0
    say("VERDICT: the card holds where this seat checks it (P1-P4): %s; %s" % (all(res.values()), res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
