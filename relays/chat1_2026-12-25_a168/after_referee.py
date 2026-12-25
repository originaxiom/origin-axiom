#!/usr/bin/env python3
"""W-V1 after its referee: counts of couplings of three changes, the rule of phases, and complex givers where C = 0.
Run 1 (kept) took an average over turns that were not evenly spread and printed a wrong trace; that line is now an exact integral."""
import itertools as it, numpy as np
rng = np.random.default_rng(5)
def pairings(s):
    if not s: yield []; return
    for i in range(1, len(s)):
        for p in pairings(s[1:i] + s[i + 1:]): yield [(s[0], s[i])] + p
A, B, F = (rng.normal(size=(60, 3, 3)) for _ in range(3)); let = "abcdef"
def rank(rows): return np.linalg.matrix_rank(np.array(rows), tol=1e-8)
def full(a, b, f, ps):
    out = []
    for p in ps:
        s = list(let)
        for u, v in p: s[v] = s[u]
        out.append(np.einsum(f"n{s[0]}{s[1]},n{s[2]}{s[3]},n{s[4]}{s[5]}->n", a, b, f))
    return out
ps = list(pairings(list(range(6)))); e = np.zeros((3, 3, 3))
for p in it.permutations(range(3)): e[p] = np.linalg.det(np.eye(3)[list(p)])
det = np.einsum("ijk,lmn,qil,qjm,qkn->q", e, e, A, B, F)
import sympy as sp
t = sp.symbols("t"); one = sp.integrate((1 - sp.cos(t)) * (1 + 2 * sp.cos(t))**3, (t, 0, sp.pi)) / sp.pi
print("places and directions turned apart: invariants of three vectors under turns", one, "so of three changes", one * one)
print("places compared with directions, any changes:", rank(full(A, B, F, ps)), " alike in the two matters:", rank([x + y for x, y in zip(full(A, B, F, ps), full(B, A, F, ps))]))
d = lambda X: np.einsum("nii->ni", X)[:, :, None] * np.eye(3); a, b, f = d(A), d(B), d(F)
print("   the same on diagonal changes:", rank(full(a, b, f, ps)), rank([x + y for x, y in zip(full(a, b, f, ps), full(b, a, f, ps))]))
al = np.array([0.7, 1.9, -2.6]); print("phases of the directions that add to nothing keep:", [t for t in it.product(range(3), repeat=3) if abs(al[list(t)].sum()) < 1e-12])
w = {"real": 0, "one common phase": 0, "any": 0}
for n in range(4000):
    r = rng.normal(size=3)
    for k, g in (("real", r), ("one common phase", r * np.exp(1j)), ("any", r + 1j * rng.normal(size=3))):
        x, y, z = g; s = np.linalg.svd(np.array([[2 * x, -y, -z], [-y, -x, 0], [-z, 0, -x]]), compute_uv=False)
        w[k] = max(w[k], abs(s[0] - s[1] - s[2]) / s[0])
print("curved, C = 0, heaviest less the sum of the others, worst:", {k: f"{v:.1e}" for k, v in w.items()})
