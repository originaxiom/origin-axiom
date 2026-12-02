#!/usr/bin/env python3
"""Post hoc 2, after q0164_posthoc.py showed C2's failure is under T alone (S holds at every level to 1e-40). Information
only; it changes nothing in the check or its verdict. Exploration after that post hoc found: main's own frame code (B1940's
frame_mp.py, run on a checkout of main) is T-invariant at tau_0 to 1.2e-17, while this seat's frame_c_peer.py is not; the
difference is mpmath's jtheta(n, z, q) for n = 1, 2, which takes the principal q^(1/4): for Re tau outside (-1, 1] it is
not e^(i pi tau / 4), so theta_2, and with it the Higgs direction's first component, takes a wrong phase at tau_0 + 1.
(theta_1's phase is common to every channel and cancels.) Every evaluation in this seat's step 2 notes, and in
q0158_check.py, has |Re tau| <= 1/2, where the principal value is right. This script repeats C2's T and S tests with
jtheta corrected to the analytic branch (the principal q^(1/4) replaced by e^(i pi tau / 4)), at each level 2 to 7.

    python3 relays/chat1_2026-12-02_peer_step2/q0164_posthoc2.py
"""
import mpmath as mpm

import frame_c_peer as F
import q0164_check as Q

TAU = [None]


class Branch:
    """mpmath, with jtheta(1 or 2, z, q) on the analytic branch e^(i pi tau / 4) of q^(1/4), tau set in TAU[0]"""

    def __getattr__(self, name):
        return getattr(mpm, name)

    @staticmethod
    def jtheta(n, z, q, derivative=0):
        v = mpm.jtheta(n, z, q, derivative)
        if n in (1, 2) and TAU[0] is not None:
            v = v * mpm.exp(1j * mpm.pi * TAU[0] / 4) / mpm.exp(mpm.log(q) / 4)
        return v


F.mp = Branch()
_fbar = F.fbar_mp


def fbar_branch(x, y, L2=None, dps=None, plant=None):
    mpm.mp.dps = dps or int(30 + 2 * float(y))
    TAU[0] = mpm.mpc(mpm.mpf(x), mpm.mpf(y))
    try:
        return _fbar(x, y, L2=L2, dps=dps, plant=plant)
    finally:
        TAU[0] = None


F.fbar_mp = fbar_branch
mpm.mp.dps = Q.DPS
t0 = mpm.mpc(mpm.mpf(23) / 100, mpm.mpf(137) / 100)
tS = -1 / t0
for N in range(2, 8):
    base = Q.wminus(mpm.re(t0), mpm.im(t0), Q.L0, N)
    vT = Q.wminus(mpm.re(t0) + 1, mpm.im(t0), Q.L0, N)
    vS = Q.wminus(mpm.re(tS), mpm.im(tS), Q.L0 + mpm.log(abs(t0)), N)
    mpm.mp.dps = Q.DPS
    print("level %d: under T %.1e, under S %.1e" % (N, float(max(abs(p - q) for p, q in zip(vT, base))),
                                                    float(max(abs(p - q) for p, q in zip(vS, base)))), flush=True)
