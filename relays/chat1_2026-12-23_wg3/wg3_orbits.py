"""Card W-G3: the characters' orbits on the 140 level-four bundles and the walls at the cusp. Exact: characters modulo a prime.
Usage: python3 wg3_orbits.py <main's frontier folder> [plant]. Reads only B2041's level4.py (its numbering) and level4.json (its list of waves)."""
import sys, glob, json, os, itertools, random
from fractions import Fraction as Fr
import numpy as np, flint
sys.dont_write_bytecode = True
FRONT = sys.argv[1]; PLANT = len(sys.argv) > 2 and sys.argv[2] == "plant"
LONG = "BabAAbaB" if not PLANT else "BabAAbBa"      # the plant: the last two letters exchanged
bad = []
def ck(name, ok):
    print(("ok    " if ok else "FAILS ") + name, flush=True)
    if not ok: bad.append(name)

# --- the knot's group over Z[w], w^2 = -1 - w, and modulo 4
def rm(x, y, m): r = (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0]-x[1]*y[1]); return (r[0] % m, r[1] % m) if m else r
def ra(x, y, m): r = (x[0]+y[0], x[1]+y[1]); return (r[0] % m, r[1] % m) if m else r
def mm(g, h, m): return tuple(ra(rm(g[i], h[j], m), rm(g[i+1], h[j+2], m), m) for i in (0, 2) for j in (0, 1))
def gens(m):
    r = lambda x: (x[0] % m, x[1] % m) if m else x; o, e, n, w, nw = (0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)
    return {k: tuple(r(x) for x in v) for k, v in {"a": (e, e, o, e), "A": (e, n, o, e), "b": (e, o, nw, e), "B": (e, o, w, e)}.items()}
def word(w, G, mul, one):
    r = one
    for c in w: r = mul(r, G[c])
    return r
I0 = ((1, 0), (0, 0), (0, 0), (1, 0)); G0 = gens(0); mul0 = lambda g, h: mm(g, h, 0)
rel = None
for w in ("".join(p) for n in (2, 4) for p in itertools.product("abAB", repeat=n)):
    W = word(w, G0, mul0, I0)
    if mul0(G0["a"], W) == mul0(W, G0["b"]): rel = w; break
print("the relation found over Z[w]: a W = W b with W =", rel)
L0 = word(LONG, G0, mul0, I0); print("the longitude over Z[w], entries (p, q) for p + q w:", L0)
if not PLANT: ck("the longitude is minus a translation by +-(4w + 2)", L0[0] == (-1, 0) and L0[3] == (-1, 0) and L0[2] == (0, 0) and L0[1] in ((2, 4), (-2, -4)))

def closure(gs, mul, one):
    L = [one]; S = {one: 0}; i = 0
    while i < len(L):
        for g in gs:
            k = mul(L[i], g)
            if k not in S: S[k] = len(L); L.append(k)
        i += 1
    return L, S
G4 = gens(4); I4 = I0; mul4 = lambda g, h: mm(g, h, 4); EL, IX = closure((G4["a"], G4["b"]), mul4, I4); N = len(EL)
print("order of G4:", N); ck("E1: |G4| = 320", N == 320)
L4 = word(LONG, G4, mul4, I4); minus = tuple(((-x[0]) % 4, (-x[1]) % 4) for x in I4); a2 = mul4(G4["a"], G4["a"])
ck("E4: L commutes with a in G4", mul4(L4, G4["a"]) == mul4(G4["a"], L4)); ck("E4: L = -a^2 in G4", L4 == mul4(minus, a2)); ck("-1 is in G4", minus in IX)

# --- 2T as Hurwitz units, doubled coordinates
def qm(p, q):
    a, b, c, d = p; e, f, g, h = q
    return tuple(x//2 for x in (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g, a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e))
one = (2, 0, 0, 0); inv = lambda q: (q[0], -q[1], -q[2], -q[3]); units = [q for q in itertools.product((-1, 1), repeat=4) if q[0] == -1]
pairs = []
for p, q in itertools.product(units, repeat=2):
    Q = {"a": p, "b": q, "A": inv(p), "B": inv(q)}; w = word(rel, Q, qm, one)
    if p != q and qm(p, w) == qm(w, q): pairs.append(Q)
print("pairs of different order-3 units with the relation:", len(pairs)); T2 = pairs[0]; TE, _ = closure((T2["a"], T2["b"]), qm, one)
ck("each such pair generates a group of order 24", all(len(closure((Q["a"], Q["b"]), qm, one)[0]) == 24 for Q in pairs))
LT = {word(LONG, Q, qm, one) for Q in pairs}; ck("E4: L = -1 in 2T for every such pair", LT == {(-2, 0, 0, 0)})
pm = lambda x, y: (mul4(x[0], y[0]), qm(x[1], y[1])); PR, _ = closure(((G4["a"], T2["a"]), (G4["b"], T2["b"])), pm, (I4, one))
print("order of the image in G4 x 2T:", len(PR)); ck("E1: the image is the whole product, 7680", len(PR) == 7680 == N*24)

# --- classes and characters of G4 modulo a prime (Dixon)
inv4 = {}
for g in EL:
    for h in (tuple(((s*x[0]) % 4, (s*x[1]) % 4) for s, x in zip((1, -1, -1, 1), (g[3], g[1], g[2], g[0]))),): inv4[g] = h
assert all(mul4(g, inv4[g]) == I4 for g in EL)
cls = {}; C = []
for g in EL:
    if g in cls: continue
    orb = {g}; st = [g]
    while st:
        x = st.pop()
        for s in ("a", "b"):
            y = mul4(mul4(G4[s], x), inv4[G4[s]])
            if y not in orb: orb.add(y); st.append(y)
    for x in orb: cls[x] = len(C)
    C.append(sorted(orb))
r = len(C)
def order(g):
    n = 1; x = g
    while x != I4: x = mul4(x, g); n += 1
    return n
exp = int(np.lcm.reduce([order(c[0]) for c in C])); print("classes:", r, "| exponent:", exp)
P = next(p for p in itertools.count(10**6//(12*exp)*(12*exp)+1, 12*exp) if flint.fmpz(p).is_prime()); random.seed(20261223)
M = flint.nmod_mat(r, r, P); co = [random.randrange(1, P) for _ in C]; tab = [[0]*r for _ in range(r)]
for k in range(r):
    z = C[k][0]
    for j in range(r):
        for x in C[j]: i = cls[mul4(inv4[x], z)]; tab[i][k] = (tab[i][k]+co[j]) % P           # x y = z, x in C_j, y in C_i
M = flint.nmod_mat(r, r, [v for row in tab for v in row], P)                                   # sum_k M[i][k] w(k) = eigenvalue * w(i), w(k) = |C_k| chi_k / d
roots = [(-f.coeffs()[0]).__int__() % P for f, m in M.charpoly().factor()[1] if f.degree() == 1 and m == 1]; ck("the class sums separate all characters", len(roots) == r)
idn = cls[I4]; CH = []
for e in roots:
    K = flint.nmod_mat(r, r, [int(M[i, j])-(e if i == j else 0) for i in range(r) for j in range(r)], P).transpose()
    # left eigenvectors: sum_i v(i) M[i][k] = e v(k); the class function chi satisfies it up to the class sizes; tested below
    X, nul = K.nullspace(); v = [int(X[i, 0]) for i in range(r)]; s = pow(v[idn], -1, P) if v[idn] else 0
    CH.append([x*s % P for x in v])
def norm(v):                                                                                    # v = chi/d on classes, if it is a class function of that kind
    s = sum(len(C[i])*v[i]*v[cls[inv4[C[i][0]]]] for i in range(r)) % P; d2 = N*pow(s, -1, P) % P
    return next((d for d in range(1, 18) if d*d == d2), None)
ds = [norm(v) for v in CH]; ck("every character has a whole degree and the squares sum to 320", None not in ds and sum(d*d for d in ds) == N)
CH = [[d*x % P for x in v] for d, v in zip(ds, CH)]
ck("the characters are orthonormal", all(sum(len(C[i])*u[i]*v[cls[inv4[C[i][0]]]] for i in range(r))*pow(N, -1, P) % P == (u is v) for u in CH for v in CH))
print("dimensions:", {d: ds.count(d) for d in sorted(set(ds))}); ck("E1: dimensions 1 (four), 2 (four), 5 (twelve)", sorted(ds) == [1]*4+[2]*4+[5]*12)
g0 = next(x for x in range(2, P) if all(pow(x, (P-1)//q, P) != 1 for q in {int(f) for f, _ in flint.fmpz(P-1).factor()})); zeta = pow(g0, (P-1)//exp, P)
def value(v, g):                                                                                # the complex value, from the counted eigenvalues of g
    o = order(g); z = pow(zeta, exp//o, P); pw = [I4]
    for _ in range(o-1): pw.append(mul4(pw[-1], g))
    ms = [sum(v[cls[pw[j]]]*pow(z, -j*k, P) for j in range(o))*pow(o, -1, P) % P for k in range(o)]; assert sum(ms) == v[idn] and max(ms) <= v[idn]
    return sum(m*np.exp(2j*np.pi*k/o) for k, m in enumerate(ms)), ms

# --- the numbering of level4.py
sys.path.insert(0, glob.glob(os.path.join(FRONT, "B2041_*", "verification"))[0]); import level4 as V
n, irr = V.irreps(); assert n == N; D2 = {}
ab = {}                                                                                         # a word for one element of each class
st = [(I4, "")]; seen = {I4}
while st:
    nx = []
    for g, w in st:
        ab.setdefault(cls[g], (g, w))
        for s in "ab":
            h = mul4(g, G4[s])
            if h not in seen: seen.add(h); nx.append((h, w+s))
    st = nx
vals = [[value(v, ab[i][0])[0] for i in range(r)] for v in CH]; num = {}
for k, (E, s) in enumerate(irr):
    tr = [np.trace(word(ab[i][1], E, lambda x, y: x@y, np.eye(len(E["a"])))) for i in range(r)]; d = [max(abs(x-y) for x, y in zip(tr, w)) for w in vals]
    num[k] = int(np.argmin(d)); assert sorted(d)[0] < 1e-6 < 1e-2 < sorted(d)[1]
ck("level4.py's 20 matrices match the 20 exact characters one to one", sorted(num.values()) == list(range(r)))
CHI = [CH[num[k]] for k in range(r)]; back = {tuple(v): k for k, v in enumerate(CHI)}

# --- the parts at the cusp: (meridian phase, longitude phase) with multiplicity
def parts4(v):
    a = G4["a"]; pw = [I4]
    while mul4(pw[-1], a) != I4: pw.append(mul4(pw[-1], a))
    o = len(pw); sub = [(i, j) for i in range(o) for j in range(order(L4))]; z = pow(zeta, exp//o, P); oL = order(L4); zL = pow(zeta, exp//oL, P); out = {}
    Lp = [I4]
    for _ in range(oL-1): Lp.append(mul4(Lp[-1], L4))
    for t in range(o):
        for u in range(oL):
            m = sum(v[cls[mul4(pw[i], Lp[j])]]*pow(z, -i*t, P)*pow(zL, -j*u, P) for i, j in sub)*pow(o*oL, -1, P) % P
            if m: out[Fr(t, o), Fr(u, oL)] = m
    assert sum(out.values()) == v[idn]; return out
third = Fr(1, 3); half = Fr(1, 2); FAMP = {"1": [(Fr(0), Fr(0))], "2": [(third, half), (-third, half)], "3": [(Fr(0), Fr(0)), (third, Fr(0)), (-third, Fr(0))]}
FAM = {f+"'"*u: [((t+u*third) % 1, l) for t, l in FAMP[f]] for f in "12" for u in range(3)}; FAM["3"] = [(t % 1, l) for t, l in FAMP["3"]]
E4 = [parts4(v) for v in CHI]
def walls(f, e, x=Fr(0)):
    W = {}
    for (t, l) in FAM[f]:
        for (t4, l4), m in E4[e].items():
            if (l+l4) % 1 == half: w = -(t+t4+x) % 1; W[w] = W.get(w, 0)+m
    return W
# --- the twist by exp(2 pi i k/12) on the meridian: k/12 = u/3 + v/4
one4 = next(k for k in range(r) if CHI[k][idn] == 1 and E4[k].get((Fr(1, 4), Fr(0)), 0) == 1); print("the character of G4 with value i on the meridian is no.", one4)
def tw(k, f, e):
    u, v = k % 3, (-k) % 4; ch = CHI[e]
    for _ in range(v): ch = [x*y % P for x, y in zip(ch, CHI[one4])]
    if f != "3": q = (f.count("'")+u) % 3; f = f[0]+"'"*q
    return f, back[tuple(ch)]
ALL = [(f, e) for e in range(r) for f in FAM]; ck("Check 1: walls of a twist = walls moved by -k/12, 140 bundles x 12 characters", all(walls(*tw(k, *b)) == {(w-Fr(k, 12)) % 1: m for w, m in walls(*b).items()} for b in ALL for k in range(12)))
left = set(ALL); ORB = []
for b in sorted(ALL, key=lambda b: (b[0], CHI[b[1]][idn], b[1])):
    if b in left: o = [tw(k, *b) for k in range(12)]; ORB.append(o); left -= set(o)
size = lambda o: len(set(o)); got = {F: sorted((size(o) for o in ORB if o[0][0][0] == F), reverse=True) for F in "123"}
print("orbits:", len(ORB), "| sizes by family:", got); ck("E2: 18 orbits, sizes as expected", len(ORB) == 18 and got == {"1": [12, 12, 12, 12, 6, 6], "2": [12, 12, 12, 12, 6, 6], "3": [4, 4, 4, 4, 2, 2]})
WAV = {(d["family"], d["irrep"]): d["zero modes"] for d in json.load(open(glob.glob(os.path.join(FRONT, "B2041_*", "verification", "level4.json"))[0])) if d["zero modes"]}
print("B2041's bundles with waves:", WAV)
fm = lambda x: str(x if x <= half else x-1); show = lambda W: "{"+", ".join("%s (x%d)" % (fm(w), W[w]) for w in sorted(W, key=lambda x: x if x <= half else x-1))+"}"
def onfam(name, tri, base):
    o = [tw(k, *base) for k in range(12)]; pos = {b: [k for k in range(12) if o[k] == b] for b in tri}; print(name, "| turns from the base in twelfths:", {b[0]+" x "+str(b[1]): [k if k <= 6 else k-12 for k in v] for b, v in pos.items()}); return pos
print("\n(a) the triples"); T1 = [("2", 0), ("2''", 2), ("2'", 3)]; T5 = [("2", 9), ("2''", 15), ("2'", 18)]
p1, p5 = onfam("triple 1", T1, T1[0]), onfam("triple 5", T5, T5[0]); want = [[0], [11], [1]]
ck("E3: triple 1 sits at 0, -1/12, +1/12 in an orbit of 12", list(p1.values()) == want); ck("E3: triple 5 likewise", list(p5.values()) == want)
print("\n(b) the walls, base bundle of each orbit; members with waves and members between walls")
for o in ORB:
    b = o[0]; W = walls(*b); n = size(o); ws = sorted(W); print("orbit of %-3s x %2d (size %2d, rank %2d): walls %s" % (b[0], b[1], n, int(CHI[b[1]][idn])*int(b[0][0]), show(W)))
    for j, w in enumerate(ws):
        hi = ws[(j+1) % len(ws)]+(1 if j == len(ws)-1 else 0); mem = [k for k in range(n) if any(w < Fr(k, 12)+s < hi for s in (0, 1))]
        print("      arc %6s to %6s, length %5s: %d members strictly inside:" % (fm(w), fm(hi % 1), hi-w, len(mem)), " ".join("%s x %d%s" % (*o[k], " [%d]" % WAV[o[k]] if o[k] in WAV else "") for k in mem))
    onw = [k for k in range(n) if Fr(k, 12) in W]; print("      on a wall:", " ".join("%s x %d%s" % (*o[k], " [%d]" % WAV[o[k]] if o[k] in WAV else "") for k in onw) or "none", "" if ws else "| no walls; waves: "+" ".join("%s x %d [%d]" % (*x, WAV[x]) for x in dict.fromkeys(o) if x in WAV))
print("\nwalls of the eight bundles with waves, from the bundle itself")
for b in WAV: print("  %-3s x %2d: %s" % (*b, show(walls(*b))))
ck("E5: 2 x 0 has exactly the walls +-1/6", set(walls("2", 0)) == {Fr(1, 6), Fr(5, 6)}); w9 = set(walls("2", 9)); ck("E6: 2 x 9 has walls at +-1/6 and none nearer", {Fr(1, 6), Fr(5, 6)} <= w9 and not any(w < Fr(1, 6) or w > Fr(5, 6) for w in w9))
print("\nCheck 2, six bundles by the matrices")
om = np.exp(2j*np.pi/3); H = lambda q: np.array([[q[0]+1j*q[1], q[2]+1j*q[3]], [-q[2]+1j*q[3], q[0]-1j*q[1]]])/2
for f, e in (("2''", 15), ("2", 9), ("2''", 2), ("2'", 3), ("2", 0), ("1", 0)):
    F = {s: np.eye(1) if f[0] == "1" else H(T2[s])*om**f.count("'") for s in "ab"}; E = irr[e][0]; R = {s: np.kron(F[s], E[s]) for s in "ab"}; R["A"], R["B"] = np.linalg.inv(R["a"]), np.linalg.inv(R["b"])
    Lm = word(LONG, R, lambda x, y: x@y, np.eye(len(R["a"]))); Q = np.eye(len(Lm))-Lm; Pj = (np.linalg.matrix_power(np.eye(len(Lm))*1., 1)*0)+0j
    m = 12; Pj = sum(np.linalg.matrix_power(Lm, j)*np.exp(-2j*np.pi*j/2) for j in range(m))/m                                        # the projector on longitude phase 1/2
    c = [np.trace(Pj@sum(np.linalg.matrix_power(R["a"], j)*np.exp(-2j*np.pi*j*t/12) for j in range(12))/12) for t in range(12)]; c = {(-Fr(t, 12)) % 1: int(round(x.real)) for t, x in enumerate(c) if abs(x) > 1e-6}
    ck("%-3s x %2d by the matrices: %s" % (f, e, show(c)), c == walls(f, e))
print("\n%d checks fail%s" % (len(bad), ": "+"; ".join(bad) if bad else "")); sys.exit(1 if bad else 0)
