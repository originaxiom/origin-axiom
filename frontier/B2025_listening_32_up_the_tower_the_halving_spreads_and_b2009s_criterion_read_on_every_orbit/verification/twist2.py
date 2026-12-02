"""Listening 32, the twist, second step (main, 2026-12-02; data-free). On the charged sector q = 1: is the spectrum of W half
of W's on q = 0 (the halving, a'), and is A = i (W_L - W_L^T) a multiple of W there (operator identity)?
    python3 -B twist2.py"""
import numpy as np, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(next(HERE.parents[2].glob('frontier/B2011_*/verification'))))
from sectors_exact import leaf
def run(N, v, note):
    pts, moves, C = leaf(N, v); idx = {p: i for i, p in enumerate(pts)}; n = len(pts)
    P = lambda f: np.array([[1.0 if idx[f(p)] == i else 0.0 for p in pts] for i in range(n)])
    WL = P(moves[0]) + P(moves[2]) + P(moves[4]); W = WL + WL.T; A = 1j * (WL - WL.T)
    Cm = P(C).astype(complex); w = np.exp(2j * np.pi / 3)
    ev, V = np.linalg.eig(Cm)
    B = {q: np.linalg.qr(V[:, np.abs(ev - w ** q) < 1e-8])[0] for q in (0, 1)}
    W1 = B[1].conj().T @ W @ B[1]; A1 = B[1].conj().T @ A @ B[1]; W0 = B[0].conj().T @ W @ B[0]
    s0 = np.sort(np.linalg.eigvalsh(W0)); s1 = np.sort(np.linalg.eigvalsh(W1))
    c = np.vdot(W1, A1).real / max(np.vdot(W1, W1).real, 1e-30)
    resid = np.abs(A1 - c * W1).max()
    # the halving: s1 = s0 / 2 after removing, from s0, the left-out modes (+-6 and 0 for each C-fixed triple)
    half = s0 / 2
    rest = list(half)
    for t in (3.0, -3.0, 0.0) if len(s0) > len(s1) else ():
        j = int(np.argmin(np.abs(np.array(rest) - t))); rest.pop(j)
    halving = len(rest) == len(s1) and np.abs(np.sort(rest) - s1).max() < 1e-8
    print('mod %d %s (%s), %d points: spec W|q1 = (spec W|q0)/2 less left-out: %s; A|q1 = c W|q1 with c = %.6f, residual %.2e'
          % (N, v, note, n, halving, c, resid), flush=True)
for N, v, note in [(27, (3, 3, 15), "a'"), (81, (3, 9, 9), "a'"), (27, (3, 3, 3), 'a'), (27, (3, 3, 12), 'a'),
                   (27, (3, 3, 6), 'no halving'), (81, (0, 3, 3), 'no halving, leaf 18'), (27, (9, 9, 9), 'no halving, 8 points')]:
    run(N, v, note)
