#!/usr/bin/env python3
"""Post hoc, after run 3 of q0179_check.py printed J3 False: on x = 1/2 the gaps to pi - ln(8/pi) at y = 8, 16, 32 were
0.52, 0.48, 0.45, against 0.026 at y = 8 in this seat's q0181_posthoc_h4.py, which reached y = 8 by continuation from
y = 1.25. Information only; it changes nothing in the check or its verdict. The suspicion: J3 started its solver at
c = 0 at y = 8, far from the uniformising accessory parameter, and Newton found another real-monodromy root (a
non-uniformising projective structure has real traces and its fixed points on one line too, so J3's spread test does
not tell them apart). This script continues the root along x = 1/2 from y = 1.25 (started at c = 0) through 1.5, 2, 3,
4, 6, 8, 12, 16, 24, 32 (44 digits, tolerance 1e-25, as J3), prints the gaps at 8, 16 and 32 and whether J3's clause
holds on the continued root, and the distance between the two roots at y = 8; and it repeats J1's point (1 + i sqrt 5)/2
by continuation from e^(i pi/3) (c = 0) along x = 1/2, against J1's root.

    python3 relays/chat1_2026-12-02_peer_q0179/q0179_posthoc_j3.py
"""
import mpmath as mpm

import q0179_check as C

mpm.mp.dps = 44
tol = mpm.mpf("1e-25")
lim = mpm.pi - mpm.log(8 / mpm.pi)
c = mpm.mpc(0)
gaps, roots = {}, {}
for y in ("1.25", "1.5", "2", "3", "4", "6", "8", "12", "16", "24", "32"):
    L, sp_, c = C.end_L2(mpm.mpc(mpm.mpf(1) / 2, mpm.mpf(y)), c, dps=44, tol=tol)
    gaps[y], roots[y] = L - lim, c
    print("y = %s: spread %.1e, gap %.4e" % (y, float(sp_), float(L - lim)), flush=True)
g = [gaps["8"], gaps["16"], gaps["32"]]
print("J3's clause on the continued root: %s" % bool(all(v > 0 for v in g) and g[0] > g[1] > g[2] and g[2] < g[0] / 10),
      flush=True)
_, _, c8 = C.end_L2(mpm.mpc(mpm.mpf(1) / 2, 8), 0, dps=44, tol=tol)
print("at y = 8, |c(from 0) - c(continued)| = %.3e" % float(abs(c8 - roots["8"])), flush=True)
c = mpm.mpc(0)
for y in (mpm.sqrt(3) / 2, mpm.mpf("0.95"), mpm.mpf("1.05"), mpm.sqrt(5) / 2):
    _, _, c = C.end_L2(mpm.mpc(mpm.mpf(1) / 2, y), c)
_, _, cj1 = C.end_L2((1 + 1j * mpm.sqrt(5)) / 2)
print("at (1 + i sqrt 5)/2, |c(J1) - c(continued from e^(i pi/3))| = %.3e" % float(abs(cj1 - c)), flush=True)
