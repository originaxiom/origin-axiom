"""B2126: main's own count for sm3's M98. Matter at a place of an evenly curved history: space spin 1/2 with own spin 1/2 and a direction, twelve parts. How many motions with one difference are there if only the turn of all
together is heard; which spins do the differences of the three sorts of light waves have; and how much does a law, any mixture of the motions, ask of each?      python3 any_motion.py"""
import itertools
import numpy as np
rng = np.random.default_rng(98); SP = [np.array(m, complex) / 2 for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]; e = np.zeros((3, 3, 3))
for p in itertools.permutations(range(3)): e[p] = np.linalg.det(np.eye(3)[list(p)])
VE = [-1j * e[a] for a in range(3)]; I = np.eye
def kr(*a):
    r = np.eye(1)
    for m in a: r = np.kron(r, m)
    return r
def null(M, t=1e-9): w, V = np.linalg.eigh(M.conj().T @ M); return V[:, w < t]
def two(j, d): return [kr(j[a], I(d)) for a in range(3)]
M12 = [kr(s, I(6)) + kr(I(2), s, I(3)) + kr(I(4), v) for s, v in zip(SP, VE)]
def joint(A, B): return [np.kron(a, I(len(b))) + np.kron(I(len(a)), b) for a, b in zip(A, B)]
def between(A, B): return null(np.vstack([np.kron(b, I(len(a))) - np.kron(I(len(b)), a.T) for a, b in zip(A, B)]))          # maps from A to B that all turns leave alone, as vectors
D = joint(VE, M12); T = between(D, M12); laws = [T[:, k].reshape(12, 36) for k in range(T.shape[1])]
def spin(j):                                                      # by ladder, j = 0, 1, 2, 3
    d = 2 * j + 1; m = np.arange(j, -j - 1, -1); up = np.zeros((d, d), complex)
    for k in range(d - 1): up[k, k + 1] = np.sqrt(j * (j + 1) - m[k + 1] * (m[k + 1] + 1))
    return [(up + up.conj().T) / 2, (up - up.conj().T) / 2j, np.diag(m).astype(complex)]
if __name__ == "__main__":
    print("motions of matter with one difference, all turned together: %d" % len(laws))
    for name, j, left in (("the size", 0, None), ("the step", 1, 2), ("a bending", 2, 3)):       # what is left of the differences: closed and without divergence, so only the largest spin
        shapes = between(spin(j), M12); k = shapes.shape[1]
        if left is None: print("%s: %d shape(s), no differences, so no law asks anything" % (name, k)); continue
        up = between(spin(left), joint(VE, spin(j))); assert up.shape[1] == 1; U = up[:, 0].reshape(3 * (2 * j + 1), 2 * left + 1); worst = set()
        for _ in range(200):
            c = rng.normal(size=len(laws)) + 1j * rng.normal(size=len(laws)); law = sum(x * l for x, l in zip(c, laws)); rows = np.array([(law @ np.kron(I(3), shapes[:, s].reshape(12, 2 * j + 1)) @ U).ravel() for s in range(k)]); worst.add(int(np.linalg.matrix_rank(rows, tol=1e-9)))
        print("%s: %d shape(s), its differences have spin %d, and any law asks %s thing(s) of them: light in %s way(s)" % (name, k, left, sorted(worst), sorted(k - w for w in worst)))
