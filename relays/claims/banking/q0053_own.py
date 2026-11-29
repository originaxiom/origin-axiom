#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0053: an own recomputation from the claim card's definitions, sharing nothing with
the producer's code. Derivation only: no value is compared with a measured one.
  E1 X_{-2}(F_3); the positivity identities; on every solution in [-B, B]^3 (brute force) the signs, |g(v)| = g(|v|), the
     <L, R>-components inside the box, the mod-2 classes of v/3 and their C-split; the M_cyc cycle; the mod-4 test; <L, R>
     on the mod-2 classes.
  E2 N_{2^k}, k = 3..7: sizes, |<L, R>|, the largest orbit, the irreducible factors of W_+ = P_L + P_R orbit by orbit.
  E3 eta_k; the top-sheet orbits of N_125 and N_343; P_{5,3}, P_{7,3}, P_{5,4} and their brackets; their roots in W_+'s
     spectrum on O_125 and on the deck blocks of O_343 and O_625.
  E4 X_omega: [tau*, W_6*] = 0 on polynomials modulo the surface, tau* Pi_1 = Pi_2 tau*, the filtered charged dimensions,
     and the pullback ratios of Omega under L, R, C, sigma, tau.
    python3 relays/claims/banking/q0053_own.py               the decisive run
    python3 relays/claims/banking/q0053_own.py --control     the failing control: tau replaced by the identity in E4
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
import re as _re
_print = print
def _stable(s):
    """decisive lines free of machine noise: a number at or below 1e-9 in scientific notation prints as ~0, and a decimal
    with nine or more places as nine significant digits"""
    s = _re.sub(r"(?<![<>=] )-?\d+(?:\.\d+)?e([-+])(\d+)",
                lambda m: "~0" if float(m.group(0)) == 0 or (m.group(1) == "-" and int(m.group(2)) >= 9) else m.group(0), s)
    return _re.sub(r"-?\d+\.\d{9,}", lambda m: "%.9g" % float(m.group(0)), s)
def print(*a, **k):
    if a and isinstance(a[0], str) and a[0].startswith("DECISIVE:"):
        a = (_stable(a[0]),) + a[1:]
    _print(*a, **k)
from collections import deque
import itertools
import numpy as np
import sympy as sp
from sympy.combinatorics import Permutation, PermutationGroup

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

L = lambda v: (v[0], v[2], v[0] * v[2] - v[1])
R = lambda v: (v[2], v[1], v[1] * v[2] - v[0])
Li = lambda v: (v[0], v[0] * v[1] - v[2], v[1])
Ri = lambda v: (v[0] * v[1] - v[2], v[1], v[0])
C = lambda v: (v[1], v[2], v[0])
Ci = lambda v: (v[2], v[0], v[1])
Mcyc = lambda v: Li(R(v))
sigma = lambda v: R(Ci(v))
tau = (lambda v: v) if CONTROL else (lambda v: (v[1], v[0], v[2]))

# E1
xf3 = sum(1 for v in itertools.product(range(3), repeat=3) if (v[0] ** 2 + v[1] ** 2 + v[2] ** 2 - v[0] * v[1] * v[2]) % 3 == 0)
a, b, c = sp.symbols("a b c")
Fm = a ** 2 + b ** 2 + c ** 2 - a * b * c
pos = all(sp.expand(lhs - rhs + Fm) == 0
          for (lhs, rhs) in [(b * (a * c - b), a ** 2 + c ** 2), (a * (b * c - a), b ** 2 + c ** 2), (c * (a * b - c), a ** 2 + b ** 2)])
B = 1500
sols = set()
Ys = np.arange(-B, B + 1, dtype=np.int64)
for X in range(-B, B + 1):
    if X == 0:
        continue
    disc = (X * Ys) ** 2 - 4 * (X * X + Ys * Ys)
    good = disc >= 0
    s = np.zeros_like(disc); s[good] = np.round(np.sqrt(disc[good].astype(np.float64))).astype(np.int64)
    sq = good & (s * s == disc)
    for Y, S_ in zip(Ys[sq], s[sq]):
        for Z2 in (X * Y + S_, X * Y - S_):
            if Z2 % 2 == 0 and abs(Z2 // 2) <= B:
                sols.add((int(X), int(Y), int(Z2 // 2)))
sgn = lambda t: 1 if t > 0 else -1
V4 = {(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)}
signs_ok = all(tuple(sgn(t) for t in v) in V4 for v in sols)
absv = lambda v: tuple(abs(t) for t in v)
equiv_ok = all(absv(g(v)) == g(absv(v)) for v in sols for g in (L, R, Li, Ri))
comp, ncomp = {}, 0
for v in sorted(sols):
    if v in comp:
        continue
    comp[v] = ncomp; q = deque([v])
    while q:
        u = q.popleft()
        for g in (L, R, Li, Ri):
            w = g(u)
            if w in sols and w not in comp:
                comp[w] = ncomp; q.append(w)
    ncomp += 1
reps = sorted({comp[v] for v in sols})
seed_comp = sorted({comp.get((3, 3, 3)), comp.get((3, -3, -3))})
mcyc = [Mcyc((3, -3, -3)), Mcyc(Mcyc((3, -3, -3))), Mcyc(Mcyc(Mcyc((3, -3, -3))))]
mod2 = sorted({tuple((t // 3) % 2 for t in v) for v in sols})
csplit = sorted(len({tuple(it_) for it_ in [cl, C(cl), C(C(cl))]}) for cl in mod2)
prim4 = {r: sum(1 for u in itertools.product(range(4), repeat=3) if any(t % 2 for t in u)
                and (u[0] ** 2 + u[1] ** 2 + u[2] ** 2 - 3 * 2 ** r * u[0] * u[1] * u[2]) % 4 == 0) for r in (1, 2)}
def mod2act(g, cl):
    return tuple((t // 3) % 2 for t in g(tuple(3 * x for x in cl)))
ix2 = {cl: i for i, cl in enumerate(mod2)}
G2 = PermutationGroup([Permutation([ix2[mod2act(g, cl)] for cl in mod2]) for g in (L, R)])
show("E1 #X_{-2}(F_3); b(ac - b) = a^2 + c^2 and its cyclic analogues modulo the surface; on all non-zero solutions in "
     "[-1500, 1500]^3: count, signs in V_4, |g(v)| = g(|v|) for L, R, L^-1, R^-1, <L, R>-components inside the box (and those of "
     "(3, 3, 3), (3, -3, -3)); M_cyc on (3, -3, -3) three times; mod-2 classes of v/3 and their C-orbit sizes; primitive mod-4 "
     "solutions for r = 1, 2; |<L, R>| on the mod-2 classes and whether it is alternating",
     (xf3, bool(pos), len(sols), signs_ok, equiv_ok, len(reps), seed_comp, mcyc, [list(m) for m in mod2], csplit, prim4,
      G2.order(), all(g.is_even for g in G2.generators)),
     xf3 == 1 and pos and signs_ok and equiv_ok and len(reps) == 2 and len(seed_comp) == 2 and
     mcyc == [(-3, 3, -3), (-3, -3, 3), (3, -3, -3)] and [list(m) for m in mod2] == [[0, 1, 1], [1, 0, 1], [1, 1, 0], [1, 1, 1]] and
     csplit == [1, 3, 3, 3] and prim4 == {1: 0, 2: 0} and G2.order() == 12)

# E2
x = sp.symbols("x")
def nbhd(k):
    n = 2 ** k
    return [v for v in itertools.product(range(0, n, 2), repeat=3) if (v[0] ** 2 + v[1] ** 2 + v[2] ** 2 - v[0] * v[1] * v[2]) % n == 0]
e2 = {}
facs = set()
for k in range(3, 8):
    n = 2 ** k; Nk = nbhd(k); ix = {v: i for i, v in enumerate(Nk)}
    md = lambda v: tuple(t % n for t in v)
    pL = [ix[md(L(v))] for v in Nk]; pR = [ix[md(R(v))] for v in Nk]
    G = PermutationGroup([Permutation(pL), Permutation(pR)])
    orbs = G.orbits()
    for o in orbs:
        o = sorted(o); jx = {p: i for i, p in enumerate(o)}
        M = sp.zeros(len(o), len(o))
        for p in o:
            M[jx[pL[p]], jx[p]] += 1; M[jx[pR[p]], jx[p]] += 1
        for f, _ in sp.factor_list(M.charpoly(x).as_expr())[1]:
            facs.add(sp.expand(f))
    e2[k] = (len(Nk), G.order(), max(len(o) for o in orbs))
quad = [str(f) for f in sorted(facs, key=lambda f: (sp.degree(f, x), str(f)))]
show("E2 N_{2^k}, k = 3..7: (|N|, |<L, R>|, largest orbit); the irreducible factors over Z of W_+ = P_L + P_R, orbit by orbit, "
     "with x^2 - x + 2 and x^2 + x + 2 among them",
     (e2, quad, sp.expand(x ** 2 - x + 2) in facs and sp.expand(x ** 2 + x + 2) in facs),
     [e2[k][0] for k in range(3, 8)] == [32, 64, 256, 512, 2048] and all(e2[k][1] == 24 for k in e2) and
     [e2[k][2] for k in range(3, 8)] == [24, 12, 24, 24, 24] and sp.expand(x ** 2 - x + 2) in facs and sp.expand(x ** 2 + x + 2) in facs)

# E3
P_, X_, Y_, Z_, s1, s2, s3, K_ = sp.symbols("p X Y Z s1 s2 s3 K", integer=True)
fpoly = lambda v: v[0] ** 2 + v[1] ** 2 + v[2] ** 2 - v[0] * v[1] * v[2]
xs, ys, zs_ = sp.symbols("xs ys zs")
inv_ok = all(sp.expand(fpoly(g((xs, ys, zs_))) - fpoly((xs, ys, zs_))) == 0 for g in (L, R, Li, Ri))
# lift independence: x = p X, lift x + p^k s; the change of f is p^(k+1) times an integer polynomial for k >= 2
k2 = sp.symbols("k2", integer=True, positive=True)
pk = P_ ** 2 * P_ ** k2                                 # p^k with k = k2 + 2 >= 3; k = 2 checked separately below
dlt = sp.expand(fpoly((P_ * X_ + pk * s1, P_ * Y_ + pk * s2, P_ * Z_ + pk * s3)) - fpoly((P_ * X_, P_ * Y_, P_ * Z_)))
lift_ok = sp.simplify(sp.expand(dlt / (pk * P_))).is_polynomial(X_, Y_, Z_, s1, s2, s3) and all(
    all(((fpoly(tuple(p_ * t + p_ ** 2 * u for t, u in zip(v, w))) - fpoly(tuple(p_ * t for t in v))) // p_ ** 2) % p_ == 0
        for v in itertools.product(range(3), repeat=3) for w in itertools.product(range(2), repeat=3)) for p_ in (3, 5, 7))
def top_orbits(p_, k):
    n = p_ ** k; r = np.arange(0, n, p_)
    X, Y, Z = np.meshgrid(r, r, r, indexing="ij")
    msk = (X * X + Y * Y + Z * Z - X * Y * Z) % n == 0
    top = msk & ~((X % (p_ * p_) == 0) & (Y % (p_ * p_) == 0) & (Z % (p_ * p_) == 0))
    pts = {(int(a_), int(b_), int(c_)) for a_, b_, c_ in zip(X[top], Y[top], Z[top])}
    md = lambda v: tuple(t % n for t in v)
    orbs = []
    while pts:
        st = min(pts); o = {st}; q = deque([st])
        while q:
            u = q.popleft()
            for g in (L, R):
                w = md(g(u))
                if w not in o:
                    o.add(w); q.append(w)
        pts -= o; orbs.append(sorted(o))
    return orbs
o125 = top_orbits(5, 3); o343 = top_orbits(7, 3)
sh125 = sorted({len(o) for o in o125}); sh343 = sorted({len(o) for o in o343})
def wplus(o, n):
    ix = {v: i for i, v in enumerate(o)}; M = np.zeros((len(o), len(o)))
    for v in o:
        for g in (L, R):
            M[ix[tuple(t % n for t in g(v))], ix[v]] += 1
    return M
def deck_count(o, n, m):
    """|Aut_{<L,R>}| of the cover o -> o mod m, by testing each point of the base point's fibre"""
    ix = {v: i for i, v in enumerate(o)}
    mv = lambda v, g: tuple(t % n for t in g(v))
    p0 = o[0]; fib = [v for v in o if all((a_ - b_) % m == 0 for a_, b_ in zip(v, p0))]
    cnt = 0
    for q0 in fib:
        img = {p0: q0}; qq = deque([p0]); good = True
        while qq and good:
            u = qq.popleft()
            for g in (L, R):
                w, wq = mv(u, g), mv(img[u], g)
                if w in img:
                    if img[w] != wq:
                        good = False; break
                else:
                    img[w] = wq; qq.append(w)
        cnt += good
    return cnt, len(fib)
P53 = sp.Poly(x ** 8 - 4 * x ** 6 + 7 * x ** 4 - 16 * x ** 2 + 16, x)
P73 = sp.Poly(x ** 12 - 5 * x ** 10 + 11 * x ** 8 - 27 * x ** 6 + 44 * x ** 4 - 80 * x ** 2 + 64, x)
vv = x ** 2 + 4 / x ** 2 - 1
P54 = sp.Poly(sp.expand(sp.cancel(x ** 20 * ((vv ** 5 - 20 * vv ** 3 + 80 * vv - 16) ** 2 - 1280))), x)
def prod_ok(Pp, p_, js):
    xx = np.linspace(0.3, 2.1, 13)
    lhs = np.array([float(Pp.eval(t)) for t in xx])
    rhs = np.prod([[t ** 4 - (1 + 4 * np.cos(j * np.pi / p_)) * t ** 2 + 4 for t in xx] for j in js], axis=0)
    return float(np.max(np.abs(lhs - rhs) / (1 + np.abs(rhs))))
irr = [len(sp.factor_list(Pp.as_expr())[1]) == 1 for Pp in (P53, P73, P54)]
def top_real(Pp):
    rr = [complex(r_) for r_ in sp.Poly(Pp, x).nroots(n=30, maxsteps=200)]
    return max(r_.real for r_ in rr if abs(r_.imag) < 1e-20)
roots = [top_real(Pp) for Pp in (P53, P73, P54)]
br = [[int(np.floor(r_ * 1e6)), int(np.floor(r_ * 1e6)) + 1] for r_ in roots]
cheb_ok = abs(roots[2] ** 2 + 4 / roots[2] ** 2 - 1 - 4 * np.cos(np.pi / 25)) < 1e-12
r625 = top_orbits(5, 4)
O625 = r625[0]; O343 = o343[0]
red = tuple(t % 125 for t in O625[0])
O125 = next(o for o in o125 if red in set(o))                  # the orbit O_625 covers (a sheet that lifts)
decks = [deck_count(O343, 343, 49), deck_count(O625, 625, 125)]
def in_spec(M, r_):
    ev = np.linalg.eigvals(M)
    return float(np.min(np.abs(ev - r_)))
specdev = [in_spec(wplus(O125, 125), roots[0]), in_spec(wplus(O343, 343), roots[1]), in_spec(wplus(O625, 625), roots[2])]
ev625 = np.linalg.eigvals(wplus(O625, 625))
below2 = sorted({round(float(e_.real), 6) for e_ in ev625 if abs(e_.imag) < 1e-8 and e_.real < 2 - 1e-8})[-3:]
show("E3 the Markoff form invariant under L, R, L^-1, R^-1, and eta_k lift-independent (symbolic, and exhaustively for p = 3, 5, 7 at "
     "k = 2); top-sheet orbits of N_125 (count, sizes) and N_343; |Deck| of O_343 -> O_49 and O_625 -> O_125 (deck maps, fibre); "
     "P_{5,3}, P_{7,3} against their cosine products (largest relative deviation); P_{5,3}, P_{7,3}, P_{5,4} irreducible; their "
     "largest real roots' 10^-6 brackets; x^2 + 4/x^2 = 1 + 4 cos(pi/25) at P_{5,4}'s; distance of each root to W_+'s spectrum "
     "on O_125, O_343, O_625; the three largest real eigenvalues below 2 on O_625",
     (inv_ok, bool(lift_ok), (len(o125), sh125), (len(o343), sh343), decks, "%.0e" % max(prod_ok(P53, 5, (1, 3)), prod_ok(P73, 7, (1, 3, 5))),
      irr, br, bool(cheb_ok), ["%.0e" % d_ for d_ in specdev], below2),
     inv_ok and lift_ok and (len(o125), sh125) == (25, [120]) and (len(o343), sh343) == (14, [1176]) and
     [d_[0] for d_ in decks] == [49, 25] and all(irr) and br == [[1677861, 1677862], [1855165, 1855166], [1989420, 1989421]] and
     cheb_ok and max(specdev) < 1e-8)

# E4 X_omega
xx_, yy_, zz_ = sp.symbols("x y z")
fX = xx_ ** 2 + yy_ ** 2 + zz_ ** 2 - xx_ * yy_ * zz_
CLC = lambda v: C(L(Ci(v)))
CiRC = lambda v: Ci(R(C(v)))
G6 = (L, R, Li, Ri, CLC, CiRC)
def pull(g, f):
    a_, b_, c_ = g((xx_, yy_, zz_))
    return sp.expand(f.subs({xx_: a_, yy_: b_, zz_: c_}, simultaneous=True))
GB = sp.groebner([fX], xx_, yy_, zz_, order="grevlex")
def nf(f):
    return GB.reduce(sp.expand(f))[1]
mons = [xx_ ** i * yy_ ** j * zz_ ** k for i in range(5) for j in range(5) for k in range(5) if i + j + k <= 4]
comm_ok = all(nf(sum(pull(tau, pull(g, m)) for g in G6) - sum(pull(g, pull(tau, m)) for g in G6)) == 0 for m in mons)
# tau* C* tau* = (C^-1)*, so tau* Pi_1 = Pi_2 tau*
conj_ok = all(nf(pull(tau, pull(C, pull(tau, m))) - pull(Ci, m)) == 0 for m in mons)
def dims(D):
    """dim Pi_q of polynomials of degree <= D modulo the surface: the quotient is V_D - f V_{D-3} as a C-representation"""
    def cnt(Dm):
        if Dm < 0:
            return 0, 0
        tot = sum(1 for i in range(Dm + 1) for j in range(Dm + 1) for k in range(Dm + 1) if i + j + k <= Dm)
        fix = sum(1 for i in range(Dm // 3 + 1))
        return tot, fix
    t1, f1 = cnt(D); t0, f0 = cnt(D - 3)
    tot, fix = t1 - t0, f1 - f0
    w_ = sp.exp(2 * sp.pi * sp.I / 3)
    return [sp.nsimplify(sp.simplify((tot + w_ ** (-q) * fix + w_ ** (-2 * q) * fix) / 3)) for q in range(3)]
fdims = {D: [int(v_) for v_ in dims(D)] for D in range(1, 5)}
def ratio(g):
    a_, b_, c_ = g((xx_, yy_, zz_))
    fx, fy, fz = sp.diff(fX, xx_), sp.diff(fX, yy_), sp.diff(fX, zz_)
    zx, zy = -fx / fz, -fy / fz
    d = lambda h, v: sp.diff(h, v)
    coef = (d(a_, xx_) + d(a_, zz_) * zx) * (d(b_, yy_) + d(b_, zz_) * zy) - (d(a_, yy_) + d(a_, zz_) * zy) * (d(b_, xx_) + d(b_, zz_) * zx)
    return coef * fz / (2 * c_ - a_ * b_)
import random as _r
_r.seed(53)
def on_surface():
    while True:
        a_, b_ = complex(_r.uniform(-2, 2), _r.uniform(-2, 2)), complex(_r.uniform(-2, 2), _r.uniform(-2, 2))
        zr = np.roots([1, -a_ * b_, a_ * a_ + b_ * b_])
        return a_, b_, complex(zr[0])
pts = [on_surface() for _ in range(6)]
sg = []
for g in (L, R, C, sigma, tau):
    fn = sp.lambdify((xx_, yy_, zz_), ratio(g), "numpy")
    vals = [complex(fn(*p_)) for p_ in pts]
    sg.append(int(round(vals[0].real)) if max(abs(v_ - vals[0]) for v_ in vals) < 1e-9 and abs(vals[0].imag) < 1e-9 else None)
show("E4 on X_omega, polynomials of degree <= 4 modulo the surface (Groebner normal forms): [tau*, W_6*] = 0; tau* C* tau* = (C^-1)* "
     "(so tau* Pi_1 = Pi_2 tau*); dim Pi_q of degree <= D, D = 1..4, q = (0, 1, 2); g* Omega / Omega for g = L, R, C, sigma, tau "
     "(constant on six random points of the surface)",
     (bool(comm_ok), bool(conj_ok), fdims, sg),
     comm_ok and conj_ok and all(fdims[D][1] == fdims[D][2] == D * (D + 1) // 2 for D in fdims) and sg == [1, 1, 1, 1, -1])
sys.exit(0 if not CONTROL else (1 if not ok else 0))
