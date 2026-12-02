"""frame C at 32 digits with the channel weight's form replaceable: N^gamma (gamma = 1/2 is frame C's sqrt), or the
truncated N = 2 pi L-tilde + c_s without Theorem 90's term; the coupling is ../Q0163/fc_mine.py's, re-written here only
to expose the weight (sm3, card Q0165)"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Q0163"))
import mpmath as mp
import fc_mine as fc
import frame_mp as fm


def coupling(t, v, L, sector, S, gamma, trunc=False):
    qi, qj, qk, ed = fc.units()
    qL, qR = fc.SECTORS[sector]
    a, b = v
    x0, x1, y0, y1 = qL * a, 2 * qL * b, qR * a, 2 * qR * b
    ap, am = x0 + y0, x0 - y0
    bp, bm = (x1 + y1) / 2, (x1 - y1) / 2
    I = mp.mpc(0, 1)
    eph = mp.exp(-2 * mp.pi * I * x0)
    kap = {"1": -I * eph, "i": mp.mpc(-1), "j": -eph, "k": I}
    t1p = 2 * mp.pi * fc.eta(t) ** 3
    tol = mp.mpf(10) ** (-(mp.mp.dps - 5))
    MW = mp.matrix(2, 2)
    for s in ("1", "i", "j", "k"):
        d1, d2 = fc.SHIFT[s]
        cs, ds = (ap + d1, bp + d2), (am + d1, bm + d2)
        half = lambda c: fc.is_int(c[0] - mp.mpf(1) / 2, tol) and fc.is_int(c[1] - mp.mpf(1) / 2, tol)
        if half(cs) or half(ds):
            continue
        r = kap[s] * fc.theta_char(cs[0], cs[1], t) * fc.theta_char(ds[0], ds[1], t) / t1p
        al, be = fc.red_half(cs[0] - mp.mpf(1) / 2), fc.red_half(cs[1] - mp.mpf(1) / 2)
        C = fc.F_u(al, be, t) + mp.pi * mp.log(mp.im(t)) - 2 * mp.pi * (mp.euler + mp.log(mp.pi))
        if not trunc:
            C -= mp.pi * abs(fc.a0(al, be, t)) ** 2 * mp.exp(-2 * L)
        n2 = 2 * mp.pi * L + C
        if n2 <= 0:
            raise ValueError("non-positive channel weight")
        MW += n2 ** gamma * r * ed[s]
    B = (qj, qi, qk)
    Y = mp.matrix(3, 3)
    for ia in range(3):
        for ib in range(3):
            P = (B[ia].T * qj * S * B[ib]).T * MW
            Y[ia, ib] = P[0, 0] + P[1, 1]
    return Y


def frame(t, L, gamma=mp.mpf(1) / 2, trunc=False):
    """W-: sector A ("up", (1, -4)) with S-tilde, sector B ("down", (1, 2)) with S; the 24-point average"""
    ai, aj, ak = fm.split(fc.higgs(t))
    S = fm.build(ai, aj, ak)
    St = fm.build(mp.conj(ai), mp.conj(aj), mp.conj(ak))
    acc = [mp.mpf(0)] * 7
    for m1, m2 in fm.POINTS:
        v = (mp.mpf(m1) / 5, mp.mpf(m2) / 5)
        sA, UA = fc.svd_sorted(coupling(t, v, L, "up", St, gamma, trunc))
        sB, UB = fc.svd_sorted(coupling(t, v, L, "down", S, gamma, trunc))
        V = UA.H * UB
        vals = [sA[1] / sA[2], sA[0] / sA[2], sB[1] / sB[2], sB[0] / sB[2], abs(V[0, 1]), abs(V[1, 2]), abs(V[0, 2])]
        acc = [x + y for x, y in zip(acc, vals)]
    return [x / 24 for x in acc]


def images(t, L):
    lt = mp.log(abs(t))
    return {"T": (t + 1, L), "S": (-1 / t, L + lt), "M": (-mp.conj(t), L), "Sw": (1 / mp.conj(t), L + lt)}


def dev(a, b):
    return max(abs(x - y) for x, y in zip(a, b))
