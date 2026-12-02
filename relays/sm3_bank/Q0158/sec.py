"""per-sector 24-point averages r_2 = s2/s3, r_1 = s1/s3 (ascending s1 <= s2 <= s3) with S, at a fixed end L (Q0158)"""
import sys, os
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Q0163")
sys.path.insert(0, B)
import mpmath as mp
import numpy as np
import fc_mine as fc
import frame_mp as M
import frame_np as F

SEC = {"up": "up", "down": "down"}


def r_mp(x, y, L, sector, dps=None):
    with mp.workdps(dps or int(30 + 2 * y)):
        t = mp.mpc(x, y)
        S = fc.higgs(t)
        a = [mp.mpf(0), mp.mpf(0)]
        G = mp.zeros(3, 3)
        for m1, m2 in M.POINTS:
            v = (mp.mpf(m1) / 5, mp.mpf(m2) / 5)
            Y = fc.coupling(t, v, mp.mpf(L), sector, "S", S)
            s, U = fc.svd_sorted(Y)
            a[0] += s[1] / s[2]
            a[1] += s[0] / s[2]
        return float(a[0] / 24), float(a[1] / 24)


def r_np(z, L, sector):
    t = complex(z)
    lt = L + 0.5 * np.log(t.imag) - F.EUL - np.log(np.pi)
    S = F.Smat(F.higgs(t))
    a = np.zeros(2)
    for v in F.POINTS:
        Mw = F.Mw(t, v, L, "A" if sector == "up" else "B", lt)
        s, U = F.svd_asc(F.Ymat(S, Mw))
        a += (s[1] / s[2], s[0] / s[2])
    return a / 24
