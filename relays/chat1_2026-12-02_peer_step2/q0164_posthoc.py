#!/usr/bin/env python3
"""Post hoc, after q0164_check.py's first run printed C2 False (largest difference 9.3e-2 under T and S across levels 2
to 7; the separations matching the card's 0.16686 and 0.05690) and C3 False (D_{-1/2} R against the card's DR off by
1.0 relative; D_{3/2} DR = D^2 R to 5e-41). Information only; it changes nothing in the check or its verdict.
  (i) For each level N = 2 to 7, the largest output difference under T alone and under S alone (the end shifted by
      ln|tau_0| under S), W- as in C2.
  (ii) The componentwise ratio D_{-1/2} R / DR, with R as the card writes it ((-j2^2, -j4^2, i j3^2)/eta^3) and with
      B1691's R ((-j2^2, -j4^2, i j3^2)/(j2 j3 j4) = the card's R / 2).

    python3 relays/chat1_2026-12-02_peer_step2/q0164_posthoc.py
"""
import mpmath as mp

import q0164_check as Q

mp.mp.dps = Q.DPS
t0 = mp.mpc(mp.mpf(23) / 100, mp.mpf(137) / 100)
tS = -1 / t0
for N in range(2, 8):
    base = Q.wminus(mp.re(t0), mp.im(t0), Q.L0, N)
    vT = Q.wminus(mp.re(t0) + 1, mp.im(t0), Q.L0, N)
    vS = Q.wminus(mp.re(tS), mp.im(tS), Q.L0 + mp.log(abs(t0)), N)
    mp.mp.dps = Q.DPS
    dT = max(abs(p - q) for p, q in zip(vT, base))
    dS = max(abs(p - q) for p, q in zip(vS, base))
    print("level %d (%d points): under T %.1e, under S %.1e" % (N, N * N - 1, float(dT), float(dS)), flush=True)
R, DR, D2R = Q.chain(t0)
e2 = Q.E2(t0)
for name, scale in (("the card's R", 1), ("B1691's R (the card's / 2)", mp.mpf(1) / 2)):
    ratios = []
    for i in range(3):
        qd = mp.diff(lambda t: Q.chain(t)[0][i] * scale, t0) / (2j * mp.pi)
        ratios.append((qd + e2 * R[i] * scale / 24) / DR[i])
    print("D_{-1/2} R / DR with %s: %s" % (name, ", ".join(mp.nstr(r, 12) for r in ratios)))
