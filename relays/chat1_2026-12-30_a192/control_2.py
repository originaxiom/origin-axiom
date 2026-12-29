#!/usr/bin/env python3
"""Second run of the control, written after the first was read.
Why: (a) the first run drew the count and the once-round factor of our shape (O) apart for u and d. B2132's table has one
of each for both, as the card says. That was a slip. Here: O1 one count and one factor for both; Od the turning of the
d-table alone. (b) how much hangs on the choices of drawing: charges in a narrower and a wider range, and other chance
factors. (c) a band of a factor of two in all, beside the one of nine. (d) what the passing charges have in common.
Expected: O1 below one in about one in ten to one in five; no F over 2 in 100 and no S over 10 in 100 in the wide band;
most passing S worlds have the three charges of Q as one of the one sign and two of the other, as ours has."""
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import control as k
rng, M, c, lu = k.rng, 300000, k.c, k.lu
def ours(n, one):
    e, X = lu(1e-6, 1e-1, n)[:, None, None], lu(.01, .3, n)[:, None]
    two = lambda: (rng.normal(size=(n, 2)) + 1j * rng.normal(size=(n, 2))) / np.sqrt(2)
    def t(a):
        Y = a * e * c(n); Y[:, 0, 1:] += two(); Y[:, 1:, 0] += X * two(); return Y
    d = t(1)
    if one: return t(1), d
    u = np.zeros((n, 3, 3), complex); u[:, 0, 1:] = 1; return u, d
def other(n): return lu(1 / 3, 3, (n, 3, 3)) * np.exp(2j * np.pi * rng.uniform(size=(n, 3, 3)))
def charged(n, lo, hi, tied, f=c):
    e = lu(.01, .3, n)[:, None, None]; q, u, d = (rng.integers(lo, hi + 1, (n, 3)) for _ in range(3)); u = q if tied else u
    p = lambda a, b: e ** abs(a[:, :, None] + b[:, None, :]); return p(q, u) * f(n), p(q, d) * f(n), q
runs = [("O1", lambda: ours(M, True)), ("Od", lambda: ours(M, False)), ("F 0-2", lambda: charged(M, 0, 2, False)), ("F 0-6", lambda: charged(M, 0, 6, False)),
        ("F other", lambda: charged(M, 0, 4, False, other)), ("S 1", lambda: charged(M, -1, 1, False)), ("S 3", lambda: charged(M, -3, 3, False)), ("S other", lambda: charged(M, -2, 2, False, other))]
Rs = np.exp(np.linspace(np.log(.05), 0, 25))
most = lambda r, w: max((100 * np.mean((r > R / w) & (r < R * w)), R) for R in Rs)
print("share of worlds in a hundred; all with L from 1/30 down to 10^-6")
print(f"{'law':9s}{'worlds':>8s} | below .3   below .6   below 1 | band of nine, most (at R) | band of two, most (at R)")
for name, f in runs:
    Y = f(); T, L, m = k.test(Y[0], Y[1]); s = (L < 1 / 30) & (L > 1e-6); r = T[s] / L[s]; a, b = most(r, 3), most(r, 2 ** .5)
    print(f"{name:9s}{len(r):8d} | {100*np.mean(r<.3):8.2f} {100*np.mean(r<.6):10.2f} {100*np.mean(r<1):9.2f} | {a[0]:10.2f} ({a[1]:.2f}) {b[0]:20.2f} ({b[1]:.2f})")
    if name in ("S 3", "S other"):
        q = Y[2][s]; ok = (r > .1) & (r < .9); one = lambda q: ((q > 0).sum(1) == 1) & ((q < 0).sum(1) == 2) | ((q > 0).sum(1) == 2) & ((q < 0).sum(1) == 1)
        print(f"          passing about R = .3: {ok.sum()}; of them Q one against two in sign: {100*np.mean(one(q[ok])):.0f} in 100; of all worlds: {100*np.mean(one(q)):.0f} in 100")
for name, law in (("N", "N"), ("W", "W"), ("F", "F"), ("F5", "F5"), ("S", "S"), ("S5", "S5"), ("A", "A"), ("X", "X")):
    T, L, m = k.test(*k.law(law, M)); s = (L < 1 / 30) & (L > 1e-6); r = T[s] / L[s]; a, b = most(r, 3), most(r, 2 ** .5)
    print(f"{name:9s}{len(r):8d} | {100*np.mean(r<.3):8.2f} {100*np.mean(r<.6):10.2f} {100*np.mean(r<1):9.2f} | {a[0]:10.2f} ({a[1]:.2f}) {b[0]:20.2f} ({b[1]:.2f})")
