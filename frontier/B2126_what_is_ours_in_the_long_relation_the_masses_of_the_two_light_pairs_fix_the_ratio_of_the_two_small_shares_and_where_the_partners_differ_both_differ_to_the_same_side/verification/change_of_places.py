"""B2126, section 5: matter as lines 1, 9, 10 and 11 have it: a spin in four dimensions (two of one hand), the history's space spin, the history's own spin beside, a direction; own spin and direction together are the label, 1/2 + 3/2.
The terms with matter twice and what gives mass once, no difference: how many are there if two change places with a minus, and which labels do they join?
Three cases for the law's turns: space and label each by itself, with the direction of what gives mass one of the label; or only both together.   python3 change_of_places.py"""
import itertools
import numpy as np
e = np.zeros((3, 3, 3))
for i, j, k in itertools.permutations(range(3)): e[i, j, k] = np.linalg.det(np.eye(3)[[i, j, k]])
SP = [np.array(m, complex) / 2 for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]; VE = [-1j * e[a] for a in range(3)]; I2, I3 = np.eye(2), np.eye(3)
def kron(*x):
    r = np.eye(1)
    for m in x: r = np.kron(r, m)
    return r
# one matter field, without the four dimensions and the letters: space spin (2) x own spin (2) x direction (3)
SPACE = [kron(s, I2, I3) for s in SP]; LAB = [kron(I2, s, I3) + kron(I2, I2, v) for s, v in zip(SP, VE)]; n = 12; ONE = np.eye(n)
C = sum(m @ m for m in LAB); w, U = np.linalg.eigh(C); half = U[:, abs(w - .75) < 1e-9]; three = U[:, abs(w - 3.75) < 1e-9]; P = {"1/2": half @ half.conj().T, "3/2": three @ three.conj().T}


assert half.shape[1] == 4 and three.shape[1] == 8          # space spin times 2, times 4


def terms(gens, letters=+1):
    """tensors T[A, B, k] with the turns `gens` (each a pair: on matter, on what gives mass) that are kept if two change places. The two spins of four dimensions, one hand, are joined with a minus; the letters with `letters`;
    matter anticommutes, so all together has to be a minus: T[A, B] = letters * T[B, A]"""
    rows = [kron(m, ONE, I3) + kron(ONE, m, I3) + kron(ONE, ONE, k) for m, k in gens]; big = np.vstack(rows)
    swap = np.zeros((n * n, n * n))
    for a in range(n):
        for b in range(n): swap[a * n + b, b * n + a] = 1
    G = big.conj().T @ big + (lambda Q: Q.conj().T @ Q)(np.eye(3 * n * n) - letters * np.kron(swap, I3)); v, V = np.linalg.eigh(G); N = V[:, v < 1e-9]
    joins = {}
    for x, y in (("1/2", "1/2"), ("3/2", "3/2"), ("1/2", "3/2")):
        Q = kron(P[x], P[y], I3); joins[x + " with " + y] = int(np.linalg.matrix_rank(Q @ N, tol=1e-8)) if N.size else 0
    return N.shape[1], joins


NOT = [np.zeros((3, 3))] * 3
if __name__ == "__main__":
    each = [(s, z) for s, z in zip(SPACE, NOT)] + list(zip(LAB, VE)); both = [(s + l, v) for s, l, v in zip(SPACE, LAB, VE)]
    for name, g in (("space and label each by itself", each), ("only both together", both)):
        for sgn, what in ((1, "the letters alike (what gives mass does not count)"), (-1, "the letters with a minus")): print("%s; %s: %d term(s); %s" % (name, what, *terms(g, sgn)))
