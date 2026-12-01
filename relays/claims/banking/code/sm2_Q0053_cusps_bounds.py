#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0053's finite instances. E1 the integer cusp surface x^2 + y^2 + z^2 = xyz in a box; E2 the 2-adic
neighbourhoods N_{2^k}, k = 3..7; E3 eta_k, the top sheets mod 125 and 343, the Deck orders and the W_+ eigenvalues against the stated
Chebyshev polynomials; E4 the Jacobian ratios, [tau*, W_6*] = 0 and the charged dimensions on the coordinate ring. sympy, numpy, the
standard library.

    python3 relays/claims/banking/code/sm2_Q0053_cusps.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0053_cusps.py --control  # tau(x, y, z) = (y, z, x) in place of the swap: E4 must fail
"""
import math, sys
from collections import Counter
import numpy as np
import sympy as sp
def _bnd(x, b):
    """M15: a residual below the bound this script tests is printed as that bound"""
    return b if x < b else x
CONTROL = "--control" in sys.argv
ok = {}

# ---------- E1: X_{-2}(Z) in the box |x|, |y|, |z| <= B
B = 600
Lm = lambda v: (v[0], v[2], v[0] * v[2] - v[1]); Rm = lambda v: (v[2], v[1], v[1] * v[2] - v[0])
Li = lambda v: (v[0], v[0] * v[1] - v[2], v[1]); Ri = lambda v: (v[0] * v[1] - v[2], v[1], v[0])
sols = []
for x in range(-B, B + 1):
    for y in range(-B, B + 1):
        dsc = (x * y) ** 2 - 4 * (x * x + y * y)
        if dsc < 0: continue
        r = math.isqrt(dsc)
        if r * r != dsc: continue
        for z in {(x * y + r) // 2, (x * y - r) // 2}:
            if (x * y + r) % 2 == 0 and abs(z) <= B and x * x + y * y + z * z == x * y * z: sols.append((x, y, z))
sols = sorted(set(sols))
l1 = lambda v: sum(abs(t) for t in v)
def descend(v):
    while True:
        nxt = min((m(v) for m in (Lm, Rm, Li, Ri)), key=l1)
        if l1(nxt) >= l1(v): return v
        v = nxt
ends = Counter(descend(v) for v in sols if v != (0, 0, 0))
# orbits of the four ends under <L, R> (within a box large enough to connect them)
def orb(s, lim=200):
    O = {s}; st = [s]
    while st:
        v = st.pop()
        for m in (Lm, Rm, Li, Ri):
            u = m(v)
            if max(map(abs, u)) <= lim and u not in O: O.add(u); st.append(u)
    return O
Op, Om = orb((3, 3, 3)), orb((3, -3, -3))
mixed = [(3, -3, -3), (-3, 3, -3), (-3, -3, 3)]
Mc = lambda v: Li(Rm(v))
cyc = [Mc(v) for v in mixed]
classes = sorted({tuple((t // 3) % 2 for t in v) for v in sols if v != (0, 0, 0)})
div3 = all(t % 3 == 0 for v in sols for t in v)
# <L, R> on the scaled classes mod 2: (a, b, c) -> (a, c, 3ac - b)
cls = [(0, 1, 1), (1, 0, 1), (1, 1, 0), (1, 1, 1)]
Lsc2 = lambda v: (v[0], v[2], (3 * v[0] * v[2] - v[1]) % 2); Rsc2 = lambda v: (v[2], v[1], (3 * v[1] * v[2] - v[0]) % 2)
from sympy.combinatorics import Permutation, PermutationGroup
G2 = PermutationGroup([Permutation([cls.index(m(v)) for v in cls]) for m in (Lsc2, Rsc2)])
print("DECISIVE: E1 box %d: %d nonzero solutions, all divisible by 3: %s; descents end at %s; (3,3,3) and (3,-3,-3) orbits disjoint "
      "(to 200): %s, mixed points in the second: %s; M_cyc = L^-1 R maps %s to %s; classes of (x/3, y/3, z/3) mod 2: %s; "
      "<L, R> on them of order %d, transitive %s"
      % (B, len(sols) - 1, div3, dict(sorted(ends.items())), not (Op & Om), all(m in Om for m in mixed), mixed, cyc, classes,
         G2.order(), G2.is_transitive()))
ok["E1"] = (div3 and set(ends) <= {(3, 3, 3)} | set(mixed) and not (Op & Om) and all(m in Om for m in mixed)
            and cyc == [mixed[1], mixed[2], mixed[0]] and classes == cls and G2.order() == 12 and G2.is_transitive())

# ---------- E2: N_{2^k}
x_ = sp.symbols("x")
e2 = []; e2ok = True
for k in range(3, 8):
    N = 2 ** k
    pts = [(a, b, c) for a in range(0, N, 2) for b in range(0, N, 2) for c in range(0, N, 2)
           if (a * a + b * b + c * c - a * b * c) % N == 0]
    ix = {v: i for i, v in enumerate(pts)}
    pL = [ix[(v[0], v[2], (v[0] * v[2] - v[1]) % N)] for v in pts]; pR = [ix[(v[2], v[1], (v[1] * v[2] - v[0]) % N)] for v in pts]
    G = PermutationGroup([Permutation(pL), Permutation(pR)])
    mo = max(len(o) for o in G.orbits())
    W = sp.zeros(len(pts), len(pts)) if len(pts) <= 64 else None
    fac = None
    if W is not None:
        for i in range(len(pts)): W[pL[i], i] += 1; W[pR[i], i] += 1
        cp = W.charpoly(x_).as_expr()
        fac = all(sp.rem(cp, f, x_) == 0 for f in (x_ ** 2 - x_ + 2, x_ ** 2 + x_ + 2))
    else:   # numerically, the four roots (+-1 +- i sqrt 7)/2 among the eigenvalues
        Wn = np.zeros((len(pts), len(pts)))
        for i in range(len(pts)): Wn[pL[i], i] += 1; Wn[pR[i], i] += 1
        ev = np.linalg.eigvals(Wn)
        fac = all(min(abs(ev - complex(sa, sb * math.sqrt(7)) / 2)) < 1e-8 for sa in (1, -1) for sb in (1, -1))
    e2.append((k, len(pts), G.order(), mo, fac)); e2ok &= G.order() == 24 and fac is True
print("DECISIVE: E2 (k, |N_2^k|, |<L, R>|, max orbit, W_+ carries (x^2 - x + 2)(x^2 + x + 2)): %s" % e2)
ok["E2"] = e2ok and [t[1] for t in e2] == [32, 64, 256, 512, 2048] and [t[3] for t in e2] == [24, 12, 24, 24, 24]

# ---------- E3: eta_k, the top sheets, Deck orders, the W_+ eigenvalues
def eta_ok(p, k):
    M = p ** k
    for a in range(0, M, p):
        for b in range(0, M, p):
            for c in range(0, M, p):
                F = a * a + b * b + c * c - a * b * c
                if F % M: continue
                e0 = (F // M) % p
                a2 = a + M; F2 = a2 * a2 + b * b + c * c - a2 * b * c
                if (F2 // M) % p != e0: return False
                for u in ((a, c, a * c - b), (c, b, b * c - a)):
                    Fu = sum(t * t for t in u) - u[0] * u[1] * u[2]
                    if (Fu // M) % p != e0: return False
    return True
etas = {(p, k): eta_ok(p, k) for p, k in ((3, 2), (3, 3), (5, 2), (5, 3), (7, 2))}
def scaled_orbits(p, k):
    """top sheet of N_{p^k} in scaled coordinates mod p^(k-1): (a, b, c) not all 0 mod p, a^2 + b^2 + c^2 - p abc = 0 mod p^(k-2)"""
    M = p ** (k - 1); m2 = p ** (k - 2)
    Ls = lambda v: (v[0], v[2], (p * v[0] * v[2] - v[1]) % M); Rs = lambda v: (v[2], v[1], (p * v[1] * v[2] - v[0]) % M)
    pts = {(a, b, c) for a in range(M) for b in range(M) for c in range(M)
           if (a % p or b % p or c % p) and (a * a + b * b + c * c - p * a * b * c) % m2 == 0}
    orbs = []; rest = set(pts)
    while rest:
        s = min(rest); O = {s}; st = [s]
        while st:
            v = st.pop()
            for f in (Ls, Rs):
                u = f(v)
                if u not in O: O.add(u); st.append(u)
        rest -= O; orbs.append(O)
    return pts, orbs, Ls, Rs
def orbit_of(p, k, s):
    M = p ** (k - 1)
    Ls = lambda v: (v[0], v[2], (p * v[0] * v[2] - v[1]) % M); Rs = lambda v: (v[2], v[1], (p * v[1] * v[2] - v[0]) % M)
    O = {s}; st = [s]
    while st:
        v = st.pop()
        for f in (Ls, Rs):
            u = f(v)
            if u not in O: O.add(u); st.append(u)
    O = sorted(O); ix = {v: i for i, v in enumerate(O)}
    W = np.zeros((len(O), len(O)))
    for v in O: W[ix[Ls(v)], ix[v]] += 1; W[ix[Rs(v)], ix[v]] += 1
    return O, np.linalg.eigvals(W)
_, o125 = scaled_orbits(5, 3)[:2]; _, o343 = scaled_orbits(7, 3)[:2]
c125 = Counter(len(o) for o in o125); c343 = Counter(len(o) for o in o343)
P53 = x_ ** 8 - 4 * x_ ** 6 + 7 * x_ ** 4 - 16 * x_ ** 2 + 16
P73 = x_ ** 12 - 5 * x_ ** 10 + 11 * x_ ** 8 - 27 * x_ ** 6 + 44 * x_ ** 4 - 80 * x_ ** 2 + 64
vv = x_ ** 2 + 4 / x_ ** 2 - 1
P54 = sp.expand(sp.cancel(x_ ** 20 * ((vv ** 5 - 20 * vv ** 3 + 80 * vv - 16) ** 2 - 1280)))
def prod_law(p, js):
    return sp.expand(sp.prod([x_ ** 4 - (1 + 4 * sp.cos(j * sp.pi / p)) * x_ ** 2 + 4 for j in js]))
id53 = sp.simplify(prod_law(5, (1, 3)) - P53) == 0; id73 = sp.simplify(sp.nsimplify(prod_law(7, (1, 3, 5)) - P73)) == 0 or \
       max(abs(complex(c)) for c in sp.Poly(sp.N(prod_law(7, (1, 3, 5)) - P73, 40), x_).all_coeffs()) < 1e-30
irr = [sp.Poly(P, x_).is_irreducible for P in (P53, P73, P54)]
def top_real(P): return max(float(r) for r in sp.Poly(P, x_).nroots(n=30) if abs(sp.im(r)) < 1e-20)
r53, r73, r54 = top_real(P53), top_real(P73), top_real(P54)
law54 = abs(r54 ** 2 + 4 / r54 ** 2 - (1 + 4 * math.cos(math.pi / 25))) < 1e-12
O125, ev125 = orbit_of(5, 3, (0, 1, 7)); O343, ev343 = orbit_of(7, 3, (1, 2, 3)); O625, ev625 = orbit_of(5, 4, (0, 1, 7))
O27, ev27 = orbit_of(3, 3, (1, 1, 1)); O25, _ = orbit_of(5, 2, (0, 1, 2)); O49, _ = orbit_of(7, 2, (1, 2, 3))
near = lambda ev, r: min(abs(e - r) for e in ev)
p3 = sorted(set(round(abs(e), 9) for e in ev27 if abs(abs(e) - math.sqrt(2)) < 1e-6))
print("DECISIVE: E3 eta_k lift-independent and (L, R)-invariant at (p, k) = %s: %s; N_125 top sheet orbits %s, N_343 top sheet orbits %s; "
      "|O_125|/|O_25| = %d, |O_343|/|O_49| = %d, |O_625|/|O_125| = %d"
      % (list(etas), all(etas.values()), dict(c125), dict(c343), len(O125) // len(O25), len(O343) // len(O49), len(O625) // len(O125)))
print("DECISIVE: E3 P_{5,3}, P_{7,3}, P_{5,4} irreducible %s, products of the Chebyshev quartics %s; largest real roots %.7f, %.7f, "
      "%.7f (law at 25: %s); distance to a W_+ eigenvalue on O_125, O_343, O_625: %.1e, %.1e, %.1e; |W_+ eigenvalue| = sqrt 2 on O_27: %s"
      % (irr, [id53, id73], r53, r73, r54, law54, _bnd(near(ev125, r53), 1e-6), _bnd(near(ev343, r73), 1e-6), _bnd(near(ev625, r54), 1e-6), bool(p3)))
ok["E3"] = (all(etas.values()) and c125 == Counter({120: 25}) and c343 == Counter({1176: 14}) and len(O343) // len(O49) == 49
            and len(O625) // len(O125) == 25 and all(irr) and id53 and id73 and law54 and 1.677861 < r53 < 1.677862
            and 1.855165 < r73 < 1.855166 and 1.989420 < r54 < 1.989421 and max(near(ev125, r53), near(ev343, r73), near(ev625, r54)) < 1e-6
            and bool(p3) and len(P54.as_poly(x_).all_coeffs()) == 41)

# ---------- E4: the coordinate ring of x^2 + y^2 + z^2 = xyz
X, Y, Z = sp.symbols("X Y Z")
F = X ** 2 + Y ** 2 + Z ** 2 - X * Y * Z
mv = {"L": (X, Z, X * Z - Y), "R": (Z, Y, Y * Z - X), "C": (Y, Z, X), "Li": (X, X * Y - Z, Y), "Ri": (X * Y - Z, Y, X)}
mv["tau"] = (Z, X, Y) if CONTROL else (Y, X, Z)
def comp(f, g):   # (f o g)
    return tuple(sp.expand(t.subs({X: g[0], Y: g[1], Z: g[2]}, simultaneous=True)) for t in f)
Ci = (Z, X, Y)
mv["sigma"] = comp(mv["R"], Ci)
jac = [sp.simplify(sp.Matrix(mv[k]).jacobian([X, Y, Z]).det()) for k in ("L", "R", "C", "sigma", "tau")]
pres = [sp.expand(F.subs({X: mv[k][0], Y: mv[k][1], Z: mv[k][2]}, simultaneous=True) - F) == 0 for k in ("L", "R", "C", "sigma", "tau")]
six = [mv["L"], mv["R"], mv["Li"], mv["Ri"], comp(comp(mv["C"], mv["L"]), Ci), comp(comp(Ci, mv["R"]), mv["C"])]
Gb = sp.groebner([F], X, Y, Z, order="grevlex")
red = lambda e: Gb.reduce(sp.expand(e))[1]
pull = lambda f, g: f.subs({X: g[0], Y: g[1], Z: g[2]}, simultaneous=True)
mons = [X ** a * Y ** b * Z ** c for a in range(5) for b in range(5) for c in range(5) if a + b + c <= 4]
comm = all(red(sum(pull(pull(m, mv["tau"]), g) for g in six) - pull(sum(pull(m, g) for g in six), mv["tau"])) == 0 for m in mons)
# charged dimensions of the degree <= D part of the ring: the C-character on monomials not divisible by XYZ (a basis mod F)
def dims(D):
    basis = [(a, b, c) for a in range(D + 1) for b in range(D + 1) for c in range(D + 1) if a + b + c <= D and min(a, b, c) == 0]
    fixed = sum(1 for (a, b, c) in basis if a == b == c)
    n = len(basis)
    return [(n + 2 * fixed) // 3, (n - fixed) // 3, (n - fixed) // 3]
dd = [dims(D) for D in range(1, 5)]
print("DECISIVE: E4 Jacobian ratios for (L, R, C, sigma, tau) %s, each preserving F %s; [tau*, W_6*] = 0 on degree <= 4 mod F: %s; "
      "(q = 0, 1, 2) dimensions for D = 1..4: %s" % (jac, pres, comm, dd))
ok["E4"] = jac == [1, 1, 1, 1, -1] and all(pres) and comm and all(d[1] == d[2] == D * (D + 1) // 2 for D, d in zip(range(1, 5), dd))
print("NOT COMPUTED: the global and all-k proofs (only the finite instances above), the (19/10) bounds on the other Deck lines, the "
      "168- and 300-state quotients")
print("RESULT: %s" % ", ".join("%s %s" % (k, "holds" if v else "fails") for k, v in ok.items()))
sys.exit(0 if all(ok.values()) and not CONTROL else 1)
