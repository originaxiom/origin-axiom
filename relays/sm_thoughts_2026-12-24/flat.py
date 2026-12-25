"""Checks for WHY_THREE_TIMES.md (SM seat, for M98). Exact, but for the matrices of section 3. No value is compared with a measured one. python3 flat.py"""
import itertools
from math import gcd
import numpy as np
import sympy as sp
LL, PP = ((1, 1), (0, 1)), ((0, 1), (1, 0)); mm = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2)); ID = ((1, 0), (0, 1))
def mat(run):
    M = ID
    for c in run: M = mm(M, LL if c == "L" else PP)
    return M
def power(M, k):
    R = ID
    for _ in range(k): R = mm(R, M)
    return R
tr = lambda M: M[0][0] + M[1][1]
def red(w):
    out = []
    for g in w:
        if out and out[-1] == -g: out.pop()
        else: out.append(g)
    return tuple(out)
inv = lambda w: tuple(-g for g in reversed(w))
def sub(w, im): return red([h for g in w for h in (im[g] if g > 0 else inv(im[-g]))])
def auto(run):
    im = {1: (1,), 2: (2,)}
    for c in run: m = {1: (1,), 2: (2, 1)} if c == "L" else {1: (2,), 2: (1,)}; im = {g: sub(m[g], im) for g in (1, 2)}
    return im
def qm(x, y): a, b, c, d = x; e, f, g, h = y; return (a * e - b * f - c * g - d * h, a * f + b * e + c * h - d * g, a * g - b * h + c * e + d * f, a * h + b * g - c * f + d * e)
Q = {1: (0, 1, 0, 0), 2: (0, 0, 1, 0), -1: (0, -1, 0, 0), -2: (0, 0, -1, 0)}
def turn(run):
    im = auto(run); v = []
    for g in (1, 2):
        r = (1, 0, 0, 0)
        for x in im[g]: r = qm(r, Q[x])
        v.append(np.array(r[1:]))
    R = np.array([v[0], v[1], np.cross(v[0], v[1])]).T; return next(k for k in range(1, 5) if (np.linalg.matrix_power(R, k) == np.eye(3)).all())
canon = lambda w: min(tuple(w[i:] + w[:i]) for i in range(len(w)))
runs = sorted({(n, canon(w)) for n in range(1, 9) for w in itertools.product(("L", "LP"), repeat=n) if sum(c == "LP" for c in w) % 2}); print("odd runs to size 8, up to where they start:", len(runs), "| least trace by size:", [min(tr(mat("".join(w))) for n, w in runs if n == s) for s in range(1, 9)])
# 1. the closed space with an axis of order n is flat only if its n-fold cover (no axis, two-sided) is the flat manifold with a finite first homology: Hantzsche-Wendt, 16 = 4 x 4
hit = []
for n, w in runs:
    M = mat("".join(w))
    for k in range(1, 41):
        if tr(power(M, 2 * k)) - 2 == 16: hit.append(("".join(w), tr(M), k, turn("".join(w))))
        if tr(power(M, 2 * k)) > 18: break
print("1. first homology of order 16 for (run, trace, order of the axis, order of the cube's turn):", hit)
lam = sp.symbols("x"); print("   for a trace t and an axis n: (|x|^n with x - 1/x = t) must be 9 + 4 sqrt 5 to the half = (2 + sqrt 5); integer t to be tried:", [(n, [t for t in range(1, 5) if sp.simplify(((t + sp.sqrt(t * t + 4)) / 2) ** n - (2 + sp.sqrt(5))) == 0]) for n in range(1, 7)])
im = auto("LLLLP"); im2 = {g: sub(im[g], im) for g in (1, 2)}; print("   L L L L P closed without an axis: b =", im2[2], "gives a^4 = 1; then a =", im2[1], "gives b^4 = 1: the free product of two groups of order four, no crystal; and it turns the cube by a half, so it has no hand")
# 2. runs that leave the cube unturned, with their own level
print("2. unturned runs to size 7 (run, trace, own level):", [("".join(w), tr(mat("".join(w))), (lambda m: next(m // 2 ** j for j in range(20) if (m // 2 ** j) % 2))(tr(mat("".join(w))) ** 2 + 4)) for n, w in runs if n <= 7 and turn("".join(w)) == 1])
# 3. the turn v -> -v of the five's 2 N real directions on the spinor: its square is (-1)^N; on the two halves it is +-i for N odd, +-1 for N even
s0, s1, s2, s3 = np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])
def gammas(N):
    out = []
    for k in range(N):
        for s in (s1, s2):
            g = np.eye(1)
            for j in range(N): g = np.kron(g, s3 if j < k else s if j == k else s0)
            out.append(g)
    return out
for N in (2, 3, 4, 5):
    G = gammas(N); om = np.linalg.multi_dot(G); ev, ct = np.unique(np.round(np.diag(om), 6), return_counts=True); print("3. N = %d: turns every direction round: %s; its square: %+d; values on the spinor: %s" % (N, all(np.allclose(om @ g, -g @ om) for g in G), round((om @ om)[0, 0].real), {str(complex(e)): int(c) for e, c in zip(ev, ct)}))
