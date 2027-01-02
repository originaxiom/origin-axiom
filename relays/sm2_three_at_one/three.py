#!/usr/bin/env python3
"""Three histories through one shape with a mirror: which pair comparisons come from one arrangement? python3 three.py"""
from itertools import product
import math
mul = lambda A, B: (A[0]*B[0]+A[1]*B[2], A[0]*B[1]+A[1]*B[3], A[2]*B[0]+A[3]*B[2], A[2]*B[1]+A[3]*B[3]); det = lambda A: A[0]*A[3]-A[1]*A[2]
inv = lambda A: tuple(det(A)*x for x in (A[3], -A[1], -A[2], A[0])); nor = lambda A: max(A, tuple(-x for x in A)); tr = lambda A: A[0]+A[3]
def word(*c):
    M = (1,0,0,1)
    for t in c: M = mul(M, (t,1,1,0))
    return M
def act(M, z):
    if det(M) < 0: z = z.conjugate()
    return (M[0]*z+M[1])/(M[2]*z+M[3])
p, q = 2.5+1.5j, -0.2+0.6j; W = [word(3), word(1,3,2), word(1,1,2)]; at = [p, q, q]
group = {nor((a,b,c,d)) for a in range(-7,8) for b in range(-7,8) for c in range(-4,5) for d in range(-4,5) if abs(a*d-b*c) == 1}
lift = [sorted(g for g in group if abs(act(g, z)-p) < 1e-9) for z in at]; print("words:", W, "\nlocal placements of each at p:", lift)
for M, z in zip(W, at): assert abs(M[2]*abs(z)**2 + (M[3]-M[0])*z.real - M[1]) < 1e-9
def cosine(i, j, a, b):                                    # of the directed tangents, by traces
    A, B = (mul(mul(g, W[k]), inv(g)) for k, g in ((i, a), (j, b))); s = math.copysign(1, tr(A)*tr(B)); n = s*(2*tr(mul(A, B)) - tr(A)*tr(B))
    return n/math.sqrt((tr(A)**2-4*det(A))*(tr(B)**2-4*det(B)))
cmpn = lambda i, j, a, b: nor(mul(inv(b), a))              # the comparison, free of the common frame
pairs = [(0,1), (1,2), (0,2)]; lists = [sorted({cmpn(i, j, a, b) for a in lift[i] for b in lift[j]}) for i, j in pairs]; cos = {}
for (i, j), L in zip(pairs, lists):
    for a in lift[i]:
        for b in lift[j]: cos[(i, j), cmpn(i, j, a, b)] = cosine(i, j, a, b)
joint = {}
for a, b, c in product(*lift): joint.setdefault((cmpn(0,1,a,b), cmpn(1,2,b,c), cmpn(0,2,a,c)), []).append((a, b, c))
print("comparisons for each pair:", [len(L) for L in lists], "; triples of them:", 8, "; from one arrangement:", len(joint), ", each by", {len(v) for v in joint.values()}, "choices of frame")
gram = lambda x, y, z: 1 + 2*x*y*z - x*x - y*y - z*z
for t in product(*lists):
    x = [cos[P, k] for P, k in zip(pairs, t)]; print("  cosines", " ".join(f"{v:+.4f}" for v in x), " flat:", f"{gram(*x):+.4f}", " without signs, the nearer of two:", f"{min(abs(1+2*s*abs(x[0]*x[1]*x[2])-sum(v*v for v in x)) for s in (1,-1)):.4f}", " one arrangement" if t in joint else " none")
J = list(joint); print("whole-number weights with each comparison once:", [w for w in product(range(3), repeat=4) if all(sum(m for m, t in zip(w, J) if t[k] == x) == 1 for k in range(3) for x in lists[k])], "; halves:", all(sum(.5 for t in J if t[k] == x) == 1 for k in range(3) for x in lists[k]))
