#!/usr/bin/env python3
"""M199, after the cold reading of A194's draft: four of the reader's points made again by my own hand (its programs were seen, not used).
(1) Own lengths: 7-dimensional W(s)^2 flat4 + ds^2 + cosh(s)^2 (closed surface of curving -1). What light sees along s and along the surface,
    from the metric. Expected: -3w'' + 2 tanh(s) w' - 2 and w'' + 4w'^2 - 2 tanh(s) w' - 2, w = log W; then a w with both above nothing.
(2) A fold: f = cosh(distance from a point) on evenly curved space. Expected: -2 + 5 = +3 in every direction.
(3) What pushes, by power q, against what goes round (power 7, below nothing): where is rest, weak and strong, flat and curved.
(4) One tick with one further add, closed, T T = nothing: on a sphere times a line. x: (p,t) -> (-p,-t), T: (p,t) -> (half-turn p, c-t).
    Relations from the moves: T x T = y, T y T = x y y (L F). Any place kept by a motion that keeps space's hand (an axis)? How many special places
    up to the group? The sign x, y -> -1, T -> +1: does it fit, and is it heard at a special place? What does a plain field through the sphere do?"""
import sympy as sp, itertools
s, t, u, v = sp.symbols('s t u v', positive=True); w = sp.Function('w')(s)
X = [t, *sp.symbols('x1 x2 x3'), s, u, v]; W2 = sp.exp(2*w); S2 = sp.cosh(s)**2/v**2
g = sp.diag(-W2, W2, W2, W2, 1, S2, S2); gi = g.inv(); R = range(7)
G = [[[gi[i, i]*(sp.diff(g[i, j], X[k]) + sp.diff(g[i, k], X[j]) - sp.diff(g[j, k], X[i]))/2 for k in R] for j in R] for i in R]
ric = lambda j, k: sum(sp.diff(G[i][j][k], X[i]) - sp.diff(G[i][j][i], X[k]) + sum(G[i][i][l]*G[l][j][k] - G[i][k][l]*G[l][j][i] for l in R) for i in R)
w1, w2 = sp.diff(w, s), sp.diff(w, s, 2); th = sp.tanh(s)
a = sp.simplify(ric(0, 0)/W2 + ric(4, 4) - (-3*w2 + 2*th*w1 - 2)); b = sp.simplify(ric(0, 0)/W2 + ric(5, 5)/S2 - (w2 + 4*w1**2 - 2*th*w1 - 2))
print("(1) both formulas right:", a == 0 and b == 0)
import math
lo = [9e9, 9e9]
for d in (1, -1):
    p, z, h = 2.0, 0.0, 1e-4*d
    for _ in range(80000):
        k = lambda z, p: (2*math.tanh(z)*p - 2.03)/3
        q = k(z, p); lo = [min(lo[0], -3*q + 2*math.tanh(z)*p - 2), min(lo[1], q + 4*p*p - 2*math.tanh(z)*p - 2)]
        pm = p + h/2*q; p += h*k(z + h/2, pm); z += h
print("    least for s from -8 to 8: along s %.3f, along the surface %.3f; slope of w at the ends grows" % tuple(lo))
r, th1 = sp.symbols('r theta', positive=True); f = sp.cosh(r)
print("(2) second change of f over f, outward and across:", sp.simplify(sp.diff(f, r, 2)/f), sp.simplify(sp.coth(r)*sp.diff(f, r)/f), "-> ray sees", -2 + 5)
def rest(cs):
    L = sp.symbols('L', positive=True); e = sum(sp.nsimplify(c)*L**-p for p, c in cs.items()); num = sp.Poly(sp.expand(sp.diff(e, L)*L**(max(cs)+1)), L)
    return [(round(float(sp.re(z)), 3), "valley" if sp.diff(e, L, 2).subs(L, sp.re(z)) > 0 else "top") for z in num.nroots(n=25, maxsteps=200) if abs(sp.im(z)) < 1e-12 and sp.re(z) > 0] or "no rest"
print("(3)")
for q in (6, 8, 10, 12):
    for c in ("1/100", "5"): print(f"    power {q}, strength {c}: flat {rest({7: -1, q: c})} | curved {rest({2: 6, 7: -1, q: c})}")
H = sp.Rational; I3 = sp.eye(3); half = sp.diag(-1, -1, 1)
mul = lambda A, B: (A[0]*B[0], A[1]*B[1], A[1]*B[2] + A[2])                       # (turn of the sphere, turn of the line, shift)
key = lambda A: (tuple(A[0]), A[1], A[2]); one = (I3, 1, 0); x = (-I3, -1, 0); T = (half, -1, 1); y = mul(mul(T, x), T)
print("(4) T T = 1:", key(mul(T, T)) == key(one), "| T y T = x y y:", key(mul(mul(T, y), T)) == key(mul(x, mul(y, y))), "| x x = 1:", key(mul(x, x)) == key(one))
seen = {key(one): (one, {1})}; front = [(one, 1)]
for _ in range(9):
    new = []
    for m, sg in front:
        for h, e in ((x, -1), (y, -1), (T, 1)):
            n = mul(m, h)
            if key(n) not in seen: seen[key(n)] = (n, {sg*e}); new.append((n, sg*e))
            else: seen[key(n)][1].add(sg*e)
    front = new
print("    elements", len(seen), "| the sign fits:", all(len(z[1]) == 1 for z in seen.values()))
keeps = lambda A: (A[1] == -1 or A[2] == 0) and (A[0] - I3).det() == 0            # a place on the sphere and one on the line both stay
els = [z for k, z in seen.items() if k != key(one)]
print("    an axis or a mirror somewhere:", any(keeps(A) and (A[0].det()*A[1] > 0 or (A[0]-I3).rank() != 2 or A[1] != -1) for A, _ in els))
pts = {}
for A, sg in els:
    if keeps(A):
        for p in (1, -1): pts[(p, H(A[2], 2))] = sg                                 # poles, height
orb = []
for q0 in sorted(pts, key=str):
    im = {(p, h) for (A, _) in [z for z in seen.values()] for p, h in [(A[0][2, 2]*q0[0], A[1]*q0[1] + A[2])]}
    if not any(q0 in o for o in orb): orb.append(im | {q0})
print("    special places up to the group:", len(orb), "| signs heard there:", {tuple(z) for z in pts.values()})
print("    the sphere's own hand under x:", (-I3).det(), " under T:", half.det(), "-> a field through the sphere has to change its sign with the records, and not with T")
print("    sphere of size L, constant fitted, a field through it (power 4, the curving pays with power 2):", rest({2: -1, 4: "1/2"}))
