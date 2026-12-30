"""M188, 3 and 4: the turn's sign on the joint of two alike hands; the least runs that keep three signs and a cube root and are not three times the same.   python3 the_least.py"""
import itertools
import numpy as np
import nine_phases as N
s = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]; I2 = np.eye(2); k = np.kron
g4 = [1j * k(s[0], I2), k(s[1], s[0]), k(s[1], s[1]), k(s[1], s[2])]; g5 = k(s[2], I2); G = [k(g, I2) for g in g4] + [k(g5, a) for a in s]; T = 1j * G[4] @ G[5] @ G[6]
C = None
for w in itertools.product(range(4), repeat=3):
    t = k(k([I2, *s][w[0]], [I2, *s][w[1]]), [I2, *s][w[2]])
    for q in (1, -1):
        if all(np.allclose(t @ g @ np.linalg.inv(t), q * g.T) for g in G): C = t
low = lambda M: np.allclose(T.T @ M @ T, M); print("1. the turn done twice is one:", np.allclose(T @ T, np.eye(8)), "| the joint of two of matter's fields (like hand with like) keeps its sign under it:", low(C), "| the plain weight (hand with other hand) changes it:", np.allclose(T.conj().T @ G[0] @ T, -G[0]) or np.allclose(T.conj().T @ (G[0]) @ T, G[0]) and "no")
def rows(ks): return "".join("a" * n + "e" for n in ks)
A = lambda n: np.array([[1, n], [0, 1]]); E = np.array([[0, 1], [1, 0]])
found = []
for m in (1, 3, 5):
    top = {1: 40, 3: 15, 5: 9}[m]
    for ks in itertools.product(range(1, top + 1), repeat=m):
        if min(ks[i:] + ks[:i] for i in range(m)) != ks: continue
        M = np.eye(2, dtype=int)
        for n in ks: M = M @ A(n) @ E
        if ((M - np.eye(2, dtype=int)) % 2).any() or np.trace(M) % 3: continue
        found.append((int(np.trace(M)), ks))
found.sort(); print("2. runs that keep the three signs and a cube root, by their trace:", found[:14])
for t, ks in found[:9]:
    W = N.run(rows(ks)); six = [pow(N.g, j, N.PR) for j in range(6)]; roots = [(x, y) for x in six[::2] for y in six[::2] if (x, y) != (1, 1) and N.kept(W, x, y)]; sg = [(N.minus, 1), (1, N.minus), (N.minus, N.minus)]
    if sum(ks) > 15: print("   rows", ks, "trace", t, ": too long to count here"); continue
    c = {N.light(W, x * u % N.PR, y * v % N.PR) for x, y in [(1, 1)] + roots for u, v in sg}; print("   rows %-18s trace %4d, a ring: %-5s roots %d, light waves of every sign with every root: %s" % (ks, t, len(ks) % 3 == 0 and ks == ks[:len(ks) // 3] * 3, len(roots), c), flush=True)
