"""What has to stand on a closed odd history before anything can be told from its reverse (SM seat, on P-904, after M107). Parts 1, 2, 4, 5 exact; part 3 numerical (residuals below 1e-11). No value is compared with a measured one. python3 told.py"""
import itertools
from fractions import Fraction as Fr
import numpy as np
from scipy.linalg import expm
rng = np.random.default_rng(107)
def mm(A, B): return [[sum(x * y for x, y in zip(r, c)) for c in zip(*B)] for r in A]
def trw(w, M):
    r = M[w[0]]
    for g in w[1:]: r = mm(r, M[g])
    return sum(r[i][i] for i in range(len(r)))
words = [w for k in range(1, 9) for w in itertools.product((0, 1), repeat=k)]; back = lambda w: w[::-1]
# 1. size three: the first word that tells is the loop
import sympy as sp
ok = 0
for _ in range(40):
    A, B = (sp.Matrix(rng.integers(-4, 5, (3, 3)).tolist()) for _ in range(2)); k = (A * B - B * A).det(); ok += (A * A * B * A * B * B).trace() - (B * B * A * B * A * A).trace() == -k and (A.det() * B.det() == 0 or A.det() * B.det() * ((A * B * A.inv() * B.inv()).trace() - (B * A * B.inv() * A.inv()).trace()) == k)
print("1. size three, 40 pairs of whole-number matrices: tr aababb - tr bbabaa = -det(ab - ba) = -det a det b (tr loop - tr loop undone):", ok == 40)
# 2. the lemma: rank(ab - ba) at most two, then nothing is told. a = diag, ab - ba = x1 y1 + x2 y2 (+ x3 y3 as the control) with nothing on the diagonal
def pair(n, r):
    a = [int(v) for v in rng.permutation(np.arange(1, 2 * n))[:n]]; X = [[int(v) or 1 for v in rng.integers(-3, 4, n)] for _ in range(r)]; Y = [[int(v) or 2 for v in rng.integers(-3, 4, n)] for _ in range(r - 1)]
    Y.append([-sum(Fr(X[k][i] * Y[k][i]) for k in range(r - 1)) / X[r - 1][i] for i in range(n)]); K = [[sum(X[k][i] * Y[k][j] for k in range(r)) for j in range(n)] for i in range(n)]
    return [[Fr(a[i]) if i == j else Fr(0) for j in range(n)] for i in range(n)], [[Fr(int(rng.integers(-3, 4))) if i == j else Fr(K[i][j]) / (a[i] - a[j]) for j in range(n)] for i in range(n)]
for n in (4, 5, 6): P, Q = pair(n, 2), pair(n, 3); print("2. size %d, exact fractions, %d words to length 7: rank two, words that tell: %d; rank three (control): %d" % ((n, len(W7 := [w for w in words if len(w) <= 7])) + tuple(sum(trw(w, M) != trw(back(w), M) for w in W7) for M in (P, Q))))
# 3. states that stand on the closed run L P L L P L L L P, no axis: R(a) = g a g, R(b) = g b g, g g = 1
def find(n, minus, blocks=(1, 2, 3)):
    B = []
    for i in range(n):
        for j in range(i): M = np.zeros((n, n), complex); M[i, j], M[j, i] = 1, -1; B.append(M / 2**.5); M = np.zeros((n, n), complex); M[i, j] = M[j, i] = 1j; B.append(M / 2**.5)
    for i in range(1, n): M = np.zeros((n, n), complex); M[range(i), range(i)] = 1j; M[i, i] = -1j * i; B.append(M / np.sqrt(i * (i + 1)))
    B = np.array(B); d = len(B); Bc = B.conj(); Ad = lambda u: np.einsum("iab,jab->ij", Bc, u @ B @ u.conj().T).real; X = lambda v: np.tensordot(v, B, 1); g = np.diag([-1.0] * minus + [1.0] * (n - minus)); I, Z, Ag = np.eye(d), np.zeros((d, d)), Ad(g)
    def rand(): q, r = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))); q = q * (np.diag(r) / np.abs(np.diag(r))); return q / np.linalg.det(q) ** (1 / n)
    for _ in range(60):
        a, b = rand(), rand()
        for it in range(60):
            x, y = (a, np.hstack([I, Z])), (b, np.hstack([Z, I]))
            for k in blocks:
                for _ in range(k): y = (y[0] @ x[0], y[1] + Ad(y[0]) @ x[1])
                x, y = y, x
            r, J, e = [], [], 0
            for (w, D), t, E in ((x, a, np.hstack([I, Z])), (y, b, np.hstack([Z, I]))): c = w @ (g @ t @ g).conj().T; e += np.linalg.norm(c - np.eye(n)); r.append(np.einsum("iab,ab->i", Bc, (c - c.conj().T) / 2).real); J.append(D - Ag @ E)
            if e < 1e-11 or it > 45 and e > 1e-4: break
            v = np.linalg.lstsq(np.vstack(J), -np.concatenate(r), rcond=1e-8 if e < .1 else 1e-2)[0]; v = v * min(1, .6 / max(np.linalg.norm(v), 1e-30)); a, b = expm(X(v[:d])) @ a, expm(X(v[d:])) @ b
        if e >= 1e-11: continue
        s = np.linalg.svd(np.vstack([np.kron(np.eye(n), m) - np.kron(m.T, np.eye(n)) for m in (a, b)]), compute_uv=False); T = lambda w: np.trace(np.linalg.multi_dot([(a, b)[k] for k in w])); tell = max(abs(T(w) - T(back(w))) for w in words if len(w) > 5)
        if (s < 1e-7).sum() == 1 and (tell > 1e-3 or n == 3): l = a @ b @ a.conj().T @ b.conj().T; return e, round(((np.trace(g) + np.trace(g @ l)) / 2).real, 6), np.linalg.matrix_rank(a @ b - b @ a, tol=1e-7), tell, max(abs(T(w).imag) for w in words if len(w) > 1)
for n, minus, blocks in ((3, 1, (3,)), (4, 1, (1, 2, 3)), (5, 1, (1, 2, 3))):
    f = find(n, minus, blocks); print("3. size %d in one piece on the closed run %s: hand %g, rank of ab - ba %d, words differ from their reverses by up to %.2g, traces not real up to %.2g (residual %.0e)" % (n, "".join("L" * k + "P" for k in blocks), f[1], f[2], f[3], f[4], f[0]))
# 4. which runs are their own reverse
cyc = lambda b: min(b[i:] + b[:i] for i in range(len(b))); odd = lambda n: n if n % 2 else odd(n // 2)
def comps(n):
    if n == 0: yield ()
    for k in range(1, n + 1): yield from ((k,) + r for r in comps(n - k))
def tr2(b):
    M = [[1, 0], [0, 1]]
    for k in b: M = mm(M, [[k, 1], [1, 0]])
    return M[0][0] + M[1][1]
runs = [(n, b) for n in range(1, 12) for b in sorted({cyc(c) for c in comps(n) if len(c) % 2})]; name = lambda b: "".join("L" * k + "P" for k in b); five = [b for _, b in runs if odd(tr2(b) ** 2 + 4) == 5]; n, b = next((n, b) for n, b in runs if cyc(b[::-1]) != b)
print("4. odd runs of level five to eleven adds:", [name(b) for b in five], "| each its own reverse:", all(cyc(b[::-1]) == b for b in five), "| the shortest odd run that is not:", name(b), "trace", tr2(b), "level", odd(tr2(b) ** 2 + 4))
# 5. the closed line's nine triples (its RELAY_K7.md) in the first factor of the ring's formula
K7 = {"LLFLLFLLF": (.533736,) * 3, "FFFFFFFFF": (1.096966,) * 3, "LLFFLFLFF": (.264114, .621884, .621884), "LFFLFFFFF": (.550048, 1.386878, .550048), "FFFFLLLFLLL": (.259123, .748978, .259123), "FFLLFLFLFLL": (.383811, .383811, 1.620544), "FFFFLFLFLFL": (.731285, .948822, .731285), "FFFLFLLLFLL": (.503958, .344569, 1.400303), "FFFLLFLLLFL": (.503958, 1.400303, .344569)}
print("5. (l1 - l2)(l2 - l3)(l3 - l1) on the closed line's nine:", [round((p - q) * (q - r) * (r - p), 4) + 0.0 for p, q, r in K7.values()])
