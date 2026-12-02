#!/usr/bin/env python3
"""Post hoc 2 (q0147_posthoc_cstar.py took Im tr M_A, which is real for every real c by the mirror, and its secant left
for another root at 0.822; this one takes Im tr(M_A M_B)). Post hoc, after q0147_posthoc_p3.py showed that P3's
mirror floor (|B(+1) + B(-1)| = 4.6e-22, |B_even| = 5.1e-23) does not move between 30 and 60 digits, and that the
conformal factors at mirror points differ by 1.9e-18 at every precision. Information only. The mirror symmetry is
exact for a real accessory parameter at which the monodromy is real; run 3's P1 found |Im tr| = 1.5e-17 at the card's
c_star (34 digits printed). This script finds the c at which Im tr(M_A M_B) = 0 near the card's c_star by the secant
method at 50 digits, prints its difference from the card's c_star and the traces' imaginary parts there, and repeats
P3's mirror sums at that c (45 digits).

    python3 relays/chat1_2026-12-02_peer_q0147/q0147_posthoc_cstar2.py
"""
import mpmath as mp

import q0147_check as Q


def setup(dps):
    mp.mp.dps = dps
    Q.TAU = 2j * mp.sqrt(3)
    Q.Q0 = mp.exp(1j * mp.pi * Q.TAU)
    qq = Q.Q0 ** 2
    Q.E2 = 1 - 24 * mp.nsum(lambda n: n * qq ** n / (1 - qq ** n), [1, mp.inf])
    Q.Z0 = (1 + Q.TAU) / 2
    Q._E[0] = None


def imtr(c):
    MA, MB = Q.monodromy(c)
    P = MA * MB
    return [mp.im(MA[0, 0] + MA[1, 1]), mp.im(MB[0, 0] + MB[1, 1]), mp.im(P[0, 0] + P[1, 1])]


setup(50)
c0, c1 = Q.CSTAR, Q.CSTAR + mp.mpf("1e-12")
f0, f1 = imtr(c0)[2], imtr(c1)[2]
for _ in range(8):
    c2 = c1 - f1 * (c1 - c0) / (f1 - f0)
    c0, f0 = c1, f1
    c1, f1 = c2, imtr(c2)[2]
    if abs(f1) < mp.mpf(10) ** -45:
        break
print("the root of Im tr(M_A M_B) near the card's c_star: %s" % mp.nstr(c1, 40))
print("its difference from the card's c_star: %.2e" % float(c1 - Q.CSTAR))
print("the three traces' |Im| there: %s" % ", ".join("%.1e" % float(abs(v)) for v in imtr(c1)))
setup(45)
MA, MB = Q.monodromy(c1)
H, _ = Q.invariant_form(MA, MB)
phis = {s: [Q.phi_factor(Q.zk(s, k), c1, H)[0] for k in range(3)] for s in (1, -1, 0)}
Km = Q.KL()
Hs = {s: Q.pencils(s, phis[s], Km) for s in (1, -1, 0)}
Bp = Q.bargmann(Hs[1][0], Hs[1][1])[0]
Bm = Q.bargmann(Hs[-1][0], Hs[-1][1])[0]
Be = Q.bargmann(Hs[1][0] + Hs[-1][0], Hs[1][1] + Hs[-1][1])[0]
print("at that c, 45 digits: B(+1) %s; |B(+1) + B(-1)| %.1e; |B_even| %.1e; max |phi(+1) - phi(-1)| %.1e"
      % (mp.nstr(Bp, 15), float(abs(Bp + Bm)), float(abs(Be)),
         float(max(abs(a - b) for a, b in zip(phis[1], phis[-1])))))
