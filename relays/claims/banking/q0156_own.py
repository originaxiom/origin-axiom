#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0156: an own recomputation from the claim card's definitions alone, sharing nothing
with the producer's code. Derivation only: no value is compared with a measured one. Exact over F_25 = F_5[d]/(d^2 - 2),
Z and Q.
  G SL(2, F_25), its perfectness, a Q_8 with [i, j] = -I; BD_5 and its abelianization; G_E8 = (SL x BD_5)/<(-I, j^2)>:
    order, centre, commutator subgroup, abelianization;
  M the F_25 Markoff-Fricke variety: leaves, kappa under L, R, P, global <L, R> fixed points, P on leaves, the cusp leaf's
    <L, R>-orbits, the generated subgroups (this seat's lift), m004's Riley fiber triple, Fr and P o Fr fixed points;
  H Hom tables among Q_3, 2T, BD_5; embeddings of BD_5 and 2T in SL(2, F_5); v_3(156000);
  B the B704 minimal polynomials over Q, their irreducibility, and the Kronecker checks for 7 <= p <= 97.
    python3 relays/claims/banking/q0156_own.py               the decisive run
    python3 relays/claims/banking/q0156_own.py --control     the failing control: R(x, y, z) = (z, y, y z + x)
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
from collections import deque, Counter
from itertools import product
import sympy as sp

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True


def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False


# F_25: a + b d stored as a + 5 b
def fadd(x, y):
    return (x % 5 + y % 5) % 5 + 5 * ((x // 5 + y // 5) % 5)
def fneg(x):
    return (-(x % 5)) % 5 + 5 * ((-(x // 5)) % 5)
def fmul(x, y):
    a, b, c, e = x % 5, x // 5, y % 5, y // 5
    return (a * c + 2 * b * e) % 5 + 5 * ((a * e + b * c) % 5)
INV = {x: next(y for y in range(1, 25) if fmul(x, y) == 1) for x in range(1, 25)}
def fsub(x, y):
    return fadd(x, fneg(y))
def frob(x):
    return x % 5 + 5 * ((-(x // 5)) % 5)
D = 5                                                   # d
SQ = {}
for x in range(25):
    SQ.setdefault(fmul(x, x), []).append(x)

# 2 x 2 matrices over F_25 as tuples (a, b, c, e)
def mm(A, B):
    a, b, c, e = A; p, q, r, s = B
    return (fadd(fmul(a, p), fmul(b, r)), fadd(fmul(a, q), fmul(b, s)), fadd(fmul(c, p), fmul(e, r)), fadd(fmul(c, q), fmul(e, s)))
def minv(A):
    a, b, c, e = A
    return (e, fneg(b), fneg(c), a)
I2 = (1, 0, 0, 1); NI2 = (4, 0, 0, 4)
def closure(gens, mul, e):
    S = {e}; dq = deque([e])
    while dq:
        x = dq.popleft()
        for g in gens:
            y = mul(x, g)
            if y not in S:
                S.add(y); dq.append(y)
    return S
SLg = [(1, 1, 0, 1), (1, D, 0, 1), (1, 0, 1, 1), (1, 0, D, 1)]
SL = closure(SLg, mm, I2)
comm = lambda X, Y: mm(mm(X, Y), mm(minv(X), minv(Y)))
SLl = sorted(SL)
cg = [comm(SLl[i], SLl[(7 * i + 3) % len(SLl)]) for i in range(0, len(SLl), 397)]
perfect = len(closure(cg, mm, I2)) == len(SL)
order4 = [X for X in SLl if mm(X, X) == NI2]
q8 = next(((X, Y) for X in order4[:40] for Y in order4 if mm(X, Y) == mm(NI2, mm(Y, X)) and comm(X, Y) == NI2), None)
# BD_5 as pairs (k, e): r^k j^e, j^2 = -1 = r^0 j^2 ... use (k, e) with e in 0..3, j r j^-1 = r^-1
def bmul(x, y):
    k1, e1 = x; k2, e2 = y
    return ((k1 + (k2 if e1 % 2 == 0 else -k2)) % 5, (e1 + e2) % 4)
BD = closure([(1, 0), (0, 1)], bmul, (0, 0))
binv = {x: next(y for y in BD if bmul(x, y) == (0, 0)) for x in BD}
bcomm = closure([bmul(bmul(x, y), bmul(binv[x], binv[y])) for x in BD for y in BD], bmul, (0, 0))
bd_ab = len(BD) // len(bcomm)
j2 = (0, 2)
def canon(M, b):
    return min((M, b), (mm(NI2, M), bmul(j2, b)))
G = {canon(M, b) for M in SL for b in BD}
GC = {canon(M, b) for M in SL for b in bcomm}                  # image of [SL, SL] x [BD_5, BD_5]
gens_G = [canon(g, (0, 0)) for g in SLg] + [canon(I2, (1, 0)), canon(I2, (0, 1))]
def gmul(x, y):
    return canon(mm(x[0], y[0]), bmul(x[1], y[1]))
centre = [x for x in G if all(gmul(x, g) == gmul(g, x) for g in gens_G)]
show("G |SL(2,F25)|, perfect, Q_8 with [i,j] = -I; |BD_5|, |BD_5^ab|; |G_E8|, |Z|, |[G,G]|, |G^ab|:",
     (len(SL), perfect, q8 is not None, len(BD), bd_ab, len(G), len(centre), len(GC), len(G) // len(GC)),
     (len(SL), perfect, q8 is not None, len(BD), bd_ab, len(G), len(centre), len(GC), len(G) // len(GC))
     == (15600, True, True, 20, 4, 156000, 2, 78000, 2))

# the Markoff-Fricke variety
def kappa(v):
    x, y, z = v
    return fsub(fsub(fadd(fadd(fmul(x, x), fmul(y, y)), fmul(z, z)), fmul(fmul(x, y), z)), 2)
Lm = lambda v: (v[0], v[2], fsub(fmul(v[0], v[2]), v[1]))
Rm = (lambda v: (v[2], v[1], fadd(fmul(v[1], v[2]), v[0]))) if CONTROL else (lambda v: (v[2], v[1], fsub(fmul(v[1], v[2]), v[0])))
Pm = lambda v: (v[1], v[0], v[2])
PTS = list(product(range(25), repeat=3))
leaves = Counter(kappa(v) for v in PTS)
cons = all(kappa(f(v)) == kappa(v) for v in PTS for f in (Lm, Rm, Pm))
fixed = sorted(v for v in PTS if Lm(v) == v and Rm(v) == v)
cusp = [v for v in PTS if kappa(v) == fneg(2)]
cs = set(cusp)
orbs, seen = [], set()
for v in cusp:
    if v in seen:
        continue
    O = {v}; dq = deque([v])
    while dq:
        u = dq.popleft()
        for f in (Lm, Rm):
            t = f(u)
            if t in cs and t not in O:
                O.add(t); dq.append(t)
    seen |= O; orbs.append(O)
orbs.sort(key=len, reverse=True)
def lift(v):
    x, y, z = v
    A = (x, 4, 1, 0)                                            # [[x, -1], [1, 0]]
    for t in range(25):
        s = fsub(y, t)
        # q^2 + (x t - z) q + 1 - t (y - t) = 0, r = x t + q - z
        bq = fsub(fmul(x, t), z); c0 = fsub(1, fmul(t, s))
        disc = fsub(fmul(bq, bq), fmul(4, c0))
        if disc in SQ:
            q = fmul(fsub(SQ[disc][0], bq), INV[2])
            r = fsub(fadd(fmul(x, t), q), z)
            B = (t, q, r, s)
            assert fsub(fmul(t, s), fmul(q, r)) == 1
            AB = mm(A, B)
            assert fadd(AB[0], AB[3]) == z
            return A, B
    return None
gen_orders = []
for O in orbs:
    v = min(O)
    A, B = lift(v)
    gen_orders.append(len(closure([A, B], mm, I2)))
w = next(x for x in range(25) if fadd(fsub(fmul(x, x), x), 1) == 0)
A0, B0 = (1, 1, 0, 1), (1, 0, w, 1)
u = mm(A0, minv(B0)); vv = mm(minv(B0), A0)
tr = lambda M: fadd(M[0], M[3])
riley = (tr(u), tr(vv), tr(mm(u, vv)))
riley_in = next((len(O) for O in orbs if riley in O), None)
FrP = lambda v: (frob(v[1]), frob(v[0]), frob(v[2]))
fixes = sorted((len(O), sum(1 for t in O if tuple(map(frob, t)) == t), sum(1 for t in O if FrP(t) == t)) for O in orbs)
p_leaf = all(kappa(Pm(v)) == kappa(v) for v in PTS)
show("M points, leaves, kappa conserved by L, R, P; global <L,R> fixed points; P keeps every leaf:",
     (len(PTS), len(leaves), cons, len(fixed), p_leaf), (len(PTS), len(leaves), cons, len(fixed), p_leaf) == (15625, 25, True, 2, True))
show("M cusp leaf: size, orbit sizes, generated-group orders, Riley triple's orbit, (size, |Fix Fr|, |Fix P o Fr|):",
     (len(cusp), [len(O) for O in orbs], gen_orders, riley_in, fixes),
     len(cusp) == 701 and [len(O) for O in orbs] == [600, 60, 40, 1] and gen_orders == [15600, 240, 120, 8]
     and riley_in == 600 and fixes == [(1, 1, 1), (40, 40, 4), (60, 0, 2), (600, 0, 12)])

# Hom tables
def group(elems, mul, gens):
    E = sorted(elems)
    return {"E": E, "mul": mul, "gens": gens, "e": next(x for x in E if all(mul(x, y) == y for y in E))}
def homs(G1, G2):
    out = []
    for imgs in product(G2["E"], repeat=len(G1["gens"])):
        phi = {G1["e"]: G2["e"]}; dq = deque([G1["e"]]); good = True
        while dq and good:
            x = dq.popleft()
            for g, h in zip(G1["gens"], imgs):
                y = G1["mul"](x, g); t = G2["mul"](phi[x], h)
                if y in phi:
                    if phi[y] != t:
                        good = False; break
                else:
                    phi[y] = t; dq.append(y)
        if good:
            out.append(len(set(phi.values())))
    return out
def s3z3mul(a, b):
    (p, x), (q, y) = a, b
    return (tuple(p[q[i]] for i in range(3)), (x + y) % 3)
S3 = [(0, 1, 2), (1, 0, 2), (0, 2, 1), (2, 1, 0), (1, 2, 0), (2, 0, 1)]
Q3 = group([(p, z) for p in S3 for z in range(3)], s3z3mul, [((1, 0, 2), 0), ((1, 2, 0), 1)])
def m3(A, B):
    a, b, c, e = A; p, q, r, s = B
    return ((a * p + b * r) % 3, (a * q + b * s) % 3, (c * p + e * r) % 3, (c * q + e * s) % 3)
T2 = group(closure([(1, 1, 0, 1), (1, 0, 1, 1)], m3, (1, 0, 0, 1)), m3, [(1, 1, 0, 1), (1, 0, 1, 1)])
B5 = group(BD, bmul, [(1, 0), (0, 1)])
GR = {"Q_3": Q3, "2T": T2, "BD_5": B5}
table = {}
for a_ in GR:
    for b_ in GR:
        h = homs(GR[a_], GR[b_])
        table["%s->%s" % (a_, b_)] = (len(h), sorted(set(h)))
def m5(A, B):
    a, b, c, e = A; p, q, r, s = B
    return ((a * p + b * r) % 5, (a * q + b * s) % 5, (c * p + e * r) % 5, (c * q + e * s) % 5)
SL5 = group(closure([(1, 1, 0, 1), (1, 0, 1, 1)], m5, (1, 0, 0, 1)), m5, [(1, 1, 0, 1), (1, 0, 1, 1)])
emb = {nm: max(homs(GR[nm], SL5)) == len(GR[nm]["E"]) for nm in ("BD_5", "2T")}
v3 = sp.multiplicity(3, 156000)
hom_ok = (set(table["Q_3->BD_5"][1]) <= {1, 2} and set(table["BD_5->Q_3"][1]) <= {1, 2} and table["2T->BD_5"] == (1, [1])
          and all(emb.values()) and v3 == 1)
show("H (|Hom|, image sizes) for each ordered pair; BD_5, 2T embed in SL(2,F_5); v_3(156000):", (table, emb, v3), hom_ok)

# B704
X = sp.symbols("x")
m8 = sp.minimal_polynomial(sp.sqrt(-3) + sp.sqrt(5) + sp.sqrt(-7), X)
m4 = sp.minimal_polynomial(sp.sqrt(-3) + sp.sqrt(5), X)
c8 = sp.Poly(X ** 8 + 20 * X ** 6 + 382 * X ** 4 - 3900 * X ** 2 + 19881, X)
c4 = sp.Poly(X ** 4 - 4 * X ** 2 + 64, X)
irr = c8.is_irreducible and c4.is_irreducible
kr = []
for p in sp.primerange(7, 98):
    L3, L5, L7 = sp.jacobi_symbol(-3 % p, p), sp.jacobi_symbol(5, p), sp.jacobi_symbol(-7 % p, p)
    mult = sp.jacobi_symbol(105 % p, p) == L3 * L5 * L7
    if p == 7:
        kr.append(mult); continue
    roots = len(sp.Poly(c8.as_expr(), X, modulus=p).ground_roots())
    kr.append(mult and ((roots == 8) == (L3 == L5 == L7 == 1)))
show("B min polys equal the card's (deg 8, deg 4), irreducible; Kronecker checks at the 22 primes 7..97:",
     (sp.Poly(m8, X) == c8, sp.Poly(m4, X) == c4, irr, "%d/%d" % (sum(kr), len(kr))),
     sp.Poly(m8, X) == c8 and sp.Poly(m4, X) == c4 and irr and all(kr) and len(kr) == 22)
sys.exit(0 if not CONTROL else (1 if not ok else 0))
