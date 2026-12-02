#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0185 (refiling Q0178), recomputed from main's frozen census presentations and the card's
definitions. Standard library, numpy, mpmath and python-flint. My Q0178 script supplies the topology and finite-group
part; my Q0177 script supplies the SL(2, F_25) and register part.

    python3 relays/claims/banking/code/sm2_Q0185_roots.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0185_roots.py --control  # the D_5 sheet omitted (sheet 1 read as sheet 0): the 8 -> 0 collapse fails, exit 1

  * Topology, from data/census/census_le6_one_cusped.json (main, SHA-256 217e996c...): alpha, the Crowell-Fox Alexander
    polynomials, |Delta(-1)|, the Mahler measures, Brown fibredness and genus, and the windings.
  * Surjections onto D_5, 2T, 2O and 2I: every pair of elements satisfying R and generating the group. The 2T orders of
    lon_hom.
  * SL(2, F_25), with F_25 = F_5[d]/(d^2 - 2):
    - every surjection, with a over the 29 class representatives (each weighted by its class size) and b over all 15600
      elements. Surjectivity is by closure past 600;
    - the total divided by 15600 = |PGL(2, F_25)| gives the number of free PGL orbits;
    - the parabolic ones, tr(mer) = +-2;
    - mu_hom = mer^p lon^q with minimal |p| + |q|, and lon_hom = mer^-w_lon lon^w_mer;
    - eps_m and eps_l, and r with N_l = r N_m.
  * The card's lists:
    - (A): each entry a surjection, with pairwise distinct trace triples (tr a, tr b, tr ab), which for absolutely
      irreducible pairs separate GL-conjugacy classes, and as many entries as PGL orbits;
    - (B): each entry parabolic, with the stated (eps_m, eps_l, r). Each second-half entry has the same trace triple as
      its first-half partner, and the intertwiner g (g a = a' g, g b = b' g, solved over all 390625 matrices) has a
      non-square determinant, so the halves are distinct SL orbits;
    - (C): the spin-weight multiset.
  * The registers: the card's 120 + 128 multisets at the stated (root, r, eps_m, sheet), compared with the card's
    explicit lists entry by entry. The counts (lon_gauge, torus_gauge, lon_spin, periodic, antiperiodic), and d_0 on
    sheets 0 and 1 for every parabolic class.
"""
import json, hashlib, pathlib, sys
import numpy as np
from itertools import product
import mpmath as mp
import flint

CONTROL = "--control" in sys.argv
ROOT = pathlib.Path(__file__).resolve().parents[4]
raw = (ROOT / "data" / "census" / "census_le6_one_cusped.json").read_bytes()
sha_ok = hashlib.sha256(raw).hexdigest() == "217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d"
MAN = {m["name"]: m for m in json.loads(raw)["manifolds"] if m["name"] in ("m004", "m015", "s447")}
ok = {"inputs": sha_ok and set(MAN) == {"m004", "m015", "s447"}}
def letters(w): return [(c.lower(), 1 if c.islower() else -1) for c in w]
def expo(w, g): return sum(e for c, e in letters(w) if c == g)
res = {}
for name, m in MAN.items():
    R = m["relators"][0]; ra, rb = expo(R, "a"), expo(R, "b")
    al = {"a": -rb, "b": ra}
    amer = sum(al[c] * e for c, e in letters(m["meridian"]))
    if amer < 0: al = {k: -v for k, v in al.items()}
    aw = lambda w: sum(al[c] * e for c, e in letters(w))
    wm, wl = aw(m["meridian"]), aw(m["longitude"])
    # Fox derivative under alpha: d/da over (t^|alpha(b)| - 1)/(t - 1), or d/db over (t^|alpha(a)| - 1)/(t - 1) when alpha(b) = 0
    gd, other = ("a", "b") if al["b"] != 0 else ("b", "a")
    fox = {}; h = 0
    for c, e in letters(R):
        if c == gd:
            if e == 1: fox[h] = fox.get(h, 0) + 1
            else: fox[h - al[gd]] = fox.get(h - al[gd], 0) - 1
        h += al[c] * e
    lo = min(fox); P = flint.fmpz_poly([fox.get(lo + i, 0) for i in range(max(fox) - lo + 1)])
    nb = abs(al[other]); Dq = flint.fmpz_poly([1] * nb)               # (t^nb - 1)/(t - 1)
    q_, r_ = divmod(P, Dq)
    coeffs = [int(c) for c in q_.coeffs()]
    while coeffs and coeffs[0] == 0: coeffs.pop(0)
    if coeffs and coeffs[-1] < 0: coeffs = [-c for c in coeffs]
    D = flint.fmpz_poly(coeffs)
    c, fac = D.factor(); mp.mp.dps = 60
    mah = mp.mpf(abs(int(c)))
    for f, mult in fac:
        cf = [int(x) for x in f.coeffs()]
        if len(cf) > 1:
            rts = mp.polyroots(list(reversed(cf)), maxsteps=300, extraprec=300)
            mah *= (abs(cf[-1]) * mp.fprod(max(1, abs(z)) for z in rts)) ** mult
    sym = coeffs == coeffs[::-1]
    dm1 = abs(sum(cf * (-1) ** i for i, cf in enumerate(coeffs)))
    # Brown: Nielsen-reduce (alpha(a), alpha(b)) to (0, 1)
    basis = {"y1": al["a"], "y2": al["b"]}
    expr = {"a": [("y1", 1)], "b": [("y2", 1)]}
    def subst(word, g, rep):
        out = []
        for c, e in word:
            if c == g:
                seq = rep if e == 1 else [(cc, -ee) for cc, ee in reversed(rep)]
                out += seq
            else: out.append((c, e))
        return out
    while basis["y1"] != 0 and basis["y2"] != 0:
        p, q = basis["y1"], basis["y2"]
        if abs(p) >= abs(q):
            k = p // q if p * q > 0 else -((-p) // q)
            k = int(p / q)
            basis["y1"] = p - k * q                                 # y1' = y1 y2^-k, so y1 = y1' y2^k
            for g in expr: expr[g] = subst(expr[g], "y1", [("y1", 1)] + [("y2", 1 if k > 0 else -1)] * abs(k))
        else:
            k = int(q / p)
            basis["y2"] = q - k * p
            for g in expr: expr[g] = subst(expr[g], "y2", [("y2", 1)] + [("y1", 1 if k > 0 else -1)] * abs(k))
    xg, tg = ("y1", "y2") if basis["y1"] == 0 else ("y2", "y1")
    sign_t = 1 if basis[tg] == 1 else -1
    word = []
    for c, e in letters(R):
        rep = expr[c] if e == 1 else [(cc, -ee) for cc, ee in reversed(expr[c])]
        word += rep
    def reduce(w):
        out = []
        for l in w:
            if out and out[-1][0] == l[0] and out[-1][1] == -l[1]: out.pop()
            else: out.append(l)
        while len(out) > 1 and out[0][0] == out[-1][0] and out[0][1] == -out[-1][1]: out = out[1:-1]
        return out
    word = reduce(word)
    hgt = 0; lev = []
    for c, e in word:
        if c == tg: hgt += e * sign_t
        else: lev.append(hgt)
    kmin, kmax = min(lev), max(lev)
    fib = lev.count(kmin) == 1 and lev.count(kmax) == 1
    res[name] = dict(alpha=(al["a"], al["b"]), wind=(wm, wl), alex=coeffs, sym=sym, dm1=dm1, mahler=mah, span=kmax - kmin,
                     ends=(lev.count(kmin), lev.count(kmax)), fibred=fib, genus=(kmax - kmin) // 2 if fib else -1, rem=r_ == 0)
# ---------------------------------------------------------------- finite groups
def mat_mul(p):
    def mm(A, B): return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) % p for j in range(2)) for i in range(2))
    return mm
def sl2(p):
    return [((a, b), (c, d)) for a, b, c, d in product(range(p), repeat=4) if (a * d - b * c) % p == 1], mat_mul(p)
class F9:
    def __init__(s, a, b): s.a, s.b = a % 3, b % 3
    def __add__(s, o): return F9(s.a + o.a, s.b + o.b)
    def __mul__(s, o): return F9(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)
    def key(s): return (s.a, s.b)
def f9mul(A, B):
    return tuple(tuple((F9(*A[i][0]) * F9(*B[0][j]) + F9(*A[i][1]) * F9(*B[1][j])).key() for j in range(2)) for i in range(2))
def close(gens, mul, e):
    G = {e}; fr = [e]
    while fr:
        nx = []
        for x in fr:
            for g in gens:
                y = mul(x, g)
                if y not in G: G.add(y); nx.append(y)
        fr = nx
    return G
def inverse_table(G, mul, e): return {g: next(h for h in G if mul(g, h) == e) for g in G}
E2 = ((1, 0), (0, 1))
T2, m3 = sl2(3)
I2, m5 = sl2(5)
e9 = (((1, 0), (0, 0)), ((0, 0), (1, 0)))
O2 = close([(((1, 1), (0, 0)), ((0, 0), (2, 1))), (((1, 0), (1, 0)), ((1, 0), (2, 0)))], f9mul, e9)
D5 = close([(1, 2, 3, 4, 0), (0, 4, 3, 2, 1)], lambda p, q: tuple(q[p[i]] for i in range(5)), (0, 1, 2, 3, 4))
groups = {"D_5": (sorted(D5), lambda p, q: tuple(q[p[i]] for i in range(5)), (0, 1, 2, 3, 4)), "2T": (T2, m3, E2), "2O": (sorted(O2), f9mul, e9),
          "2I": (I2, m5, E2)}
def evalw(w, g, h, mul, inv, e):
    x = e
    for c, s in letters(w):
        y = g if c == "a" else h
        x = mul(x, y if s == 1 else inv[y])
    return x
def order_of(x, mul, e):
    k, y = 1, x
    while y != e: y = mul(y, x); k += 1
    return k
surj = {}; lon_orders = {}
for gname, (G, mul, e) in groups.items():
    inv = inverse_table(G, mul, e); n = len(G)
    for name, m in MAN.items():
        R = m["relators"][0]; cnt = 0; lo = set()
        for g in G:
            for h in G:
                if evalw(R, g, h, mul, inv, e) == e and len(close([g, h], mul, e)) == n:
                    cnt += 1
                    if gname == "2T":
                        wm_, wl_ = res[name]["wind"]
                        Mi, Li_ = evalw(m["meridian"], g, h, mul, inv, e), evalw(m["longitude"], g, h, mul, inv, e)
                        x = e
                        for _ in range(abs(wl_)): x = mul(x, inv[Mi] if wl_ > 0 else Mi)       # mer^(-w_lon)
                        for _ in range(abs(wm_)): x = mul(x, Li_ if wm_ > 0 else inv[Li_])     # lon^(w_mer)
                        lo.add(order_of(x, mul, e))
        surj[(name, gname)] = cnt
        if gname == "2T": lon_orders[name] = sorted(lo)
# ---------------------------------------------------------------- (2) the registers
# F_25 = F_5[d]/(d^2 - 2): element (a0, a1) <-> a0 + 5 a1
def kmul(a, b): return ((a[0] * b[0] + 2 * a[1] * b[1]) % 5, (a[0] * b[1] + a[1] * b[0]) % 5)
els = [(i % 5, i // 5) for i in range(25)]
enc = lambda a: a[0] + 5 * a[1]
MT = np.array([[enc(kmul(a, b)) for b in els] for a in els], dtype=np.int64)
AT = np.array([[enc(((a[0] + b[0]) % 5, (a[1] + b[1]) % 5)) for b in els] for a in els], dtype=np.int64)
NEG = np.array([enc(((-a[0]) % 5, (-a[1]) % 5)) for a in els], dtype=np.int64)
ONE, ZERO = enc((1, 0)), 0
SL = np.array([m for m in product(range(25), repeat=4) if AT[MT[m[0], m[3]], NEG[MT[m[1], m[2]]]] == ONE], dtype=np.int64)
assert len(SL) == 15600
def mmul(X, Y):    # rows (a, b, c, d), broadcast
    return np.stack([AT[MT[X[..., 0], Y[..., 0]], MT[X[..., 1], Y[..., 2]]], AT[MT[X[..., 0], Y[..., 1]], MT[X[..., 1], Y[..., 3]]],
                     AT[MT[X[..., 2], Y[..., 0]], MT[X[..., 3], Y[..., 2]]], AT[MT[X[..., 2], Y[..., 1]], MT[X[..., 3], Y[..., 3]]]], axis=-1)
def minv(X): return np.stack([X[..., 3], NEG[X[..., 1]], NEG[X[..., 2]], X[..., 0]], axis=-1)
key = lambda m: int(m[0]) * 15625 + int(m[1]) * 625 + int(m[2]) * 25 + int(m[3])
# conjugacy classes, by conjugating with all of SL
seen = np.zeros(25 ** 4, dtype=bool); reps = []; csize = []
SLinv = minv(SL)
for m in SL:
    if seen[key(m)]: continue
    C = mmul(mmul(SL, np.broadcast_to(m, SL.shape)), SLinv)
    kk = C[:, 0] * 15625 + C[:, 1] * 625 + C[:, 2] * 25 + C[:, 3]
    seen[kk] = True; reps.append(m); csize.append(len(np.unique(kk)))
def evalF(wd, A_, B_):
    R = np.broadcast_to(np.array([ONE, ZERO, ZERO, ONE]), B_.shape).copy()
    Ai, Bi = minv(A_), minv(B_)
    for c, s in letters(wd):
        R = mmul(R, (A_ if s == 1 else Ai) if c == "a" else (B_ if s == 1 else Bi))
    return R
def mpow(Mx, n):
    R = np.array([ONE, ZERO, ZERO, ONE]); B_ = Mx if n >= 0 else minv(Mx)
    for _ in range(abs(n)): R = mmul(R, B_)
    return R
def surjective(gs):
    G = {key(np.array([ONE, ZERO, ZERO, ONE]))}; fr = [np.array([ONE, ZERO, ZERO, ONE])]
    while fr and len(G) <= 600:
        nx = []
        for x_ in fr:
            for g_ in gs:
                y_ = mmul(x_, g_); ky = key(y_)
                if ky not in G: G.add(ky); nx.append(y_)
        fr = nx
    return len(G) > 600
def tr(Mx): return AT[Mx[0], Mx[3]]
TWO, MTWO = enc((2, 0)), enc((3, 0))
def bezout(p, q):
    for x_ in range(-abs(q) - 1, abs(q) + 2):
        for y_ in range(-abs(p) - 1, abs(p) + 2):
            if p * x_ + q * y_ == 1: return x_, y_
# the card's recipe
def neg(a): return ((-a[0]) % 5, (-a[1]) % 5)
w_reps = sorted({min(x_, neg(x_)) for x_ in els})
weil = [((2 * kmul(x_, x_)[0]) % 5, (2 * kmul(x_, x_)[1]) % 5) for x_ in w_reps]
planes = sorted({min(y_, neg(y_)) for y_ in weil if y_ != (0, 0)})
spin_w = [((3 * sum(s_ * y_[0] for s_, y_ in zip(sv, planes))) % 5, (3 * sum(s_ * y_[1] for s_, y_ in zip(sv, planes))) % 5)
          for sv in product((-1, 1), repeat=6)]
recipe_ok = (w_reps == [(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (1, 3), (1, 4), (2, 0), (2, 1), (2, 2), (2, 3), (2, 4)]
             and weil == [(0, 0), (4, 0), (1, 0), (2, 0), (1, 4), (3, 3), (3, 2), (1, 1), (3, 0), (2, 3), (4, 1), (4, 4), (2, 2)]
             and planes == [(1, 0), (1, 1), (1, 4), (2, 0), (2, 2), (2, 3)] and len(spin_w) == 64)
def d0(eps_m, eps_l, v, sheet):
    periph = lambda y_: ((8 * y_[0]) % 20, (8 * (v[0] * y_[0] + 2 * v[1] * y_[1])) % 20)
    smz, slz = (10 if eps_m == -1 else 0), (10 if eps_l == -1 else 0)
    odd = [((pm + smz + sg * 5 * sheet) % 20, (pl + slz) % 20) for y_ in spin_w for (pm, pl) in [periph(y_)] for sg in (-1, 1)]
    return max(odd.count((0, 10)), odd.count((10, 10))), len(odd)

# ---------------------------------------------------------------- the card's explicit data, copied from its text
M004_ALL_REPS = [((0, 1, 4, 5), (0, 12, 13, 1)), ((0, 1, 4, 5), (0, 13, 12, 4)), ((0, 1, 4, 7), (1, 4, 10, 16)), ((0, 1, 4, 7), (1, 14, 12, 12)), ((0, 1, 4, 13), (0, 6, 21, 16)), ((0, 1, 4, 13), (0, 21, 6, 14)), ((0, 1, 4, 14), (0, 7, 19, 21)), ((0, 1, 4, 14), (0, 19, 7, 9)), ((0, 1, 4, 18), (0, 6, 21, 19)), ((0, 1, 4, 18), (0, 21, 6, 11)), ((0, 1, 4, 19), (0, 8, 16, 24)), ((0, 1, 4, 19), (0, 16, 8, 6)), ((0, 1, 4, 20), (0, 12, 13, 1)), ((0, 1, 4, 20), (0, 13, 12, 4)), ((0, 1, 4, 22), (1, 4, 15, 11)), ((0, 1, 4, 22), (1, 13, 11, 17))]
M015_ALL_REPS = [((0, 1, 4, 6), (0, 6, 21, 24)), ((0, 1, 4, 6), (1, 19, 6, 11)), ((0, 1, 4, 7), (0, 4, 1, 10)), ((0, 1, 4, 8), (0, 1, 4, 15)), ((0, 1, 4, 9), (0, 6, 21, 9)), ((0, 1, 4, 9), (1, 16, 9, 16)), ((0, 1, 4, 12), (0, 12, 13, 19)), ((0, 1, 4, 13), (0, 13, 12, 14)), ((0, 1, 4, 17), (0, 12, 13, 14)), ((0, 1, 4, 18), (0, 13, 12, 19)), ((0, 1, 4, 21), (0, 21, 6, 9)), ((0, 1, 4, 21), (1, 9, 16, 16)), ((0, 1, 4, 22), (0, 4, 1, 15)), ((0, 1, 4, 23), (0, 1, 4, 10)), ((0, 1, 4, 24), (0, 21, 6, 24)), ((0, 1, 4, 24), (1, 6, 19, 11))]
S447_ALL_REPS = [((0, 1, 4, 0), (0, 7, 19, 1)), ((0, 1, 4, 0), (0, 8, 16, 1)), ((0, 1, 4, 0), (0, 16, 8, 1)), ((0, 1, 4, 0), (0, 19, 7, 1)), ((0, 1, 4, 0), (2, 6, 13, 4)), ((0, 1, 4, 0), (2, 9, 12, 4)), ((0, 1, 4, 0), (2, 12, 9, 4)), ((0, 1, 4, 0), (2, 13, 6, 4)), ((0, 1, 4, 0), (3, 6, 17, 3)), ((0, 1, 4, 0), (3, 9, 18, 3)), ((0, 1, 4, 0), (3, 17, 6, 3)), ((0, 1, 4, 0), (3, 18, 9, 3)), ((0, 1, 4, 0), (5, 1, 7, 21)), ((0, 1, 4, 0), (5, 4, 23, 21)), ((0, 1, 4, 0), (6, 1, 22, 20)), ((0, 1, 4, 0), (6, 4, 8, 20)), ((0, 1, 4, 6), (1, 4, 24, 7)), ((0, 1, 4, 9), (1, 1, 21, 22)), ((0, 1, 4, 11), (0, 4, 1, 12)), ((0, 1, 4, 14), (0, 1, 4, 17)), ((0, 1, 4, 16), (0, 4, 1, 17)), ((0, 1, 4, 19), (0, 1, 4, 12)), ((0, 1, 4, 21), (1, 4, 9, 22)), ((0, 1, 4, 24), (1, 1, 6, 7))]
M004_PAR = [((0, 1, 4, 14), (0, 7, 19, 21), 1, -1, (0, 3)), ((0, 1, 4, 14), (0, 19, 7, 9), -1, -1, (0, 3)), ((0, 1, 4, 19), (0, 8, 16, 24), -1, -1, (0, 2)), ((0, 1, 4, 19), (0, 16, 8, 6), 1, -1, (0, 2))]
M004_PAR_HALF2 = [((0, 1, 4, 14), (1, 14, 5, 20), 1, -1, (0, 3)), ((0, 1, 4, 14), (4, 5, 14, 5), -1, -1, (0, 3)), ((0, 1, 4, 19), (1, 5, 11, 5), 1, -1, (0, 2)), ((0, 1, 4, 19), (4, 11, 5, 20), -1, -1, (0, 2))]
M015_PAR = [((0, 1, 4, 7), (0, 4, 1, 10), -1, -1, (2, 1)), ((0, 1, 4, 8), (0, 1, 4, 15), 1, -1, (2, 4)), ((0, 1, 4, 22), (0, 4, 1, 15), -1, -1, (2, 4)), ((0, 1, 4, 23), (0, 1, 4, 10), 1, -1, (2, 1))]
M015_PAR_HALF2 = [((0, 1, 4, 7), (7, 13, 6, 8), -1, -1, (2, 1)), ((0, 1, 4, 8), (5, 5, 20, 10), 1, -1, (2, 4)), ((0, 1, 4, 22), (5, 20, 5, 10), -1, -1, (2, 4)), ((0, 1, 4, 23), (7, 6, 13, 8), 1, -1, (2, 1))]
S447_PAR = [((0, 1, 4, 11), (0, 4, 1, 12), 1, -1, (4, 1)), ((0, 1, 4, 14), (0, 1, 4, 17), -1, -1, (4, 4)), ((0, 1, 4, 16), (0, 4, 1, 17), 1, -1, (4, 4)), ((0, 1, 4, 19), (0, 1, 4, 12), -1, -1, (4, 1))]
S447_PAR_HALF2 = [((0, 1, 4, 11), (1, 6, 19, 11), 1, -1, (4, 1)), ((0, 1, 4, 14), (1, 9, 16, 16), -1, -1, (4, 4)), ((0, 1, 4, 16), (1, 16, 9, 16), 1, -1, (4, 4)), ((0, 1, 4, 19), (1, 19, 6, 11), -1, -1, (4, 1))]
SPIN_C = [((0, 0), 4), ((0, 1), 2), ((0, 2), 2), ((0, 3), 2), ((0, 4), 2), ((1, 0), 3), ((1, 1), 3), ((1, 2), 2), ((1, 3), 2), ((1, 4), 3), ((2, 0), 3), ((2, 1), 2), ((2, 2), 3), ((2, 3), 3), ((2, 4), 2), ((3, 0), 3), ((3, 1), 2), ((3, 2), 3), ((3, 3), 3), ((3, 4), 2), ((4, 0), 3), ((4, 1), 3), ((4, 2), 2), ((4, 3), 2), ((4, 4), 3)]
CARD_MULTISETS = {('m004', (0, 2), 1, 0): ({(0, 0): 12, (0, 4): 3, (0, 8): 3, (0, 12): 3, (0, 16): 3, (4, 0): 6, (4, 4): 6, (4, 8): 3, (4, 12): 3, (4, 16): 6, (8, 0): 6, (8, 4): 3, (8, 8): 6, (8, 12): 6, (8, 16): 3, (12, 0): 6, (12, 4): 3, (12, 8): 6, (12, 12): 6, (12, 16): 3, (16, 0): 6, (16, 4): 6, (16, 8): 3, (16, 12): 3, (16, 16): 6}, {(0, 2): 4, (0, 6): 4, (0, 10): 8, (0, 14): 4, (0, 18): 4, (4, 2): 4, (4, 6): 6, (4, 10): 6, (4, 14): 6, (4, 18): 4, (8, 2): 6, (8, 6): 4, (8, 10): 6, (8, 14): 4, (8, 18): 6, (12, 2): 6, (12, 6): 4, (12, 10): 6, (12, 14): 4, (12, 18): 6, (16, 2): 4, (16, 6): 6, (16, 10): 6, (16, 14): 6, (16, 18): 4}), ('m004', (0, 2), 1, 1): ({(0, 0): 8, (0, 4): 3, (0, 8): 3, (0, 12): 3, (0, 16): 3, (2, 0): 2, (2, 8): 2, (2, 12): 2, (4, 0): 4, (4, 4): 4, (4, 8): 3, (4, 12): 3, (4, 16): 4, (6, 0): 2, (6, 4): 2, (6, 16): 2, (8, 0): 4, (8, 4): 3, (8, 8): 4, (8, 12): 4, (8, 16): 3, (10, 0): 4, (12, 0): 4, (12, 4): 3, (12, 8): 4, (12, 12): 4, (12, 16): 3, (14, 0): 2, (14, 4): 2, (14, 16): 2, (16, 0): 4, (16, 4): 4, (16, 8): 3, (16, 12): 3, (16, 16): 4, (18, 0): 2, (18, 8): 2, (18, 12): 2}, {(1, 2): 2, (1, 6): 3, (1, 10): 3, (1, 14): 3, (1, 18): 2, (3, 2): 3, (3, 6): 2, (3, 10): 3, (3, 14): 2, (3, 18): 3, (5, 2): 2, (5, 6): 2, (5, 10): 4, (5, 14): 2, (5, 18): 2, (7, 2): 3, (7, 6): 2, (7, 10): 3, (7, 14): 2, (7, 18): 3, (9, 2): 2, (9, 6): 3, (9, 10): 3, (9, 14): 3, (9, 18): 2, (11, 2): 2, (11, 6): 3, (11, 10): 3, (11, 14): 3, (11, 18): 2, (13, 2): 3, (13, 6): 2, (13, 10): 3, (13, 14): 2, (13, 18): 3, (15, 2): 2, (15, 6): 2, (15, 10): 4, (15, 14): 2, (15, 18): 2, (17, 2): 3, (17, 6): 2, (17, 10): 3, (17, 14): 2, (17, 18): 3, (19, 2): 2, (19, 6): 3, (19, 10): 3, (19, 14): 3, (19, 18): 2}), ('m015', (2, 1), 1, 0): ({(0, 0): 12, (0, 4): 3, (0, 8): 3, (0, 12): 3, (0, 16): 3, (4, 0): 6, (4, 4): 3, (4, 8): 6, (4, 12): 3, (4, 16): 6, (8, 0): 6, (8, 4): 3, (8, 8): 3, (8, 12): 6, (8, 16): 6, (12, 0): 6, (12, 4): 6, (12, 8): 6, (12, 12): 3, (12, 16): 3, (16, 0): 6, (16, 4): 6, (16, 8): 3, (16, 12): 6, (16, 16): 3}, {(0, 2): 4, (0, 6): 4, (0, 10): 8, (0, 14): 4, (0, 18): 4, (4, 2): 4, (4, 6): 6, (4, 10): 6, (4, 14): 4, (4, 18): 6, (8, 2): 6, (8, 6): 6, (8, 10): 6, (8, 14): 4, (8, 18): 4, (12, 2): 4, (12, 6): 4, (12, 10): 6, (12, 14): 6, (12, 18): 6, (16, 2): 6, (16, 6): 4, (16, 10): 6, (16, 14): 6, (16, 18): 4}), ('s447', (4, 1), 1, 0): ({(0, 0): 12, (0, 4): 3, (0, 8): 3, (0, 12): 3, (0, 16): 3, (4, 0): 3, (4, 4): 6, (4, 8): 6, (4, 12): 3, (4, 16): 6, (8, 0): 3, (8, 4): 3, (8, 8): 6, (8, 12): 6, (8, 16): 6, (12, 0): 3, (12, 4): 6, (12, 8): 6, (12, 12): 6, (12, 16): 3, (16, 0): 3, (16, 4): 6, (16, 8): 3, (16, 12): 6, (16, 16): 6}, {(0, 2): 4, (0, 6): 4, (0, 10): 8, (0, 14): 4, (0, 18): 4, (4, 2): 4, (4, 6): 6, (4, 10): 4, (4, 14): 6, (4, 18): 6, (8, 2): 6, (8, 6): 6, (8, 10): 4, (8, 14): 4, (8, 18): 6, (12, 2): 6, (12, 6): 4, (12, 10): 4, (12, 14): 6, (12, 18): 6, (16, 2): 6, (16, 6): 6, (16, 10): 4, (16, 14): 6, (16, 18): 4}), ('s447', (4, 1), 1, 1): ({(0, 0): 8, (0, 4): 3, (0, 8): 3, (0, 12): 3, (0, 16): 3, (2, 4): 2, (2, 8): 2, (2, 12): 2, (4, 0): 3, (4, 4): 4, (4, 8): 4, (4, 12): 3, (4, 16): 4, (6, 4): 2, (6, 12): 2, (6, 16): 2, (8, 0): 3, (8, 4): 3, (8, 8): 4, (8, 12): 4, (8, 16): 4, (10, 0): 4, (12, 0): 3, (12, 4): 4, (12, 8): 4, (12, 12): 4, (12, 16): 3, (14, 4): 2, (14, 8): 2, (14, 16): 2, (16, 0): 3, (16, 4): 4, (16, 8): 3, (16, 12): 4, (16, 16): 4, (18, 8): 2, (18, 12): 2, (18, 16): 2}, {(1, 2): 3, (1, 6): 3, (1, 10): 2, (1, 14): 3, (1, 18): 2, (3, 2): 3, (3, 6): 3, (3, 10): 2, (3, 14): 2, (3, 18): 3, (5, 2): 2, (5, 6): 2, (5, 10): 4, (5, 14): 2, (5, 18): 2, (7, 2): 3, (7, 6): 2, (7, 10): 2, (7, 14): 3, (7, 18): 3, (9, 2): 2, (9, 6): 3, (9, 10): 2, (9, 14): 3, (9, 18): 3, (11, 2): 3, (11, 6): 3, (11, 10): 2, (11, 14): 3, (11, 18): 2, (13, 2): 3, (13, 6): 3, (13, 10): 2, (13, 14): 2, (13, 18): 3, (15, 2): 2, (15, 6): 2, (15, 10): 4, (15, 14): 2, (15, 18): 2, (17, 2): 3, (17, 6): 2, (17, 10): 2, (17, 14): 3, (17, 18): 3, (19, 2): 2, (19, 6): 3, (19, 10): 2, (19, 14): 3, (19, 18): 3})}
# ---------------------------------------------------------------- SL(2, F_25): every surjection
assert sum(csize) == 15600 and len(reps) == 29
def minimal_bezout(p, q):
    best = None
    for x_ in range(-40, 41):
        for y_ in range(-40, 41):
            if p * x_ + q * y_ == 1 and (best is None or abs(x_) + abs(y_) < abs(best[0]) + abs(best[1])): best = (x_, y_)
    return best
def ratio(Nm, Nl):
    for c in range(25):
        if all(MT[c, Nm[j]] == Nl[j] for j in range(4)): return els[c]
    return None
def unipart(Mx, eps):
    e_ = enc((eps % 5, 0)); I_ = [ONE, ZERO, ZERO, ONE]
    return np.array([AT[MT[e_, Mx[j]], NEG[I_[j]]] for j in range(4)])
def classify(name, a_, b_):
    m = MAN[name]; wm, wl = res[name]["wind"]; bx, by = minimal_bezout(wm, wl)
    Mm = evalF(m["meridian"], a_[None, :], b_[None, :])[0]; Ll = evalF(m["longitude"], a_[None, :], b_[None, :])[0]
    mh = mmul(mpow(Mm, bx), mpow(Ll, by)); lh = mmul(mpow(Mm, -wl), mpow(Ll, wm))
    if tr(Mm) not in (TWO, MTWO): return None
    em = 1 if tr(mh) == TWO else -1; el = 1 if tr(lh) == TWO else (-1 if tr(lh) == MTWO else 0)
    return em, el, ratio(unipart(mh, em), unipart(lh, el)), int(tr(lh))
SHEETS = (0,) if CONTROL else (0, 1)
def registers(v, em, el, sheet):
    if CONTROL: sheet = 0
    periph = lambda y_: ((8 * y_[0]) % 20, (8 * (v[0] * y_[0] + 2 * v[1] * y_[1])) % 20)
    smz, slz = (10 if em == -1 else 0), (10 if el == -1 else 0)
    vec = [periph(w_) for w_ in weil] + [(0, 0), ((10 * sheet) % 20, 0), ((10 * sheet) % 20, 0)]
    even = collections.Counter(((vec[i][0] + vec[j][0]) % 20, (vec[i][1] + vec[j][1]) % 20) for i in range(16) for j in range(i + 1, 16))
    odd = collections.Counter(((pm + smz + sg * 5 * sheet) % 20, (pl + slz) % 20) for y_ in spin_w for (pm, pl) in [periph(y_)] for sg in (-1, 1))
    counts = (sum(c for (a, b), c in even.items() if b == 0), even[(0, 0)], sum(c for (a, b), c in odd.items() if b == 10), odd[(0, 10)], odd[(10, 10)])
    return even, odd, counts
import collections
SLR = {}
for name in ("m004", "m015", "s447"):
    m = MAN[name]; R = m["relators"][0]
    total = 0; par = 0; parcls = collections.Counter(); lon_tr = set()
    for a_, sz in zip(reps, csize):
        Rv = evalF(R, np.broadcast_to(a_, SL.shape), SL)
        hit = np.nonzero((Rv[:, 0] == ONE) & (Rv[:, 1] == ZERO) & (Rv[:, 2] == ZERO) & (Rv[:, 3] == ONE))[0]
        for i in hit:
            b_ = SL[i]
            if not surjective([a_, b_]): continue
            total += sz
            c_ = classify(name, a_, b_)
            if c_ is None: continue
            par += sz; parcls[c_[:3]] += sz; lon_tr.add(c_[3])
    SLR[name] = dict(total=total, par=par, parcls=parcls, lon_tr=lon_tr)
    print("SL(2, F_25) %s: surjections %d = %s x 15600; parabolic %d = %s x 15600; (eps_m, eps_l, r): %s; tr(lon_hom) values %s"
          % (name, total, total / 15600, par, par / 15600, {k: v / 15600 for k, v in sorted(parcls.items())}, sorted(lon_tr)), flush=True)
# ---------------------------------------------------------------- the card's lists
def arr(t_): return np.array(t_, dtype=np.int64)
def is_surj(name, pair):
    a_, b_ = arr(pair[0]), arr(pair[1]); R = MAN[name]["relators"][0]
    Rv = evalF(R, a_[None, :], b_[None, :])[0]
    return list(Rv) == [ONE, ZERO, ZERO, ONE] and surjective([a_, b_])
def triple(pair):
    a_, b_ = arr(pair[0]), arr(pair[1]); return (int(tr(a_)), int(tr(b_)), int(tr(mmul(a_, b_))))
GL4 = np.array(list(product(range(25), repeat=4)), dtype=np.int64)
SQUARES = {int(MT[x, x]) for x in range(1, 25)}
def intertwiner_dets(p1, p2):
    a1, b1, a2, b2 = (np.broadcast_to(arr(x), GL4.shape) for x in (p1[0], p1[1], p2[0], p2[1]))
    okm = np.all(mmul(GL4, a1) == mmul(a2, GL4), axis=1) & np.all(mmul(GL4, b1) == mmul(b2, GL4), axis=1)
    G_ = GL4[okm]
    dets = {int(AT[MT[g[0], g[3]], NEG[MT[g[1], g[2]]]]) for g in G_}
    return dets - {0}
lists_ok = True; info = {}
for name, A_, P1, P2 in (("m004", M004_ALL_REPS, M004_PAR, M004_PAR_HALF2), ("m015", M015_ALL_REPS, M015_PAR, M015_PAR_HALF2),
                         ("s447", S447_ALL_REPS, S447_PAR, S447_PAR_HALF2)):
    a_ok = all(is_surj(name, pr) for pr in A_) and len({triple(pr) for pr in A_}) == len(A_) == SLR[name]["total"] // 15600 and SLR[name]["total"] % 15600 == 0
    b_ok = True; split_ok = True
    for (aa, bb, e1, e2, r_) in list(P1) + list(P2):
        b_ok &= is_surj(name, (aa, bb)) and classify(name, arr(aa), arr(bb))[:3] == (e1, e2, tuple(r_))
    for (a2, b2, em2, el2, rr2) in P2:              # the card lists the halves in its own order: pair by trace triple
        mates = [x for x in P1 if triple((x[0], x[1])) == triple((a2, b2))]
        if len(mates) != 1: split_ok = False; continue
        a1, b1, em, el, rr = mates[0]
        dets = intertwiner_dets((a1, b1), (a2, b2))
        split_ok &= (em, el, tuple(rr)) == (em2, el2, tuple(rr2)) and len(dets) > 0 and not (dets & SQUARES)
    b_ok &= len({triple((x[0], x[1])) for x in P1}) == 4 == SLR[name]["par"] // 15600
    info[name] = (a_ok, b_ok, split_ok)
    lists_ok &= a_ok and b_ok and split_ok
spinC = collections.Counter(spin_w)
c_ok = dict(spinC) == {tuple(k): v for k, v in SPIN_C}
print("card's lists (A all surjections, B parabolic with eps and r, B halves distinct SL orbits) per root: %s; (C) spin-weight multiset: %s" % (info, c_ok))
# ---------------------------------------------------------------- the registers
mult_ok = True; cnts = {}
for (name, r_, em, sheet), (ev_c, od_c) in CARD_MULTISETS.items():
    ev, od, ct = registers(r_, em, -1, sheet)
    same = dict(ev) == ev_c and dict(od) == od_c
    mult_ok &= same; cnts[(name, sheet)] = ct
    print("registers %s r = %s eps_m = %+d sheet %d: the card's 120 + 128 multisets reproduce: %s; counts (lon_gauge, torus_gauge, lon_spin, periodic, antiperiodic) %s"
          % (name, r_, em, sheet, same, ct))
d0s = {}
for name in SLR:
    for (em, el, r_), _ in SLR[name]["parcls"].items():
        for sheet in ((0, 1) if (res[name]["dm1"] % 5 == 0) else (0,)):
            ev, od, ct = registers(r_, em, el, sheet)
            d0s.setdefault((name, sheet), set()).add(max(ct[3], ct[4]))
print("d_0 by (root, sheet) over every parabolic class: %s" % {k: sorted(v) for k, v in sorted(d0s.items())})
ok["topology"] = (abs(res["s447"]["mahler"] - mp.mpf("1.447258819735331")) < mp.mpf(10) ** -14 and res["m015"]["mahler"] == 2
                  and abs(res["m004"]["mahler"] - (3 + mp.sqrt(5)) / 2) < mp.mpf(10) ** -40 and res["m015"]["dm1"] == 7
                  and not res["m015"]["fibred"] and res["m015"]["ends"] == (2, 2) and res["m015"]["alex"][-1] == 2
                  and res["s447"]["fibred"] and res["s447"]["genus"] == 9 and res["s447"]["wind"] == (11, 13)
                  and res["m004"]["fibred"] and res["m004"]["genus"] == 1)
ok["finite targets"] = (all(surj[("m015", g)] == 0 for g in ("D_5", "2T", "2O")) and surj[("m004", "D_5")] > 0 and surj[("s447", "D_5")] > 0
                        and lon_orders["m004"] == [2] and lon_orders["s447"] == [1])
ok["SL(2, F_25)"] = ([SLR[n]["total"] // 15600 for n in ("m004", "m015", "s447")] == [16, 16, 24]
                     and all(SLR[n]["par"] == 4 * 15600 and SLR[n]["lon_tr"] == {int(MTWO)} for n in SLR) and lists_ok and c_ok and recipe_ok)
ok["registers"] = (mult_ok and cnts[("m004", 0)] == (36, 12, 32, 8, 0) and cnts[("m004", 1)] == (36, 8, 32, 0, 0) and cnts[("m015", 0)] == (36, 12, 32, 8, 0)
                   and cnts[("s447", 0)] == (24, 12, 24, 8, 0) and cnts[("s447", 1)] == (24, 8, 24, 0, 0)
                   and d0s.get(("m004", 0)) == {8} and d0s.get(("m004", 1)) == {0} and d0s.get(("s447", 0)) == {8} and d0s.get(("s447", 1)) == {0}
                   and d0s.get(("m015", 0)) == {8} and ("m015", 1) not in d0s)
print("DECISIVE: the census presentations are main's: %s; Mahler s447 < m015 < m004 (1.447258819735331 < 2 < phi^2), |Delta(-1)| = 7 on m015,"
      " m015 not fibred (endpoints (2, 2)), s447 fibred of genus 9 with winding (11, 13), m004 of genus 1: %s" % (ok["inputs"], ok["topology"]))
print("DECISIVE: m015 has no D_5, 2T or 2O surjection while m004 and s447 surject onto D_5, and lon_hom's 2T order is 2 on m004 and 1 on s447: %s" % ok["finite targets"])
print("DECISIVE: SL(2, F_25) surjections form 16, 16, 24 free PGL orbits with 4 parabolic each and tr(lon_hom) = -2 throughout; the card's lists (A), (B)"
      " and (C) reproduce, its B halves being distinct SL orbits: %s" % ok["SL(2, F_25)"])
print("DECISIVE: the card's 248-mode multisets reproduce entry by entry, with counts (36,12,32,8,0)/(36,8,32,0,0) on m004, (36,12,32,8,0) on m015,"
      " (24,12,24,8,0)/(24,8,24,0,0) on s447, and d_0 = 8 -> 0 on m004 and s447 and 8 on m015 over every parabolic class: %s" % ok["registers"])
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every claim reproduces, the card's explicit data included" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
