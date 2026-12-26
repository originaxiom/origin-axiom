"""B2073, section 1, with no census program: A, B in SL(2, C) for the two records, T a mirror motion z -> U conj(z).
T A T^-1 = +-h(A), T B T^-1 = +-h(B).  Start at the open end (trace of l = -2), then close it up by the angle phi of T T
round the axis, from 0 to 2 pi / n.  Volume: layered tetrahedra on the run done twice, halved.  Floating point, no enclosure."""
import sys
import numpy as np
from itertools import product
from scipy.optimize import least_squares
from words import lift, inv, l, red, app, comp, L, LP, mul, rho
np.seterr(all="ignore")
def word(w, M, Mi):
    r = np.eye(2, dtype=complex)
    for x in w: r = r @ (M[x] if x > 0 else Mi[-x])
    return r
I2 = lambda m: np.array([[m[1, 1], -m[0, 1]], [-m[1, 0], m[0, 0]]])
def pair(x, y, z):
    """matrices with traces x, y, z of a, b, ab"""
    t = (z + np.sqrt(z * z - 4 + 0j)) / 2                 # ab = diag(t, 1/t) up to a frame
    C = np.array([[t, 0], [0, 1 / t]])
    p = (y - x / t) / (t - 1 / t)                          # a = [[p', q], [1, s]]; tr(a^-1 ab) = y
    s = p; pp = x - s
    A = np.array([[pp, pp * s - 1], [1, s]])
    return A, I2(A) @ C
def D(z):
    if abs(z) < 1e-14 or abs(1 - z) < 1e-14 or not np.isfinite(z): return 0.0
    if abs(z) > 1: return -D(1 / z)
    if abs(1 - z) < abs(z) and z.real > .5: return -D(1 - z)
    u = -np.log(1 - z); s = 0; B = BER; f = u; s = u
    s = sum(B[k] * u ** (k + 1) / FAC[k + 1] for k in range(len(B)))
    return float(s.imag + np.angle(1 - z) * np.log(abs(z)))
from fractions import Fraction
from math import comb, factorial
b = [Fraction(1)]
for m in range(1, 40): b.append(-sum(comb(m + 1, k) * b[k] for k in range(m)) / (m + 1))
BER = [float(v) for v in b]; FAC = [float(factorial(k)) for k in range(42)]
def stages(bits):
    """bases met along the run done twice, each with g, f(l) = g l^+-1 g^-1, and its sense"""
    f = {1: (1,), 2: (2,)}; sg = 1; out = []
    for b_ in bits + bits:
        f = comp(f, LP if b_ else L); sg = -sg if b_ else sg
        w = app(f, l); c = []
        while w[0] == -w[-1]: c.append(w[0]); w = w[1:-1]
        g = tuple(c); goal = l if sg == 1 else inv(l); k = 0
        while w != goal: g += (w[0],); w = w[1:] + (w[0],); k += 1; assert k < 9
        out.append((f[1], f[2], g, sg))
    return out
def mob(M, v): return M @ v
def cr(p, q, r, s):
    d = lambda u, v: u[0] * v[1] - u[1] * v[0]
    return d(p, r) * d(q, s) / (d(p, s) * d(q, r))
class Run:
    def __init__(s, bits):
        s.bits = bits; s.h = lift(bits); s.st = stages(bits)
        A, B = rho(s.h[1]), rho(s.h[2])
        k = 1; t = {i: (i,) for i in (1, 2)}
        cur = tuple(rho(t[i])[1] for i in (1, 2)); w = dict(s.h)
        while tuple(rho(w[i])[1] for i in (1, 2)) != (1, 2): w = comp(w, s.h); k += 1
        # order of the turn (signs too)
        R = np.zeros((3, 3), int)
        for c, q in enumerate((A, B, mul(A, B))): R[q[1] - 1, c] = q[0]
        n = 1; P = R.copy()
        while (P != np.eye(3, dtype=int)).any(): P = P @ R; n += 1
        s.turn = {1: 0, 4: 90, 3: 120, 2: 180}[n]; s.n = {0: 1, 90: 2, 120: 3, 180: 1}[s.turn]
    def mats(s, v):
        A, B = pair(*(v[:3] + 1j * v[3:])); return {1: A, 2: B}, {1: I2(A), 2: I2(B)}
    def eqs(s, v, eps):
        M, Mi = s.mats(v); X = v[:3] - 1j * v[3:]
        a, b_ = word(s.h[1], M, Mi), word(s.h[2], M, Mi)
        return np.array([np.trace(a) - eps[0] * X[0], np.trace(b_) - eps[1] * X[1], np.trace(a @ b_) - eps[0] * eps[1] * X[2]])
    def tl(s, v): X = v[:3] + 1j * v[3:]; return (X ** 2).sum() - X.prod() - 2
    def U(s, v, eps):
        M, Mi = s.mats(v); rows = []
        for k in (1, 2):
            Hk = eps[k - 1] * word(s.h[k], M, Mi); C = M[k].conj()
            rows.append(np.kron(np.eye(2), C.T) - np.kron(Hk, np.eye(2)))   # U C = H U, U by rows
        w, sv, vh = np.linalg.svd(np.vstack(rows)); u = vh[-1].conj().reshape(2, 2)
        return u / np.sqrt(np.linalg.det(u) + 0j), sv[-1]
    def frame(s, v):
        """columns: the two ends of l"""
        M, Mi = s.mats(v); w, e = np.linalg.eig(word(l, M, Mi)); o = np.argsort(-abs(w)); return M, Mi, e[:, o]
    def phi(s, v, eps):
        M, Mi, e = s.frame(v); u, _ = s.U(v, eps); w = np.linalg.solve(e, u @ e.conj())
        return w                                                             # antidiagonal: ends change places
    def shapes(s, v, para=False):
        M, Mi, e = s.frame(v); p = e[:, 0]; out = []
        for a, b_, g, sg in s.st:
            q = word(g, M, Mi) @ p; ai, bi = word(inv(a), M, Mi), word(inv(b_), M, Mi)
            z = cr(q, ai @ (bi @ q), ai @ q, bi @ q); out.append((z, sg))
        return out
    def vol(s, v): return sum(sg * D(z) for z, sg in s.shapes(v)) / 2
def start(R, rng, tries=4000):
    """the open run: every tetrahedron turned the same way"""
    for _ in range(tries):
        eps = [(1, 1), (1, -1), (-1, 1), (-1, -1)][rng.integers(4)]
        x = rng.normal(0, 1.6, 6)
        f = lambda v: (lambda e, k: np.concatenate([e.real, e.imag, [k.real + 2, k.imag]]))(R.eqs(v, eps), R.tl(v))
        try: r = least_squares(f, x, method="lm", max_nfev=300, xtol=1e-15, ftol=1e-15)
        except Exception: continue
        if np.abs(r.fun).max() > 1e-9 or np.abs(r.x[:3] + 1j * r.x[3:]).min() < 1e-6: continue
        im = np.array([sg * z.imag for z, sg in R.shapes(r.x)])
        if (im > 1e-7).all() or (im < -1e-7).all(): return r.x, eps
    return None
def close(R, v0, eps, target, log=None):
    """turn phi from 0 to target; returns (phi reached, structure)"""
    def q_of(v):
        w = R.phi(v, eps); return w[0, 1] / w[1, 0]
    def solve(guess, extra):
        f = lambda v: (lambda e: np.concatenate([e.real, e.imag, np.atleast_1d(extra(v))]))(R.eqs(v, eps))
        r = least_squares(f, guess, method="lm", max_nfev=200, xtol=1e-15, ftol=1e-15, gtol=1e-15)
        return r.x, np.abs(r.fun).max()
    hist = []
    for d in (1e-4, 2e-4):
        for sg in (-1, 1):                                   # which side the turning structures lie on
            v, err = solve(v0, lambda v, d=d, sg=sg: (R.tl(v) + 2 - sg * d).real)
            if err > 1e-9: continue
            q = q_of(v); M, Mi, e = R.frame(v)
            w = R.phi(v, eps); anti = abs(w[0, 0]) + abs(w[1, 1]) < 1e-6 * (abs(w[0, 1]) + abs(w[1, 0]))
            if anti: hist.append((v, q)); break
    if len(hist) < 2: return 0.0, v0
    base = min((1, -1), key=lambda s: abs(np.angle(hist[0][1] / s)))
    ph = lambda q: 2 * abs(np.angle(q / base))
    side = np.sign(np.angle(hist[0][1] / base))
    P = [(ph(hist[0][1]) ** 2, hist[0][0]), (ph(hist[1][1]) ** 2, hist[1][0])]
    step = 0.05; cur = P[-1][0] ** .5
    while cur < target - 1e-12:
        nx = min(target, cur + step); s = nx * nx
        (s1, a), (s2, b_) = P[-2:]; g = b_ + (b_ - a) * (s - s2) / (s2 - s1)
        e_ = np.exp(1j * side * nx / 2) * base
        def ex(v):
            q = q_of(v); q = q / abs(q) / e_; return np.array([q.imag, min(q.real, 0)])
        v, err = solve(g, ex)
        jump = np.abs(v - b_).max()
        if err < 1e-8 and jump < 0.5 and np.isfinite(v).all():
            P.append((s, v)); cur = nx; step = min(step * 1.5, .1)
            if log is not None: log.append((cur, R.vol(v)))
        else:
            step /= 2
            if step < 1e-5: break
    return cur, P[-1][1]
def curve(R, v0, eps):
    """length of T T on the largest cusp of the open run"""
    M, Mi = R.mats(v0); w = word(l, M, Mi); N = w + np.eye(2); u_, sv, vh = np.linalg.svd(N); p = vh[-1].conj()
    E = np.array([[p[0], -p[1].conj()], [p[1], p[0].conj()]]); Ei = I2(E) / np.linalg.det(E)
    U, _ = R.U(v0, eps); V = Ei @ U @ E.conj(); TT = V @ V.conj(); mu = TT[0, 1] / TT[1, 1]
    c = []
    for a, b_, g, sg in R.st:
        gi = inv(g)
        for x in (a, b_, a + b_, a + inv(b_)): c.append(abs((Ei @ word(red(gi + x + g), M, Mi) @ E)[1, 0]))
    return abs(mu) * min(c)
