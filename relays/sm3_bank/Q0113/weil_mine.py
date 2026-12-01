"""sm3's rank-2 lattice thetas for Q0113, from the card's definitions (mpmath for the decisive numbers, numpy for the scan).
A lattice is (a, b, c) with Q(u, v) = a u^2 + b u v + c v^2 (Gram [[2a, b], [b, 2c]]), a dual generator e* = (e1, e2)
and a complex linear form P(u, v) = u + v w with |u + v w|^2 proportional to Q."""
import math
import mpmath as mp
import numpy as np


def lattices(plant=False):
    out = {}
    for N in (3, 7, 11, 15, 19):
        c = (N + 1) // 4
        e = (mp.mpf(2 * c) / N, (mp.mpf(1) if plant else mp.mpf(-1)) / N)
        out["L_%d" % N] = dict(N=N, a=1, b=1, c=c, e=e, w=(1 + mp.sqrt(N) * 1j) / 2)
    e = (mp.mpf(4) / 15, (mp.mpf(1) if plant else mp.mpf(-1)) / 15)
    out["L'_15"] = dict(N=15, a=2, b=1, c=2, e=e, w=(1 + mp.sqrt(15) * 1j) / 4)
    return out


def Qf(L, u, v):
    return L["a"] * u * u + L["b"] * u * v + L["c"] * v * v


def lam_min(L):
    a, b, c = L["a"], L["b"], L["c"]
    return ((a + c) - math.sqrt((a - c) ** 2 + b * b)) / 2


def points(L, j, R):
    e1, e2 = L["e"][0] * j, L["e"][1] * j
    e1, e2 = e1 - mp.floor(e1), e2 - mp.floor(e2)
    return [(m + e1, n + e2) for m in range(-R, R + 1) for n in range(-R, R + 1)]


def radius(L, y, digits):
    need = digits * math.log(10) / (2 * math.pi * float(y) * lam_min(L))
    return int(math.sqrt(need)) + 3


def theta(L, tau, odd, digits=None):
    digits = digits or mp.mp.dps + 5
    R = radius(L, mp.im(tau), digits)
    out = []
    for j in range(L["N"]):
        s = mp.mpc(0)
        for (u, v) in points(L, j, R):
            t = mp.exp(2j * mp.pi * tau * Qf(L, u, v))
            s += ((u + v * L["w"]) * t) if odd else t
        out.append(s)
    return mp.matrix(out)


def qform(L, j):
    """Q(j e*) mod 1, and the bilinear B(j e*, k e*) mod 1 from it"""
    u, v = L["e"][0] * j, L["e"][1] * j
    return Qf(L, u, v)


def weil(L, sign):
    N = L["N"]
    T = mp.matrix(N, N)
    S = mp.matrix(N, N)
    for g in range(N):
        T[g, g] = mp.exp(2j * mp.pi * qform(L, g))
        for h in range(N):
            B = qform(L, g + h) - qform(L, g) - qform(L, h)
            S[g, h] = mp.exp(sign * 2j * mp.pi * B) / mp.sqrt(N)
    return T, S


def V(L, tau):
    th = theta(L, tau, True)
    return mp.im(tau) ** 2 * sum(abs(x) ** 2 for x in th)


# ---------- numpy twin, for the scan only
def np_setup(L, ymin):
    R = radius(L, ymin, 18)
    us, vs, js = [], [], []
    for j in range(L["N"]):
        for (u, v) in points(L, j, R):
            us.append(float(u)); vs.append(float(v)); js.append(j)
    us, vs, js = np.array(us), np.array(vs), np.array(js)
    Q = L["a"] * us ** 2 + L["b"] * us * vs + L["c"] * vs ** 2
    P = us + vs * complex(L["w"])
    return Q, P, js


def V_np(L, setup, taus):
    Q, P, js = setup
    out = np.empty(len(taus))
    for i, t in enumerate(taus):
        terms = P * np.exp(2j * np.pi * t * Q)
        th = np.bincount(js, weights=terms.real, minlength=L["N"]) + 1j * np.bincount(js, weights=terms.imag, minlength=L["N"])
        out[i] = t.imag ** 2 * np.sum(np.abs(th) ** 2)
    return out
