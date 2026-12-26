"""THE_LONGER_WAY.md, the two cross-checks: is there a motion of the history L F L F L F, a third of the way round, that leaves the closed step and turns the bendings? From the group itself. And: on three ticks, which light waves are joined at the first power? By matrices. No data. python3 longer_way_symmetry.py"""
import numpy as np, one_alone as O
run = "LFLFLF"; X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); G, A, B, _, _ = O.turn(run, X, sg)
pg = O.pages(run + run, A, B); A2, B2 = pg[4]                                        # the generators after two of the six moves of the run done twice: the shorter run done twice
# a motion h with h A = +- A2 h, h B = +- B2 h
best = None
for ea in (1, -1):
    for eb in (1, -1):
        M = np.vstack([np.kron(np.eye(2), A2.T * 0) for _ in range(0)] + [np.kron(np.eye(2), A.T) - ea * np.kron(A2, np.eye(2)), np.kron(np.eye(2), B.T) - eb * np.kron(B2, np.eye(2))]); u, d, v = np.linalg.svd(M)
        if best is None or d[-1] < best[0]: best = (d[-1], v[-1].conj().reshape(2, 2), ea, eb)
h = best[1] / np.sqrt(np.linalg.det(best[1]) + 0j); D = O.cell(run, X, sg); Pi = O.ETA @ D["P"].T @ O.ETA; H = Pi @ O.lorentz(h) @ D["P"]
print("there is such a motion, off by %.0e; done three times it is one of the group's: %s" % (best[0], any(np.allclose(np.linalg.matrix_power(H, 3), g, atol=1e-5) for g, _ in D["group"]) or np.allclose(np.linalg.matrix_power(H, 3), np.eye(4), atol=1e-6)))
L = 13; Cs = O.solve(D, (1, 1), 0, L)[0][:, :1]; Fs = O.solve(D, (1, 1), 3, L)[0][:, :2]; F0 = O.solve(D, (0, 0), 3, L)[0][:, :2]; P = O.inner_points(D, 1500, 4); P = P[P[:, 0] < np.cosh(.8)]
def pulled(C, lam, lmin, k):
    Q = P @ H.T; E0, E1 = O.frames(P), O.frames(Q)
    R = np.einsum("pma,mn,nk,pkb->pab", E1, -O.ETA, H, E0); f = O.field(D, C, Q, lam, lmin, L, 1e-3); f0 = O.field(D, C, P, lam, lmin, L, 1e-3)
    if k == 1: a, b = np.einsum("pmj,pma->paj", f, E1), np.einsum("pmj,pma->paj", f0, E0); a = np.einsum("pab,paj->pbj", R, a)
    else: a, b = np.einsum("pmnj,pma,pnb->pabj", f, E1, E1), np.einsum("pmnj,pma,pnb->pabj", f0, E0, E0); a = np.einsum("pab,pacj,pcd->pbdj", R, a, R)
    a, b = a.reshape(-1, C.shape[1]), b.reshape(-1, C.shape[1]); M = np.linalg.lstsq(b, a, rcond=None)[0]; return M, np.linalg.norm(b @ M - a) / np.linalg.norm(a)
for name, C, lam, lmin, k in (("closed step with the sign", Cs, 0, 1, 1), ("bendings with the sign", Fs, 3, 2, 2), ("bendings without", F0, 3, 2, 2)):
    M, off = pulled(C, lam, lmin, k); w = np.linalg.eigvals(M); print("  %-26s turned by %s of a circle (off by %.0e)" % (name, " and ".join("%+.4f" % (np.angle(z) / 2 / np.pi) for z in w), off))
s2, eps2 = O.s2, O.eps2; K = [sum(sg * O.FORMS(e)[k] for k, sg in ((2, 1), (3, -1))).reshape(6, 6) / 2 for e in np.eye(3)]; B = np.kron(eps2, K[0])
turnhalf = [np.kron(np.kron(1j * s2[m], 1j * s2[m]), np.diag([1 if i == m else -1 for i in range(3)])) for m in range(3)]
E = np.concatenate([np.array([[[(s2[i] @ eps2)[t, a] for i in range(3)] for a in range(2)] for t in range(2)]).reshape(12, 1), np.array([[[[(s2[n] @ s2[i] @ eps2)[t, a] for n in range(3)] for i in range(3)] for a in range(2)] for t in range(2)]).reshape(12, 3)], 1) / np.sqrt(6); half = E @ E.conj().T
def waves(c, part): u, d, v = np.linalg.svd((np.eye(12) + sum(c[m] * turnhalf[m] for m in range(3))) / 4 @ part); return u[:, :np.sum(d > .5)]
for n, a, b in (("the 1/2 of Q with the 3/2 of u", half, np.eye(12) - half), ("the 3/2 of Q with the 1/2 of u", np.eye(12) - half, half), ("the 1/2 of Q with the 1/2 of u", half, half), ("the 3/2 of Q with the 3/2 of u", np.eye(12) - half, np.eye(12) - half)):
    Q, U = waves([1, -1, -1], a), waves([1, 1, 1], b); print("three ticks, first power: %s, %d and %d light waves: %s" % (n, Q.shape[1], U.shape[1], " ".join("%.4f" % abs(x) for x in np.linalg.svd(Q.T @ B @ U, compute_uv=False))))
