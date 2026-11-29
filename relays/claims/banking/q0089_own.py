#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0089: an own recomputation from the card's definitions, sharing nothing with the
producer's code. Derivation only: no value is compared with a measured one.
  R over Z[w] exactly: Riley's relation, the longitude, [a, l], tau_c = 2 + 4w, tau_c^2.
  Y at 50 digits (mpmath), theta_1(z|tau) = jtheta(1, pi z, exp(i pi tau)) (period 1 in z): psi_j and the Szego kernel as
    written; the imaginary-axis wall; for s = +-1 the ranks, s3/s1, the e-d split, J (ascending eigenbases), J(+1) + J(-1).
  H 72 Haar scramblings Y_u -> U_Q Y_u V_u, Y_d -> U_Q Y_d V_d, Y_e -> U_L Y_e V_e: the drift of the ratios and of J.
  F the F_3-averaged H_f: sqrt(lambda_min / lambda_max) and lambda_min / lambda_max.
    python3 relays/claims/banking/q0089_own.py                  the decisive run
    python3 relays/claims/banking/q0089_own.py --plant-jh       the failing control: J_H^(-1) built with exp(-2 pi i s/3)
                                                                read as s = +1, which must break the torsor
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
if ARGS not in ([], ["--plant-jh"]):
    print("usage: no argument, or --plant-jh"); sys.exit(2)
PLANT = ARGS == ["--plant-jh"]
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False
mp.mp.dps = 50

# R: Z[w] as pairs (p, q) = p + q w, w^2 = -1 - w
def zm(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0] - x[1] * y[1])
def za(x, y):
    return (x[0] + y[0], x[1] + y[1])
def mm(A, B):
    return [[za(zm(A[i][0], B[0][j]), zm(A[i][1], B[1][j])) for j in range(2)] for i in range(2)]
def neg(x):
    return (-x[0], -x[1])
def minv(A):        # det 1
    return [[A[1][1], neg(A[0][1])], [neg(A[1][0]), A[0][0]]]
O_, I_, W_ = (0, 0), (1, 0), (0, 1)
a = [[I_, I_], [O_, I_]]; b = [[I_, O_], [neg(W_), I_]]
ai, bi = minv(a), minv(b)
def word(*ms):
    out = [[I_, O_], [O_, I_]]
    for m_ in ms:
        out = mm(out, m_)
    return out
riley = word(a, bi, ai, b, a) == word(b, a, bi, ai, b)
l = word(b, ai, bi, a, a, bi, ai, b)
l_ok = l == [[(-1, 0), (-2, -4)], [O_, (-1, 0)]]
comm = word(a, l, ai, minv(l)) == [[I_, O_], [O_, I_]]
wv = mp.exp(2j * mp.pi / 3)
tau = 2 + 4 * wv
tau_sq = tau * tau
show("R Riley's relation a b^-1 a^-1 b a = b a b^-1 a^-1 b; l = [[-1, -2 - 4w], [0, -1]]; [a, l] = I; tau_c = 2 + 4w; tau_c^2",
     (riley, l_ok, comm, mp.nstr(tau, 15), mp.nstr(tau_sq, 15)),
     riley and l_ok and comm and abs(tau - 2j * mp.sqrt(3)) < mp.mpf(10) ** -45 and abs(tau_sq + 12) < mp.mpf(10) ** -45)

# Y
tau = 2j * mp.sqrt(3)
qn = mp.exp(1j * mp.pi * tau)
th1 = lambda z: mp.jtheta(1, mp.pi * z, qn)
th1p0 = mp.pi * mp.jtheta(1, 0, qn, 1)
def S(z, p):
    return th1p0 * th1(z + p) / (2 * mp.pi * th1(z) * th1(p))
def psi(j, z):
    return sum(mp.exp(1j * mp.pi * (3 * tau) * (n + mp.mpf(j) / 3) ** 2 + 2j * mp.pi * (3 * n + j) * z) for n in range(-10, 11))
def H(Y):
    return Y * Y.H
def det_cp(Hu, Hd):
    return mp.det(-1j * (Hu * Hd - Hd * Hu))
zim = [(k + 1) * tau / 6 for k in range(3)]
Yu_w = mp.matrix(3, 3); Yd_w = mp.matrix(3, 3)
for j in range(3):
    for k in range(3):
        Yu_w[j, k] = psi(j, zim[k]) * S(-zim[k] + tau / 4, tau / 6)
        Yd_w[j, k] = psi(j, zim[k]) * S(zim[k] + tau / 4, tau / 6)
wall = abs(det_cp(H(Yu_w), H(Yd_w)))
X3 = mp.matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
def build(s, plant=False):
    p6 = mp.mpf(s) / 6 + tau / 6
    z = [mp.mpf(s * k) / 3 + (k + 1) * tau / 6 for k in range(3)]
    Ps = mp.matrix(3, 3)
    for j in range(3):
        for k in range(3):
            Ps[j, k] = psi(j, z[k])
    Du = mp.diag([S(-z[k] - mp.mpf(s) / 12, p6) for k in range(3)])
    Dd = mp.diag([S(z[k] + mp.mpf(1) / 2, p6) for k in range(3)])
    De = mp.diag([S(z[k] + mp.mpf(s) / 6, p6) for k in range(3)])
    sj = -s if plant else s
    JH = mp.diag([1, mp.exp(2j * mp.pi * sj / 3), mp.exp(4j * mp.pi * sj / 3)]) * X3
    return Ps * Du, JH * Ps * Dd, JH * Ps * De
def svals(Y):
    return sorted([abs(x) for x in mp.svd_c(Y, compute_uv=False)])
def ratio(Y):
    sv = svals(Y); return sv[0] / sv[-1]
def J_of(Hu, Hd):
    eu, Uu = mp.eighe(Hu); ed, Ud = mp.eighe(Hd)
    ou = sorted(range(3), key=lambda i: mp.re(eu[i])); od = sorted(range(3), key=lambda i: mp.re(ed[i]))
    Uu = mp.matrix([[Uu[r, c] for c in ou] for r in range(3)]); Ud = mp.matrix([[Ud[r, c] for c in od] for r in range(3)])
    V = Uu.H * Ud
    return mp.im(V[0, 0] * V[1, 1] * mp.conj(V[0, 1]) * mp.conj(V[1, 0]))
res = {}
for s in (1, -1):
    Yu, Yd, Ye = build(s, plant=(PLANT and s == -1))
    rk = [sum(1 for x in svals(Y) if x > mp.mpf(10) ** -40 * svals(Y)[-1]) for Y in (Yu, Yd, Ye)]
    rt = [ratio(Y) for Y in (Yu, Yd, Ye)]
    res[s] = (rk, rt, J_of(H(Yu), H(Yd)), (Yu, Yd, Ye))
rk, rt, J1 = res[1][0], res[1][1], res[1][2]
split = abs(rt[2] - rt[1]) / rt[1]
Jsum = abs(res[1][2] + res[-1][2])
show("Y |det(-i[H_u, H_d])| on the imaginary-axis wall; at s = +1: ranks, s3/s1 for (u, d, e), the e-d relative split, |J(+1)|; "
     "at s = -1: s3/s1; |J(+1) + J(-1)|",
     (mp.nstr(wall, 3), rk, [mp.nstr(x, 7) for x in rt], mp.nstr(split, 5), mp.nstr(abs(J1), 8),
      [mp.nstr(x, 7) for x in res[-1][1]], mp.nstr(Jsum, 3)),
     wall < mp.mpf(10) ** -40 and rk == [3, 3, 3] and
     all(abs(float(x) - y) < 5e-8 for x, y in zip(rt, [0.0002680, 0.0004929, 0.0005132])) and abs(float(split) - 0.0412) < 5e-5 and
     abs(float(abs(J1)) - 0.01145556) < 5e-9 and Jsum < mp.mpf(10) ** -40)

# H
rng = np.random.default_rng(89)
def haar(n):
    q, r = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
    return q * (np.diag(r) / np.abs(np.diag(r)))
npm = lambda M: np.array([[complex(M[i, j]) for j in range(3)] for i in range(3)])
Yu, Yd, Ye = [npm(Y) for Y in res[1][3]]
def jn(Hu, Hd):
    _, Uu = np.linalg.eigh(Hu); _, Ud = np.linalg.eigh(Hd)
    V = Uu.conj().T @ Ud
    return float(np.imag(V[0, 0] * V[1, 1] * np.conj(V[0, 1]) * np.conj(V[1, 0])))
rn = lambda Y: (lambda sv: sv[-1] / sv[0])(np.linalg.svd(Y, compute_uv=False))
base = [rn(Y) for Y in (Yu, Yd, Ye)] + [jn(Yu @ Yu.conj().T, Yd @ Yd.conj().T)]
drift = 0.0
for _ in range(72):
    UQ, UL, Vu, Vd, Ve = (haar(3) for _ in range(5))
    a_, b_, c_ = UQ @ Yu @ Vu, UQ @ Yd @ Vd, UL @ Ye @ Ve
    now = [rn(Y) for Y in (a_, b_, c_)] + [jn(a_ @ a_.conj().T, b_ @ b_.conj().T)]
    drift = max(drift, max(abs(x - y) for x, y in zip(now, base)))
show("H 72 Haar U(3)^5 scramblings: the largest change of (s3/s1 for u, d, e; J)", "%.1e" % drift, drift < 1e-12)

# F
F3 = np.array([[np.exp(2j * np.pi * i * k / 3) for k in range(3)] for i in range(3)]) / np.sqrt(3)
avg = []
for Y in (Yu, Yd, Ye):
    Hf = Y @ Y.conj().T
    Ha = sum(np.linalg.matrix_power(F3, k) @ Hf @ np.linalg.matrix_power(F3, -k) for k in range(3)) / 3
    ev = np.sort(np.linalg.eigvalsh(Ha))
    avg.append((float(np.sqrt(ev[0] / ev[-1])), float(ev[0] / ev[-1])))
show("F the F_3-averaged H_f for (u, d, e): (sqrt(lambda_min / lambda_max), lambda_min / lambda_max)",
     [("%.4f" % x, "%.4f" % y) for x, y in avg],
     all(abs(x[0] - y) < 5e-5 for x, y in zip(avg, [0.2013, 0.1102, 0.1102])) or
     all(abs(x[1] - y) < 5e-5 for x, y in zip(avg, [0.2013, 0.1102, 0.1102])))
sys.exit(0 if ok else 1)
