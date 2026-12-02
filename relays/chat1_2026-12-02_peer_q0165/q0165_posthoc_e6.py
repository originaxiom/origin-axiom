#!/usr/bin/env python3
"""Post hoc, after run 1 of q0165_check.py found no unit-i channel at (1/5, 2/5) or (1/5, 3/5) with the card's horoball
numbers (all four such channels give the ell = 2 gap 8.11231e-3, against the card's 5.6965e-4). Information only; it
changes nothing in the check or its verdict. Two other readings of the card's "(1/5, 2/5)": (A) the kernel's twist
itself, (alpha, beta) = (1/5, 2/5); (B) any non-zero channel of any of the 24 points, either sector, screened by its
Theorem 90 term pi |a0|^2 e^(-2 L_2(i)) within 1 % of the card's gap 5.6965e-4. For (A) and for each distinct
characteristic that (B) finds, it prints the ell = 2 gap and residual and the ell = 1 residual and gap, as the check's
E6 computes them (same kernel, horoball, quadrature and L_2(i)), and e^(2 pi) gap1 / gap2.

    python3 relays/chat1_2026-12-02_peer_q0165/q0165_posthoc_e6.py
"""
from fractions import Fraction as Fr

import mpmath as mpm

import q0165_check as C

F = C.F
mpm.mp.dps = C.DPS_U
Ui = C.uniformise(C.Torus(mpm.mpc(0, 1)), 0)
L2i = Ui["L2"]
gco = ([mpm.mpf(0) + v for v in Ui["frob"][0][:60]], [mpm.mpf(0) + v for v in Ui["frob"][1][:60]])
mpm.mp.dps = C.DPS_I
tau = mpm.mpc(0, 1)
target = mpm.mpf("5.6965e-4")


def numbers(al, be):
    K, a0 = C.kernel(tau, al, be)
    cs = F._F_u_mp(al, be, 0, 1) - 2 * mpm.pi * (mpm.euler + mpm.log(mpm.pi))
    out = {}
    for tag, L in (("2", L2i), ("1", L2i + mpm.pi)):
        Ne = C.horoball_N(K, gco, L, 64)
        Nt = 2 * mpm.pi * L + cs
        out["gap" + tag] = abs(Nt - Ne)
        out["res" + tag] = abs(Nt - mpm.pi * abs(a0) ** 2 * mpm.exp(-2 * L) - Ne)
    return out


def show(label, r):
    print("%s: ell = 2 gap %.5e, residual %.5e; ell = 1 residual %.4e, gap %.5e; e^(2 pi) gap1 / gap2 %.6f"
          % (label, float(r["gap2"]), float(r["res2"]), float(r["res1"]), float(r["gap1"]),
             float(mpm.exp(2 * mpm.pi) * r["gap1"] / r["gap2"])), flush=True)


show("(A) (alpha, beta) = (1/5, 2/5)", numbers(Fr(1, 5), Fr(2, 5)))
seen = {}
for ch in F.CH:
    if ch["zero"]:
        continue
    al, be = ch["c"][0] - F.H, ch["c"][1] - F.H
    _, a0 = C.kernel(tau, al, be)
    t90 = mpm.pi * abs(a0) ** 2 * mpm.exp(-2 * L2i)
    if abs(t90 / target - 1) < mpm.mpf("0.01"):
        key = (al % 1, be % 1)
        seen.setdefault(key, []).append("%s %s %s" % (ch["pt"], ch["sec"], ch["s"]))
print("(B) characteristics (alpha, beta) mod 1 with the Theorem 90 term within 1 %% of 5.6965e-4: %d" % len(seen),
      flush=True)
for key, chans in sorted(seen.items()):
    show("(B) (alpha, beta) = (%s, %s), %d channels, e.g. %s" % (key[0], key[1], len(chans), chans[0]),
         numbers(*key))
