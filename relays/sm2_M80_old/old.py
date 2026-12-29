#!/usr/bin/env python3
"""M80: our line and the rule of sides in other old theories, on random tables. numpy. python3 old.py"""
import numpy as np
rng = np.random.default_rng(80); K = 400000
z = lambda w, *n: 10 ** rng.uniform(-w, 0, n) * np.exp(2j * np.pi * rng.uniform(size=n))
def data(D, E, u):                                          # squares of masses, shares of the direction u among the d-kinds
    a, m, _ = np.linalg.svd(D); l = np.linalg.svd(E, compute_uv=False); return m[:, ::-1] ** 2, np.abs(np.einsum("ni,nik->nk", u.conj(), a))[:, ::-1] ** 2, l[:, ::-1] ** 2
def look(name, D, E, u):
    m, t, l = data(D, E, u); far = (m[:, 2] > 30 * m[:, 1]) & (l[:, 2] > 30 * l[:, 1]) & (m[:, 1] > 10 * m[:, 0]) & (t[:, 0] + t[:, 1] < .03) & (t[:, 0] * m[:, 1] > 0); m, t, l = m[far], t[far], l[far]
    L = t[:, 0] * (m[:, 1] - l[:, 0]) * (m[:, 1] - l[:, 1]); R = t[:, 1] * (m[:, 0] - l[:, 0]) * (l[:, 1] - m[:, 0]); off = abs(L - R) / (abs(L) + abs(R)); s = np.sort(np.array([np.poly1d([1, -(t[i] @ (m[i].sum() - m[i])), t[i] @ (m[i].prod() / m[i])]).r.real for i in range(min(len(m), 3000))]), 1); k = len(s); inter = ((l[:k, 0] <= s[:, 0] * 1.0001) & (s[:, 0] <= l[:k, 1] * 1.0001) & (l[:k, 1] <= s[:, 1] * 1.0001) & (s[:, 1] <= l[:k, 2] * 1.0001)).mean(); d = np.log(l[:, :2] / m[:, :2]); no = (d[:, 0] * d[:, 1] < 0); big = no & (abs(d).min(1) > np.log(1.1)); old = (abs(d) < np.log(1.1)).all(1)
    print("%-46s %6d tables | our line off by, middle: %.3f | unlike sides %.2f, by more than a tenth %.2f | the bounds k1, k2 hold %.3f | both old rules to a tenth %.2f | of those where both miss by more than a tenth, to unlike sides: %.2f" % (name, far.sum(), np.median(off), no.mean(), big.mean(), inter, old.mean(), no[abs(d).min(1) > np.log(1.1)].mean() if (abs(d).min(1) > np.log(1.1)).any() else np.nan))
one = np.zeros((K, 3), complex); one[:, 0] = 1
W = 2.5; C, p = z(W, K, 2, 2), z(W, K, 2)
def ours(): T = np.zeros((K, 3, 3), complex); T[:, 0, 0] = z(W, K); T[:, 0, 1:] = z(W, K)[:, None] * p; T[:, 1:, 1:] = C; return T
look("ours", ours(), ours(), one)
def sym(w): S = z(w, K, 3, 3); return (S + S.transpose(0, 2, 1)) / 2
P = np.zeros((K, 3, 3)); P[:, 0, 0] = 1
S = sym(W); look("SO(10), 10 and 126: E = D + s U, U one place", S, S + z(W, K)[:, None, None] * P, one)
S = z(W, K, 3, 3); E = S.copy(); E[:, 0] = z(W, K, 3); look("only: the rest alike, the row free", S, E, one)
S = z(W, K, 3, 3); look("SU(5), one five", S, S.copy() * (1 + 1e-9), one)
F = z(W, K, 3, 3); G = z(W, K, 3, 3); look("SU(5), five and 45: D = F + G, E = F - 3 G", F + G, F - 3 * G, one)
look("no relation", z(W, K, 3, 3), z(W, K, 3, 3), one)
