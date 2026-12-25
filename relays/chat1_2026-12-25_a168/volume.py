#!/usr/bin/env python3
"""W-V1: the volume's answer to three changes at once, as the coupling matter-matter-giver. Exact (sympy), and one random check."""
import itertools as it, random
import sympy as sp
eps = sp.LeviCivita
def D(A, B, C):                                   # mixed determinant, D(A, A, A) = det A
    r = range(3); return sp.expand(sum(eps(i, j, k) * eps(l, m, n) * A[i, l] * B[j, m] * C[k, n]
        for i, j, k in it.permutations(r) for l, m, n in it.permutations(r)) / 6)
a, b, f = (sp.symbols(f"{n}1:4") for n in "abf")
print("E1 invariants of SL3 in 3x3x3:", 1, "(the alternating one), so of SL3 x SL3 on three changes:", 1)
def pairings(s):
    if not s: yield []; return
    for i in range(1, len(s)):
        for p in pairings(s[1:i] + s[i + 1:]): yield [(s[0], s[i])] + p
slots = [0, 1, 2, 3, 4, 5]; forms = []            # slots 2n, 2n+1: the form index and the direction of change n
for p in pairings(slots):
    e = 0
    for idx in it.product(range(3), repeat=3):    # diagonal changes: the two indices of a change are equal
        full = [idx[s // 2] for s in slots]
        if all(full[u] == full[v] for u, v in p): e += a[idx[0]] * b[idx[1]] * f[idx[2]]
    forms.append(sp.expand(e))
sym = [sp.expand(e + e.subs(dict(zip(a + b, b + a)), simultaneous=True)) for e in forms] + [
       sp.expand(6 * D(sp.diag(*a), sp.diag(*b), sp.diag(*f)))]
mon = [x * y * z for x in a for y in b for z in f]
print("   with lengths, alike in the two matter fields, on three ticks:",
      sp.Matrix([[sp.Poly(e, *a, *b, *f).coeff_monomial(m) for m in mon] for e in sym]).rank())
def mass(N, v, g): return sp.Matrix(3, 3, lambda i, j: sp.expand(sum(sp.diff(N, v[i], v[j], v[k]) * g[k] for k in range(3))))
v = x, y, z = sp.symbols("x y z", real=True); g = p, q, r = sp.symbols("p q r", positive=True); lam = sp.symbols("lam")
N0 = sp.diag(x, y, z).det(); M0 = mass(N0, v, g)
print("E2 three ticks: N =", N0, " M =", M0.tolist(), " trace", M0.trace(), " det", M0.det(), " charpoly", M0.charpoly(lam).as_expr())
random.seed(1); import numpy as np
w = 0
for _ in range(2000):
    c = [random.gauss(0, 1) + 1j * random.gauss(0, 1) for _ in range(3)]
    s = np.linalg.svd(np.array([[0, c[2], c[1]], [c[2], 0, c[0]], [c[1], c[0], 0]]), compute_uv=False); w = max(w, abs(s[0] - s[1] - s[2]) / s[0])
print("   heaviest less the sum of the others, 2000 random complex givers, worst relative:", f"{w:.1e}")
t = sp.symbols("t", real=True)                    # surface x line: line, size of the surface, traceless change turned by t; unit length
N1 = sp.simplify(sp.Matrix([[x, 0, 0], [0, (y + z * sp.cos(t)) / sp.sqrt(2), z * sp.sin(t) / sp.sqrt(2)],
                            [0, z * sp.sin(t) / sp.sqrt(2), (y - z * sp.cos(t)) / sp.sqrt(2)]]).det())
u, s_ = sp.symbols("u s", real=True)
print("E3 surface x line: N =", N1, " turned by an eighth:", sp.expand(N1.subs({y: (u + s_) / sp.sqrt(2), z: (u - s_) / sp.sqrt(2)}, simultaneous=True)))
h = sp.symbols("h1:6", real=True); k = sp.symbols("k1:6", real=True)
S = lambda c: sp.Matrix([[c[0], c[2], c[3]], [c[2], c[1], c[4]], [c[3], c[4], -c[0] - c[1]]])
one = sp.eye(3) / sp.sqrt(3); H, K = S(h), S(k)
print("E4 curved: size^3:", D(one, one, one) , " size^2 bend:", 3 * D(one, one, H), " size bend bend' + <h, h'>/(2 sqrt 3) x 2:",
      sp.simplify(6 * D(one, H, K) + (H * K).trace() / sp.sqrt(3)))
c = c0, c1, c2, c3 = sp.symbols("c0:4", real=True)
C = c0 * y**3 + c1 * y**2 * z + c2 * y * z**2 + c3 * z**3
N2 = x**3 / (3 * sp.sqrt(3)) - x * (y**2 + z**2) / (2 * sp.sqrt(3)) + C
G = sp.symbols("X Y Z", real=True); M2 = mass(N2, v, G)
print("   M =", sp.simplify(M2).tolist(), "\n   trace:", sp.factor(M2.trace()))
for n in (2, 3, 5, 7):
    th = 2 * sp.pi / n; cs, sn = sp.cos(th), sp.sin(th)
    T = sp.Poly(sp.expand(C.subs({y: cs * y - sn * z, z: sn * y + cs * z}, simultaneous=True) - C), y, z)
    A = sp.Matrix([[sp.nsimplify(sp.diff(e, cc)) for cc in c] for e in T.coeffs()])
    A = A.applyfunc(sp.simplify); print(f"E5 kept by a turn of 1/{n}: C has {4 - A.rank(simplify=True)} numbers", [list(w) for w in A.nullspace(simplify=True)] if n == 3 else "")
print("   giver the size alone, C = 0:", [sp.simplify(e) for e in M2.subs({cc: 0 for cc in c}).subs({G[1]: 0, G[2]: 0}).eigenvals()],
      " a bending alone:", [sp.simplify(e) for e in M2.subs({cc: 0 for cc in c}).subs({G[0]: 0, G[2]: 0}).eigenvals()])
print("   three ticks in these letters, C:", sp.factor(sp.expand(N0.subs({x: x / sp.sqrt(3) + y / sp.sqrt(2) + z / sp.sqrt(6),
      y: x / sp.sqrt(3) - y / sp.sqrt(2) + z / sp.sqrt(6), z: x / sp.sqrt(3) - 2 * z / sp.sqrt(6)}, simultaneous=True)
      - x**3 / (3 * sp.sqrt(3)) + x * (y**2 + z**2) / (2 * sp.sqrt(3)))))
