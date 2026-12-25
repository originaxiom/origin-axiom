"""Fields of SU(5) on the closed tick that do not commute (agy-002's M127, point 4): all five-dimensional representations of its crystal group, and which leave the matter free of anomalies. Exact up to rounding of small matrices. No data.
Irreducible ones of dimension at most five: six of one dimension (a = b = 1, T a sixth root), two of three (the directions, T = +- the ring), six of two (the undisturbed state times a phase). (At the other points of the zone the least has dimension six.)
Hands of a coefficient V: 1/2 x sum over the two special points T, T l of (dim V[1] - dim V[-1])."""
import itertools
import numpy as np
w = np.exp(2j*np.pi/6); i, j = np.array([[1j, 0], [0, -1j]]), np.array([[0, 1], [-1, 0]], complex); T0 = None
def solve(a, b, A, B):
    n = len(a); M = np.vstack([np.kron(a.T, np.eye(n)) - np.kron(np.eye(n), A), np.kron(b.T, np.eye(n)) - np.kron(np.eye(n), B)]); U = np.linalg.svd(M)[2][-1].conj().reshape(n, n, order='F'); return U / np.linalg.det(U)**(1/n)
R = {}
for k in range(6): R['1_%d' % k] = (np.eye(1), np.eye(1), np.array([[w**k]]))
T0 = solve(i, j, j @ i, i)
for k in range(6): R['2_%d' % k] = (i, j, w**k*T0)
a3, b3 = np.diag([1., -1, -1]), np.diag([-1., 1, -1]); T3 = next(M for s1, s2 in itertools.product((1, -1), repeat=2) for pi in itertools.permutations(range(3)) for M in [np.array([[1.0*(pi[c] == r) for c in range(3)] for r in range(3)]) @ np.diag([1, s1, s2])] if np.allclose(M @ a3, b3 @ a3 @ M) and np.allclose(M @ b3, a3 @ M) and np.allclose(M @ M @ M, np.eye(3)))
for k, s in enumerate((1, -1)): R['3_%d' % k] = (a3, b3, s*T3)
for n, (a, b, T) in R.items(): assert np.allclose(T @ a, b @ a @ T) and np.allclose(T @ b, a @ T) and np.allclose(np.linalg.matrix_power(T, 6), np.eye(len(a))), n
l_ = lambda a, b: a @ b @ np.linalg.inv(a) @ np.linalg.inv(b)
def hands(T1, T2): return sum(np.trace(sum(np.linalg.matrix_power(T, k) for k in (1, 3, 5))) for T in (T1, T2)).real/6                     # (1/2)(1/3) x the odd powers = 1/2 (dim[1] - dim[-1])
def wedge2(M): n = len(M); p = list(itertools.combinations(range(n), 2)); return np.array([[M[a, c]*M[b, d] - M[a, d]*M[b, c] for c, d in p] for a, b in p]).reshape(len(p), len(p))
names = list(R); dims = {n: len(R[n][0]) for n in names}; res = {}; total = 0
def sums(left, start=0):
    if left == 0: yield (); return
    for x in range(start, len(names)):
        if dims[names[x]] <= left:
            for r in sums(left - dims[names[x]], x): yield (names[x],) + r
rng = np.random.default_rng(1); Tl = {n: R[n][2] @ l_(*R[n][:2]) for n in names}
H1 = {n: round(hands(np.linalg.inv(R[n][2]), np.linalg.inv(Tl[n]))) for n in names}; H2 = {n: round(hands(wedge2(R[n][2]), wedge2(Tl[n]))) if dims[n] > 1 else 0 for n in names}; HH = {(m, n): round(hands(np.kron(R[m][2], R[n][2]), np.kron(Tl[m], Tl[n]))) for m in names for n in names}
found = []
for V in sums(5):
    d = np.prod([np.linalg.det(R[n][2]) for n in V])
    if abs(d - 1) > 1e-9: continue
    total += 1; r = len(V); dd = np.array([dims[n] for n in V], float)
    content = [(H1[n], -np.eye(r)[x]) for x, n in enumerate(V)] + [(H2[n], 2*np.eye(r)[x]) for x, n in enumerate(V)] + [(HH[V[x], V[y]], np.eye(r)[x] + np.eye(r)[y]) for x, y in itertools.combinations(range(r), 2)]
    ok = True
    for _ in range(6):
        x = rng.normal(size=r); x -= dd*(x @ dd)/(dd @ dd); ok &= abs(sum(h*(v @ x) for h, v in content)) < 1e-9 and abs(sum(h*(v @ x)**3 for h, v in content)) < 1e-9
    if ok: found.append((V, [h for h, v in content if h], r))
com = [f for f in found if all(dims[n] == 1 for n in f[0])]
print('closed tick: flat fields of SU(5), commuting or not: %d; of them commuting: %d' % (total, sum(1 for V in sums(5) if all(dims[n] == 1 for n in V) and abs(np.prod([np.linalg.det(R[n][2]) for n in V]) - 1) < 1e-9)))
print('free of anomalies for the group they leave: %d; it is no field at all: %s' % (len(found), len(found) == 1 and found[0][0] == ('1_0',)*5))
