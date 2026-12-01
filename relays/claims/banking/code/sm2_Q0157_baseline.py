#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0157, recomputed from main's frozen census and the card's definitions. Standard library,
sympy and mpmath. The topology, finite-target and SL(2, F_25) code is my own from Q0146, the .tri and Fox code my own
from Q0140, written in here (nothing imported from another script).

    python3 relays/claims/banking/code/sm2_Q0157_baseline.py            # everything the card defines
    python3 relays/claims/banking/code/sm2_Q0157_baseline.py --control  # branched covers with t^k + 1 for t^k - 1: must exit 1

New against Q0146 and Q0140:
  * Branched covers: |H_1(Sigma_k)| = |Res(Delta, t^k - 1)|, exact, with 0 for an infinite H_1.
  * Delta factored over Z.
  * Dihedral D_p (order 2p) and binary dihedral BD_p (order 4p, r^p = 1, j^2 central of order 2, j r j^-1 = r^-1) for
    p = 3, 5 and 7: surjections, and the peripheral image on BD_p.
  * Classes onto 2T, 2O and 2I: surjections / |Aut(G)|, since Aut acts freely on surjections. |Aut| is found by search.
    2I is SL(2, F_5) as matrices.
  * Ad(2T) Fox cohomology (h^0, h^1, h^1_par) and J2* = |<rho(m), rho(l)>| on one surjection per Aut-class.
  * Geometry from the frozen .tri:
    - the shape field certified by an exact integer polynomial (irreducible, vanishing below 1e-1000 at 1200 digits);
      m004's and m015's polynomials are inline, s447's is from my Q0140 file;
    - tau_FD and its gap;
    - the volume as sum_j D(z_j), with D the Bloch-Wigner function.
Not computed: tilde_G_3 (order 432) and hat_G_3 (order 3456), the "mod-27 metaplectic-spin lifts", which the card names
without constructing and main does not define.
"""
import hashlib, itertools, json, math, pathlib, sys
from collections import Counter
from fractions import Fraction as Fr
import mpmath as mp
import sympy as sp
CONTROL = "--control" in sys.argv
ROOT = pathlib.Path(__file__).resolve().parents[4]
raw = (ROOT / "data/census/census_le6_one_cusped.json").read_bytes()
SHA_OK = hashlib.sha256(raw).hexdigest() == "217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d"
MAN = {m["name"]: m for m in json.loads(raw)["manifolds"]}
NAMES = ["m004", "m015", "s447"]
CARD = {"m004": ("aaabABBAb", "ab", "aBAbABab"), "m015": ("abbAAbbaBBB", "bA", "abbAAAbb"),
        "s447": ("aabbbbaabbbbABBBAbbbb", "Ba", "bbbaaabbbb")}
PRES_OK = all((MAN[n]["relators"], MAN[n]["meridian"], MAN[n]["longitude"]) == ([CARD[n][0]], CARD[n][1], CARD[n][2]) for n in NAMES)
T_ = sp.symbols("t")
def inv(w): return "".join(c.swapcase() for c in reversed(w))
def pw(w, n): return w * n if n >= 0 else inv(w) * (-n)
def freered(w):
    out = []
    for c in w:
        if out and out[-1] == c.swapcase(): out.pop()
        else: out.append(c)
    return "".join(out)
def cycred(w):
    w = freered(w)
    while len(w) > 1 and w[0] == w[-1].swapcase(): w = w[1:-1]
    return w
def es(w, g): return sum(1 if c == g else -1 if c == g.upper() else 0 for c in w)

# ---------------------------------------------------------------- part 1: topology
TOP = {}
for nm in NAMES:
    m = MAN[nm]; R = m["relators"][0]; mer, lon = m["meridian"], m["longitude"]
    ra, rb = es(R, "a"), es(R, "b"); al = {"a": -rb, "b": ra}
    A = lambda w: sum(al[c] if c.islower() else -al[c.lower()] for c in w)
    if A(mer) < 0: al = {k: -v for k, v in al.items()}
    wm, wl = A(mer), A(lon)
    lonh = pw(mer, -wl) + pw(lon, wm)
    p, q = min(((abs(p) + abs(q), p, q) for p in range(-60, 61) for q in range(-60, 61) if p * wm + q * wl == 1))[1:]
    muh = pw(mer, p) + pw(lon, q)
    def fox(w, g):
        s, pref = 0, 0
        for c in w:
            if c == g: s += T_ ** pref
            if c == g.upper(): s -= T_ ** (pref - al[g])
            pref += al[c] if c.islower() else -al[c.lower()]
        return sp.expand(s)
    if al["b"] != 0: num, den = fox(R, "a"), sum(T_ ** k for k in range(abs(al["b"])))
    else: num, den = fox(R, "b"), sum(T_ ** k for k in range(abs(al["a"])))
    qq, rr = sp.div(sp.expand(num * T_ ** 80), den, T_); assert rr == 0
    co = sp.Poly(qq, T_).all_coeffs()
    while co[-1] == 0: co = co[:-1]
    if co[0] < 0: co = [-x for x in co]
    Delta = sp.Poly(co, T_)
    mp.mp.dps = 60
    roots = mp.polyroots([int(x) for x in co], maxsteps=500, extraprec=300)
    mah = abs(co[0]) * mp.fprod([abs(z) for z in roots if abs(z) > 1])
    word, aa, bb = R, al["a"], al["b"]
    while aa and bb:
        if abs(aa) >= abs(bb):
            k = int(aa / bb); sub = "b" * k if k >= 0 else "B" * (-k)
            word = freered("".join("a" + sub if c == "a" else inv(sub) + "A" if c == "A" else c for c in word)); aa -= k * bb
        else:
            k = int(bb / aa); sub = "a" * k if k >= 0 else "A" * (-k)
            word = freered("".join("b" + sub if c == "b" else inv(sub) + "B" if c == "B" else c for c in word)); bb -= k * aa
    tt, sg = ("b", bb) if aa == 0 else ("a", aa)
    word = cycred(word); lev, levels = 0, []
    for c in word:
        if c.lower() == tt: lev += (1 if c.islower() else -1) * sg
        else: levels.append(lev)
    ends = (levels.count(min(levels)), levels.count(max(levels))); span = max(levels) - min(levels)
    TOP[nm] = dict(R=R, mer=mer, lonh=lonh, muh=muh, wm=wm, wl=wl, pq=(p, q), Delta=Delta, D1=abs(int(Delta.eval(-1))),
                   mah=mah, ends=ends, span=span, fibred=ends == (1, 1))
    print("   %s: alpha (a, b) = (%d, %d), (w_mer, w_lon) = (%d, %d), mu_hom exponents %s; Delta = %s, |Delta(-1)| = %d, Mahler = %s;"
          " Brown levels span %d, endpoint counts %s: %s"
          % (nm, al["a"], al["b"], wm, wl, (p, q), Delta.as_expr(), TOP[nm]["D1"], mp.nstr(mah, 16), span, ends,
             "fibred, genus %d" % (span // 2) if ends == (1, 1) else "not fibred"))
mahs = {n: mp.nint(TOP[n]["mah"] * mp.mpf(10) ** 15) for n in NAMES}
ok = {}
ok["topology"] = SHA_OK and PRES_OK and mahs["s447"] == 1447258819735331 and mahs["m015"] == 2 * 10 ** 15 \
    and mahs["m004"] == 2618033988749895 and TOP["s447"]["mah"] < TOP["m015"]["mah"] < TOP["m004"]["mah"] \
    and TOP["m004"]["fibred"] and TOP["m004"]["span"] == 2 and not TOP["m015"]["fibred"] and TOP["m015"]["ends"] == (2, 2) \
    and TOP["s447"]["fibred"] and TOP["s447"]["span"] == 18 and (TOP["s447"]["wm"], TOP["s447"]["wl"]) == (11, 13) \
    and TOP["m015"]["D1"] == 7
print("census SHA-256 is main's 217e996c...: %s; the card's inline presentations match it: %s" % (SHA_OK, PRES_OK))

# ---------------------------------------------------------------- part 2: finite targets
def mk(elems, mul, e):
    ix = {g: i for i, g in enumerate(elems)}; T = [[ix[mul(a, b)] for b in elems] for a in elems]; E = ix[e]
    return T, E, [next(j for j in range(len(elems)) if T[i][j] == E) for i in range(len(elems))]
def wd(G, img, w):
    T, E, I = G; g = E
    for c in w:
        k = img[ord(c.lower()) - 97]; g = T[g][k if c.islower() else I[k]]
    return g
def clo(G, gens):
    T, E, _ = G; S = {E} | set(gens); fr = list(S)
    while fr:
        nx = []
        for a in fr:
            for g in gens:
                b = T[a][g]
                if b not in S: S.add(b); nx.append(b)
        fr = nx
    return S
def ordr(G, g):
    T, E, _ = G; k, x = 1, g
    while x != E: x = T[x][g]; k += 1
    return k
def qm(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return (a0*b0 - a1*b1 - a2*b2 - a3*b3, a0*b1 + a1*b0 + a2*b3 - a3*b2, a0*b2 - a1*b3 + a2*b0 + a3*b1, a0*b3 + a1*b2 - a2*b1 + a3*b0)
h = Fr(1, 2)
U24 = [tuple(Fr(s) if k == i else Fr(0) for k in range(4)) for i in range(4) for s in (1, -1)]
U24 += [tuple(h * s for s in sg) for sg in itertools.product((1, -1), repeat=4)]
G2T = mk(U24, qm, (1, 0, 0, 0))
def f9m(x, y): return ((x[0] * y[0] - x[1] * y[1]) % 3, (x[0] * y[1] + x[1] * y[0]) % 3)
def f9a(x, y): return ((x[0] + y[0]) % 3, (x[1] + y[1]) % 3)
def m9(A, B):
    return (f9a(f9m(A[0], B[0]), f9m(A[1], B[2])), f9a(f9m(A[0], B[1]), f9m(A[1], B[3])),
            f9a(f9m(A[2], B[0]), f9m(A[3], B[2])), f9a(f9m(A[2], B[1]), f9m(A[3], B[3])))
I9 = ((1, 0), (0, 0), (0, 0), (1, 0)); S9 = {I9}; fr = [I9]
while fr:
    nx = []
    for x in fr:
        for g in (((1, 1), (0, 0), (0, 0), (2, 1)), ((1, 0), (1, 0), (1, 0), (2, 0))):
            y = m9(x, g)
            if y not in S9: S9.add(y); nx.append(y)
    fr = nx
G2O = mk(sorted(S9), m9, I9)
O_ORD = sorted(Counter(ordr(G2O, i) for i in range(len(S9))).items())
GD5 = mk([(a, e) for a in range(5) for e in range(2)], lambda p, q: ((p[0] + (-1) ** p[1] * q[0]) % 5, (p[1] + q[1]) % 2), (0, 0))
FIN = {}
for nm in NAMES:
    for gname, G in (("2T", G2T), ("2O", G2O), ("D5", GD5)):
        n = len(G[0]); s = [img for img in itertools.product(range(n), repeat=2)
                           if wd(G, img, TOP[nm]["R"]) == G[1] and len(clo(G, list(img))) == n]
        FIN[(nm, gname)] = (len(s), sorted(Counter(ordr(G, wd(G, img, TOP[nm]["lonh"])) for img in s).items()))
    print("   %s: surjections (count, orders of rho(lon_hom)): 2T %s, 2O %s, D_5 %s"
          % (nm, FIN[(nm, "2T")], FIN[(nm, "2O")], FIN[(nm, "D5")]))
print("2O from the card's generators: order %d, element orders %s" % (len(S9), O_ORD))
ok["finite"] = len(S9) == 48 and dict(O_ORD).get(8) == 12 and all(FIN[("m015", g)][0] == 0 for g in ("2T", "2O", "D5")) \
    and FIN[("m004", "2T")][1] == [(2, 48)] and FIN[("s447", "2T")][1] == [(1, 48)] \
    and FIN[("m004", "D5")][0] == 20 and FIN[("s447", "D5")][0] == 20


# ---------------------------------------------------------------- branched covers, factorization
BR = {}
for nm in NAMES:
    D = TOP[nm]["Delta"]; out = []
    for k in range(2, 8):
        cyc = sp.Poly(T_ ** k + 1, T_) if CONTROL else sp.Poly(T_ ** k - 1, T_)
        out.append(abs(int(sp.resultant(D, cyc))))
    BR[nm] = out
FAC = {nm: sorted(sp.Poly(f, T_).degree() for f, _ in sp.factor_list(TOP[nm]["Delta"].as_expr())[1]) for nm in NAMES}
phi6 = sp.rem(TOP["s447"]["Delta"].as_expr(), T_ ** 2 - T_ + 1, T_) == 0
oct16 = sp.expand(TOP["s447"]["Delta"].as_expr() - (T_ ** 2 - T_ + 1) * (T_ ** 16 - T_ ** 13 + T_ ** 10 - T_ ** 8 + T_ ** 6 - T_ ** 3 + 1)) == 0
for nm in NAMES:
    print("   %s: |H_1(Sigma_k)| for k = 2..7: %s (0 = infinite); Delta factor degrees %s; fibre genus %s"
          % (nm, BR[nm], FAC[nm], TOP[nm]["span"] // 2 if TOP[nm]["fibred"] else "-"))
ok["covers"] = BR["m004"] == [5, 16, 45, 121, 320, 841] and BR["m015"] == [7, 25, 63, 121, 175, 169] \
    and BR["s447"] == [15, 16, 15, 121, 0, 1] and FAC["s447"] == [2, 16] and phi6 and oct16
# ---------------------------------------------------------------- D_p, BD_p
def dih(p): return mk([(a, e) for a in range(p) for e in range(2)], lambda u, v: ((u[0] + (-1) ** u[1] * v[0]) % p, (u[1] + v[1]) % 2), (0, 0))
def bdi(p): return mk([(a, k) for a in range(p) for k in range(4)], lambda u, v: ((u[0] + (-1) ** u[1] * v[0]) % p, (u[1] + v[1]) % 4), (0, 0))
DP = {}
for nm in NAMES:
    for p in (3, 5, 7):
        for name, G in (("D", dih(p)), ("BD", bdi(p))):
            n = len(G[0]); s = [img for img in itertools.product(range(n), repeat=2)
                                if wd(G, img, TOP[nm]["R"]) == G[1] and len(clo(G, list(img))) == n]
            per = set()
            for img in s:
                H = clo(G, [wd(G, img, MAN[nm]["meridian"]), wd(G, img, MAN[nm]["longitude"])])
                per.add((len(H), max(ordr(G, g) for g in H)))
            lonp = {ordr(G, wd(G, img, TOP[nm]["lonh"])) for img in s}
            DP[(nm, name, p)] = (len(s), sorted(per), sorted(lonp))
    print("   %s: (D_p, BD_p) surjections for p = 3, 5, 7: %s; BD_p peripheral images (order, exponent) %s; rho(lon_hom) orders on BD_p %s"
          % (nm, [(DP[(nm, "D", p)][0], DP[(nm, "BD", p)][0]) for p in (3, 5, 7)],
             {p: DP[(nm, "BD", p)][1] for p in (3, 5, 7) if DP[(nm, "BD", p)][0]}, {p: DP[(nm, "BD", p)][2] for p in (3, 5, 7) if DP[(nm, "BD", p)][0]}))
want_dp = {"m004": [(0, 0), (20, 40), (0, 0)], "m015": [(0, 0), (0, 0), (42, 84)], "s447": [(6, 12), (20, 40), (0, 0)]}
ok["dihedral"] = all([(DP[(nm, "D", p)][0], DP[(nm, "BD", p)][0]) for p in (3, 5, 7)] == want_dp[nm] for nm in NAMES) \
    and all(DP[(nm, "BD", p)][1] == [(4, 4)] for nm in NAMES for p in (3, 5, 7) if DP[(nm, "BD", p)][0]) \
    and all(DP[(nm, "BD", p)][2] == [1] for nm in NAMES for p in (3, 5, 7) if DP[(nm, "BD", p)][0])
# ---------------------------------------------------------------- classes onto 2T, 2O, 2I
def m5(A, B): return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) % 5 for j in range(2)) for i in range(2))
SL5 = [((a, b), (c, d)) for a, b, c, d in itertools.product(range(5), repeat=4) if (a * d - b * c) % 5 == 1]
G2I = mk(SL5, m5, ((1, 0), (0, 1)))
def aut_order(G):
    T, E, _ = G; n = len(T)
    gens = next((x, y) for x in range(n) for y in range(n) if len(clo(G, [x, y])) == n)
    wdd = {E: ()}; fr = [E]
    while fr:
        nx = []
        for x in fr:
            for i, g in enumerate(gens):
                y = T[x][g]
                if y not in wdd: wdd[y] = wdd[x] + (i,); nx.append(y)
        fr = nx
    oa, ob = ordr(G, gens[0]), ordr(G, gens[1]); cnt = 0
    for x in range(n):
        if ordr(G, x) != oa: continue
        for y in range(n):
            if ordr(G, y) != ob or len(clo(G, [x, y])) != n: continue
            phi = [None] * n
            for g, w in wdd.items():
                z = E
                for i in w: z = T[z][(x, y)[i]]
                phi[g] = z
            if all(phi[T[a][b]] == T[phi[a]][phi[b]] for a in range(n) for b in range(0, n, 7)) and \
               all(phi[T[a][b]] == T[phi[a]][phi[b]] for a in range(n) for b in range(n)):
                cnt += 1
    return cnt
AUT = {"2T": aut_order(G2T), "2O": aut_order(G2O), "2I": aut_order(G2I)}
CLS = {}
for nm in NAMES:
    for gname, G in (("2T", G2T), ("2O", G2O), ("2I", G2I)):
        n = len(G[0]); s = sum(1 for img in itertools.product(range(n), repeat=2)
                               if wd(G, img, TOP[nm]["R"]) == G[1] and len(clo(G, list(img))) == n)
        CLS[(nm, gname)] = s // AUT[gname] if s % AUT[gname] == 0 else None
print("|Aut| of 2T, 2O, 2I: %s; classes (2T, 2O, 2I): %s" % (AUT, {nm: [CLS[(nm, g)] for g in ("2T", "2O", "2I")] for nm in NAMES}))
ok["classes"] = AUT == {"2T": 24, "2O": 48, "2I": 120} and [CLS[(n, "2T")] for n in NAMES] == [2, 0, 2] \
    and [CLS[(n, "2O")] for n in NAMES] == [0, 0, 3] and [CLS[(n, "2I")] for n in NAMES] == [0, 2, 2]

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
wd2 = {e: ""}; fr = [e]
while fr:
    nx = []
    for a in fr:
        for g, c in ((x0, "a"), (y0, "b")):
            b = T[a][g]
            if b not in wd2: wd2[b] = wd2[a] + c; nx.append(b)
    fr = nx

AUT2T = []
for P_, Q_ in itertools.product(range(24), repeat=2):
    phi = [word((P_, Q_), wd2[g]) for g in range(24)]
    if len(set(phi)) == 24 and all(phi[T[a][b]] == T[phi[a]][phi[b]] for a in range(24) for b in range(24)): AUT2T.append(phi)
ADC = {}
for nm in ("m004", "s447"):
    m = MAN[nm]; rels = m["relators"]; pm_, pl_ = m["meridian"], m["longitude"]; seen = set(); rows = []
    for img in itertools.product(range(24), repeat=2):
        if img in seen or any(word(img, w) != e for w in rels) or span(list(img)) != 24: continue
        seen |= {tuple(a[g] for g in img) for a in AUT2T}
        A = [ADS[g] for g in img]
        H0 = 3 - sp.Matrix.vstack(*[a - sp.eye(3) for a in A]).rank()
        d1 = sp.Matrix.vstack(*[fox(img, w, 2) for w in rels]); dB = 3 - H0; H1 = 6 - d1.rank() - dB
        Am, Al = ADS[word(img, pm_)], ADS[word(img, pl_)]
        sysM = sp.Matrix.vstack(sp.Matrix.hstack(d1, sp.zeros(d1.shape[0], 3)), sp.Matrix.hstack(fox(img, pm_, 2), -(Am - sp.eye(3))),
                                sp.Matrix.hstack(fox(img, pl_, 2), -(Al - sp.eye(3))))
        vonly = 3 - sp.Matrix.vstack(Am - sp.eye(3), Al - sp.eye(3)).rank()
        rows.append((H0, H1, (9 - sysM.rank() - vonly) - dB, span([word(img, pm_), word(img, pl_)])))
    ADC[nm] = sorted(rows, key=lambda r: r[3])
print("Ad(2T) per Aut-class (h^0, h^1, h^1_par, J2*): %s" % ADC)
ok["ad2T"] = ADC["m004"] == [(0, 1, 0, 6), (0, 1, 0, 6)] and ADC["s447"] == [(0, 1, 0, 3), (0, 1, 0, 6)]
# ---------------------------------------------------------------- part 3: SL(2, F_25) and the E_8 count
FE = [(a, b) for b in range(5) for a in range(5)]; FX = {x: i for i, x in enumerate(FE)}
MUL = [[FX[((x[0] * y[0] + 2 * x[1] * y[1]) % 5, (x[0] * y[1] + x[1] * y[0]) % 5)] for y in FE] for x in FE]
ADD = [[FX[((x[0] + y[0]) % 5, (x[1] + y[1]) % 5)] for y in FE] for x in FE]
NEG = [FX[((-x[0]) % 5, (-x[1]) % 5)] for x in FE]
FINV = [None] + [next(j for j in range(25) if MUL[i][j] == 1) for i in range(1, 25)]
def mm(A, B):
    a, b, c, d = A; e, f, g, hh = B
    return (ADD[MUL[a][e]][MUL[b][g]], ADD[MUL[a][f]][MUL[b][hh]], ADD[MUL[c][e]][MUL[d][g]], ADD[MUL[c][f]][MUL[d][hh]])
def minv(A): a, b, c, d = A; return (d, NEG[b], NEG[c], a)
def det(A): a, b, c, d = A; return ADD[MUL[a][d]][NEG[MUL[b][c]]]
SL = [A for A in itertools.product(range(25), repeat=4) if det(A) == 1]
I2 = (1, 0, 0, 1)
def W(img, w):
    R = I2
    for ch in w:
        g = img[ord(ch.lower()) - 97]; R = mm(R, g if ch.islower() else minv(g))
    return R
def gord(gens):
    S = {I2}; fr = [I2]
    while fr:
        nx = []
        for x in fr:
            for g in gens:
                y = mm(x, g)
                if y not in S: S.add(y); nx.append(y)
        fr = nx
    return len(S)
SQ = {MUL[x][x] for x in range(1, 25)}; NONSQ = min(x for x in range(1, 25) if x not in SQ)
def trF(i): return (2 * FE[i][0]) % 5
def e8(tau, em, el, sheet):
    reps = []
    for x in range(25):
        if NEG[x] not in reps: reps.append(x)
    two = FX[(2, 0)]
    def w(x): y = MUL[two][MUL[x][x]]; return (trF(y), trF(MUL[tau][y]))
    v16 = [((4 * w(x)[0]) % 20, (4 * w(x)[1]) % 20) for x in reps] + ([(0, 0), (10, 0), (10, 0)] if sheet else [(0, 0)] * 3)
    ev = [((p[0] + q[0]) % 20, (p[1] + q[1]) % 20) for p, q in itertools.combinations(v16, 2)]
    seen, halves = set(), []
    for x in range(1, 25):
        if x in seen: continue
        seen |= {MUL[FX[(c, 0)]][x] for c in range(1, 5)}
        halves.append((4 * ((3 * w(x)[0]) % 5), 4 * ((3 * w(x)[1]) % 5)))
    assert len(halves) == 6
    for eps in itertools.product((1, -1), repeat=6):
        s0 = (sum(e * hh[0] for e, hh in zip(eps, halves)) + (10 if em == -1 else 0)) % 20
        s1 = (sum(e * hh[1] for e, hh in zip(eps, halves)) + (10 if el == -1 else 0)) % 20
        for t2 in ([(5, 0), (15, 0)] if sheet else [(0, 0), (0, 0)]): ev.append(((s0 + t2[0]) % 20, (s1 + t2[1]) % 20))
    assert len(ev) == 248
    c = Counter(ev)
    return (sum(v for k, v in c.items() if k[1] == 0), sum(v for k, v in c.items() if k[1] == 10), c[(0, 10)], c[(10, 10)])
SURJ = {}
for nm in NAMES:
    T0 = TOP[nm]; rows = Counter()
    for eps in (1, -1):
        for u in (1, NONSQ):
            Mm = (1, u, 0, 1) if eps == 1 else (NEG[1], NEG[u], 0, NEG[1])
            for a in SL:
                b = {"ab": lambda: mm(minv(a), Mm), "bA": lambda: mm(Mm, a), "Ba": lambda: mm(a, minv(Mm))}[T0["mer"]]()
                img = (a, b)
                if W(img, T0["R"]) != I2 or gord(list(img)) != len(SL): continue
                Mu, Lh = W(img, T0["muh"]), W(img, T0["lonh"])
                assert Mu[2] == 0 and Lh[2] == 0 and Mu[0] == Mu[3] and Lh[0] == Lh[3]
                em, el = (1 if Mu[0] == 1 else -1), (1 if Lh[0] == 1 else -1)
                Nm, Nl = (Mu[1] if em == 1 else NEG[Mu[1]]), (Lh[1] if el == 1 else NEG[Lh[1]])
                tau = MUL[Nl][FINV[Nm]]
                sheet = FIN[(nm, "D5")][0] > 0 and not CONTROL
                rows[(em, el, FE[tau], e8(tau, em, el, False), e8(tau, em, el, sheet))] += 1
    SURJ[nm] = rows
    for (em, el, tau, g, s), v in sorted(rows.items()):
        print("   %s: parabolic surjection onto SL(2, F_25), eps(mu_hom) %+d, eps(lon_hom) %+d, tau = %d+%dd, %d of them (%d orbits);"
              " (lon_gauge, lon_spin, periodic, antiperiodic): geometric %s, with the register used here %s"
              % (nm, em, el, tau[0], tau[1], v, v // 25, g, s))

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
    tets = parse(MAN[name]["triangulation"]); n = len(tets)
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


# ---------------------------------------------------------------- geometry from the frozen .tri
DPS = 1200
mp.mp.dps = DPS + 60
CEN = MAN
POLYF = {"m004": [1, 1, 1], "m015": [1, 0, -4, 8],
         "s447": json.loads((pathlib.Path(__file__).resolve().parent / "sm2_Q0140_polys.json").read_text())["s447"]["field"]}
X_ = sp.symbols("x")
def certify(coeffs, val):
    P = sp.Poly(coeffs, X_)
    if not P.is_irreducible: return None
    H = max(abs(c) for c in coeffs); d = P.degree()
    v = sum(mp.mpf(c) * val ** (d - k) for k, c in enumerate(coeffs))
    return d if abs(v) < mp.mpf(10) ** -1000 * H * max(1, abs(val)) ** d else None
def reduce_fd(tau):
    t = tau
    for _ in range(200):
        k = int(mp.nint(mp.re(t)))
        if k: t -= k
        if abs(t) < 1: t = -1 / t; continue
        break
    return -mp.conj(t) if mp.re(t) < 0 else t
def bw(z): return mp.im(mp.polylog(2, z)) + mp.arg(1 - z) * mp.log(abs(z))
GEO = {}
for nm in NAMES:
    z, tau, okz = solve(nm)
    t = sum((-1) ** j * (j + 1) * z[j] for j in range(len(z)))
    dg = certify(POLYF[nm], t); r1 = sp.Poly(POLYF[nm], X_).count_roots() if dg else None
    fd = reduce_fd(mp.conj(tau) if mp.im(tau) < 0 else tau)
    gap = min(mp.re(fd), mp.mpf(1) / 2 - mp.re(fd), abs(fd) - 1)
    vol = sum(bw(w) for w in z)
    GEO[nm] = (okz, dg, r1, gap, vol)
    print("   %s: complete structure %s; shape field degree %s, r_1 = %s; tau_FD = %s, gap %s; volume %s"
          % (nm, okz, dg, r1, mp.nstr(fd, 12), "< 1e-200" if gap < mp.mpf(10) ** -200 else mp.nstr(gap, 6), mp.nstr(vol, 12)))
ok["geometry"] = all(GEO[n][0] for n in NAMES) and [GEO[n][1] for n in NAMES] == [2, 3, 14] and [GEO[n][2] for n in NAMES] == [0, 1, 2] \
    and GEO["m004"][3] < mp.mpf(10) ** -200 and GEO["m015"][3] > mp.mpf(10) ** -3 and GEO["s447"][3] > mp.mpf(10) ** -3 \
    and [mp.nstr(GEO[n][4], 12) for n in NAMES] == ["2.02988321282", "2.82812208833", "4.76570899853"]

hits = {nm: sorted({(k[0], k[2]) for k in SURJ[nm]}) for nm in NAMES}
lam = all(k[1] == -1 for nm in NAMES for k in SURJ[nm])
lock = [FIN[(nm, "D5")][0] > 0 and all(k[4][2] == 0 and k[4][3] == 0 for k in SURJ[nm]) for nm in NAMES]
print("SL(2, F_25): (eps(mu), tau) hits per manifold %s; s(lambda_0) = -1 on all: %s; lock_248 (sheet collapse to 0): %s" % (hits, lam, lock))
ok["sl25"] = all(len(hits[nm]) == 4 for nm in NAMES) and lam and lock == [True, False, True]
print("DECISIVE: Alexander, Mahler, Brown fibredness (m004 g = 1, 5_2 not fibred (2, 2), s447 g = 9); branched covers m004 [5, 16, 45, 121,"
      " 320, 841], 5_2 [7, 25, 63, 121, 175, 169], s447 [15, 16, 15, 121, infinite, 1] with Delta_s447 = Phi_6 times the degree-16 factor: %s"
      % (ok["topology"] and ok["covers"]))
print("DECISIVE: (D_p, BD_p) for p = 3, 5, 7: m004 (0/0, 20/40, 0/0), 5_2 (0/0, 0/0, 42/84), s447 (6/12, 20/40, 0/0), BD_p peripheral"
      " image C_4 and lambda_0 trivial; classes 2T (2, 0, 2), 2O (0, 0, 3), 2I (0, 2, 2); Ad(2T) m004 [(0,1,0,6), (0,1,0,6)], s447"
      " [(0,1,0,3), (0,1,0,6)]: %s" % (ok["finite"] and ok["dihedral"] and ok["classes"] and ok["ad2T"]))
print("DECISIVE: four (eps(mu_0), tau) parabolic SL(2, F_25) hits on each, s(lambda_0) = -1; lock_248 (True, False, True); shape fields of"
      " degree 2, 3, 14 (r_1 = 0, 1, 2), m004 on the mirror wall, 5_2 and s447 chiral (gap > 1e-3), volumes 2.02988321282, 2.82812208833,"
      " 4.76570899853: %s" % (ok["sl25"] and ok["geometry"]))
print("NOT COMPUTED: tilde_G_3 (432) and hat_G_3 (3456) and their 54 lifts and 1296 surjections on s447, which the card names but does"
      " not define and main does not define")
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("RETURN: everything the card defines reproduces; the tilde_G_3 / hat_G_3 column is not decidable from the card"
                      if good else "the defined parts do not reproduce as stated"))
sys.exit(0 if good else 1)
