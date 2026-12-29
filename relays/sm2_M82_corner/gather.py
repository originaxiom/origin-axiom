#!/usr/bin/env python3
"""M82: the blocks together. Pieces: 0-2 between the legs, 3 (and 7, the same made otherwise) and 4 the leg of zeta, 5 and 6 to K, 8 and 9 what 5 and 6 get besides if K moves by d and d*, 10 the leg of phi. python3 gather.py"""
import glob, numpy as np; from corner import LET; from scipy.interpolate import CubicSpline
D = "/tmp/claude-0/s/976328245882/scratchpad/"; T0 = np.array([.02, .035, .06, .1, .15, .22, .3, .45, .6, .9]); T1 = np.array([.3, .45, .6, .9, 1.2, 1.6]); LP = {"d": (1.4, 1.), "e": (.6, 3.)}
def load(old, new):
    A = []
    for f in glob.glob(D + old): a = np.load(f).imag; b = np.full(a.shape[:3] + (11, 2), np.nan); b[:, :, :, :8] = a[:, :, :, :8]; b[:, :, :, 10] = a[:, :, :, 8]; A.append(b)
    for f in glob.glob(D + new): A.append(np.load(f).imag)
    A = np.concatenate(A); v3, v7 = A[:, :, :, 3].var(0), A[:, :, :, 7].var(0); d = A[:, :, :, 3] - A[:, :, :, 7]; print(len(A), "blocks of 1000; the piece made twice, difference over error, at most %.1f" % abs(d.mean(0) / d.std(0) * len(A) ** .5).max()); A[:, :, :, 3] = (A[:, :, :, 3] * v7 + A[:, :, :, 7] * v3) / (v3 + v7); A[:, :, :, 7] = 0; return A
S, G = load("blocks_both_1*_5.6.npy", "new_both_1*_5.6.npy"), load("none", "new_both_long_*_6.0.npy")
def R(A, who, two): c = LET[who]; w = np.array([c["a"], c["a"], c["a"], c["C"], c["C"], c["z"], c["y"], (0, 0), c["z"] if two else (0, 0), c["y"] if two else (0, 0), LP[who]]); A = A[~np.isnan(A[:, 0, 0, 8, 0])] if two else np.nan_to_num(A); return np.einsum("btspj,ps->btj", A, w)
if __name__ == "__main__":
    for two in (0, 1):
        print("\nK moved by", "d and d* (one term more)" if two else "- D D - 2, as point 6 says")
        for who in "de":
            a, b = R(S, who, two), R(G, who, two); m = lambda x: (x.mean(0), x.std(0) / len(x) ** .5)
            for A, T in ((a, T0), (b, T1)): r, e = m(A); print(who, "  ".join("%g: %.2f %.2f (%.2f)" % (T[i], *r[i], e[i].max()) for i in range(len(T))))
            l0, l1 = np.log(T0), np.log(T1[3:]); sp = lambda y, l: CubicSpline(l, y, axis=1).integrate(l[0], l[-1]); p = sp(a, l0); q = CubicSpline(np.log(T1), b, axis=1).integrate(np.log(.9), np.log(1.6)); lam = .55; u = 1.6 * lam; from_ = b[:, -1]; from scipy.special import exp1; tail = np.exp(u) * exp1(u); tot = p.mean(0) + q.mean(0) + tail * from_.mean(0); qt = q + tail * from_; err = np.hypot(p.std(0) / len(p) ** .5, qt.std(0) / len(qt) ** .5); n = np.hypot(*tot); print("   ", who, "up to 0.9:", p.mean(0).round(2), " 0.9 to 1.6:", q.mean(0).round(2), " beyond:", (tail * from_.mean(0)).round(2), " together", tot.round(2), "+-", err.round(2), " |c|/|p| = %.2f +- %.2f" % (n, np.hypot(*(err * tot / n))))
