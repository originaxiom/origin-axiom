"""A206: light things on a list of steps. Exact where whole numbers are, else to machine accuracy."""
import numpy as np, sympy as sp
L = [[1, 1], [0, 1]]; R = [[1, 0], [1, 1]]; F = [[1, 1], [1, 0]]
def step(x):                               # two records, and the tick's direction: turned over by an exchange
    M = {'L': L, 'R': R, 'F': F}[x]; d = -1 if x == 'F' else 1
    return sp.Matrix([[M[0][0], M[0][1], 0], [M[1][0], M[1][1], 0], [0, 0, d]])
def chain(w, cost=None, closed=False):
    N = len(w); P = N if closed else N+1; C = sp.zeros(3*N, 3*P)
    for t, x in enumerate(w):
        m = 1 if cost is None else cost[t]
        C[3*t:3*t+3, 3*((t+1) % P):3*((t+1) % P)+3] += m*sp.eye(3); C[3*t:3*t+3, 3*t:3*t+3] -= m*step(x)
    return C
rng = np.random.default_rng(6)
ok = 0
for _ in range(60):
    w = ''.join(rng.choice(list('LRF'), rng.integers(1, 9))); cost = [sp.Rational(int(rng.integers(1, 9)), int(rng.integers(1, 9))) for _ in w]
    C = chain(w, cost); ok += C.shape[1]-C.rank() == 3 and C.rank() == C.shape[0]
print('C1 open lists with exactly three light things of one hand and none of the other:', ok, 'of 60')
print('C2 word, stretch, and how much of each light thing is at the first place (grows, tick, shrinks); times stretch')
for w in ('F'*4, 'F'*8, 'F'*12, 'LR'*4, 'LLRR'*3, 'LLLLR'*2, 'LF'*5):
    W = np.eye(3); G = np.eye(3)
    for x in w: W = np.array(step(x), float)@W; G += W.T@W
    s = np.abs(np.linalg.eigvals(W[:2, :2])).max(); ev = np.sort(np.linalg.eigvalsh(G[:2, :2]))[::-1]
    print(f'   {w:13s} {s:9.1f}   {ev[0]**-.5:.2e}  {G[2, 2]**-.5:.3f}  {ev[1]**-.5:.3f}    {s*ev[0]**-.5:.3f}   1/sqrt(N+1) = {(len(w)+1)**-.5:.3f}')
print('C3 closed lists: light things of the one hand, of the other')
for w in ('F', 'FF', 'FFF', 'LR', 'LF', 'LFLF', 'LLRR', 'L', 'LLL'):
    C = chain(w, closed=True); print('  ', w, C.shape[1]-C.rank(), C.shape[0]-C.rank())
