#!/usr/bin/env python3
"""Q0248, post hoc (after the referee of this seat's note; committed before it runs). The referee's claims, in this seat's code.
1. y_1 = z^(1/2) (1 + a z^2 + ...) for y'' + (1/4)(wp + c_acc) y = 0: by hand 4 a + c_acc/4 = 0, so a = -c_acc/16. The card prints
   +c_acc/32. Tested on the series that q0248_check.py integrates (its c is c_acc/4).
2. At tau = i, Im tr M_1 and Im tr M_2 are 0 for every real c_acc tried, so those two equations do not fix it; Im tr M_1 M_2 does.
3. At Im tau = 100 the norms agree in pairs: N_j = N_k on every ray; N_1 = N_i on the rays with a nonzero, not on those with a = 0.
4. Which of the four least exponents move when one pair of the constants is split.
   (First run, kept as q0248_posthoc_out_first_run.txt: the bound was 1e-40, too strict where the twist is 1/10 from an integer: there the
   difference is |q|^(1/10), 5e-28. Now 1e-20.)
5. K6 on both branches and K4 at Re tau = 2/11 with L_2 moved by +-0.1.
    python3 relays/chat1_2026-12-23_peer_q0248/q0248_posthoc.py
"""
import sys

import mpmath as mp

sys.dont_write_bytecode = True
import q0248_check as Q

R = mp.mpf
c = R("0.3")
T = Q.Torus(mp.mpc("0.2", "1.4"))
z = R("1e-6")
a = (T.frob(c, z)[0, 0] / mp.sqrt(z) - 1) / z ** 2
print("1. z^2 coefficient over c_acc: %s ; -1/16 = %s, 1/32 = %s" % (mp.nstr(mp.re(a) / (4 * c), 8), -1 / 16, 1 / 32))
T = Q.Torus(mp.mpc(0, 1))
for x in (0, 1, 2, -3):
    A, B = T.periods(R(x) / 4)
    print("2. tau = i, c_acc = %2d: |Im tr M_1|, |Im tr M_2| below 1e-25: %s ; |Im tr M_1 M_2| below 1e-25: %s" % (
        x, bool(max(abs(mp.im(Q.tr(M))) for M in (A, B)) < R(10) ** -25), bool(abs(mp.im(Q.tr(A * B))) < R(10) ** -25)))
mp.mp.dps = 620
t = mp.mpc(R(13) / 100, 100)
out = {"1i": [[], []], "jk": [[], []]}
for q in (Q.C1, Q.C2):
    for a_, b_ in Q.rays(5):
        p = ((q[0] + q[1]) * a_, (q[0] + q[1]) * b_)
        N = {}
        for k, h in Q.CH.items():
            u = (p[0] + h[0], p[1] + h[1])
            a0 = Q.J(*u, t, 1) / Q.J(*u, t)
            N[k] = 2 * mp.pi * Q.CUSP() + Q.cyl(u[0] - Q.HALF, u[1] - Q.HALF, t) - mp.pi * abs(a0) ** 2 * mp.exp(-2 * Q.CUSP())
        for n, (x, y) in (("1i", ("1", "i")), ("jk", ("j", "k"))):
            out[n][0 if a_ == 0 else 1].append(abs(N[x] - N[y]) / abs(N[x]) < R(10) ** -20)
mp.mp.dps = 40
print("3. N_1 = N_i to 1e-20: rays with a = 0 %s, the others %s ; N_j = N_k: %s, %s" % tuple(
    (all(out[n][i]) if all(out[n][i]) or i else (False if not any(out[n][i]) else "some")) for n in ("1i", "jk") for i in (0, 1)))
for cs, name in (((2, 2, 5, 5), "paired"), ((1, 2, 5, 5), "1 and i split"), ((2, 2, 3, 5), "j and k split"), ((7, 7, 3, 4), "j and k split")):
    sl = Q.deep((13, 100), "base", const=cs)[0]
    print("4. %-14s %s: the least exponents are the card's: %s" % (name, cs, [bool(abs(min(s[k] for s in sl) - Q.WANT[k]) < R(10) ** -8) for k in range(4)]))
print("5. K4 at 2/11 with L_2 moved by +-0.1:", [Q.k4((2, 11), L=R(x))[0] for x in ("0.1", "-0.1")])
print("   K6 with L_2 moved by +-0.1, W_- and W_+:", [
    Q.k6(Q.deep((13, 100), m, L=R(x), ys=(80, 100))[2], w) for x in ("0.1", "-0.1") for m, w in (("base", (5, 5, 7)), ("W+", (7, 7, 5)))])
