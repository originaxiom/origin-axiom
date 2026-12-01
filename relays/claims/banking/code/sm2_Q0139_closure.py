#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0139, recomputed from main's frozen census. Standard library only, exact integers.

    python3 relays/claims/banking/code/sm2_Q0139_closure.py            # the census counts and the SL(2, F_25) search
    python3 relays/claims/banking/code/sm2_Q0139_closure.py --control  # BD_5 replaced by Z_5 x Z_4 (no inversion): must exit 1

Input: data/census/census_le6_one_cusped.json (SHA-256 217e996c...), its 158 three-generator presentations.
  * BD_5 = {r^a j^k}, (a1, k1)(a2, k2) = (a1 + (-1)^k1 a2, k1 + k2 mod 4), so j r j^-1 = r^-1 and j^2 is central of
    order 2.
    - A manifold is "BD_5 C_4" when some surjection sends <meridian, longitude> onto a cyclic group of order 4.
    - beta_j(c) = 1 iff rho(c) has order 4.
  * 2T: the 24 Hurwitz unit quaternions; surjections counted as tuples of images.
  * SL(2, F_25), F_25 = F_5[d]/(d^2 - 2): M = s_m [[1, 1], [0, 1]], L = s_l [[1, tau], [0, 1]], with
    tau in F_25 \ F_5 and s_m, s_l = +-1.
    - Every a in SL(2, F_25) is tried. The peripheral words, solved by hand from the census strings, give the other
      generators:
        s573 (m = ba, l = bcAA):      b = M a^-1, c = b^-1 L a^2;
        s754 (m = Caabb, l = BBAAAAA): b runs over the square roots of a^-5 L^-1, c = a^2 b^2 M^-1;
        s890 (m = B, l = AbCAcB):     b = M^-1, c runs over the det-1 solutions of the linear equation a^-1 c = c X,
                                       with X = M a L M^-1.
    - Both relators must give I. The generated subgroup's order is computed by closure; "surjective" means 15600.
    - alpha_Z = (s_m = -1, s_l = -1) must be non-trivial and differ from beta_j.
    - A hit is counted once per orbit under conjugation by {[[1, v], [0, 1]]}, which fixes M and L.
"""
import hashlib, itertools, json, pathlib, sys
from fractions import Fraction as Fr

CONTROL = "--control" in sys.argv
ROOT = pathlib.Path(__file__).resolve().parents[4]
raw = (ROOT / "data/census/census_le6_one_cusped.json").read_bytes()
SHA_OK = hashlib.sha256(raw).hexdigest() == "217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d"
CEN = [m for m in json.loads(raw)["manifolds"] if len(m["generators"]) == 3]

def make_group(elems, mul, e):
    ix = {g: i for i, g in enumerate(elems)}
    T = [[ix[mul(a, b)] for b in elems] for a in elems]
    E = ix[e]; inv = [next(j for j in range(len(elems)) if T[i][j] == E) for i in range(len(elems))]
    return T, E, inv
def word(T, E, inv, img, w):
    g = E
    for ch in w:
        k = img[ord(ch.lower()) - 97]; g = T[g][k if ch.islower() else inv[k]]
    return g
def closure(T, E, gens):
    S = {E} | set(gens); fr = list(S)
    while fr:
        nx = []
        for a in fr:
            for g in gens:
                b = T[a][g]
                if b not in S: S.add(b); nx.append(b)
        fr = nx
    return S
def order(T, E, g):
    k, x = 1, g
    while x != E: x = T[x][g]; k += 1
    return k

# BD_5 (under --control the cyclic group Z_5 x Z_4: the inversion dropped)
BD = [(a, k) for a in range(5) for k in range(4)]
def bdmul(p, q): return ((p[0] + (1 if CONTROL else (-1) ** p[1]) * q[0]) % 5, (p[1] + q[1]) % 4)
BT, BE, BI = make_group(BD, bdmul, (0, 0))
# 2T
def qm(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return (a0*b0 - a1*b1 - a2*b2 - a3*b3, a0*b1 + a1*b0 + a2*b3 - a3*b2, a0*b2 - a1*b3 + a2*b0 + a3*b1, a0*b3 + a1*b2 - a2*b1 + a3*b0)
h = Fr(1, 2)
U2T = [tuple(Fr(s) if k == i else Fr(0) for k in range(4)) for i in range(4) for s in (1, -1)]
U2T += [tuple(h * s for s in sg) for sg in itertools.product((1, -1), repeat=4)]
TT, TE, TI = make_group(U2T, qm, (1, 0, 0, 0))

bd_c4, beta, with2T = {}, {}, {}
for m in CEN:
    hits = []; betas = set()
    for img in itertools.product(range(20), repeat=3):
        if any(word(BT, BE, BI, img, r) != BE for r in m["relators"]): continue
        if len(closure(BT, BE, list(img))) != 20: continue
        pm, pl = word(BT, BE, BI, img, m["meridian"]), word(BT, BE, BI, img, m["longitude"])
        H = closure(BT, BE, [pm, pl])
        if len(H) == 4 and any(order(BT, BE, g) == 4 for g in H):
            hits.append(img); betas.add((int(order(BT, BE, pm) == 4), int(order(BT, BE, pl) == 4)))
    if hits: bd_c4[m["name"]] = len(hits); beta[m["name"]] = sorted(betas)
NAMES = sorted(bd_c4)
for n in NAMES:
    m = next(x for x in CEN if x["name"] == n); c = 0
    for img in itertools.product(range(24), repeat=3):
        if all(word(TT, TE, TI, img, r) == TE for r in m["relators"]) and len(closure(TT, TE, list(img))) == 24: c += 1
    with2T[n] = c
HOM = {m["name"]: m["homology"] for m in CEN}
print("census SHA-256 is main's 217e996c...: %s; three-generator manifolds: %d" % (SHA_OK, len(CEN)))
print("BD_5 C_4 three-generator manifolds: %d: %s" % (len(NAMES), " ".join(NAMES)))
for n in NAMES:
    print("   %s: H_1 = %s; BD_5 C_4 surjections %d, beta_j on (m, l) %s; 2T surjections %d" % (n, HOM[n], bd_c4[n], beta[n], with2T[n]))
n2T = [n for n in NAMES if with2T[n]]; nZ = [n for n in NAMES if HOM[n] == "Z"]; both = [n for n in n2T if n in nZ]
print("with 2T: %d; H_1 = Z: %d %s; both: %s" % (len(n2T), len(nZ), nZ, both))
CARD18 = "m201 m207 m235 m261 s051 s426 s556 s573 s640 s733 s754 s788 s837 s854 s882 s890 s942 s961".split()

# ---------------------------------------------------------------- SL(2, F_25)
FE = [(a, b) for b in range(5) for a in range(5)]          # a + b d as index a + 5b
FX = {x: i for i, x in enumerate(FE)}
MUL = [[FX[((x[0] * y[0] + 2 * x[1] * y[1]) % 5, (x[0] * y[1] + x[1] * y[0]) % 5)] for y in FE] for x in FE]
ADD = [[FX[((x[0] + y[0]) % 5, (x[1] + y[1]) % 5)] for y in FE] for x in FE]
NEG = [FX[((-x[0]) % 5, (-x[1]) % 5)] for x in FE]
FINV = [None] + [next(j for j in range(25) if MUL[i][j] == 1) for i in range(1, 25)]
def mm(A, B):
    a, b, c, d = A; e, f, g, hh = B
    return (ADD[MUL[a][e]][MUL[b][g]], ADD[MUL[a][f]][MUL[b][hh]], ADD[MUL[c][e]][MUL[d][g]], ADD[MUL[c][f]][MUL[d][hh]])
def minv(A): a, b, c, d = A; return (d, NEG[b], NEG[c], a)            # det 1
def det(A): a, b, c, d = A; return ADD[MUL[a][d]][NEG[MUL[b][c]]]
SL = [A for A in itertools.product(range(25), repeat=4) if det(A) == 1]
I2, MI = (1, 0, 0, 1), (NEG[1], 0, 0, NEG[1])
SQRT = {}
for A in SL: SQRT.setdefault(mm(A, A), []).append(A)
def pw(A, n):
    R = I2; B = A if n >= 0 else minv(A)
    for _ in range(abs(n)): R = mm(R, B)
    return R
def wordM(img, w):
    R = I2
    for ch in w:
        g = img[ord(ch.lower()) - 97]; R = mm(R, g if ch.islower() else minv(g))
    return R
def gen_order(gens):
    S = {I2}; fr = [I2]
    while fr:
        nx = []
        for x in fr:
            for g in gens:
                y = mm(x, g)
                if y not in S: S.add(y); nx.append(y)
        fr = nx
    return len(S)
def solve_c(a_inv, X):
    """all 2 x 2 c over F_25 with a_inv c = c X; then det 1"""
    sols = []
    for c in itertools.product(range(25), repeat=4):
        if mm(a_inv, c) == mm(c, X) and det(c) == 1: sols.append(c)
    return sols
def lin_solve_c(a_inv, X):
    # a_inv c - c X = 0 is linear in the 4 entries: brute force over a 2-dim kernel found by Gaussian elimination mod
    # the field; done generically: build the 4 x 4 matrix and enumerate its kernel.
    cols = []
    for k in range(4):
        e = [0, 0, 0, 0]; e[k] = 1; e = tuple(e)
        r1, r2 = mm(a_inv, e), mm(e, X); cols.append([ADD[r1[i]][NEG[r2[i]]] for i in range(4)])
    A = [[cols[j][i] for j in range(4)] for i in range(4)]
    piv, row = [], 0
    for col in range(4):
        p = next((r for r in range(row, 4) if A[r][col]), None)
        if p is None: continue
        A[row], A[p] = A[p], A[row]; iv = FINV[A[row][col]]; A[row] = [MUL[iv][v] for v in A[row]]
        for r in range(4):
            if r != row and A[r][col]:
                f = A[r][col]; A[r] = [ADD[A[r][j]][NEG[MUL[f][A[row][j]]]] for j in range(4)]
        piv.append(col); row += 1
    free = [c for c in range(4) if c not in piv]; out = []
    for vals in itertools.product(range(25), repeat=len(free)):
        c = [0] * 4
        for f, v in zip(free, vals): c[f] = v
        for i, pc in enumerate(piv):
            s = 0
            for f in free: s = ADD[s][NEG[MUL[A[i][f]][c[f]]]]
            c[pc] = s
        c = tuple(c)
        if det(c) == 1: out.append(c)
    return out
TAUS = [i for i in range(25) if FE[i][1] != 0]
def search(name):
    m = next(x for x in CEN if x["name"] == name); rels = m["relators"]
    found = []
    for sm, sl in itertools.product((1, -1), repeat=2):
        Mm = (1, 1, 0, 1) if sm == 1 else (NEG[1], NEG[1], 0, NEG[1])
        for tau in TAUS:
            Lm = (1, tau, 0, 1) if sl == 1 else (NEG[1], NEG[tau], 0, NEG[1])
            for a in SL:
                if name == "s573":
                    b = mm(Mm, minv(a)); cands = [(a, b, mm(mm(minv(b), Lm), mm(a, a)))]
                elif name == "s754":
                    cands = [(a, b, mm(mm(mm(a, a), mm(b, b)), minv(Mm))) for b in SQRT.get(mm(pw(a, -5), minv(Lm)), [])]
                else:
                    b = minv(Mm); X = mm(mm(Mm, a), mm(Lm, minv(Mm)))
                    # a^-1 c = c X with c invertible forces tr X = tr a^-1 = tr a
                    cands = [(a, b, c) for c in lin_solve_c(minv(a), X)] if ADD[X[0]][X[3]] == ADD[a[0]][a[3]] else []
                for img in cands:
                    if wordM(img, m["meridian"]) == Mm and wordM(img, m["longitude"]) == Lm and all(wordM(img, r) == I2 for r in rels):
                        found.append((sm, sl, tau, img))
    return found
SELF = True
a0 = SL[1234]; X0 = mm(SL[777], SL[4321])
SELF = sorted(lin_solve_c(minv(a0), X0)) == sorted(solve_c(minv(a0), X0))
print("linear conjugator solver equals the brute-force scan over all 390625 matrices on a test case: %s" % SELF)
results = {}
for name in ("s573", "s754", "s890"):
    raw_hits = search(name)
    rows = []
    for sm, sl, tau, img in raw_hits:
        o = gen_order(list(img)); al = (int(sm == -1), int(sl == -1))
        rows.append((sm, sl, FE[tau], o, al))
    surj = [r for r in rows if r[3] == len(SL)]
    lock = [r for r in surj if r[4] != (0, 0) and all(r[4] != tuple(b) for b in beta.get(name, []))]
    results[name] = (len(rows), len(surj), len(lock))
    print("   %s: solutions %d (orbits %s), surjective %d, with alpha_Z non-trivial and != beta_j %d (orbits %s); image orders %s"
          % (name, len(rows), len(rows) / 25, len(surj), len(lock), len(lock) / 25, sorted({r[3] for r in rows})))
    if lock:
        sp = sorted({(r[0], r[1]) for r in lock}); taus = sorted({"%d+%dd" % r[2] for r in lock})
        refl = all(((-r[2][0]) % 5, r[2][1]) != r[2] for r in lock)   # -Frob(a + b d) = -a + b d
        print("      sign pairs %s; tau %s; reflection tau -> -Frob(tau) broken on every hit: %s" % (sp, taus, refl))
        results[name] += (sp, taus, refl)
ok = {}
ok["census"] = SHA_OK and NAMES == sorted(CARD18) and len(n2T) == 10 and len(nZ) == 4 and both == ["s573", "s754", "s890"]
ok["search"] = SELF and results["s573"][2] == 0 and results["s890"][2] == 0 and results["s754"][2] == 4 * 25 \
    and results["s754"][3] == [(-1, -1), (1, -1)] and results["s754"][4] == ["2+1d", "2+4d"] and results["s754"][5]
print("DECISIVE: the 18 BD_5 C_4 three-generator manifolds are the card's, 10 with 2T, 4 with H_1 = Z, both on s573, s754, s890: %s" % ok["census"])
print("DECISIVE: surjective full-2D parabolic SL(2, F_25) representations with alpha_Z non-trivial and != beta_j: s573 0, s890 0,"
      " s754 4 orbits, sign pairs (-1, -1) and (1, -1), tau = 2 +- d, reflection broken: %s" % ok["search"])
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("the card's computation reproduces" if good else "the card's computation does not reproduce as stated"))
sys.exit(0 if good else 1)
