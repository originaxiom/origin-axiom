#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0015: an own recomputation in double precision, sharing nothing with the
producer's code. Mayer's operator (L_s f)(x) = sum_{n >= 1} (x + n)^(-2s) f(1/(x + n)) on [0, 1], as a Nystrom matrix on
Gauss-Legendre nodes: the terms n <= NT summed directly through barycentric interpolation; the tail n > NT from the
interpolant's Taylor coefficients at 0, sum_j c_j zeta(2s + j, x + NT + 1) (Hurwitz zeta). lambda_1, lambda_2 its
eigenvalues; d log lambda_1 / ds by a central difference; s* by bisection on lambda_1(s) - 1.
    python3 relays/claims/banking/q0015_own.py                 the decisive run
    python3 relays/claims/banking/q0015_own.py --plant-three   the failing control: the weight (x + n)^(-3s), which must
                                                               leave lambda_1 - 1 without a sign change on the grid
Exit 0 when every value comes out as the card states; 1 otherwise."""
import sys
import re as _re
_print = print
def _stable(s):
    """decisive lines free of machine noise: a number at or below 1e-9 in scientific notation prints as ~0, and a decimal
    with nine or more places as nine significant digits (M71 point 4)"""
    s = _re.sub(r"(?<![<>=] )-?\d+(?:\.\d+)?e([-+])(\d+)",
                lambda m: "~0" if float(m.group(0)) == 0 or (m.group(1) == "-" and int(m.group(2)) >= 9) else m.group(0), s)
    return _re.sub(r"-?\d+\.\d{9,}", lambda m: "%.9g" % float(m.group(0)), s)
def print(*a, **k):
    if a and isinstance(a[0], str) and a[0].startswith("DECISIVE:"):
        a = (_stable(a[0]),) + a[1:]
    _print(*a, **k)
import numpy as np
from numpy.polynomial import legendre as Lg
from scipy.special import zeta

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-three"]):
    print("usage: no argument, or --plant-three"); sys.exit(2)
POW = 3.0 if ARGS == ["--plant-three"] else 2.0
NT, JT = 400, 8
GKW = -0.3036630028987326586
LYA = np.pi ** 2 / (6 * np.log(2))
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got))
    if not good:
        ok = False


def setup(M):
    t, _ = Lg.leggauss(M)
    x = (t + 1) / 2
    bw = (-1.0) ** np.arange(M) * np.sqrt((1 - t * t) * Lg.leggauss(M)[1])
    V = Lg.legvander(t, M - 1)                         # values = V @ legendre coefficients
    Vi = np.linalg.inv(V)
    taylor = []                                        # c_j = f^(j)(0)/j! as rows acting on legendre coefficients
    for j in range(JT):
        row = []
        for k in range(M):
            e = np.zeros(M); e[k] = 1.0
            row.append(Lg.legval(-1.0, Lg.legder(e, j) if j else e))
        taylor.append(np.array(row) * 2.0 ** j / float(np.prod(np.arange(1, j + 1))))
    T = np.array([row @ Vi for row in taylor])
    return x, bw, T


def interp(x, bw, y):
    d = y[:, None] - x[None, :]
    hit = np.abs(d) < 1e-15
    d = np.where(hit, 1.0, d)
    W = bw[None, :] / d
    W /= W.sum(axis=1, keepdims=True)
    for r in np.where(hit.any(axis=1))[0]:
        W[r] = hit[r].astype(float)
    return W


CACHE = {}
def operator(s, M):
    if M not in CACHE:
        x, bw, T = setup(M)
        P = [interp(x, bw, 1 / (x + n)) for n in range(1, NT + 1)]
        CACHE[M] = (x, bw, T, P)
    x, bw, T, P = CACHE[M]
    A = np.zeros((M, M))
    for n in range(1, NT + 1):
        A += ((x + n) ** (-POW * s))[:, None] * P[n - 1]
    for j in range(JT):
        A += zeta(POW * s + j, x + NT + 1)[:, None] * T[j][None, :]
    return A


def eigs(s, M=48):
    ev = np.linalg.eigvals(operator(s, M))
    ev = ev[np.argsort(-np.abs(ev))]
    return ev[0].real, ev[1].real

l1, l2 = eigs(1.0)
l1b, l2b = eigs(1.0, 40)
show("M1 at s = 1: lambda_1 - 1, lambda_2, lambda_2 - GKW (48 nodes; 40 nodes agree to)",
     ("%.1e" % (l1 - 1), "%.13f" % l2, "%.1e" % (l2 - GKW), "%.1e" % max(abs(l1 - l1b), abs(l2 - l2b))),
     abs(l1 - 1) < 1e-12 and abs(l2 - GKW) < 1e-10)
h = 1e-4
der = (np.log(eigs(1 + h)[0]) - np.log(eigs(1 - h)[0])) / (2 * h)
show("M2 d log lambda_1 / ds at s = 1 against -pi^2/(6 log 2) = %.14f" % -LYA, "%.14f" % der, abs(der + LYA) < 1e-6)
grid = [round(0.80 + 0.05 * k, 2) for k in range(9)]
vals = [eigs(s)[0] - 1 for s in grid]
signs = " ".join("0" if abs(v) < 1e-12 else ("+" if v > 0 else "-") for v in vals)
off = [v for s_, v in zip(grid, vals) if s_ != 1.0]
changes = sum(1 for a, b in zip(off, off[1:]) if (a > 0) != (b > 0))
rec = "+ + + + + - - - -".split()
same_off = all((("+" if v > 0 else "-") == r) for s_, v, r in zip(grid, vals, rec) if s_ != 1.0)
show("M3 signs of lambda_1(s) - 1 on s = 0.80, 0.85, ..., 1.20 (0 where |lambda_1 - 1| < 1e-12: at s = 1 it is 1 exactly, "
     "so no sign belongs there); the eight others as recorded", (signs, "%.1e" % vals[4], same_off),
     same_off and abs(vals[4]) < 1e-12)
if changes == 1:
    a, b = 0.95, 1.05
    for _ in range(60):
        c = (a + b) / 2
        if (eigs(c)[0] - 1 > 0) == (vals[3] > 0):
            a = c
        else:
            b = c
    sstar = (a + b) / 2
else:
    sstar = float("nan")
show("M3 sign changes, s* by bisection, |s* - 1|; c* = 6 pi s*",
     (changes, "%.12f" % sstar, "%.1e" % abs(sstar - 1), "%.10f" % (6 * np.pi * sstar)),
     changes == 1 and abs(sstar - 1) < 1e-10)
sys.exit(0 if ok else 1)
