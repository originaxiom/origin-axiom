"""Hostile reading of M12: is a run that keeps the three signs curved; four numbers with T a half-turn; the torsion with the space's own numbers. Floating point, data-free."""
import sys, pathlib, warnings; warnings.filterwarnings('ignore')
H = pathlib.Path(__file__).resolve().parent; sys.path[:0] = [str(H.parent), str(H.parent.parent/'K10/first')]
import numpy as np, snappy
from scipy.optimize import least_squares
from how_many import twice
import four_numbers as f
for w in ('FFFLL', 'FFLLFLL', 'FFFFLFL', 'FFFFF'):
    N = snappy.Manifold('b++' + twice(w)); N.dehn_fill((0, 1)); print(w, 'two-sided:', N.solution_type(), 'volume %.4f' % float(N.volume()), 'classes', N.homology())
R = np.random.default_rng(5); inv = np.linalg.inv; run = f.moves('FFFFF'); seen = {}
def off(p):
    A, B = f.mats(p); M = (p[6:10] + 1j*p[10:14]).reshape(2, 2); A1, B1 = f.psi(run, A, B); e = np.concatenate([x.ravel() for x in (M @ A - A1 @ M, M @ B - B1 @ M, M @ M + np.eye(2))]); return np.concatenate([e.real, e.imag])
for _ in range(60):
    q = least_squares(off, np.concatenate([R.normal(size=6), R.normal(size=8)]), method='lm', max_nfev=500)
    if q.cost > 1e-18: continue
    A, B = f.mats(q.x); M = (q.x[6:10] + 1j*q.x[10:14]).reshape(2, 2); l = A @ B @ inv(A) @ inv(B)
    if abs(np.trace(l) - 2) < 1e-6 or max(np.abs(x).max() for x in (A, B, M)) > 50: continue
    T4 = f.four(lambda X: M @ X @ M.conj().T); seen[tuple(np.round(np.abs([np.trace(A), np.trace(B), np.trace(A @ B)]), 5))] = round(float(np.trace(T4)), 6)
print('F F F F F, T without the star (it keeps the sense of the three): %d solutions, trace of T on the four numbers %s' % (len(seen), sorted(set(seen.values()))))
for w, true in (('FFFFF', 1.0081), ('LFLFLF', .7430)):
    run = f.moves(w)
    for _ in range(600):
        q = least_squares(f.off, np.concatenate([R.normal(size=6)*np.array([.6, 1.6, .6, 1.6, 1.5, 1.5]), R.normal(size=8)]), args=(run, -1), method='lm', max_nfev=600)
        if q.cost > 1e-18: continue
        A, B = f.mats(q.x); s, ell = f.shortest(A, B)
        if ell or abs(s - true) > 1e-3: continue
        I = np.eye(2); X, Y, J = A, B, np.eye(4)
        for m in run + run: j = np.block([[I, 0*I], [Y, I]]) if m == 'L' else np.block([[0*I, I], [I, 0*I]]); X, Y = (X, Y @ X) if m == 'L' else (Y, X); J = j @ J
        D = J - np.eye(4); l = A @ B @ inv(A) @ inv(B)      # the start is spent on one step, one rule on the last rung; both choices have to agree up to a sign
        m = np.linalg.det(D[2:, :2]); print(w, 'the space found; torsion with the two numbers of A, B: %s' % np.round(m/(np.linalg.det(B - I)*np.linalg.det(I - A @ B @ inv(A))), 6), '; the same from the other minor: %s' % np.round(np.linalg.det(D[:2, 2:])/(np.linalg.det(A - I)*np.linalg.det(A - l)), 6), '; shortest word %.4f, next traces %s' % (s, np.round([np.trace(A), np.trace(B), np.trace(A @ B)], 4))); break
    else: print(w, 'the space not found')
