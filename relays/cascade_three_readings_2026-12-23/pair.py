#!/usr/bin/env python3
"""PLAN_3.md, the mirror pair. numpy, scipy. python3 pair.py
W is the member with S^2 = i (S = e^(i pi/4) T0, T0 an involution; U^3 = i). The other member is P W, so there L acts as R does on W. With P^2 = u:
L = diag(l, r), P = [[0, u], [1, 0]], T = L P, l = U S^-1, r = U^-1 S."""
import itertools, numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
PI = np.pi; inv = np.linalg.inv; W3 = np.exp(2j * PI / 3); tr = np.trace
def member(ns, k, Q):
    n = sum(ns); u = np.exp(1j * PI / 6) * np.repeat([1, W3, W3 ** 2], ns)
    V = np.eye(n) if n == 1 else np.linalg.qr((Q[:n * n] + 1j * Q[n * n:]).reshape(n, n))[0]; T0 = (V * np.array([1] * k + [-1] * (n - k))) @ V.conj().T
    s = np.exp(1j * PI / 4) * T0; return u[:, None] * inv(s), u.conj()[:, None] * s      # l, r
def pair(l, r, u): n = len(l); Z = np.zeros((n, n)); L = np.block([[l, Z], [Z, r]]); P = np.block([[Z, u * np.eye(n)], [np.eye(n), Z]]); return L, P, L @ P
def H(l, r, u, g): a = l + l.conj().T; d = r + r.conj().T; b = g * (u * l + r.conj().T); return np.block([[a, b], [b.conj().T, d]])
def job(arg):
    u, g, dims, starts, seed = arg; rng = np.random.default_rng(seed); best = []
    for n in dims:
        for ns in itertools.product(range(n + 1), repeat=3):
            if sum(ns) != n: continue
            for k in range(n + 1):
                f = lambda Q: -np.abs(np.linalg.eigvalsh(H(*member(ns, k, Q), u, g))).max()
                if n > 1 and (max(ns) == n or k in (0, n)): continue            # U or S a scalar: reducible
                r = min((minimize(f, rng.normal(size=2 * n * n), method="BFGS", options={"maxiter": 50, "gtol": 1e-6}) for _ in range(starts if n > 1 else 1)), key=lambda r: r.fun); best.append((-r.fun, n, ns, k, r.x))
    return u, g, {n: max(b[0] for b in best if b[1] == n) for n in dims}, best
def group(gs, cap=4000):
    def key(M):
        i = np.flatnonzero(np.abs(M.ravel()) > 1e-6)[0]; z = M.ravel()[i]; return tuple((np.round(M * np.conj(z) / abs(z), 5) + 0.0).ravel().tolist())
    I = np.eye(len(gs[0]), dtype=complex); seen = {key(I): I}; fr = [I]
    while fr and len(seen) < cap:
        nx = []
        for M in fr:
            for g in gs:
                N = M @ g; k = key(N)
                if k not in seen: seen[k] = N; nx.append(N)
        fr = nx
    return len(seen)
if __name__ == "__main__":
    rng = np.random.default_rng(3)
    for u in (1, -1):                                       # Q1, on random members
        bad = 0
        for ns, k in (((1, 0, 0), 1), ((1, 1, 1), 1), ((2, 1, 1), 2)):
            n = sum(ns); L, P, T = pair(*member(ns, k, rng.normal(size=2 * n * n)), u); R = P @ L @ inv(P); q = L @ inv(R) @ L; I = np.eye(2 * n)
            bad = max(bad, *(np.abs(x).max() for x in (P @ P - u * I, q - inv(R) @ L @ inv(R), np.linalg.matrix_power(q, 4) + I, T @ T - u * L @ R, L @ L.conj().T - I)))
        print("Q1, P^2 = %+d: braid relation holds, (L R^-1 L)^4 = -1 on both members, P^2 as set, T^2 = P^2 L R, all unitary: %s" % (u, bad < 1e-10))
    # Q2: P = (conjugation) o F_c, F_c f(x) = c * integral exp(-2 pi i x y) f(y) dy, |c| = 1; on Hermite functions F h_n = (-i)^n h_n, and h_n is real
    out = []
    for c in np.exp(1j * rng.uniform(0, 2 * PI, 5)):
        Pop = lambda v: np.conj(c * (-1j) ** np.arange(8) * v); v = rng.normal(size=8) + 1j * rng.normal(size=8); out.append(np.abs(Pop(Pop(v)) - v).max())
    # and it carries L's kernel to R's: P L P^-1 on Gaussians exp(i pi z x^2): conjugation z -> -conj z, Fourier z -> -1/z, L: z -> z + 1
    z = 0.3 + 0.8j; Pz = lambda z: -np.conj(-1 / z); print("Q2, for the action's kernels, P^2 = +1 for five random phases of P: %s; P carries L (z -> z + 1) to z/(1 + z): %s" % (max(out) < 1e-12, abs(Pz(Pz(z) + 1) - z / (1 + z)) < 1e-12))
    G = (0.25, 0.5, 1, 2, 4); jobs = [(u, g, (1, 2, 3), 3, 11) for u in (1, -1) for g in G] + [(1, g, (4,), 1, 12) for g in G]
    with Pool(4) as p: res = p.map(job, jobs, chunksize=1)
    for u in (1, -1):
        for g in G:
            rs = [r for r in res if r[0] == u and r[1] == g]; by = {n: v for r in rs for n, v in r[2].items()}; allb = [b for r in rs for b in r[3]]; m = max(by.values()); lo = min(n for n in by if by[n] > m - 1e-5)
            tops = [b for b in allb if b[1] == lo and b[0] > m - 1e-5]; inv_ = {}
            for b in tops:
                L, P, T = pair(*member(b[2], b[3], b[4]), u); inv_.setdefault(tuple(round(abs(tr(x)), 3) for x in (L, T, L @ L, L @ T)), (L, T))
            lam = PI / (144 + 64 / g); bound = 2 + 2 * g - 2 * (1 - np.cos(12 * lam)) - 2 * g * (1 - np.cos(8 * lam / g))
            line = "Q3, P^2 = %+d, g = %.2f: by member dimension %s; largest %.5f, first at %d, distinct there %d" % (u, g, {n: round(v, 5) for n, v in by.items()}, m, lo, len(inv_))
            if u == 1: line += "; 2 cos 15 + 2g = %.5f; no sector of any dimension above %.5f" % (2 * np.cos(PI / 12) + 2 * g, bound)
            print(line + "; group on it, phases aside: %s" % sorted({group(list(v)) for v in inv_.values()}))
