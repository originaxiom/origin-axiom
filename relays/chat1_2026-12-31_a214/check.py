# A214, after the cold reading: its main points made again by a program of my own. Written and pushed before its run.
# eleven directions: 0 time, 1 2 3 ours (x), 4 5 6 the history (y), 7 8 and 9 10 the two planes across (u). Mirrors done twice +1 on half spins (32 parts)
import numpy as np, itertools
from functools import reduce
sx, sy, sz, I2 = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex), np.eye(2, dtype=complex); kr = lambda *a: reduce(np.kron, a)
E = [g for k in range(5) for g in (kr(*([sz]*k+[sx]+[I2]*(4-k))), kr(*([sz]*k+[sy]+[I2]*(4-k))))]+[kr(sz, sz, sz, sz, sz)]; one = np.eye(32)      # eleven that anticommute, each squares to 1
G = [E[10]*1j]+E[:10]                                       # time squares to -1
pr = lambda s: reduce(np.matmul, [G[i] for i in s]); inv = np.linalg.inv
hand = 1j*G[0]@G[1]@G[2]@G[3]; assert np.allclose(hand@hand, one) or np.allclose(hand@hand, -one)
if np.allclose(hand@hand, -one): hand = 1j*hand
N = 5; r = lambda p, q, t: np.cos(t/2)*one-np.sin(t/2)*G[p]@G[q]; g = r(7, 8, 2*np.pi/N)@r(9, 10, -2*np.pi/N); assert np.allclose(np.linalg.matrix_power(g, N), one)
Q = sum(np.linalg.matrix_power(g, j) for j in range(N))/N   # what lives at the fold: left alone by the N turns
turns = {'three mirrors (control)': (4, 5, 6), 'A': (4, 5, 6, 7, 8), 'B': (4, 5, 6, 8, 10), 'seven': (4, 5, 6, 7, 8, 9, 10)}
for k, s in turns.items(): T = pr(s); print(f'R2 {k}: twice', '+1' if np.allclose(T@T, one) else '-1', '; trace at the fold', np.round(np.trace(T@Q), 8), '; with the hand of our four', np.round(np.trace(hand@T@Q), 8))
# R1: plain mirrors in these axes, x3 among them, even in number (the form of three stays), that go with the N turns, with T on half spins sign and all, and leave the letters
for k in ('A', 'B'):
    T = pr(turns[k]); n = []
    for m in range(1, 9):
        for s in itertools.combinations(range(4, 11), m-1):
            if (len(s)+1) % 2: continue
            M = pr((3,)+s); a, b = len({7, 8} & set(s)), len({9, 10} & set(s))
            if a % 2 or b % 2: continue                     # whole planes only: goes with the N turns, letters as they are
            if np.allclose(M@g, g@M) and np.allclose(M@T, T@M) and np.allclose(M@hand, -hand@M): n.append(s)
    print(f'R1 {k}: motions that turn one of our three over, keep the point, T with its sign, the N turns and the letters, and exchange left and right: {len(n)}; the least:', [tuple({4: "y1", 5: "y2", 6: "y3", 7: "u1", 8: "u2", 9: "u3", 10: "u4"}[i] for i in s) for s in n[:3]])
    M = pr((3, 4)); print('   x3 with y1 alone goes with T', 'with its sign' if np.allclose(M@T, T@M) else 'but for a sign')
    P = Q@(one+T)/2; w = [np.trace(P@(one+e*hand)/2).real for e in (1, -1)]; print('   half spins left alone by all: ', round(np.trace(P).real, 6), ', of the two hands', np.round(w, 6), '; P is a projector:', np.allclose(P@P, P))
# R6: what a turn t of the force with t t = 1 leaves of the 24
print('R6 left of the 24 by a turn done twice nothing on the letters:', {k: k*k+(5-k)**2-1 for k in range(3)})
