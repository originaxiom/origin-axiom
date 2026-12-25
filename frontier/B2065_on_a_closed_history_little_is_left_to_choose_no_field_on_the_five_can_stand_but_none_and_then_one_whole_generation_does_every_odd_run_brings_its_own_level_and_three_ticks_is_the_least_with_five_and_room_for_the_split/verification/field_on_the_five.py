"""Does the moves' own action on the five go over a closing? A gauge field that goes over the closing along T T, with an axis of order n, must have T^(2n) = 1 on the five (up to what matter in the ten and the five-bar cannot tell: nothing, so exactly). Main's own matrices of SU(5) (both_readings.py); every pair (cube, level five) that an odd run can have. No data."""
import itertools
from collections import Counter
import numpy as np
z = np.exp(2j*np.pi/5); L5 = np.diag([z**(3*j*j % 5) for j in range(5)]); F = np.array([[z**(j*k % 5) for k in range(5)] for j in range(5)]) / np.sqrt(5); R5 = F @ L5.conj() @ F.conj().T; P5 = np.array([[1.0 if (j + k) % 5 == 0 else 0 for k in range(5)] for j in range(5)])
M = np.vstack([np.kron(np.eye(5), R5) - np.kron(L5.T, np.eye(5)), np.kron(np.eye(5), L5) - np.kron(R5.T, np.eye(5))]); _, s, v = np.linalg.svd(M); sols = [w.conj().reshape(5, 5, order='F') for w in v[s < 1e-9]]; V0 = 0.7*sols[0] + 0.31*sols[1]
B = [np.linalg.eigh(P5)[1][:, 2:], np.linalg.eigh(P5)[1][:, :2]]; parts = [b @ (m / np.sqrt(np.trace(m @ m) / len(m))) @ b.conj().T for b in B for m in [b.conj().T @ V0 @ b]]
V5 = next(s*parts[0] + t*parts[1] for s in (1, -1) for t in (1, -1) if abs(np.linalg.det(s*parts[0] + t*parts[1]) - 1) < 1e-9); assert np.allclose(V5 @ L5, R5 @ V5) and np.allclose(V5 @ V5, np.eye(5))
i, j = np.array([[1j, 0], [0, -1j]]), np.array([[0, 1], [-1, 0]], complex)
def lift(A, B):
    M = np.vstack([np.kron(i.T, np.eye(2)) - np.kron(np.eye(2), A), np.kron(j.T, np.eye(2)) - np.kron(np.eye(2), B)]); U = np.linalg.svd(M)[2][-1].conj().reshape(2, 2, order='F'); return U / np.sqrt(np.linalg.det(U))
uL, uP = lift(i, j @ i), lift(j, i)                                     # B2053's conventions: L: (a, b a), P: (b, a)
def order(m, top=400):
    p = m
    for k in range(1, top):
        if np.allclose(p, np.eye(len(m)), atol=1e-7): return k
        p = p @ m
tick5, tick2 = L5 @ V5, uL @ uP
print('the tick on the five: order %s; T^6 = 1 on it: %s; three ticks: T^2 = 1 on it: %s' % (order(tick5), np.allclose(np.linalg.matrix_power(tick5, 6), np.eye(5)), np.allclose(np.linalg.matrix_power(tick5, 6), np.eye(5))))
key = lambda a: tuple(np.round(np.concatenate([(np.kron(a[0], a[0].conj())).ravel().view(float), a[1].ravel().view(float)]), 5) + 0.0) + (a[2],)
st = (np.eye(2, dtype=complex), np.eye(5, dtype=complex), 0); seen = {key(st): st}; todo = [st]
while todo:
    new = []
    for a in todo:
        for g in ((uL, L5, 0), (uP, V5.astype(complex), 1)):
            b = (a[0] @ g[0], a[1] @ g[1], (a[2] + g[2]) % 2); k = key(b)
            if k not in seen: seen[k] = b; new.append(b)
    todo = new
sg = lambda x: 0 if abs(np.sin(2*np.pi*x)) < 1e-7 else int(np.sign(np.sin(2*np.pi*x))); S = lambda t, b: sg(t + b) + sg(t - b); TEN = list(itertools.combinations(range(5), 2)); N = {2: 1, 1: 3, 0: None}; tab = Counter()
for u, r, odd in seen.values():
    if not odd: continue
    c = abs(np.trace(u)); turn, n = ('none', 1) if c > 1.9 else ('a quarter', 2) if abs(c - np.sqrt(2)) < 1e-6 else ('a third', 3) if abs(c - 1) < 1e-6 else ('a half', 0); b = np.arccos(min(1, c/2)) / 2 / np.pi
    al = np.angle(np.linalg.eigvals(r)) / 2 / np.pi; h = {S(.25 + al[x] + al[y], b) for x, y in TEN} | {S(.25 - x, b) for x in al}
    tab[turn, 'closes' if n and np.allclose(np.linalg.matrix_power(r, 2*n), np.eye(5), atol=1e-6) else 'does not close', 'whole' if len(h) == 1 and 0 not in h else 'nothing' if h == {0} else 'not balanced'] += 1
print('odd pairs (cube, level five): %d' % sum(tab.values())); [print('  ', *k, v) for k, v in sorted(tab.items())]
