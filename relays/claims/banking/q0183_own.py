#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0183: an own recomputation from the claim card's definitions, sharing nothing
with the producer's code. The free end equation (d_t + 2 pi g(t) a sigma_3) psi = 0 integrated (mpmath ODE) for g = 1
and g = exp t; the decaying mode's polarization; the overlap j = psi_-^* psi_+ of the two sheet modes; the meridian
phase of the sheet root; the least total absolute momentum with a nonzero overlap at p - q = +-1/2 (exact rationals).
    python3 relays/claims/banking/q0183_own.py             the decisive run
    python3 relays/claims/banking/q0183_own.py --control   the failing control: the polarization erased
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
from fractions import Fraction as Fr
import mpmath as mp

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True
mp.mp.dps = 30


def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False


def decaying(a, g, T=mp.mpf(2)):
    """integrate psi' = -2 pi g(t) a sigma_3 psi from each sigma_3 eigenvector; return the one that decays (relative
    growth below 1) as its unit polarization"""
    out = []
    for e in ((1, 0), (0, 1)):
        s = 1 if e[0] else -1
        f = lambda t, y: [-2 * mp.pi * g(t) * a * s * y[0]]
        sol = mp.odefun(f, 0, [mp.mpf(1)])
        out.append((abs(sol(T)[0]), e))
    v = min(out, key=lambda x: x[0])
    if v[0] >= 1:
        return None
    return (1, 1) if CONTROL else v[1]
gs = {"g = 1": lambda t: mp.mpf(1), "g = exp t": lambda t: mp.exp(t)}
def overlap(p, q, g):
    vp, vq = decaying(mp.mpf(p.numerator) / p.denominator, g), decaying(mp.mpf(q.numerator) / q.denominator, g)
    if vp is None or vq is None:
        return None
    return vp[0] * vq[0] + vp[1] * vq[1]
zero = {name: overlap(Fr(1, 4), Fr(-1, 4), g) for name, g in gs.items()}
# the sheet root's phase: conjugation by diag(i, -i) on the off-diagonal entry
D = mp.matrix([[1j, 0], [0, -1j]]); E = mp.matrix([[0, 1], [0, 0]])
ph = (D * E * D ** -1)[0, 1] / E[0, 1]
chars = [mp.exp(2j * mp.pi * mp.mpf(d)) for d in (0.5, -0.5)]
show("the (1/4, -1/4) overlap for g = 1 and g = exp t (decaying modes by integration); the root's meridian phase; "
     "e^(2 pi i (p - q)) at p - q = 1/2, -1/2",
     (zero, mp.nstr(mp.re(ph), 5), [mp.nstr(mp.re(c), 5) for c in chars], all(abs(mp.im(c)) < 1e-25 for c in chars)),
     all(v == 0 for v in zero.values()) and abs(ph + 1) < 1e-25 and all(abs(c + 1) < 1e-25 for c in chars))
# least |p| + |q| with a nonzero overlap at fixed half-frequency (the overlap depends on the signs of p and q alone; the
# integrated modes above fix which eigenspace each sign takes)
sgn_mode = {+1: decaying(mp.mpf(1), gs["g = 1"]), -1: decaying(mp.mpf(-1), gs["g = 1"])}
def ov(p, q):
    a, b = sgn_mode[1 if p > 0 else -1], sgn_mode[1 if q > 0 else -1]
    return a[0] * b[0] + a[1] * b[1]
res = {}
for d in (Fr(1, 2), Fr(-1, 2)):
    best, m0, allsame = None, None, True
    for m in range(-60, 61):
        for n in range(-60, 61):
            p, q = m + Fr(1, 4), n - Fr(1, 4)
            if p - q != d:
                continue
            o = ov(p, q)
            if m == 0 and d == Fr(1, 2):
                m0 = o
            if d == Fr(-1, 2) and o == 0:
                allsame = False
            if o != 0 and (best is None or abs(p) + abs(q) < best):
                best = abs(p) + abs(q)
    res[str(d)] = (str(best), m0 if d == Fr(1, 2) else allsame)
show("least |p| + |q| with a nonzero overlap at p - q = 1/2 (and the overlap at m = 0), and at p - q = -1/2 (and whether "
     "every pair there has equal polarizations)", res,
     res["1/2"] == ("2", 0) and res["-1/2"] == ("1", True))
sys.exit((1 if not ok else 0) if CONTROL else 0)
