#!/usr/bin/env python3
"""Q0247, post hoc (after q0247_check.py's run; committed before it runs). Two questions.
1. The card says det(i[H_1, H_2]) on the mirror-even sum vanishes to < 1e-12 in double precision and < 1e-40 at 52 digits. In
   the check its raw size at s = +1 is 2e19, so the scale matters. Here the pencils are redone with 52 digits (K_L and the
   metric values from the check's double run: the vanishing needs only K_L real and the metric values equal at mirror points).
   Printed: the raw determinant, B, and the determinant over (|H_1| |H_2|)^3.
2. The second root of Im tr(T_A T_B) on [-1, 2]: where it is, its traces, and that exp(-phi) changes sign there.
    python3 q0247_posthoc.py
"""
import sys

import mpmath as mp
import numpy as np

sys.dont_write_bytecode = True
import q0247_check as K

T = K.Torus(2j * mp.sqrt(3))
c = K.root(T, "0.5", "0.9")
ab, C, inv, F0 = K.form(T, c)
M = K.Metric(T, c, ab, C, F0)
Z, Wt, _, _ = K.polar(M, 45.0)
t = complex(T.tau)
ew = Wt / M.expm(Z) * np.exp(-6 * np.pi * Z.imag ** 2 / t.imag)
KL = sum((np.conj(p) * ew) @ p.T for p in (K.psi(z, t) for z in (Z, -Z, np.conj(Z), -np.conj(Z)))).real
KL[2, 2] = KL[1, 1]; KL[0, 2] = KL[2, 0] = KL[1, 0] = KL[0, 1]; KL[2, 1] = KL[1, 2]
mp.mp.dps = 52
tau, I, pi = 2j * mp.sqrt(3), mp.mpc(0, 1), mp.pi
th = lambda j, z: mp.fsum(mp.exp(3 * I * pi * tau * (n + mp.mpf(j) / 3) ** 2 + 2 * pi * I * (3 * n + j) * z) for n in range(-10, 11))
J = lambda u: mp.fsum(2 * (-1) ** n * mp.exp(I * pi * tau * (n + mp.mpf(1) / 2) ** 2) * mp.sin((2 * n + 1) * pi * u) for n in range(22))
J0 = mp.fsum(2 * (-1) ** n * mp.exp(I * pi * tau * (n + mp.mpf(1) / 2) ** 2) * (2 * n + 1) * pi for n in range(22))
S = lambda z, p: J0 * J(z + p) / (2 * pi * J(z) * J(p))
w, U = mp.eigsy(mp.matrix(KL.tolist()))
Ki = U * mp.diag([1 / mp.sqrt(x) for x in w]) * U.T
kr = [mp.mpf(float(v)) for v in M.expm(np.array([(k + (k + 1) * t) / 6 - (t if k == 2 else 0) for k in range(3)]))]


def H(s):
    z = [(s * k + (k + 1) * tau) / 6 for k in range(3)]
    p = (s + tau) / 6
    J3 = mp.diag([mp.expjpi(mp.mpf(2) * s * k / 3) for k in range(3)]) * mp.matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
    P = mp.matrix([[th(j, z[k]) for k in range(3)] for j in range(3)])
    R = mp.diag([1 / mp.sqrt(v) for v in kr])
    A = [P * mp.diag([S(-v - mp.mpf(s) / 12, p) for v in z]), J3 * P * mp.diag([S(v + mp.mpf(1) / 2, p) for v in z])]
    W = [Ki * a * R for a in A]
    return [x * x.H for x in W]


nrm = lambda X: mp.sqrt(sum(abs(v) ** 2 for v in X))
det = lambda h: mp.re(mp.det(I * (h[0] * h[1] - h[1] * h[0])))
Hp, Hm = H(1), H(-1)
He = [(a + b) / 2 for a, b in zip(Hp, Hm)]
sc = (nrm(He[0]) * nrm(He[1])) ** 3
print("1. at 52 digits: det(i[H_1, H_2]) at s = +1: %s; on the even sum, raw: %s; over (|H_1| |H_2|)^3: %s; |Im H_even| / |H_even|: %s" % (
    mp.nstr(det(Hp), 4), mp.nstr(det(He), 3), mp.nstr(abs(det(He)) / sc, 3), mp.nstr(max(max(abs(mp.im(v)) for v in h) / nrm(h) for h in He), 3)))
print("   the scale (|H_1| |H_2|)^3 itself: %s" % mp.nstr(sc, 3))
mp.mp.dps = 40
f = lambda c: mp.im(K.tr(K.traces(T, c)[0] * K.traces(T, c)[1]))
g = [mp.mpf(-1) + mp.mpf(k) / 20 for k in range(61)]
v = [f(x) for x in g]
for k in range(60):
    if v[k] * v[k + 1] < 0:
        r = K.root(T, g[k], g[k + 1])
        a, b = K.traces(T, r)
        ab, C, inv, F0 = K.form(T, r)
        print("2. root in [%s, %s]: traces above 2 in modulus: %s; H invariant to %s; exp(-phi) of one sign: %s" % (
            mp.nstr(g[k], 4), mp.nstr(g[k + 1], 4), min(abs(K.tr(a)), abs(K.tr(b)), abs(K.tr(a * b))) > 2, mp.nstr(inv, 2),
            K.one_sign(K.Metric(T, r, ab, C, F0))))
