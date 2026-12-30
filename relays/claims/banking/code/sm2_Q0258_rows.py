#!/usr/bin/env python3
"""Q0258, recomputed by sm2 from the card's definitions alone. Standard library and numpy.
python3 sm2_Q0258_rows.py [--control]   (the control moves c by 0.001 and halves one norm: the script then exits 1)"""
import sys, math, cmath, numpy as np
from concurrent.futures import ThreadPoolExecutor
CONTROL = "--control" in sys.argv; PI = math.pi; NT = 34
# ---- theta constants and the Weierstrass function
def thetas(tau):
    q = lambda e: cmath.exp(1j * PI * tau * e); n = range(-14, 15); return sum(q((k + .5) ** 2) for k in n), sum(q(k * k) for k in n), sum((-1) ** k * q(k * k) for k in n)
def g23(tau):
    a, b, c = (t ** 4 for t in thetas(tau)); e = [PI ** 2 / 3 * (b + c), PI ** 2 / 3 * (a - c), -PI ** 2 / 3 * (a + b)]; return -4 * (e[0] * e[1] + e[0] * e[2] + e[1] * e[2]), 4 * e[0] * e[1] * e[2]
def wp_at(z, tau):                                          # wp and wp' by the sum over rows
    s = lambda w: PI / cmath.sin(PI * w); p = s(z) ** 2 - PI ** 2 / 3; d = -2 * PI ** 3 * cmath.cos(PI * z) / cmath.sin(PI * z) ** 3
    for m in range(1, 12):
        for sg in (1, -1): p += s(z + sg * m * tau) ** 2; d += -2 * PI ** 3 * cmath.cos(PI * (z + sg * m * tau)) / cmath.sin(PI * (z + sg * m * tau)) ** 3
        p -= 2 * s(m * tau) ** 2
    return p, d
# ---- the equation y'' + (wp/4 + c) y = 0
class Uni:
    def __init__(self, tau, c):
        self.tau, self.c = tau, c; g2, g3 = g23(tau); N = 60; a = [0j] * (N + 2); a[2] = g2 / 20; a[3] = g3 / 28      # wp = z^-2 + sum a_k z^(2k-2)
        for k in range(4, N + 2): a[k] = 3 / ((2 * k + 1) * (k - 3)) * sum(a[m] * a[k - m] for m in range(2, k - 1))
        Q = [0j] * (N + 1); Q[1] = c                         # wp/4 + c = 1/(4 z^2) + sum_j Q_j z^(2j-2)
        for k in range(2, N + 1): Q[k] += a[k] / 4
        f = [1 + 0j]; g = [0j]                               # y1 = z^(1/2) sum f_j z^2j ; y2 = y1 log z + z^(1/2) sum g_j z^2j
        for j in range(1, N): f.append(-sum(Q[i] * f[j - i] for i in range(1, j + 1)) / (2 * j) ** 2); g.append((-sum(Q[i] * g[j - i] for i in range(1, j + 1)) - 4 * j * f[j]) / (2 * j) ** 2)
        self.f, self.g = np.array(f), np.array(g)
    def frob(self, z, lg):                                   # (y1, y2; y1', y2') at z with the given log z
        j = np.arange(len(self.f)); p = z ** (2 * j); F, G = (self.f * p).sum(), (self.g * p).sum(); dF, dG = (2 * j * self.f * p).sum() / z, (2 * j * self.g * p).sum() / z; r = cmath.exp(lg / 2); y1 = r * F; d1 = r * (dF + F / (2 * z))
        return np.array([[y1, y1 * lg + r * G], [d1, d1 * lg + y1 / z + r * (dG + G / (2 * z))]])
    def go(self, Y, z, w):                                   # carry solutions from z to w in straight steps, Taylor
        while abs(w - z) > 1e-15:
            near = min(abs(z - m - n * self.tau) for m in range(-3, 4) for n in range(-2, 3)); h = w - z; h = h if abs(h) <= near / 4 else h / abs(h) * near / 4; p, d = wp_at(z, self.tau); g2, _ = g23(self.tau); P = [p, d]
            for k in range(NT): P.append((6 * sum(P[i] * P[k - i] for i in range(k + 1)) - (g2 / 2 if k == 0 else 0)) / ((k + 1) * (k + 2)))
            V = np.array(P) / 4; V[0] += self.c; T = [Y[0], Y[1]]
            for k in range(NT): T.append(-sum(V[i] * T[k - i] for i in range(k + 1)) / ((k + 1) * (k + 2)))
            Y = np.array([sum(T[k] * h ** k for k in range(NT + 2)), sum(k * T[k] * h ** (k - 1) for k in range(1, NT + 2))]); z += h
        return Y
    def mono(self):                                          # the turns along 1 and tau, both from the point b0, which lies above 0 and to the right
        b0 = .3 + .3j; Y0 = self.frob(b0, cmath.log(b0)); inv = np.linalg.inv(Y0); return [inv @ self.go(Y0, b0, b0 + w) for w in (1, self.tau)]
def cond(tau, c): A, B = Uni(tau, c).mono(); return [np.trace(A), np.trace(B), np.trace(A @ B)], A, B
def find(tau, c):
    F = lambda c: np.array([t.imag for t in cond(tau, c)[0]])
    for _ in range(12):
        v = F(c); h = 1e-5; J = np.array([(F(c + h) - F(c - h)) / (2 * h), (F(c + 1j * h) - F(c - 1j * h)) / (2 * h)]).T; s = np.linalg.lstsq(J, -v, rcond=None)[0]; c += s[0] + 1j * s[1]
        if abs(s).max() < 1e-13: break
    return c, abs(F(c)).max()
def accessory(tau):
    c = 0j
    way = [1j * (1 + (tau.imag - 1) * k / 12) for k in range(1, 13)] + ([tau.real * k / 6 + 1j * tau.imag for k in range(1, 7)] if tau.real else [])
    for t in way: c, e = find(t, c)
    return c, e
# ---- quadrature over the Dirichlet cell less a horoball
def grid(tau, L, U, nth=20, nr=26):
    near = [m + n * tau for m in range(-3, 4) for n in range(-3, 4) if (m, n) != (0, 0)]; edge = lambda t: min((abs(w) ** 2 / 2 / (w.conjugate() * cmath.exp(1j * t)).real for w in near if (w.conjugate() * cmath.exp(1j * t)).real > 1e-12))
    who = lambda t: min(((abs(w) ** 2 / 2 / (w.conjugate() * cmath.exp(1j * t)).real, i) for i, w in enumerate(near) if (w.conjugate() * cmath.exp(1j * t)).real > 1e-12))[1]; cuts = [0.]; T = np.linspace(0, PI, 721)
    for a, b in zip(T[:-1], T[1:]):
        if who(a + 1e-9) != who(b - 1e-9):
            wa = who(a + 1e-9)
            for _ in range(50): m = (a + b) / 2; a, b = (m, b) if who(m) == wa else (a, m)
            cuts.append(a)
    cuts.append(PI); parts = []
    for a, b in zip(cuts[:-1], cuts[1:]): k = max(1, math.ceil((b - a) / .45)); parts += [(a + (b - a) * i / k, a + (b - a) * (i + 1) / k) for i in range(k)]
    x, w = np.polynomial.legendre.leggauss(nth); u, v = np.polynomial.legendre.leggauss(nr); zz, ww = [], []
    j = np.arange(len(U.f))
    def r0(t):                                               # - Re log z - Re (G/F) = L on the ray: W = log z + G/F
        a, b = -40., math.log(edge(t)); h = lambda s: -s - ((lambda p: (U.g * p).sum() / (U.f * p).sum())(cmath.exp(s + 1j * t) ** (2 * j))).real - L; b = min(b, math.log(.9)); a = -L - 3
        for _ in range(60): m = (a + b) / 2; a, b = (m, b) if h(m) > 0 else (a, m)
        return a
    for a, b in parts:
        for xi, wi in zip(x, w):
            t = (a + b) / 2 + (b - a) / 2 * xi; lo, hi = r0(t), math.log(edge(t)); s = (lo + hi) / 2 + (hi - lo) / 2 * u; r = np.exp(s); zz.append(r * cmath.exp(1j * t)); ww.append(wi * (b - a) / 2 * v * (hi - lo) / 2 * r * r)
    z = np.concatenate(zz); w = np.concatenate(ww); return np.concatenate([z, -z]), np.concatenate([w, w])
C1 = np.eye(2, dtype=complex); Ci = np.diag([1j, -1j]); Cj = e = np.array([[0, 1], [-1, 0]], complex); Ck = Ci @ Cj; CH = [C1, Ci, Cj, Ck]; D = [Cj, Ci, Ck]; ECI = np.linalg.inv(np.array([(e @ c).reshape(4) for c in CH])); SEC = {"up": (1, -4), "down": (1, 2), "lepton": (-3, 6)}
def frame(tau):
    c, err = accessory(tau); c = c + (.001 if CONTROL else 0); tr, A, B = cond(tau, c); real = max(abs(t.imag) for t in tr); U = Uni(tau, c); x, y, z = (abs(t.real) for t in tr); mark = abs(x * x + y * y + z * z - x * y * z)
    beta = [(m[1, 1] / m[1, 0]).real for m in (A, B)]     # (y1, y2) goes to (y1, y2) M, so W = y2/y1 goes to (M01 + M11 W)/(M00 + M10 W)
    while True:
        t = sorted((x, y, z)); n = t[0] * t[1] - t[2]
        if n >= t[2] - 1e-9: break
        x, y, z = t[0], t[1], n
    m = t[0]; return dict(tau=tau, c=c, real=real, mark=mark, beta=beta[0], dbeta=abs(beta[0] - beta[1]), m=m, U=U, L={"L_max": PI / m - beta[0], "L_2": PI - beta[0]}, th=thetas(tau))
def higgs(fr): a, b, c = fr["th"]; S = -a * a * (b ** 4 + c ** 4) * Ci + c * c * (a ** 4 + b ** 4) * Cj + 1j * b * b * (a ** 4 - c ** 4) * Ck; return S, e @ S.conj() @ e.T
def couplings(fr, pts, gr, sector, Ss):
    """singular values, shape (readings, lines, 3); pts = [(j, k, N)], Ss = [S] for all lines, or a list per line"""
    tau = fr["tau"]; z, w = gr; q, q1 = SEC[sector]; M = np.arange(-5, 6); th = math.prod; pr = PI * fr["th"][0] * fr["th"][1] * fr["th"][2]; n = np.arange(12); t1 = 2 * ((-1.) ** n * np.exp(1j * PI * tau * (n + .5) ** 2) * np.sin((2 * n + 1) * PI * z[:, None])).sum(1); ez = np.exp(2j * PI * np.multiply.outer(M, z)); out = []
    def T(a, b):                                             # T_{a,b} at 0 and at all z; a brought to [-1/2, 1/2) by whole steps, which changes nothing
        a = (a + .5) % 1 - .5; k = M + a; co = np.exp(2j * PI * (tau * k * k + k * b)); return co.sum(), (co @ ez) * np.exp(2j * PI * a * z)
    def one(i):
        j, k, N = pts[i]; v = []
        for s in (q, q1):
            x1, x2 = s * j / N, 2 * s * k / N; p, r = T(x1, x2), T(x1 + .5, x2); v.append((np.array([p[0], -1j * r[0]]), np.array([p[1], -1j * r[1]])))
        u = []
        for s, c in enumerate(CH):
            E = e @ c; R = v[0][0] @ E @ v[1][0] / pr
            if abs(R) < 1e-12: u.append(0); continue
            P = sum(E[a, b] * v[0][1][a] * v[1][1][b] for a in (0, 1) for b in (0, 1) if E[a, b] != 0) / t1; nrm = (abs(P / R) ** 2 * w).sum(); nrm *= .5 if CONTROL and s == 1 else 1; u.append(math.sqrt(nrm) * R)
        Mx = (ECI @ np.array(u)).reshape(2, 2); return [np.linalg.svd(np.array([[((a.T @ e @ S @ b) * Mx).sum() for b in D] for a in D]), compute_uv=False)[::-1] for S in (Ss if Ss[0] is not None and not isinstance(Ss[0], list) else Ss[1][i])]
    with ThreadPoolExecutor(4) as p: return np.array(list(p.map(one, range(len(pts))))).transpose(1, 0, 2)
def lines(N):
    s = set()
    for j in range(N):
        for k in range(N):
            if math.gcd(math.gcd(j, k), N) == 1: s.add(min((j, k), (-j % N, -k % N)))
    return [(j, k, N) for j, k in sorted(s)]
if __name__ == "__main__":
    import os; os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); bad = []
    def say(ok, t): print("DECISIVE: %s: %s" % (t, "yes" if ok else "NO"), flush=True); bad.append(not ok)
    F = {t: frame(t) for t in (.35 + 2.75j, -.45 + 3.05j, 3.5j, 3.1j, 1.6j, .5 + 2.4j)}
    for f in F.values(): print("tau %s: c = %.12f%+.12fi, traces real to %.0e, Markov to %.0e, beta %.10f (the two agree to %.0e), least trace %.8f, L_max %.8f, L_2 %.8f" % (f["tau"], f["c"].real, f["c"].imag, f["real"], f["mark"], f["beta"], f["dbeta"], f["m"], f["L"]["L_max"], f["L"]["L_2"]))
    say(max(f["real"] for f in F.values()) < 1e-9, "the turns are real at all six points")
    G = {(t, h): grid(t, F[t]["L"][h], F[t]["U"]) for t in F for h in ("L_max", "L_2")}; ORD = [5, 10] + list(range(13, 31)); pts = [l for N in ORD for l in lines(N)]; N = np.array([l[2] for l in pts]); print("lines:", len(pts), "of order 5:", (N == 5).sum(), "with 3 | N:", (N % 3 == 0).sum()); say(len(pts) == 3672, "3672 lines")
    R1, R2, tag, least = [], [], [], 1
    for t in (.35 + 2.75j, -.45 + 3.05j):
        for h in ("L_max", "L_2"):
            S = higgs(F[t]); d = couplings(F[t], pts, G[t, h], "down", list(S)); l = couplings(F[t], pts, G[t, h], "lepton", list(S)); R2.append((l[:, :, 1] / l[:, :, 2]) / (d[:, :, 1] / d[:, :, 2])); R1.append((d[:, :, 0] / d[:, :, 2]) / (l[:, :, 0] / l[:, :, 2])); least = min(least, (d[:, :, 0] / d[:, :, 2]).min(), (l[:, :, 0] / l[:, :, 2]).min()); tag += [(t, h, "S"), (t, h, "S~")]
    R1, R2 = np.log(np.concatenate(R1)), np.log(np.concatenate(R2)); five = max(abs(R1[:, N == 5]).max(), abs(R2[:, N == 5]).max()); print("least ratio of all %.1e; order 5, greatest |log R| %.1e" % (least, five)); say(five < 1e-8, "order 5: R1 = R2 = 1"); say(least > 1e-12, "nothing dropped")
    three, other = R2[:, N % 3 == 0].ravel(), R2[:, (N % 3 != 0) & (N != 5)].ravel(); gap = lambda a, b: (lambda x: abs(np.searchsorted(np.sort(a), x, "right") / len(a) - np.searchsorted(np.sort(b), x, "right") / len(b)).max())(np.concatenate([a, b])); L3 = math.log(3)
    print("values: %d with 3 | N, %d without; median of log R2 %.4f (R2 = %.3f) and %.4f; within 0.1 of log 3: %.1f and %.1f %%; above log 3: %.1f and %.1f %%; largest gap %.4f" % (len(three), len(other), np.median(three), math.exp(np.median(three)), np.median(other), 100 * (abs(three - L3) < .1).mean(), 100 * (abs(other - L3) < .1).mean(), 100 * (three > L3).mean(), 100 * (other > L3).mean(), gap(three, other)))
    say(abs(np.median(three) - L3) > .5, "3 | N: the median of log R2 is more than 0.5 from log 3"); say(gap(three, other) < .1, "the largest gap between the two distributions is below 0.1")
    for i, g in enumerate(tag): a, b = R2[i][N % 3 == 0], R2[i][(N % 3 != 0) & (N != 5)]; print("   %s %s %s: medians %.4f %.4f, gap %.4f" % (*g, np.median(a), np.median(b), gap(a, b)))
    for nm, sel in (("orders to 21", N <= 21), ("orders from 22", N > 21), ("9 | N", N % 9 == 0), ("3 | N, not 9", (N % 3 == 0) & (N % 9 != 0))): a, b = R2[:, sel & (N % 3 == 0)].ravel(), other if "9" in nm else R2[:, sel & (N % 3 != 0) & (N != 5)].ravel(); print("   %s: medians %.4f %.4f, gap %.4f" % (nm, np.median(a), np.median(b), gap(a, b)))
    nine, tw = lines(9), lines(12); a = np.array([couplings(F[3.5j], nine, G[3.5j, h], "lepton", list(higgs(F[3.5j]))) for h in ("L_max", "L_2")]); r = a[..., 0] / a[..., 2]; print("order 9: %d lines, m1/m3 of the lepton from %.3e to %.3e" % (len(nine), r.min(), r.max())); say(len(nine) == 36 and r.min() > 1e-8, "order 9: the electron is not massless on any line")
    a = np.array([couplings(F[3.1j], tw, G[3.1j, h], "lepton", list(higgs(F[3.1j]))) for h in ("L_max", "L_2")]); r = a[..., 0] / a[..., 2]; print("order 12: %d lines, m1/m3 at most %.1e" % (len(tw), r.max())); say(len(tw) == 48 and r.max() < 1e-12, "order 12: the electron is massless on every line")
    tie = {(3, 0): 2, (0, 3): 1, (3, 3): 3}; p15 = [(j, k, 6) for j in range(6) for k in range(6) if ((-3 * j) % 6, (3 * k) % 6) in tie]; Ss = [[CH[tie[(-3 * j) % 6, (3 * k) % 6]]] for j, k, _ in p15]; w0 = w1 = 0
    for t in (1.6j, .5 + 2.4j):
        for h in ("L_max", "L_2"):
            for s in SEC: a = couplings(F[t], p15, G[t, h], s, [None, Ss])[0]; w0 = max(w0, (a[:, 0] / a[:, 2]).max()); w1 = max(w1, abs(a[:, 1] / a[:, 2] - 1).max())
    rng = np.random.default_rng(258); t = .5 + 2.4j; rh = [sum(x * y for x, y in zip(rng.normal(size=3) + 1j * rng.normal(size=3), CH[1:])) for _ in range(4)]; Gr = [grid(t, F[t]["L"]["L_max"] + x, F[t]["U"]) for x in (.0, .37, 1.9)]; i5 = i12 = 0   # any Higgs of the form, other horoballs, another tau
    for g in Gr:
        a, b = (couplings(F[t], lines(5), g, x, rh) for x in ("lepton", "down")); i5 = max(i5, abs(a / a[:, :, 2:] - b / b[:, :, 2:]).max()); a = couplings(F[t], tw, g, "lepton", rh); i12 = max(i12, (a[:, :, 0] / a[:, :, 2]).max())
        for s in SEC: a = couplings(F[t], p15, g, s, [None, Ss])[0]; w0 = max(w0, (a[:, 0] / a[:, 2]).max()); w1 = max(w1, abs(a[:, 1] / a[:, 2] - 1).max())
    print("four chosen at random for the Higgs, three horoballs, tau %s: order 5, lepton less down at most %.1e; order 12, m1/m3 at most %.1e" % (t, i5, i12)); say(max(i5, i12) < 1e-12, "the identities of orders 5 and 12 hold for any Higgs of the form")
    f = lambda t: (lambda a, b, c: np.array([-a * a, -c * c, 1j * b * b]) / (a * b * c))(*thetas(t)); h = 1e-4; t = .35 + 2.75j; q = cmath.exp(2j * PI * t); E2 = 1 - 24 * sum(n * q ** n / (1 - q ** n) for n in range(1, 30)); a, b, c = thetas(t); hs = 12 * a * b * c * ((8 * (f(t + h) - f(t - h)) - f(t + 2 * h) + f(t - 2 * h)) / (12 * h) / (2j * PI) + E2 / 24 * f(t)); given = np.array([-a * a * (b ** 4 + c ** 4), c * c * (a ** 4 + b ** 4), 1j * b * b * (a ** 4 - c ** 4)])
    print("the Higgs against 12 th2 th3 th4 times the Serre derivative at weight -1/2: off by %.1e" % (abs(hs - given).max() / abs(given).max()))
    print("row 315: %d points, m1/m3 at most %.1e, m2/m3 from 1 at most %.1e" % (len(p15), w0, w1)); say(len(p15) == 27 and max(w0, w1) < 1e-10, "row 315: m1 = 0 and m2 = m3 at all 27 points"); sys.exit(1 if CONTROL and any(bad) else 0)
