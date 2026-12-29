"""M164, (a): seven dimensions, by matrices.  1. Which terms with matter twice and what gives mass once there are under a change of places (matter anticommutes), for labels alike and unlike.  2. What the force makes at one place out of the term with two differences: by its own field, and out of the curving's part.  3. The counts of SU(5).    python3 the_force_makes_the_count.py"""
import itertools, math
import numpy as np
s0, s1, s2, s3 = np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]); k3 = lambda a, b, c: np.kron(np.kron(a, b), c)
G = [k3(s1, s0, s0), k3(s2, s0, s0), k3(s3, s1, s0), k3(s3, s2, s0), k3(s3, s3, s1), k3(s3, s3, s2)]; G.append((-1) ** 3 * 1j ** 3 * 0 + 1j * G[0] @ G[1] @ G[2] @ G[3] @ G[4] @ G[5] if False else k3(s3, s3, s3)); one = np.eye(8)
assert all(np.allclose(G[m] @ G[n] + G[n] @ G[m], 2 * (m == n) * one) for m in range(7) for n in range(7))
def conj():
    """C with C G C^-1 = - G^T for all seven, or + if there is none"""
    for sg in (-1, 1):
        M = np.vstack([np.kron(np.eye(8), g.T) - sg * np.kron(g.T, np.eye(8)) for g in G]); u, d, v = np.linalg.svd(M)                    # vec(C): C G = sg G^T C
        if d[-1] < 1e-10: C = v[-1].conj().reshape(8, 8); return C / np.abs(C).max(), sg
C, sg = conj(); assert all(np.allclose(C @ g, sg * g.T @ C) for g in G)
sign = lambda X: +1 if np.allclose(X.T, X) else -1 if np.allclose(X.T, -X) else 0
G2 = {(m, n): (G[m] @ G[n] - G[n] @ G[m]) / 2 for m, n in itertools.combinations(range(7), 2)}
print("under a change of places: C %+d, C with two matrices %+d" % (sign(C), sign(C @ G2[0, 1])))
print("so with labels alike (1/2 1/2 or 3/2 3/2 to a one, + 1) and letters that do not count (+ 1): plain term %s, with the force's field %s; matter anticommutes, and only - 1 in all is there" % tuple("there" if sign(X) == -1 else "not there" for X in (C, C @ G2[0, 1])))
print("with the letters counted (- 1), labels alike: plain term %s" % ("there" if -sign(C) == -1 else "not there"))
# 2. the force from the term's own field to one leg, at one place: sum over m, n of G_mn k_m k-slash G_n / (k k), over directions
rng = np.random.default_rng(1); k = rng.normal(size=(20000, 7)); k /= np.linalg.norm(k, axis=1)[:, None]
g2 = lambda m, n: one * 0 if m == n else G2[m, n] if m < n else -G2[n, m]
exact = sum(g2(m, n) @ G[m] @ G[n] for m in range(7) for n in range(7)) / 7; print("the force from the field to a leg: %.6f times one (rest %.0e)" % ((np.trace(exact) / 8).real, np.linalg.norm(exact - np.trace(exact) / 8 * one)))
# the curving's part: a matrix G_ab that turns two directions of space; the force from leg to leg over it, and from a leg to itself before it
X = G2[4, 5]; leg2leg = sum(G[n] @ G[m] @ X @ G[m] @ G[n] for m in range(7) for n in range(7)) / 7; print("the force across the curving's part: %.3f times that part, and %.0e of a plain term" % ((np.trace(leg2leg @ X.conj().T) / np.trace(X @ X.conj().T)).real, abs(np.trace(leg2leg)) / 8))
I = (4 * math.pi) ** -3.5 * 2 / 5; size = 6 * I * 6 / 5; print("in size: y33 = %.3e g g/a^3 r y = %.4f r y X V/a^3 (g g in seven directions; X the strength in four over 4 pi)" % (size, size * 16 * math.pi ** 2))
# 3. counts: T_H . T_1 - T_H . T_2 for what gives mass with 1 and 2
gens = []
for i, j in itertools.combinations(range(5), 2):
    a, b = np.zeros((5, 5), complex), np.zeros((5, 5), complex); a[i, j] = a[j, i] = .5; b[i, j], b[j, i] = -.5j, .5j; gens += [a, b]
for n in range(1, 5): d = np.diag([1.] * n + [-n] + [0.] * (4 - n)); gens.append(d / math.sqrt(2 * n * (n + 1)))
pairs = list(itertools.combinations(range(5), 2)); P = {p: i for i, p in enumerate(pairs)}
def ten(t):
    M = np.zeros((10, 10), complex)
    for (a, b), i in P.items():
        for c in range(5):
            for (x, y, v) in ((c, b, t[c, a]), (a, c, t[c, b])):
                if x != y: M[P[tuple(sorted((x, y)))], i] += v * (1 if x < y else -1)
    return M
def eps(q):
    q = list(q); s = 1
    if len(set(q)) < 5: return 0
    for i in range(5):
        while q[i] != i: j = q[i]; q[i], q[j] = q[j], q[i]; s = -s
    return s
T10, T5b, T5, T1 = [ten(t) for t in gens], [-t.T for t in gens], gens, [np.zeros((1, 1))] * 24
U = np.zeros((10, 10, 5)); D = np.zeros((10, 5, 5)); N = np.zeros((1, 5, 5))
for a, b in itertools.product(pairs, pairs):
    for e in range(5): U[P[a], P[b], e] = eps(a + b + (e,))
for (a, b), i in P.items(): D[i, a, b], D[i, b, a] = 1, -1
for a in range(5): N[0, a, a] = 1
for nm, W, R1, R2, R3 in (("ten, five-bar (d and e)", D, T10, T5b, T5b), ("ten, ten (u)", U, T10, T10, T5), ("neutral, five-bar", N, T1, T5b, T5)):
    act = lambda A, B: sum(np.einsum("abe,ax,by->xye" if A == 1 else "abe,by,ez->ayz" if A == 2 else "abe,ax,ez->xbz", W, *((r1[i], r2[i]) if A == 1 else (r2[i], r3[i]) if A == 2 else (r1[i], r3[i]))) for i in range(24) for r1, r2, r3 in [(R1, R2, R3)])
    kept = max(np.abs(np.einsum("abe,ax->xbe", W, R1[i]) + np.einsum("abe,by->aye", W, R2[i]) + np.einsum("abe,ez->abz", W, R3[i])).max() for i in range(24)); one_, two_ = act(3, 0), act(2, 0); d = one_ - two_; print("   %-24s kept by the force to %.0e | what gives mass with the first less with the second: %+.4f times the term (rest %.0e)" % (nm, kept, (np.vdot(W, d) / np.vdot(W, W)).real, np.linalg.norm(d - np.vdot(W, d) / np.vdot(W, W) * W)))
