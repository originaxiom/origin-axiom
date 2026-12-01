"""Peer check of Q0157 (card at 787d3f298), by fam1-v1-unset-03, the web seat: roadmap step 4's three-root baseline
(m004, 5_2 = m015, s447), its topological, finite-group, parabolic and geometric parts in part. Q0157 refiles Q0144;
this seat checked neither Q0144 nor its note. It did check the companion Q0146 on the same three manifolds (PEER_Q0146,
today): several functions here are copied from that check's and from PEER_Q0140's scripts, as this seat's own code.

INPUT. This seat's own SnapPy 3.3.2 imports, not main's frozen census (which this seat does not open): the census
import (relays/chat1_2026-12-01_census_import, presentations, peripheral words, H_1; hash pinned) and q0157_snappy.json
(q0157_extract.py: the three triangulations' gluing equations and shapes; hash pinned).

DEFINITIONS, the card's (lines 46 to 56, unmasked). chi: a -> -e_b(r), b -> e_a(r); b = gcd(chi(m), chi(l)); the
rational longitude lambda_0 = (chi(l)/b) m - (chi(m)/b) l and a dual meridian mu_0 with chi(mu_0) = b (here
mu_0 = m^p l^q, p chi(m) + q chi(l) = b, least |p| + |q|); Delta normalised with positive leading coefficient (here
by the Fox derivative over (t^|chi(other)| - 1)/(t - 1), as in PEER_Q0146); |H_1(Sigma_k)| = |Res(Delta, t^k - 1)|;
Mahler measure; Brown's endpoint test after a Nielsen change, fibre genus (k_max - k_min + 1 - b)/2 read as span/2
with b = 1; D_p (order 2p), BD_p (order 4p, j^2 = -1); 2T = SL(2, F_3), 2O (here unit quaternions), 2I = SL(2, F_5);
"classes" read as surjections over |Aut(G)| = 24, 48, 120 (Aut acts freely; PEER_Q0132's referee counted |Aut| by
brute force); full-2D parabolic SL(2, F_25) hits: rho(m) = s_m [[1, 1], [0, 1]], rho(l) = s_l [[1, tau], [0, 1]], tau
outside F_5, onto SL(2, F_25), counted up to conjugation by the upper unipotents (as in PEER_Q0139); the spin signs
s(mu_0), s(lambda_0) the signs of rho(mu_0), rho(lambda_0) (+-1 times a unipotent). lock_248, this seat's reading
(the card does not define it beyond Q0138's words): a hit and a BD_5 surjection with H_per = C_4 exist with alpha !=
beta, alpha = (1_{s(mu_0) = -1}, 1_{s(lambda_0) = -1}), beta = (1_{ord rho(mu_0) = 4}, 1_{ord rho(lambda_0) = 4}).
Geometry: Newton at 400 digits on the gluing equations; each shape's minimal polynomial by PSLQ (degree at most 16,
coefficients to 10^40) on Re(z^k) + e Im(z^k); the shape field's degree read as the largest shape's degree (a lower
bound; equal when one shape generates); r_1 its real roots; volume sum D(z_j), D the Bloch-Wigner dilogarithm; the cusp
modulus as in PEER_Q0140 (d log hol(l) / d log hol(m), in the upper half-plane), reduced and folded, and its gap.

CONDITION (written before any run; each W holds or the verdict is False):
W0 both inputs' hashes are pinned; the three are two-generator with H_1 = Z and b = 1.
W1 Delta(m004) = t^2 - 3t + 1, monic, fibred of genus 1; Delta(m015) = 2t^2 - 3t + 2, leading coefficient 2, not
   fibred with endpoints (2, 2); s447 fibred of genus 9, Delta monic of degree 18 = (t^2 - t + 1) x (degree 16,
   irreducible); |Res(Delta, t^k - 1)| for k = 2..7: m004 [5, 16, 45, 121, 320, 841], m015 [7, 25, 63, 121, 175, 169],
   s447 0 at k = 6; Mahler measures, to 1e-12, 2.6180339887499 and 2.0, and s447 below both.
W2 surjection counts D_3/BD_3, D_5/BD_5, D_7/BD_7: m004 (0/0, 20/40, 0/0), m015 (0/0, 0/0, 42/84), s447 (6/12, 20/40,
   0/0); every BD_p surjection has H_per = C_4; 2T classes (2, 0, 2), 2O classes (0, 0, 3), 2I classes (0, 2, 2).
W3 each manifold has exactly 4 hits; s(lambda_0) = -1 on all of them; s(mu_0) takes both signs on each manifold;
   lock_248 = (True, False, True) for (m004, m015, s447).
W4 shape-field degrees 2, 3, 14 with r_1 = 0, 1, 2; only m004's is imaginary quadratic; volumes 2.02988321282,
   2.82812208833, 4.76570899853 (to 1e-10); m004's tau_FD on the boundary (gap below 1e-100), m015's and s447's gaps
   above 1e-3.
Reported, not judged: s447's |Res(Delta, t^k - 1)| for k = 2..7; the hits' (s(mu_0), s(lambda_0)); lock_248 with
SnapPy's (m, l) in place of (mu_0, lambda_0); each tau_FD.

PLANTS (one wrong input per condition; --plant W# runs that one and exits 1 if caught; --control runs all and exits 1
if every plant is caught): W1 chi(b)'s sign flipped. W2 BD_p's j^2 = +1. W3 s(lambda_0) read off SnapPy's longitude.
W4 the Bloch-Wigner term arg(1 - z) log|z| dropped. W0 has no plant.

NOT CHECKED HERE: Ad(2T) Fox cohomology and J2* (this seat's PEER_Q0047 did those for m004 and s447); 2O's mod-27
metaplectic lifts (tilde_G_3, hat_G_3: not defined in the card's visible text beyond their orders); the symbolic
Q[X]/(P_M(X)) certification and the 420-digit claim; the certified SL(18, Z) monodromy matrix; the frozen file; B704,
P-374, P-885, P-886, P-887; the card's controls, float count and seal chain.

PRIOR, before the run: W1 and most of W2 from PEER_Q0146 (today: Delta, Mahler, Brown, D_5 = 20, 2T, 2O, 2I counts,
tr rho(lon_hom) = -2) and classical facts (4_1, 5_2); D_3, D_7 and the BD counts by the branched-cover rule (D_p
needs p | |Delta(-1)|); W4's m004 values classical, s447's shape field degree 14 from PEER_Q0047, the gaps from
PEER_Q0140 and Q0126 (tau_FD of m004, s447); W3's count of 4 unknown here for m004, m015, s447. WHAT THIS SEAT KNEW
BEFORE: those notes; this seat's roadmap relays (5_2, s447); its S03 card (A106); the card via the mask. Not blind to
the mass ratios (W-L1); nothing here uses them.

RUNS. Run 1 (run1/) computed the cusp modulus at 60 digits and tested m004's gap below 1e-50, not the 1e-100 written
in W4 (its gap 1.5e-61); the cold referee found it, and its post-hoc diagnostic at 120 digits gave 2.6e-121 (known
before run 2). Run 2 changes only that: the modulus at 150 digits, the test at 1e-100 as written. The definitions'
PSLQ bound "10^40" is a slip of this docstring: the code uses 10^20 (enough at 400 digits) in both runs.

Decisive lines print booleans, counts and exact values only (volumes and Mahler measures rounded to 11 decimals).
"""
import hashlib
import itertools
import json
import math
import pathlib
import sys

import mpmath as mp
import sympy as sp

mp.mp.dps = 60
HERE = pathlib.Path(__file__).resolve().parent
CEN = HERE.parent / "chat1_2026-12-01_census_import" / "census_snappy.json"
CEN_SHA = "57379c1eabedb3f1280d2ee7ba5daec4e642c706547a54644f8063a6b9c89617"
SNAP = HERE / "q0157_snappy.json"
SNAP_SHA = "81cb40df811a909a13e11c83f0251442397db87a9b5c9a33803416e9bc764693"
NAMES = ["m004", "m015", "s447"]
PLANT = sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == "--plant" else None
CONTROL = len(sys.argv) > 1 and sys.argv[1] == "--control"
I = mp.mpc(0, 1)


def esum(w, g):
    return w.count(g) - w.count(g.upper())


def alpha_of(R, mer, plant=None):
    ra, rb = esum(R, "a"), esum(R, "b")
    al = (-rb, ra)
    if plant == "W1":
        al = (-rb, -ra)
    if al[0] * esum(mer, "a") + al[1] * esum(mer, "b") < 0:
        al = (-al[0], -al[1])
    return al


def aval(w, al):
    return al[0] * esum(w, "a") + al[1] * esum(w, "b")


# ---------------- Laurent polynomials as dicts exponent -> integer
def fox(R, g, al):
    out = {}
    pre = 0
    for ch in R:
        if ch == g:
            out[pre] = out.get(pre, 0) + 1
        step = al[0] if ch.lower() == "a" else al[1]
        step = step if ch.islower() else -step
        if ch == g.upper():
            out[pre + step] = out.get(pre + step, 0) - 1
        pre += step
    return {k: v for k, v in out.items() if v}


def to_poly(d):
    lo = min(d)
    hi = max(d)
    return [d.get(k, 0) for k in range(lo, hi + 1)]  # ascending


def pdiv(num, den):
    num = num[:]
    q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = num[i + len(den) - 1]
        if c % den[-1]:
            return None
        q[i] = c // den[-1]
        for j, dc in enumerate(den):
            num[i + j] -= q[i] * dc
    if any(num[:len(den) - 1]):
        return None
    return q


def alexander(R, mer, plant=None):
    al = alpha_of(R, mer, plant)
    g, other = ("a", al[1]) if al[1] != 0 else ("b", al[0])
    num = to_poly(fox(R, g, al))
    n = abs(other)
    den = [1] * n  # (t^n - 1)/(t - 1)
    q = pdiv(num, den)
    if q is None:
        return None
    while q and q[0] == 0:
        q = q[1:]
    while q and q[-1] == 0:
        q = q[:-1]
    if q and q[-1] < 0:
        q = [-c for c in q]
    return q


def mahler(p):
    if len(p) == 1:
        return mp.mpf(abs(p[0]))
    roots = mp.polyroots(list(reversed(p)), maxsteps=400, extraprec=200)
    m = mp.mpf(abs(p[-1]))
    for z in roots:
        if abs(z) > 1:
            m *= abs(z)
    return m


# ---------------- Brown's criterion
def inv_word(w):
    return [(g, -e) for (g, e) in reversed(w)]


def reduce_word(w):
    out = []
    for g, e in w:
        if out and out[-1][0] == g and out[-1][1] == -e:
            out.pop()
        else:
            out.append((g, e))
    return out


def cyc_reduce(w):
    w = reduce_word(w)
    while len(w) > 1 and w[0][0] == w[-1][0] and w[0][1] == -w[-1][1]:
        w = w[1:-1]
    return w


def wpow_l(w, k):
    return w * k if k >= 0 else inv_word(w) * (-k)


def sub_sym(word, i, repl):
    out = []
    for s_, e in word:
        if s_ == i:
            out += repl if e == 1 else inv_word(repl)
        else:
            out.append((s_, e))
    return reduce_word(out)


def brown(R, mer, plant=None):
    al = alpha_of(R, mer)
    basis = [[("a", 1)], [("b", 1)]]  # current free basis, as words in a, b
    vals = [al[0], al[1]]
    expr = {"a": [(0, 1)], "b": [(1, 1)]}  # a and b as words in the current basis's symbols 0, 1
    while vals[0] != 0 and vals[1] != 0:
        i, j = (0, 1) if abs(vals[0]) >= abs(vals[1]) else (1, 0)
        k = int(vals[i] / vals[j])
        basis[i] = reduce_word(basis[i] + wpow_l(basis[j], -k))   # new B_i = B_i B_j^-k
        vals[i] -= k * vals[j]
        for g in expr:                                            # old B_i = new B_i B_j^k
            expr[g] = sub_sym(expr[g], i, [(i, 1)] + wpow_l([(j, 1)], k))
    xi = 0 if vals[0] == 0 else 1
    ti = 1 - xi
    if vals[ti] < 0:
        basis[ti] = inv_word(basis[ti])
        vals[ti] = -vals[ti]
        for g in expr:
            expr[g] = sub_sym(expr[g], ti, [(ti, -1)])
    assert vals[ti] == 1
    names = {xi: "x", ti: "t"}
    # sanity: the basis words substituted into expr give back a and b
    for g in expr:
        back = []
        for s_, e in expr[g]:
            back += basis[s_] if e == 1 else inv_word(basis[s_])
        assert reduce_word(back) == [(g, 1)]
    Rw = [(ch.lower(), 1 if ch.islower() else -1) for ch in R]
    rew = []
    for g, e in Rw:
        piece = [(names[s_], ee) for s_, ee in expr[g]]
        rew += piece if e == 1 else inv_word(piece)
    rew = cyc_reduce(rew)
    lev = 0
    levels = []
    for g, e in rew:
        if g == "t":
            lev += e
        else:
            levels.append(lev)
    if lev != 0:
        return False, -1, (0, 0)
    kmin, kmax = min(levels), max(levels)
    cmin, cmax = levels.count(kmin), levels.count(kmax)
    return cmin == 1 and cmax == 1, kmax - kmin, (cmin, cmax)


# ---------------- finite groups
# ---------------- finite groups
def closure(gens, mul, ident):
    seen = {ident}
    frontier = [ident]
    while frontier:
        nxt = []
        for g in frontier:
            for h in gens:
                p = mul(g, h)
                if p not in seen:
                    seen.add(p)
                    nxt.append(p)
        frontier = nxt
    return seen


def group_from(gens, mul, ident):
    return sorted(closure(gens, mul, ident))


def ev(word, im, mul, inv):
    out = None
    for ch in word:
        g = im[ch.lower()] if ch.islower() else inv[im[ch.lower()]]
        out = g if out is None else mul(out, g)
    return out


def surj(R, mer, lon, els, mul, ident):
    inv = {}
    for x in els:
        for y in els:
            if mul(x, y) == ident:
                inv[x] = y
                break
    n = len(els)
    count = 0
    orbits = set()
    lon_orders = set()
    for a in els:
        for b in els:
            im = {"a": a, "b": b}
            if ev(R, im, mul, inv) != ident:
                continue
            if len(closure([a, b], mul, ident)) != n:
                continue
            count += 1
            orbits.add(min((mul(mul(g, a), inv[g]), mul(mul(g, b), inv[g])) for g in els))
            L = ev(lon, im, mul, inv)
            k, p = 1, L
            while p != ident:
                p = mul(p, L)
                k += 1
            lon_orders.add(k)
    return count, len(orbits), sorted(lon_orders)


def m3(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return ((a * e + b * g) % 3, (a * f + b * h) % 3, (c * e + d * g) % 3, (c * f + d * h) % 3)


def m5(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return ((a * e + b * g) % 5, (a * f + b * h) % 5, (c * e + d * g) % 5, (c * f + d * h) % 5)


def sl2(p):
    return [x for x in itertools.product(range(p), repeat=4) if (x[0] * x[3] - x[1] * x[2]) % p == 1]


# binary octahedral as unit quaternions with coordinates in (1/2) Z[sqrt 2]: entries as pairs (u, v) = (u + v sqrt2)/2
def qmul(p, q):
    def m(x, y):  # ((x0 + x1 r)/2)((y0 + y1 r)/2) = (x0 y0 + 2 x1 y1 + (x0 y1 + x1 y0) r)/4 -> keep as /2 by halving
        return (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])

    def add(*xs):
        return (sum(x[0] for x in xs), sum(x[1] for x in xs))

    def neg(x):
        return (-x[0], -x[1])

    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    r = (add(m(a1, a2), neg(m(b1, b2)), neg(m(c1, c2)), neg(m(d1, d2))),
         add(m(a1, b2), m(b1, a2), m(c1, d2), neg(m(d1, c2))),
         add(m(a1, c2), neg(m(b1, d2)), m(c1, a2), m(d1, b2)),
         add(m(a1, d2), m(b1, c2), neg(m(c1, b2)), m(d1, a2)))
    return tuple((x[0] // 2, x[1] // 2) for x in r)  # product of halves is /4; store as /2


def two_o():
    one = ((2, 0), (0, 0), (0, 0), (0, 0))
    i = ((0, 0), (2, 0), (0, 0), (0, 0))
    w = ((1, 0), (1, 0), (1, 0), (1, 0))      # (1 + i + j + k)/2
    s = ((0, 1), (0, 1), (0, 0), (0, 0))      # (1 + i)/sqrt 2
    els = group_from([i, w, s], qmul, one)
    return els, qmul, one


def prod_row(row, z):
    A, B, c = row
    p = mp.mpc(1)
    for j, zj in enumerate(z):
        p *= zj ** A[j] * (1 - zj) ** B[j]
    return p


def grad_row(row, z):
    A, B, _ = row
    return [A[j] / z[j] - B[j] / (1 - z[j]) for j in range(len(z))]


def solve(m, plant=None):
    n = m["tetrahedra"]
    eqs = m["equations"]
    edges, mer, lon = eqs[:n], eqs[n], eqs[n + 1]
    z = [mp.mpc(mp.mpf(a), mp.mpf(b)) for a, b in m["shapes"]]
    system = edges[:-1] + [[mer[0], mer[1], -mer[2] if plant == "C1" else mer[2]]]
    try:
        for _ in range(80):
            F = [prod_row(r, z) - r[2] for r in system]
            if max(abs(x) for x in F) < mp.mpf(10) ** -165:
                break
            J = mp.matrix(n, n)
            for i, r in enumerate(system):
                p = prod_row(r, z)
                g = grad_row(r, z)
                for j in range(n):
                    J[i, j] = p * g[j]
            d = mp.lu_solve(J, mp.matrix(F))
            z = [z[j] - d[j] for j in range(n)]
        res = max(abs(prod_row(r, z) - r[2]) for r in eqs[:n + 2])
    except (ZeroDivisionError, ValueError):
        res = mp.inf
    return z, res


def cusp_tau(m, z, plant=None):
    n = m["tetrahedra"]
    eqs = m["equations"]
    E = mp.matrix(n, n)
    for i in range(n):
        g = grad_row(eqs[i], z)
        for j in range(n):
            E[i, j] = g[j]
    U, S, V = mp.svd_c(E)  # E = U diag(S) V; the kernel is the conjugate of V's row of the least singular value
    idx = min(range(n), key=lambda i: abs(S[i]))
    svs = sorted(abs(S[i]) for i in range(n))
    delta = [V[idx, k].conjugate() for k in range(n)]
    gm = grad_row(eqs[n], z)
    gl = [I * x for x in gm] if plant == "C3" else grad_row(eqs[n + 1], z)
    tau = sum(gl[j] * delta[j] for j in range(n)) / sum(gm[j] * delta[j] for j in range(n))
    if tau.imag < 0:  # run 2: the ratio comes out as conj of SnapPy's cusp shape, its mirror; -tau keeps the
        tau = -tau  # mirror (the fold identifies it with SnapPy's torus) and puts it in the upper half-plane
    rank_ok = svs[0] < mp.mpf(10) ** -140 and (n == 1 or svs[1] > mp.mpf(10) ** -10)
    return tau, rank_ok


def reduce_fd(tau):
    eps = mp.mpf(10) ** -120
    for _ in range(1000):
        tau = tau - mp.nint(tau.real)
        if abs(tau) < 1 - eps:
            tau = -1 / tau
        else:
            break
    if tau.real < 0:
        tau = -tau.conjugate()
    return tau


def gap(t):
    return min(t.real, mp.mpf(1) / 2 - t.real, abs(t) - 1)


def quadratic(zv):
    a = mp.pslq([mp.mpf(1), 2 * zv.real], maxcoeff=10 ** 30, maxsteps=10 ** 6)
    b = mp.pslq([mp.mpf(1), abs(zv) ** 2], maxcoeff=10 ** 30, maxsteps=10 ** 6)
    return a is not None and b is not None


STATE = {}


# ---------------- new for Q0157
def chi_card(R):
    return (-esum(R, "b"), esum(R, "a"))


def bezout(x, y):
    best = None
    for p in range(-60, 61):
        for q in range(-60, 61):
            if p * x + q * y == math.gcd(x, y) and (best is None or abs(p) + abs(q) < abs(best[0]) + abs(best[1])):
                best = (p, q)
    return best


def wpow(word, k):
    if k >= 0:
        return word * k
    inv = "".join(ch.swapcase() for ch in reversed(word))
    return inv * (-k)


def peripheral(R, mer, lon):
    ch = chi_card(R)
    cm, cl = aval(mer, ch), aval(lon, ch)
    b = math.gcd(cm, cl)
    p, q = bezout(cm, cl)
    mu0 = wpow(mer, p) + wpow(lon, q)
    lam0 = wpow(mer, cl // b) + wpow(lon, -(cm // b))
    return b, mu0, lam0, (cm, cl)


def alex_sym(D):
    t = sp.Symbol("t")
    return sp.Poly(sum(c * t ** i for i, c in enumerate(D)), t), t


# finite groups: dihedral and binary dihedral of odd p
def dih(p, binary, plant=None):
    mod_e = 4 if binary and plant != "W2" else 2

    def mul(x, y):
        return ((x[0] + (1 if x[1] % 2 == 0 else -1) * y[0]) % p, (x[1] + y[1]) % mod_e)
    return [(a, e) for a in range(p) for e in range(mod_e)], mul, (0, 0)


def surj_periph(R, words, els, mul, ident):
    inv = {}
    for x in els:
        for y in els:
            if mul(x, y) == ident:
                inv[x] = y
                break
    out = []
    n = len(els)
    for a in els:
        for b in els:
            im = {"a": a, "b": b}
            if ev(R, im, mul, inv) != ident:
                continue
            if len(closure([a, b], mul, ident)) != n:
                continue
            out.append([ev(w, im, mul, inv) for w in words])
    return out, inv


def order_of(x, mul, ident):
    k, p = 1, x
    while p != ident:
        p = mul(p, x)
        k += 1
    return k


# SL(2, F_25)
FE = [(a, b) for b in range(5) for a in range(5)]
FI = {x: i for i, x in enumerate(FE)}
FM = [[FI[((x[0] * y[0] + 2 * x[1] * y[1]) % 5, (x[0] * y[1] + x[1] * y[0]) % 5)] for y in FE] for x in FE]
FA = [[FI[((x[0] + y[0]) % 5, (x[1] + y[1]) % 5)] for y in FE] for x in FE]
FN = [FI[((-x[0]) % 5, (-x[1]) % 5)] for x in FE]


def mm(A, B):
    a, b, c, d = A
    e, f, g, h = B
    return (FA[FM[a][e]][FM[b][g]], FA[FM[a][f]][FM[b][h]], FA[FM[c][e]][FM[d][g]], FA[FM[c][f]][FM[d][h]])


def mi(A):
    a, b, c, d = A
    return (d, FN[b], FN[c], a)


I2 = (1, 0, 0, 1)
SL25 = [(a, b, c, d) for a in range(25) for b in range(25) for c in range(25) for d in range(25)
        if FA[FM[a][d]][FN[FM[b][c]]] == 1]
UNI = [(1, v, 0, 1) for v in range(25)]


class _Inv(dict):
    def __missing__(self, key):
        return mi(key)


def sign_of(A):
    """+1 or -1 when A = +-(a unipotent upper-triangular matrix), else 0"""
    if A[2] != 0 or A[0] != A[3]:
        return 0
    return 1 if A[0] == 1 else (-1 if A[0] == FN[1] else 0)


def canon(pair):
    best = None
    for u in UNI:
        ui = mi(u)
        t = tuple(mm(mm(u, g), ui) for g in pair)
        if best is None or t < best:
            best = t
    return best


def hits(R, mer, lon, mu0, lam0, plant=None):
    found = {}
    lam_word = lon if plant == "W3" else lam0
    for sm in (1, FN[1]):
        M = (sm, sm, 0, sm)
        for a in SL25:
            if mer == "ab":
                b = mm(mi(a), M)
            elif mer == "bA":
                b = mm(M, a)
            elif mer == "Ba":
                b = mi(mm(M, mi(a)))
            else:
                raise ValueError(mer)
            im = {"a": a, "b": b}
            if ev(R, im, mm, _Inv()) != I2:
                continue
            L = ev(lon, im, mm, _Inv())
            sl = sign_of(L)
            if sl == 0:
                continue
            tau = L[1] if sl == 1 else FN[L[1]]
            if FE[tau][1] == 0:  # tau in F_5: not full-2D
                continue
            key = canon((a, b))
            if key in found:
                continue
            if len(closure([a, b], mm, I2)) != len(SL25):
                continue
            Mu = ev(mu0, im, mm, _Inv())
            La = ev(lam_word, im, mm, _Inv())
            found[key] = (sign_of(Mu), sign_of(La))
    return found


# geometry
def solve_hp(m, digits):
    n = m["tetrahedra"]
    eqs = m["equations"]
    edges, mer = eqs[:n], eqs[n]
    z = [mp.mpc(mp.mpf(a), mp.mpf(b)) for a, b in m["shapes"]]
    system = edges[:-1] + [mer]
    for _ in range(200):
        F = [prod_row(r, z) - r[2] for r in system]
        if max(abs(x) for x in F) < mp.mpf(10) ** -(digits - 5):
            break
        J = mp.matrix(n, n)
        for i, r in enumerate(system):
            p = prod_row(r, z)
            g = grad_row(r, z)
            for j in range(n):
                J[i, j] = p * g[j]
        d = mp.lu_solve(J, mp.matrix(F))
        z = [z[j] - d[j] for j in range(n)]
    res = max(abs(prod_row(r, z) - r[2]) for r in eqs[:n + 2])
    return z, res


def min_poly(zv):
    w = mp.e
    for d in range(1, 17):
        vec = [(zv ** k).real + w * (zv ** k).imag for k in range(d + 1)]
        rel = mp.pslq(vec, maxcoeff=10 ** 20, maxsteps=10 ** 6)
        if rel is not None:
            val = sum(c * zv ** k for k, c in enumerate(rel))
            if abs(val) < mp.mpf(10) ** -300:
                return rel
    return None


def bloch_wigner(zv, plant=None):
    v = mp.im(mp.polylog(2, zv))
    if plant != "W4":
        v += mp.arg(1 - zv) * mp.log(abs(zv))
    return v


def run(plant=None, report=None):
    rawc = CEN.read_bytes()
    raws = SNAP.read_bytes()
    C = {m["name"]: m for m in json.loads(rawc)["manifolds"]}
    S = {m["name"]: m for m in json.loads(raws)["manifolds"]}
    P = {n: peripheral(C[n]["relators"][0], C[n]["meridian"], C[n]["longitude"]) for n in NAMES}
    res = {"W0": hashlib.sha256(rawc).hexdigest() == CEN_SHA and hashlib.sha256(raws).hexdigest() == SNAP_SHA and
           all(len(C[n]["generators"]) == 2 and len(C[n]["relators"]) == 1 and C[n]["homology"] == "Z" and
               P[n][0] == 1 for n in NAMES)}
    rep = report if report is not None else {}
    rep["P"] = {n: (P[n][1], P[n][2], P[n][3]) for n in NAMES}
    if plant in (None, "W1"):
        D = {n: alexander(C[n]["relators"][0], C[n]["meridian"], plant) for n in NAMES}
        Bw = {n: brown(C[n]["relators"][0], C[n]["meridian"]) for n in NAMES}
        res_k = {}
        fac = None
        phi6 = False
        for n in NAMES:
            if not D[n]:
                res_k[n] = None
                continue
            poly, t = alex_sym(D[n])
            res_k[n] = [abs(int(sp.resultant(poly.as_expr(), t ** k - 1, t))) for k in range(2, 8)]
            if n == "s447":
                fl = sp.factor_list(poly.as_expr())
                fac = sorted(sp.Poly(f, t).degree() for f, e in fl[1])
                phi6 = sp.rem(poly.as_expr(), t ** 2 - t + 1, t) == 0
        Ms = {n: mahler(D[n]) if D[n] else mp.mpf(0) for n in NAMES}
        ok = D["m004"] == [1, -3, 1] and D["m015"] == [2, -3, 2] and D["s447"] is not None and \
            len(D["s447"]) == 19 and D["s447"][-1] == 1 and fac == [2, 16] and phi6
        ok = ok and Bw["m004"][0] and Bw["m004"][1] == 2 and not Bw["m015"][0] and Bw["m015"][2] == (2, 2) and \
            Bw["s447"][0] and Bw["s447"][1] == 18
        ok = ok and res_k["m004"] == [5, 16, 45, 121, 320, 841] and res_k["m015"] == [7, 25, 63, 121, 175, 169] and \
            res_k["s447"] is not None and res_k["s447"][4] == 0
        ok = ok and abs(Ms["m004"] - mp.mpf("2.6180339887499")) < mp.mpf("1e-12") and \
            abs(Ms["m015"] - 2) < mp.mpf("1e-12") and Ms["s447"] < Ms["m015"] < Ms["m004"]
        res["W1"] = ok
        rep.update(D=D, B=Bw, resk=res_k, fac=fac, M={n: mp.nstr(Ms[n], 14) for n in NAMES})
    if plant in (None, "W2"):
        counts = {}
        cper = True
        for n in NAMES:
            R, m_, l_ = C[n]["relators"][0], C[n]["meridian"], C[n]["longitude"]
            row = []
            for p in (3, 5, 7):
                els, mul, e = dih(p, False)
                nd = len(surj_periph(R, [m_, l_], els, mul, e)[0])
                els, mul, e = dih(p, True, plant)
                sb, _ = surj_periph(R, [m_, l_], els, mul, e)
                nb = len(sb)
                cper = cper and all(len(closure([pm, pl], mul, e)) == 4 for pm, pl in sb) and len(els) == 4 * p
                row.append((nd, nb))
            counts[n] = row
        cls = {}
        for g, (els, mul, e), aut in (("2T", (sl2(3), m3, (1, 0, 0, 1)), 24), ("2O", two_o(), 48),
                                     ("2I", (sl2(5), m5, (1, 0, 0, 1)), 120)):
            cls[g] = tuple(surj(C[n]["relators"][0], C[n]["meridian"], C[n]["longitude"], els, mul, e)[0] // aut
                           for n in NAMES)
        ok = counts == {"m004": [(0, 0), (20, 40), (0, 0)], "m015": [(0, 0), (0, 0), (42, 84)],
                        "s447": [(6, 12), (20, 40), (0, 0)]} and cper and \
            cls == {"2T": (2, 0, 2), "2O": (0, 0, 3), "2I": (0, 2, 2)}
        res["W2"] = ok
        rep.update(counts=counts, cls=cls, cper=cper)
    if plant in (None, "W3"):
        H = {n: hits(C[n]["relators"][0], C[n]["meridian"], C[n]["longitude"], P[n][1], P[n][2], plant)
             for n in NAMES}
        H_ml = {n: hits(C[n]["relators"][0], C[n]["meridian"], C[n]["longitude"], C[n]["meridian"],
                        C[n]["longitude"]) for n in NAMES} if report is not None else None
        locks = {}
        locks_ml = {}
        for n in NAMES:
            R = C[n]["relators"][0]
            els, mul, e = dih(5, True)
            sb, inv = surj_periph(R, [P[n][1], P[n][2], C[n]["meridian"], C[n]["longitude"]], els, mul, e)
            c4 = [s for s in sb if len(closure([s[2], s[3]], mul, e)) == 4]
            betas = {(int(order_of(s[0], mul, e) == 4), int(order_of(s[1], mul, e) == 4)) for s in c4}
            alphas = {(int(sm == -1), int(sl == -1)) for sm, sl in H[n].values()}
            locks[n] = bool(c4) and any(a != bb for a in alphas for bb in betas)
            if H_ml is not None:
                betas2 = {(int(order_of(s[2], mul, e) == 4), int(order_of(s[3], mul, e) == 4)) for s in c4}
                alphas2 = {(int(sm == -1), int(sl == -1)) for sm, sl in H_ml[n].values()}
                locks_ml[n] = bool(c4) and any(a != bb for a in alphas2 for bb in betas2)
        ok = all(len(H[n]) == 4 for n in NAMES) and all(sl == -1 for n in NAMES for _, sl in H[n].values()) and \
            all({sm for sm, _ in H[n].values()} == {1, -1} for n in NAMES) and \
            (locks["m004"], locks["m015"], locks["s447"]) == (True, False, True)
        res["W3"] = ok
        rep.update(H={n: sorted(H[n].values()) for n in NAMES}, locks=locks, locks_ml=locks_ml)
    if plant in (None, "W4"):
        geo = {}
        for n in NAMES:
            with mp.workdps(400):
                z, r = solve_hp(S[n], 400)
                polys = [min_poly(x) for x in z]
            degs = [len(p) - 1 if p else None for p in polys]
            k = max(range(len(z)), key=lambda i: degs[i] or 0)
            t = sp.Symbol("t")
            r1 = sp.Poly(sum(c * t ** i for i, c in enumerate(polys[k])), t).count_roots() if polys[k] else None
            with mp.workdps(150):                       # run 2; run 1 had 60
                zz = [mp.mpc(x) for x in z]
                vol = sum(bloch_wigner(x, plant) for x in zz)
                tau, rank_ok = cusp_tau(S[n], zz)
                tfd = reduce_fd(tau)
                g = gap(tfd)
            geo[n] = dict(res=r, deg=degs[k], degs=degs, r1=r1, vol=vol, gap=g, tfd=tfd, rank=rank_ok)
        ok = all(geo[n]["res"] < mp.mpf(10) ** -390 for n in NAMES)
        ok = ok and (geo["m004"]["deg"], geo["m015"]["deg"], geo["s447"]["deg"]) == (2, 3, 14) and \
            (geo["m004"]["r1"], geo["m015"]["r1"], geo["s447"]["r1"]) == (0, 1, 2)
        want = {"m004": "2.02988321282", "m015": "2.82812208833", "s447": "4.76570899853"}
        ok = ok and all(abs(geo[n]["vol"] - mp.mpf(want[n])) < mp.mpf("1e-10") for n in NAMES)
        ok = ok and geo["m004"]["gap"] < mp.mpf(10) ** -100 and geo["m015"]["gap"] > mp.mpf("1e-3") and \
            geo["s447"]["gap"] > mp.mpf("1e-3")
        res["W4"] = ok
        rep["geo"] = geo
    return res


def main():
    if PLANT:
        held = run(PLANT)[PLANT]
        print("DECISIVE: plant %s alone, its check holds: %s" % (PLANT, held))
        sys.exit(1 if not held else 0)
    if CONTROL:
        caught = {k: not run(k)[k] for k in ("W1", "W2", "W3", "W4")}
        print("CONTROL: plants %s; each planted check fails: %s (%s)" % (sorted(caught), all(caught.values()), caught))
        sys.exit(1 if all(caught.values()) else 0)
    rep = {}
    v = run(None, rep)
    print("DECISIVE: W0 inputs pinned; two generators, H_1 = Z and b = 1 for all three: %s" % v["W0"])
    print("DECISIVE: W1 Delta %s; Brown %s; s447's factor degrees %s; |Res(Delta, t^k - 1)|, k = 2..7, %s; Mahler %s: "
          "%s" % (rep["D"], rep["B"], rep["fac"], rep["resk"], rep["M"], v["W1"]))
    print("DECISIVE: W2 D_p/BD_p counts, p = 3, 5, 7: %s; BD_p's H_per = C_4 throughout %s; classes %s: %s"
          % (rep["counts"], rep["cper"], rep["cls"], v["W2"]))
    print("DECISIVE: W3 hits (s(mu_0), s(lambda_0)) %s; lock_248 %s: %s" % (rep["H"], rep["locks"], v["W3"]))
    g = rep["geo"]
    print("DECISIVE: W4 shape-field degrees %s, r_1 %s, volumes %s, m004 on the boundary %s, the others' gaps above "
          "1e-3 %s: %s" % ([g[n]["deg"] for n in NAMES], [g[n]["r1"] for n in NAMES],
                           [mp.nstr(g[n]["vol"], 12) for n in NAMES], g["m004"]["gap"] < mp.mpf(10) ** -100,
                           all(g[n]["gap"] > mp.mpf("1e-3") for n in ("m015", "s447")), v["W4"]))
    print("  peripheral words (mu_0, lambda_0, (chi(m), chi(l))): %s" % rep["P"])
    print("  lock_248 with SnapPy's (m, l): %s" % rep["locks_ml"])
    for n in NAMES:
        print("  %s: shape degrees %s; tau_FD %s, gap %s; Newton residual %s" % (
            n, g[n]["degs"], mp.nstr(g[n]["tfd"], 12), mp.nstr(g[n]["gap"], 6), mp.nstr(g[n]["res"], 3)))
    print("VERDICT: W0 to W4 hold: %s" % all(v.values()))


if __name__ == "__main__":
    main()
