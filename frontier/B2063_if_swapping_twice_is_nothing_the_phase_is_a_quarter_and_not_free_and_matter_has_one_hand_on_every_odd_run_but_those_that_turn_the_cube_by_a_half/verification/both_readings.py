"""The SM seat's page TOGETHER (harvest row 2189), its three exact statements by main's own few lines. No data.
1. On the functions of a count modulo 5 the adds and the swap act by matrices of determinant one, so all three lie in SU(5), and the count's own sign j -> -j, +1 on three and -1 on two, commutes with them: a field of the gauge group that can be turned on and off, and a split of type 3 + 2 that nobody has to put in.
2. Where the swap exchanges the space with its conjugate, a turning run has blocks off the diagonal only: T and -T have the same angles, and every hand cancels.
3. The quarter turn with a hypercharge field phi, the cube unturned: one hand on all five exactly for |phi| < 1/24."""
from fractions import Fraction as Q
import numpy as np
z = np.exp(2j*np.pi/5); L = np.diag([z**(3*j*j % 5) for j in range(5)])                                    # j j / 2, 1/2 = 3 modulo 5
F = np.array([[z**(j*k % 5) for k in range(5)] for j in range(5)]) / np.sqrt(5); R = F @ L.conj() @ F.conj().T   # the other add, by the Fourier transform
def solve(L, R):                                                      # V L = R V, V R = L V
    M = np.vstack([np.kron(np.eye(5), R) - np.kron(L.T, np.eye(5)), np.kron(np.eye(5), L) - np.kron(R.T, np.eye(5))]); _, s, v = np.linalg.svd(M); return [w.conj().reshape(5, 5, order='F') for w in v[s < 1e-9]]
P = np.array([[1.0 if (j + k) % 5 == 0 else 0 for k in range(5)] for j in range(5)]); sols = solve(L, R); print('1. swaps on the five: a space of %d' % len(sols), end='; ')
B = [np.linalg.eigh(P)[1][:, 2:], np.linalg.eigh(P)[1][:, :2]]; V0 = sum(np.linalg.norm(m) * 0 + m * c for m, c in zip(sols, (0.7, 0.31)[:len(sols)])); parts = []
for b in B:
    m = b.conj().T @ V0 @ b; m = m / np.sqrt(np.trace(m @ m) / len(m)); parts.append(b @ m @ b.conj().T)
best = [s*parts[0] + t*parts[1] for s in (1, -1) for t in (1, -1) if abs(np.linalg.det(s*parts[0] + t*parts[1]) - 1) < 1e-9]
V = best[0]; ok = lambda x, y: np.allclose(x, y, atol=1e-9)
print('V L = R V, V R = L V, V V = 1:', ok(V @ L, R @ V) and ok(V @ R, L @ V) and ok(V @ V, np.eye(5)), '; determinants of L, R, V:', np.round([np.linalg.det(x) for x in (L, R, V)], 9).real.tolist(), '; the sign j -> -j: +1 on %d, -1 on %d, determinant %d, commutes with all three: %s' % (round((5 + np.trace(P)) / 2), round((5 - np.trace(P)) / 2), round(np.linalg.det(P)), all(ok(P @ x, x @ P) for x in (L, R, V))))
rng = np.random.default_rng(4); worst = 0
for _ in range(400):
    n = 3; q = lambda: np.linalg.qr(rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)))[0]; T = np.block([[np.zeros((n, n)), q()], [q(), np.zeros((n, n))]]); worst = max(worst, abs(np.sum(np.sign(np.angle(np.linalg.eigvals(T))))))
print('2. blocks off the diagonal only, 400 random fields: the largest net hand is %d' % worst)
sg = lambda x: 0 if x % 1 in (0, Q(1, 2)) else 1 if x % 1 < Q(1, 2) else -1; good = [k for k in range(-720, 721) if all(sg(Q(1, 4) + y*Q(k, 1440)) == 1 for y in (1, -4, 2, 6, -3, 0))]; print('3. one hand on Q, u, d, e, L and the neutral state for phi = k / 1440, k from %d to %d (1/24 is 60 / 1440)' % (good[0], good[-1]), '; no gap inside:', len(good) == good[-1] - good[0] + 1)
# chat1's second half (A154): which phase through hypercharge and B - L keeps one consistent set on every odd repetition
S16 = {'Q': (1, 1), 'u': (-4, -1), 'd': (2, -1), 'e': (6, 3), 'L': (-3, -3), 'nu': (0, 3)}      # (6Y, 3(B - L)) of the left-handed states
hits = set()
for m in range(1, 49):
    for a in range(m):
        for b in range(m):
            x, y = Q(a, m), Q(b, m); good = True
            for n in (1, 3, 5, 7, 9, 11, 13, 15, 25, 27, 45, 47):
                h = {sg(n*(q*x + p*y)) for k, (q, p) in S16.items() if k != 'nu'}
                if len(h) != 1 or 0 in h: good = False; break
            if good: hits.add(tuple((q*x + p*y) % 1 for q, p in S16.values()))
print('4. phases through hypercharge and B - L, orders to 48, that keep Q, u, d, e, L one set on every odd repetition: the angles of the sixteen are', sorted({tuple(map(str, h)) for h in hits}))
