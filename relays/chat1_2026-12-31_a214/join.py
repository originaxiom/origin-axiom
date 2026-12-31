import numpy as np, itertools
from functools import reduce
sx, sy, sz, I2 = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex), np.eye(2, dtype=complex); kr = lambda *a: reduce(np.kron, a)
G = [g for k in range(4) for g in (kr(*([sz]*k+[sx]+[I2]*(3-k))), kr(*([sz]*k+[sy]+[I2]*(3-k))))][:7]; one = np.eye(16)     # mirrors done twice +1
N = 5; a = 2*np.pi/N; rot = lambda t: np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
def blk(*m): n = sum(len(x) for x in m); M = np.zeros((n, n)); i = 0; [M.__setitem__((slice(j, j+len(x)), slice(j, j+len(x))), x) for x, j in zip(m, np.cumsum([0]+[len(x) for x in m])[:-1])]; return M
g = blk(np.eye(3), rot(a), rot(-a)); r2 = lambda p, q, t: np.cos(t/2)*one-np.sin(t/2)*G[p]@G[q]; gh = r2(3, 4, a)@r2(5, 6, -a)
assert np.allclose(np.linalg.matrix_power(gh, N), one)
for name, d, mir in (('A, two in one plane', [-1, -1, 1, 1], (0, 1, 2, 3, 4)), ('B, one in each plane', [1, -1, 1, -1], (0, 1, 2, 4, 6))):
    T = np.diag([-1.]*3+[float(v) for v in d]); Th = reduce(np.matmul, [G[i] for i in mir])
    con = np.allclose(T@g@T.T, g); inv = np.allclose(T@g@T.T, g.T)
    lift = np.allclose(Th@gh@np.linalg.inv(Th), gh if con else np.linalg.inv(gh))
    els = [np.linalg.matrix_power(g, j) for j in range(N)]+[T@np.linalg.matrix_power(g, j) for j in range(N)]; fix = [int(round(7-np.linalg.matrix_rank(e-np.eye(7), tol=1e-8))) for e in els]
    allfix = 7-np.linalg.matrix_rank(np.vstack([T-np.eye(7), g-np.eye(7)]), tol=1e-8)
    sq = [np.allclose((Th@np.linalg.matrix_power(gh, j))@(Th@np.linalg.matrix_power(gh, j)), one) for j in range(N)]
    act = 1 if con else -1                                     # on the N classes of the edge (the letters' count by N)
    print(f'E2/E3 {name}: N turns', 'kept' if con else 'turned round' if inv else '?', '; on half spins the same:', lift, '; T done twice nothing:', np.allclose(Th@Th, one), '; T g^j done twice nothing:', sq)
    print(f'   letters, the form of three being odd: {"as they are" if -act == 1 else "come back as their opposites"}; directions left alone by g^j', fix[1:N], 'by T g^j', fix[N:], '; by all together:', allfix)
    # E1: the turn on (spin of the three) x (half spins across): r is the part across, on the half that hears the N turns not
    P = (one+G[3]@G[4]@G[5]@G[6])/2; Pm = one-P; hears = [np.allclose((gh-one)@Q, 0) for Q in (P, Pm)]; Q = P if hears[0] else Pm
    M3 = G[0]@G[1]@G[2]; r = reduce(np.matmul, [G[i] for i in mir[3:]]); print('   E1 trace of the turn on what lives at the fold:', np.round(np.trace(Th@Q), 12), '; r done twice:', '-1' if np.allclose(r@r, -one) else '+1', '; it keeps that half:', np.allclose(Th@Q, Q@Th))
# what is left of the force if the letters come back as their opposites: X -> -X^T on su(5), and in general the least that any such turn leaves
n = 5; B = [np.array([[1. if (i, j) == (p, q) else 0 for j in range(n)] for i in range(n)]) for p in range(n) for q in range(n)]
A = np.array([(-b.T).flatten() for b in B]); print('E2 of the 24, left with the letters turned to opposites:', int(sum(np.isclose(np.linalg.eigvals(A), 1))), '; (five letters: turns J with J J^* = one only, so always the turnings of five directions)')
# E4: the run P = add add add exchange, three times; which phases of the two records does it keep?
L, F = np.array([[1, 1], [0, 1]]), np.array([[0, 1], [1, 0]]); P = L@L@L@F; R = P@P@P; print('E4 P =', P.tolist(), 'trace', np.trace(P), 'det', round(np.linalg.det(P)), '; run: trace', np.trace(R), 'det', round(np.linalg.det(R)))
v = [(x, y) for x in range(3) for y in range(3)]; kept = lambda M, s: [w for w in v if tuple((np.array(w)@M) % 3) == tuple((s*np.array(w)) % 3)]
print('   cube roots kept by the run as they are:', kept(R, 1), '; turned to their opposites:', kept(R, -1), '; by P:', kept(P, 1), kept(P, -1))
# E6: SU(5) sums of cubes: ten and five-bar
print('E6 sum of cubes: ten', n-4, ', five-bar -1: a whole family asks nothing and is not asked for')
