#!/usr/bin/env python3
"""Post hoc 3, after the cold referee of the peer note found that q0147_posthoc_cstar2.py (and q0147_posthoc_p3.py's
45- and 60-digit chains) did not reach their stated precision: q0147_check.py's transport(c, z1, z0=Z0) binds its
default base point when the module is imported, at 30 digits, so every later path started at a 30-digit Z0 (Im off by
3.6e-32) while ending at the re-set Z0 + 1. Information only; it changes nothing in the check or its verdict. This
script re-sets TAU, q, E_2, Z0, g_2 and transport's default together at the working precision, and parses the card's
c_star (all 34 printed decimals) and traces at that precision. It finds the root of Im tr(M_A M_B) near the card's
c_star by the secant method at 50 digits, and prints: its difference from the card's c_star; the three traces' |Im|
there; |Im tr(M_A M_B)| at the card's c_star (the card's fail clause is 1e-16); the absolute differences of the
traces at the root and at the card's c_star from the card's printed traces; and, at 45 digits, P3's mirror sums
|B(+1) + B(-1)| and |B_even| at the root and at the card's c_star.

    python3 relays/chat1_2026-12-02_peer_q0147/q0147_posthoc_cstar3.py
"""
import mpmath as mp

import q0147_check as Q

CARD_CSTAR = "0.6906751175680207382202541909713659"
CARD_TRACES = ("2.13324570636365858", "5.74908397764583818", "6.13210435541854401")


def setup(dps):
    mp.mp.dps = dps
    Q.TAU = 2j * mp.sqrt(3)
    Q.Q0 = mp.exp(1j * mp.pi * Q.TAU)
    qq = Q.Q0 ** 2
    Q.E2 = 1 - 24 * mp.nsum(lambda n: n * qq ** n / (1 - qq ** n), [1, mp.inf])
    Q.Z0 = (1 + Q.TAU) / 2
    Q.transport.__defaults__ = (Q.Z0,)
    Q._E[0] = None
    return mp.mpf(CARD_CSTAR)


def traces(c):
    MA, MB = Q.monodromy(c)
    P = MA * MB
    return [MA[0, 0] + MA[1, 1], MB[0, 0] + MB[1, 1], P[0, 0] + P[1, 1]]


def mirror_sums(c):
    MA, MB = Q.monodromy(c)
    H, _ = Q.invariant_form(MA, MB)
    phis = {s: [Q.phi_factor(Q.zk(s, k), c, H)[0] for k in range(3)] for s in (1, -1)}
    Km = Q.KL()
    Hs = {s: Q.pencils(s, phis[s], Km) for s in (1, -1)}
    Bp = Q.bargmann(Hs[1][0], Hs[1][1])[0]
    Bm = Q.bargmann(Hs[-1][0], Hs[-1][1])[0]
    Be = Q.bargmann(Hs[1][0] + Hs[-1][0], Hs[1][1] + Hs[-1][1])[0]
    return Bp, abs(Bp + Bm), abs(Be)


cs = setup(50)
c0, c1 = cs, cs + mp.mpf("1e-12")
f0, f1 = mp.im(traces(c0)[2]), mp.im(traces(c1)[2])
print("at the card's c_star (50 digits): |Im tr(M_A M_B)| %.2e" % float(abs(f0)), flush=True)
for _ in range(10):
    c2 = c1 - f1 * (c1 - c0) / (f1 - f0)
    c0, f0 = c1, f1
    c1, f1 = c2, mp.im(traces(c2)[2])
    if abs(f1) < mp.mpf(10) ** -46:
        break
root = c1
print("the root of Im tr(M_A M_B) near the card's c_star: %s" % mp.nstr(root, 40), flush=True)
print("its difference from the card's c_star: %.4e" % float(root - cs), flush=True)
tr_root, tr_card = traces(root), traces(cs)
print("the three traces' |Im| at the root: %s" % ", ".join("%.1e" % float(abs(mp.im(v))) for v in tr_root), flush=True)
for name, tr in (("root", tr_root), ("card's c_star", tr_card)):
    print("traces at the %s minus the card's printed traces (absolute, real parts): %s"
          % (name, ", ".join("%.2e" % float(mp.re(v) - mp.mpf(T)) for v, T in zip(tr, CARD_TRACES))), flush=True)
cs = setup(45)
root45 = mp.mpf(mp.nstr(root, 46))
for name, c in (("root", root45), ("card's c_star", cs)):
    Bp, s1, s2 = mirror_sums(c)
    print("at the %s, 45 digits: B(+1) %s; |B(+1) + B(-1)| %.1e; |B_even| %.1e" % (name, mp.nstr(Bp, 15),
                                                                                 float(s1), float(s2)), flush=True)
