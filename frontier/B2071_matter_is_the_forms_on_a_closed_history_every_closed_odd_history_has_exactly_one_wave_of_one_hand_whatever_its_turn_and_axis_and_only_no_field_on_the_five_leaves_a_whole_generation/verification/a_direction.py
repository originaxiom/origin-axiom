"""Forms with values in the directions of the space itself: the net number of hands, by the fixed-point formula, for every order n of the axis; and by constants on the two flat closed histories. No data.
At a special point T turns space over: minus one if there is no axis; with an axis of order n minus one along it and a turn by pi/n across it. Each odd power T^k counts trace(T^k on the directions) / 2n, at two points."""
import cmath, itertools
def net(n): return round(sum((-1 + 2*(cmath.exp(1j*cmath.pi*k/n)).real) if n > 1 else -3 for k in range(1, 2*n, 2))*2/(2*n), 9)
print('net number for an axis of order 1 to 12:', [net(n) for n in range(1, 13)])
import numpy as np
def constants(gens, orient):                                                                     # constant forms with values in the directions, kept by the point group; T acts on forms and directions by its matrix
    out = {}
    for deg in range(4):
        idx = list(itertools.combinations(range(3), deg)); wedge = lambda M: np.array([[np.linalg.det(M[np.ix_(r, c)]) if deg else 1.0 for c in idx] for r in idx]); I = np.eye(3*len(idx)); K = np.vstack([np.kron(wedge(M), M) - I for M in gens]); out[deg] = 3*len(idx) - np.linalg.matrix_rank(K, tol=1e-9)
    return out
a, b = np.diag([1., -1, -1]), np.diag([-1., 1, -1]); C = np.array([[0., 0, 1], [1, 0, 0], [0, 1, 0]])
for name, G in (('three ticks, no axis', [a, b, -np.eye(3)]), ('the tick, axis of order three', [a, b, -C])): k = constants(G, None); print('%-30s constants by degree 0, 1, 2, 3: %s; even less odd: %d' % (name, [int(k[d]) for d in range(4)], k[0] + k[2] - k[1] - k[3]))
