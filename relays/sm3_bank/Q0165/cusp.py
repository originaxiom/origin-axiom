"""the maximal cusp area A = lambda min|c| of the punctured torus at tau, from my monodromy (sm3, card Q0165)"""
import sys, os, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Q0163"))
import end_mine as E


def area(MA, MB, depth=7):
    P = np.linalg.inv(MB) @ np.linalg.inv(MA) @ MB @ MA
    K = P - np.sign((P[0, 0] + P[1, 1]).real) * np.eye(2)          # P = +-(I + N), N nilpotent
    v = np.array([K[0, 1], -K[0, 0]]) if abs(K[0, 0]) > abs(K[0, 1]) else np.array([-K[1, 1], K[1, 0]])
    C = np.linalg.inv(np.array([[v[0], 1], [v[1], 0]]))
    Ci = np.linalg.inv(C)
    g = {"a": C @ MA @ Ci, "b": C @ MB @ Ci}
    g["A"], g["B"] = np.linalg.inv(g["a"]), np.linalg.inv(g["b"])
    Pc = C @ P @ Ci
    lam = abs(Pc[0, 1] / Pc[0, 0])
    best, front = np.inf, [("", np.eye(2))]
    for _ in range(depth):
        new = []
        for w, M in front:
            for n, G in g.items():
                if w and (w[0] + n) in ("aA", "Aa", "bB", "Bb"):
                    continue
                W = G @ M
                new.append((n + w, W))
                c = abs(W[1, 0]) * lam
                if c > 1e-6:
                    best = min(best, c)
        front = new
    return best


def ends(tau, c0):
    T, c, MA, MB, res, z0 = E.solve_c(tau, c0)
    L2 = np.pi - 2 * np.pi * E.imb(MA)
    A = area(MA, MB)
    lt = 0.5 * np.log(tau.imag) - 0.5772156649015329 - np.log(np.pi)
    return L2, A, L2 + lt, L2 + 2 * np.pi * (1 / A - 0.5) + lt, c
