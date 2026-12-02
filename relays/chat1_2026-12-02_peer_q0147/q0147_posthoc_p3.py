#!/usr/bin/env python3
"""Post hoc, after q0147_check.py's run 3 printed P3 False: B(+1) = 0.000203839384217 agrees with the card, cond(K_L)
and the commutator norm agree, B(0) = 1.8e-65, but |B(+1) + B(-1)| = 4.6e-22 and |B_even| = 5.1e-23, above the
condition's 1e-25. Information only; it changes nothing in the check or its verdict. Is that floor this seat's working
precision (30 digits) or the card's? This script repeats P3's mirror sums at 30, 45 and 60 digits (the whole chain: wp,
the transports, the invariant form, the conformal factors, the pencils and the eigenvectors), with the card's c_star and
K_L as before.

    python3 relays/chat1_2026-12-02_peer_q0147/q0147_posthoc_p3.py
"""
import mpmath as mp

import q0147_check as Q


def at(dps):
    mp.mp.dps = dps
    Q.TAU = 2j * mp.sqrt(3)
    Q.Q0 = mp.exp(1j * mp.pi * Q.TAU)
    qq = Q.Q0 ** 2
    Q.E2 = 1 - 24 * mp.nsum(lambda n: n * qq ** n / (1 - qq ** n), [1, mp.inf])
    Q.Z0 = (1 + Q.TAU) / 2
    Q._E[0] = None
    MA, MB = Q.monodromy(Q.CSTAR)
    H, _ = Q.invariant_form(MA, MB)
    phis = {s: [Q.phi_factor(Q.zk(s, k), Q.CSTAR, H)[0] for k in range(3)] for s in (1, -1, 0)}
    Km = Q.KL()
    Hs = {s: Q.pencils(s, phis[s], Km) for s in (1, -1, 0)}
    Bp = Q.bargmann(Hs[1][0], Hs[1][1])[0]
    Bm = Q.bargmann(Hs[-1][0], Hs[-1][1])[0]
    B0 = Q.bargmann(Hs[0][0], Hs[0][1])[0]
    Be = Q.bargmann(Hs[1][0] + Hs[-1][0], Hs[1][1] + Hs[-1][1])[0]
    phd = max(abs(a - b) for a, b in zip(phis[1], phis[-1]))
    print("%d digits: B(+1) %s; |B(+1) + B(-1)| %.1e; |B(0)| %.1e; |B_even| %.1e; max |phi(+1) - phi(-1)| %.1e"
          % (dps, mp.nstr(Bp, 15), float(abs(Bp + Bm)), float(abs(B0)), float(abs(Be)), float(phd)), flush=True)


for dps in (30, 45, 60):
    at(dps)
