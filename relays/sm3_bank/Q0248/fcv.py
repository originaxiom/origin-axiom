"""Q0221 (sm3): frame C's 7-vector and its countermodels, built on my frame (fc_mine.py)"""
import mpmath as mp
import fc_mine as fc

EUL = mp.euler
fc.SECTORS["neu"] = (1, 1)          # the neutral channel C_0 of C07


def points(N):
    pts = []
    for m1 in range(N):
        for m2 in range(N):
            if (m1, m2) == (0, 0):
                continue
            pts.append((mp.mpf(m1) / N, mp.mpf(m2) / N))
    return pts


def E2(t):
    q = mp.exp(2j * mp.pi * t)
    s, n = mp.mpf(0), 1
    while True:
        term = n * q ** n / (1 - q ** n)
        s += term
        if abs(term) < mp.mpf(10) ** (-mp.mp.dps - 3):
            break
        n += 1
    return 1 - 24 * s


def serre2(t):
    """c^(2) = D_(3/2) c^(1) = (1/(2 pi i)) d/dtau - E_2/8, on my higgs (c^(1)), quaternion by quaternion"""
    h = mp.mpf(10) ** (-mp.mp.dps // 3)
    # 4-point central difference in tau on the matrix
    f = lambda x: fc.higgs(x)
    D = (f(t - 2 * h) - 8 * f(t - h) + 8 * f(t + h) - f(t + 2 * h)) / (12 * h)
    return D / (2j * mp.pi) - E2(t) / 8 * f(t)


def coupling(t, v, L, sector, S, drop_a0=False):
    if not drop_a0:
        return fc.coupling(t, v, L, sector, "S", S)
    saved = fc.a0
    fc.a0 = lambda al, be, tt: mp.mpf(0)
    try:
        return fc.coupling(t, v, L, sector, "S", S)
    finally:
        fc.a0 = saved


def split(S):
    I = mp.mpc(0, 1)
    return -I * S[0, 0], (S[0, 1] - S[1, 0]) / 2, (S[0, 1] + S[1, 0]) / (2 * I)


def conjq(S):
    qi, qj, qk, _ = fc.units()
    ai, aj, ak = split(S)
    return mp.conj(ai) * qi + mp.conj(aj) * qj + mp.conj(ak) * qk


def msqrt_inv(H):
    E, Q = mp.eighe(H)
    D = mp.diag([1 / mp.sqrt(e) for e in E])
    return Q * D * Q.H


def vec(t, L, world="W-", N=5, serre=1, drop_a0=False, gram=False, dil2=False):
    S = fc.higgs(t) if serre == 1 else serre2(t)
    St = conjq(S)
    SA, SB = (St, S) if world == "W-" else (S, St)
    pts = points(N)
    if gram:
        G_L, G_R = mp.zeros(3, 3), mp.zeros(3, 3)
        for v in pts:
            M0 = coupling(t, v, L, "neu", S, drop_a0)
            G_L += M0 * M0.H
            G_R += M0.H * M0
        HL = mp.eye(3) + 2 / sum(G_L[i, i] for i in range(3)) * G_L
        HR = mp.eye(3) + 2 / sum(G_R[i, i] for i in range(3)) * G_R
        WL, WR = msqrt_inv(HL), msqrt_inv(HR)
    acc = [mp.mpf(0)] * 7
    for v in pts:
        YA = coupling(t, v, L, "up", SA, drop_a0)
        v2 = ((2 * v[0]) % 1, (2 * v[1]) % 1) if dil2 else v
        if dil2 and v2 == (0, 0):
            v2 = v
        YB = coupling(t, v2, L, "down", SB, drop_a0)
        if gram:
            YA, YB = WL * YA * WR, WL * YB * WR
        sA, UA = fc.svd_sorted(YA)
        sB, UB = fc.svd_sorted(YB)
        V = UA.H * UB
        vals = [sA[1] / sA[2], sA[0] / sA[2], sB[1] / sB[2], sB[0] / sB[2], abs(V[0, 1]), abs(V[1, 2]), abs(V[0, 2])]
        acc = [a + b for a, b in zip(acc, vals)]
    return [a / len(pts) for a in acc]
