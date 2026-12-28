"""WHAT_SOMEBODY_NEEDS_FOR_THE_CORNER.md: what the ten points say of letters and spins, made from matrices and not taken from the sums.     python3 check_the_ten_points.py"""
import itertools
import numpy as np
# letters: SU(5) on the five, generators with trace 1/2; the ten as pairs of the five
G = []
for i, j in itertools.combinations(range(5), 2):
    a = np.zeros((5, 5), complex); a[i, j] = a[j, i] = .5; b = np.zeros((5, 5), complex); b[i, j], b[j, i] = -.5j, .5j; G += [a, b]
for k in range(1, 5): d = np.diag([1.] * k + [-k] + [0.] * (4 - k)).astype(complex); G.append(d / np.sqrt(2 * np.trace(d @ d).real))
pairs = list(itertools.combinations(range(5), 2)); E = np.array([[[(1. if (i, j) == q else -1. if (j, i) == q else 0.) / 2 ** .5 for j in range(5)] for i in range(5)] for q in pairs])
ten = [2 * np.einsum("aij,ik,bkj->ab", E, g, E) for g in G]; bar = [-g.T for g in G]; sign = lambda g: abs(g[:3, 3:]).max() > 1e-9
w = np.einsum("aij->aij", E)                                                                                            # ten x five-bar x five-bar: E(a; i, j)
def table(kind):
    # one member of each: d: Q (letters 0 and 4) with the five-bar's 0; e: the ten's (3, 4) with the five-bar's 3; what gives mass on 4
    a, i, j = (pairs.index((0, 4)), 0, 4) if kind == "d" else (pairs.index((3, 4)), 3, 4); base = w[a, i, j]; r = {}
    for cls in (False, True):
        g = [n for n in range(24) if sign(G[n]) == cls]; r[cls] = [sum((ten[n] @ ten[n])[a, a] for n in g).real, sum((bar[n] @ bar[n])[i, i] for n in g).real, (-sum(np.einsum("x,y,xy", ten[n][:, a], bar[n][:, i], w[:, :, j]) for n in g) / base).real, (-sum(np.einsum("x,y,xy", ten[n][:, a], bar[n][:, j], w[:, i, :]) for n in g) / base).real, (-sum(np.einsum("x,y,xy", bar[n][:, i], bar[n][:, j], w[a]) for n in g) / base).real]
    return r
for kind in "de":
    r = table(kind); print(kind + ": on the ten's leg, on the five-bar's leg, between them, ten to K, five-bar to K"); print("   without the sign " + "  ".join("%+.4f" % x for x in r[False]) + "\n   with the sign    " + "  ".join("%+.4f" % x for x in r[True]) + "\n   both             " + "  ".join("%+.4f" % (x + y) for x, y in zip(r[False], r[True]))); print("   a leg less its two others: %s" % " ".join("%.0e" % abs(z) for c in r.values() for z in (c[0] - c[2] - c[3], c[1] - c[2] - c[4])))
# spins: the square of the motion on spin 1/2 x label j over a space of curvature - 1:  - D D + 6/(-4) - 2 S.J
J = lambda j: (lambda m, up: [(up + up.T) / 2, (up - up.T) / 2j, np.diag(m)])(np.arange(j, -j - 1, -1), np.diag([np.sqrt(j * (j + 1) - x * (x + 1)) for x in np.arange(j, -j - 1, -1)[1:]], 1))
eps = np.zeros((3, 3, 3)); 
for a, b, c in ((0, 1, 2), (1, 2, 0), (2, 0, 1)): eps[a, b, c], eps[b, a, c] = 1, -1
for j in (.5, 1.5):
    S, L = J(.5), J(j); d = int(2 * j + 1); s2 = [2 * np.kron(x, np.eye(d)) for x in S]; tot = [np.kron(x, np.eye(d)) + np.kron(np.eye(2), y) for x, y in zip(S, L)]
    # (sigma D)^2 = D D + (i/2) eps_abc sigma_c [D_a, D_b], and [D_a, D_b] = i K eps_abc (whole spin)_c.  The sign is fixed by the known case of a spin alone (Lichnerowicz): weight squared = - D D + 6 K/4
    square = lambda whole, one: -sum(.5j * eps[a, b, m] * one[m] @ (1j * -1 * eps[a, b, n] * whole[n]) for a in range(3) for b in range(3) for m in range(3) for n in range(3))
    alone = square(S, [2 * x for x in S]); assert np.allclose(alone, -1.5 * np.eye(2)); c = square(tot, s2); C2 = sum(t @ t for t in tot); e, v = np.linalg.eigh(C2); print("label %.1f, curvature - 1: weight squared = - D D + c, with %s" % (j, ", ".join("c = %+.3f on whole spin %d" % ((v[:, k].conj() @ c @ v[:, k]).real, round((-1 + np.sqrt(1 + 4 * e[k])) / 2)) for k in (0, len(e) - 1))), "| c is diagonal in them: %.0e" % np.abs(c @ C2 - C2 @ c).max())
# the same sign from the space itself: on the closed step the weight is nothing and - D D is not below nothing, so c = - 2 and not + 2
