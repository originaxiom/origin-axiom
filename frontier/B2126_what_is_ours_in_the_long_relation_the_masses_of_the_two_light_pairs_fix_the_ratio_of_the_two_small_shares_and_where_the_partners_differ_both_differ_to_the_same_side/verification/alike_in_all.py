"""B2126, section 5: main's own count for M157. If the law is alike in all seven directions, how many terms are there with matter twice and what gives mass once, and how many motions of matter along the history?
Matter: the one spin of seven directions (8 parts) times a label that these turns do not touch, 1/2 + 3/2 (6). By matrices for the 21 turns; beside it only the history's own turn, both together.      python3 alike_in_all.py"""
import itertools
import numpy as np
X, Y, Z, E = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex), np.eye(2)
def kr(*a):
    r = np.eye(1)
    for m in a: r = np.kron(r, m)
    return r
G = [kr(X, E, E), kr(Y, E, E), kr(Z, X, E), kr(Z, Y, E), kr(Z, Z, X), kr(Z, Z, Y), kr(Z, Z, Z)]            # seven, that anticommute; 0..3 for the four directions, 4..6 for the history
S7 = {(m, n): G[m] @ G[n] / 2j for m, n in itertools.combinations(range(7), 2)}
def null(M, tol=1e-9): w, V = np.linalg.eigh(M.conj().T @ M); return V[:, w < tol]
def kept(gens):
    """how many matrices B on 8 parts have g^T B + B g = 0 for all g, alike and with a minus under a change of places"""
    n = 8; N = null(np.vstack([np.kron(g.T, np.eye(n)) + np.kron(np.eye(n), g.T) for g in gens])); sw = np.zeros((n * n, n * n))
    for a in range(n):
        for b in range(n): sw[a * n + b, b * n + a] = 1
    P = N.conj().T @ sw @ N; t = np.trace(P).real; d = N.shape[1]; return round((d + t) / 2), round((d - t) / 2)
if __name__ == "__main__":
    space = list(S7.values()); like, minus = kept(space)
    e = lambda j: range(2 * j, -1, -4); a = lambda j: range(2 * j - 2, -1, -4); mix = [2, 4]                     # twice the spins of label with label
    lab_alike, lab_minus = [*e(1), *e(3), *mix], [*a(1), *a(3), *mix]
    print("all seven alike: the spin joined to nothing: %d alike, %d with a minus" % (like, minus))
    print("  so with the letters alike and matter anticommuting the label has a minus, and is joined with what gives mass (one direction of the label): %d term(s)" % (like * lab_minus.count(2) + minus * lab_alike.count(2)))
    # what the 21 leave alone if the turns of space-time do nothing: the smallest set that holds them and is kept by all
    st = [S7[k] for k in S7 if k[1] < 4]; span = [m.ravel() for m in st]
    while True:
        r = np.linalg.matrix_rank(np.array(span), tol=1e-9); new = [(g @ s.reshape(8, 8) - s.reshape(8, 8) @ g).ravel() for g in space for s in span]; q = np.linalg.qr(np.array(span + new).T)[0]; R = np.linalg.matrix_rank(np.array(span + new), tol=1e-9)
        u, sv, _ = np.linalg.svd(np.array(span + new).T, full_matrices=False); span = list(u[:, :R].T)
        if R == r: break
    print("a thing on which the six turns of space-time do nothing: the turns that then do nothing are %d of 21" % R)
