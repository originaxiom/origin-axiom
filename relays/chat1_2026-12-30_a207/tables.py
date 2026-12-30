import sympy as sp, numpy as np
from itertools import product
L = sp.Matrix([[1, 1, 0], [0, 1, 0], [0, 0, 1]]); R = sp.Matrix([[1, 0, 0], [1, 1, 0], [0, 0, 1]]); F = sp.Matrix([[1, 1, 0], [1, 0, 0], [0, 0, -1]])
y = sp.symbols('y:9'); Y = sp.Matrix(3, 3, y)
def left(ms, signs):
    eq = []
    for m, s in zip(ms, signs): eq += list(m.T*Y*m-s*Y)
    return Y.subs(sp.solve(eq, y, dict=True)[0])
print('D1 left by both adds:', left((L, R), (1, 1)).tolist())
print('D2 with the exchange, plain:', left((L, R, F), (1, 1, 1)).tolist(), '; turned over with it:', left((L, R, F), (1, 1, -1)).tolist())
S = left((L, R), (1, 1)); print('D5 symmetric part:', ((S+S.T)/2).tolist())
l, r = np.array([[1, 1], [0, 1]], float), np.array([[1, 0], [1, 1]], float); e = np.array([[0, 1], [-1, 0]], float)
print('D3, D4   N   largest r   by the word        N equal adds: r, r*N/sqrt(12)    smallest r (alternating?)   worst unlikeness of the two')
for N in range(1, 15):
    best = (0, ''); low = (9, ''); bad = 0
    for w in product('LR', repeat=N):
        if w[0] == 'R': continue               # exchange of names
        W = np.eye(2); G = np.eye(2)
        for c in w: W = (l if c == 'L' else r)@W; G += W.T@W
        d = (N+1)/np.sqrt(np.linalg.det(G)); s = ''.join(w)
        if N <= 9:
            u, q = np.linalg.eigh(G); h = q@np.diag(u**-.5)@q.T; sv = np.linalg.svd(h@((N+1)*e)@h)[1]; bad = max(bad, abs(sv[0]/sv[1]-1), abs(sv[0]/d-1))
        if d > best[0]+1e-12: best = (d, s)
        if d < low[0]-1e-12: low = (d, s)
    k = N; det = sp.Integer((k+1)*(k+1+sum(t*t for t in range(k+1)))-sum(range(k+1))**2); q = (k+1)/float(sp.sqrt(det))
    print(f'     {N:4d}   {best[0]:.5f}   {best[1]:15s}   {q:.5f}  {q*N/12**.5:.3f}      {low[0]:.2e} {low[1]:15s} {bad:.0e}')
