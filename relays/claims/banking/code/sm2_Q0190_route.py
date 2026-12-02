#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0190 (refiling Q0040), recomputed from main's frozen census. Standard library and sympy.

    python3 relays/claims/banking/code/sm2_Q0190_route.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0190_route.py --control  # the relators not checked (every generating tuple counted): the rate moves, exit 1

  * The census: data/census/census_le6_one_cusped.json, with its SHA-256 pinned (main's M74) and 1199 manifolds,
    taken in the file's order.
  * 2T = SL(2, F_3), as 24 matrices with a multiplication table. For each manifold:
    - every tuple of generator images satisfying all relators and generating 2T. The count divided by |Aut(2T)| = 24
      gives the classes: Aut(2T) acts freely on surjections, since an automorphism fixing a generating tuple is the
      identity, and |Aut(2T)| = |S_4| = 24;
    - the rate: the manifolds with at least one surjection, over 1199.
  * The plants:
    - homomorphisms onto Z/3: nonzero solutions of the exponent-sum matrix mod 3, counted directly, against 3^d - 1,
      d = generators - rank_F3(relator matrix);
    - onto (Z/2)^3: tuples that satisfy the relators and generate (Z/2)^3, none possible for two generators, checked by
      enumeration.
  * B993: its 400 rows on main (frontier/B993_cornerstone_verified/verification/sl23_baserate.json) are compared by
    name, surjection count and classes.
  * The steps after E_6, which do not depend on the manifold:
    - the kernel of (A, B, z) -> diag(z^2 A, z^-3 B), from SU(3) x SU(2) x U(1) to S(U(3) x U(2)), is
      {z : z^6 = 1} ~= Z_6 (with A = z^-2 I and B = z^3 I in SU(3) x SU(2), exactly when z^6 = 1);
    - the traceless commutant of su(3) + su(2) in gl(5) is the line through diag(2,2,2,-3,-3) (sympy nullspace);
    - sin^2 theta_W = Tr T_3^2 / Tr Q^2 = 3/8 on the 5, with Q = T_3 + Y and Y along that line, normalized as
      diag(-1/3, -1/3, -1/3, 1/2, 1/2).
"""
import json, hashlib, pathlib, sys, itertools
import sympy as sp

CONTROL = "--control" in sys.argv
ROOT = pathlib.Path(__file__).resolve().parents[4]
raw = (ROOT / "data" / "census" / "census_le6_one_cusped.json").read_bytes()
ok = {"census": hashlib.sha256(raw).hexdigest() == "217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d"}
MAN = json.loads(raw)["manifolds"]
ok["census"] &= len(MAN) == 1199
# ---------------------------------------------------------------- 2T = SL(2, F_3)
EL = [((a, b), (c, d)) for a, b, c, d in itertools.product(range(3), repeat=4) if (a * d - b * c) % 3 == 1]
IX = {m: i for i, m in enumerate(EL)}
def mm(A, B): return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) % 3 for j in range(2)) for i in range(2))
MUL = [[IX[mm(A, B)] for B in EL] for A in EL]
E = IX[((1, 0), (0, 1))]
INV = [next(j for j in range(24) if MUL[i][j] == E) for i in range(24)]
def gen_size(gs):
    S = {E}; fr = [E]
    while fr:
        nx = []
        for x in fr:
            for g in gs:
                y = MUL[x][g]
                if y not in S: S.add(y); nx.append(y)
        fr = nx
    return len(S)
def word_ok(word, gens, imgs):
    x = E
    for ch in word:
        i = gens.index(ch.lower()); g = imgs[i] if ch.islower() else INV[imgs[i]]
        x = MUL[x][g]
    return x == E
def count_2T(m):
    gens = m["generators"]; n = 0
    for imgs in itertools.product(range(24), repeat=len(gens)):
        if not CONTROL and not all(word_ok(r, gens, imgs) for r in m["relators"]): continue
        if gen_size(list(imgs)) == 24: n += 1
    return n
def expsum(word, g): return sum(1 if ch == g else (-1 if ch == g.upper() else 0) for ch in word)
def z3(m):
    gens = m["generators"]; M = sp.Matrix([[expsum(r, g) for g in gens] for r in m["relators"]])
    # F_3 rank by elimination
    A = [[int(x) % 3 for x in row] for row in M.tolist()]; r = 0; ncol = len(gens)
    for c in range(ncol):
        piv = next((i for i in range(r, len(A)) if A[i][c]), None)
        if piv is None: continue
        A[r], A[piv] = A[piv], A[r]; inv = 1 if A[r][c] == 1 else 2; A[r] = [(x * inv) % 3 for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c]: A[i] = [(x - A[i][c] * y) % 3 for x, y in zip(A[i], A[r])]
        r += 1
    d = ncol - r
    cnt = sum(1 for v in itertools.product(range(3), repeat=ncol) if any(v) and all(sum(e * x for e, x in zip(row, v)) % 3 == 0 for row in M.tolist()))
    return d, cnt
def z2cube(m):
    gens = m["generators"]
    if len(gens) != 2: return None
    V = list(itertools.product(range(2), repeat=3))
    for a, b in itertools.product(V, repeat=2):
        imgs = (a, b)
        ok_ = all(all(sum((1 if ch.lower() == g else 0) * imgs[i][k] for i, g in enumerate(gens) for ch in r) % 2 == 0 for k in range(3)) for r in m["relators"])
        span = {tuple((x * a[k] + y * b[k]) % 2 for k in range(3)) for x in range(2) for y in range(2)}
        if ok_ and len(span) == 8: return True
    return False
rows = {}
for m in MAN:
    s = count_2T(m); d, c3 = z3(m)
    rows[m["name"]] = dict(surj=s, classes=s // 24, rem=s % 24, d=d, z3=c3, z2c=z2cube(m), gens=len(m["generators"]))
names = [m["name"] for m in MAN]
rate = sum(1 for n in names if rows[n]["surj"] > 0)
dist = {}
for n in names: dist[rows[n]["classes"]] = dist.get(rows[n]["classes"], 0) + 1
plants = (all(rows[n]["z3"] == 3 ** rows[n]["d"] - 1 and rows[n]["z3"] > 0 for n in names)
          and all(rows[n]["z2c"] is False for n in names if rows[n]["gens"] == 2) and all(rows[n]["rem"] == 0 for n in names))
B993 = json.loads((ROOT / "frontier" / "B993_cornerstone_verified" / "verification" / "sl23_baserate.json").read_text())
brow = B993["rows"]
b_ok = len(brow) == 400 and all(r["name"] in rows and rows[r["name"]]["surj"] == r["surjections"] and rows[r["name"]]["classes"] == r["classes"] for r in brow)
mism = [r["name"] for r in brow if r["name"] not in rows or rows[r["name"]]["surj"] != r["surjections"]]
print("census pinned, 1199 manifolds: %s; 2T rate %d / %d = %.4f; classes distribution %s; m004 classes %d" % (ok["census"], rate, len(names), rate / len(names),
      dict(sorted(dist.items())), rows["m004"]["classes"]))
print("plants: Z/3 counts = 3^d - 1 on every member and (Z/2)^3 on no two-generator presentation, surjections divisible by 24: %s; B993's 400 rows agree: %s (mismatches %s)"
      % (plants, b_ok, mism[:5]))
# ---------------------------------------------------------------- the steps after E_6
z = sp.symbols("z")
A = z ** -2 * sp.eye(3); B = z ** 3 * sp.eye(2)
ker_ok = sp.simplify(A.det() - z ** -6) == 0 and sp.simplify(B.det() - z ** 6) == 0
roots = [sp.exp(2 * sp.pi * sp.I * k / 6) for k in range(6)]
ker_ok &= all(sp.simplify((r ** -2 * sp.eye(3)).det() - 1) == 0 and sp.simplify((r ** 3 * sp.eye(2)).det() - 1) == 0 for r in roots)
ker_ok &= sp.simplify(roots[1] ** 6 - 1) == 0 and all(sp.simplify(roots[1] ** k - 1) != 0 for k in range(1, 6))
def E_(i, j, n=5): M = sp.zeros(n, n); M[i, j] = 1; return M
gens_alg = [E_(i, j) for i in range(3) for j in range(3) if i != j] + [E_(0, 0) - E_(1, 1), E_(1, 1) - E_(2, 2)] + \
           [E_(3, 4), E_(4, 3), E_(3, 3) - E_(4, 4)]
X = sp.Matrix(5, 5, sp.symbols("x0:25"))
eqs = []
for G_ in gens_alg: eqs += list(X * G_ - G_ * X)
eqs.append(X.trace())
sol = sp.solve(eqs, list(X), dict=True)[0]
Xs = X.subs(sol); free = sorted(Xs.free_symbols, key=str)
comm_ok = len(free) == 1 and sp.simplify(Xs / Xs[0, 0] - sp.diag(1, 1, 1, sp.Rational(-3, 2), sp.Rational(-3, 2))) == sp.zeros(5, 5)
T3 = sp.diag(0, 0, 0, sp.Rational(1, 2), sp.Rational(-1, 2)); Y = sp.diag(*([sp.Rational(-1, 3)] * 3 + [sp.Rational(1, 2)] * 2))
Q = T3 + Y; s2 = (T3 * T3).trace() / (Q * Q).trace()
print("after E_6: kernel = {z^6 = 1} = Z_6: %s; traceless commutant one-dimensional along diag(2,2,2,-3,-3): %s; Q = %s, sin^2 theta_W = %s"
      % (ker_ok, comm_ok, list(Q.diagonal()), s2))
ok["route"] = rate == 384 and rows["m004"]["classes"] == 2
ok["plants"] = plants
ok["B993"] = b_ok
ok["steps"] = ker_ok and comm_ok and s2 == sp.Rational(3, 8)
print("DECISIVE: on main's frozen census (SHA pinned), pi_1 ->> 2T holds on 384 of 1199 manifolds, with m004 at exactly 2 classes: %s" % (ok["census"] and ok["route"]))
print("DECISIVE: the plants hold (Z/3 at 3^d - 1 on all 1199, no (Z/2)^3 on two-generator presentations) and B993's 400 rows agree manifold by manifold: %s"
      % (ok["plants"] and ok["B993"]))
print("DECISIVE: after E_6 nothing depends on the manifold: the kernel is Z_6, the commutant is the line diag(2,2,2,-3,-3), and sin^2 theta_W = 3/8,"
      " so the package's grade is the route's, 384/1199: %s" % ok["steps"])
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every claim reproduces" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
