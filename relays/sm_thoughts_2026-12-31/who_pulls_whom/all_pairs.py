"""WHO_PULLS_WHOM on the ring run, a second time and otherwise: every pair of light halves of three families at once, 256 for each pair of families, from the matrices of the five letters; no formula by hand.
Reads the tables that on_the_ring_run.py --keep has written.   python3 all_pairs.py tables_*.npz"""
import sys
import numpy as np
from who_pulls_whom import letters, family, PAIRS
G = [(family(T), kept) for T, kept in letters((3, 2))]; col = lambda i: i < 3; cls = np.array([2 if col(i) and col(j) else 1 if col(i) or col(j) else 0 for i, j in PAIRS] + [2] * 3 + [0] * 2 + [0])      # how many cube roots each half carries: u and d two, Q one, e, L and the neutral one none
def raise_(c, w): E = np.zeros((5, 5), complex); E[c, w] = 1; return family(E)
UP = [raise_(c, w).real for c in range(3) for w in (3, 4)]; Kept = [R for R, kept in G if kept]; swap = np.arange(256).reshape(16, 16).T.ravel(); name = {2: "u or d", 1: "Q", 0: "e, L or neutral"}
C = sum((np.kron(R, np.eye(16)) + np.kron(np.eye(16), R)) @ (np.kron(R, np.eye(16)) + np.kron(np.eye(16), R)) for R in Kept).real; q3 = np.kron(np.diag(family(np.diag([1., 1, 1, 0, 0]).astype(complex)).real), np.ones(16)) + np.kron(np.ones(16), np.diag(family(np.diag([1., 1, 1, 0, 0]).astype(complex)).real)); q2 = np.kron(np.diag(family(np.diag([0., 0, 0, 1, 1]).astype(complex)).real), np.ones(16)) + np.kron(np.ones(16), np.diag(family(np.diag([0., 0, 0, 1, 1]).astype(complex)).real))
base = -2 * sum(np.kron(R, R) for R in Kept).real; ok = True
for fn in sorted(sys.argv[1:], key=lambda x: float(x.split("_")[-1][:-4])):
    d = np.load(fn); J, K, Kp, Kh = d["J"], d["K"], d["Kp"], d["Kh"]; own = {1: 0, 2: 0, 0: 3}; best = []
    # a move that brings a cube root more: e or L to Q or none; Q to u; u or d to e or L. The clouds of the three such moves, and what a pair of them gives
    def M(i, a, j, b): return K[i, j] if (a, b) == (1, 1) else Kp[i, j] if a == 1 else np.conj(Kp[j, i]) if b == 1 else np.conj(Kh[i, j])
    for i in range(3):
        for j in range(i, 3):
            w = np.array([[J[own[cls[x]] + i, own[cls[y]] + j] for y in range(16)] for x in range(16)]).ravel(); V = (base * w[None]).astype(complex)                    # the kept force leaves the clouds what they are
            for U in UP:
                for a in range(3):
                    for b in range(3):
                        P1 = U * (cls[None, :] == a); P2 = U * (cls[None, :] == b); V -= M(i, a, j, b) * np.kron(P1, P2.T) + np.conj(M(i, a, j, b)) * np.kron(P1.T, P2)     # raised here and lowered there, and the other way round
            if i == j: S = (np.eye(256) + np.eye(256)[swap]) / 2; V = S @ V @ S
            assert np.abs(V - V.conj().T).max() < 1e-3 * np.abs(V).max(); e, v = np.linalg.eigh((V + V.conj().T) / 2)
            for k in range(1, 40): z = v[:, -k]; best.append((e[-k], round(float((abs(z) ** 2 * q3).sum()), 3), round(float((abs(z) ** 2 * q2).sum()), 3), round(float((z.conj() @ C @ z).real), 3), (i + 1, j + 1)))
    best.sort(key=lambda t: -t[0]); D = [b for b in best if b[1:3] == (3, 1) and abs(b[3] - .9) < .01]; T = [b for b in best if b[1:3] == (2, 2) and abs(b[3] - 1.4) < .01 or b[1:3] == (2, 2) and abs(b[3] - 4 / 3 - 1 / 15) < .01]; rest = [b for b in best if b not in D and b not in T]
    good = best[0] in D and best[0][4][0] == best[0][4][1]; ok &= good; print("  %-6s tightest of all: carries %g of the three and %g of the two, families %s | over the best pair of another kind %.4f (it carries %g, %g; families %s) | over its coloured partner %s | %s" % (fn.split("_")[-1][:-4], best[0][1], best[0][2], best[0][4], best[0][0] / next(b[0] for b in best if b[0] < best[0][0] * (1 - 1e-6) and b not in D), *(lambda b: (b[1], b[2], b[4]))(next(b for b in best if b not in D)), "%.4f" % (best[0][0] / T[0][0]) if T else "-", "the doublet" if good else "ANOTHER"))
print("of all pairs of all families the doublet is the tightest, each Q with its own u:", "yes" if ok else "NO"); sys.exit(0 if ok else 1)
