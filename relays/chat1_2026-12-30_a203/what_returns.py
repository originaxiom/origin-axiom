#!/usr/bin/env python3
"""A direction among the three logarithms of length, carried through a rhythm that comes back. A turn at wall i (Bianchi IX): v_i -> -v_i, v_j -> v_j + 2 v_i.
The rhythm is made from the law itself: a run H of ticks and adds gives r/s = its own growing record pair; walk toward the beginning until the rates come
back up to the names of the directions; carry a general direction along; name the directions back. Then the eigenvalues, exact in the field of the run.
Expected: growth^2, its inverse, and det H = + 1 for an even run, - 1 for an odd one."""
import itertools, sympy as sp
def mul(A, B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))
L, F = ((1, 1), (0, 1)), ((1, 1), (1, 0)); x = sp.symbols('x'); ok = tot = 0; perms = {}
def refl(i): return sp.Matrix(3, 3, lambda a, b: (-1 if a == i else 0) + (0 if a == i else 0) if b == i and a == i else (2 if b == i else (1 if a == b else 0)))
for n in range(1, 8):
    for w in itertools.product((L, F), repeat=n):
        H = ((1, 0), (0, 1))
        for g in w: H = mul(H, g)
        t, d = H[0][0] + H[1][1], H[0][0]*H[1][1] - H[0][1]*H[1][0]
        if H[1][0] == 0: continue                                       # adds only: no rhythm
        D = t*t - 4*d; s = sp.sqrt(D); u = (H[0][0] - H[1][1] + s)/(2*H[1][0])   # the pair that the run makes grow: (r, s) = (u, 1)
        U = float(u.evalf(60)) if False else sp.N(u, 60); r, q = U, sp.Integer(1); e = [(1, 0), (0, 1), (-1, -1)]; ln = lambda z: z[0]*r + z[1]*q
        M = sp.eye(3); st = lambda: [-ln(e[1])*ln(e[2]), -ln(e[0])*ln(e[2]), -ln(e[0])*ln(e[1])]; v0 = st(); S0 = sum(v0); p0 = [z/S0 for z in v0]
        for k in range(200):
            v = st(); i = min(range(3), key=lambda j: v[j]); M = refl(i)*M
            j, l = [z for z in range(3) if z != i]; m = [None]*3; m[j] = e[j]; m[l] = tuple(-z for z in e[l]); m[i] = tuple(a - b for a, b in zip(e[l], e[j])); e = m
            v = st(); S = sum(v); p = [z/S for z in v]; hit = [pi for pi in itertools.permutations(range(3)) if all(abs(p[pi[c]] - p0[c]) < sp.Float(10)**-40 for c in range(3))]
            if hit: break
        pi = hit[0]; N = sp.Matrix(3, 3, lambda a, b: 1 if b == pi[a] else 0); c = sp.factor((N*M).charpoly(x).as_expr()); tot += 1
        root = [z for z in (1, -1) if c.subs(x, z) == 0]; g2 = sp.simplify(abs(sp.N(((abs(t) + s)/2)**2, 30))); big = max(abs(z) for z in sp.Poly(c, x).nroots(n=30))
        # the rhythm may come home after a part of the run, if the run repeats itself; then its own determinant counts
        P = big; a = sp.log(g2)/sp.log(P); part = int(sp.N(a) + sp.Rational(1, 2)); dd = [z for z in (1, -1) if z**part == d]
        good = len(root) == 1 and abs(a - part) < 1e-12 and root[0] in dd; ok += good; perms[(root[0], len([c for c in range(3) if pi[c] == c]))] = perms.get((root[0], len([c for c in range(3) if pi[c] == c])), 0) + 1
print("runs:", tot, "| one of the three comes back at its own size, with the sign of the run, the others by growth^2 and its inverse:", ok); print("sign, directions left where they were: how many runs", perms)
