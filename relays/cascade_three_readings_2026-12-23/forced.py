#!/usr/bin/env python3
"""PLAN_2.md: which rule does each phase on the record give? numpy, scipy, mpmath, sympy. python3 forced.py"""
from fractions import Fraction as Fr
import itertools, numpy as np, mpmath as mp
from scipy.optimize import minimize
rng = np.random.default_rng(5); PI = np.pi; I2 = np.eye(2); inv = np.linalg.inv
NAME = {(0, 0): "trivial", (12, 0): "A", (0, 12): "B", (12, 12): "C"}           # (a + b, 4(2a - b)) in 24ths of a turn
cl = lambda a, b: NAME.get(((a + b) % 24, 4 * (2 * a - b) % 24), "none of the four")
# ---- K1
mp.mp.dps = 30; eta = lambda t: mp.exp(mp.pi * 1j * t / 12) * mp.qp(mp.exp(2j * mp.pi * t)); t0 = mp.mpc("0.31", "0.9")
sq = lambda z: mp.exp(mp.log(z) / 2)
mL = eta(t0 + 1) / eta(t0); mR = eta(t0 / (t0 + 1)) / (sq(t0 + 1) * eta(t0)); th = lambda m: int(mp.nint(mp.arg(m) * 24 / (2 * mp.pi))) % 24
ok = max(abs(m - mp.expjpi(mp.mpf(th(m)) / 12)) for m in (mL, mR)) < 1e-20
print("K1 eta's phases on L, R in 24ths of a turn: %d, %d (exact: %s): rule %s; to the ninth power: rule %s" % (th(mL), th(mR), ok, cl(th(mL), th(mR)), cl(9 * th(mL), 9 * th(mR))))
# ---- K2: kernels exp(iS): L is multiplication by exp(-i pi x^2/..), R its Fourier conjugate; on the line, tested on Gaussians g_z = exp(i pi z x^2)
def lineL(z, c, k): return z + k, c
def lineR(z, c, k):                                         # R^k = free motion: z -> z/(1 + k z), amplitude (1 + k z)^(-1/2), the root continuous in time
    n = 400; ph = 1 + 0j; w = 1 + 0j
    for i in range(1, n + 1): v = 1 + k * z * i / n; r = np.sqrt(v / w + 0j); ph /= r; w = v
    return z / (1 + k * z), c * ph
def word(w, z):
    c = 1 + 0j
    for m, k in reversed(w): z, c = (lineL if m == "L" else lineR)(z, c, k)
    return z, c
z0 = 0.23 + 0.71j; b1, b2 = [("L", 1), ("R", -1), ("L", 1)], [("R", -1), ("L", 1), ("R", -1)]
za, ca = word(b1, z0); zb, cb = word(b2, z0); zc, cc = word(b1 * 4, z0)
print("K2 exp(iS) on Gaussian states: braid relation, same state %s, amplitude ratio %s; fourth power, same state %s, amplitude %s: rule %s" % (abs(za - zb) < 1e-9, np.round(ca / cb, 6), abs(zc - z0) < 1e-9, np.round(cc, 6), {(1, 1): "trivial", (-1, 1): "A", (1, -1): "B", (-1, -1): "C"}[int(round((ca / cb).real)), int(round(cc.real))]))
print("K3 the volume action: exp(-sigma Vol) is a positive weight, its phase part (Chern-Simons) is zero on record: no phase, no cancelling rule")
# ---- K4: unit quaternions: conjugation carries i -> i, j -> +-k (L) etc.; lifts exist with both relations?
sx, sy, sz = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex); q = [1j * sx, 1j * sy, 1j * sz]
rot = lambda ax, s: (I2 + s * q[ax]) / np.sqrt(2); found = set()
for (x, y) in itertools.permutations(range(3), 2):
    for s1, s2, e1, e2 in itertools.product((1, -1), repeat=4):
        l, r = e1 * rot(x, s1), e2 * rot(y, s2); m = l @ inv(r) @ l; n = inv(r) @ l @ inv(r)
        for s in (1, -1):
            if np.allclose(m, s * n):
                f = np.linalg.matrix_power(m, 4); found.add((s, int(round(f[0, 0].real))))
print("K4 lifts of quarter turns at the common point: (braid sign, fourth power) over all choices of lift: %s: the braid sign is the choice of R's lift, the fourth power never fails" % sorted(found))
# ---- K5: histories of L and T = LP; relations of GL(2, Z) in P = L^-1 T, R = P L P
L, P = np.array([[1, 1], [0, 1]]), np.array([[0, 1], [1, 0]]); T = L @ P; R = P @ L @ P; iv = lambda M: np.round(inv(M)).astype(int); q4 = L @ iv(R) @ L
assert (P @ P == I2).all() and (R == [[1, 0], [1, 1]]).all() and (q4 == iv(R) @ L @ iv(R)).all() and (np.linalg.matrix_power(q4, 4) == I2).all() and (T @ T == L @ R).all()
C = {}
for a in range(24):
    for c in range(24):
        u, r = 2 * (c - a) % 24, (2 * c - a) % 24; s, t = (a + r) % 24, 4 * (2 * a - r) % 24
        if {u, s, t} <= {0, 12}: C.setdefault((u, s, t), []).append((a, c, r))
print("K5 rules on histories of L and T: %d classes; (swap twice, braid, fourth power) -> rule on L, R: %s" % (len(C), {k: cl(v[0][0], v[0][2]) for k, v in sorted(C.items())}))
# largest sectors. GL(2, Z) = <P, S, U>: P S P = S^-1, P U P = U^-1, S^2 = U^3 = e
W = np.exp(2j * PI / 3)
def build(e, mults, Q):
    """D_6 side in blocks (P, U); D_4 side as (P, S) in another frame that has the same P, moved by Q commuting with P"""
    n1, n2, n3, k = mults; blk_P, blk_U = [], []
    for _ in range(n1): blk_P.append(np.eye(1)); blk_U.append(np.eye(1) * e)
    for _ in range(n2): blk_P.append(-np.eye(1)); blk_U.append(np.eye(1) * e)
    for _ in range(n3): blk_P.append(np.array([[1, 0], [0, -1]])); blk_U.append(e * np.array([[W.real, -W.imag], [W.imag, W.real]]))
    d = n1 + n2 + 2 * n3; Pm, Um = np.zeros((d, d), complex), np.zeros((d, d), complex); i = 0
    for p, u in zip(blk_P, blk_U): m = len(p); Pm[i:i + m, i:i + m] = p; Um[i:i + m, i:i + m] = u; i += m
    pl = [j for j in range(d) if Pm[j, j].real > 0]; mi = [j for j in range(d) if Pm[j, j].real < 0]; S0 = np.zeros((d, d), complex)
    if e == 1:                                              # S commutes with P: signs, k of them minus
        for j in range(d): S0[j, j] = -1 if (k >> j) & 1 else 1
    else:                                                   # S exchanges P's two halves
        if len(pl) != len(mi): return None
        for x, y in zip(pl, mi): S0[y, x], S0[x, y] = 1, -1
    G = np.zeros((d, d), complex); c = 0
    for ix in (pl, mi):
        m = len(ix)
        if m: M = Q[c:c + 2 * m * m]; c += 2 * m * m; q_, _ = np.linalg.qr((M[:m * m] + 1j * M[m * m:]).reshape(m, m)); G[np.ix_(ix, ix)] = q_
    return Pm, G @ S0 @ G.conj().T, Um
def Hm(rep, a, c, g): p, s, u = rep; l = u @ inv(s); t = l @ p; h = np.exp(2j * PI * a / 24) * l + g * np.exp(2j * PI * c / 24) * t; return h + h.conj().T, l, t
def best(a, c, g, dmax=4, starts=2):
    out = []
    for e in (1, -1):
        for n1, n2, n3 in itertools.product(range(dmax + 1), repeat=3):
            d = n1 + n2 + 2 * n3
            if not 1 <= d <= dmax: continue
            for k in (range(2 ** d) if e == 1 else (0,)):
                if build(e, (n1, n2, n3, k), rng.normal(size=2 * d * d + 8)) is None: continue
                f = lambda Q: -np.abs(np.linalg.eigvalsh(Hm(build(e, (n1, n2, n3, k), Q), a, c, g)[0])).max()
                b = min((minimize(f, rng.normal(size=2 * d * d), method="BFGS", options={"maxiter": 40}) for _ in range(starts if d > 1 else 1)), key=lambda r: r.fun); out.append((round(-b.fun, 5), d, e, (n1, n2, n3, k), b.x))
    m = max(o[0] for o in out); lo = min(o[1] for o in out if o[0] > m - 1e-4); return m, lo, [o for o in out if o[0] > m - 1e-4 and o[1] == lo]
for key, v in sorted(C.items()):
    if key == (0, 0, 0): continue
    a, c, _ = v[0]
    for g in (0.25, 0.5, 1, 2, 4):
        m, lo, tops = best(a, c, g, dmax=3 if g != 1 else 4); inv_ = set()
        for o in tops: h, l, t = Hm(build(o[2], o[3], o[4]), a, c, g); inv_.add((o[2], *(tuple(np.round([np.trace(x).real, np.trace(x).imag], 2) + 0.0) for x in (l, t, l @ t))))
        print("   rule %s, strength of the tick %.2f: largest %.4f of %.2f, first in dimension %d; distinct sectors there %d%s" % (key, g, m, 2 + 2 * g, lo, len(inv_), ": |tr L|, |tr T| = %s" % sorted({(round(float(np.hypot(*x[1])), 2), round(float(np.hypot(*x[2])), 2)) for x in inv_})))
