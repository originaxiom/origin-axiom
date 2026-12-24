#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0276 (refiles Q0269; before it Q0029): an own recomputation from the claim card's definitions, sharing nothing with the producer's code. Derivation only: no value is compared with a measured one.
  A  the Weil register: the relations, the sectors' dimensions and the 18 polynomials in F_p, p > 2^61, for every embedding of the roots of unity (the coefficients are algebraic integers far smaller than p, so this decides them exactly); the
     paired and the split primes to 23; N = 3^k, k = 1 .. 5. That [W_+, W_-] = 0 and [W_6, C_3] = 0 for every odd N is by hand: R = C^-1 L, so W_- = C^-1 W_+, and C^3 and S^2 are central.
  B  the Jacobian of the six-move trace map, its cubic, the tree to depth 7, the limit along a ray; the chart (sympy, exact)
  C  the ground cycles; the five departures from the printed seeds, spliced as the card says; the step ratios (60 digits)
    python3 relays/claims/banking/q0276_own.py               the decisive run
    python3 relays/claims/banking/q0276_own.py --control     the failing control: R^2 for R in W_-
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import random
import sys
from math import gcd
import mpmath as mp
import sympy as sp
from flint import fmpz, fmpz_poly, nmod_mat, nmod_poly

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True


def show(label, got, good=True):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    ok &= bool(good)


# ---------------- A
def field(m):
    """a prime p = 1 mod m above 2^61 and a root of unity of exact order m in F_p"""
    p = (1 << 61) // m * m + 1
    while not fmpz(p).is_prime(): p += m
    pf = [q for q in range(2, m + 1) if m % q == 0 and all(q % r for r in range(2, q))]
    for a in range(2, 999):
        z = pow(a, (p - 1) // m, p)
        if all(pow(z, m // q, p) != 1 for q in pf): return p, z
def register(N, z, w, p):
    """(relations hold, dimensions, characteristic polynomials of W_6 on the three eigenspaces of C_3), with zeta_N = z and omega = w in F_p; the adjoint is z -> 1 / z, transposed"""
    h = (N + 1) // 2; pw = [pow(z, t, p) for t in range(N)]; ident = nmod_mat([[int(a == b) for b in range(N)] for a in range(N)], p); inv = lambda a: pow(int(a), -1, p)
    G, Gc = sum(pw[-h * b * b % N] for b in range(N)) % p, sum(pw[h * b * b % N] for b in range(N)) % p; diag = lambda f: nmod_mat([[f(a) if a == b else 0 for b in range(N)] for a in range(N)], p)
    L, Ld = diag(lambda a: pw[h * a * a % N]), diag(lambda a: pw[-h * a * a % N]); Sv = nmod_mat([[inv(G) * pw[a * b % N] % p for b in range(N)] for a in range(N)], p); Sd = nmod_mat([[inv(Gc) * pw[-a * b % N] % p for b in range(N)] for a in range(N)], p)
    R, Rd = Sv * Ld * Sd, Sv * L * Sd; X = nmod_mat([[int(b == (a + 1) % N) for b in range(N)] for a in range(N)], p); Z = diag(lambda a: pw[a]); C = L * Rd; Ci = R * Ld; C3, C3i = Sd * Ld, L * Sv; Rm = R * R if CONTROL else R
    Wp, Wm, Wpd = L + C * L * Ci + Ci * L * C, Rm + C * Rm * Ci + Ci * Rm * C, Ld + C * Ld * Ci + Ci * Ld * C; C33 = C * C * C; W = Wp + Wm                       # C^2 stands for C^-1 up to the central C^3
    rel = all((X * Z == Z * X * z, Sv * Sd == ident, R * Rd == ident, C * Ci == ident, L * Sv * L == Sv * Ld * Sv, C3 * C3 * C3 == ident, C3 * C3i == ident, Sv * Sv * C == C3, C33 * L == L * C33, C33 * R == R * C33, Wm == Wpd, Wp * Wm == Wm * Wp, W * C3 == C3 * W))
    i3 = inv(3); dims, pol = [], []
    for q in range(3):
        P = (ident + C3 * pow(w, -q, p) + C3i * pow(w, q, p)) * i3; d = int(sum(int(P[a, a]) for a in range(N)) % p); cp = (P * W).charpoly(); dims.append(d); co = [int(x) for x in cp.coeffs()]; pol.append(nmod_poly(co[N - d:], p) if d <= N and not any(co[:N - d]) else None)
    return rel, tuple(dims), pol
def sq(p, z, N, want):
    """sqrt 5 and sqrt 21 (positive for zeta = exp(2 pi i / N)) as sums of roots of unity, in the embedding z"""
    if want == 5: a = pow(z, N // 5, p); return (1 + 2 * (a + pow(a, 4, p))) % p
    a, b = pow(z, N // 7, p), pow(z, N // 3, p); return -(1 + 2 * b) * (1 + 2 * (a + pow(a, 2, p) + pow(a, 4, p))) % p
x = sp.symbols("x"); r5, r21 = sp.sqrt(5), sp.sqrt(21); h_ = sp.Rational(1, 2)
POLYS = {(3, 0): x, (3, 1): x ** 2 - 9, (3, 2): sp.Integer(1), (5, 0): x + 2 * r5, (5, 1): (x - (3 - r5) / 2) * (x + (3 + 3 * r5) / 2), (5, 2): (x - (3 - r5) / 2) * (x + (3 + 3 * r5) / 2), (7, 0): x ** 2 * (x + 4), (7, 1): x ** 2 - 2 * x + (-9 + r21) / 2,
         (7, 2): x ** 2 - 2 * x + (-9 - r21) / 2, (9, 0): x * (x - 4) * (x - 6), (9, 1): (x ** 2 - x - 3) * (x ** 2 - 3 * x - 9), (9, 2): (x - 1) * (x - 3), (15, 0): x ** 3 * (x - r5 + 1) * (x + r5 + 3),
         (15, 1): (x - (3 + r5) / 2) * (x - (3 - 3 * r5) / 2) * (x ** 2 - (21 - 3 * r5) / 2) * (x ** 2 + (1 - r5) * x - (3 + 3 * r5) / 2), (15, 2): (x + r5) * (x - (1 - r5) / 2) * (x ** 2 - ((3 + 3 * r5) / 2) * x - (3 - 3 * r5) / 2),
         (27, 0): x ** 5 * (x ** 4 - 24 * x ** 2 - 16 * x + 48), (27, 1): x ** 2 * (x ** 8 - 30 * x ** 6 - 10 * x ** 5 + 300 * x ** 4 + 126 * x ** 3 - 1179 * x ** 2 - 324 * x + 1620), (27, 2): x ** 8 - 27 * x ** 6 + 14 * x ** 5 + 174 * x ** 4 - 180 * x ** 3 - 171 * x ** 2 + 270 * x - 81}
def split_poly(P):
    """coefficients as (a, b) with a + b sqrt(5 or 21)"""
    out = []
    for c in reversed(sp.Poly(sp.expand(P), x).all_coeffs()):
        c = sp.expand(c); r = r5 if c.has(r5) else r21; b = c.coeff(r); a = sp.nsimplify(c - b * r); out.append((sp.Rational(a), sp.Rational(b)))
    return out
SPL = {k: split_poly(P) for k, P in POLYS.items()}; rat = lambda q, p: int(q.p) * pow(int(q.q), -1, p) % p
rel_all, match, pair, dims9 = True, {k: True for k in POLYS}, {}, {}
for N in (3, 5, 7, 9, 11, 13, 15, 17, 19, 23, 27):
    m = N if N % 3 == 0 else 3 * N; p, z0 = field(m); eq = []
    for t in range(1, m):
        if gcd(t, m) > 1: continue
        z = pow(z0, t, p); rel, d, pol = register(N, pow(z, m // N, p), pow(z, m // 3, p), p); rel_all &= rel; dims9.setdefault(N, set()).add(d); eq.append(d[1] == d[2] and pol[1] is not None and pol[1] == pol[2])
        for q in range(3):
            if (N, q) in SPL:
                root = sq(p, z, m, 5) if N % 5 == 0 else sq(p, z, m, 21) if N == 7 else 0; match[(N, q)] &= pol[q] is not None and pol[q] == nmod_poly([(rat(a, p) + rat(b, p) * root) % p for a, b in SPL[(N, q)]], p)
    pair[N] = "paired" if all(eq) else "split" if not any(eq) else "?"
primes = [3, 5, 7, 11, 13, 17, 19, 23]; tower = {}
for k in range(1, 6):
    N = 3 ** k; p, z0 = field(N); good = True
    for t in range(1, N):
        if t % 3 == 0: continue
        z = pow(z0, t, p); w = pow(z, N // 3, p); h = (N + 1) // 2; Gc = sum(pow(z, h * b * b % N, p) for b in range(N)) % p; tr = pow(Gc, -1, p) * sum(pow(z, -(1 + h) * a * a % N, p) for a in range(N)) % p; good &= tr == (w - w * w) % p                    # i sqrt 3 = omega - omega^2
    tower[N] = (good, (N // 3, N // 3 + 1, N // 3 - 1))
show("A for every embedding: the relations at N = 3, 5, 7, 9, 11, 13, 15, 17, 19, 23, 27; dimensions; the primes at which the sectors 1 and 2 have one polynomial, and those at which they do not; how many of the 18 printed polynomials are right:",
     (rel_all, {N: sorted(d) for N, d in dims9.items() if N in (3, 9, 15, 27)}, [p for p in primes if pair[p] == "paired"], [p for p in primes if pair[p] == "split"], sum(match.values())),
     rel_all and [p for p in primes if pair[p] == "paired"] == [5, 13, 17] and [p for p in primes if pair[p] == "split"] == [3, 7, 11, 19, 23] and all(match.values()) and [sorted(dims9[N]) for N in (3, 9, 27)] == [[(1, 2, 0)], [(3, 4, 2)], [(9, 10, 8)]])
show("A N = 3^k, k = 1 .. 5: tr C_3 = i sqrt 3 for every embedding, hence the dimensions, with d_1 - d_2 = 2:", tower, all(g for g, _ in tower.values()))

# ---------------- B: the Jacobian of the six moves, the tree, the chart (this seat's Q0029 code)
X, Y, Zs = sp.symbols("x y z", positive=True)
Ltr = lambda v: (v[0], v[2], v[0] * v[2] - v[1])
Rtr = lambda v: (v[2], v[1], v[1] * v[2] - v[0])
Ctr = lambda v: (v[1], v[2], v[0])
Ctri = lambda v: (v[2], v[0], v[1])
def it(f, n, v):
    for _ in range(n):
        v = f(v)
    return v
V0 = (X, Y, Zs)
W6tr = [0, 0, 0]
for k in range(3):
    u = it(Ctri, k, V0)
    s_ = it(Ctr, k, [a + b for a, b in zip(Ltr(u), Rtr(u))])
    W6tr = [a + b for a, b in zip(W6tr, s_)]
JW = sp.Matrix(W6tr).jacobian(V0)
t = sp.symbols("t")
cp = sp.expand((t * sp.eye(3) - JW).det())
cubic_ok = sp.expand(cp - ((t - 2) * (t - 2 - (X + Y + Zs)) ** 2 - 4 * X * Y * Zs)) == 0
peak_ok = sp.simplify(cp.subs(t, 2 + (X + Y + Zs) / 3) - sp.Rational(4, 27) * ((X + Y + Zs) ** 3 - 27 * X * Y * Zs)) == 0
Dg = sp.diag(sp.sqrt(X), sp.sqrt(Y), sp.sqrt(Zs))
v1, v2, v3 = sp.symbols("v1 v2 v3")
vv = sp.Matrix([v1, v2, v3])
quad = sp.expand((vv.T * Dg.inv() * (JW - 2 * sp.eye(3)) * Dg * vv)[0])
sos = sp.expand((sp.sqrt(Y) * v1 + sp.sqrt(X) * v2) ** 2 + (sp.sqrt(Zs) * v1 + sp.sqrt(X) * v3) ** 2 + (sp.sqrt(Zs) * v2 + sp.sqrt(Y) * v3) ** 2)
sos_ok = sp.simplify(quad - sos) == 0
disc = sp.discriminant(cp, t)
tree, frontier = {(3, 3, 3)}, [(3, 3, 3)]
for _ in range(7):
    nxt = []
    for (a, b, c) in frontier:
        for nb in ((b * c - a, b, c), (a, a * c - b, c), (a, b, a * b - c)):
            sn = tuple(sorted(nb))
            if min(sn) >= 3 and sn not in tree:
                tree.add(sn); nxt.append(sn)
    frontier = nxt
degen = sorted([list(tr) for tr in tree if disc.subs({X: tr[0], Y: tr[1], Zs: tr[2]}) == 0])
cp336 = str(sp.factor(cp.subs({X: 3, Y: 3, Zs: 6})))
cp3615 = str(sp.factor(cp.subs({X: 3, Y: 6, Zs: 15})))
show("B D^-1 (J - 2I) D as the 3-square SOS form; det(tI - J) = (t - 2)(t - 2 - (x + y + z))^2 - 4xyz; its value at "
     "t = 2 + (x + y + z)/3 = (4/27)((x + y + z)^3 - 27xyz); sorted positive Markoff triples to Vieta depth 7; those with a "
     "repeated eigenvalue (exact discriminant 0); det(tI - J) at (3, 3, 6) and (3, 6, 15)",
     (bool(sos_ok), bool(cubic_ok), bool(peak_ok), len(tree), degen, cp336, cp3615),
     sos_ok and cubic_ok and peak_ok and len(tree) == 65 and degen == [[3, 3, 3]])

u_, w_ = sp.symbols("u v")
zc = (u_ ** 2 + w_ ** 2 + 1) / (u_ * w_)
xc, yc = u_ * zc, w_ * zc
on_S = sp.simplify(xc ** 2 + yc ** 2 + zc ** 2 - xc * yc * zc) == 0
FL = (u_ / (w_ ** 2 + 1), u_ * w_ / (w_ ** 2 + 1))
FR = (u_ * w_ / (u_ ** 2 + 1), w_ / (u_ ** 2 + 1))
def chart_of(T):
    a, b, c = T((xc, yc, zc))
    return (sp.simplify(a / c), sp.simplify(b / c))
T1 = lambda v: (v[2], v[1], v[1] * v[2] - v[0])
T2 = lambda v: (v[0], v[2], v[0] * v[2] - v[1])
corr = {}
for nT, T in (("T_1", T1), ("T_2", T2)):
    img = chart_of(T)
    corr[nT] = [nF for nF, F in (("F_L", FL), ("F_R", FR)) if all(sp.simplify(img[i] - F[i]) == 0 for i in range(2))]
jxy = sp.Matrix([xc, yc]).jacobian([u_, w_]).det()
omega_ok = sp.simplify(jxy / (2 * zc - xc * yc) + 1 / (u_ * w_)) == 0
def pull_ok(F):
    j = sp.Matrix(list(F)).jacobian([u_, w_]).det()
    return sp.simplify(j / (F[0] * F[1]) - 1 / (u_ * w_)) == 0
inv_ok = pull_ok(FL) and pull_ok(FR)
Lm, Rm_, Sm = sp.Matrix([[1, 1], [0, 1]]), sp.Matrix([[1, 0], [1, 1]]), sp.Matrix([[0, 1], [-1, 0]])
amph = all(Sm.inv() * (Lm ** m * Rm_ ** m) * Sm == (Lm ** m * Rm_ ** m).inv() for m in range(1, 6))
show("C the chart (u, v) = (x/z, y/z) lands on S_{kappa=-2}; which of F_L, F_R each of T_1, T_2 becomes; Omega = dx^dy/(2z - xy) "
     "= -du^dv/(uv); Omega invariant under F_L and F_R; S^-1 (L^m R^m) S = (L^m R^m)^-1 for m = 1..5",
     (bool(on_S), corr, bool(omega_ok), bool(inv_ok), bool(amph)),
     on_S and corr == {"T_1": ["F_L"], "T_2": ["F_R"]} and omega_ok and inv_ok and amph)
y_, rho_ = sp.symbols("y rho", positive=True); ray = sp.simplify(2 + 4 * X * rho_ / (1 + rho_) ** 2 - (6 * X + 4) / (X + 2)); ray_ok = sp.simplify(sp.together(ray).subs(X, rho_ + 1 / rho_)) == 0                                      # z = rho y, rho + 1 / rho = x far out; t - 2 -> 4 x y z / (y + z)^2
show("B along a ray with x fixed the third eigenvalue tends to (6 x + 4) / (x + 2); in the chart L_tr = (x, z, xz - y) is F_R and R_tr = (z, y, yz - x) is F_L:", (bool(ray_ok), corr["T_2"], corr["T_1"]), ray_ok)

# ---------------- C
mp.mp.dps = 60
def step(c, u, v):
    """F_c(u, v), the shape w and the Jacobian"""
    if c == "L": d = v * v + 1; return u / d, u * v / d, v * v / d, (1 / d, -2 * u * v / d ** 2, v / d, u * (1 - v * v) / d ** 2)
    d = u * u + 1; return u * v / d, v / d, 1 / d, (v * (1 - u * u) / d ** 2, u / d, -2 * u * v / d ** 2, 1 / d)


def newton(letters, zs, tol=mp.mpf(10) ** -50, most=40):
    """a closed orbit by Newton on all its points; the linear system is condensed along the cycle"""
    for it in range(most + 1):
        n = len(letters); r, J = [], []
        for j in range(n): a, b, _, m = step(letters[j], *zs[j]); t = zs[(j + 1) % n]; r.append((a - t[0], b - t[1])); J.append(m)
        err = max(max(abs(x), abs(y)) for x, y in r)
        if it == 0: first = err
        if err < tol: return zs, first, err, it
        M, s = (mp.mpf(1), mp.mpf(0), mp.mpf(0), mp.mpf(1)), (mp.mpf(0), mp.mpf(0))
        for (a, b, c, d), (x, y) in zip(J, r):
            M = (a * M[0] + b * M[2], a * M[1] + b * M[3], c * M[0] + d * M[2], c * M[1] + d * M[3]); s = (a * s[0] + b * s[1] + x, c * s[0] + d * s[1] + y)
        a, b, c, d = 1 - M[0], -M[1], -M[2], 1 - M[3]; D = a * d - b * c; e = ((d * s[0] - b * s[1]) / D, (a * s[1] - c * s[0]) / D); new = []
        for j in range(n):
            new.append((zs[j][0] + e[0], zs[j][1] + e[1])); (a, b, c, d), (x, y) = J[j], r[j]; e = (a * e[0] + b * e[1] + x, c * e[0] + d * e[1] + y)
        zs = new
        if max(abs(x) + abs(y) for x, y in zs) > 1e6: return None
    return None


def shapes(letters, zs): return [step(c, *z)[2] for c, z in zip(letters, zs)]
def volume(letters, zs): return mp.fsum(mp.im(mp.polylog(2, w)) + mp.arg(1 - w) * mp.log(abs(w)) for w in shapes(letters, zs))


BR = "RRRLLL"; rnd = random.Random(30); pb = None
while pb is None:                                                                                                         # the geometric fixed point, from random starts in double precision, by Newton on (u, v) alone
    u, v = (complex(rnd.gauss(0, 1), rnd.gauss(0, 1)) for _ in range(2))
    for _ in range(60):
        try:
            a, b, M = u, v, (1, 0, 0, 1)
            for c in BR: na, nb, _, (e, f, g, h) = step(c, a, b); M = (e * M[0] + f * M[2], e * M[1] + f * M[3], g * M[0] + h * M[2], g * M[1] + h * M[3]); a, b = na, nb
            D = (1 - M[0]) * (1 - M[3]) - M[1] * M[2]; x, y = a - u, b - v; du, dv = ((1 - M[3]) * x + M[1] * y) / D, ((1 - M[0]) * y + M[2] * x) / D; u, v = u + du, v + dv
        except (ZeroDivisionError, OverflowError): break
        if not abs(u) + abs(v) < 1e6: break
        if abs(du) + abs(dv) < 1e-13:
            zs = [(u, v)]
            for c in BR[:-1]: zs.append(step(c, *zs[-1])[:2])
            if all(w.imag > 1e-6 for w in shapes(BR, zs)): pb = [(mp.mpc(x), mp.mpc(y)) for x, y in zs]
            break
mp.mp.dps = 60; cyc = {"LLLRRR": newton(BR, pb)[0]}; u, v = cyc["LLLRRR"][0]; z = (u * u + v * v + 1) / (u * v)
FAC8 = [3, -3, 7, 15, 21, -5, 6, -1, 1]; QU = [192359, -58910, 4264, -114, 1]; pol = lambda c, x: mp.fsum(a * x ** k for k, a in enumerate(c)); irr = lambda c: len(fmpz_poly(c).factor()[1]) == 1
FAC8 = [3, -3, 7, 15, 21, -5, 6, -1, 1]; QU = [192359, -58910, 4264, -114, 1]; pol_ = lambda c, x: mp.fsum(a * x ** k for k, a in enumerate(c)); irr = lambda c: len(fmpz_poly(c).factor()[1]) == 1; sm = mp.mpf(10) ** -45
M = (mp.mpf(1), mp.mpf(0), mp.mpf(0), mp.mpf(1))
for c, (a, b) in zip(BR, cyc["LLLRRR"]): e, f, g, h = step(c, a, b)[3]; M = (e * M[0] + f * M[2], e * M[1] + f * M[3], g * M[0] + h * M[2], g * M[1] + h * M[3])
tr = M[0] + M[3]; lam = {"LLLRRR": mp.re((tr + mp.sqrt(tr * tr - 4)) / 2), "LR": (5 + mp.sqrt(21)) / 2, "LLRR": 9 + 4 * mp.sqrt(5)}
cyc["LR"] = [((1 - 1j * mp.sqrt(3)) / 2, mp.mpc(1)), (mp.mpc(1), (1 + 1j * mp.sqrt(3)) / 2)]; z2 = mp.sqrt(2) * (1 + 1j); y2 = mp.sqrt(2 + 2j); c4 = [(-y2 * z2 ** 3 / 8 / z2, y2 / z2)]
for c in "RRL": c4.append(step(c, *c4[-1])[:2])
cyc["LLRR"] = c4; vol = {P: volume(P[::-1], cyc[P]) for P in cyc}; closed = all(newton(P[::-1], cyc[P])[1] < sm for P in cyc); want = [1 + 1j, (1 + 1j) / 2, 1j, (1 + 1j) / 2]
show("C the ground cycles close; Silver's four shapes are 1 + i, (1 + i)/2, i, (1 + i)/2 and its volume 4 Catalan; z of Bronze is a root of fac_8 and tr J of the quartic, both irreducible:",
     (closed, all(abs(a - b) < sm for a, b in zip(shapes("RRLL", c4), want)), bool(abs(vol["LLRR"] - 4 * mp.catalan) < sm), bool(abs(pol_(FAC8, z)) < sm and abs(pol_(QU, tr)) < sm and irr(FAC8) and irr(QU))),
     closed and all(abs(a - b) < sm for a, b in zip(shapes("RRLL", c4), want)) and abs(vol["LLRR"] - 4 * mp.catalan) < sm and abs(pol_(FAC8, z)) < sm and abs(pol_(QU, tr)) < sm and irr(FAC8) and irr(QU))
SEED = [("LLLLLLR", "LR", 1, 12, ((536237053723, -1028232355082), (989819304517, -381265330043))), ("LLRRLLR", "LR", 2, 12, ((496500834804, -928067324323), (962423276032, -136550055502))), ("LLLRRRRLLLR", "LR", 2, 12, ((503876607600, -966117214907), (957619481326, -224392822176))),
        ("LLLR", "LLRR", 0, 9, ((356251674185, -805532277159), (745889731504, -443392924755))), ("LLLLRR", "LLLRRR", 0, 8, ((349975519057, -695930555716), (614137267646, -504843837449)))]
out = {}
for H, P, b0, k1, s0 in SEED:
    let = P[::-1] * 2 + H[::-1]; zs = [tuple(mp.mpc(a, b) / 10 ** 12 for a, b in s0)]
    for c in let[:-1]: zs.append(step(c, *zs[-1])[:2])
    zs, _, _, its = newton(let, zs, mp.mpf(10) ** -32); zs = newton(let, zs)[0]; dV = {}; geo = True
    for k in range(2, k1 + 1):
        if k > 2: at = (k - 2) // 2 * len(P); zs = zs[:at] + cyc[P] + zs[at:]; let = P[::-1] * k + H[::-1]; zs = newton(let, zs)[0]
        geo &= all(mp.im(w) > 0 for w in shapes(let, zs)); dV[k] = volume(let, zs) - (k + b0) * vol[P]
    ratio = lambda k: abs((dV[k - 1] - dV[k - 2]) / (dV[k] - dV[k - 1]) - lam[P]); out[H + " on " + P] = (its, geo, bool(ratio(k1) < mp.mpf(10) ** -7), all(ratio(k) < ratio(k - 1) for k in range(5, k1 + 1)))
show("C the five departures from the printed seeds: (Newton steps to 1e-32, every Im w > 0 on every orbit, the step ratio within 1e-7 of lambda_+ at the last k, nearer at each k from 5 on). This is the ratio at one finite k; it proves no limit:", out, all(v[0] <= 4 and v[2] for v in out.values()))
sys.exit((1 if not ok else 0) if CONTROL else 0)
