#!/usr/bin/env python3
"""M107, own check of B2148, section 2, from the lengths and not from the potential's determinant. python3 edge.py
Lengths: c^2 (dw^2/4 + nu^2) + a^2 (two directions) + b^2 (two directions), c^2 = F'', a^2 = F' cot(w/2)/2, b^2 = F' tan(w/2)/2; the history has radius a(0) = 1."""
import math
F1 = lambda w: (1.5*(w - math.sin(w)*math.cos(w)))**(1/3) if w > 1e-3 else w*(1 - w*w/15)
def c(w, h=1e-5): return math.sqrt((F1(w+h) - F1(w-h))/(2*h))
n = 20000; H = math.pi/n; d = sum(0.5*c((i+0.5)*H) for i in range(n))*H
print("the edge lies", round(d, 5), "radii away")
prev = None
for e in (0.1, 0.05, 0.025):                       # how the lengths go near the edge, by the distance r that is left
    m = 2000; r = sum(0.5*c(math.pi - e*(i+0.5)/m) for i in range(m))*e/m; w = math.pi - e
    now = [math.log(r), math.log(c(w)), 0.5*math.log(F1(w)/math.tan(w/2)/2), 0.5*math.log(F1(w)*math.tan(w/2)/2)]
    if prev: print("powers of the distance left: c %.3f, a %.3f, b %.3f" % tuple((x-y)/(now[0]-prev[0]) for x, y in zip(now[1:], prev[1:])))
    prev = now
print("so c goes as the root of r, and the curving across it as 1/(4 r r): without bound")
# the stretch, step 3: subalgebras of the motions of the saddle with an open orbit: (dimension, open orbit?, largest real part of ad)
import itertools, random
random.seed(1)
def E(i, j, s): return [[(1 if (r, k) == (i, j) else s if (r, k) == (j, i) else 0) for k in range(4)] for r in range(4)]
K = {"b1": E(0,1,1), "b2": E(0,2,1), "b3": E(0,3,1), "r12": E(1,2,-1), "r13": E(1,3,-1), "r23": E(2,3,-1)}
lin = lambda **q: [[sum(v*K[k][r][s] for k, v in q.items()) for s in range(4)] for r in range(4)]
n1, n2 = lin(b1=1, r13=1), lin(b2=1, r23=1); subs = {"turnings": [K["r12"],K["r13"],K["r23"]], "those of a plane saddle": [K["b1"],K["b2"],K["r12"]], "shears and their turn": [n1,n2,K["r12"]],
  "stretch and shears": [K["b3"],n1,n2], "stretch with a twist, and shears": [lin(b3=1,r12=0.7),n1,n2], "stretch, turn, shears": [K["b3"],K["r12"],n1,n2]}
def rank(M):
    M = [list(map(float, r)) for r in M]; k = 0
    for col in range(len(M[0])):
        p = max(range(k, len(M)), key=lambda i: abs(M[i][col]), default=None)
        if p is None or abs(M[p][col]) < 1e-9: continue
        M[k], M[p] = M[p], M[k]
        for i in range(k+1, len(M)): f = M[i][col]/M[k][col]; M[i] = [x - f*y for x, y in zip(M[i], M[k])]
        k += 1
        if k == len(M): break
    return k
mul = lambda A, B: [[sum(A[i][k]*B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
for name, S in subs.items():
    flat = [[x for r in A for x in r] for A in S]; br = [[x-y for r, s in zip(mul(A,B), mul(B,A)) for x, y in zip(r, s)] for A, B in itertools.combinations(S, 2)]
    best = 0
    for _ in range(20):
        p = [random.gauss(0, 1) for _ in range(3)]; x = [math.sqrt(1+sum(t*t for t in p))] + p
        best = max(best, rank([[sum(A[i][j]*x[j] for j in range(4)) for i in range(4)] for A in S]))
    print(f"   {name:34s} closed: {rank(flat+br)==len(S)}  directions reached: {best}")
