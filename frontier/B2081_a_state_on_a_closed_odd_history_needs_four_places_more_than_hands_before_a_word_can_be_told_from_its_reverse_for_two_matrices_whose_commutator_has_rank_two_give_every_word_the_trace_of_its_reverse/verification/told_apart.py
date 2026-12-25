"""B2081: when can a state of two records tell a word from the word read backwards?  The SM seat's lemma and theorem by main's own lines.    python3 told_apart.py
1. Exact, over the fractions: pairs a, b with ab - ba of rank two.  a is diagonal with different entries; then ab - ba = C can be any matrix with nothing on the diagonal, b_ij = C_ij/(a_i - a_j), and
   C = X Y^t has nothing there if the rows of X and Y are orthogonal.   2. States that stand on a closed odd history with no axis, in floating numbers: unitary a, b with H(a) = g a g, H(b) = g b g, g g = 1."""
from fractions import Fraction as Q
import random
import numpy as np
def mul(A, B): n = len(A); return [[sum(A[i][k]*B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
def pair(n, rank, rng):
    a = rng.sample(range(-9, 10), n)
    if rank == 2:
        X = [(Q(rng.randint(-4, 4)), Q(rng.randint(-4, 4))) for _ in range(n)]; Y = [(-x[1]*t, x[0]*t) for x, t in zip(X, (Q(rng.randint(1, 4)) for _ in range(n)))]; C = [[X[i][0]*Y[j][0] + X[i][1]*Y[j][1] for j in range(n)] for i in range(n)]
    else: C = [[Q(0) if i == j else Q(rng.choice([-4, -3, -2, -1, 1, 2, 3, 4])) for j in range(n)] for i in range(n)]
    assert all(C[i][i] == 0 for i in range(n)); return [[Q(a[i]) if i == j else Q(0) for j in range(n)] for i in range(n)], [[C[i][j]/(a[i] - a[j]) if i != j else Q(rng.randint(-4, 4)) for j in range(n)] for i in range(n)]
def rank(M):
    M = [r[:] for r in M]; k = 0
    for c in range(len(M)):
        p = next((i for i in range(k, len(M)) if M[i][c]), None)
        if p is None: continue
        M[k], M[p] = M[p], M[k]
        for i in range(k + 1, len(M)): f = M[i][c]/M[k][c]; M[i] = [x - f*y for x, y in zip(M[i], M[k])]
        k += 1
    return k
def commutator(a, b): A, B = mul(a, b), mul(b, a); return [[x - y for x, y in zip(r, s)] for r, s in zip(A, B)]
def tells(a, b, L):
    """the first shortest word up to length L whose trace is not that of its reverse, or None"""
    n = len(a); M = {'': [[Q(int(i == j)) for j in range(n)] for i in range(n)]}; tr = lambda m: sum(m[i][i] for i in range(n))
    for l in range(1, L + 1):
        M = {w + c: mul(m, {'a': a, 'b': b}[c]) for w, m in M.items() for c in 'ab'}
        for w in M:
            if w < w[::-1] and tr(M[w]) != tr(M[w[::-1]]): return w
def symmetric_both(n, rng):
    """agy-exp's second proof on one exact pair: a diagonal, C = X Y^t with nothing on the diagonal; S = diag(c) makes S a and S b symmetric.  Returns whether it does, and the rank of ab - ba"""
    lam = rng.sample(range(-9, 10), n); X = [(Q(rng.randint(-4, 4)), Q(rng.randint(-4, 4))) for _ in range(n)]; c = [Q(rng.choice([-3, -2, -1, 1, 2, 3])) for _ in range(n)]; Y = [(k*x[1], -k*x[0]) for k, x in zip(c, X)]
    a = [[Q(lam[i]) if i == j else Q(0) for j in range(n)] for i in range(n)]; b = [[(X[i][0]*Y[j][0] + X[i][1]*Y[j][1])/(lam[i] - lam[j]) if i != j else Q(rng.randint(-4, 4)) for j in range(n)] for i in range(n)]
    Sb = [[c[i]*b[i][j] for j in range(n)] for i in range(n)]; Sa = [[c[i]*a[i][j] for j in range(n)] for i in range(n)]
    return all(M[i][j] == M[j][i] for M in (Sa, Sb) for i in range(n) for j in range(n)), rank(commutator(a, b))
def moved(run, a, b):
    """H(a), H(b): L leaves a and takes b to b a, P exchanges the two; the first letter of the run is done last"""
    x, y = a, b
    for ch in run: x, y = (x, y @ x) if ch == 'L' else (y, x)
    return x, y
def state(run, n, minus, seed=1, tries=80):
    """a state in one piece of n places on the closed run, with g = diag(-1, .., 1, ..); returns the residual, the hand, the rank of ab - ba, and how far words are from their reverses"""
    from scipy.linalg import expm
    from scipy.optimize import least_squares
    rng = np.random.default_rng(seed); g = np.diag([-1.0]*minus + [1.0]*(n - minus)); B = []
    for i in range(n):
        for j in range(i): m = np.zeros((n, n), complex); m[i, j], m[j, i] = 1, -1; B.append(m); m = np.zeros((n, n), complex); m[i, j] = m[j, i] = 1j; B.append(m)
    for i in range(1, n): m = np.zeros((n, n), complex); m[0, 0], m[i, i] = 1j, -1j; B.append(m)
    B = np.array(B); d = len(B)
    def res(v, a0, b0): a, b = expm(np.tensordot(v[:d], B, 1)) @ a0, expm(np.tensordot(v[d:], B, 1)) @ b0; x, y = moved(run, a, b); r = np.concatenate([(x - g @ a @ g).ravel(), (y - g @ b @ g).ravel()]); return np.concatenate([r.real, r.imag])
    def rand(): q, r = np.linalg.qr(rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n))); return q/np.linalg.det(q)**(1/n)
    for _ in range(tries):
        a, b = rand(), rand()
        for _ in range(4):
            s = least_squares(res, np.zeros(2*d), args=(a, b), max_nfev=25, xtol=1e-15, ftol=1e-15, gtol=1e-15); a, b = expm(np.tensordot(s.x[:d], B, 1)) @ a, expm(np.tensordot(s.x[d:], B, 1)) @ b
            if s.cost > .5 or s.cost < 1e-24: break
        if s.cost > 1e-20: continue
        whole = np.linalg.svd(np.vstack([np.kron(np.eye(n), m) - np.kron(m.T, np.eye(n)) for m in (a, b)]), compute_uv=False)
        if (whole < 1e-6).sum() != 1: continue
        far = 0; W = {'': np.eye(n)}
        for _ in range(8): W = {w + c: m @ (a if c == 'a' else b) for w, m in W.items() for c in 'ab'}; far = max(far, max(abs(np.trace(W[w]) - np.trace(W[w[::-1]])) for w in W))
        if far < 1e-3 and n > 3: continue
        l = a @ b @ a.conj().T @ b.conj().T; return float(np.sqrt(2*s.cost)), round(((np.trace(g) + np.trace(l @ g))/2).real, 6), int(np.linalg.matrix_rank(a @ b - b @ a, tol=1e-6)), float(far)
if __name__ == '__main__':
    rng = random.Random(4)
    for n in (3, 4, 5):
        two, any_ = [pair(n, 2, rng) for _ in range(3)], [pair(n, n, rng) for _ in range(3)]
        print('size %d: rank of ab - ba %s, words to length 9 that tell %s;   rank %s, the first that tells %s' % (n, [rank(commutator(*p)) for p in two], [tells(*p, 9) for p in two], [rank(commutator(*p)) for p in any_], [tells(*p, 7) for p in any_]), flush=True)
    for n, minus in ((3, 1), (4, 1), (5, 1)):
        for run in (('LLLP',) if n == 3 else ('LPLLPLLLP',)):
            s = state(run, n, minus); print('size %d on %s, closed with no axis: ' % (n, run) + ('none met' if s is None else 'residual %.0e, hand %g, rank of ab - ba %d, words of up to eight letters differ from their reverses by up to %.2g' % s), flush=True)
