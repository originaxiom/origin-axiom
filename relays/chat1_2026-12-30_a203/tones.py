#!/usr/bin/env python3
"""Lowest tones of gravity's table for plain waves that vanish at the three walls, by how they answer to the six renamings of the directions.
Table: 0 < x < 1, |z - 1/2| > 1/2 (corners 0, 1, end). Renaming mirrors: x = 1/2, |z| = 1, |z - 1| = 1. One sixth of it: 0 < x < 1/2, |z| > 1.
Waves near the far corner: sum over n of c_n sqrt(y) K_ir(pi n y) sin(pi n x), n odd (even about x = 1/2) or n even (odd about it).
  one:  alike under all six:             n odd,  free on |z| = 1
  sign: changes its sign with each swap: n even, vanishing on |z| = 1
  two:  a pair (f, g), f with n odd, g with n even; on |z| = 1 the pair goes with the swap of two corners, S = [[-1/2, q],[q, 1/2]], q = +- sqrt(3)/2:
        (1 - S)(f, g) = 0 and (1 + S) d/dn (f, g) = 0.
A tone is where the least singular value of these conditions, beside the size of the wave inside, falls to nothing. Two accuracies as a check, and the
known first tone of the sign (odd waves of the modular surface, r = 9.53369526...)."""
import numpy as np
from numpy.linalg import qr, svd
T = np.linspace(0, 6.6, 661); W = np.full(T.size, T[1]); W[0] *= .5; W[-1] *= .5; C = np.cosh(T); store = {}
def points(N, m):                                               # all that does not hang on r is made once
    if (N, m) in store: return store[(N, m)]
    a = np.pi/3 + (np.arange(m) + .5)/m*np.pi/6; rng = np.random.RandomState(1); P = [(np.cos(a), np.sin(a)), (rng.rand(3*m)*.5, 1 + rng.rand(3*m)*.9)]; out = []; n = np.arange(1, N+1)
    for x, y in P:
        X = np.pi*np.multiply.outer(y, n); E = np.exp(-np.multiply.outer(X.ravel(), C)); out.append((x, y, X.shape, E, E*C, np.sin(np.pi*np.multiply.outer(x, n)), np.cos(np.pi*np.multiply.outer(x, n))))
    store[(N, m)] = (n, out); return store[(N, m)]
def basis(r, N, m, which):                                      # values, and slopes along (x, y): on |z| = 1 that is across the mirror
    n, P = points(N, m); x, y, sh, E, EC, s, c = P[which]; w = W*np.cos(r*T); k, dk = (E@w).reshape(sh), -(EC@w).reshape(sh); Y = np.sqrt(y)[:, None]
    f = Y*k*s; return f, Y*k*c*np.pi*n*x[:, None] + (.5/Y*k + Y*dk*np.pi*n)*s*y[:, None], n
def least(r, sort, N, m, sg=1):
    f, d, n = basis(r, N, m, 0); g, _, _ = basis(r, N, m, 1); od, ev = n % 2 == 1, n % 2 == 0; sc = np.sqrt((g**2).sum(0)) + 1e-300
    if sort == "one": B, I = d[:, od]/sc[od], g[:, od]/sc[od]
    elif sort == "sign": B, I = f[:, ev]/sc[ev], g[:, ev]/sc[ev]
    else:
        q = sg*np.sqrt(3)/2; F, G, dF, dG = f[:, od]/sc[od], f[:, ev]/sc[ev], d[:, od]/sc[od], d[:, ev]/sc[ev]
        B = np.block([[1.5*F, -q*G], [.5*dF, q*dG]]); I = np.block([[g[:, od]/sc[od], np.zeros((3*m, ev.sum()))], [np.zeros((3*m, od.sum())), g[:, ev]/sc[ev]]])
    Q, _ = qr(np.vstack([B, I])); return svd(Q[:B.shape[0]], compute_uv=False)[-1]
def tones(sort, lo, hi, N, m, sg=1):
    R = np.arange(lo, hi, .02); v = np.array([least(r, sort, N, m, sg) for r in R]); out = []
    for i in range(1, len(R)-1):
        if v[i] < v[i-1] and v[i] < v[i+1] and v[i] < .15:
            a, b = R[i-1], R[i+1]
            for _ in range(45):
                p, q = a + .382*(b-a), a + .618*(b-a)
                if least(p, sort, N, m, sg) < least(q, sort, N, m, sg): b = q
                else: a = p
            out.append((round((a+b)/2, 6), float("%.1e" % least((a+b)/2, sort, N, m, sg))))
    return out
for sort, hi in (("one", 14.), ("two", 14.), ("sign", 14.5)):
    for sg in ((1, -1) if sort == "two" else (1,)):
        for N, m in ((14, 24), (18, 34)): print(sort, "" if sort != "two" else f"(swap with sign {sg:+d})", f"N={N}:", tones(sort, .5, hi, N, m, sg))
