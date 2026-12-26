"""M12: the direction, from the words. Two matrices A, B (two by two, complex, determinant 1) and M with M A* M^-1 = psi(A), M B* M^-1 = psi(B) (the star: each number's mirror image) and M M* = -1 or 1.
Then the words act on the four numbers of a hermitean X by X -> A X A^t*, and T by X -> M X^T M^t*. A finite search from random starts; no space is asked. For every solution found: what stands on the
four rungs with these four numbers, the net, and the shortest |length| among short words. Beside it SnapPy's shortest loop, to see which solution is the space. Floating point; no data.
    python3 four_numbers.py RUN [starts] [seed]"""
import warnings; warnings.filterwarnings('ignore')
import itertools, sys
import numpy as np
from scipy.optimize import least_squares
moves = lambda w: w.replace('F', 'LP')
def psi(run, A, B):
    for m in run: A, B = (A, B @ A) if m == 'L' else (B, A)
    return A, B
def mats(p):
    """A upper triangular with eigenvalue e^u, B with e^v below: every irreducible pair is alike to one of these"""
    e, f, z = np.exp(p[0] + 1j*p[1]), np.exp(p[2] + 1j*p[3]), p[4] + 1j*p[5]; return np.array([[e, 1], [0, 1/e]]), np.array([[f, 0], [z, 1/f]])
def carrier(run, A, B):
    A1, B1 = psi(run, A, B); I = np.eye(2); K = np.vstack([np.kron(X1, I) - np.kron(I, X.conj().T) for X1, X in ((A1, A), (B1, B))])        # M X* = X1 M, rows of M in a row
    u, s, vh = np.linalg.svd(K); M = vh[-1].conj().reshape(2, 2); return M, s
def off(p, run, sign):
    A, B = mats(p); M = (p[6:10] + 1j*p[10:14]).reshape(2, 2); A1, B1 = psi(run, A, B); e = np.concatenate([x.ravel() for x in (M @ A.conj() - A1 @ M, M @ B.conj() - B1 @ M, M @ M.conj() - sign*np.eye(2))]); return np.concatenate([e.real, e.imag])
PAULI = np.array([[[1, 0], [0, 1]], [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
four = lambda f: np.array([[np.trace(P @ f(Q)).real/2 for Q in PAULI] for P in PAULI])
def stands(run, A4, B4, T4):
    I = np.eye(4); inv = np.linalg.inv
    def fox(r, A, B):
        J = np.eye(8)
        for m in r:
            if m == 'L': j = np.block([[I, 0*I], [B, I]]); A, B = A, B @ A
            else: j = np.block([[0*I, I], [I, 0*I]]); A, B = B, A
            J = j @ J
        return J
    l = A4 @ B4 @ inv(A4) @ inv(B4); d = [np.vstack([A4 - I, B4 - I]), fox(run + run, A4, B4) - np.eye(8), np.hstack([I - A4 @ B4 @ inv(A4), A4 - l])]; J = fox(run, A4, B4); Ti = inv(T4)
    t = [Ti, np.kron(np.eye(2), Ti) @ J]; t += [t[1], -Ti @ inv(l)]; good = max(np.abs(d[k + 1] @ d[k]).max() for k in (0, 1)) + max(np.abs(d[k] @ t[k] - t[k + 1] @ d[k]).max() for k in range(3))
    def ker(M): u, s, vh = np.linalg.svd(M); r = int((s > 1e-6*max(1, s[0])).sum()); return vh[r:].T
    K = [ker(x) for x in d] + [np.eye(4)]; on = [np.trace(K[k].T @ t[k] @ K[k]) for k in range(4)]; dim = [K[0].shape[1]] + [K[k].shape[1] - (len(t[k - 1]) - K[k - 1].shape[1]) for k in (1, 2, 3)]
    tr = [on[0]] + [on[k] - (np.trace(t[k - 1]) - on[k - 1]) for k in (1, 2, 3)]; h = [(a + b)/2 for a, b in zip(dim, tr)]; 
    if max(abs(x - round(x)) for x in h) > 1e-3: return None, 0, 9
    return tuple(int(round(x)) for x in h), (np.trace(T4) + np.trace(T4 @ l))/2, good
def shortest(A, B, n=6):
    G = [A, B, np.linalg.inv(A), np.linalg.inv(B)]; best, level = 9, [(g, i) for i, g in enumerate(G)]; ell = False
    for _ in range(n - 1):
        for M, _i in level:
            x = 2*np.arccosh(np.trace(M)/2 + 0j).real; x = abs(x)
            if x < 1e-6: ell |= abs(abs(np.trace(M).real) - 2) > 1e-6
            else: best = min(best, x)
        level = [(M @ G[j], j) for M, i in level for j in range(4) if j != (i + 2) % 4]
    return best, ell
if __name__ == '__main__':
    run = moves(sys.argv[1]); n = int(sys.argv[2]) if len(sys.argv) > 2 else 60; seed = int(sys.argv[3]) if len(sys.argv) > 3 else 2; R = np.random.default_rng(seed); found = []; rough = 0
    for _ in range(n):
        sign = 1 - 2*(_ % 2); q = least_squares(off, np.concatenate([R.normal(size=6)*np.array([.6, 1.6, .6, 1.6, 1.5, 1.5]), R.normal(size=8)]), args=(run, sign), method='lm', max_nfev=600)
        if q.cost > 1e-18: continue
        A, B = mats(q.x); M, s = carrier(run, A, B); Q = M @ M.conj(); M = M/np.sqrt(abs(Q[0, 0])); sg = np.sign(Q[0, 0].real); k = abs(np.trace(A @ B @ np.linalg.inv(A) @ np.linalg.inv(B)) - 2)
        if k < 1e-6 or s[2] < 1e-6 or max(np.abs(X).max() for X in psi(run, A, B)) > 1e3: continue                               # the two records must not have a common line
        key = np.array([abs(np.trace(X)) for X in (A, B, A @ B)])
        if any(np.abs(key - f[0]).max() < 1e-6 for f in found): continue
        h, f, good = stands(run, four(lambda X: A @ X @ A.conj().T), four(lambda X: B @ X @ B.conj().T), four(lambda X: M @ X.T @ M.conj().T))
        if h is None or good > 1e-3: rough += 1; continue
        found.append((key, sg, h, f, good, *shortest(A, B)))
    import collections, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent/'K10/first')); import snappy; from how_many import twice
    N = snappy.Manifold('b++' + twice(sys.argv[1])); N.dehn_fill((0, 1)); true = float(N.length_spectrum(1.7)[0].length.real)
    print('%s: %d solutions found from %d starts, %d too rough to read and left out; the shortest loop of the space (SnapPy) %.4f' % (sys.argv[1], len(found), n, rough, true)); groups = collections.defaultdict(list)
    for key, sg, h, f, good, l, ell in found: groups[int(sg), h, h[0] - h[1] + h[2] - h[3], int(round(f)), ell].append(l)
    bad = False
    for (sg, h, net, f, ell), ls in sorted(groups.items()):
        space = [l for l in ls if abs(l - true) < 1e-3] if not ell else []; bad |= net != f or f != 2*sg
        print('   M M* = %2d   stands %s   net %2d, by the formula %2d   %d of them, %s%s' % (sg, h, net, f, len(ls), 'some short word is a mere turn' if ell else 'no short word is a mere turn', '; shortest word %.4f, the space itself' % space[0] if space else ''))
    print('DECISIVE: the net is the formula\'s for every solution: %s' % ('NO' if bad else 'yes')); sys.exit(bad)
