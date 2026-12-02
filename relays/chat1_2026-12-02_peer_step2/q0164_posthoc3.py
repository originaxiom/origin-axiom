#!/usr/bin/env python3
"""Post hoc 3, after the cold referee of the peer note on Q0164. Information only; it changes nothing in the check or its
verdict. The referee found that the card's own R-dependent numbers fit R as the card writes it ((-j2^2, -j4^2, i j3^2) /
eta^3, eta^3 = j2 j3 j4 / 2), not B1691's R (that over j2 j3 j4, the card's R / 2), for which the Serre chain R -> DR
holds. This script prints, at tau_0 = 23/100 + 137/100 i: (a) |det(R, DR, D^2 R)| with the card's closed forms, R as
written and R / 2, each over the card's Wronskian 0.00990727; (b) at level 5, W-, the largest output difference between
frame C with S built from DR and with S built from D^2 R and from E_4 R + 3 D^2 R (R as written, then R / 2), beside the
card's 0.096202 and 0.53784; (c) the C2 plant (the end not shifted under S) on the analytic theta branch at level 5.

    python3 relays/chat1_2026-12-02_peer_step2/q0164_posthoc3.py
"""
import inspect

import mpmath as mp

import frame_c_peer as F
import q0164_check as Q

mp.mp.dps = Q.DPS
t0 = mp.mpc(mp.mpf(23) / 100, mp.mpf(137) / 100)
R, DR, D2R = Q.chain(t0)
W = abs(mp.det(mp.matrix([R, DR, D2R])))
Wh = abs(mp.det(mp.matrix([[r / 2 for r in R], DR, D2R])))
card_W = mp.mpf("0.00990727")
print("(a) |det(R, DR, D^2 R)| over the card's 0.00990727: R as written %.6f, R / 2 %.6f"
      % (float(W / card_W), float(Wh / card_W)), flush=True)

qq = mp.exp(2j * mp.pi * t0)
E4 = 1 + 240 * mp.nsum(lambda n: n ** 3 * qq ** n / (1 - qq ** n), [1, mp.inf])
VEC = [None]
src = inspect.getsource(F.fbar_mp)
old = "DR = [(dv / den - v * dden / den ** 2) + e2 * (v / den) / 24 for v, dv in num]"
assert old in src
src = src.replace("def fbar_mp(", "def fbar_vec(").replace(old, "DR = list(VEC[0]) if VEC[0] is not None else " + old[5:])
ns = dict(vars(F))
ns["VEC"] = VEC
exec(src, ns)
fbar_vec = ns["fbar_vec"]


def wm(vec):
    VEC[0] = vec
    v = F.pick(fbar_vec(mp.re(t0), mp.im(t0), L2=Q.L0, dps=Q.DPS), "W-")
    mp.mp.dps = Q.DPS
    return v


def sep(u, v):
    return max(abs(p - q) for p, q in zip(u, v))


base = wm(None)
print("(b) check: S from DR given explicitly against frame_c_peer's own: %.1e" % float(sep(wm(DR), base)), flush=True)
print("(b) separation from DR: D^2 R %.6f (the card's 0.096202)" % float(sep(wm(D2R), base)), flush=True)
for name, k in (("R as written", 1), ("R / 2", mp.mpf(1) / 2)):
    v = [E4 * k * r + 3 * d for r, d in zip(R, D2R)]
    print("(b) separation from DR: E_4 R + 3 D^2 R, %s: %.6f (the card's 0.53784)" % (name, float(sep(wm(v), base))),
          flush=True)

import q0164_posthoc2 as P2  # noqa: E402  (installs the analytic branch; prints its own table first)
mp.mp.dps = Q.DPS
b5 = Q.wminus(mp.re(t0), mp.im(t0), Q.L0, 5)
tS = -1 / t0
pl = Q.wminus(mp.re(tS), mp.im(tS), Q.L0, 5)
print("(c) the C2 plant on the analytic branch, level 5: under S with the end not shifted, largest difference %.1e"
      % float(sep(pl, b5)), flush=True)
