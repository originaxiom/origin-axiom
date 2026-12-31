# check.py, point 2, took a C that is not one but a mixture (seven directions on half spins of twice the least size leave C open). Here the least size, eight.
import numpy as np
from functools import reduce
sx, sy, sz, I2 = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex), np.eye(2, dtype=complex); kr = lambda *a: reduce(np.kron, a)
G = [g for k in range(3) for g in (kr(*([sz]*k+[sx]+[I2]*(2-k))), kr(*([sz]*k+[sy]+[I2]*(2-k))))]+[kr(sz, sz, sz)]; one = np.eye(8)
assert all(np.allclose(G[a]@G[b]+G[b]@G[a], 2*(a == b)*one) for a in range(7) for b in range(7))
for s in (1, -1):
    M = np.vstack([np.kron(s*g, np.eye(8))-np.kron(np.eye(8), np.conj(g).T) for g in G]); u, sv, vh = np.linalg.svd(M)      # s G C = C conj(G), C as rows
    if sv[-1] > 1e-9: print('sign', s, ': no C'); continue
    C = vh[-1].conj().reshape(8, 8); C = C/np.sqrt(abs((C@np.conj(C).T)[0, 0])); assert all(np.allclose(s*g@C, C@np.conj(g)) for g in G) and sv[-2] > 1e-9
    w = reduce(np.matmul, G[3:7]); L = lambda a: w@C*np.exp(1j*a)              # psi -> w C conj(psi) e^(ia)
    for a in (0, 1, 2, np.pi): Q = L(a)@np.conj(L(a)); print('sign', s, 'phase', round(a, 2), ': done twice', '+1' if np.allclose(Q, one) else '-1' if np.allclose(Q, -one) else '?')
    print('   as a map of the directions it is the fold:', all(np.allclose(L(0)@np.conj(g)@np.linalg.inv(L(0)), (1 if k < 3 else -1)*s*g) for k, g in enumerate(G)), '; at phase pi it is minus itself:', np.allclose(L(np.pi), -L(0)))
