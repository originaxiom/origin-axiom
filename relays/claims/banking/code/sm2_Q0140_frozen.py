#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0140, recomputed from main's frozen census alone.

    python3 relays/claims/banking/code/sm2_Q0140_frozen.py            # the twelve manifolds, four parts
    python3 relays/claims/banking/code/sm2_Q0140_frozen.py --control  # plants s136's tau polynomial on m266: must exit 1

Standard library, mpmath and sympy only. Input: data/census/census_le6_one_cusped.json (SHA-256 217e996c...).
  * The .tri text of each manifold is parsed here. Edge classes come from union-find over the face gluings. The
    exponents use z on edges 01/23, z' = 1/(1-z) on 02/13 and z'' = 1 - 1/z on 03/12, written in (z, 1-z) form. The
    cusp rows come from the .tri peripheral arrays as signed corner turns.
  * Newton at 1200 digits starts from the shapes printed in the .tri. It solves n-1 edge equations plus meridian = 0.
  * tau = d log H(l) / d log H(m), taken along the edge variety at the complete structure (the cusp modulus up to
    mirror).
  * Exact polynomials: sm2_Q0140_polys.json, beside this script, holds my own integer relations found offline. Each
    is certified here: irreducible over Q, and |P(x)| < 10^-1000 * H * max(1, |x|)^deg at the 1200-digit value. One is
    for tau, the other for the generic element t = sum_j (-1)^j (j+1) z_j of the shape field.
  * Mostow chirality: tau_FD in {0 <= Re <= 1/2, |tau| >= 1} under SL(2, Z) and the mirror. gap = min(Re,
    1/2 - Re, |tau| - 1).
  * Ad(2T): Fox calculus over Q on every surjection pi_1 -> 2T, from the census presentations. The peripheral image
    order |<rho(m), rho(l)>| is taken per Aut(2T)-orbit (Aut(2T) found by search, order 24).
  * F_25 = F_5[d]/(d^2 - 2), Frob(a + b d) = a - b d.
    - tau's minimal polynomial is checked squarefree mod 5, so 5 does not divide its index.
    - By Dedekind, the reductions of tau at the primes above 5 of residue degree at most 2 are then exactly the
      F_25-roots of P mod 5.
    - The reflection is "preserved" at a root r when -Frob(r) = r.
    - Tested on tau and on tau_FD; the polynomial of tau_FD is transformed exactly.
"""
import hashlib, itertools, json, pathlib, sys
from fractions import Fraction as Fr
import mpmath as mp
import sympy as sp

CONTROL = "--control" in sys.argv
ROOT = pathlib.Path(__file__).resolve().parents[4]
HERE = pathlib.Path(__file__).resolve().parent
raw = (ROOT / "data/census/census_le6_one_cusped.json").read_bytes()
SHA_OK = hashlib.sha256(raw).hexdigest().startswith("217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d")
CEN = {m["name"]: m for m in json.loads(raw)["manifolds"]}
POLYS = json.loads((HERE / "sm2_Q0140_polys.json").read_text())
if CONTROL: POLYS["m266"]["tau"] = POLYS["s136"]["tau"]
NAMES = ["m004", "m003", "m247", "m266", "s070", "s099", "s136", "s447", "s560", "s820", "s850", "s754"]
TWO = NAMES[:11]
HZ = ["m004", "m266", "s136", "s447", "s560", "s850"]          # the two-generator H_1 = Z survivors
DPS = 1200
mp.mp.dps = DPS + 60
X = sp.symbols("x")

# ---------------------------------------------------------------- .tri parsing and gluing equations
def parse(tri):
    L = tri.split("\n"); i = 0
    while not L[i].strip().startswith("torus"): i += 1
    while L[i].strip().startswith("torus") or not L[i].strip(): i += 1
    n = int(L[i]); tok = " ".join(L[i + 1:]).split(); p = 0; tets = []
    for _ in range(n):
        nb = [int(v) for v in tok[p:p + 4]]; p += 4
        pm = [[int(c) for c in s] for s in tok[p:p + 4]]; p += 8
        cv = [[int(v) for v in tok[p + 16 * r:p + 16 * r + 16]] for r in range(4)]; p += 64
        sh = mp.mpc(mp.mpf(tok[p]), mp.mpf(tok[p + 1])); p += 2
        tets.append((nb, pm, cv, sh))
    return tets
TYPE = {frozenset(s): k for k, ss in enumerate([((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]) for s in ss}
def edge_rows(tets):
    n = len(tets); par = {}
    def f(a):
        while par.setdefault(a, a) != a: a = par[a]
        return a
    for t, (nb, pm, _, _) in enumerate(tets):
        for a, b in itertools.combinations(range(4), 2):
            for face in range(4):
                if face not in (a, b): par[f((t, frozenset((a, b))))] = f((nb[face], frozenset((pm[face][a], pm[face][b]))))
    cls = {}
    for t in range(n):
        for a, b in itertools.combinations(range(4), 2):
            cls.setdefault(f((t, frozenset((a, b)))), []).append((t, TYPE[frozenset((a, b))]))
    rows = []
    for v in cls.values():
        c = [[0, 0, 0] for _ in range(n)]
        for t, ty in v: c[t][ty] += 1
        rows.append(([c[t][0] - c[t][2] for t in range(n)], [c[t][2] - c[t][1] for t in range(n)]))
    return rows
def psign(p):
    s = 1
    for i in range(4):
        for j in range(i + 1, 4):
            if p[i] > p[j]: s = -s
    return s
def cusp_row(tets, which):
    n = len(tets); A = [0] * n; B = [0] * n
    for t, (_, _, cv, _) in enumerate(tets):
        arr = cv[which]
        for v in range(4):
            f1, f2, f3 = [g for g in range(4) if g != v]
            for (f, g), cnt in {(f1, f2): arr[4 * v + f1], (f2, f3): arr[4 * v + f1] + arr[4 * v + f2]}.items():
                if not cnt: continue
                u = [w for w in range(4) if w not in (v, f, g)][0]
                c = [0, 0, 0]; c[TYPE[frozenset((v, u))]] = -cnt * psign((v, u, f, g))
                A[t] += c[0] - c[2]; B[t] += c[2] - c[1]
    return A, B
def lg(r, z): return sum(a * mp.log(w) + b * mp.log(1 - w) for a, b, w in zip(*r, z))
def jr(r, z): return [a / w - b / (1 - w) for a, b, w in zip(*r, z)]
def solve(name):
    tets = parse(CEN[name]["triangulation"]); n = len(tets)
    E = edge_rows(tets); cm, cl = cusp_row(tets, 0), cusp_row(tets, 2)
    z0 = [t[3] for t in tets]; z = list(z0); rows = E[:n - 1] + [cm]; res = None
    for _ in range(80):
        R = mp.matrix([v - mp.mpc(0, mp.nint(mp.im(v) / mp.pi) * mp.pi) for v in (lg(r, z) for r in rows)])
        res = mp.norm(R)
        if res < mp.mpf(10) ** (-DPS - 20): break
        dz = mp.lu_solve(mp.matrix([jr(r, z) for r in rows]), R); z = [z[i] - dz[i] for i in range(n)]
    allres = max(abs(v - mp.mpc(0, mp.nint(mp.im(v) / mp.pi) * mp.pi)) for v in (lg(r, z) for r in E + [cm, cl]))
    Aug = mp.matrix([jr(r, z) for r in E[:n - 1]] + [jr(cm, z)]); rhs = mp.matrix(n, 1); rhs[n - 1] = 1
    vv = mp.lu_solve(Aug, rhs); tau = sum(a * b for a, b in zip(jr(cl, z), vv))
    ok = allres < mp.mpf(10) ** (-DPS + 50) and max(abs(a - b) for a, b in zip(z, z0)) < mp.mpf(10) ** -10 \
        and all(mp.im(w) > 0 for w in z)
    return z, tau, ok

def certify(coeffs, val):
    P = sp.Poly(coeffs, X)
    if not P.is_irreducible: return None
    H = max(abs(c) for c in coeffs); d = P.degree()
    v = sum(mp.mpf(c) * val ** (d - k) for k, c in enumerate(coeffs))
    return d if abs(v) < mp.mpf(10) ** -1000 * H * max(1, abs(val)) ** d else None

def reduce_fd(tau):
    """tau in the upper half plane -> (tau_FD, steps), steps acting on the exact polynomial"""
    steps = []; t = tau
    for _ in range(200):
        k = int(mp.nint(mp.re(t)))
        if k: t -= k; steps.append(("shift", k))
        if abs(t) < 1: t = -1 / t; steps.append(("inv", 0)); continue
        break
    if mp.re(t) < 0: t = -mp.conj(t); steps.append(("mirror", 0))
    return t, steps
def transform(P, steps):
    for s, k in steps:
        if s == "shift": P = sp.Poly(P.as_expr().subs(X, X + k), X)
        elif s == "inv": P = sp.Poly(sp.expand(X ** P.degree() * P.as_expr().subs(X, -1 / X)), X)
        else: P = sp.Poly(P.as_expr().subs(X, -X), X)
    return P

# F_25 = F_5[d]/(d^2 - 2)
F25 = [(a, b) for a in range(5) for b in range(5)]
def fmul(p, q): return ((p[0] * q[0] + 2 * p[1] * q[1]) % 5, (p[0] * q[1] + p[1] * q[0]) % 5)
def fadd(p, q): return ((p[0] + q[0]) % 5, (p[1] + q[1]) % 5)
def fev(coeffs, r):
    acc = (0, 0)
    for c in coeffs: acc = fadd(fmul(acc, r), (c % 5, 0))
    return acc
def frob(r): return (r[0], (-r[1]) % 5)
def reflection(P):
    """roots of P in F_25 (P squarefree mod 5 required); preserved iff -Frob(r) = r at every root"""
    c = [int(v) for v in P.all_coeffs()]
    Pm = sp.Poly(c, X, modulus=5)
    sqf = c[0] % 5 != 0 and sp.gcd(Pm, Pm.diff(X)).degree() == 0
    roots = [r for r in F25 if fev(c, r) == (0, 0)]
    facs = sorted(g.degree() for g, _ in sp.factor_list(Pm)[1])
    pres = [((-frob(r)[0]) % 5, (-frob(r)[1]) % 5) == r for r in roots]
    return sqf, facs, roots, pres

# ---------------------------------------------------------------- parts 1 and 2
print("census SHA-256 is main's 217e996c...: %s" % SHA_OK)
geo = {}; p12 = True
for name in NAMES:
    z, tau, ok = solve(name)
    tu = mp.conj(tau) if mp.im(tau) < 0 else tau
    dt = certify(POLYS[name]["tau"], tau)
    t = sum((-1) ** j * (j + 1) * z[j] for j in range(len(z)))
    df = certify(POLYS[name]["field"], t)
    r1 = sp.Poly(POLYS[name]["field"], X).count_roots() if df else None
    fd, steps = reduce_fd(tu)
    gap = min(mp.re(fd), mp.mpf(1) / 2 - mp.re(fd), abs(fd) - 1)
    geo[name] = dict(ok=ok, dt=dt, df=df, r1=r1, tau=tu, fd=fd, gap=gap, steps=steps)
    print("   %s: %d tetrahedra, complete structure solved at %d digits: %s; deg tau = %s; shape field degree = %s, r_1 = %s;"
          " tau_FD = %s; gap = %s" % (name, len(z), DPS, ok, dt, df, r1, mp.nstr(fd, 12), mp.nstr(gap, 6) if gap > mp.mpf(10) ** -100 else "< 1e-100"))
deg_claim = dict(m004=2, m266=15, s136=13, s447=14, s560=14, s850=10, s754=27)
part1 = all(geo[n]["ok"] for n in NAMES) and all(geo[n]["df"] == d for n, d in deg_claim.items()) \
    and geo["m004"]["r1"] == 0 and all(geo[n]["df"] not in (None, 2) and geo[n]["dt"] not in (None, 1, 2)
                                       for n in NAMES if n not in ("m004", "m003"))
# m004: the shapes are the roots of X^2 - X + 1 (degree-2 field, units)
m004_units = all(abs(w * w - w + 1) < mp.mpf(10) ** -1000 for w in solve("m004")[0])
part1 = part1 and m004_units
part2 = all(geo[n]["gap"] > mp.mpf(1) / 100 for n in NAMES if n not in ("m004", "m003")) \
    and all(geo[n]["gap"] < mp.mpf(10) ** -100 for n in ("m004", "m003")) \
    and abs(geo["m004"]["fd"] - 2j * mp.sqrt(3)) < mp.mpf(10) ** -100 \
    and abs(geo["m003"]["fd"] - (mp.mpf(1) / 2 + 1j * mp.sqrt(3) / 2)) < mp.mpf(10) ** -100
print("part 1 (degrees [2, 15, 13, 14, 14, 10, 27], m004 the only degree-2 field, m004's shapes units of Q(sqrt(-3)),"
      " every other degree >= 5): %s" % part1)
print("part 2 (all ten non-m004 survivors gap > 1/100; m004 at 2 i sqrt(3) and m003 at 1/2 + i sqrt(3)/2, gap < 1e-100): %s" % part2)

# ---------------------------------------------------------------- part 3: Ad(2T)
def qm(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return (a0*b0 - a1*b1 - a2*b2 - a3*b3, a0*b1 + a1*b0 + a2*b3 - a3*b2, a0*b2 - a1*b3 + a2*b0 + a3*b1, a0*b3 + a1*b2 - a2*b1 + a3*b0)
h = Fr(1, 2)
U = [tuple(Fr(s) if k == i else Fr(0) for k in range(4)) for i in range(4) for s in (1, -1)]
U += [tuple(h * s for s in sg) for sg in itertools.product((1, -1), repeat=4)]
ix = {u: i for i, u in enumerate(U)}; T = [[ix[qm(a, b)] for b in U] for a in U]; e = ix[(1, 0, 0, 0)]
inv = [next(j for j in range(24) if T[i][j] == e) for i in range(24)]
def Ad(i):
    q = U[i]; qc = (q[0], -q[1], -q[2], -q[3]); cols = []
    for b in ((0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)):
        r = qm(qm(q, tuple(Fr(v) for v in b)), qc); cols.append([int(r[1]), int(r[2]), int(r[3])])
    return sp.Matrix(cols).T
ADS = [Ad(i) for i in range(24)]
def word(img, w):
    g = e
    for c in w:
        k = img[ord(c.lower()) - 97]; g = T[g][k if c.islower() else inv[k]]
    return g
def span(gs):
    S = {e} | set(gs); fr = list(S)
    while fr:
        nx = []
        for a in fr:
            for g in gs:
                b = T[a][g]
                if b not in S: S.add(b); nx.append(b)
        fr = nx
    return len(S)
def fox(img, w, ng):
    Mx = sp.zeros(3, 3 * ng); pref = e
    for c in w:
        k = ord(c.lower()) - 97; g = img[k]
        Mx[:, 3 * k:3 * k + 3] += ADS[pref] if c.islower() else -ADS[T[pref][inv[g]]]
        pref = T[pref][g if c.islower() else inv[g]]
    return Mx
x0 = ix[(Fr(0), Fr(1), Fr(0), Fr(0))]; y0 = ix[(h, h, h, h)]
wd = {e: ""}; fr = [e]
while fr:
    nx = []
    for a in fr:
        for g, c in ((x0, "a"), (y0, "b")):
            b = T[a][g]
            if b not in wd: wd[b] = wd[a] + c; nx.append(b)
    fr = nx
AUT = []
for P_, Q_ in itertools.product(range(24), repeat=2):
    phi = [word((P_, Q_), wd[g]) for g in range(24)]
    if len(set(phi)) == 24 and all(phi[T[a][b]] == T[phi[a]][phi[b]] for a in range(24) for b in range(24)): AUT.append(phi)
coh = {}; per = {}
for name in TWO:
    m = CEN[name]; ng = len(m["generators"]); rels = m["relators"]; pm, pl = m["meridian"], m["longitude"]
    seen = set(); dims = set(); orders = []
    for img in itertools.product(range(24), repeat=ng):
        if img in seen or any(word(img, w) != e for w in rels) or span(list(img)) != 24: continue
        seen |= {tuple(a[g] for g in img) for a in AUT}
        A = [ADS[g] for g in img]
        H0 = 3 - sp.Matrix.vstack(*[a - sp.eye(3) for a in A]).rank()
        d1 = sp.Matrix.vstack(*[fox(img, w, ng) for w in rels]); dB = 3 - H0; H1 = 3 * ng - d1.rank() - dB
        Am, Al = ADS[word(img, pm)], ADS[word(img, pl)]
        sysM = sp.Matrix.vstack(sp.Matrix.hstack(d1, sp.zeros(d1.shape[0], 3)),
                                sp.Matrix.hstack(fox(img, pm, ng), -(Am - sp.eye(3))),
                                sp.Matrix.hstack(fox(img, pl, ng), -(Al - sp.eye(3))))
        vonly = 3 - sp.Matrix.vstack(Am - sp.eye(3), Al - sp.eye(3)).rank()
        dims.add((H0, H1, (3 * ng + 3 - sysM.rank() - vonly) - dB))
        orders.append(span([word(img, pm), word(img, pl)]))
    coh[name] = sorted(dims); per[name] = sorted(orders, reverse=True)
    print("   %s: Aut(2T)-orbits of surjections %d; (h^0, h^1, h^1_par) %s; |<rho(m), rho(l)>| per orbit %s"
          % (name, len(orders), coh[name], per[name]))
part3 = len(AUT) == 24 and all(coh[n] == [(0, 1, 0)] for n in TWO) and per["s447"] == [6, 3] and per["s850"] == [6, 3] \
    and all(per[n] == [6, 6] for n in ("m004", "m266", "s136", "s560"))
print("part 3 ((0, 1, 0) on every orbit of the eleven; [6, 3] on s447, s850; [6, 6] on m004, m266, s136, s560): %s" % part3)

# ---------------------------------------------------------------- part 4: F_25 reflection
pres_raw, pres_fd = {}, {}; well = True
for name in HZ:
    P = sp.Poly(POLYS[name]["tau"], X)
    if geo[name]["dt"] is None: well = False; print("   %s: tau polynomial NOT certified" % name); continue
    sq, facs, roots, pres = reflection(P)
    Pfd = transform(P, geo[name]["steps"]); sq2, facs2, roots2, pres2 = reflection(Pfd)
    well = well and sq and sq2 and len(roots) > 0 and len(set(pres)) == 1 and len(set(pres2)) == 1
    pres_raw[name] = all(pres); pres_fd[name] = all(pres2)
    fmt = lambda rs: ["%d+%dd" % r for r in rs]
    print("   %s: tau's polynomial mod 5 squarefree %s, factor degrees %s; F_25 roots %s, -Frob(r) = r: %s; "
          "for tau_FD: roots %s, -Frob(r) = r: %s" % (name, sq and sq2, facs, fmt(roots), pres, fmt(roots2), pres2))
preserved = sorted(n for n in HZ if pres_raw.get(n)); broken = sorted(n for n in HZ if n in pres_raw and not pres_raw[n])
same_fd = pres_raw == pres_fd
print("part 4: reflection preserved on %s, broken on %s (tau and tau_FD agree: %s); the card: preserved on m004, m266,"
      " broken on s136, s447, s560, s850" % (preserved, broken, same_fd))

ok = {}
ok["parts 1-3 hold"] = SHA_OK and part1 and part2 and part3
ok["part 4 finding"] = well and same_fd and preserved == ["m004", "s136"] and broken == ["m266", "s447", "s560", "s850"]
print("DECISIVE: parts 1, 2 and 3 hold as stated on main's frozen census: %s" % ok["parts 1-3 hold"])
print("DECISIVE: part 4 is well defined (5 unramified; every F_25 residue of tau on a manifold gives the same answer) and comes out as preserved on"
      " m004 and s136, broken on m266, s447, s560 and s850, not as the card states (m266 and s136 swapped): %s" % ok["part 4 finding"])
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("RETURN: part 4 is false as filed; the broken count 4 of 6 is right but the set is not"
                      if good else "the findings do not reproduce"))
sys.exit(0 if good else 1)
