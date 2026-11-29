#!/usr/bin/env python3
"""Row 1's census, the extraction (A94, sealed at dd9b784d8): it writes the census data to files and decides nothing.

    python3 relays/chat1_2026-11-29_row1_census/extract.py <part> [chunk index] [chunk count]

Parts, each writing relays/chat1_2026-11-29_row1_census/out/<part>[_<i>].json:
  c5       C5: SnapPy's cusped census to 5 tetrahedra, orientable and not, any number of cusps; CensusKnots to 5
  knots    K: HTLinkExteriors' knots to 12 crossings (in chunks); the Alexander polynomial and Mahler measure
  closed   the closed censuses' volumes and presentations, for M2's and M5's information lines (in chunks)
  fill     M7: the exceptional slopes of C5's orientable one-cusped members
  arith    M6: shape fields, the exact check of the gluing equations, squared traces
  bundles  D4 part one: the once-punctured torus bundles; and the bundles D1 and D2 need
  words    D5: words in S, T up to length 12 and their classes
  subst    D1 and D2: substitutions and matrices, with the objects they stand for
  dates    § 5: the dating scan of origin/main at 150453c4d

It runs outside main's sandbox: SnapPy and main's history are not there. Each object's numbers come from SnapPy 3.3.2
(snappy_manifolds 1.4) on this machine, numerical and not verified (A94 § 2.2, § 8). The definitions are A94's, by
section; where this script must choose something A94 leaves open, its comment says so.

ONE FORCED DEVIATION, decided before any run. A94 § 3 M6 asks for LLL at 700 bits and a relation holding to 10^-600.
700 bits is about 210 digits, so no value at 700 bits can test 10^-600. This script polishes the shapes and the
holonomy at 2100 bits, runs LLL (pari's algdep) on the values cut to 700 bits, and tests each relation found at the
full 2100 bits against 10^-600. Both of A94's conditions then hold as written. The card reports this as a deviation.

THE FIREWALL. The dates part opens no path A94 § 5 excludes (pathspecs below), prints no commit message, reads main's
own .py and .json outside relays/ as they stand, and replaces every digit by "#" in every other file's lines before
matching. It prints only hashes, committer dates, paths and the matched lines in that form. No part opens a data file.
"""
import itertools
import json
import math
import pathlib
import re
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "out"
REPO = HERE.parent.parent
PIN = "150453c4d"
SEED = 2026


def save(name, obj):
    OUT.mkdir(exist_ok=True)
    (OUT / (name + ".json")).write_text(json.dumps(obj, indent=0, sort_keys=True) + "\n")
    print("wrote", name, flush=True)


# ---------------------------------------------------------------- SnapPy helpers (A94 § 2.1, § 2.2)
def snappy_mod():
    import snappy
    snappy.set_rand_seed(SEED)
    return snappy


POS = "all tetrahedra positively oriented"


def hyperbolic(M):
    """A94 § 2.2: a positively oriented solution of volume above 0.5, within 20 randomisations"""
    for attempt in range(21):
        try:
            if M.solution_type() == POS and float(M.volume()) > 0.5:
                return True, attempt
        except Exception:
            pass
        M.randomize()
    return False, 20


def signature(M):
    try:
        return M.isometry_signature()
    except Exception as e:
        return None


def presentation(M):
    G = M.fundamental_group()
    rels = [str(r) for r in G.relators()]
    return {"gens": G.num_generators(), "rel_len": sum(len(r) for r in rels), "relators": rels,
            "generators": [str(g) for g in G.generators()]}


def cusp_volume(M):
    if M.num_cusps() != 1:
        return None
    try:
        C = M.cusp_neighborhood()
        C.set_displacement(C.stopping_displacement(0), 0)
        return repr(float(C.volume(0)))
    except Exception as e:
        return "failed: %s" % type(e).__name__


def torsion_order(M):
    H = M.homology()
    divs = list(H.elementary_divisors())
    t = 1
    for d in divs:
        if d != 0:
            t *= d
    return t, [int(d) for d in divs]


def describe(M, with_cusp=True):
    hyp, att = hyperbolic(M)
    d = {"name": M.name(), "tets": M.num_tetrahedra(), "orientable": bool(M.is_orientable()),
         "cusps": M.num_cusps(), "hyperbolic": hyp, "randomised": att}
    if hyp:
        d["volume"] = repr(float(M.volume()))
        d["signature"] = signature(M)
        if with_cusp:
            d["cusp_volume"] = cusp_volume(M)
    d["presentation"] = presentation(M)
    return d


def table_upto(table, keep):
    out = []
    for M in table:
        k = keep(M)
        if k is None:
            break
        if k:
            out.append(M)
    return out


def part_c5():
    snappy = snappy_mod()
    rows = []
    for tab in (snappy.OrientableCuspedCensus, snappy.NonorientableCuspedCensus):
        for M in table_upto(tab, lambda M: None if M.num_tetrahedra() > 5 else True):
            rows.append(describe(M))
    knots = []
    for M in table_upto(snappy.CensusKnots, lambda M: None if M.num_tetrahedra() > 5 else True):
        hyp, _ = hyperbolic(M)
        knots.append({"name": M.name(), "tets": M.num_tetrahedra(), "signature": signature(M) if hyp else None})
    save("c5", {"members": rows, "census_knots": knots})


# ---------------------------------------------------------------- the Alexander polynomial by Fox calculus (A94 § 3 D3)
def fox_alexander(gens, relators):
    """Delta(t) as a list of integer coefficients (lowest degree first), normalised, or (None, reason)"""
    import sympy as sp
    t = sp.symbols("t")
    letters = [g.lower() for g in gens]
    g = len(letters)
    idx = {c: i for i, c in enumerate(letters)}
    if len(relators) != g - 1:
        return None, "deficiency is not one"
    E = sp.zeros(len(relators), g)
    for i, r in enumerate(relators):
        for ch in r:
            E[i, idx[ch.lower()]] += 1 if ch.islower() else -1
    ns = E.nullspace()
    if len(ns) != 1:
        return None, "H_1 is not of rank one"
    v = ns[0]
    den = sp.ilcm(*[sp.fraction(x)[1] for x in v])
    v = [int(x * den) for x in v]
    gg = 0
    for x in v:
        gg = math.gcd(gg, abs(x))
    phi = [x // gg for x in v]
    j = next(k for k in range(g) if phi[k] != 0)
    # Fox matrix, entries Laurent polynomials as dicts exponent -> coefficient
    rows = []
    for r in relators:
        row = [dict() for _ in range(g)]
        e = 0
        for ch in r:
            k = idx[ch.lower()]
            if ch.islower():
                row[k][e] = row[k].get(e, 0) + 1
                e += phi[k]
            else:
                e -= phi[k]
                row[k][e] = row[k].get(e, 0) - 1
        rows.append(row)
    lo = min([0] + [min(d) for row in rows for d in row if d])
    Mx = sp.Matrix([[sum(c * t ** (ex - lo) for ex, c in rows[i][k].items()) for k in range(g) if k != j]
                    for i in range(len(rows))])
    det = sp.expand(Mx.det()) if Mx.shape[0] else sp.Integer(1)
    a = abs(phi[j])
    num = sp.Poly(sp.expand((t - 1) * det), t)
    q, rem = sp.div(num, sp.Poly(t ** a - 1, t))
    if not rem.is_zero:
        return None, "division by t^a - 1 not exact"
    c = q.all_coeffs()[::-1]
    while c and c[0] == 0:
        c = c[1:]
    while c and c[-1] == 0:
        c = c[:-1]
    c = [int(x) for x in c]
    if not c:
        return None, "zero polynomial"
    s = sum(c)
    if abs(s) != 1:
        return None, "Delta(1) is not +-1"
    c = [x * s for x in c]
    if c != c[::-1]:
        return None, "not symmetric"
    return c, None


def mahler(coeffs):
    """the Mahler measure of the polynomial (lowest degree first): an exact 1, or a 60-digit decimal"""
    import mpmath as mp
    import sympy as sp
    t = sp.symbols("t")
    P = sp.Poly(sum(c * t ** k for k, c in enumerate(coeffs)), t)
    lc, facs = P.factor_list()
    mp.mp.dps = 80
    m = mp.mpf(abs(int(lc)))
    parts = []
    for f, e in facs:
        if f.degree() == 0:
            m *= abs(int(f.LC())) ** e
            continue
        if f.is_cyclotomic:
            parts.append(["cyclotomic", [int(x) for x in f.all_coeffs()], e])
            continue
        roots = mp.polyroots([int(x) for x in f.all_coeffs()], maxsteps=500, extraprec=400)
        mf = abs(int(f.LC())) * mp.fprod([max(1, abs(r)) for r in roots])
        m *= mf ** e
        parts.append(["other", [int(x) for x in f.all_coeffs()], e])
    exact_one = all(p[0] == "cyclotomic" for p in parts) and int(abs(lc)) == 1
    return {"exact_one": exact_one, "value": "1" if exact_one else mp.nstr(m, 60), "factors": parts}


HT = re.compile(r"^K(\d+)([an])(\d+)$")


def part_knots(i, n):
    snappy = snappy_mod()
    rows = []
    k = -1
    for M in snappy.HTLinkExteriors:
        name = M.name()
        m = HT.match(name)
        if not m:
            if name.startswith("L"):
                continue
            continue
        cr = int(m.group(1))
        if cr > 12:
            break
        k += 1
        if k % n != i:
            continue
        d = describe(M)
        d["crossings"] = cr
        d["alternating"] = m.group(2) == "a"
        pres = d["presentation"]
        c, why = fox_alexander(pres["generators"], pres["relators"])
        d["alexander"] = c
        d["alexander_failure"] = why
        if c:
            d["mahler"] = mahler(c)
        rows.append(d)
        if len(rows) % 100 == 0:
            print(i, len(rows), name, flush=True)
    save("knots_%d" % i, {"knots": rows})


def part_closed(i, n):
    snappy = snappy_mod()
    rows = []
    k = -1
    for tab in (snappy.OrientableClosedCensus, snappy.NonorientableClosedCensus):
        for M in tab:
            k += 1
            if k % n != i:
                continue
            try:
                rows.append({"name": M.name(), "orientable": bool(M.is_orientable()), "volume": repr(float(M.volume())),
                             "solution": M.solution_type(), "presentation": {k2: v for k2, v in
                                                                            presentation(M).items()
                                                                            if k2 in ("gens", "rel_len")}})
            except Exception as e:
                rows.append({"name": M.name(), "failed": type(e).__name__})
    save("closed_%d" % i, {"closed": rows})


# ---------------------------------------------------------------- M7 (A94 § 3 M7)
def part_fill():
    snappy = snappy_mod()
    rows = []
    for M in table_upto(snappy.OrientableCuspedCensus, lambda M: None if M.num_tetrahedra() > 5 else
                        M.num_cusps() == 1):
        slopes = M.short_slopes(length=6 + 1e-6)[0]
        res = []
        for s in slopes:
            N = M.copy()
            N.dehn_fill(tuple(int(x) for x in s))
            hyp, att = hyperbolic(N)
            res.append([[int(x) for x in s], hyp, att])
        rows.append({"name": M.name(), "slopes": res, "exceptional": sum(1 for r in res if not r[1])})
    save("fill", {"members": rows})


# ---------------------------------------------------------------- M6 (A94 § 3 M6; the deviation above)
def squarefree(n):
    n = int(n)
    s = -1 if n < 0 else 1
    n = abs(n)
    out = 1
    p = 2
    while p * p <= n:
        while n % (p * p) == 0:
            n //= p * p
        if n % p == 0:
            out *= p
            n //= p
        p += 1
    return s * out * n


class QF:
    """Q(sqrt(-d)) as pairs p + q sqrt(-d)"""

    def __init__(self, d):
        self.d = d

    def mul(self, x, y):
        return (x[0] * y[0] - self.d * x[1] * y[1], x[0] * y[1] + x[1] * y[0])

    def inv(self, x):
        n = x[0] * x[0] + self.d * x[1] * x[1]
        return (x[0] / n, -x[1] / n)

    def pow(self, x, e):
        from fractions import Fraction as Fr
        r = (Fr(1), Fr(0))
        b = x if e >= 0 else self.inv(x)
        for _ in range(abs(e)):
            r = self.mul(r, b)
        return r


def part_arith():
    snappy = snappy_mod()
    import snappy.snap as ss
    from cypari import pari
    from fractions import Fraction as Fr
    pari.set_real_precision(640)
    rows = []

    X = pari("x")

    def algdep2(gen):
        """LLL (algdep) on the value cut to 700 bits; the relation tested at the full 2100 bits against 10^-600"""
        g700 = pari.precision(gen, 212)
        P = pari.algdep(g700, 2)
        coeffs = [int(c) for c in pari.Vec(P)]
        val = pari.abs(pari.subst(P, X, gen))
        ok = max(abs(c) for c in coeffs) < 10 ** 40 and bool(val < pari("1e-600"))
        while coeffs and coeffs[0] == 0:
            coeffs = coeffs[1:]
        return coeffs, ok

    for M in table_upto(snappy.OrientableCuspedCensus, lambda M: None if M.num_tetrahedra() > 5 else True):
        name = M.name()
        row = {"name": name}
        try:
            shapes = ss.polished_tetrahedra_shapes(M, bits_prec=2100)
            quad, field, polys = True, None, []
            for z in shapes:
                c, ok = algdep2(z.gen)
                polys.append([c, ok])
                if not ok or len(c) != 3:
                    quad = False
                    continue
                disc = c[1] ** 2 - 4 * c[0] * c[2]
                f = squarefree(disc)
                if f >= 0:
                    quad = False
                field = f if field is None else (field if field == f else "mixed")
            row["shape_polys"] = polys
            row["quadratic"] = bool(quad and field not in (None, "mixed"))
            if row["quadratic"]:
                d = -field
                row["d"] = d
                row["dK"] = d if d % 4 == 3 else 4 * d
                # the exact check of the gluing equations in Q(sqrt(-d))
                K = QF(d)
                ex = []
                for (c, _), z in zip(polys, shapes):
                    a, b, cc = c
                    disc = b * b - 4 * a * cc
                    m2 = Fr(disc, -d)
                    msq = int(round(math.sqrt(float(m2))))
                    assert msq * msq == m2
                    cands = [(Fr(-b, 2 * a), Fr(sg * msq, 2 * a)) for sg in (1, -1)]
                    zc = complex(float(pari.real(z.gen)), float(pari.imag(z.gen)))
                    best = min(cands, key=lambda w: abs(complex(float(w[0]), float(w[1]) * math.sqrt(d)) - zc))
                    ex.append(best)
                gl_ok = True
                for A, B, c in M.gluing_equations(form="rect"):
                    val = (Fr(1), Fr(0))
                    for zi, ai, bi in zip(ex, A, B):
                        val = K.mul(val, K.pow(zi, ai))
                        val = K.mul(val, K.pow((1 - zi[0], -zi[1]), bi))
                    gl_ok = gl_ok and val == (Fr(c), Fr(0))
                row["gluing_exact"] = gl_ok
                G = ss.polished_holonomy(M, bits_prec=2100, lift_to_SL2=False)
                gens = list(G.generators())
                words = [w for k in (1, 2, 3) for w in ("".join(x) for x in itertools.combinations(gens, k))]
                tr2 = []
                for w in words:
                    A = G.SL2C(w)
                    x = A.trace() ** 2
                    c, ok = algdep2(x.gen if hasattr(x, "gen") else x._pari_())
                    in_field = ok and (len(c) == 2 or (len(c) == 3 and squarefree(c[1] ** 2 - 4 * c[0] * c[2]) == -d))
                    tr2.append([w, c, ok, in_field, ok and abs(c[0]) == 1])
                row["tr2"] = tr2
                row["integral"] = all(r[2] and r[3] and r[4] for r in tr2)
        except Exception as e:
            row["failed"] = "%s: %s" % (type(e).__name__, str(e)[:120])
        rows.append(row)
        print(name, row.get("quadratic"), row.get("integral"), flush=True)
    save("arith", {"members": rows})


# ---------------------------------------------------------------- matrices and words (A94 § 3 D4, D5)
R_ = ((1, 1), (0, 1))
L_ = ((1, 0), (1, 1))
J_ = ((0, 1), (1, 0))
S_ = ((0, -1), (1, 0))
Si_ = ((0, 1), (-1, 0))
T_ = ((1, 1), (0, 1))
Ti_ = ((1, -1), (0, 1))


def mm(a, b):
    return ((a[0][0] * b[0][0] + a[0][1] * b[1][0], a[0][0] * b[0][1] + a[0][1] * b[1][1]),
            (a[1][0] * b[0][0] + a[1][1] * b[1][0], a[1][0] * b[0][1] + a[1][1] * b[1][1]))


def word_matrix(w):
    A = ((1, 0), (0, 1))
    for ch in w:
        A = mm(A, {"R": R_, "L": L_}[ch])
    return A


def neg(A):
    return ((-A[0][0], -A[0][1]), (-A[1][0], -A[1][1]))


def tr(A):
    return A[0][0] + A[1][1]


def det(A):
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def factor_rl(N):
    """a non-negative determinant-1 matrix as a word in R and L, or None"""
    w = []
    a, b, c, d = N[0][0], N[0][1], N[1][0], N[1][1]
    if min(a, b, c, d) < 0 or a * d - b * c != 1:
        return None
    while (a, b, c, d) != (1, 0, 0, 1):
        if a >= c and b >= d and (a, b) != (c, d):
            w.append("R")
            a, b = a - c, b - d
        elif c >= a and d >= b:
            w.append("L")
            c, d = c - a, d - b
        else:
            return None
    return "".join(w)


def floor_qi(P, D, Q):
    """floor((P + sqrt(D)) / Q) exactly, for D > 0 not a square and Q != 0"""
    s = math.isqrt(D)

    def le(m):          # is m <= (P + sqrt D) / Q ?
        x = m * Q - P
        if Q > 0:       # m Q - P <= sqrt D
            return x <= 0 or x * x <= D
        return x >= 0 and x * x >= D     # Q < 0: m Q - P >= sqrt D

    m = (P + s) // Q if Q > 0 else -((P + s) // -Q) - 1
    while not le(m):
        m -= 1
    while le(m + 1):
        m += 1
    return m


def canon(A):
    """GL(2, Z)-conjugacy up to inverse of a hyperbolic determinant-1 matrix: (sign, least word in R and L)"""
    t = tr(A)
    if abs(t) <= 2 or det(A) != 1:
        return None
    sgn = 1 if t > 0 else -1
    B = A if sgn > 0 else neg(A)
    a, b, c, d = B[0][0], B[0][1], B[1][0], B[1][1]
    D = (a + d) ** 2 - 4
    if c > 0:
        P, Q = a - d, 2 * c
    else:
        P, Q = d - a, -2 * c
    assert (D - P * P) % Q == 0
    seen, terms = {}, []
    k = 0
    while (P, Q) not in seen:
        seen[(P, Q)] = k
        q = floor_qi(P, D, Q)
        terms.append(q)
        P = q * Q - P
        Q = (D - P * P) // Q
        k += 1
    per = terms[seen[(P, Q)]:]
    if len(per) % 2:
        per = per + per
    w0 = "".join(("R" if i % 2 == 0 else "L") * x for i, x in enumerate(per))
    tw = tr(word_matrix(w0))
    w, k = w0, 1
    while tr(word_matrix(w)) < (a + d):
        k += 1
        w = w0 * k
    if tr(word_matrix(w)) != a + d:
        return ("error", w0)
    return (sgn, least_rotation_class(w))


def least_rotation_class(w):
    sw = w.translate(str.maketrans("RL", "LR"))
    cands = []
    for v in (w, sw, w[::-1], sw[::-1]):
        cands += [v[i:] + v[:i] for i in range(len(v))]
    return min(cands)


def part_bundles():
    snappy = snappy_mod()
    rows = []
    for ell in range(1, 9):
        for letters in itertools.product("RL", repeat=ell):
            W = "".join(letters)
            for o in ("o", "n"):
                if o == "o" and len(set(W)) < 2:
                    continue
                for s in ("+", "-"):
                    name = "b" + o + s + W
                    M = snappy.Manifold(name)
                    A = word_matrix(W)
                    if o == "n":
                        A = mm(A, J_)
                    if s == "-":
                        A = neg(A)
                    dA = det(A)
                    tors, divs = torsion_order(M)
                    want = abs(det(((A[0][0] - 1, A[0][1]), (A[1][0], A[1][1] - 1))))
                    hyp, att = hyperbolic(M)
                    rows.append({"name": name, "trace": tr(A), "det": dA, "orientable": bool(M.is_orientable()),
                                 "orient_ok": bool(M.is_orientable()) == (o == "o"), "h1_ok": tors == want,
                                 "h1": divs, "hyperbolic": hyp, "signature": signature(M) if hyp else None,
                                 "canon": list(canon(A)) if o == "o" and canon(A) else None,
                                 "canon_ok": (canon(A) == ((1 if s == "+" else -1), least_rotation_class(W)))
                                 if o == "o" and canon(A) else None})
        print("bundles, length", ell, len(rows), flush=True)
    save("bundles", {"bundles": rows})


def part_words():
    letters = {"S": S_, "s": Si_, "T": T_, "t": Ti_}
    inverse = {"S": "s", "s": "S", "T": "t", "t": "T"}
    best = {}
    layer = [("", ((1, 0), (0, 1)))]
    memo = {}
    for ell in range(1, 13):
        new = []
        for w, A in layer:
            for ch, X in letters.items():
                if w and inverse[ch] == w[-1]:
                    continue
                B = mm(A, X)
                new.append((w + ch, B))
                if abs(tr(B)) > 2:
                    key = memo.get(B)
                    if key is None:
                        key = canon(B)
                        memo[B] = key
                    k = (key[0], key[1])
                    if k not in best:
                        best[k] = [ell, w + ch]
        layer = new
        print("words, length", ell, len(layer), len(best), flush=True)
    save("words", {"classes": [[k[0], k[1], v[0], v[1]] for k, v in sorted(best.items(), key=lambda x: x[1][0])]})


# ---------------------------------------------------------------- D1 and D2 (A94 § 3 D1, D2; § 2.3)
def primitive(M):
    import numpy as np
    A = np.array(M, dtype=object)
    n = len(M)
    P = A.copy()
    for _ in range(n * n - 2 * n + 2):
        if all(x > 0 for x in P.flatten()):
            return True
        P = P.dot(A)
    return all(x > 0 for x in P.flatten())


def pf_exact(M):
    """the Perron-Frobenius eigenvalue: (minimal polynomial, 50-digit decimal)"""
    import sympy as sp
    import mpmath as mp
    x = sp.symbols("x")
    cp = sp.Matrix(M).charpoly(x)
    mp.mp.dps = 70
    best = None
    for f, e in sp.factor_list(cp.as_expr())[1]:
        f = sp.Poly(f, x)
        roots = mp.polyroots([int(c) for c in f.all_coeffs()], maxsteps=300, extraprec=200)
        for r in roots:
            if abs(mp.im(r)) < mp.mpf(10) ** -40 and (best is None or mp.re(r) > best[1]):
                best = ([int(c) for c in f.all_coeffs()], mp.re(r))
    return best[0], mp.nstr(best[1], 50)


def bundle_name(M):
    """the literal map (A94 § 2.3) for a 2 x 2 matrix: a SnapPy bundle name, or None"""
    d = det(M)
    if d == 1:
        w = factor_rl(M)
        return ("bo+" + w) if w and len(set(w)) == 2 else None
    if d == -1:
        w = factor_rl(mm(M, J_))
        return ("bn+" + w) if w else None
    return None


def cover_name(M):
    """the cover map (information): for determinant -1, the bundle of M^2"""
    if det(M) != -1:
        return bundle_name(M)
    c = canon(mm(M, M))
    return ("bo+" + c[1]) if c else None


def part_subst():
    snappy = snappy_mod()
    out = {"d1": [], "d2": []}
    names = {}

    def obj(name):
        if name is None:
            return None
        if name not in names:
            M = snappy.Manifold(name)
            hyp, _ = hyperbolic(M)
            names[name] = {"signature": signature(M) if hyp else None, "orientable": bool(M.is_orientable())}
        return names[name]

    # D1: substitutions on 2 and 3 letters, total image length at most 6
    for n in (2, 3):
        alph = "abc"[:n]
        seen = {}
        for lens in itertools.product(range(1, 7), repeat=n):
            if sum(lens) > 6:
                continue
            for imgs in itertools.product(*[itertools.product(alph, repeat=l) for l in lens]):
                imgs = ["".join(x) for x in imgs]
                M = tuple(tuple(imgs[j].count(alph[i]) for j in range(n)) for i in range(n))
                if not primitive(M):
                    continue
                cands = []
                for perm in itertools.permutations(range(n)):
                    ren = str.maketrans(alph, "".join(alph[perm[k]] for k in range(n)))
                    new = [None] * n
                    for k in range(n):
                        new[perm[k]] = imgs[k].translate(ren)
                    for rev in (False, True):
                        cands.append(tuple(x[::-1] if rev else x for x in new))
                key = min(cands)
                if key in seen:
                    continue
                seen[key] = True
                # the substitution matrix by columns: M_ij = the number of letter i in the image of letter j (the
                # usual convention; the transpose can change a determinant -1 bundle, never an orientable object)
                row = {"letters": n, "images": list(key), "length": sum(lens), "matrix": [list(r) for r in M],
                       "det": int(round(__import__("numpy").linalg.det(__import__("numpy").array(M))))}
                if n == 2:
                    M2 = ((M[0][0], M[0][1]), (M[1][0], M[1][1]))
                    row["det"] = det(M2)
                    row["object_name"] = bundle_name(M2)
                    row["object"] = obj(row["object_name"])
                    row["cover_name"] = cover_name(M2)
                    row["cover"] = obj(row["cover_name"])
                out["d1"].append(row)
        print("d1, letters", n, len(out["d1"]), flush=True)
    # D2: 2 x 2 with PF below phi^2 + 1 (complete), 3 x 3 with entries at most 2
    lim = ((1 + 5 ** 0.5) / 2) ** 2 + 1
    seen = set()
    for a, dd in itertools.product(range(4), repeat=2):
        for b, c in itertools.product(range(1, 14), repeat=2):
            if b * c > 13:
                continue
            M = ((a, b), (c, dd))
            key = min(M, ((dd, c), (b, a)))
            if key in seen or not primitive(M):
                continue
            t, de = a + dd, a * dd - b * c
            lam = (t + math.sqrt(t * t - 4 * de)) / 2
            if lam >= lim:
                continue
            seen.add(key)
            poly, val = pf_exact(M)
            out["d2"].append({"size": 2, "matrix": [list(r) for r in key], "det": de, "pf_poly": poly, "pf": val,
                              "object_name": bundle_name(key), "object": obj(bundle_name(key)),
                              "cover_name": cover_name(key), "cover": obj(cover_name(key))})
    seen3 = set()
    for flat in itertools.product(range(3), repeat=9):
        M = tuple(tuple(flat[3 * i:3 * i + 3]) for i in range(3))
        cands = []
        for p in itertools.permutations(range(3)):
            cands.append(tuple(tuple(M[p[i]][p[j]] for j in range(3)) for i in range(3)))
        key = min(cands)
        if key in seen3:
            continue
        seen3.add(key)
        if not primitive(key):
            continue
        poly, val = pf_exact(key)
        de = int(round(__import__("numpy").linalg.det(__import__("numpy").array(key, dtype=float))))
        out["d2"].append({"size": 3, "matrix": [list(r) for r in key], "det": de, "pf_poly": poly, "pf": val,
                          "object_name": None, "object": None, "cover_name": None, "cover": None})
    print("d2", len(out["d2"]), flush=True)
    save("subst", out)


# ---------------------------------------------------------------- § 5, the dating scan
EXCLUDE = [":(exclude,icase,glob)**/*mass*", ":(exclude,icase,glob)**/*mass*/**",
           ":(exclude,icase,glob)**/*target*", ":(exclude,icase,glob)**/*target*/**",
           ":(exclude,icase,glob)**/*data*", ":(exclude,icase,glob)**/*data*/**",
           ":(exclude)T8.targets", ":(exclude)docs/THE_PRICE_OF_THE_NINETEEN.md", ":(exclude,glob)queue/**",
           ":(exclude,glob)**/blind_predictions_*.json",
           ":(exclude)frontier/B1827_the_framing_ledger/verification/readers/A6_the_existential_question.md"] + \
          [":(exclude,glob)frontier/B%d*/**" % k for k in range(2013, 2018)]

SEG = re.compile(r"(mass|target|data)", re.I)


def excluded(path):
    if any(SEG.search(seg) for seg in path.split("/")):
        return True
    if path in ("T8.targets", "docs/THE_PRICE_OF_THE_NINETEEN.md",
                "frontier/B1827_the_framing_ledger/verification/readers/A6_the_existential_question.md"):
        return True
    if path.startswith("queue/") or re.match(r"frontier/B201[3-7]", path):
        return True
    if re.search(r"blind_predictions_[^/]*\.json$", path):
        return True
    return False


def unmasked(path):
    return path.endswith((".py", ".json")) and not path.startswith("relays/")


PATTERNS = {
    "orientable": (r"(?<![Nn]on-)(?<![Nn]on)\b[Oo]rientable\b|\bis_orientable\b|\bOrientable(Cusped|Closed)Census\b",
                   r"rientable"),
    "knot complement": (r"\b[Kk]not (complement|exterior)s?\b|\b[Cc]omplement of (a|the) knot\b|\bCensusKnots\b|"
                        r"\bknot_complement\b", r"not (complement|exterior)|omplement of (a|the) knot|CensusKnots|"
                                                r"knot_complement"),
    "unimodular": (r"\b[Uu]nimodular\b|\b[Dd]eterminant (one|minus one|plus or minus one)\b|\b[SG]L\([2#], ?Z\)",
                   r"nimodular|eterminant (one|minus one|plus or minus one)|[SG]L\([0-9], ?Z\)"),
    "two letters": (r"\b[Tt]wo[- ]letters?\b|\b[Bb]inary (alphabet|substitution)s?\b|\b[Tt]wo symbols\b|"
                    r"\b[Aa]lphabet of two\b", r"wo[- ]letter|inary (alphabet|substitution)|wo symbols|lphabet of two"),
    "the sign": (r"(?<![\w+\-−])\+RL\b|\b[Pp]ositive trace\b|\b[Tt]race is positive\b",
                 r"\+RL|ositive trace|race is positive"),
    "cusped (information)": (r"\b[Cc]usped\b", r"usped"),
    "one cusp (information)": (r"\b[Oo]ne[- ]cusped\b|\b[Oo]ne cusp\b", r"ne[- ]cusp"),
    "hyperbolic (information)": (r"\b[Hh]yperbolic\b", r"yperbolic"),
    "arithmetic (information)": (r"\b[Aa]rithmetic\b", r"rithmetic"),
}


def git(*args, text=True):
    r = subprocess.run(["git", "-C", str(REPO)] + list(args), capture_output=True, text=text)
    if r.returncode != 0:
        raise RuntimeError("git %s: %s" % (args[0], r.stderr[:200]))
    return r.stdout


def candidates(gpat, paths):
    # --full-history (a fix after the first scan, on a referee's read): without it, git's history simplification of a
    # path-limited log drops a whole side of a merge whose tree on those paths equals the other side's
    out = git("log", "--no-merges", "--no-renames", "--full-history", "--format=%H %ct", "-E", "-G" + gpat, PIN, "--",
              *paths)
    rows = [l.split() for l in out.splitlines() if l.strip()]
    topo = {h: i for i, h in enumerate(git("rev-list", "--topo-order", "--reverse", PIN).split())}
    return sorted(((int(ct), topo.get(h, 0), h) for h, ct in rows))


def added_lines(h, paths):
    files = [f for f in git("show", "--no-renames", "--format=", "--name-only", h, "--", *paths).splitlines() if f]
    files = [f for f in files if not excluded(f)]
    out = []
    for f in files:
        diff = git("show", "--no-renames", "--format=", "-U0", h, "--", f)
        for line in diff.splitlines():
            if line.startswith("+") and not line.startswith("+++"):
                body = line[1:]
                out.append((f, body if unmasked(f) else re.sub(r"\d", "#", body)))
    return out


def first_matches(pat, gpat, paths, k=3):
    """the first k commits with a matching added line; each with the line in full (to 600 characters) and the added
    lines on either side of it in the same file, as a window (a fix on a referee's read: the first scan cut at 200)"""
    rx = re.compile(pat)
    found = []
    for ct, _, h in candidates(gpat, paths):
        lines = added_lines(h, paths)
        for i, (f, body) in enumerate(lines):
            m = rx.search(body)
            if m:
                before = lines[i - 1][1].strip()[:300] if i > 0 and lines[i - 1][0] == f else ""
                after = lines[i + 1][1].strip()[:300] if i + 1 < len(lines) and lines[i + 1][0] == f else ""
                found.append({"commit": h, "date": ct, "path": f, "line": body.strip()[:600], "match": m.group(0),
                              "before": before, "after": after})
                break
        if len(found) >= k:
            break
    return found


def part_dates():
    allpaths = ["."] + EXCLUDE
    res = {"pin": git("rev-parse", PIN).strip(), "patterns": {}}
    root = git("rev-list", "--max-parents=0", PIN).split()
    res["roots"] = root
    bydate = sorted((int(ct), h) for h, ct in (l.split() for l in git("log", "--format=%H %ct", PIN).splitlines()))
    rank = {h: i + 1 for i, (ct, h) in enumerate(bydate)}
    res["commits"] = len(bydate)
    for name, (pat, gpat) in PATTERNS.items():
        t0 = time.time()
        res["patterns"][name] = first_matches(pat, gpat, allpaths)
        print(name, len(res["patterns"][name]), "%.0fs" % (time.time() - t0), flush=True)
    # the arc that took m004 in hand: claim_one_line at the pin; arcs without a verdict file by FINDINGS' first line
    arcs = sorted({p.split("/")[1] for p in git("ls-tree", "-r", "--name-only", PIN, "--", "frontier/").splitlines()
                   if p.count("/") >= 2 and re.match(r"B\d+", p.split("/")[1])})
    arcs = [a for a in arcs if not excluded("frontier/%s/arc_verdict.json" % a)]
    arx = re.compile(r"m004|figure[- ]eight|\b4_1\b", re.I)
    frx = re.compile(r"[Ff]igure[- ]eight")
    hits = []
    for a in arcs:
        try:
            v = json.loads(git("show", "%s:frontier/%s/arc_verdict.json" % (PIN, a)))
            line = str(v.get("claim_one_line", ""))
            if arx.search(line):
                hits.append([a, "claim_one_line"])
            continue
        except Exception:
            pass
        try:
            first = git("show", "%s:frontier/%s/FINDINGS.md" % (PIN, a)).splitlines()[0]
            if frx.search(re.sub(r"\d", "#", first)):
                hits.append([a, "FINDINGS first line"])
        except Exception:
            pass
    # each arc's first commit adding any file under it
    log = git("log", "--no-merges", "--no-renames", "--full-history", "--diff-filter=A", "--format=@@ %H %ct",
              "--name-only", PIN, "--", "frontier/", *EXCLUDE)
    first = {}
    cur = None
    for line in log.splitlines():
        if line.startswith("@@ "):
            _, h, ct = line.split()
            cur = (int(ct), h)
        elif line.strip() and cur:
            parts = line.split("/")
            if len(parts) >= 2:
                a = parts[1]
                if a not in first or cur < first[a]:
                    first[a] = cur
    share = {}
    for a, (ct, h) in first.items():
        share[h] = share.get(h, 0) + 1
    arc_dates = sorted([first[a][0], first[a][1], a, how] for a, how in hits if a in first)
    res["arc_hits"] = len(hits)
    res["arc"] = None
    if arc_dates:
        ct, h, a, how = arc_dates[0]
        res["arc"] = {"arc": a, "how": how, "commit": h, "date": ct, "arcs_sharing_commit": share.get(h, 0),
                      "position_by_date": rank.get(h), "is_root": h in root,
                      "m004_arcs_sharing_commit": sum(1 for x in arc_dates if x[1] == h)}
    code = first_matches(r"\bm004\b", "m004", [":(glob)frontier/**/*.py", ":(glob)frontier/**/*.json",
                                               ":(glob)scripts/**/*.py", ":(glob)scripts/**/*.json"] + EXCLUDE, k=1)
    res["code"] = None
    if code:
        h = code[0]["commit"]
        res["code"] = dict(code[0], position_by_date=rank.get(h), is_root=h in root,
                           arcs_sharing_commit=share.get(h, 0))
    save("dates", res)


def main(argv):
    part = argv[1]
    i, n = (int(argv[2]), int(argv[3])) if len(argv) > 3 else (0, 1)
    t0 = time.time()
    {"c5": part_c5, "fill": part_fill, "arith": part_arith, "bundles": part_bundles, "words": part_words,
     "subst": part_subst, "dates": part_dates}.get(part, lambda: None)() if part not in ("knots", "closed") else \
        (part_knots if part == "knots" else part_closed)(i, n)
    print("done %s in %.0f s" % (part, time.time() - t0), flush=True)


if __name__ == "__main__":
    main(sys.argv)
