"""Listening 32, the twist (main, 2026-12-02; data-free). With L = sigma C^-1 and R = sigma C (checked below), the six moves
split into the L-type (L and its C-conjugates; the character gives +1) and the R-type (-1), and the R-type are the inverses of
the L-type, so W = W_L + W_L^T. For a phase t, W_t = e^{it} W_L + e^{-it} W_L^T. Spectra of W and W_t on the C-sectors q = 0, 1.
    python3 -B twist.py"""
import numpy as np, pathlib
HERE = pathlib.Path(__file__).resolve().parent
import sys; sys.path.insert(0, str(next(HERE.parents[2].glob('frontier/B2011_*/verification'))))
from sectors_exact import leaf
def spectra(N, v, ts):
    pts, moves, C = leaf(N, v); idx = {p: i for i, p in enumerate(pts)}; n = len(pts)
    S = lambda p: (p[1], p[0], (p[0] * p[1] - p[2]) % N); Ci = lambda p: (p[2], p[0], p[1])
    assert all(moves[0](p) == S(Ci(p)) and moves[1](p) == S(C(p)) for p in pts)
    P = lambda f: np.array([[1.0 if idx[f(p)] == i else 0.0 for p in pts] for i in range(n)])
    WL = P(moves[0]) + P(moves[2]) + P(moves[4]); WR = P(moves[1]) + P(moves[3]) + P(moves[5])
    assert np.allclose(WR, WL.T)
    Cm = P(C); w = np.exp(2j * np.pi / 3)
    def sector(q):   # orthonormal basis of the C-eigenspace C f = w^q f
        ev, V = np.linalg.eig(Cm.astype(complex))
        B = V[:, np.abs(ev - w ** q) < 1e-8]; Qm, _ = np.linalg.qr(B); return Qm
    out = {}
    for q in (0, 1):
        B = sector(q)
        for t in ts:
            Wt = np.exp(1j * t) * WL + np.exp(-1j * t) * WL.T
            out[(q, round(t, 4))] = np.sort(np.linalg.eigvalsh(B.conj().T @ Wt @ B))
    return n, out
def same(a, b):
    return len(a) == len(b) and np.abs(a - b).max() < 1e-8
for N, v, note in [(27, (3, 3, 15), "a'"), (27, (3, 3, 3), 'a'), (81, (3, 9, 9), "a'"), (27, (3, 3, 6), 'no halving'), (81, (0, 3, 3), 'no halving, leaf 18')]:
    t3 = 2 * np.pi / 3
    n, sp = spectra(N, v, (0.0, t3, -t3))
    print('mod %d %s (%s), %d points:' % (N, v, note, n))
    print('    W on q=0 = W_{2pi/3} on q=1: %s;  W on q=1 = W_{2pi/3} on q=1: %s;  W on q=0 = W on q=1 (halving a\'): %s'
          % (same(sp[(0, 0.0)], sp[(1, round(t3, 4))]) or same(sp[(0, 0.0)], sp[(1, round(-t3, 4))]),
             same(sp[(1, 0.0)], sp[(1, round(t3, 4))]), same(sp[(0, 0.0)], sp[(1, 0.0)])), flush=True)
