"""M12, after its hostile reading: a number of the ladder that is not whole. V = the two complex numbers on which the A and B of the space act (found by four_numbers.py's search, told from the other solutions by
SnapPy's shortest loop). Nothing stands on any rung, and the ladder's torsion is the product of the sizes of its differences, taken up and down. Also: solutions with T keeping the sense of the three are not in
that search. Floating point; no data."""
import warnings; warnings.filterwarnings('ignore')
import numpy as np
from scipy.optimize import least_squares
from four_numbers import mats, moves, off, psi, shortest
def torsion(run, A, B):
    I = np.eye(2); J = np.eye(4, dtype=complex); a, b = A, B
    for m in run + run:
        if m == 'L': j = np.block([[I, 0*I], [b, I]]); a, b = a, b @ a
        else: j = np.block([[0*I, I], [I, 0*I]]); a, b = b, a
        J = j @ J
    Ai, Bi = np.linalg.inv(A), np.linalg.inv(B); l = A @ B @ Ai @ Bi; d = [np.vstack([A - I, B - I]), J - np.eye(4), np.hstack([I - A @ B @ Ai, A - l])]
    s = [np.linalg.svd(x, compute_uv=False)[:2] for x in d]; rest = np.linalg.svd(d[1], compute_uv=False)[2:].max(); return s[1].prod()/(s[0].prod()*s[2].prod()), rest, max(np.abs(psi(run + run, A, B)[k] - (A, B)[k]).max() for k in (0, 1))
for w, true, seed in (('FFFFF', 1.0081, 4), ('LFLFLF', .7430, 2)):
    run, R = moves(w), np.random.default_rng(seed)
    for k in range(400):
        sign = 1 - 2*(k % 2); q0 = np.concatenate([R.normal(size=6)*np.array([.6, 1.6, .6, 1.6, 1.5, 1.5]), R.normal(size=8)])
        if sign > 0: continue
        q = least_squares(off, q0, args=(run, sign), method='lm', max_nfev=600)
        if q.cost > 1e-18: continue
        A, B = mats(q.x); s, ell = shortest(A, B)
        if not ell and abs(s - true) < 1e-3: t, rest, e = torsion(run, A, B); print('%-7s torsion %.5f or its inverse %.5f   (nothing stands: yes; the rules hold to %.0e)' % (w, t, 1/t, e)); break
