"""THE_THREE_U_KINDS.md: the weights of the force for a ten, a ten and a five, and for a ten, a five-bar and a five-bar, from the 24 matrices of SU(5) themselves; the sign parts them into 12 without and 12 with. No history goes in.   python3 weights.py"""
import itertools
import numpy as np
def gens():
    out = []
    for i, j in itertools.combinations(range(5), 2):
        for a in (1, 1j): M = np.zeros((5, 5), complex); M[i, j] = a / 2; M[j, i] = np.conj(a) / 2; out.append((M, (i < 3) != (j < 3)))
    for d in ([1, -1, 0, 0, 0], [1, 1, -2, 0, 0], [0, 0, 0, 1, -1], [2, 2, 2, -3, -3]): M = np.diag(np.array(d, float)).astype(complex); out.append((M / np.sqrt(2 * np.trace(M @ M).real), False))
    return out
G = gens(); assert len(G) == 24 and all(abs(np.trace(a[0] @ b[0]) - (.5 if i == j else 0)) < 1e-12 for i, a in enumerate(G) for j, b in enumerate(G)); pairs = list(itertools.combinations(range(5), 2)); ix = {p: i for i, p in enumerate(pairs)}
def ten(T):
    R = np.zeros((10, 10), complex)
    for (i, j), b in ix.items():
        for k in range(5):
            for (x, y), c in (((k, j), T[k, i]), ((i, k), T[k, j])):
                if x != y: R[ix[tuple(sorted((x, y)))], b] += c * (1 if x < y else -1)
    return R
five, bar, tens = (lambda T: T), (lambda T: -T.T), ten
def eps(p): return np.linalg.det(np.eye(5)[list(p)]) if len(set(p)) == 5 else 0.
up = np.zeros((10, 10, 5)); down = np.zeros((10, 5, 5))
for (a, b), i in ix.items():
    for (c, d), j in ix.items():
        for e in range(5): up[i, j, e] = eps((a, b, c, d, e))
    down[i, a, b] = 1; down[i, b, a] = -1
def look(V, reps, at):
    """what the force does to the invariant V: on each leg, and between each two, over V itself, at the component 'at'; without and with the sign"""
    for r, name in ((None, "all"),):
        assert max(np.abs(sum(np.moveaxis(np.tensordot(reps[k](T), V, (1, k)), 0, k) for k in range(3))).max() for T, _ in G) < 1e-12               # V is an invariant
    out = {}
    for odd in (False, True):
        act = lambda k, l: sum(np.moveaxis(np.tensordot(reps[k](T), np.moveaxis(np.tensordot(reps[l](T), V, (1, l)), 0, l), (1, k)), 0, k) for T, o in G if o == odd)[at] / V[at]
        out[odd] = dict(leg1=act(0, 0), leg2=act(1, 1), letter=act(2, 2), between=-act(0, 1), one_to_letter=-act(0, 2), two_to_letter=-act(1, 2))
    return {("with" if o else "without"): {k: round(float(v.real), 6) for k, v in d.items()} for o, d in out.items()}
Q, u, e = ix[(0, 3)], ix[(1, 2)], ix[(3, 4)]
print("Q u and the doublet (ten, ten, five):          ", look(up, (tens, tens, five), (Q, u, 4)))
print("Q d and the doublet (ten, five-bar, five-bar): ", look(down, (tens, bar, bar), (Q, 0, 3)))
print("e L and the doublet (ten, five-bar, five-bar): ", look(down, (tens, bar, bar), (e, 3, 4)))
