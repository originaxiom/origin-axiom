"""Checks for TOGETHER.md (SM seat, 2026-12-24, for M93). Signs and traces to 1e-6 or better; no value is compared with a measured one. python3 together.py"""
import collections
import itertools
from fractions import Fraction as F
import numpy as np
rng = np.random.default_rng(904)
sg = lambda x: 0 if abs(np.sin(2 * np.pi * x)) < 1e-6 else int(np.sign(np.sin(2 * np.pi * x))); S = lambda t, b: sg(t + b) + sg(t - b); ang = lambda M: np.angle(np.linalg.eigvals(M)) / (2 * np.pi)


def weil(N):
    """L, R and the Fourier matrix on the functions of a count modulo N"""
    j = np.arange(N); L = np.diag(np.exp(1j * np.pi * (N + 1 if N % 2 else 1) * j * j / N)); Fo = np.exp(2j * np.pi * np.outer(j, j) / N) / np.sqrt(N)
    return L, Fo @ L.conj() @ Fo.conj().T, Fo


def swaps(N):
    """phases c for which a V, not 0, has V L = (1/c) R V and V R = c L V (that the second phase is the inverse of the first follows from L R^-1 L = R^-1 L R^-1); with W = Fo^-1 V the first asks c l_k = conj(l_i) on the support of W"""
    L, R, Fo = weil(N); l = np.diag(L); good = []
    for c in {complex(np.round(np.conj(x) / l[0], 9)) for x in l}:
        sup = [(i, k) for i in range(N) for k in range(N) if abs(l[k] * c - np.conj(l[i])) < 1e-7]; rows = []
        for i, k in sup: W = np.zeros((N, N), complex); W[i, k] = 1; V = Fo @ W; rows.append((V @ R - c * L @ V).ravel())
        if not sup: continue
        _, s, vh = np.linalg.svd(np.array(rows).T); s = np.concatenate([s, np.zeros(max(0, len(sup) - len(s)))]); null = vh[s < 1e-7]
        if len(null):
            w = (rng.normal(size=len(null)) + 1j * rng.normal(size=len(null))) @ null.conj(); W = np.zeros((N, N), complex)
            for (i, k), x in zip(sup, w): W[i, k] = x
            V = Fo @ W
            if np.linalg.cond(V) < 1e6 and np.allclose(V @ L * c, R @ V) and np.allclose(V @ R, c * L @ V): good.append(complex(np.round(c, 4) + 0))
    return good


got = {N: swaps(N) for N in range(2, 31)}
print("1. the swap acts on one copy, exactly:", [N for N, g in got.items() if any(abs(c - 1) < 1e-3 for c in g)], "| only up to a phase:", [N for N, g in got.items() if g and not any(abs(c - 1) < 1e-3 for c in g)], "| N to 30; odd N with -1 a square:", [N for N in range(3, 31, 2) if any((s * s + 1) % N == 0 for s in range(N))])
worst = 0
for _ in range(3000):
    N = int(rng.integers(2, 9)); A, B = (np.linalg.qr(rng.normal(size=(N, N)) + 1j * rng.normal(size=(N, N)))[0] for _ in range(2)); T = np.block([[np.zeros((N, N)), A], [B, np.zeros((N, N))]]) * np.exp(2j * np.pi * rng.random()); a = ang(T)
    worst = max([worst] + [abs(sum(S(t, b) for t in a)) for b in (0, 1 / 8, 1 / 6)])
print("2. a turn that exchanges the space with its conjugate, 3000 random fields: the largest net hand is", worst)

L, R, Fo = weil(5); j = np.arange(5); D = np.zeros((5, 5)); D[j, 2 * j % 5] = 1; V = D @ Fo; V = V if np.allclose(V @ L, R @ V) else D.T @ Fo; par = np.zeros((5, 5)); par[j, -j % 5] = 1; ev, od = (np.eye(5) + par) / 2, (np.eye(5) - par) / 2
V = V @ (ev / np.sqrt(np.trace(ev @ V @ V) / 3 + 0j) + od / np.sqrt(np.trace(od @ V @ V) / 2 + 0j)); V = V if np.linalg.det(V).real > 0 else V @ (od - ev)
print("3. at five: V L = R V, V R = L V, V V = 1:", all(np.allclose(a, b) for a, b in ((V @ L, R @ V), (V @ R, L @ V), (V @ V, np.eye(5)))), "| det L, R, V:", [float(np.round(np.linalg.det(m).real, 6)) for m in (L, R, V)], "| the count's own sign j -> -j: +1 on %d, -1 on %d, and it commutes with all three: %s" % (round(np.trace(ev)), round(np.trace(od)), all(np.allclose(par @ m, m @ par) for m in (L, R, V))))
Y = {"Q": 1, "u": -4, "d": 2, "e": 6, "L": -3}; sF = lambda x: 0 if x % 1 in (0, F(1, 2)) else 1 if x % 1 < F(1, 2) else -1; hand = lambda y, b, r: (sF(r * (F(1, 4) + y) + b) + sF(r * (F(1, 4) + y) - b)); whole = lambda ph, b, r: len({hand(y * ph, b, r) for y in Y.values()}) == 1 and hand(ph, b, r) != 0
n = 1440; win = {r: [k for k in range(-n // 2, n // 2) if whole(F(k, n), F(0), r)] for r in (1, 3, 9)}; both = [k for k in win[1] if k in win[3]]; three = [k for k in both if k in win[9]]
print("4. the quarter turn and a hypercharge field phi (Q's angle), no turn of the cube, phi in steps of 1/%d: whole on the run for |phi| <= %d/%d (by hand < 1/24 = 60/%d); on its threefold run too: |phi| <= %d; on the ninefold too: |phi| <= %d; at a third of a turn, once: |phi| <= %d (by hand < 1/72 = 20/%d)" % (n, max(map(abs, win[1])), n, n, max(map(abs, both)), max(map(abs, three)), max(abs(k) for k in range(-n // 2, n // 2) if whole(F(k, n), F(1, 6), 1)), n))

r2 = 1 / np.sqrt(2); X, Z = np.array([[0, 1], [1, 0]], complex), np.diag([1, -1]).astype(complex); vP = (X + Z) * r2; uL = (np.eye(2) + 1j * Z) * r2; uR = vP @ uL @ np.linalg.inv(vP); inv = np.linalg.inv
exact = np.allclose(vP @ vP, np.eye(2)) and np.allclose(uL @ inv(uR) @ uL, inv(uR) @ uL @ inv(uR)); sc = set()
for k in range(1, 10):
    for w in itertools.product((0, 1), repeat=k):
        M = np.eye(2, dtype=complex)
        for c in w: M = M @ uL @ (vP if c else np.eye(2))
        if sum(w) % 2 and abs(M[0, 1]) + abs(M[1, 0]) < 1e-9 and abs(M[0, 0] - M[1, 1]) < 1e-9: sc.add(complex(np.round(M[0, 0], 6) + 0))
tw = [dict(zip("abc", t)) for t in itertools.product((1, -1), repeat=3)]; kept = [f for f in tw if len({f["a"], f["b"], f["c"], f["a"] * f["b"] * f["c"]}) == 1]; end = float(np.round(np.linalg.matrix_power(uL, 4)[0, 0].real, 6)); tot = lambda f: tuple(sorted(int(end) * f[p] * f[q] for p, q in ("ab", "ac", "bc")))
print("5. the exact lift (swap twice = 1, L R^-1 L = R^-1 L R^-1: %s): on odd runs that leave the cube unturned it is" % exact, sorted((str(t) for t in sc)), "| at an end, L four times:", end, "| the 2 sign twists that every move keeps: what the states see at the three ends:", {tot(f) for f in kept}, "| the other 6:", {tot(f) for f in tw if f not in kept})

uP = 1j * vP; key = lambda t: tuple(np.round(np.concatenate([np.concatenate([m.real.ravel(), m.imag.ravel()]) for m in t[:2]]), 4) + 0.0) + (t[2],); start = (np.eye(2, dtype=complex), np.eye(5, dtype=complex), 0); gens = [(uL, L, 0), (uR, R, 0), (uP, V, 1)]; seen = {key(start): start}; todo = [start]
while todo:
    new = []
    for a in todo:
        for g in gens:
            t = (a[0] @ g[0], a[1] @ g[1], (a[2] + g[2]) % 2); k = key(t)
            if k not in seen: seen[k] = t; new.append(t)
    todo = new
odd = [t for t in seen.values() if t[2]]; tab = collections.Counter()
for u, r, _ in odd: b = abs(ang(u)[0]); a = ang(r); tab[(int(sum(S(-x, b) for x in a) / 2), int(sum(S(-a[i] - a[k], b) for i in range(5) for k in range(i)) / 2))] += 1
print("6. two fives inside E8, the moves on the second only; net number of tens and of five-bars on the %d odd pairs: equal and not 0" % len(odd), {k: v for k, v in tab.items() if k[0] == k[1] and k[0]}, "| both 0: %d | unequal: %d" % (tab[(0, 0)], sum(v for k, v in tab.items() if k[0] != k[1])))
