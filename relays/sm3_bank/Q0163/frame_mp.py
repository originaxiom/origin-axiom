"""sm3's frame C in extended precision (dps 30 + 2 Im tau), for the cusp; the coupling from my own fc.py (round M5's build)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mpmath as mp
import fc_mine as fc

POINTS = [(m1, m2) for m1 in range(5) for m2 in range(5) if (m1, m2) != (0, 0)]


def split(S):
    I = mp.mpc(0, 1)
    ai = -I * S[0, 0]
    aj = (S[0, 1] - S[1, 0]) / 2
    ak = (S[0, 1] + S[1, 0]) / (2 * I)
    return ai, aj, ak


def build(ai, aj, ak):
    qi, qj, qk, _ = fc.units()
    return ai * qi + aj * qj + ak * qk


def Fbar(x, y, L, dps=None):
    with mp.workdps(dps or int(30 + 2 * y)):
        t = mp.mpc(x, y)
        L = mp.mpf(L)
        S = fc.higgs(t)
        ai, aj, ak = split(S)
        St = build(mp.conj(ai), mp.conj(aj), mp.conj(ak))
        acc = {"W-": [mp.mpf(0)] * 7, "W+": [mp.mpf(0)] * 7}
        for m1, m2 in POINTS:
            v = (mp.mpf(m1) / 5, mp.mpf(m2) / 5)
            for w, (SA, SB) in (("W-", (St, S)), ("W+", (S, St))):
                sA, UA = fc.svd_sorted(fc.coupling(t, v, L, "up", "S", SA))
                sB, UB = fc.svd_sorted(fc.coupling(t, v, L, "down", "S", SB))
                V = UA.H * UB
                vals = [sA[1] / sA[2], sA[0] / sA[2], sB[1] / sB[2], sB[0] / sB[2], abs(V[0, 1]), abs(V[1, 2]), abs(V[0, 2])]
                acc[w] = [a + b for a, b in zip(acc[w], vals)]
        return {w: [float(a / 24) for a in acc[w]] for w in acc}
