"""M138: three ticks, flat and then bent a little.  The records a, b are half turns with a slide, the turn T is x -> -x (its special points 0 and the middle of the cell, with their images).  Each of the three closed steps goes with its own sign.
Flat: they stand square to one another at the special points, for three half turns about a point go with the whole; so a term there joins none of them.  Bent (any small change of the lengths that a, b and T leave as it is, to first order): what are their products there?
python3 bent_ticks.py [--control]      (the control bends only in ways that the three half turns leave alone: all products must be nothing; exits 1)"""
import sys, itertools
import numpy as np
rng = np.random.default_rng(1381); L = np.array([1., 1.3, .8]); control = "--control" in sys.argv
diag = lambda *s: np.diag(np.array(s, float)); G = [(diag(1, 1, 1), np.zeros(3))]
A, B, T = (diag(1, -1, -1), np.array([.5, .5, 0])), (diag(-1, 1, -1), np.array([0, .5, .5])), (diag(-1, -1, -1), np.zeros(3))
mul = lambda g, h: (g[0] @ h[0], (g[0] @ h[1] + g[1]) % 1)
def close(gens):
    out = [(np.eye(3), np.zeros(3))]; todo = list(out)
    while todo:
        x = todo.pop()
        for g in gens:
            y = mul(g, x)
            if not any(np.allclose(y[0], z[0]) and np.allclose((y[1] - z[1] + .25) % 1, .25) for z in out): out.append(y); todo.append(y)
    return out
G = close([A, B, T]); assert len(G) == 8                                                      # eight motions, up to whole steps
half = close([A, B, T] + [(diag(*s), np.zeros(3)) for s in ((1, -1, -1), (-1, 1, -1), (-1, -1, 1))]); K = [np.array(k) for k in itertools.product(range(-3, 4), repeat=3) if any(k)]
def bend():
    """a random change of the metric, as waves on the cell, laid over all images under the group"""
    F = {}
    for k in K:
        if tuple(-k) in F: F[tuple(k)] = F[tuple(-k)].conj(); continue
        M = (rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))) / (1 + k @ k) ** 1.5; F[tuple(k)] = (M + M.T) / 2
    use = half if control else G; S = {tuple(k): np.zeros((3, 3), complex) for k in K}
    for R, t in use:                                                                          # h(x) -> R^t h(R x + t) R
        for k in K: S[tuple((R.T @ k).astype(int))] += R.T @ F[tuple(k)] @ R * np.exp(2j * np.pi * k @ t) / len(use)
    n = np.sqrt(sum((np.abs(v) ** 2).sum() for v in S.values())); return {k: v / n for k, v in S.items()}
def products(h, p):
    """first order of the products of the three closed steps at p; the steps are dx_i + d phi_i, lengths L"""
    out = np.zeros((3, 3)); q = {k: 2j * np.pi * np.array(k) / L for k in h}
    phi = {k: np.array([(q[k] @ (v[:, i] - .5 * np.trace(v) * np.eye(3)[:, i])) / (q[k] @ q[k]) for i in range(3)]) for k, v in h.items()}
    for k, v in h.items(): e = np.exp(2j * np.pi * np.array(k) @ p); out += ((-v + np.outer(q[k], phi[k]) + np.outer(q[k], phi[k]).T) * e).real
    return out
rows = []
for _ in range(400):
    h = bend(); a, b = products(h, np.zeros(3)), products(h, np.array([.5, .5, .5])); rows.append([a[0, 1], a[0, 2], a[1, 2], b[0, 1], b[0, 2], b[1, 2]])
R = np.array(rows); r = np.sqrt((R ** 2).mean(0)); print("%s: 400 bendings at chance, each of size 1 in the mean square (times a small number): products of two steps with unlike signs, root of the mean square, at the first special point 12: %.3f 13: %.3f 23: %.3f, at the second 12: %.3f 13: %.3f 23: %.3f" % ("CONTROL, bent only as the half turns allow" if control else "bent as a, b and T allow", *r))
# the same bend carried to every image of the special point: the products only change by signs
h = bend(); a = products(h, np.zeros(3)); worst = max(np.abs(R_.T @ products(h, t) @ R_ - a).max() for R_, t in G); print("check: alike at all images of the point, up to the signs of the records, to %.0e" % worst)
sys.exit(1 if control else 0)
