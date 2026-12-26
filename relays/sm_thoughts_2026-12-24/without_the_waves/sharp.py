"""an even shape to 40 digits: a few steps of Gauss-Newton on the traces of a, b, ab, and then the motions of the pages seen from the turn's special point"""
import sys; sys.path.insert(0, "..")
import numpy as np, mpmath as mp, one_alone as O
mp.mp.dps = 45
M2 = lambda a, b, c, d: mp.matrix([[a, b], [c, d]]); I2 = mp.eye(2); conj = lambda A: A.apply(mp.conj)
def pair(X): x, y, z = X; u = (z + mp.sqrt(z * z - 4)) / 2; return M2(x, -1, 1, 0), M2(0, u, -1 / u, y)
def pages(run, A, B):
    out = [(A, B)]
    for m in run: A, B = (A, B * A) if m == "L" else (B * A, A); out.append((A, B))
    return out
tr = lambda A: A[0, 0] + A[1, 1]
def turn(run, X, sg):
    A, B = pair(X); A1, B1 = pages(run, A, B)[-1]; rows = []
    for P1, P, s in ((A1, A, sg[0]), (B1, B, sg[1])):
        C = conj(P)
        for i in range(2):
            for j in range(2):                                                           # (P1 G - s G C)_ij = 0, G = (g00, g01, g10, g11)
                r = [mp.mpc(0)] * 4
                for k in range(2): r[2 * k + j] += P1[i, k]; r[2 * i + k] -= s * C[k, j]
                rows.append(r)
    G0, *_ = O.turn(run, np.array([complex(z) for z in X]), sg); g0 = G0.ravel(); k = int(np.argmax(np.abs(g0))); free = [i for i in range(4) if i != k]; M = mp.matrix([[r[i] for i in free] for r in rows]); b = mp.matrix([-r[k] for r in rows]); H = M.H; s = mp.lu_solve(H * M, H * b); g = [None] * 4; g[k] = mp.mpc(1)
    for i, q in zip(free, s): g[i] = q
    G = M2(*g); return G / mp.sqrt(mp.det(G)), A, B, A1, B1
def rest(run, X, sg):
    G, A, B, A1, B1 = turn(run, X, sg); S = G * conj(G); e = 1 if mp.re(tr(S)) > 0 else -1; r = [tr(A1) - sg[0] * mp.conj(X[0]), tr(B1) - sg[1] * mp.conj(X[1]), tr(A1 * B1) - sg[0] * sg[1] * mp.conj(X[2])] + [S[i, j] - (e if i == j else 0) for i in range(2) for j in range(2)]; return [f(z) for z in r for f in (mp.re, mp.im)]
def sharpen(run, X, sg, steps=4):
    p = [mp.mpf(float(f(z))) for z in X for f in (np.real, np.imag)]; X_ = lambda p: [mp.mpc(p[2 * i], p[2 * i + 1]) for i in range(3)]; h = mp.mpf(10) ** -20
    for _ in range(steps):
        r = rest(run, X_(p), sg); J = mp.matrix(len(r), 6)
        for j in range(6):
            q = list(p); q[j] += h; rj = rest(run, X_(q), sg)
            for i in range(len(r)): J[i, j] = (rj[i] - r[i]) / h
        d = mp.lu_solve(J.T * J, -(J.T * mp.matrix(r))); p = [a + b for a, b in zip(p, d)]
        if max(abs(x) for x in d) < mp.mpf(10) ** -30: break
    return X_(p), max(abs(x) for x in rest(run, X_(p), sg))
PA = [mp.matrix([[1, 0], [0, 1]]), mp.matrix([[0, 1], [1, 0]]), mp.matrix([[0, mp.mpc(0, -1)], [mp.mpc(0, 1), 0]]), mp.matrix([[1, 0], [0, -1]])]
def lorentz(g): h = g.H; return mp.matrix(4, 4) + mp.matrix([[mp.re(tr(PA[i] * g * PA[j] * h)) / 2 for j in range(4)] for i in range(4)])
ETA = mp.diag([1, -1, -1, -1]); CONJ = mp.diag([1, 1, -1, 1]); num = lambda A: np.array([[float(A[i, j]) for j in range(A.cols)] for i in range(A.rows)])
def seen(run, X, sg):
    """the turn and the loops of all pages, seen from the special point, in ordinary numbers"""
    G, A, B, _, _ = turn(run, X, sg); T = lorentz(G) * CONJ; Q = (T + mp.eye(4)) / 2; t = mp.matrix([1, 0, 0, 0]); p = Q * t                       # T T = 1: the part that T leaves alone
    n = mp.sqrt((p.T * ETA * p)[0]); p = p / (n if p[0] > 0 else -n); P = mp.eye(4)
    for i in range(1, 4):
        P[0, i] = P[i, 0] = p[i]
        for j in range(1, 4): P[i, j] = (1 if i == j else 0) + p[i] * p[j] / (1 + p[0])
    P[0, 0] = p[0]; Pi = ETA * P.T * ETA; at = lambda g: num(Pi * lorentz(g) * P); return num(Pi * T * P), [[at(g) for g in (a, b, a * b, a * mp.inverse(b))] for a, b in pages(run + run, A, B)], num(P)
