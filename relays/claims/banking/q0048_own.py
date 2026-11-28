#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0048: an own recomputation, sharing nothing with the producer's code, of the parts
of the card its definitions fix: S2 (the F_25 Markoff leaves and G_E8) and S3 (the finite-group couplings and the B704
polynomials). S1's |J| values are not recomputed: the card states neither the tau nor where the flux unitaries act.
  F_25 = F_5[d]/(d^2 - 2) as tables on 0..24 (a + 5b for a + b d); the 15 625 points; kappa = x^2 + y^2 + z^2 - xyz - 2;
  L, R, P as index maps; the <L, R>-orbits by union-find; for each orbit of the cusp leaf a pair (A, B) in SL(2, F_25)
  with (tr A, tr B, tr AB) its point, and the order of <A, B>; SL(2, F_25) enumerated, its commutator subgroup;
  BD_5 = <r, j | r^5, j^2 = -1, j r j^-1 = r^-1> in normal form; G_E8 = (SL(2, F_25) x BD_5) / <(-I, j^2)> counted by
  construction; Hom(S_3 x Z_3, BD_5) enumerated; BD_5 as the Borel subgroup of SL(2, F_5); a binary tetrahedral group
  inside SL(2, F_5); the polynomials by sympy.
    python3 relays/claims/banking/q0048_own.py                 the decisive run
    python3 relays/claims/banking/q0048_own.py --plant-kappa   the failing control: kappa with +xyz, which the moves do
                                                               not keep
Exit 0 when every recomputed value comes out as the card states; 1 otherwise."""
import sys
from collections import deque, Counter
from itertools import product
import numpy as np
import sympy

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-kappa"]):
    print("usage: no argument, or --plant-kappa"); sys.exit(2)
PLANT = ARGS == ["--plant-kappa"]
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got))
    if not good:
        ok = False

# F_25
el = [(a, b) for b in range(5) for a in range(5)]          # index a + 5b
idx = {e: i for i, e in enumerate(el)}
ADD = np.array([[idx[((u[0] + v[0]) % 5, (u[1] + v[1]) % 5)] for v in el] for u in el])
MUL = np.array([[idx[((u[0] * v[0] + 2 * u[1] * v[1]) % 5, (u[0] * v[1] + u[1] * v[0]) % 5)] for v in el] for u in el])
NEG = np.array([idx[((-u[0]) % 5, (-u[1]) % 5)] for u in el])
ZERO, ONE, TWO = idx[(0, 0)], idx[(1, 0)], idx[(2, 0)]
assert all(any(MUL[u, v] == ONE for v in range(25)) for u in range(25) if u != ZERO)
sub = lambda a, b: ADD[a, NEG[b]]

X, Y, Z = np.meshgrid(np.arange(25), np.arange(25), np.arange(25), indexing="ij")
X, Y, Z = X.ravel(), Y.ravel(), Z.ravel()
code = lambda x, y, z: (x * 25 + y) * 25 + z
def kappa(x, y, z):
    s = ADD[ADD[MUL[x, x], MUL[y, y]], MUL[z, z]]
    xyz = MUL[MUL[x, y], z]
    s = ADD[s, xyz] if PLANT else sub(s, xyz)
    return sub(s, TWO)
K = kappa(X, Y, Z)
Lm = code(X, Z, sub(MUL[X, Z], Y)); Rm = code(Z, Y, sub(MUL[Y, Z], X)); Pm = code(Y, X, Z)
cons = all(bool(np.all(K[m] == K)) for m in (Lm, Rm, Pm))
fixed = [(el[X[i]], el[Y[i]], el[Z[i]]) for i in np.where((Lm == np.arange(15625)) & (Rm == np.arange(15625)))[0]]
par = np.arange(15625)
def find(a):
    while par[a] != a:
        par[a] = par[par[a]]; a = par[a]
    return a
for m in (Lm, Rm):
    for i in range(15625):
        a, b = find(i), find(int(m[i]))
        if a != b:
            par[a] = b
root = np.array([find(i) for i in range(15625)])
orbits = {}
for i, r in enumerate(root):
    orbits.setdefault(int(r), []).append(i)
p_ok = all(len({int(root[Pm[i]]) for i in o}) == 1 for o in orbits.values())       # P maps each orbit onto one orbit
p_self = all(int(root[Pm[o[0]]]) == r for r, o in orbits.items())                  # and onto itself
cusp_k = sub(ZERO, TWO)
cusp = [o for o in orbits.values() if K[o[0]] == cusp_k]
cusp_sizes = sorted((len(o) for o in cusp), reverse=True)
F5 = {idx[(a, 0)] for a in range(5)}
f5_cusp = {i for o in cusp for i in o if {int(X[i]), int(Y[i]), int(Z[i])} <= F5}
origin = code(ZERO, ZERO, ZERO)
desc = {}
for o in cusp:
    desc[len(o)] = set(o) == f5_cusp - {origin}                 # the orbit is every F_5-point of the leaf but 0

# SL(2, F_25): matrices as (a, b, c, d) index tuples
SL = [(a, b, c, d) for a in range(25) for b in range(25) for c in range(25) for d in range(25)
      if sub(MUL[a, d], MUL[b, c]) == ONE]
def mm(A, B):
    a, b, c, d = A; e, f, g, h = B
    return (ADD[MUL[a, e], MUL[b, g]], ADD[MUL[a, f], MUL[b, h]], ADD[MUL[c, e], MUL[d, g]], ADD[MUL[c, f], MUL[d, h]])
def minv(A):
    a, b, c, d = A
    return (d, NEG[b], NEG[c], a)
I2 = (ONE, ZERO, ZERO, ONE)
def gen_group(gens, mul, e):
    seen = {e}; q = deque([e])
    while q:
        g = q.popleft()
        for s in gens:
            h = mul(g, s)
            if h not in seen:
                seen.add(h); q.append(h)
    return seen
tr = lambda A: ADD[A[0], A[3]]
orders = {}
for o in cusp:
    x, y, z = int(X[o[0]]), int(Y[o[0]]), int(Z[o[0]])
    A = next(M for M in SL if tr(M) == x)
    B = next(M for M in SL if tr(M) == y and tr(mm(A, M)) == z)
    orders[len(o)] = len(gen_group([A, B], lambda g, s: tuple(int(v) for v in mm(g, s)), I2))
rng = np.random.default_rng(5)
comms = []
for _ in range(12):
    A, B = SL[int(rng.integers(len(SL)))], SL[int(rng.integers(len(SL)))]
    comms.append(tuple(int(v) for v in mm(mm(A, B), mm(minv(A), minv(B)))))
derived = len(gen_group(comms, lambda g, s: tuple(int(v) for v in mm(g, s)), I2))

# BD_5 and G_E8
def bmul(g, k):
    s1, a1, b1 = g; s2, a2, b2 = k
    return (s1 * s2 * (-1 if b1 and b2 else 1), (a1 + (a2 if b1 == 0 else -a2)) % 5, b1 ^ b2)
BD = [(s, a, b) for s in (1, -1) for a in range(5) for b in (0, 1)]
E5 = (1, 0, 0); J2 = (-1, 0, 0)
binv = lambda g: next(k for k in BD if bmul(g, k) == E5)
bd_comm = gen_group([bmul(bmul(a, b), bmul(binv(a), binv(b))) for a in BD for b in BD], bmul, E5)
bd_ab = len(BD) // len(bd_comm)
centre_sl = [A for A in SL if all(mm(A, B) == mm(B, A) for B in comms + [SL[1], SL[7], SL[100]])]
centre_bd = [g for g in BD if all(bmul(g, k) == bmul(k, g) for k in BD)]
GE8 = len(SL) * len(BD) // 2
# the derived subgroup of the central product: (SL' x BD_5') with (-I, j^2) identified; j^2 lies in BD_5' or not
j2_in_der = J2 in bd_comm
GE8_der = len(SL) * len(bd_comm) // (2 if j2_in_der else 1) if derived == len(SL) else None
GE8_ab = GE8 // GE8_der if GE8_der else None
GE8_centre = len(centre_sl) * len(centre_bd) // 2
show("S2 F_25 a field; moves keep kappa; <L, R>'s global fixed points; P maps each orbit onto an orbit (onto itself); "
     "the cusp leaf's points and orbit sizes; for each orbit, whether it is every F_5-point of the leaf but the origin, and |<A, B>| at a "
     "representative; |SL(2, F_25)|, its derived subgroup; |BD_5^ab|; |G_E8|, |[G_E8, G_E8]|, |G_E8^ab|, |Z(G_E8)|",
     (cons, fixed, p_ok, p_self, sum(cusp_sizes), cusp_sizes,
      {k: desc[k] for k in sorted(desc, reverse=True)}, {k: orders[k] for k in sorted(orders, reverse=True)},
      len(SL), derived, bd_ab, GE8, GE8_der, GE8_ab, GE8_centre),
     cons and len(fixed) == 2 and p_ok and cusp_sizes == [600, 60, 40, 1] and len(SL) == 15600 and derived == 15600 and
     GE8 == 156000 and GE8_der == 78000 and GE8_ab == 2 and GE8_centre == 2 and desc[40] and
     orders == {600: 15600, 60: 240, 40: 120, 1: 8})

# S3
def homs_Q3_to(G, mul, e):
    def pw(g, n):
        out = e
        for _ in range(n):
            out = mul(out, g)
        return out
    out = []
    for a, b, c in product(G, repeat=3):
        if pw(a, 3) != e or pw(b, 2) != e or pw(c, 3) != e:
            continue
        if mul(mul(b, a), mul(b, a)) != e:
            continue
        if mul(a, c) != mul(c, a) or mul(b, c) != mul(c, b):
            continue
        out.append(len(gen_group([a, b, c], mul, e)))
    return out
hq = homs_Q3_to(BD, bmul, E5)
F5m = lambda A, B: ((A[0] * B[0] + A[1] * B[2]) % 5, (A[0] * B[1] + A[1] * B[3]) % 5, (A[2] * B[0] + A[3] * B[2]) % 5,
                    (A[2] * B[1] + A[3] * B[3]) % 5)
e5 = (1, 0, 0, 1)
rr, jj = (1, 1, 0, 1), (2, 0, 0, 3)
pw5 = lambda g, n: e5 if n == 0 else F5m(pw5(g, n - 1), g)
jinv = (3, 0, 0, 2)
borel = gen_group([rr, jj], F5m, e5)
bd_in = pw5(rr, 5) == e5 and pw5(jj, 2) == (4, 0, 0, 4) and F5m(F5m(jj, rr), jinv) == pw5(rr, 4) and len(borel) == 20
SL5 = [(a, b, c, d) for a, b, c, d in product(range(5), repeat=4) if (a * d - b * c) % 5 == 1]
minus = (4, 0, 0, 4)
q8 = None
for i in SL5:
    if F5m(i, i) != minus:
        continue
    for j in SL5:
        if F5m(j, j) == minus and F5m(i, j) == F5m(minus, F5m(j, i)):
            q8 = (i, j); break
    if q8:
        break
Q8 = gen_group(list(q8), F5m, e5)
inv5 = lambda A: (A[3], (-A[1]) % 5, (-A[2]) % 5, A[0])
twoT = None
for t in SL5:
    if pw5(t, 3) == e5 and t != e5 and all(F5m(F5m(t, g), inv5(t)) in Q8 for g in Q8):
        twoT = gen_group(list(q8) + [t], F5m, e5); break
centre_2T = [g for g in twoT if all(F5m(g, h) == F5m(h, g) for h in twoT)]
v3 = sympy.multiplicity(3, GE8)
x = sympy.symbols("x")
cube = sympy.Poly(x ** 8 + 20 * x ** 6 + 382 * x ** 4 - 3900 * x ** 2 + 19881, x)
v4 = sympy.Poly(x ** 4 - 4 * x ** 2 + 64, x)
mc = sympy.Poly(sympy.minimal_polynomial(sympy.sqrt(-3) + sympy.sqrt(5) + sympy.sqrt(-7), x), x)
mv = sympy.Poly(sympy.minimal_polynomial(sympy.sqrt(-3) + sympy.sqrt(5), x), x)
show("S3 image orders of Hom(S_3 x Z_3, BD_5); BD_5 as SL(2, F_5)'s Borel subgroup; a binary tetrahedral group in "
     "SL(2, F_5) (order, |Q_8|, centre); v_3(|G_E8|) against 9 | 18; the degree-8 polynomial irreducible and the minimal "
     "polynomial of sqrt(-3) + sqrt(5) + sqrt(-7); the degree-4 one irreducible and that of sqrt(-3) + sqrt(5)",
     (sorted(Counter(hq).items()), bd_in, (len(twoT), len(Q8), len(centre_2T)), v3, cube.is_irreducible, mc == cube,
      v4.is_irreducible, mv == v4),
     set(hq) <= {1, 2} and bd_in and (len(twoT), len(Q8), len(centre_2T)) == (24, 8, 2) and v3 == 1 and
     cube.is_irreducible and mc == cube and v4.is_irreducible and mv == v4)
sys.exit(0 if ok else 1)
