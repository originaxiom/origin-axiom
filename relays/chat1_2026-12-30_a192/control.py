#!/usr/bin/env python3
"""The control asked for in M196. Card: relays/cards/CHAT1_M196_the_control.md. Nothing measured is used."""
import numpy as np
from collections import Counter
rng = np.random.default_rng(196)
M = 400000
c = lambda n: (rng.normal(size=(n, 3, 3)) + 1j * rng.normal(size=(n, 3, 3))) / np.sqrt(2)
lu = lambda lo, hi, size: np.exp(rng.uniform(np.log(lo), np.log(hi), size))
def haar(n):
    q, r = np.linalg.qr(c(n)); d = np.einsum('nii->ni', r); return q * (d / abs(d))[:, None, :]
def weights(n): w = np.sort(lu(1e-5, 1, (n, 3)), axis=1)[:, ::-1]; return w / w[:, :1]
def test(Yu, Yd):
    U = np.linalg.svd(Yu)[0]; D, d, _ = np.linalg.svd(Yd); v = np.einsum('ni,nij->nj', U[:, :, 0].conj(), D)
    return np.hypot(abs(v[:, 1]), abs(v[:, 2])), d[:, 2] / d[:, 0], d[:, 1] / d[:, 0]
def charged(n, lo, hi, tied):
    e = lu(.01, .3, n)[:, None, None]; q, u, d = (rng.integers(lo, hi + 1, (n, 3)) for _ in range(3))
    if tied: u = q
    p = lambda a, b: e ** abs(a[:, :, None] + b[:, None, :])
    return p(q, u) * c(n), p(q, d) * c(n), (q, u, d)
def neighbours(n):
    w = weights(n); m3, m2, m1 = w.T; ph = lambda: np.exp(2j * np.pi * rng.uniform(size=n))
    Y = np.zeros((n, 3, 3), complex); a, b = np.sqrt(m1 * m2) * ph(), np.sqrt(m2 * m3) * ph()     # heaviest first
    Y[:, 0, 0] = m3; Y[:, 0, 1] = b; Y[:, 1, 0] = b.conj(); Y[:, 1, 2] = a; Y[:, 2, 1] = a.conj(); return Y
def ours(n):
    def t():
        Y = lu(1e-6, 1e-1, n)[:, None, None] * c(n); X = lu(.01, .3, n)[:, None]
        two = lambda: (rng.normal(size=(n, 2)) + 1j * rng.normal(size=(n, 2))) / np.sqrt(2)
        Y[:, 0, 1:] += two(); Y[:, 1:, 0] += X * two(); return Y
    return t(), t()
def apart(n):
    s = lu(1e-6, 1, n)[:, None, None]; h = c(n); h = (h - np.conj(np.swapaxes(h, 1, 2))) / 2
    I = np.eye(3); V = np.linalg.solve(I - s * h / 2, I + s * h / 2)
    return weights(n)[:, :, None] * np.eye(3) + 0j, V @ (weights(n)[:, :, None] * np.eye(3))
def law(k, n):
    if k == "N": return c(n), c(n)
    if k == "W": return haar(n) @ (weights(n)[:, :, None] * haar(n)), haar(n) @ (weights(n)[:, :, None] * haar(n))
    if k in ("F", "F5"): return charged(n, 0, 4, k == "F5")[:2]
    if k in ("S", "S5"): return charged(n, -2, 2, k == "S5")[:2]
    if k == "A": return apart(n)
    if k == "X": return neighbours(n), neighbours(n)
    return ours(n)
cuts = [.01, .03, .1, .2, .3, .6, 1, 3, 10, 30]
steps = [(1 / 30, 1e-3), (1e-3, 1e-4), (1e-4, 1e-6)]
if __name__ == "__main__":
    print("share of worlds, in a hundred, with T/L below the number at the head; by the size of L")
    print(f"{'law':4s}{'L between':>18s}{'worlds':>9s} |" + "".join(f"{x:>7g}" for x in cuts) + " | middle | most in R/3..3R, R from .05 to 1")
    for k in ("N", "W", "F", "F5", "S", "S5", "A", "X", "O"):
        T, L, m = test(*law(k, M))
        for hi, lo in steps:
            s = (L < hi) & (L >= lo); r = T[s] / L[s]
            if len(r) < 200: print(f"{k:4s}{hi:9.0e}{lo:9.0e}{len(r):9d} | too few"); continue
            band = max((np.mean((r > R / 3) & (r < 3 * R)), R) for R in np.exp(np.linspace(np.log(.05), 0, 25)))
            print(f"{k:4s}{hi:9.0e}{lo:9.0e}{len(r):9d} |" + "".join(f"{100 * np.mean(r < x):7.2f}" for x in cuts) + f" | {np.median(r):6.3g} | {100 * band[0]:.1f} at {band[1]:.2f}")
    print("which charges pass (S and S5): R/3..3R about R = .3, L below 1/30; the ten that bring most, with their own share")
    for k in ("S", "S5"):
        Yu, Yd, (q, u, d) = charged(M, -2, 2, k == "S5"); T, L, m = test(Yu, Yd); s = L < 1 / 30; ok = s & (T / L > .1) & (T / L < .9)
        def name(i):
            Q = tuple(sorted(q[i])); a = [(Q, tuple(sorted(d[i]))), (tuple(sorted(-q[i])), tuple(sorted(-d[i])))]; return max(a)
        al, pa = Counter(name(i) for i in np.flatnonzero(s)), Counter(name(i) for i in np.flatnonzero(ok))
        print("  ", k, f"pass {ok.sum()} of {s.sum()}"); [print("      q", a[0], "d", a[1], f"passes {n} of {al[a]}") for a, n in pa.most_common(10)]
