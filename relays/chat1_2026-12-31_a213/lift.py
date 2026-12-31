# E2, E3, E4: the lift of a fold carried round a way of the history. Turnings by matrices, half spins by gammas; nothing put in by hand but the path
import numpy as np
from functools import reduce
from scipy.linalg import expm
sx, sy, sz, I2 = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex), np.eye(2, dtype=complex); kr = lambda *a: reduce(np.kron, a)
def gammas(n):
    m = (n+1)//2; G = [g for k in range(m) for g in (kr(*([sz]*k+[sx]+[I2]*(m-1-k))), kr(*([sz]*k+[sy]+[I2]*(m-1-k))))]; return G[:n]
def carry(q, odd, k=3, steps=400, seed=0):
    n = k+q; G = gammas(n); rng = np.random.default_rng(seed); one = np.eye(len(G[0]))
    lift = reduce(np.matmul, [G[k+j] for j in range(q)])                    # a lift of the fold: the product of the q directions across
    # frames carried round: a path in the turnings of k + q from nothing to (-1 on one of K, -1 on one across) if odd, or to (-1 on two of K) if even
    i, j = (k-1, k) if odd else (0, 1); A = np.zeros((n, n)); A[i, j], A[j, i] = np.pi, -np.pi; S = np.pi/2*G[i]@G[j]
    R1, U1 = expm(A), expm(S); assert all(np.allclose(np.linalg.inv(U1)@G[a]@U1, sum(R1[a, b]*G[b] for b in range(n))) or np.allclose(U1@G[a]@np.linalg.inv(U1), sum(R1[a, b]*G[b] for b in range(n))) for a in range(n))
    F = np.diag([1.]*k+[-1.]*q); assert np.allclose(R1@F, F@R1)             # at the end the frame is adapted again
    back = U1@lift@np.linalg.inv(U1); sg = +1 if np.allclose(back, lift) else -1 if np.allclose(back, -lift) else 0
    # E3: the loop F^-1 R(t) F R(t)^-1 of turnings, its lift followed step by step: does it close?
    U = one.copy(); prev = np.eye(n)
    for s in range(1, steps+1):
        R = expm(A*s/steps); L = np.linalg.inv(F)@R@F@np.linalg.inv(R); D = L@prev.T; w = (D-D.T)/2                     # small turning
        U = expm(-sum(w[a, b]*G[a]@G[b] for a in range(n) for b in range(a+1, n))/2)@U; prev = L
    c = np.trace(U).real/len(one); return sg, round(float(c), 3), np.allclose(prev, np.eye(n))
for q in (2, 4, 6, 8):
    for odd in (True, False): print(f'q = {q}, way {"odd " if odd else "even"}: the lift comes back with sign {carry(q, odd)[0]:+d}; the turning of the sphere made of the disc and its picture closes on half spins with {carry(q, odd)[1]:+.2f}, on directions: {carry(q, odd)[2]}')
# E4: a label g beside the lift must come back as -g. One phase of fixed square: g = e^(ia), constant along the way. Two letters: g with g g = -1 fixed
print('phases with fixed square: two places apart, no path from g to -g; two letters: path', [round(float(np.abs((np.cos(a)*1j*sz+np.sin(a)*1j*sx)@(np.cos(a)*1j*sz+np.sin(a)*1j*sx)+I2).max()), 12) for a in (0, 1, 2, 3)], 'from', 'i sz', 'to', '-i sz')
