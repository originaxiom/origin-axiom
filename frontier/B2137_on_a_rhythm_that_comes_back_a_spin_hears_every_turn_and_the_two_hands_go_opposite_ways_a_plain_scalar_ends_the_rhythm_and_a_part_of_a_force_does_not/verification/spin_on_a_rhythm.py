"""R1: a field with a spin, alike everywhere, on a closed space of the round kind near a beginning.  At a turn of direction 1 the frame's own turning is
(a/2bc) [ - g1 (S23) + g2 (S31) + g3 (S12) ], S the turning of whatever the field carries, and a/bc summed over the turn is pi.  Exact tables; no data."""
import itertools, numpy as np
from scipy.linalg import expm
s = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]; I2 = np.eye(2)
g = [np.kron(s[0], x) for x in s]; g0 = 1j * np.kron(s[1] * 1.0, I2) @ np.eye(4)                                       # g_i^2 = 1, g0^2 = -1
g0 = np.kron(1j * s[1], I2); assert np.allclose(g0 @ g0, -np.eye(4)) and all(np.allclose(g0 @ x + x @ g0, 0) for x in g) and all(np.allclose(g[i] @ g[j] + g[j] @ g[i], 2 * (i == j) * np.eye(4)) for i in range(3) for j in range(3))
hand = -1j * g0 @ g[0] @ g[1] @ g[2]; assert np.allclose(hand @ hand, np.eye(4)) or np.allclose(hand @ hand, -np.eye(4))
if np.allclose(hand @ hand, -np.eye(4)): hand = 1j * hand
def M(k, l): m = np.zeros((3, 3)); m[k, l] = 1; m[l, k] = -1; return m
spin = lambda k, l: g[k] @ g[l] / 2
LABELS = {"nothing beside": (1, lambda k, l: np.zeros((1, 1))), "a direction beside": (3, M), "its own spin beside": (2, lambda k, l: s[k] @ s[l] / 2), "own spin and direction": (6, lambda k, l: np.kron(s[k] @ s[l] / 2, np.eye(3)) + np.kron(I2, M(k, l)))}
def turn(i, label):
    """what one turn of direction i does to spin x label"""
    n, act = LABELS[label]; one = np.eye(n); D = 0
    for j in range(3):
        k, l = (j + 1) % 3, (j + 2) % 3; D = D + (-1 if j == i else 1) * (np.kron(g[j] @ spin(k, l), one) + np.kron(g[j], act(k, l)))
    return expm(np.pi / 2 * np.kron(g0, one) @ D)
def frame(perm, label):
    """the frame carried to its new names: a proper turning that takes direction i to perm[i]; one of its ways, the others differ by half-turns"""
    R = np.zeros((3, 3)); 
    for i, p in enumerate(perm): R[p, i] = 1
    if np.linalg.det(R) < 0: R[:, [i for i in range(3) if perm[i] == i][0]] *= -1
    th = np.arccos(np.clip((np.trace(R) - 1) / 2, -1, 1)); A = np.zeros((3, 3))
    if th > 1e-9:
        if abs(th - np.pi) > 1e-6: A = th / (2 * np.sin(th)) * (R - R.T)
        else: w, v = np.linalg.eigh(R); x = v[:, -1]; A = np.pi * np.array([[0, -x[2], x[1]], [x[2], 0, -x[0]], [-x[1], x[0], 0]])
    n, act = LABELS[label]; G = sum(A[k, l] * (np.kron(spin(k, l), np.eye(n)) + np.kron(np.eye(4), act(k, l))) for k, l in ((0, 1), (1, 2), (0, 2))); return expm(G)
import pathlib, sys; sys.path.insert(0, str(next(pathlib.Path(__file__).resolve().parents[2].glob("B2136_*")) / "verification"))
import are_we_sure as W
def rhythm(ks):
    o = W.turns(ks, 60); n, perm = W.comes_back(ks); return [x[0] for x in o[:n]], perm
def back(ks, label):
    """how many of either hand come back as they were after one rhythm, over the four ways that the frame can be carried and the sign of a spin"""
    who, perm = rhythm(ks); n, act = LABELS[label]; U = np.eye(4 * n, dtype=complex)
    for i in who: U = turn(i, label) @ U
    H = np.kron(hand, np.eye(n)); res = set(); F = np.linalg.inv(frame(perm, label))
    halves = [np.eye(4 * n)] + [expm(np.pi * (np.kron(spin(k, l), np.eye(n)) + np.kron(np.eye(4), act(k, l)))) for k, l in ((0, 1), (1, 2), (0, 2))]
    for h in halves:
        for sg in (1, -1):
            T = sg * h @ F @ U; assert np.allclose(T @ H, H @ T); c = []
            for e in (1, -1):
                w, v = np.linalg.eigh(H.real if np.allclose(H.imag, 0) else H); B = v[:, np.abs(w - e) < 1e-6]; t = B.conj().T @ T @ B; c.append(int(np.sum(np.abs(np.linalg.eigvals(t) - 1) < 1e-7)))
            res.add(tuple(c))
    return who, perm, res
if __name__ == "__main__":
    for lab in LABELS:
        U = [turn(i, lab) for i in range(3)]; ph = np.sort(np.round(np.angle(np.linalg.eigvals(U[0])) / np.pi * 4, 6)); n = 1; P = U[0]
        while not np.allclose(P, np.eye(len(P))) and n < 200: P = P @ U[0]; n += 1
        G = {}; fr = [np.eye(len(P))]; key = lambda A: tuple(np.round(A, 5).ravel() + 0.0)
        G[key(fr[0])] = 1
        while fr and len(G) < 20000:
            nx = []
            for A in fr:
                for u in U:
                    B = u @ A; k = key(B)
                    if k not in G: G[k] = 1; nx.append(B)
            fr = nx
        vals, cnt = np.unique(ph, return_counts=True); print("%-23s one turn, in eighths of a full turn: %s | done so many times it is nothing: %d | the turns make a group of %s | the three go with one another: %s" % (lab, dict(zip(vals.tolist(), cnt.tolist())), n, len(G) if len(G) < 20000 else "20000 or more", np.allclose(U[0] @ U[1], U[1] @ U[0])))
    print("how many come back as they were (one hand, other hand), over all ways to carry the frame:")
    words = [[1], [2], [3], [4], [1, 1, 1], [2, 1, 1], [1, 2, 2], [3, 1, 1], [2, 2, 1, 1, 1], [1, 2], [1, 1], [2, 2]]
    for ks in words:
        who, perm = rhythm(ks); print("  ", ks, "turns", len(who), "names", perm, "|", " | ".join("%s: %s" % (lab, sorted(back(ks, lab)[2])) for lab in LABELS))
