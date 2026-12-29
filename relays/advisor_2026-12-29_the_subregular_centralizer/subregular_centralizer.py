#!/usr/bin/env python3
"""The centralizer of 2T in e6 under the SUBREGULAR embedding (main's M218; B854's question for the embedding the record
chooses: B1256, B1257, B1274). The advisor seat, 2026-12-29.

Exact e6 over Q (B854's Chevalley construction, copied, with its cocycle, and verified again here). For a given sl2
triple (e, h, f) in e6 the 2T in SL(2) acts on e6 block by block: e6 is the sum of irreducible sl2-modules V_n, each the
span of u_k = ad(f)^k v for a highest-weight vector v, and x^(n-k) y^k <-> ((n-k)!/n!) u_k is an isomorphism of sl2-modules
with Sym^n, on which M in SL(2) acts by (x, y) -> (x, y) M. So each M gives a 78 x 78 matrix A(M) over Q(i), and
  1. A(M) is checked to be an automorphism of e6 (on pairs of basis vectors), for the two generators of 2T: this checks
     the triple, the blocks and the identification together;
  2. the centralizer of 2T is the common fixed space of A(M1) and A(M2), computed exactly over Q(i);
  3. its dimension, its brackets, its own Killing form and e6's Killing form on it are printed.
The same is done for the PRINCIPAL triple, which must give B854's answer (u(1)^4).
Controls that must fail: --plant drops the factorials of the identification, and then (1) fails; and the abelian test is
run on the centralizer of the cyclic group <(1+i+j+k)/2> of order 6, which is not abelian, and must say so.
The standard library and sympy."""
import sys, random
from fractions import Fraction as F
from itertools import product
from math import factorial
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from sympy.polys.domains import QQ_I

PLANT = "--plant" in sys.argv
RESULTS = []
def report(name, ok, detail):
    RESULTS.append(ok); print("DECISIVE: %s: %s (%s)" % (name, "PASS" if ok else "FAIL", detail))

# ---------------------------------------------------------------- e6 over Q (B854's construction)
C = [[2, 0, -1, 0, 0, 0], [0, 2, 0, -1, 0, 0], [-1, 0, 2, -1, 0, 0], [0, -1, -1, 2, -1, 0], [0, 0, 0, -1, 2, -1], [0, 0, 0, 0, -1, 2]]
N = 6        # Bourbaki order: node 3 (index 3) is the branch point, node 1 (index 1) hangs on it
ip = lambda a, b: sum(a[i] * b[j] * C[i][j] for i in range(N) for j in range(N))
pos = [tuple(a) for a in product(range(4), repeat=N) if any(a) and ip(a, a) == 2]
ROOTS = pos + [tuple(-x for x in a) for a in pos]
IDX = {r: k for k, r in enumerate(ROOTS)}
DIM = N + len(ROOTS)
E0 = [[-1 if i == j else ((-1) ** C[i][j] if i < j else 1) for j in range(N)] for i in range(N)]
def eps(a, b):
    s = 1
    for i in range(N):
        for j in range(N):
            if a[i] and b[j] and E0[i][j] == -1 and (a[i] * b[j]) % 2: s = -s
    return s
def bracket_basis(p, q):
    out = {}
    if p < N and q < N: return out
    if p < N:
        b = ROOTS[q - N]; c = sum(b[j] * C[p][j] for j in range(N)); return {q: c} if c else {}
    if q < N:
        a = ROOTS[p - N]; c = -sum(a[j] * C[q][j] for j in range(N)); return {p: c} if c else {}
    a, b = ROOTS[p - N], ROOTS[q - N]; s = tuple(a[i] + b[i] for i in range(N))
    if not any(s):
        sg = eps(a, tuple(-v for v in a)); return {i: sg * a[i] for i in range(N) if a[i]}
    return {N + IDX[s]: eps(a, b)} if s in IDX else {}
BB = [[bracket_basis(p, q) for q in range(DIM)] for p in range(DIM)]
def br(u, v, zero):
    out = [zero] * DIM
    for p, up in enumerate(u):
        if not up: continue
        for q, vq in enumerate(v):
            if not vq: continue
            c = up * vq
            for k, rk in BB[p][q].items(): out[k] += c * rk
    return out
unit = lambda k, one, zero: [one if i == k else zero for i in range(DIM)]

random.seed(854); bad = 0
for _ in range(3000):
    i, j, k = random.sample(range(DIM), 3); z = F(0); o = F(1)
    J = [a + b + c for a, b, c in zip(br(br(unit(i, o, z), unit(j, o, z), z), unit(k, o, z), z),
                                      br(br(unit(j, o, z), unit(k, o, z), z), unit(i, o, z), z),
                                      br(br(unit(k, o, z), unit(i, o, z), z), unit(j, o, z), z))]
    bad += any(J)
print("e6: %d positive roots, dim %d, Jacobi on 3000 random triples: %s" % (len(pos), DIM, "PASS" if not bad else "FAIL %d" % bad))
assert len(pos) == 36 and DIM == 78 and not bad

# ---------------------------------------------------------------- an sl2 triple from a labelling
def triple(labels, seed):
    """h with alpha_j(h) = labels[j]; e generic in the h-degree-2 space; f in degree -2 with [e, f] = h"""
    c = sp.Matrix(C).inv() * sp.Matrix(labels)          # alpha_j(h) = sum_i c_i C[i][j], and C is symmetric
    h = [F(int(sp.Rational(x).p), int(sp.Rational(x).q)) for x in c] + [F(0)] * len(ROOTS)
    deg = lambda r: sum(r[j] * labels[j] for j in range(N))
    up = [r for r in pos if deg(r) == 2]; dn = [tuple(-x for x in r) for r in up]
    rnd = random.Random(seed); e = [F(0)] * DIM
    for r in up: e[N + IDX[r]] = F(rnd.randint(1, 9))
    ds = sp.symbols("d0:%d" % len(dn)); acc = [sp.Integer(0)] * DIM
    for t, r in enumerate(dn):
        for p, ep in enumerate(e):
            if ep:
                for k, rk in BB[p][N + IDX[r]].items(): acc[k] += sp.Rational(ep.numerator, ep.denominator) * rk * ds[t]
    eqs = [acc[k] - sp.Rational(h[k].numerator, h[k].denominator) for k in range(DIM)]
    sol = sp.linsolve([q for q in eqs if q != 0], ds)
    assert sol, "no f: e is not in the orbit of this labelling"
    sol = dict(zip(ds, list(sol)[0])); assert all(v.free_symbols == set() for v in sol.values()), "f is not unique"
    f = [F(0)] * DIM
    for t, r in enumerate(dn):
        v = sp.Rational(sol.get(ds[t], 0)); f[N + IDX[r]] = F(int(v.p), int(v.q))
    z = F(0)
    ok = br(e, f, z) == h and br(h, e, z) == [2 * a for a in e] and br(h, f, z) == [-2 * a for a in f]
    return h, e, f, ok

def blocks(h, e, f):
    """the highest-weight vectors of each V_n, n = the h-eigenvalue, and the basis u_k = ad(f)^k v"""
    z = F(0)
    # h-eigenvalue of e_beta is beta(h) = sum_j beta_j alpha_j(h); h itself is in the Cartan
    hc = h[:N]; aj = [sum(hc[i] * C[i][j] for i in range(N)) for j in range(N)]
    wt = {r: sum(r[j] * aj[j] for j in range(N)) for r in ROOTS}
    out = []
    for n in sorted({int(w) for w in wt.values() if w > 0} | {0}, reverse=True):
        space = [N + IDX[r] for r in ROOTS if wt[r] == n] + (list(range(N)) if n == 0 else [])
        if not space: continue
        rows = [br(e, unit(k, F(1), z), z) for k in space]
        A = sp.Matrix([[sp.Rational(c.numerator, c.denominator) for c in row] for row in rows]).T
        for vec in A.nullspace():
            v = [F(0)] * DIM
            for t, k in enumerate(space):
                q = sp.Rational(vec[t])
                if q: v[k] = F(int(q.p), int(q.q))
            us = [v]
            for _ in range(n): us.append(br(f, us[-1], z))
            out.append((n, us))
    return out

# ---------------------------------------------------------------- 2T, Sym^n, and the action on e6
x, y = sp.symbols("x y")
def q2m(a, b, c, d): return sp.Matrix([[a + b * sp.I, c + d * sp.I], [-c + d * sp.I, a - b * sp.I]])
GEN = {"i": q2m(0, 1, 0, 0), "w": q2m(*[sp.Rational(1, 2)] * 4)}          # i and (1+i+j+k)/2 generate 2T
def symn(M, n):
    X = M[0, 0] * x + M[1, 0] * y; Y = M[0, 1] * x + M[1, 1] * y; cols = []
    for k in range(n + 1):
        p = sp.Poly(sp.expand(X ** (n - k) * Y ** k), x, y); cols.append([p.coeff_monomial(x ** (n - j) * y ** j) for j in range(n + 1)])
    return sp.Matrix(cols).T

def action(blk, M):
    """A(M) on e6 in the standard basis: B diag(Sym^n(M)) B^-1, B the basis Phi(m_k) = ((n-k)!/n!) u_k"""
    cols, diag = [], []
    for n, us in blk:
        for k in range(n + 1):
            c = F(1) if PLANT else F(factorial(n - k), factorial(n))
            cols.append([c * a for a in us[k]])
        diag.append(symn(M, n))
    assert len(cols) == DIM, "the blocks do not span e6: %d" % len(cols)
    B = DomainMatrix([[QQ_I.convert(sp.Rational(cols[j][i].numerator, cols[j][i].denominator)) for j in range(DIM)] for i in range(DIM)], (DIM, DIM), QQ_I)
    D = sp.zeros(DIM, DIM); o = 0
    for S in diag:
        m = S.shape[0]; D[o:o + m, o:o + m] = S; o += m
    Dd = DomainMatrix.from_Matrix(D).convert_to(QQ_I)
    return B * Dd * B.inv()

def is_automorphism(A, samples=400):
    rnd = random.Random(7); zero = QQ_I.zero; one = QQ_I.one; Al = A.to_list()
    col = lambda k: [Al[i][k] for i in range(DIM)]
    for _ in range(samples):
        p, q = rnd.sample(range(DIM), 2)
        lhs = [sum((Al[i][k] * c for k, c in BB[p][q].items()), zero) for i in range(DIM)]
        if lhs != br(col(p), col(q), zero): return False
    return True

def fixed_space(As):
    I = DomainMatrix.eye(DIM, QQ_I); stack = (As[0] - I)
    for A in As[1:]: stack = stack.vstack(A - I)
    return stack.nullspace().to_list()                                          # rows: a basis of the common fixed space, over Q(i)

def centralizer(labels, gens, seed):
    h, e, f, ok = triple(labels, seed)
    blk = blocks(h, e, f); dims = sorted((n + 1 for n, _ in blk), reverse=True)
    As = [action(blk, GEN[g]) for g in gens]
    auto = all(is_automorphism(A) for A in As)
    fx = fixed_space(As) if auto else []
    ab = krank = None
    if fx:
        zero = QQ_I.zero; ab = all(not any(br(a, b, zero)) for a in fx for b in fx)
        if len(fx) <= 4:
            # e6's Killing form on the centralizer, tr(ad a ad b): rank 4 says the abelian algebra is a torus
            def admat(v): return DomainMatrix([[sum((v[p] * BB[p][q].get(k, 0) for p in range(DIM) if v[p]), zero) for q in range(DIM)] for k in range(DIM)], (DIM, DIM), QQ_I)
            ads = [admat(v) for v in fx]
            tr = lambda m: sum((r[i] for i, r in enumerate(m.to_list())), QQ_I.zero)
            K = DomainMatrix([[tr(a * b) for b in ads] for a in ads], (len(ads), len(ads)), QQ_I); krank = K.rank()
    return dict(triple=ok, dims=dims, auto=auto, dim=len(fx), abelian=ab, killing_rank=krank, basis=fx, blocks=blk)

def structure(res):
    """dim z(C), dim [z(C), z(C)], and whether the centralizer of z(C) in e6 is C itself"""
    zero = QQ_I.zero
    rows = lambda v: [[sum((v[p] * BB[p][q].get(k, 0) for p in range(DIM) if v[p]), zero) for q in range(DIM)] for k in range(DIM)]
    Cb = res["basis"]; z = DomainMatrix([r for v in Cb for r in rows(v)], (DIM * len(Cb), DIM), QQ_I).nullspace().to_list()
    der = [d for i, a in enumerate(z) for b in z[i + 1:] for d in [br(a, b, zero)] if any(d)]
    dd = DomainMatrix(der, (len(der), DIM), QQ_I).rank() if der else 0
    zz = DomainMatrix([r for v in z for r in rows(v)], (DIM * len(z), DIM), QQ_I).nullspace().to_list()
    same = DomainMatrix(Cb + zz, (len(Cb) + len(zz), DIM), QQ_I).rank() == len(Cb) == len(zz)
    return len(z), dd, same

if __name__ == "__main__":
    sub = centralizer([2, 2, 2, 0, 2, 2], ["i", "w"], 1257)
    print("subregular: triple %s, blocks %s, automorphisms %s, centralizer dim %d, abelian %s" % (sub["triple"], sub["dims"], sub["auto"], sub["dim"], sub["abelian"]))
    prn = centralizer([2, 2, 2, 2, 2, 2], ["i", "w"], 854)
    print("principal:  triple %s, blocks %s, automorphisms %s, centralizer dim %d, abelian %s" % (prn["triple"], prn["dims"], prn["auto"], prn["dim"], prn["abelian"]))
    report("the subregular triple (2,2,2,0,2,2) is an sl2 triple and its 2T acts on e6 by automorphisms", sub["triple"] and sub["auto"], "blocks %s" % sub["dims"])
    report("the control: the principal triple gives B854's answer, a four-dimensional abelian centralizer", prn["triple"] and prn["auto"] and prn["dim"] == 4 and prn["abelian"] is True, "dim %d, abelian %s" % (prn["dim"], prn["abelian"]))
    cyc = centralizer([2, 2, 2, 0, 2, 2], ["w"], 1257)
    report("the control that must find a non-abelian algebra: the centralizer of the order-6 element alone", cyc["abelian"] is False, "dim %d, abelian %s" % (cyc["dim"], cyc["abelian"]))
    report("THE ANSWER: the centralizer of 2T under the subregular embedding has dimension 4 (B1258)", sub["dim"] == 4, "dim %d" % sub["dim"])
    report("e6's Killing form on it has rank 4, as on the principal one (a torus, B854's table)", sub["killing_rank"] == 4 and prn["killing_rank"] == 4, "ranks %s and %s" % (sub["killing_rank"], prn["killing_rank"]))
    print("DECISIVE: the centralizer of 2T under the subregular embedding is %s" % ("ABELIAN" if sub["abelian"] else "NOT ABELIAN" if sub["abelian"] is False else "not computed"))
    if "--structure" in sys.argv:
        for name, r in (("principal", prn), ("subregular", sub)):
            dz, dd, same = structure(r)
            report("the %s torus: z(C) has dimension 12, its derived algebra 8 (A2), and the centralizer of z(C) is C" % name, (dz, dd, same) == (12, 8, True), "%d, %d, %s" % (dz, dd, same))
    print("ALL CHECKS PASS" if all(RESULTS) else "A CHECK FAILED")
    raise SystemExit(0 if all(RESULTS) else 1)
