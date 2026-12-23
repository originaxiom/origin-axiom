#!/usr/bin/env python3
"""Q0247, post hoc 2 (after the referee of this note; committed before it runs). Three printed numbers of the card, in digits.
1. The flat ratios r(K_0, I_3) at 50 digits, from the card's definitions alone (sections and Szego kernel; no metric), and the
   largest componentwise shift that the card's own rounding of s_3/s_1(W_2) then allows.
2. c_star, the root of Im tr(T_A T_B), at 40 working digits.
3. B(+1), with two quadratures.
    python3 q0247_digits.py
"""
import sys

import mpmath as mp
import numpy as np

sys.dont_write_bytecode = True
import q0247_check as K

T = K.Torus(2j * mp.sqrt(3))
c = K.root(T, "0.5", "0.9")
print("2. c_star = %s ; the card prints 0.690675117568020738..." % mp.nstr(c, 27))
ab, C, inv, F0 = K.form(T, c)
M = K.Metric(T, c, ab, C, F0)
t = complex(T.tau)
for nth, ns in ((48, 28), (64, 36)):
    Z, Wt, _, _ = K.polar(M, 45.0, nth, ns)
    ew = Wt / M.expm(Z) * np.exp(-6 * np.pi * Z.imag ** 2 / t.imag)
    KL = sum((np.conj(p) * ew) @ p.T for p in (K.psi(z, t) for z in (Z, -Z, np.conj(Z), -np.conj(Z)))).real
    A, KR, _ = K.pencils(M, 1, t)
    print("3. B(+1) = %.17f with %d x %d nodes a panel; the card prints 0.000203839384..." % (K.reading(A, (KL, KL), (KR, KR, KR))[1], nth, ns))
mp.mp.dps = 50
tau, I, pi = 2j * mp.sqrt(3), mp.mpc(0, 1), mp.pi
th = lambda j, z: mp.fsum(mp.exp(3 * I * pi * tau * (n + mp.mpf(j) / 3) ** 2 + 2 * pi * I * (3 * n + j) * z) for n in range(-10, 11))
J = lambda u: mp.fsum(2 * (-1) ** n * mp.exp(I * pi * tau * (n + mp.mpf(1) / 2) ** 2) * mp.sin((2 * n + 1) * pi * u) for n in range(22))
J0 = mp.fsum(2 * (-1) ** n * mp.exp(I * pi * tau * (n + mp.mpf(1) / 2) ** 2) * (2 * n + 1) * pi for n in range(22))
p = (1 + tau) / 6
S = lambda z: J0 * J(z + p) / (2 * pi * J(z) * J(p))
z = [(k + (k + 1) * tau) / 6 for k in range(3)]
J3 = mp.diag([mp.expjpi(mp.mpf(2) * k / 3) for k in range(3)]) * mp.matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
P = mp.matrix([[th(j, v) for v in z] for j in range(3)])
arg = (lambda v: -v - mp.mpf(1) / 12, lambda v: v + mp.mpf(1) / 2, lambda v: v + mp.mpf(1) / 6)
flat = []
for i, f in enumerate(arg):
    A = (P if i == 0 else J3 * P) * mp.diag([S(f(v)) for v in z])
    e = sorted((mp.re(x) for x in mp.eighe(A.H * A, eigvals_only=True)), reverse=True)
    flat += [mp.sqrt(e[1] / e[0]), mp.sqrt(e[2] / e[0])]
print("1. the flat ratios (s_2/s_1, s_3/s_1) of W_1, W_2, W_3:", [mp.nstr(x, 10) for x in flat])
lo, hi = ((mp.mpf(x) / 10 ** 9) / flat[3] - 1 for x in ("686592.5", "686593.5"))
print("   the shift of s_3/s_1(W_2) that the card's own 686593e-9 allows: from %s to %s; over the curved value: from %s to %s" % (
    mp.nstr(lo, 7), mp.nstr(hi, 7), mp.nstr(lo / (1 + lo), 7), mp.nstr(hi / (1 + hi), 7)))
