"""A207, the cold reader's main points made again by own means. Claimed: (1) an own-energy term that both adds leave alone is
i e times a number, one plus and one minus; (2) a table only the same at every place: Y = 1 gives 1, 1, 1 for every word, a
random one gives neither alike nor thin; (3) r <= 1/sqrt(1 + Var n), n the adds done before a place, exchanges allowed;
(4) records that cost unlike spoil the bound of the draft and not the alikeness; (5) two sorts on two words are not alike."""
import numpy as np, sympy as sp
from itertools import product
L, R, X = np.array([[1, 1], [0, 1.]]), np.array([[1, 0], [1, 1.]]), np.array([[0, 1], [1, 0.]]); e = np.array([[0, 1], [-1, 0.]])
p, q, x, y = sp.symbols('p q x y', real=True); H = sp.Matrix([[p, x+sp.I*y], [x-sp.I*y, q]]); eq = []
for m in ([[1, 1], [0, 1]], [[1, 0], [1, 1]]): eq += list((sp.Matrix(m).T*H*sp.Matrix(m)-H).expand())
S = H.subs(sp.solve([f for c in eq for f in (sp.re(c), sp.im(c))], (p, q, x, y), dict=True)[0]); print('(1)', S.tolist(), S.eigenvals())
def run(w, K=None):
    W = np.eye(2); out = [W]
    for c in w: W = {'L': L, 'R': R, 'X': X}[c]@W; out.append(W)
    return out, sum(V.T@(np.eye(2) if K is None else K)@V for V in out)
def half(G): u, v = np.linalg.eigh(G); return v@np.diag(u**-.5)@v.T
rng = np.random.default_rng(3)
def three(w, Y):
    Vs, G = run(w); n = len(Vs); T = np.zeros((3, 3)); A = np.zeros((3, 3)); A[:2, :2] = half(G); A[2, 2] = n**-.5
    for V in Vs: B = np.eye(3); B[:2, :2] = V; T += B.T@Y@B
    return np.round(np.linalg.svd(A@T@A)[1], 4)
print('(2) Y = 1:', three('LRLLRLR', np.eye(3)), three('LLRRRL', np.eye(3)), ' random:', three('LRLLRLR', rng.normal(size=(3, 3))/1.7), three('LRLLRLR'*3, rng.normal(size=(3, 3))/1.7))
worst = 0; n = 0
for N in range(1, 10):
    for w in product('LRX', repeat=N):
        Vs, G = run(w); a = np.cumsum([0]+[c != 'X' for c in w]); r = (N+1)/np.sqrt(np.linalg.det(G)); worst = max(worst, r*np.sqrt(1+a.var())); n += 1
print('(3) words with exchanges:', n, ' largest r*sqrt(1+Var n):', round(worst, 12))
N = 20; b = np.sqrt(12/(N*N+2*N+12))
for K in ((1, 1), (.3, 3.3), (.1, 10)):
    G = run('L'*N, np.diag(K))[1]; s = np.linalg.svd(half(G)@((N+1)*e)@half(G))[1]; print('(4) records cost', K, ' pair', np.round(s, 4), ' the draft\'s bound', round(b, 4))
for w2 in ('LRLLRLR', 'LRLLRRL', 'LRLLRLL'):
    s = np.linalg.svd(half(run('LRLLRLR')[1])@(8*e)@half(run(w2)[1]))[1]; print('(5) LRLLRLR with', w2, ' ratio of the pair', round(s[0]/s[1], 3))
