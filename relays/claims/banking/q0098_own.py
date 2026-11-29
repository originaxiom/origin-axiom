#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0098: an own recomputation from the card's definitions, sharing nothing with the
producer's code. Derivation only: no value is compared with a measured one.
  L Lame: wp at tau_c = 2 i sqrt 3 from theta functions (its Laurent series checked); the monodromy of
    y'' + (wp/4 + c) y = 0 along z_0 -> z_0 + 1 and z_0 -> z_0 + tau_c (scipy DOP853); c* the root of Im tr(T_A T_B) in
    (0.55, 0.72); the traces and the Markoff relation.
  U this seat's own uniformisation: the Frobenius basis at the puncture (exponent 1/2 double), u = kappa y_2/y_1 + beta with
    kappa = 1/(2 pi i) (the puncture a translation by 1) and beta fixed by making both monodromies real; e^phi =
    |kappa W| / (|y_1|^2 Im u), canonical under real affine changes of u. Then the hyperbolic area over the rectangle centred
    at the puncture (polar quadrature, the cusp tail analytic), and the curved Gramian K_L as written.
  Y the whitened readout as written (K_R from phi at the 6-torsion points, Q0089's matrices): ratios, split, J, and 72
    GL(3, C)^5 changes K -> G K G^dagger, Y -> G_L Y G_R^dagger.
    python3 relays/claims/banking/q0098_own.py                 the decisive run
    python3 relays/claims/banking/q0098_own.py --plant-c       the failing control: c = 0.62 in place of c*, whose
                                                               monodromy is not real and whose area is not 2 pi
Exit 0 when every recomputed value comes out as the card states; 1 otherwise."""
import sys
import re as _re
_print = print
def _stable(s):
    """decisive lines free of machine noise: a number at or below 1e-9 in scientific notation prints as ~0, and a decimal
    with nine or more places as nine significant digits (M71 point 4)"""
    s = _re.sub(r"(?<![<>=] )-?\d+(?:\.\d+)?e([-+])(\d+)",
                lambda m: "~0" if float(m.group(0)) == 0 or (m.group(1) == "-" and int(m.group(2)) >= 9) else m.group(0), s)
    return _re.sub(r"-?\d+\.\d{9,}", lambda m: "%.9g" % float(m.group(0)), s)
def print(*a, **k):
    if a and isinstance(a[0], str) and a[0].startswith("DECISIVE:"):
        a = (_stable(a[0]),) + a[1:]
    _print(*a, **k)
import numpy as np
import mpmath as mp
ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-c"]):
    print("usage: no argument, or --plant-c"); sys.exit(2)
PLANT = ARGS == ["--plant-c"]
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False

from scipy.integrate import solve_ivp
from scipy.optimize import brentq, least_squares
tau = 2j * np.sqrt(3); q = np.exp(1j * np.pi * tau); IM = 2 * np.sqrt(3)
nn = np.arange(-12, 13)
def th(k, z):
    z = np.asarray(z, dtype=complex)[..., None]
    if k == 1: return np.sum(-1j * (-1.0) ** nn * q ** ((nn + 0.5) ** 2) * np.exp(1j * (2 * nn + 1) * np.pi * z), -1)
    if k == 2: return np.sum(q ** ((nn + 0.5) ** 2) * np.exp(1j * (2 * nn + 1) * np.pi * z), -1)
    if k == 3: return np.sum(q ** (nn * nn) * np.exp(2j * nn * np.pi * z), -1)
    if k == 4: return np.sum((-1.0) ** nn * q ** (nn * nn) * np.exp(2j * nn * np.pi * z), -1)
t2, t3, t4 = th(2, 0), th(3, 0), th(4, 0)
def wp(z):
    return (np.pi * t2 * t3 * th(4, z) / th(1, z)) ** 2 - np.pi ** 2 / 3 * (t2 ** 4 + t3 ** 4)
e1 = np.pi ** 2 / 3 * (t3 ** 4 + t4 ** 4); e2 = -np.pi ** 2 / 3 * (t2 ** 4 + t3 ** 4); e3 = np.pi ** 2 / 3 * (t2 ** 4 - t4 ** 4)
g2 = 2 * (e1 ** 2 + e2 ** 2 + e3 ** 2); g3 = 4 * e1 * e2 * e3
NL = 420
ck = np.zeros(NL // 2 + 2, dtype=complex)        # wp = z^-2 + sum_k ck[k] z^(2k)
ck[1] = g2 / 20; ck[2] = g3 / 28
for k in range(3, len(ck)):
    ck[k] = 3 / ((2 * k + 3) * (k - 2)) * sum(ck[m] * ck[k - 1 - m] for m in range(1, k - 1))
def frob(c):
    """y1 = z^(1/2) sum a_n z^n, y2 = y1 log z + z^(1/2) sum b_n z^n for y'' + (wp/4 + c) y = 0"""
    qq = np.zeros(NL + 1, dtype=complex)           # wp/4 + c - 1/(4 z^2) = sum qq[j] z^j
    qq[0] = c
    for k in range(1, len(ck)):
        if 2 * k <= NL: qq[2 * k] = ck[k] / 4
    a = np.zeros(NL + 1, dtype=complex); b = np.zeros(NL + 1, dtype=complex); a[0] = 1
    for n in range(1, NL + 1):
        sa = sum(a[n - 2 - j] * qq[j] for j in range(0, n - 1))
        sb = sum(b[n - 2 - j] * qq[j] for j in range(0, n - 1))
        a[n] = -sa / n ** 2
        b[n] = (-2 * n * a[n] - sb) / n ** 2
    return a, b
def local(a, b, z):
    """(y1, y2, y1', y2') at z (|z| < 1), principal log"""
    z = np.asarray(z, dtype=complex)
    pw = z[..., None] ** np.arange(NL + 1)
    A = pw @ a; B = pw @ b
    dA = (pw[..., :-1] * np.arange(1, NL + 1)) @ a[1:]
    dB = (pw[..., :-1] * np.arange(1, NL + 1)) @ b[1:]
    s = np.sqrt(z); L = np.log(z)
    y1 = s * A; y1p = 0.5 / s * A + s * dA
    w = s * B; wpz = 0.5 / s * B + s * dB
    y2 = y1 * L + w; y2p = y1p * L + y1 / z + wpz
    return y1, y2, y1p, y2p
def ode_path(c, zs, zt, Y0, nout=None):
    d = zt - zs
    def f(t, Y):
        Yc = Y[:4] + 1j * Y[4:]
        z = zs + t * d
        Q = wp(z) / 4 + c
        out = np.array([Yc[2] * d, Yc[3] * d, -Q * Yc[0] * d, -Q * Yc[1] * d])
        return np.concatenate([out.real, out.imag])
    Yr = np.concatenate([np.real(Y0), np.imag(Y0)])
    sol = solve_ivp(f, (0, 1), Yr, method="DOP853", rtol=1e-13, atol=1e-15, t_eval=nout, dense_output=False)
    Y = sol.y[:4] + 1j * sol.y[4:]
    return Y
def solve_cstar():
    def trAB(c):
        a, b = frob(c)
        zb = 0.5 + 0.5j
        Mats = []
        for d in (1.0, tau):
            y1, y2, y1p, y2p = local(a, b, zb)
            Phi0 = np.array([[y1, y2], [y1p, y2p]])
            Yt = ode_path(c, zb, zb + d, np.array([y1, y2, y1p, y2p]))[:, -1]
            y1t, y2t, y1pt, y2pt = local(a, b, zb + d - (1 if d == 1.0 else tau))
            Phit = np.array([[y1t, y2t], [y1pt, y2pt]])
            Mats.append(np.linalg.solve(Phit, np.array([[Yt[0], Yt[1]], [Yt[2], Yt[3]]])))
        return Mats
    return trAB

def cstar_and_beta():
    mono = solve_cstar()
    cs = 0.62 if PLANT else brentq(lambda c: np.trace(mono(c)[0] @ mono(c)[1]).imag, 0.55, 0.72, xtol=1e-14)
    MA, MB = mono(cs)
    kap = 1 / (2j * np.pi)
    def N(m, beta):
        K = np.array([[kap, beta], [0, 1]]); Ki = np.array([[1 / kap, -beta / kap], [0, 1]])
        return K @ np.array([[m[1, 1], m[0, 1]], [m[1, 0], m[0, 0]]]) @ Ki
    def res(x):
        beta = x[0] + 1j * x[1]
        return np.concatenate([N(MA, beta).imag.ravel(), N(MB, beta).imag.ravel()])
    best = None
    for x0 in ((0, 0), (0, 1), (1, 1), (-1, 2), (0.5, -1)):
        r = least_squares(res, x0, xtol=1e-15, ftol=1e-15, gtol=1e-15)
        if best is None or r.cost < best.cost:
            best = r
    beta = best.x[0] + 1j * best.x[1]
    return cs, MA, MB, kap, beta, np.abs(res(best.x)).max(), N(MA, beta), N(MB, beta)

def psi_vals(z, nmax=8):
    z = np.asarray(z, dtype=complex)
    n = np.arange(-nmax, nmax + 1)
    return np.array([np.sum(np.exp(3j * np.pi * tau * (n + j / 3) ** 2 + 2j * np.pi * np.multiply.outer(z, 3 * n + j)), -1) for j in range(3)])
def build(nth=40, nr=40, nx=60, S=300.0, r1=0.42, rs=0.85):
    cs, MA, MB, kap, beta, err, NA, NB = cstar_and_beta()
    a, b = frob(cs)
    yb = np.sqrt(3)
    corners = [np.arctan2(yb, 0.5), np.pi - np.arctan2(yb, 0.5), np.pi + np.arctan2(yb, 0.5), 2 * np.pi - np.arctan2(yb, 0.5)]
    sectors = [(corners[3] - 2 * np.pi, corners[0]), (corners[0], corners[1]), (corners[1], corners[2]), (corners[2], corners[3])]
    def rho(t):
        ct, st = np.cos(t), np.sin(t)
        cands = []
        if abs(ct) > 1e-15: cands.append(0.5 / abs(ct))
        if abs(st) > 1e-15: cands.append(yb / abs(st))
        return min(cands)
    gt, wt = np.polynomial.legendre.leggauss(nth)
    gr, wr = np.polynomial.legendre.leggauss(nr)
    gx, wx = np.polynomial.legendre.leggauss(nx)
    xmin = 1 / (1 + S)
    pts, wts_area_r, pts_in = [], [], []
    area, tail, Gram = 0.0, 0.0, np.zeros((3, 3), dtype=complex)
    bad_imu = [0]
    def phi_at(z, y1):
        return None
    for (t0, t1) in sectors:
        ths = (t1 - t0) / 2 * gt + (t1 + t0) / 2; wth = (t1 - t0) / 2 * wt
        for t, w_t in zip(ths, wth):
            R = rho(t)
            e = np.exp(1j * t)
            # inner: r = r1 exp(-s), s = 1/x - 1, x in [xmin, 1]
            xs = (1 - xmin) / 2 * gx + (1 + xmin) / 2; wxs = (1 - xmin) / 2 * wx
            s = 1 / xs - 1; r = r1 * np.exp(-s)
            # outer: r in [r1, R]
            ro = (R - r1) / 2 * gr + (R + r1) / 2; wro = (R - r1) / 2 * wr
            # values: series for r < rs, ODE beyond
            rin = np.concatenate([r, ro[ro < rs]])
            z = rin * e
            y1, y2, y1p, y2p = local(a, b, z)
            rbig = ro[ro >= rs]
            if len(rbig):
                z0 = rs * 0.98 * e
                Y0 = np.array(local(a, b, z0))
                tt = (rbig - rs * 0.98) / (R - rs * 0.98)
                Y = ode_path(cs, z0, R * e, Y0, nout=tt)
                y1 = np.concatenate([y1, Y[0]]); y2 = np.concatenate([y2, Y[1]])
            zall = np.concatenate([r, ro]) * e
            u = kap * y2 / y1 + beta
            ephi = abs(kap) / (np.abs(y1) ** 2 * u.imag)
            if (u.imag <= 0).any():
                bad_imu[0] += 1
            wrad = np.concatenate([wxs * r * r / xs ** 2, wro * ro])          # dr = r ds = r dx / x^2
            area += w_t * np.sum(wrad * ephi ** 2)
            Imu_S = (S - np.log(r1)) / (2 * np.pi) + beta.imag                # Im u at s = S, the cusp asymptote
            tail += w_t * (1 / (4 * np.pi ** 2)) / ((1 / (2 * np.pi)) * Imu_S) * 2 * np.pi / (2 * np.pi)
            hz = np.exp(-6 * np.pi * zall.imag ** 2 / IM)
            P = psi_vals(zall)
            Gram += w_t * np.einsum("r,ar,br->ab", wrad * ephi * hz, np.conj(P), P)
    return dict(cs=cs, beta=beta, err=err, NA=NA, NB=NB, area=area + tail, tail=tail, Gram=Gram, a=a, b=b, kap=kap, bad=bad_imu[0])
def phi_point(D, z):
    """phi at a point of the torus: reduce into the centred rectangle, then series (|z| < 0.85) or ODE along the ray"""
    yb = np.sqrt(3)
    x, y = z.real, z.imag
    y = (y + yb) % (2 * yb) - yb; x = (x + 0.5) % 1.0 - 0.5
    z = x + 1j * y
    a, b, kap, beta, cs = D["a"], D["b"], D["kap"], D["beta"], D["cs"]
    if abs(z) < 0.85:
        y1, y2, _, _ = local(a, b, z)
    else:
        e = z / abs(z); z0 = 0.83 * e
        Y = ode_path(cs, z0, z, np.array(local(a, b, z0)), nout=np.array([1.0]))
        y1, y2 = Y[0, -1], Y[1, -1]
    u = kap * y2 / y1 + beta
    return np.log(abs(kap) / (abs(y1) ** 2 * u.imag)), u


# L
zt = 0.3 + 0.2j
laurent = abs(1 / zt ** 2 + sum(ck[k] * zt ** (2 * k) for k in range(1, len(ck))) - wp(zt))
D = build(36, 36, 60)
MA, MB = D["NA"], D["NB"]
tA, tB, tAB = np.trace(MA), np.trace(MB), np.trace(MA @ MB)
mk = tA ** 2 + tB ** 2 + tAB ** 2 - tA * tB * tAB
show("L the Laurent check of wp; c*; tr T_A, tr T_B, tr(T_A T_B); the Markoff relation; the largest imaginary part left after the "
     "conjugation to SL_2(R)", ("%.1e" % laurent, "%.10f" % D["cs"], "%.8f" % tA.real, "%.8f" % tB.real, "%.8f" % tAB.real, "%.1e" % abs(mk), "%.1e" % D["err"]),
     laurent < 1e-12 and abs(D["cs"] - 0.6906751176) < 5e-11 and abs(tA - 2.13324571) < 5e-9 and abs(tB - 5.74908398) < 5e-9 and
     abs(tAB - 6.13210436) < 5e-9 and abs(mk) < 1e-10 and D["err"] < 1e-12)
D2 = build(24, 24, 40)
K = (D["Gram"] + D["Gram"].conj().T) / 2
ev = np.linalg.eigvalsh(K); ev2 = np.linalg.eigvalsh((D2["Gram"] + D2["Gram"].conj().T) / 2)
X3 = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
JH = lambda s: np.diag([1, np.exp(2j * np.pi * s / 3), np.exp(4j * np.pi * s / 3)]) @ X3
comm = np.linalg.norm(K @ JH(1) - JH(1) @ K)
show("U Im u > 0 at every quadrature point (failures); the area / 2 pi; K_L's eigenvalues and condition number; their change between two "
     "quadratures; ||[K_L, J_H(+1)]||_F", (D["bad"], "%.13f" % (D["area"] / (2 * np.pi)), ["%.6f" % x for x in ev], "%.6f" % (ev[-1] / ev[0]),
     "%.1e" % np.abs(ev - ev2).max(), "%.6f" % comm),
     D["bad"] == 0 and abs(D["area"] / (2 * np.pi) - 1) < 1e-9 and np.allclose(ev, [0.626896, 0.626910, 1.311689], atol=1e-6) and
     abs(ev[-1] / ev[0] - 2.092353) < 1e-6 and abs(comm - 0.968376) < 1e-6)

# Y
qn = mp.exp(1j * mp.pi * mp.mpc(0, 2 * mp.sqrt(3)))
th1m = lambda z: complex(mp.jtheta(1, mp.pi * z, qn)); th1p0 = complex(mp.pi * mp.jtheta(1, 0, qn, 1))
Sz = lambda z, p: th1p0 * th1m(z + p) / (2 * np.pi * th1m(z) * th1m(p))
psiv = lambda j, z: complex(sum(mp.exp(3j * mp.pi * mp.mpc(0, 2 * mp.sqrt(3)) * (n + mp.mpf(j) / 3) ** 2 + 2j * mp.pi * (3 * n + j) * z) for n in range(-8, 9)))
def msqrt_inv(M):
    w_, V_ = np.linalg.eigh(M); return V_ @ np.diag(w_ ** -0.5) @ V_.conj().T
def build_Y(s):
    p6 = s / 6 + tau / 6
    z = [(s * k + (k + 1) * tau) / 6 for k in range(3)]
    Ps = np.array([[psiv(j, z[k]) for k in range(3)] for j in range(3)])
    Du = np.diag([Sz(-z[k] - s / 12, p6) for k in range(3)]); Dd = np.diag([Sz(z[k] + 0.5, p6) for k in range(3)])
    De = np.diag([Sz(z[k] + s / 6, p6) for k in range(3)])
    KR = np.diag([np.exp(-phi_point(D, z[k])[0]) for k in range(3)])
    return Ps @ Du, JH(s) @ Ps @ Dd, JH(s) @ Ps @ De, KR
ratio = lambda Y: (lambda sv: sv.min() / sv.max())(np.linalg.svd(Y, compute_uv=False))
def Jinv(Yu, Yd):
    _, Uu = np.linalg.eigh(Yu @ Yu.conj().T); _, Ud = np.linalg.eigh(Yd @ Yd.conj().T)
    V = Uu.conj().T @ Ud
    return float(np.imag(V[0, 0] * V[1, 1] * np.conj(V[0, 1]) * np.conj(V[1, 0])))
KLm = msqrt_inv(K)
res = {}
for s in (1, -1):
    Yu, Yd, Ye, KR = build_Y(s)
    ph = [KLm @ Y @ msqrt_inv(KR) for Y in (Yu, Yd, Ye)]
    res[s] = ([ratio(Y) for Y in ph], Jinv(ph[0], ph[1]), (Yu, Yd, Ye, KR))
r = res[1][0]; split = abs(r[2] - r[1]) / r[1]
rng = np.random.default_rng(98)
Yu, Yd, Ye, KR = res[1][2]
base = r + [res[1][1]]; drift = 0.0
for _ in range(72):
    GL, GLe, Gu, Gd, Ge = (rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)) for _ in range(5))
    KL2, KLe2 = GL @ K @ GL.conj().T, GLe @ K @ GLe.conj().T
    pu = msqrt_inv(KL2) @ (GL @ Yu @ Gu.conj().T) @ msqrt_inv(Gu @ KR @ Gu.conj().T)
    pd = msqrt_inv(KL2) @ (GL @ Yd @ Gd.conj().T) @ msqrt_inv(Gd @ KR @ Gd.conj().T)
    pe = msqrt_inv(KLe2) @ (GLe @ Ye @ Ge.conj().T) @ msqrt_inv(Ge @ KR @ Ge.conj().T)
    now = [ratio(pu), ratio(pd), ratio(pe), Jinv(pu, pd)]
    drift = max(drift, max(abs(x - y) for x, y in zip(now, base)))
ys = np.sqrt(3)
mins = [phi_point(D, x + 1j * y)[1].imag for x in np.linspace(-0.5, 0.5, 21) for y in np.linspace(-ys, ys, 41) if abs(x + 1j * y) > 1e-3]
show("Y whitened s3/s1 for (u, d, e); the e-d split; |J(+1)|; |J(+1) + J(-1)|; the GL(3, C)^5 drift over 72 changes; min Im u on a grid, "
     "with the puncture's translation scaled to tr T_B",
     (["%.7f" % x for x in r], "%.6f" % split, "%.8f" % abs(res[1][1]), "%.1e" % abs(res[1][1] + res[-1][1]), "%.1e" % drift,
      "%.4f" % (min(mins) * tB.real)),
     np.allclose(r, [0.0002225, 0.0006866, 0.0007134], atol=5e-8) and abs(split - 0.039035) < 5e-6 and
     abs(abs(res[1][1]) - 0.00020384) < 5e-9 and abs(res[1][1] + res[-1][1]) < 1e-12 and drift < 1e-12 and min(mins) > 0)
sys.exit(0 if ok else 1)
