#!/usr/bin/env python3
"""M82: the group of N as Lorentz matrices, a cell, and the light waves, by sums of plane waves with coefficients that make the walls agree. numpy, scipy. python3 ground.py"""
import numpy as np, itertools, os, sys
from scipy.linalg import eigh, svd
from scipy.special import sph_harm_y
x, y, z = 1.2821678985501701526 + 0.57401744842073266416j, -1.1323285294251709141 + 1.1323285294251709141j, -0.9694830948509420989 + 1.9341874872320096991j
PAU = np.array([[[1, 0], [0, 1]], [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]]); G4 = np.diag([-1., 1, 1, 1])
def lor(g): return np.array([[np.trace(PAU[m] @ g @ PAU[n] @ g.conj().T).real / 2 for n in range(4)] for m in range(4)])     # h = X^m s_m goes to g h g*
def boost(v): r = np.linalg.norm(v); n = v / r if r > 1e-14 else np.array([0, 0, 1.]); B = np.eye(4); B[0, 0] = np.cosh(r); B[0, 1:] = B[1:, 0] = np.sinh(r) * n; B[1:, 1:] += (np.cosh(r) - 1) * np.outer(n, n); return B
t_ = (z + np.sqrt(z * z - 4)) / 2; a, b = np.array([[x, -1], [1, 0]]), np.array([[0, t_], [-1 / t_, y]])
A_, B_ = "a", "b"
for c in "LFLFLFFF": A_, B_ = (A_, B_ + A_) if c == "L" else (B_ + A_, A_)
def word(w): P = np.eye(2, dtype=complex); [P := P @ {"a": a, "b": b}[c] for c in w]; return P
def turn():                                                 # T: h -> t conj(h) t*, with t conj(a) = psi(a) t, t conj(b) = psi(b) t
    M = []
    for g, w in ((a, A_), (b, B_)): P = word(w); M.append(np.kron(np.eye(2), g.conj().T) - np.kron(P, np.eye(2)))
    u, s, v = svd(np.vstack(M)); t = v[3].conj().reshape(2, 2); t = t / np.sqrt(np.linalg.det(t)); return t, s[-1] / s[-2]
def build(R0, centre, margin=1.6):
    """all group elements that move the centre by less than R0, with their sign and the parity in T; matrices act on frames given from the centre"""
    C = boost(np.array(centre)); Ci = np.linalg.inv(C); gens = []
    for g, chi in ((a, 1), (b, -1)): L = Ci @ lor(g) @ C; gens += [(L, chi), (G4 @ L.T @ G4, chi)]
    t, _ = turn(); T = Ci @ (lor(t) @ np.diag([1., 1, -1, 1])) @ C; key = lambda M: np.round(np.concatenate([M[:, :, 0] * 1e3, M[:, 1:, 1] * 1e3], 1)).astype(np.int64); size = 0
    L0, c0 = np.array([g for g, _ in gens]), np.array([c for _, c in gens]); reach = max(R0 + margin, np.arccosh(L0[:, 0, 0].max()) + .5)
    for turn_ in range(12):                                 # products of what is there, by the short ones; the short ones that turn up are steps of their own
        o = np.argsort(L0[:, 0, 0]); g, c = L0[o[:40]], c0[o[:40]]; M = np.concatenate([L0, np.einsum("nab,mbc->nmac", L0, g).reshape(-1, 4, 4)]); d = np.concatenate([c0, (c0[:, None] * c[None]).ravel()]); k = M[:, 0, 0] < np.cosh(reach); M, d = M[k], d[k]; _, u = np.unique(key(M) // 2, axis=0, return_index=True); M, d = M[u], d[u]
        w = np.array([.7310585, .3141592, .5772156, .6931471]); lin = (M[:, :, 0] @ w); near = np.argsort(lin); M, d, lin = M[near], d[near], lin[near]; keep = np.ones(len(M), bool)
        for s in range(1, 6): same = (abs(M[s:] - M[:-s]).max((1, 2)) < 1e-6 * M[s:, 0, 0] ** 2); keep[s:] &= ~same
        L0, c0 = M[keep], d[keep]; short = (L0[:, 0, 0] < np.cosh(4.)).sum()
        if len(L0) == size: break
        size = len(L0)
    k = L0[:, 0, 0] <= np.cosh(R0); L0, c0 = L0[k], c0[k]; o = np.argsort(L0[:, 0, 0]); return L0[o], c0[o], T
def cell(L, n, rng, top=200):
    """places drawn evenly in the cell round the centre (nearer to it than to any image), as vectors in the hyperboloid"""
    P = L[1:top, :, 0]; Rm = 3.; out = []; vol = np.pi * (np.sinh(2 * Rm) - 2 * Rm); tried = 0; got = 0
    rr = np.linspace(0, Rm, 4001); cdf = (np.sinh(2 * rr) - 2 * rr) / (np.sinh(2 * Rm) - 2 * Rm)
    while got < n: m = 40000; r = np.interp(rng.uniform(size=m), cdf, rr); d = rng.normal(size=(m, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; X = np.concatenate([np.cosh(r)[:, None], np.sinh(r)[:, None] * d], 1); ok = (-(X * [-1, 1, 1, 1]) @ P.T >= X[:, :1] - 1e-12).all(1); out.append(X[ok]); got += ok.sum(); tried += m
    return np.concatenate(out)[:n], vol * got / tried
def frames(X):                                              # the boost that brings the centre to X
    n = len(X); B = np.zeros((n, 4, 4)); v = X[:, 1:]; g = X[:, 0]; B[:, :, 0] = X; B[:, 0, 1:] = v; B[:, 1:, 1:] = np.eye(3) + v[:, :, None] * v[:, None, :] / (1 + g)[:, None, None]; return B
def sphere(K): i = np.arange(K) + .5; ph = np.arccos(1 - 2 * i / K); th = np.pi * (1 + 5 ** .5) * i; return np.stack([np.ones(K), np.cos(th) * np.sin(ph), np.sin(th) * np.sin(ph), np.cos(ph)], 1)
S5 = np.array([[[1, 0, 0], [0, -1, 0], [0, 0, 0]], [[0, 1, 0], [1, 0, 0], [0, 0, 0]], [[0, 0, 1], [0, 0, 0], [1, 0, 0]], [[0, 0, 0], [0, 0, 1], [0, 1, 0]], [[1, 0, 0], [0, 1, 0], [0, 0, -2]]], float); S5 = S5 / np.sqrt((S5 ** 2).sum((1, 2)))[:, None, None]
def waves(F, N):                                            # F frames (n, 4, 4), N null vectors: u = - X.n and u_i = - e_i.n
    d = -np.einsum("nam,a,ka->nmk", F, [-1., 1, 1, 1], N); return d[:, 0], d[:, 1:]
def step(F, N): u, ui = waves(F, N); return -2 * ui / u[:, None] ** 3                                                         # f, of phi = u^-2 : (n, 3, K)
def dstep(F, N): u, ui = waves(F, N); return 6 * np.einsum("pij,nik,njk->npk", S5, ui, ui) / u[:, None] ** 4                      # its change, five components
def bend(F, N): u, ui = waves(F, N); return 12 * np.einsum("pij,nik,njk->npk", S5, ui, ui) / u[:, None] ** 5
def harmonics(lmax, nth=40, nph=80):
    """null vectors on a net over the sphere, and the real spherical harmonics times the net's weights: sums of plane waves that are spherical waves"""
    c, w = np.polynomial.legendre.leggauss(nth); ph = 2 * np.pi * np.arange(nph) / nph; C, P = np.meshgrid(c, ph, indexing="ij"); S = np.sqrt(1 - C * C); N = np.stack([np.ones(C.size), (S * np.cos(P)).ravel(), (S * np.sin(P)).ravel(), C.ravel()], 1); W = (np.repeat(w[:, None], nph, 1) * 2 * np.pi / nph).ravel(); Y = []
    for l in range(lmax + 1):
        for m in range(l + 1):
            y = sph_harm_y(l, m, np.arccos(C.ravel()), P.ravel()); Y += [y.real * W] + ([y.imag * W] if m else [])
    return N, np.array(Y).T
def field(fun, F, N, C, step_=400): return np.concatenate([np.einsum("nck,kj->ncj", fun(F[i:i + step_], N), C, optimize=True) for i in range(0, len(F), step_)])
def light(fun, L, chi, X, sign, T, tsign, N, Y, far=1.95, near=60):
    """the fields fun(sum of waves) that every g near by and T give back (with chi if sign; T as a true tensor times tsign): coefficients on the net N, the lowest first, and the mismatch at the walls beside their size"""
    F = frames(X); V0 = field(fun, F, N, Y); edge = X[:, 0] > np.cosh(1.0); keepl = [l for l in range(Y.shape[1]) if (V0[:, :, l] ** 2).sum() > 1e-300]; sc = 1 / np.sqrt((V0[edge][:, :, keepl] ** 2).sum(1).max(0)); V0 = V0[:, :, keepl] * sc; Yk = Y[:, keepl] * sc; rows = []
    for g, c in [(T, tsign)] + [(L[i], chi[i] if sign else 1) for i in range(1, near)]:
        GF = np.einsum("ab,nbc->nac", g, F); k = GF[:, 0, 0] < np.cosh(far)
        if k.sum(): rows.append((V0[k] - c * field(fun, GF[k], N, Yk)).reshape(-1, len(keepl)))
    R = np.concatenate(rows); Q = R.T @ R / len(R); D = np.einsum("nck,ncl->kl", V0, V0) / len(X); K = len(keepl); e, v = eigh(Q + 1e-14 * np.trace(Q) / K * np.eye(K), D + 1e-14 * np.trace(D) / K * np.eye(K), subset_by_index=[0, 4]); return np.sqrt(np.maximum(e, 0)), Yk @ v
if __name__ == "__main__":
    import time; t0 = time.time(); rng = np.random.default_rng(5); centre = (0, 0, 0); L, chi, T = build(4.2, centre, 1.2); X, vol = cell(L, 40000, rng, 400); print("elements within 4.2: %d (the ball holds %.0f); volume %.3f (10.392); farthest place %.2f" % (len(L), np.pi * (np.sinh(8.4) - 8.4) / 10.392, vol, np.arccosh(X[:, 0].max())), flush=True); FY = frames(X[-3000:])
    for lm in (14, 20):
        N, Y = harmonics(lm); got = {}
        for nm, fun, sg, ts in (("step, signed, T as + R", step, True, -1), ("step, signed, T as - R", step, True, 1), ("bendings, no sign, T", bend, False, 1), ("bendings, no sign, - T", bend, False, -1), ("bendings, signed, T", bend, True, 1), ("bendings, signed, - T", bend, True, -1)):
            e, C = light(fun, L, chi, X[:700], sg, T, ts, N, Y); got[nm] = C; print("   to l = %d, %-24s mismatch of the lowest five: %s" % (lm, nm, " ".join("%.1e" % q for q in e)), flush=True)
        f = field(step, FY, N, got["step, signed, T as + R"][:, :1])[:, :, 0]; f /= np.sqrt((f ** 2).sum(1).mean()); B = field(bend, FY, N, got["bendings, no sign, T"][:, :2]); g = np.einsum("nci,ncj->ij", B, B) / len(FY); q = np.einsum("ncj,cab,na,nb->j", B, S5, f, f) / len(FY); print("   to l = %d: root of the summed squares of the means b f f: %.4f (0.585)   [%.0fs]" % (lm, np.sqrt(q @ np.linalg.solve(g, q)), time.time() - t0), flush=True)
