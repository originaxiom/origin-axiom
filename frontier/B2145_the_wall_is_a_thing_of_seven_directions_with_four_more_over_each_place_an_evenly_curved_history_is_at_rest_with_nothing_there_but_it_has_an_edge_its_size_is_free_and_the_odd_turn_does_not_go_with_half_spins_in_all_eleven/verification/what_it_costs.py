"""B2145, sections 2 to 4: the edge, the pull, how many letters, and whether an odd history may stand there.  Exact by hand, tried by number.  No data."""
import itertools
import mpmath as mp, numpy as np
mp.mp.dps = 30
# 1. the edge: how far is it along one of the four, and what does the history's own size do on the way?  rod along the four: 2 (1 - r)^(-1/6), r = s^2; the history's rods: sqrt 3 (1 - r)^(1/3)
print('1. way from the history to the edge, in the history\'s own unit (curving -1 at rods of length one, so sqrt 3 here):', mp.nstr(mp.quad(lambda s: 2 * (1 - s * s)**(-mp.mpf(1) / 6), [0, 1]) / mp.sqrt(3), 8), '; the history\'s rods there:', mp.nstr(mp.sqrt(3) * (1 - mp.mpf(1)**2)**(mp.mpf(1) / 3), 3))
# 2. the size is free: g -> c g keeps Ricci = 0.  Nothing to compute.
# 3. five adds at one place: y -> y u with u of order five, from the other side, keeps the shape; so do all orders N
def q(a, b): return np.array([a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3], a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2], a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1], a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0]])
rs = np.random.default_rng(1); ok = True
for N in (2, 3, 5, 7):
    u = np.array([np.cos(2*np.pi/N), np.sin(2*np.pi/N), 0, 0])
    for _ in range(20):
        A, y, d = rs.normal(size=(3, 4)); A[0] = 0; ok &= np.isclose(np.sum((d + q(A, y))**2), np.sum((q(d, u) + q(A, q(y, u)))**2))
print('3. turning the four from the other side by a N-th part of a round keeps the shape, N = 2, 3, 5, 7:', ok, '(so five is no better than any other)')
# 4. an odd history: the turn takes all three directions of the history to their opposite at a special point.  On what has half a spin in all eleven, what is the turn done twice?
s0, s1, s2, s3 = np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]); k = lambda *m: __import__('functools').reduce(np.kron, m)
G = []
for i in range(5):
    for s in (s1, s2): G.append(k(*([s3] * i + [s] + [s0] * (4 - i))))
G.append(k(s3, s3, s3, s3, s3)); assert all(np.allclose(G[a] @ G[b] + G[b] @ G[a], 2 * (a == b) * np.eye(32)) for a in range(11) for b in range(11))
one = np.eye(32)
for name, plus in (('mirrors that done twice are nothing (as the books want it for eleven)', 1), ('mirrors that done twice are a minus', 1j)):
    print('4.', name, ': three mirrors done twice give', {p: int(round((np.linalg.multi_dot([plus * G[a] for a in range(p)] * 2) if p > 1 else plus * G[0] @ (plus * G[0]))[0, 0].real)) for p in (1, 2, 3, 4, 5, 6, 7)}, '(by how many directions are turned over)')
