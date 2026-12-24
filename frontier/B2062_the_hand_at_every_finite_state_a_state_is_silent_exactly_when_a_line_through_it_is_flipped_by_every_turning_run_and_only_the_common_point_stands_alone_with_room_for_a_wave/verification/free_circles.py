"""The builder's table (harvest row 2186) again, main's own code: the free rank of the first homology of the matrices of GL(2, Z) that keep a vector of order n modulo n. Shapiro: it is dim H^1(GL(2, Z); Q[orbit]).
GL(2, Z) = < L, P | P P = 1, with R = P L P: L R^-1 L = R^-1 L R^-1, (L R^-1 L)^4 = 1 >. No data."""
import itertools
from math import gcd
import numpy as np
L, P = ((1, 1), (0, 1)), ((0, 1), (1, 0))
def act(m, v, n): return ((m[0][0]*v[0] + m[0][1]*v[1]) % n, (m[1][0]*v[0] + m[1][1]*v[1]) % n)
def rank_mod(M, p=1000003):
    M = M % p; r = 0; rows, cols = M.shape
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i, c]), None)
        if piv is None: continue
        M[[r, piv]] = M[[piv, r]]; M[r] = M[r] * pow(int(M[r, c]), -1, p) % p; nz = np.nonzero(M[:, c])[0]
        for i in nz:
            if i != r: M[i] = (M[i] - M[i, c] * M[r]) % p
        r += 1
        if r == rows: break
    return r
def free(n):
    X = [v for v in itertools.product(range(n), repeat=2) if gcd(gcd(v[0], v[1]), n) == 1] if n > 1 else [(0, 0)]; ix = {v: i for i, v in enumerate(X)}; N = len(X)
    mats = {}
    for g, m in (('L', L), ('P', P)):
        A = np.zeros((N, N), dtype=np.int64)
        for v in X: A[ix[act(m, v, n)], ix[v]] = 1
        mats[g] = A; mats[g.lower()] = A.T
    W = lambda s: ''.join(s); r = 'PLP'; ri = 'PlP'; w = 'L' + ri + 'L'; wi = lambda s: s[::-1].swapcase().replace('p', 'P'); rel = ['PP', w + wi(ri + 'L' + ri), w * 4]
    rows = []
    for s in rel:                                                     # a crossed homomorphism f(gh) = f(g) + g f(h), f(relator) = 0
        blk = {'L': np.zeros((N, N), dtype=np.int64), 'P': np.zeros((N, N), dtype=np.int64)}; pre = np.eye(N, dtype=np.int64)
        for c in s:
            if c == 'l': pre = pre @ mats['l']; blk['L'] -= pre
            else: blk[c] += pre; pre = pre @ mats[c]
        assert (pre == np.eye(N, dtype=np.int64)).all(); rows.append(np.hstack([blk['L'], blk['P']]))
    M = np.vstack(rows); return 2 * N - rank_mod(M) - (N - 1), N
print('n: free circles (size of the orbit)'); print(', '.join('%d: %d (%d)' % ((n,) + free(n)) for n in range(1, 14)))
