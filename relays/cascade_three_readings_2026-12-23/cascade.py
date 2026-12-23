#!/usr/bin/env python3
r"""The three readings of "cascade", run as PLAN.md fixes them. numpy, scipy, the standard library. python3 cascade.py

S = [[0,-1],[1,0]], U = L S = [[1,-1],[1,0]]; L = U S^-1, R = U^-1 S; SL(2, Z) = <S, U | S^4, S^2 = U^3>. In an irreducible unitary representation S^2 = e = +-1.
The signed sum of the four moves is H = c(L) L + c(R) R + h.c. = X T + T X*, with T = S (e = 1) or S = iT (e = -1), T an involution, and X diagonal with U.
EXACT BOUND, any dimension: <psi, H psi> = 2 Re sum_j x_j w_j, w_j = <psi_j, phi_j>, phi = T psi, over the eigenspaces of U; the only constraints are
sum |w_j| <= 1 and sum w_j real (then an involution with T psi = phi exists). Hence max H = 2 min over real t of max_j |x_j - i t|, and at the maximum
phi_j is parallel to psi_j on the active eigenspaces: with two active and w_j not real the sector is one irreducible representation of dimension 2.
"""
import itertools, sys
from collections import Counter, defaultdict
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import minimize, minimize_scalar
rng = np.random.default_rng(1223); W3 = np.exp(2j * np.pi / 3); D = np.pi / 180
mm = lambda A, B: (A[0] * B[0] + A[1] * B[2], A[0] * B[1] + A[1] * B[3], A[2] * B[0] + A[3] * B[2], A[2] * B[1] + A[3] * B[3])
iv = lambda A: (A[3], -A[1], -A[2], A[0])
L, R, E = (1, 1, 0, 1), (1, 0, 1, 1), (1, 0, 0, 1); MV = (L, R, iv(L), iv(R))
# ---------------------------------------------------------------- Q1: the rules
braid = mm(mm(L, iv(R)), L) == mm(mm(iv(R), L), iv(R)); q = mm(mm(L, iv(R)), L); four = mm(mm(q, q), mm(q, q)) == E
# angles in 24ths of a turn: a history sees only s = a + b (braid) and t = 4(2a - b) (fourth power); mirror: s, t in {0, 1/2}
sol = [(Fr(a, 24), Fr(b, 24)) for a in range(24) for b in range(24) if 2 * (a + b) % 24 == 0 and 8 * (2 * a - b) % 24 == 0]
cls = defaultdict(list)
for a, b in sol: cls[(a + b) % 1, 4 * (2 * a - b) % 1].append((a, b))
print("relations of SL(2, Z) hold: %s; mirror-symmetric rules: %d classes %s, each of %s angle pairs (the characters)" % (braid and four, len(cls), sorted((str(s), str(t)) for s, t in cls), sorted({len(v) for v in cls.values()})))
print("strictly L <-> R symmetric members (a = b), in turns: %s" % {str(tuple(map(str, k))): [str(a) for a, b in v if a == b] for k, v in cls.items()})
RULES = {"trivial": (0, 0), "A": (90, 90), "B": (15, -15), "C": (15, 165)}
# ---------------------------------------------------------------- Q2: does anything cancel
def layers(a, b, n):
    ph = [np.exp(1j * a * D), np.exp(1j * b * D), np.exp(-1j * a * D), np.exp(-1j * b * D)]; cur = {E: 1 + 0j}; cnt = {E: 1}; out = [(cur, cnt)]
    for _ in range(n):
        nx, nc = defaultdict(complex), defaultdict(int)
        for M, z in cur.items():
            for m, p in zip(MV, ph): k = mm(M, m); nx[k] += z * p; nc[k] += cnt[M]
        cur, cnt = dict(nx), dict(nc); out.append((cur, cnt))
    return out
N = 11; LAY = {}
for nm, (a, b) in RULES.items():
    LAY[nm] = layers(a, b, N); cur, cnt = LAY[nm][N]
    print("rule %-7s (%4d, %4d deg): after %d moves %d places; share of the %d histories left after cancelling %.4f; places wiped out %d" % (nm, a, b, N, len(cnt), 4 ** N, sum(abs(z) for z in cur.values()) / 4 ** N, sum(abs(z) < 1e-9 for z in cur.values())))
pos = Counter(); fr = [E]
for _ in range(12): fr = [mm(M, m) for M in fr for m in (L, R)]
print("forward moves only: %d histories of 12 moves reach %d places, so nothing ever meets" % (len(fr), len(set(fr))))
# ---------------------------------------------------------------- Q3: the exact maximum, sector by sector
def xs(a, b, e):
    v = np.array([1, W3, W3 ** 2]); p, q = np.exp(1j * a * D), np.exp(1j * b * D)
    return (p * v + q * v.conj()) if e == 1 else 1j * (p * v - q * v.conj())
def exact(a, b, e):
    x = xs(a, b, e); f = lambda t: np.abs(x - 1j * t).max(); t = minimize_scalar(f, bounds=(-4, 4), method="bounded", options={"xatol": 1e-13}).x; r = f(t); return 2 * r, [j for j in range(3) if abs(abs(x[j] - 1j * t) - r) < 1e-6], t, x
def rep2(a, b, e, act, t, x):                               # the two-dimensional sector: psi, phi on the two active lines, T their reflection
    y = np.array([x[j] - 1j * t for j in act]); w = y.conj() / np.abs(y); s = 0.5
    if abs((w * s).sum().imag) > 1e-6: return None
    psi = np.ones(2) / np.sqrt(2); phi = w * psi                # <psi_j, phi_j> = w_j / 2 (conjugate-linear in the first slot)
    d = psi - phi
    T = np.eye(2) - 2 * np.outer(d, d.conj()) / np.vdot(d, d)
    v = np.diag([[1, W3, W3 ** 2][j] for j in act]); return (T, v) if e == 1 else (1j * T, -v)
def group(gs):
    n = len(gs[0]); key = lambda M: tuple((np.round(M, 6) + 0.0).ravel().tolist()); seen = {key(np.eye(n, dtype=complex)): np.eye(n, dtype=complex)}; fr = list(seen.values())
    while fr and len(seen) < 3000:
        nx = []
        for M in fr:
            for g in gs:
                k = key(M @ g)
                if k not in seen: seen[k] = M @ g; nx.append(M @ g)
        fr = nx
    return list(seen.values())
def Hof(Sm, Um, a, b): l, r = Um @ np.linalg.inv(Sm), np.linalg.inv(Um) @ Sm; h = np.exp(1j * a * D) * l + np.exp(1j * b * D) * r; return h + h.conj().T, l, r
top = {}
for nm, (a, b) in RULES.items():
    if nm == "trivial": continue
    res = {e: exact(a, b, e) for e in (1, -1)}; mneg = {e: exact(a + 180, b + 180, e) for e in (1, -1)}; best = max(v[0] for v in list(res.values()) + list(mneg.values())); top[nm] = best; print("rule %s: largest |H| over all sectors %.6f (of 4)" % (nm, best))
    for sg, rr in ((1, res), (-1, mneg)):
        for e, (val, act, t, x) in rr.items():
            line = "   %s end, S^2 = %+d: %.6f, active eigenvalues of U: %d" % ("top" if sg == 1 else "bottom", e, val, len(act))
            if len(act) == 1: line += "; one-dimensional sector" + ("" if abs((x[act[0]] - 1j * t).imag) < 1e-6 else " (?)")
            if len(act) == 2:
                g = rep2(a + (0 if sg == 1 else 180), b + (0 if sg == 1 else 180), e, act, t, x); h, l, r = Hof(*g, a, b); G = group([l, r]); pr = {tuple((np.round(M / (np.linalg.det(M) ** 0.5), 5) + 0.0).ravel().tolist()) for M in G}; pr = len({min(k, tuple((-np.array(k) + 0.0).tolist()), key=str) for k in pr})
                line += "; two-dimensional sector: relations %s, eigenvalues of H %s, image of order %d, of order %d up to phases, irreducible %s, tr L = %s, tr R = %s, tr LR^-1 = %s" % (np.allclose(np.linalg.matrix_power(g[0], 4), np.eye(2)) and np.allclose(g[0] @ g[0], np.linalg.matrix_power(g[1], 3)), np.round(np.linalg.eigvalsh(h), 6).tolist(), len(G), pr, abs(sum(abs(np.trace(M)) ** 2 for M in G) / len(G) - 1) < 1e-9, *(np.round(np.trace(M), 4) + 0.0 for M in (l, r, l @ np.linalg.inv(r))))
            if len(act) == 3: line += "; a continuous family of sectors"
            if val > best - 1e-6 or len(act) != 1: print(line + ("   <-- the largest" if val > best - 1e-6 else ""))
# cross-check: a search over representations of dimension up to 5
def search(a, b, dmax=5, starts=3):
    out = []
    for d in range(1, dmax + 1):
        bd = 0
        for e in (1, -1):
            for k in range(d + 1):
                for n1 in range(d + 1):
                    for n2 in range(d + 1 - n1):
                        s = np.array([1] * k + [-1] * (d - k), complex) * (1 if e == 1 else 1j); u = e * np.array([1] * n1 + [W3] * n2 + [W3 ** 2] * (d - n1 - n2))
                        def f(p, vec=False):
                            Q, _ = np.linalg.qr((p[:d * d] + 1j * p[d * d:]).reshape(d, d)); return -np.abs(np.linalg.eigvalsh(Hof(Q @ np.diag(s) @ Q.conj().T, np.diag(u), a, b)[0])).max()
                        for _ in range(starts if d > 1 else 1): bd = max(bd, -(minimize(f, rng.normal(size=2 * d * d), method="BFGS", options={"maxiter": 60}).fun if d > 1 else f(rng.normal(size=2))))
        out.append(round(float(bd), 5))
    return out
for nm in "ABC": print("search over representations of dimension 1 to 4, rule %s: %s; exact %.5f" % (nm, search(*RULES[nm], dmax=4, starts=2), top[nm]))
# ---------------------------------------------------------------- Q4: on the histories themselves
for nm in RULES:
    m = [sum(abs(z) ** 2 for z in cur.values()) for cur, _ in LAY[nm]]; g = [(m[k] / m[k - 1]) ** 0.5 for k in range(1, N + 1)]; lead = max(abs(z) ** 2 for z in LAY[nm][N][0].values()) / m[N]; lead6 = max(abs(z) ** 2 for z in LAY[nm][6][0].values()) / m[6]
    print("rule %-7s on the histories themselves: growth per move %.4f, %.4f, %.4f (steps 7, 9, 11); largest share of one place %.4f at 6 moves, %.4f at %d" % (nm, g[6], g[8], g[10], lead6, lead, N))
# ---------------------------------------------------------------- reading 2
runs = Counter(); n = 200000; w = rng.integers(0, 2, n); ch = np.flatnonzero(np.diff(w)); ln = np.diff(ch); by_moves = float((ln == 1).mean())
def bysize(Q):
    c = t = 0
    for q_ in range(1, Q + 1):
        p = np.arange(1, q_ + 1); a, b = np.full(q_, q_), p.copy(); ok = np.gcd(p, q_) == 1; a, b = a[ok], b[ok]
        while len(a):                                           # digits of q/p, the last one (an end effect) left out
            d = a // b; r_ = a - d * b; inner = r_ > 0; c += int((d[inner] == 1).sum()); t += int(inner.sum()); a, b = b[inner], r_[inner]
    return c / t
sz = [bysize(Q) for Q in (200, 800, 2400)]
print("share of runs of length one: by number of moves %.4f (limit 1/2); by size of the matrix's entries %s (limit log2(4/3) = %.4f)" % (by_moves, [round(v, 4) for v in sz], np.log2(4 / 3)))
import random
from math import gcd
rd = random.Random(7)
for ex in (12, 60, 300):                                    # added after the first run: the limit is approached like 1/log(size)
    c = t = 0
    while t < 150000:
        q_ = rd.randrange(10 ** (ex - 1), 10 ** ex); p_ = rd.randrange(1, q_)
        if gcd(p_, q_) != 1: continue
        while q_ % p_: c += q_ // p_ == 1; t += 1; q_, p_ = p_, q_ % p_
    print("   the same by size, sampled at entries of about 10^%d: %.4f" % (ex, c / t))
# ---------------------------------------------------------------- reading 3
def end(word, x):
    for m in word[::-1]: x = x + 1 if m == 0 else x / (1 + x)
    return x / (1 + x)
sp_start, ends = 0, []
for _ in range(400): w_ = rng.integers(0, 2, 120); e_ = [end(w_, x0) for x0 in (0.01, 1.0, 50.0)]; sp_start = max(sp_start, max(e_) - min(e_)); ends.append(e_[0])
print("flow: over 400 histories of 120 moves, three starts end within %.1e of each other; the ends of different histories spread over [%.3f, %.3f], %d distinct" % (sp_start, min(ends), max(ends), len({round(v, 9) for v in ends})))
