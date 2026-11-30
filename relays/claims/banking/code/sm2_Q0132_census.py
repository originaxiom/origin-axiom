#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0132 (Q0023 refiled), my Q0023 script reading main's frozen census
(data/census/census_le6_one_cusped.json, SHA-256 checked) in place of my own extraction, which it compares as information, with B993's
400 controls checked per object from B993's record on main. From the old docstring: an independent recomputation for card Q0023 (surjections of the <= 6-tetrahedron one-cusped
census groups onto 2T, 2O and 2I; the plants; the post-E_6 steps). numpy, sympy and the standard library; the presentations
are my own extraction with SnapPy 3.3.2, frozen in sm2_Q0023_census.json beside this script.

    python3 relays/claims/banking/code/sm2_Q0132_census.py            # the card's counts
    python3 relays/claims/banking/code/sm2_Q0132_census.py --control  # every relator cut by its last letter: counts must move

2T = SL(2, F_3) and 2I = SL(2, F_5) as matrices; 2O as the 48 unit quaternions with coordinates in Q(sqrt 2), exact.
Homomorphisms by exhaustive search: the first generator's image runs over conjugacy-class representatives (weighted by
class size), the others over the whole group, relators evaluated as arrays through the multiplication table; the
surjective ones kept; their number over |Aut(G)| (24, 48, 120; Aut acts freely on surjections, divisibility checked).
"""
import itertools, json, pathlib, sys
from fractions import Fraction as Fr
import numpy as np
import sympy as sp

CONTROL = "--control" in sys.argv
import hashlib
try:
    _raw = open("data/census/census_le6_one_cusped.json", "rb").read()
except OSError:
    _raw = b""
if hashlib.sha256(_raw).hexdigest() != "217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d":
    print("CANNOT COMPUTE: main's census with SHA-256 217e996c... is not in the working tree"); sys.exit(1)
DATA = [{"name": r["name"], "gens": r["generators"], "rels": r["relators"]} for r in json.loads(_raw)["manifolds"]]
MINE = json.loads((pathlib.Path(__file__).resolve().parent / "sm2_Q0023_census.json").read_text())["manifolds"]
same_as_mine = [m["name"] for m in MINE] == [d["name"] for d in DATA] and all(m["gens"] == d["gens"] and m["rels"] == d["rels"] for m, d in zip(MINE, DATA))
if CONTROL:
    for m in DATA: m["rels"] = [r[:-1] for r in m["rels"]]

def table(elems, mul, ident):
    idx = {e: i for i, e in enumerate(elems)}
    n = len(elems)
    T = np.array([[idx[mul(a, b)] for b in elems] for a in elems], dtype=np.int16)
    e = idx[ident]
    inv = np.array([int(np.where(T[i] == e)[0][0]) for i in range(n)], dtype=np.int16)
    return T, inv, e

def sl2(p):
    els = [((a, b), (c, d)) for a, b, c, d in itertools.product(range(p), repeat=4) if (a * d - b * c) % p == 1]
    mul = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) % p for j in range(2)) for i in range(2))
    return table(els, mul, ((1, 0), (0, 1)))

def quat_2O():
    # a coordinate is (p, q) for p + q sqrt 2; a quaternion is four coordinates
    def cm(x, y): return (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])
    def ca(*xs): return (sum(x[0] for x in xs), sum(x[1] for x in xs))
    def cn(x): return (-x[0], -x[1])
    def qm(a, b):
        a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
        return (ca(cm(a0, b0), cn(cm(a1, b1)), cn(cm(a2, b2)), cn(cm(a3, b3))),
                ca(cm(a0, b1), cm(a1, b0), cm(a2, b3), cn(cm(a3, b2))),
                ca(cm(a0, b2), cn(cm(a1, b3)), cm(a2, b0), cm(a3, b1)),
                ca(cm(a0, b3), cm(a1, b2), cn(cm(a2, b1)), cm(a3, b0)))
    z, o, h, r = (Fr(0), Fr(0)), (Fr(1), Fr(0)), (Fr(1, 2), Fr(0)), (Fr(0), Fr(1, 2))
    gens = [(z, o, z, z), (h, h, h, h), (r, r, z, z)]          # i, (1+i+j+k)/2, (1+i)/sqrt 2
    one = (o, z, z, z)
    S = {one}; fr = [one]
    while fr:
        nx = []
        for a in fr:
            for g in gens:
                b = qm(a, g)
                if b not in S: S.add(b); nx.append(b)
        fr = nx
    return table(sorted(S), qm, one)

GROUPS = {"2T": sl2(3), "2O": quat_2O(), "2I": sl2(5)}
AUT = {"2T": 24, "2O": 48, "2I": 120}
for k, (T, inv, e) in GROUPS.items():
    print("   %s: order %d" % (k, len(T)))
assert [len(GROUPS[k][0]) for k in ("2T", "2O", "2I")] == [24, 48, 120]

def classes(T, inv):
    n = len(T); seen = set(); reps = []
    for x in range(n):
        if x in seen: continue
        cl = {int(T[T[inv[g], x], g]) for g in range(n)}
        seen |= cl; reps.append((x, len(cl)))
    return reps
CLS = {k: classes(GROUPS[k][0], GROUPS[k][1]) for k in GROUPS}

def generated(T, gens):
    S = {0}; S = set(); 
    e = None
    S = {int(g) for g in gens}; fr = list(S)
    while fr:
        nx = []
        for a in fr:
            for g in gens:
                b = int(T[a, g])
                if b not in S: S.add(b); nx.append(b)
        fr = nx
    return len(S)

def surjections(G, gens, rels):
    T, inv, e = GROUPS[G]; n = len(T); g = len(gens)
    total = 0
    for rep, size in CLS[G]:
        grids = np.meshgrid(*([np.arange(n)] * (g - 1)), indexing="ij") if g > 1 else []
        imgs = [np.full(n ** (g - 1), rep, dtype=np.int64)] + [x.ravel().astype(np.int64) for x in grids]
        ok = np.ones(len(imgs[0]), dtype=bool)
        for w in rels:
            cur = np.full(len(imgs[0]), e, dtype=np.int64)
            for c in w:
                k = ord(c.lower()) - ord("a")
                im = imgs[k] if c.islower() else inv[imgs[k]].astype(np.int64)
                cur = T[cur, im].astype(np.int64)
            ok &= cur == e
        for t in np.where(ok)[0]:
            if generated(T, [int(im[t]) for im in imgs]) == n: total += size
    assert total % AUT[G] == 0, (G, total)
    return total // AUT[G]

res = {}
for m in DATA:
    res[m["name"]] = {G: surjections(G, m["gens"], m["rels"]) for G in GROUPS}
names = [m["name"] for m in DATA]
two = [m["name"] for m in DATA if len(m["gens"]) == 2]
c2T = sum(1 for n in names if res[n]["2T"] > 0); c2Teq2 = sum(1 for n in names if res[n]["2T"] == 2)
c2O = sum(1 for n in names if res[n]["2O"] > 0); c2I = sum(1 for n in names if res[n]["2I"] > 0)
first400 = sum(1 for n in two[:400] if res[n]["2T"] > 0)
print("   census: %d manifolds (%d two-generator); m004 classes (2T, 2O, 2I) = %s"
      % (len(DATA), len(two), tuple(res["m004"][G] for G in ("2T", "2O", "2I"))))
try:
    _b993 = open("frontier/B993_cornerstone_verified/verification/sl23_baserate.json", "rb").read()
except OSError:
    _b993 = b""
b993_ok_hash = hashlib.sha256(_b993).hexdigest().startswith("82a547f515fee47c")
rows = json.loads(_b993)["rows"] if b993_ok_hash else []
b_match = sum(1 for r in rows if r["name"] in res and res[r["name"]]["2T"] == r["classes"])
b_mism = [(r["name"], r["classes"], res.get(r["name"], {}).get("2T")) for r in rows if r["name"] not in res or res[r["name"]]["2T"] != r["classes"]]
b_gens = {g: sum(1 for r in rows if r["gens"] == g) for g in (2, 3)}
b_any = sum(1 for r in rows if r["classes"] > 0)
print("DECISIVE: main's census equals my own SnapPy 3.3.2 extraction for Q0023 (names, generators, relators): %s; B993's %d controls (its record, hash checked): 2T classes equal mine per object on %d, mismatches %s; those 400 are %d two-generator and %d three-generator, %d with a surjection (%.2f %%)"
      % (same_as_mine, len(rows), b_match, b_mism[:5], b_gens[2], b_gens[3], b_any, 100.0 * b_any / max(1, len(rows))))
print("DECISIVE: onto 2T %d/%d, with exactly 2 classes %d, onto 2O %d, onto 2I %d; m004 (2T, 2O, 2I) = %s"
      % (c2T, len(DATA), c2Teq2, c2O, c2I, tuple(res["m004"][G] for G in ("2T", "2O", "2I"))))
print("   the first 400 two-generator manifolds: onto 2T %d (%.1f %%; B993's rate as the card quotes it, 37.2 %%)"
      % (first400, 100 * first400 / 400))
# the plants
def rank_mod(Mx, p):
    M = [[x % p for x in row] for row in Mx]; r = 0
    for c in range(len(M[0]) if M else 0):
        piv = next((i for i in range(r, len(M)) if M[i][c]), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]; iv = pow(M[r][c], -1, p)
        M[r] = [x * iv % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]: M[i] = [(a - M[i][c] * b) % p for a, b in zip(M[i], M[r])]
        r += 1
    return r
z3_ok, z2_hold = 0, 0
for m in DATA:
    g = len(m["gens"])
    E = [[sum(1 if c == chr(97 + k) else -1 if c == chr(65 + k) else 0 for c in w) for k in range(g)] for w in m["rels"]]
    d = g - rank_mod(E, 3)
    brute = sum(1 for a in itertools.product(range(3), repeat=g) if all(sum(x * y for x, y in zip(row, a)) % 3 == 0 for row in E)) - 1
    z3_ok += brute == 3 ** d - 1 and brute > 0
    if g == 2 and g - rank_mod(E, 2) >= 3: z2_hold += 1
print("DECISIVE: plants: pi_1 ->> Z/3 with count 3^d - 1 on %d/%d; (Z/2)^3 on %d of %d two-generator presentations"
      % (z3_ok, len(DATA), z2_hold, len(two)))
# the post-E_6 steps
sols = sorted({(Fr(a, 3), Fr(b, 2), Fr(x, 36)) for a in range(3) for b in range(2) for x in range(36)
               if (Fr(a, 3) + 2 * Fr(x, 36)).denominator == 1 and (Fr(b, 2) - 3 * Fr(x, 36)).denominator == 1})
def order(s):
    k = 1
    while not all((k * c).denominator == 1 for c in s): k += 1
    return k
orders = sorted(order(s) for s in sols)
X = sp.Matrix(5, 5, sp.symbols("x0:25"))
gell = [sp.zeros(5, 5) for _ in range(8)]
pairs = [(0, 1), (0, 2), (1, 2)]
k = 0
for (i, j) in pairs:
    gell[k][i, j] = gell[k][j, i] = 1; k += 1
    gell[k][i, j] = -sp.I; gell[k][j, i] = sp.I; k += 1
gell[6][0, 0], gell[6][1, 1] = 1, -1
gell[7][0, 0], gell[7][1, 1], gell[7][2, 2] = 1, 1, -2
pa = [sp.zeros(5, 5) for _ in range(3)]
pa[0][3, 4] = pa[0][4, 3] = 1; pa[1][3, 4] = -sp.I; pa[1][4, 3] = sp.I; pa[2][3, 3], pa[2][4, 4] = 1, -1
eqs = []
for A in gell + pa:
    eqs += list(X * A - A * X)
eqs.append(X.trace())
sol = sp.linsolve(eqs, list(X))
free = set().union(*[e.free_symbols for e in list(sol)[0]])
Xs = sp.Matrix(5, 5, list(list(sol)[0]))
basis = Xs.subs({f: 1 for f in free}) if len(free) == 1 else None
diag_ok = basis is not None and basis.is_diagonal() and list(basis.diagonal() / basis[0, 0] * 2) == [2, 2, 2, -3, -3]
T3 = sp.diag(0, 0, 0, sp.Rational(1, 2), -sp.Rational(1, 2)); Y = -sp.Rational(1, 6) * sp.diag(2, 2, 2, -3, -3)
ratio = (T3 * T3).trace() / ((T3 + Y) * (T3 + Y)).trace()
print("DECISIVE: post-E_6: kernel of order %d with element orders %s; traceless commutant of dimension %d, diag(2,2,2,-3,-3): %s; "
      "Tr(T_3^2)/Tr(Q^2) = %s" % (len(sols), orders, len(free), diag_ok, ratio))
ok = b993_ok_hash and len(rows) == 400 and b_match == 400 and (len(DATA), len(two), c2T, c2Teq2, c2O, c2I, tuple(res["m004"][G] for G in ("2T", "2O", "2I"))) == \
     (1199, 1041, 384, 304, 362, 609, (2, 0, 0)) and z3_ok == 1199 and z2_hold == 0 and orders == [1, 2, 3, 3, 6, 6] \
     and len(free) == 1 and diag_ok and ratio == sp.Rational(3, 8)
print("RESULT: the card's claim %s" % ("holds" if ok else "does not come out"))
sys.exit(0 if ok else 1)
