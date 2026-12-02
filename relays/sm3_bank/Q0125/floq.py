"""card Q0125's cut-free Floquet tensor G_cf on an orbit of P96 (sm3), at 32 digits on my frame of ../Q0163"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Q0163"))
import mpmath as mp
import fc_mine as fc

mp.mp.dps = 32
PHI = (1 + mp.sqrt(5)) / 2
DU = 2 * mp.log(PHI)
L2I = mp.mpf("2.719257628101920507884145011016778")
TAU = [1 + 1j * mp.mpf(1), (3 + 1j * mp.mpf(1)) / 2]
WM = mp.matrix([[0, 1, 0], [0, 0, -1], [-1, 0, 0]])
SEEDS = [(1, 2), (1, 7), (1, 12), (2, 9), (2, 19), (2, 29), (4, 13), (8, 11)]       # in thirtieths


def orbit(seed):
    a, b = seed
    out = []
    for _ in range(12):
        out.append((a, b))
        a, b = (2 * a + b) % 30, (a + b) % 30
    return out


def herm_fn(H, f):
    E, Q = mp.eighe(H)
    return Q * mp.diag([f(e) for e in E]) * Q.H


def slices(seed, sec, GL=None, GR=None):
    pts = orbit(seed)
    Ys, Us = [], []
    for j in range(24):
        a, b = pts[j // 2]
        t = TAU[j % 2]
        L = L2I + (j % 2) * mp.log(2) / 2
        Y = fc.coupling(t, (mp.mpf(a) / 30, mp.mpf(b) / 30), L, sec, "S", fc.higgs(t))
        U = mp.eye(3) if j % 2 == 0 else WM
        if GL is not None:
            Y = GL[j] * Y * GR[j].H
            U = GL[(j + 1) % 24] * U * GL[j].H
        Ys.append(Y)
        Us.append(U)
    return Ys, Us


def gcf(Ys, Us):
    steps = [Us[j] * herm_fn(Ys[j] * Ys[j].H, lambda e: mp.exp(-DU * mp.sqrt(max(e, 0)))) for j in range(24)]
    P = [mp.eye(3)]
    for j in range(23):
        P.append(Us[j] * P[j])
    G = mp.zeros(3, 3)
    for j0 in range(24):
        M = mp.eye(3)
        for k in range(24):
            M = steps[(j0 + k) % 24] * M
        G += P[j0].H * M * M.H * P[j0]
    return G / 24, steps


def eig_asc(G):
    E, Q = mp.eighe(G)
    idx = sorted(range(3), key=lambda i: E[i])
    return [E[i] for i in idx], mp.matrix([[Q[r, i] for i in idx] for r in range(3)])


def hkk(Ys, Us):
    H = mp.zeros(72, 72)
    for j in range(24):
        B = (2 / DU ** 2) * mp.eye(3) + Ys[j] * Ys[j].H
        for r in range(3):
            for c in range(3):
                H[3 * j + r, 3 * j + c] += B[r, c]
        k = (j + 1) % 24
        O = -(1 / DU ** 2) * Us[j].H
        for r in range(3):
            for c in range(3):
                H[3 * j + r, 3 * k + c] += O[r, c]
                H[3 * k + c, 3 * j + r] += mp.conj(O[r, c])
    return H
