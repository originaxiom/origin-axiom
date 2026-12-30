#!/usr/bin/env python3
"""Q0281, recomputed by sm2 from the card's definitions alone. numpy.
python3 sm2_Q0281_gas.py [--control]   (the control leaves the self-pairs in the energy; the insertion fails where d is not nought, and it exits 1)"""
import sys, math, numpy as np
CONTROL = "--control" in sys.argv
SL = [(1, 0), (0, 1), (1, 2)]; I3 = np.array([[abs(a[0] * b[1] - a[1] * b[0]) for b in SL] for a in SL], float)
def gas(I, k, N, top):                                      # all n up to top in each type: chances, and the counts
    d = np.diag(I); r = len(I); g = np.meshgrid(*[np.arange(top + 1.)] * r, indexing="ij"); lf = np.array([math.lgamma(i + 1) for i in range(top + 1)]); e = 0
    for i in range(r): sh = [1] * r; sh[i] = -1; e = e + g[i] * math.log(N) - lf.reshape(sh) + (0 if CONTROL else k * d[i] * g[i] / (2 * N))
    for i in range(r):
        for j in range(r): e = e - k * I[i, j] * g[i] * g[j] / (2 * N)
    e -= e.max(); p = np.exp(e); return p / p.sum(), g
def WR(p, g, a, k, N): X = sum(k * q * h / N for q, h in zip(a, g)); W = (p * np.exp(-X)).sum(); m = (p * X).sum(); return W, math.log(W) + m, X
def rest(I, k):
    x = np.ones(len(I))
    for _ in range(4000): x = .5 * x + .5 * np.exp(-k * I @ x)
    return x
if __name__ == "__main__":
    bad = []
    def say(ok, t): print("DECISIVE: %s: %s" % (t, "yes" if ok else "NO"), flush=True); bad.append(not ok)
    say((I3 == [[0, 1, 2], [1, 0, 1], [2, 1, 0]]).all(), "the crossings of (1,0), (0,1), (1,2)")
    worst = w2 = 0
    for I, k, N, top in ((I3, .7, 6., 45), (np.array([[2., 1, 3], [1, 0, 1], [3, 1, 4]]), .4, 5., 45), (np.array([[1., 2], [2, 3]]), 1.3, 9., 80)):
        p, g = gas(I, k, N, top); m = np.array([(p * h).sum() / N for h in g])
        for i in range(len(I)): W, R, X = WR(p, g, I[i], k, N); worst = max(worst, abs(m[i] - W), abs(math.log(m[i]) + k * I[i] @ m - R)); R2 = WR(p, g, 2 * I[i], k, N)[1]; v = (p * np.exp(-2 * X)).sum() - W * W; w2 = max(w2, abs(R2 - 2 * R - math.log(1 + v / W ** 2)))
    print("insertion and size law off by %.0e, the doubling law by %.0e (three gases, two with self-crossings)" % (worst, w2)); say(worst < 1e-10, "m = W on every row and log m = - k I m + R"); say(w2 < 1e-10, "R(2a) - 2 R(a) = log(1 + Var/W^2) above nought")
    I, k = I3, .9; x = rest(I, k); H = np.diag(1 / x) + k * I; Hi = np.linalg.inv(H); lim = np.array([k * k * a @ Hi @ a / 2 for a in I]); dl = Hi @ lim; got = []
    for N, top in ((20., 60), (40., 95), (80., 160)): p, g = gas(I, k, N, top); m = np.array([(p * h).sum() / N for h in g]); got.append((N * np.array([WR(p, g, a, k, N)[1] for a in I]), N * (m - x)))
    ext = [(8 * got[2][j] - 6 * got[1][j] + got[0][j]) / 3 for j in (0, 1)]; print("k = 0.9: N R at N = 20, 40, 80: %s; carried on %s; by hand %s\n   N (m - x): carried on %s; by hand %s" % ([q[0].round(4).tolist() for q in got], ext[0].round(4).tolist(), lim.round(4).tolist(), ext[1].round(4).tolist(), dl.round(4).tolist())); say(abs(ext[0] / lim - 1).max() < .01 and abs(ext[1] / dl - 1).max() < .01 and np.linalg.eigvalsh(H).min() > 0, "N R goes to k^2 a H^-1 a/2, and N (m - x) to H^-1 of it")
    k = 1e-4; x = rest(I, k); Hi = np.linalg.inv(np.diag(1 / x) + k * I); dl = Hi @ np.array([a @ Hi @ a / 2 for a in I]) * 2; print("small k: 2 N (m - x)/k^2 = %s, 2 N shift of the sizes/k^3 = %s" % (dl.round(3).tolist(), (I @ dl).round(3).tolist())); say(abs(dl - [5, 2, 5]).max() < .01 and abs(I @ dl - [12, 10, 12]).max() < .03, "(5, 2, 5) and (12, 10, 12)")
    p, g = gas(I3, .7, 6., 45); m = np.array([(p * h).sum() / 6. for h in g]); a = I3[0]; q = [(s, WR(p, g, s * a, .7, 6.)[1] / s) for s in (1, 4, 16, 64, 256, 1024, 4096)]; EX = .7 * a @ m; print("R(s a)/s for s = 1, 4, .. 4096: %s; the gap times s at the end %.3f, minus the log of the chance of none %.3f, going to E X = %.5f; of the first order at last, and below it always" % ([round(float(v), 5) for _, v in q], (EX - q[-1][1]) * 4096, -math.log(p[:, 0, 0].sum()), EX)); say(all(v < EX for _, v in q) and abs(q[-1][1] / EX - 1) < .002 and all(b[1] > c[1] for b, c in zip(q[1:], q[:-1])), "R grows like E X and never reaches it, so it is no integral along the way")
    sys.exit(1 if any(bad) else 0)
