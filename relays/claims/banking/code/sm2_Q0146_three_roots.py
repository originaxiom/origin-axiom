#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0146, recomputed from main's frozen census and the card's definitions.
Standard library, sympy and mpmath.

    python3 relays/claims/banking/code/sm2_Q0146_three_roots.py            # the four parts
    python3 relays/claims/banking/code/sm2_Q0146_three_roots.py --control  # the sheet action dropped: must exit 1

Input: data/census/census_le6_one_cusped.json (SHA-256 217e996c...), the presentations of m004, m015 and s447.
  * Topology.
    - alpha: from the relator's exponent sums, oriented so alpha(mer) > 0. lon_hom = mer^-w_lon lon^w_mer.
      mu_hom = mer^p lon^q with p w_mer + q w_lon = 1 and |p| + |q| least.
    - Alexander polynomial: Fox derivative over the abelianization. Mahler measure: mpmath roots at 60 digits.
    - Brown's endpoint counts: Euclidean Nielsen moves reach generators (x, t) with alpha(x) = 0 and alpha(t) = +-1,
      then the levels of the x-letters in the cyclically reduced relator are read off.
  * Surjections onto 2T (Hurwitz quaternions), 2O (the card's generators in SL(2, F_9)) and D_5, each counted as a
    tuple of images. The 2T longitude order is the order of rho(lon_hom).
  * SL(2, F_25), F_25 = F_5[d]/(d^2 - 2): every representation with rho(mer) = eps [[1, u], [0, 1]], u in {1, a
    non-square} (the four SL-classes of +- parabolics), found by solving the meridian word for b and testing the
    relator. Surjectivity is checked by closure (15600).
  * The E_8 count, built the same way as my own Q0008 script:
    - With mu_hom = eps_m (I + N), lon_hom = eps_l (I + tau N), the 13 has the weights (4 Tr(2x^2), 4 Tr(tau 2x^2))
      in Z/20 on x mod +-.
    - The 64 has half-weights 4 (3w mod 5) on the planes x ~ 2x, plus 10 for each eps = -1 (Z -> -1 on spinors).
    - The sheet (with a D_5 surjection) puts j on mu_hom and 1 on lon_hom: (0, 10, 10) on the 3 and (5, 15) on the 2.
    - The 248 is Lambda^2(13 + 3) + 64 x 2. Counted: lon_gauge = #(l = 0), lon_spin = #(l = 10), periodic =
      #(0, 10), antiperiodic = #(10, 10).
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
lonsign = all(k[1] == -1 for n in NAMES for k in SURJ[n]) and all(SURJ[n] for n in NAMES)
geo8 = all(max(k[3][2], k[3][3]) == 8 and min(k[3][2], k[3][3]) == 0 for n in NAMES for k in SURJ[n])
coll = all(k[4][2] == 0 and k[4][3] == 0 for n in ("m004", "s447") for k in SURJ[n])
mult = {k[4][:2] for k in SURJ["m004"]} == {(36, 32)} and {k[4][:2] for k in SURJ["s447"]} == {(24, 24)}
m015 = {max(k[4][2], k[4][3]) for k in SURJ["m015"]} == {8}
ok["E8"] = lonsign and geo8 and coll and mult and m015
print("DECISIVE: Mahler s447 < m015 < m004 (1.447258819735331 < 2 < 2.618033988749895); m015 not fibred (Brown endpoints (2, 2));"
      " s447 fibred of genus 9 with (w_mer, w_lon) = (11, 13); m004 fibred of genus 1: %s" % ok["topology"])
print("DECISIVE: m015 has no 2T, 2O or D_5 surjection (|Delta(-1)| = 7); rho(lon_hom) has order 2 on m004 and 1 on s447 under 2T;"
      " D_5 is unique up to automorphism on m004 and s447: %s" % ok["finite"])
print("DECISIVE: every parabolic SL(2, F_25) surjection of the three has tr(lon_hom) = -2; the geometric spin kernel is 8; the"
      " sheet takes it to 0 on m004 (36, 32) and s447 (24, 24); m015, with no sheet, keeps d_0 = 8 (U(8), 64 parameters): %s" % ok["E8"])
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("the card's four parts reproduce" if good else "the card does not reproduce as stated"))
sys.exit(0 if good else 1)
