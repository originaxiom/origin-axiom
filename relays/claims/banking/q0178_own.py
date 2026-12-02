#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0178: an own recomputation from the claim card's definitions, sharing nothing
with the producer's code: on m004, m015 and s447 (the card's inline presentations, checked against main's frozen census
file in this tree), alpha, the Crowell-Fox Alexander polynomial and Mahler measure; the Nielsen reduction and the HNN
endpoint counts; the surjections onto 2T, 2O, D_5 and 2I; the parabolic surjections onto SL(2, F_25) and on them the 248
compact E_8 weights in both sheets, with the longitudinal gauge and spinor multiplicities and the spinor kernel.
    python3 relays/claims/banking/q0178_own.py             the decisive run
    python3 relays/claims/banking/q0178_own.py --control   the failing control: the sheet lift omitted (sheet = 0 throughout)
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys, json, hashlib, pathlib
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


import json, hashlib, pathlib
import sympy as sp, mpmath as mp
mp.mp.dps = 60
import sys
MAN = {"m004": ("aaabABBAb", "ab", "aBAbABab"), "m015": ("abbAAbbaBBB", "bA", "abbAAAbb"), "s447": ("aabbbbaabbbbABBBAbbbb", "Ba", "bbbaaabbbb")}
def letters(w):
    return [(c.lower(), 1 if c.islower() else -1) for c in w]
def expsum(w, g):
    return sum(e for c, e in letters(w) if c == g)
def inv(w):
    return [(c, -e) for c, e in reversed(w)]
def reduce(w):
    out = []
    for x in w:
        if out and out[-1][0] == x[0] and out[-1][1] == -x[1]:
            out.pop()
        else:
            out.append(x)
    return out
def cyc_reduce(w):
    w = reduce(w)
    while len(w) > 1 and w[0][0] == w[-1][0] and w[0][1] == -w[-1][1]:
        w = w[1:-1]
    return w
t = sp.Symbol("t")
res = {}
for name, (R, mer, lon) in MAN.items():
    ra, rb = expsum(R, "a"), expsum(R, "b")
    al = {"a": -rb, "b": ra}
    am = sum(al[c] * e for c, e in letters(mer))
    if am < 0:
        al = {k: -v for k, v in al.items()}; am = -am
    wl = sum(al[c] * e for c, e in letters(lon))
    # Fox derivative d/da under alpha
    def fox(var):
        tot = 0; h = 0
        for c, e in letters(R):
            if c == var:
                if e == 1:
                    tot += t ** h
                else:
                    tot -= t ** (h - al[c])
            h += al[c] * e
        return sp.expand(tot)
    if al["b"] != 0:
        num, den = fox("a"), sum(t ** k for k in range(abs(al["b"])))
    else:
        num, den = fox("b"), sum(t ** k for k in range(abs(al["a"])))
    q = sp.cancel(num / den)
    P = sp.Poly(sp.expand(q * t ** 40), t)
    cs = P.all_coeffs()
    while cs and cs[-1] == 0:
        cs.pop()
    if cs[0] < 0:
        cs = [-c for c in cs]
    deg = len(cs) - 1
    at_m1 = abs(sum(c * (-1) ** (deg - i) for i, c in enumerate(cs)))
    roots = mp.polyroots([int(c) for c in cs], maxsteps=500, extraprec=500)
    M = abs(cs[0])
    for z in roots:
        if abs(z) > 1:
            M *= abs(z)
    res[name] = dict(alpha=al, w_mer=am, w_lon=wl, alex=[int(c) for c in cs], deg=deg, at_m1=int(at_m1), mahler=mp.nstr(M, 16))

# ---- Nielsen reduction and the HNN endpoint counts ----
def nielsen(al):
    # current generators u, v with alpha values; a, b as words in (u, v)
    gens = {"u": al["a"], "v": al["b"]}
    expr = {"a": [("u", 1)], "b": [("v", 1)]}
    def subst(word, g, rep):
        out = []
        for c, e in word:
            if c == g:
                out += rep if e == 1 else inv(rep)
            else:
                out.append((c, e))
        return reduce(out)
    while gens["u"] != 0 and gens["v"] != 0:
        big, small = ("u", "v") if abs(gens["u"]) >= abs(gens["v"]) else ("v", "u")
        s = 1 if gens[big] * gens[small] > 0 else -1
        # new big' = big * small^-s, so big = big' * small^s
        rep = [(big, 1)] + [(small, s)] * 1
        expr = {k: subst(w, big, rep) for k, w in expr.items()}
        gens[big] -= s * gens[small]
    x = "u" if gens["u"] == 0 else "v"; tg = "v" if x == "u" else "u"
    if gens[tg] == -1:
        expr = {k: subst(w, tg, [(tg, -1)]) for k, w in expr.items()}
    ren = {x: "x", tg: "t"}
    return {k: [(ren[c], e) for c, e in w] for k, w in expr.items()}
FIB = {}
for name, (R, mer, lon) in MAN.items():
    ex = nielsen(res[name]["alpha"])
    Rw = []
    for c, e in letters(R):
        Rw += ex[c] if e == 1 else inv(ex[c])
    Rw = cyc_reduce(Rw)
    assert sum(e for c, e in Rw if c == "t") == 0
    # rotate so the word starts at a minimum height, then heights of x-letters; cyclically reduce in x_k letters
    h = 0; xs = []
    for c, e in Rw:
        if c == "t":
            h += e
        else:
            xs.append((h, e))
    xs = [(k, e) for k, e in xs]
    # cyclic reduction in the x_k alphabet
    changed = True
    while changed:
        changed = False
        for i in range(len(xs)):
            j = (i + 1) % len(xs)
            if len(xs) > 1 and xs[i][0] == xs[j][0] and xs[i][1] == -xs[j][1]:
                xs = [xs[k] for k in range(len(xs)) if k not in (i, j)]; changed = True; break
    ks = [k for k, _ in xs]
    kmin, kmax = min(ks), max(ks)
    cmin, cmax = ks.count(kmin), ks.count(kmax)
    span = kmax - kmin
    fib = cmin == 1 and cmax == 1
    FIB[name] = ((kmin, kmax), (cmin, cmax), span, fib, span // 2 if fib else -1)

# ---- finite groups as matrix groups over F_q (q = p or p^2), field elements encoded 0..q-1 ----
import numpy as np
from collections import deque
def field(p, nonres):        # F_p[s]/(s^2 - nonres); nonres None: the prime field
    if nonres is None:
        q = p; add = np.array([[(a + b) % p for b in range(p)] for a in range(p)]); mul = np.array([[(a * b) % p for b in range(p)] for a in range(p)])
    else:
        q = p * p
        def dec(x): return x % p, x // p
        def enc(a, b): return (a % p) + p * (b % p)
        add = np.array([[enc(dec(x)[0] + dec(y)[0], dec(x)[1] + dec(y)[1]) for y in range(q)] for x in range(q)])
        mul = np.array([[enc(dec(x)[0] * dec(y)[0] + nonres * dec(x)[1] * dec(y)[1], dec(x)[0] * dec(y)[1] + dec(x)[1] * dec(y)[0]) for y in range(q)] for x in range(q)])
    neg = np.array([int(np.nonzero(add[x] == 0)[0][0]) for x in range(q)])
    return q, add, mul, neg
def mmul(F, A, B):            # arrays (..., 4): a b c d
    q, add, mul, neg = F
    a = add[mul[A[..., 0], B[..., 0]], mul[A[..., 1], B[..., 2]]]; b = add[mul[A[..., 0], B[..., 1]], mul[A[..., 1], B[..., 3]]]
    c = add[mul[A[..., 2], B[..., 0]], mul[A[..., 3], B[..., 2]]]; d = add[mul[A[..., 2], B[..., 1]], mul[A[..., 3], B[..., 3]]]
    return np.stack([a, b, c, d], axis=-1)
def minv_sl(F, A):            # for det 1
    q, add, mul, neg = F
    return np.stack([A[..., 3], neg[A[..., 1]], neg[A[..., 2]], A[..., 0]], axis=-1)
def closure(F, gens, inverse):
    I = (1, 0, 0, 1)
    seen = {I}; dq = deque([I]); els = [I]
    while dq:
        x = np.array(dq.popleft())
        for g in gens:
            y = tuple(int(v) for v in mmul(F, x, np.array(g)))
            if y not in seen:
                seen.add(y); dq.append(y); els.append(y)
    return els
def evalword(F, w, A, B, inverse):
    Ai, Bi = inverse(F, A), inverse(F, B)
    out = None
    for c, e in letters(w):
        M = {("a", 1): A, ("a", -1): Ai, ("b", 1): B, ("b", -1): Bi}[(c, e)]
        out = M if out is None else mmul(F, out, M)
    return out
def is_id(X):
    return (X[..., 0] == 1) & (X[..., 1] == 0) & (X[..., 2] == 0) & (X[..., 3] == 1)

import time
F3 = field(3, None); F9 = field(3, 2); F5 = field(5, None)     # F_9 = F_3[i]/(i^2 + 1): i^2 = -1 = 2
def sl2_all(F):
    q = F[0]; out = []
    for a in range(q):
        for b in range(q):
            for c in range(q):
                for d in range(q):
                    if F[1][F[2][a, d], F[3][F[2][b, c]]] == 1:
                        out.append((a, b, c, d))
    return out
def gl_inv(F, A):            # for D_5's affine matrices [[s, c], [0, 1]], s = +-1: inverse [[s, -s c], [0, 1]]
    q, add, mul, neg = F
    return np.stack([A[..., 0], neg[mul[A[..., 0], A[..., 1]]], A[..., 2], A[..., 3]], axis=-1)
G2T = sl2_all(F3)
i_ = 3                                                           # encoding of i in F_9: a + 3 b with (a, b) = (0, 1)
one_plus_i = 1 + 3; two_plus_i = 2 + 3
G2O = closure(F9, [(one_plus_i, 0, 0, two_plus_i), (1, 1, 1, 2)], minv_sl)
GD5 = [(s, c, 0, 1) for s in (1, 4) for c in range(5)]
G2I = sl2_all(F5)
ORD = (len(G2T), len(G2O), len(GD5), len(G2I))
def surj(F, G, inverse, centre):
    Garr = np.array(G); n = len(G)
    idx = {g: k for k, g in enumerate(G)}
    A = np.repeat(Garr, n, axis=0); B = np.tile(Garr, (n, 1))
    out = {}
    for name, (R, mer, lon) in MAN.items():
        ok_ = is_id(evalword(F, R, A, B, inverse))
        sols = np.nonzero(ok_)[0]
        cnt = 0; lon_orders = set()
        for s in sols:
            a, b = tuple(int(v) for v in A[s]), tuple(int(v) for v in B[s])
            if len(closure(F, [a, b], inverse)) == n:
                cnt += 1
                L = evalword(F, lon, np.array(a), np.array(b), inverse)
                o, X = 1, L.copy()
                while not is_id(X):
                    X = mmul(F, X, L); o += 1
                lon_orders.add(o)
        out[name] = (cnt, cnt * centre // n, sorted(lon_orders))
    return out

SURJ = {"2T": surj(F3, G2T, minv_sl, 2), "2O": surj(F9, G2O, minv_sl, 2), "D5": surj(F5, GD5, gl_inv, 1), "2I": surj(F5, G2I, minv_sl, 2)}

import time
def bezout(wm, wl):
    best = None
    for p in range(-60, 61):
        for q in range(-60, 61):
            if p * wm + q * wl == 1 and (best is None or abs(p) + abs(q) < abs(best[0]) + abs(best[1])):
                best = (p, q)
    return best
def word_pow(w, e):
    ws = letters(w) if isinstance(w, str) else w
    return (ws * e) if e >= 0 else (inv(ws) * (-e))
def as_str(ws):
    return "".join(c if e == 1 else c.upper() for c, e in ws)
PERI = {}
for name, (R, mer, lon) in MAN.items():
    wm, wl = res[name]["w_mer"], res[name]["w_lon"]
    lon_hom = as_str(reduce(word_pow(mer, -wl) + word_pow(lon, wm)))
    p, q = bezout(wm, wl)
    mu_hom = as_str(reduce(word_pow(mer, p) + word_pow(lon, q)))
    PERI[name] = (mu_hom, lon_hom)
# 2T holonomy of lon_hom
Garr = np.array(G2T); n = len(G2T)
A = np.repeat(Garr, n, axis=0); B = np.tile(Garr, (n, 1))
HOL = {}
for name, (R, mer, lon) in MAN.items():
    ok_ = np.nonzero(is_id(evalword(F3, R, A, B, minv_sl)))[0]
    ords = set()
    for s in ok_:
        a, b = tuple(int(v) for v in A[s]), tuple(int(v) for v in B[s])
        if len(closure(F3, [a, b], minv_sl)) == 24:
            L = evalword(F3, PERI[name][1], np.array(a), np.array(b), minv_sl)
            o, X = 1, L.copy()
            while not is_id(X):
                X = mmul(F3, X, L); o += 1
            ords.add(o)
    HOL[name] = sorted(ords)

import time, itertools
F25 = field(5, 2)                                                # F_25 = F_5[d]/(d^2 - 2); x = x0 + 5 x1 encodes x0 + x1 d
q, add, mul, neg = F25
t0 = time.time()
G = np.array(sl2_all(F25)); nG = len(G)
gidx = {tuple(int(v) for v in g): k for k, g in enumerate(G)}
gens = [np.array((1, 1, 0, 1)), np.array((1, 5, 0, 1)), np.array((0, neg[1], 1, 0))]
assert len(closure(F25, [tuple(int(v) for v in g) for g in gens], minv_sl)) == nG
# conjugacy classes, by conjugating with the three generators
cls = -np.ones(nG, dtype=np.int64); reps = []; sizes = []
for k in range(nG):
    if cls[k] >= 0:
        continue
    c = len(reps); cls[k] = c; st = [k]; size = 1
    while st:
        x = G[st.pop()]
        for g in gens:
            y = tuple(int(v) for v in mmul(F25, mmul(F25, g, x), minv_sl(F25, g)))
            j = gidx[y]
            if cls[j] < 0:
                cls[j] = c; st.append(j); size += 1
    reps.append(k); sizes.append(size)
NCLS = len(reps)
def tr(X):
    return int(add[X[0], X[3]])
two, mtwo = 2, neg[2]
def dec(x): return (x % 5, x // 5)
def finv(x):
    for y in range(1, 25):
        if mul[x, y] == 1:
            return y
WR = sorted({min(x, ((-x[0]) % 5, (-x[1]) % 5)) for x in [(a, b) for a in range(5) for b in range(5)]})
def kmul(a, b): return ((a[0] * b[0] + 2 * a[1] * b[1]) % 5, (a[0] * b[1] + a[1] * b[0]) % 5)
weil = [tuple((2 * v) % 5 for v in kmul(x, x)) for x in WR]
planes = sorted({min(y, ((-y[0]) % 5, (-y[1]) % 5)) for y in weil if y != (0, 0)})
spinw = [((3 * sum(s_ * y[0] for s_, y in zip(s, planes))) % 5, (3 * sum(s_ * y[1] for s_, y in zip(s, planes))) % 5)
         for s in itertools.product((-1, 1), repeat=6)]
def weights(r0, r1, eps_m, eps_l, sheet):
    periph = lambda y: ((8 * y[0]) % 20, (8 * (r0 * y[0] + 2 * r1 * y[1])) % 20)
    vec = [periph(w_) for w_ in weil] + [(0, 0), ((10 * sheet) % 20, 0), ((10 * sheet) % 20, 0)]
    even = [((vec[i][0] + vec[j][0]) % 20, (vec[i][1] + vec[j][1]) % 20) for i in range(16) for j in range(i + 1, 16)]
    smz = 10 if eps_m == -1 else 0; slz = 10 if eps_l == -1 else 0
    odd = [((periph(y)[0] + smz + sg * 5 * sheet) % 20, (periph(y)[1] + slz) % 20) for y in spinw for sg in (-1, 1)]
    return dict(lon_gauge=sum(1 for e in even if e[1] == 0), torus_gauge=sum(1 for e in even if e == (0, 0)),
                lon_spin=sum(1 for o in odd if o[1] == 10), periodic=sum(1 for o in odd if o == (0, 10)),
                anti=sum(1 for o in odd if o == (10, 10)))
Ball = G
PAR = {}
for name, (R, mer, lon) in MAN.items():
    t1 = time.time(); found = {}; nsurj = 0
    sheet = 0 if CONTROL else (1 if res[name]["at_m1"] % 5 == 0 else 0)
    for c, k in enumerate(reps):
        A = np.broadcast_to(G[k], Ball.shape)
        sol = np.nonzero(is_id(evalword(F25, R, A, Ball, minv_sl)))[0]
        for s in sol:
            a, b = tuple(int(v) for v in G[k]), tuple(int(v) for v in Ball[s])
            Mr = evalword(F25, mer, np.array(a), np.array(b), minv_sl)
            if tr(Mr) not in (two, mtwo):
                continue
            if len(closure(F25, [a, b], minv_sl)) != nG:
                continue
            nsurj += sizes[c]
            Mh = evalword(F25, PERI[name][0], np.array(a), np.array(b), minv_sl)
            Lh = evalword(F25, PERI[name][1], np.array(a), np.array(b), minv_sl)
            em = 1 if tr(Mh) == two else (-1 if tr(Mh) == mtwo else 0)
            el = 1 if tr(Lh) == two else (-1 if tr(Lh) == mtwo else 0)
            sgn = lambda e: 1 if e == 1 else neg[1]
            Nm = [add[mul[sgn(em), Mh[i]], neg[(1, 0, 0, 1)[i]]] for i in range(4)]
            Nl = [add[mul[sgn(el), Lh[i]], neg[(1, 0, 0, 1)[i]]] for i in range(4)]
            piv = next(i for i in range(4) if Nm[i] != 0)
            r = mul[Nl[piv], finv(Nm[piv])]
            prop = all(Nl[i] == mul[r, Nm[i]] for i in range(4))
            r0, r1 = dec(int(r))
            key = (em, el, r0, r1, prop)
            if key not in found:
                found[key] = (weights(r0, r1, em, el, 0), weights(r0, r1, em, el, sheet))
    PAR[name] = (sheet, nsurj * 2 // nG, found)


ROOT = pathlib.Path(__file__).resolve().parents[3]
raw = (ROOT / "data" / "census" / "census_le6_one_cusped.json").read_bytes()
cen = json.loads(raw)["manifolds"]
cen = {r["name"]: r for r in cen if r.get("name") in MAN}
cen_ok = hashlib.sha256(raw).hexdigest() == "217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d" and all(
    cen[n]["relators"] == [MAN[n][0]] and cen[n]["meridian"] == MAN[n][1] and cen[n]["longitude"] == MAN[n][2] for n in MAN)
show("the census file's SHA-256 and its m004, m015, s447 records equal the card's inline presentations", cen_ok, cen_ok)
show("alpha, (w_mer, w_lon), Alexander coefficients, |Delta(-1)|, Mahler measure (16 digits)",
     {n: (res[n]["alpha"], (res[n]["w_mer"], res[n]["w_lon"]), res[n]["alex"], res[n]["at_m1"], res[n]["mahler"]) for n in MAN},
     res["s447"]["mahler"] == "1.447258819735331" and res["m015"]["mahler"] in ("2", "2.0")
     and res["m004"]["mahler"] == "2.618033988749895" and res["m015"]["at_m1"] == 7 and (res["s447"]["w_mer"], res["s447"]["w_lon"]) == (11, 13))
show("HNN: (level range, endpoint counts, span, fibred, genus)", FIB,
     FIB["m015"][1] == (2, 2) and not FIB["m015"][3] and FIB["s447"][3] and FIB["s447"][2] == 18 and FIB["s447"][4] == 9
     and FIB["m004"][3] and FIB["m004"][4] == 1 and res["m015"]["alex"][0] == 2)
show("orders of 2T, 2O, D_5, 2I; per group, per manifold: (surjections, conjugacy orbits, orders of rho(lon)); 2T orders of rho(lon_hom)",
     (ORD, SURJ, HOL), ORD == (24, 48, 10, 120) and all(SURJ[g]["m015"][0] == 0 for g in ("2T", "2O", "D5"))
     and HOL["m004"] == [2] and HOL["s447"] == [1])
summ = {}
good = True
for n, (sheet, norb, found) in PAR.items():
    keys = sorted(found)
    w_lift = [found[k][1] for k in keys]
    eps_l = sorted({k[1] for k in keys})
    d0 = sorted({max(w["periodic"], w["anti"]) for w in w_lift})
    d0_geom = sorted({max(found[k][0]["periodic"], found[k][0]["anti"]) for k in keys})
    lg = sorted({(w["lon_gauge"], w["lon_spin"]) for w in w_lift})
    summ[n] = dict(sheet=sheet, orbits=norb, eps_l=eps_l, d0_geom=d0_geom, d0=d0, lon=lg, prop=all(k[4] for k in keys))
show("SL(2, F_25) parabolic surjections: per manifold (sheet, orbits, eps_l of lon_hom, d_0 geometric, d_0 with the sheet, "
     "(lon_gauge, lon_spin) with the sheet, N_l = r N_m on all)", summ,
     summ["m004"]["d0_geom"] == [8] and summ["m004"]["d0"] == [0] and summ["s447"]["d0"] == [0] and summ["m015"]["d0"] == [8]
     and summ["m004"]["lon"] == [(36, 32)] and summ["s447"]["lon"] == [(24, 24)]
     and all(s["eps_l"] == [-1] and s["prop"] for s in summ.values()))
sys.exit((1 if not ok else 0) if CONTROL else 0)
