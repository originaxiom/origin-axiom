"""frame C at 32 digits (my mp frame of ../Q0163) with a replaceable section, generation metric, level and sector-B
partner, for card Q0164 (sm3)"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Q0163"))
import mpmath as mp
import fc_mine as fc
import frame_mp as fm

I = mp.mpc(0, 1)


def thetas(t):
    q = fc.nome(t)
    return fc.theta2(t), mp.jtheta(3, 0, q), mp.jtheta(4, 0, q)


def sec(name, t):
    """(c_i, c_j, c_k) of the section"""
    t2, t3, t4 = thetas(t)
    e3 = fc.eta(t) ** 3
    R = (-t2 ** 2 / e3, -t4 ** 2 / e3, I * t3 ** 2 / e3)
    D2R = (-t2 ** 10 / (96 * e3), -t4 ** 10 / (96 * e3), I * t3 ** 10 / (96 * e3))
    if name == "R":
        return R
    if name == "DR":
        return fm.split(fc.higgs(t))
    if name == "DRclosed":
        return (-t2 ** 2 * (t3 ** 4 + t4 ** 4) / (24 * e3), t4 ** 2 * (t2 ** 4 + t3 ** 4) / (24 * e3),
                I * t3 ** 2 * (t2 ** 4 - t4 ** 4) / (24 * e3))
    if name == "D2R":
        return D2R
    if name == "E4R+3D2R":
        E4 = (t2 ** 8 + t3 ** 8 + t4 ** 8) / 2
        return tuple(E4 * r + 3 * d for r, d in zip(R, D2R))
    if name == "const123":
        return (mp.mpc(1), mp.mpc(2), mp.mpc(3))
    raise KeyError(name)


def Hcov(name, t):
    c = sec(name, t)
    u = mp.matrix([c[1], c[0], c[2]])            # (c_j, c_i, c_k), aligned to BLOCKS = (q_j, q_i, q_k)
    n = sum(abs(x) ** 2 for x in u)
    return mp.eye(3) + (u * u.H) / n


def mhalf(H):
    E, Q = mp.eighe(H)
    return Q * mp.diag([e ** mp.mpf(-0.5) for e in E]) * Q.H


def svs(t, L, v, sector, S, Hm, Q=None, lam=None):
    Y = fc.coupling(t, v, L, sector, "S", S)
    if Hm is not None:
        Y = Hm * Y * Hm
    if Q is not None:                            # a change of the generation basis: Y -> Q Y Q^T
        Y = Q * Y * Q.T
    if lam is not None:
        Y = lam * Y
    return fc.svd_sorted(Y)


def points(N):
    return [(m1, m2) for m1 in range(N) for m2 in range(N) if (m1, m2) != (0, 0)]


def frame(t, L, name="DR", H=None, N=5, k2=1, which="W-", decoupled=False, scramble=None, scale=None, per=False):
    """the level-N average of the 7-vector; H a function of t (or a constant matrix); B at k2 * (a, b)"""
    ai, aj, ak = sec(name, t)
    S = fm.build(ai, aj, ak)
    St = fm.build(mp.conj(ai), mp.conj(aj), mp.conj(ak))
    SA, SB = (St, S) if which == "W-" else (S, St)
    Hm = None if H is None else mhalf(H(t) if callable(H) else H)
    pts = points(N)
    A, B = {}, {}
    for m1, m2 in pts:
        la, lb = scale(m1, m2) if scale else (None, None)
        A[(m1, m2)] = svs(t, L, (mp.mpf(m1) / N, mp.mpf(m2) / N), "up", SA, Hm, scramble, la)
        b = ((k2 * m1) % N, (k2 * m2) % N)
        B[(m1, m2)] = svs(t, L, (mp.mpf(b[0]) / N, mp.mpf(b[1]) / N), "down", SB, Hm, scramble, lb)
    pairs = [(p, q) for p in pts for q in pts] if decoupled else [(p, p) for p in pts]
    acc, out = [mp.mpf(0)] * 7, {}
    for p, q in pairs:
        sA, UA = A[p]
        sB, UB = B[q]
        V = UA.H * UB
        vals = [sA[1] / sA[2], sA[0] / sA[2], sB[1] / sB[2], sB[0] / sB[2], abs(V[0, 1]), abs(V[1, 2]), abs(V[0, 2])]
        out[(p, q)] = vals
        acc = [x + y for x, y in zip(acc, vals)]
    avg = [x / len(pairs) for x in acc]
    return (avg, out) if per else avg


def images(t, L):
    lt = mp.log(abs(t))
    return {"T": (t + 1, L), "S": (-1 / t, L + lt), "M": (-mp.conj(t), L), "Sw": (1 / mp.conj(t), L + lt)}


def dev(a, b):
    return max(abs(x - y) for x, y in zip(a, b))
