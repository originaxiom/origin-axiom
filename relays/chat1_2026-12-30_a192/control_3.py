#!/usr/bin/env python3
"""Third run of the control, after the cold reader. The reader found kinds of law that I had left out and that pass often.
Added here, by programs of my own: D one heavy family by a common cause (all entries alike) and one small number times
chance, the same for u and d; D2 the small number apart for u and d; K charges (0, a, a) for Q and all others alike;
G the d-table is the u-table and a small number times chance; Su, Fu charges as in S and F, but the same for u and d.
Printed: a grid, so that any band can be read off. All with L from 1/30 to 10^-6.
Expected (the reader's numbers): band of nine at R = 1: D 48, D2 35, K 46, G 36, Su 9 in a hundred."""
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import control as k
rng, M, c, lu = k.rng, 300000, k.c, k.lu
rng.bit_generator.state = np.random.default_rng(3).bit_generator.state
def ours(n, one):                                  # as in control_2.py
    e, X = lu(1e-6, 1e-1, n)[:, None, None], lu(.01, .3, n)[:, None]
    two = lambda: (rng.normal(size=(n, 2)) + 1j * rng.normal(size=(n, 2))) / np.sqrt(2)
    def t(): Y = e * c(n); Y[:, 0, 1:] += two(); Y[:, 1:, 0] += X * two(); return Y
    d = t(); u = np.zeros((n, 3, 3), complex); u[:, 0, 1:] = 1; return (t() if one else u), d
small = lambda n, lo=1e-5, hi=.3: lu(lo, hi, n)[:, None, None]
def D(n, one): e = small(n); return 1 + e * c(n), 1 + (e if one else small(n)) * c(n)
def K(n): e = small(n); f = np.ones((n, 3, 3)) * e; f[:, 0, :] = 1; return f * c(n), f * c(n)
def G(n): A = k.haar(n) @ (k.weights(n)[:, :, None] * k.haar(n)); return A, A + small(n) * c(n) / 3
def same(n, lo, hi):
    e = lu(.01, .3, n)[:, None, None]; q, d = (rng.integers(lo, hi + 1, (n, 3)) for _ in range(2)); p = e ** abs(q[:, :, None] + d[:, None, :])
    return p * c(n), p * c(n)
laws = [("N", lambda: k.law("N", M)), ("W", lambda: k.law("W", M)), ("X", lambda: k.law("X", M)), ("F", lambda: k.law("F", M)), ("F5", lambda: k.law("F5", M)), ("Fu", lambda: same(M, 0, 4)),
        ("S", lambda: k.law("S", M)), ("S5", lambda: k.law("S5", M)), ("Su", lambda: same(M, -2, 2)), ("D", lambda: D(M, True)), ("D2", lambda: D(M, False)), ("K", lambda: K(M)),
        ("G", lambda: G(M)), ("A", lambda: k.law("A", M)), ("O1", lambda: ours(M, True)), ("Od", lambda: ours(M, False))]
grid = [.05, .1, .15, .2, .3, .4, .5, .7, 1]
if __name__ == "__main__":
    out = {}
    for name, f in laws:
        T, L, m = k.test(*f()); s = (L < 1 / 30) & (L > 1e-6); out[name] = (T[s] / L[s], np.mean(s))
    for w, title in ((3, "band of nine: R/3 to 3 R"), (2 ** .5, "band of two in all"), (None, "T below R L")):
        print(title + ", shares in a hundred, at R =" + "".join(f"{R:>7g}" for R in grid))
        for name, (r, kept) in out.items():
            print(f"  {name:3s} worlds {len(r):7d} ({100*kept:3.0f} of 100 drawn)      " + "".join(f"{100*np.mean((r < R*w) & (r > R/w)) if w else 100*np.mean(r < R):7.2f}" for R in grid))
