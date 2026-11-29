#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0047 (fam3-v1-high-03): a second computation in other code, by other means.

The card is a bundle about the coupled E_8 two-register census at <= 6 tetrahedra. This script checks four of its
parts in its own code, from presentations and gluing equations this seat extracted itself with SnapPy
(q0047_extract.py, run once, output q0047_input.json beside this script):
  - which named manifolds have H_1 = Z, and which of the 3-generator ones also map onto 2T;
  - the Ad(2T) cohomology: H^0, H^1 and parabolic H^1 on every Aut(2T)-class of surjection, and the peripheral orders;
  - the invariant trace fields: shapes refined by this script's own Newton at 1 500 digits from SnapPy's doubles, a
    minimal polynomial found by LLL (python-flint) and factored, every other shape expressed in the field by LLL, and
    the gluing equations then verified exactly in Q[X]/(P); the field's degree and its real places (Sturm, sympy);
  - SnapPy's own amphicheirality flags and symmetry-group orders, judged as SnapPy reports them.
It imports nothing of the producer's and reads no file of theirs.

THE DEFINITIONS USED (the card's definitions field). The invariant trace field of a cusped hyperbolic M is its shape
field Q(z_0, ..., z_{t-1}) (Neumann-Reid); M arithmetic needs [k(M) : Q] = 2 with no real place (and integral traces).
2T is taken as the 24 Hurwitz unit quaternions (the card takes SL(2, F_3); the groups are isomorphic), Ad(q) as the
rotation v -> q v q^-1 of the imaginary quaternions, a 3 x 3 rational matrix. For a surjection phi: pi_1 -> 2T, with
rho = Ad o phi: Z^1 = {z on the generators : sum_i rho(d r / d g_i) z_i = 0 for every relator r} (Fox derivatives),
B^1 = {z_i = (rho(g_i) - 1) v}, H^0 = V^pi_1, H^1 = Z^1 / B^1, and H^1_par = the classes whose restriction to the
peripheral subgroup <m, l> is a coboundary there (z(m) = (rho(m) - 1) v, z(l) = (rho(l) - 1) v for one v), all over Q.
Surjections are classed modulo Aut(2T), found by brute force. H_1 from the Smith form of the relators' exponent sums.

THE CONDITION, written after the extraction's output was printed once (its homology, symmetry and amphicheirality
fields among it) and before any of this script's computation; it takes the card's claims as they stand.
The card holds where this seat checks it if and only if all of:
  J1. The card's 10 lock_248_2T manifolds and m003 have 2-generator presentations and its 18 BD_5 C_4 manifolds
      3-generator ones; among the 10, H_1 = Z exactly for m004, m266, s136, s447, s560, s850; among the 18, H_1 = Z with
      a surjection onto 2T exactly for s573, s890, s754.
  J2. On every Aut(2T)-class of surjection onto 2T of each of the 10 and of m003: dim H^0 = 0, dim H^1 = 1 and
      dim H^1_par = 0; and at s447 and at s850 the peripheral words map to elements of orders {6, 3}.
  J3. The invariant trace field has degree 2, 15, 13, 14, 14, 10 at m004, m266, s136, s447, s560, s850 and 27 at s754,
      each certified (P irreducible; every shape in Q[X]/(P); every gluing equation exact there); m004's is
      X^2 - X + 1 with no real place; it is the only degree-2 field among these seven.
  J4. As SnapPy reports: m004 is amphicheiral, and m266, s136, s447, s560, s850 and s754 are not, each with a
      symmetry group of order 2.
  Any one failing is a fault in the card as this seat reads it, or in this seat's reading; the note says which.
  Printed, not judged: the field degrees of the other 22 manifolds, SnapPy's Chern-Simons values and cusp shapes.

THE FIRST RUN, AND WHAT CHANGED AFTER IT (post hoc; the condition's text is unchanged). The first run, at commit
795b1a946 (output q0047_out_run1.txt), reported J1 False because it compared the 3-generator list in the card's order
with its own list in census order, a fault of this script's: the sets agree. J1 now compares sets. The same run found
J2's cohomology (0, 1, 0) on every class, but its peripheral clause false as this seat had read it: at s447 the two
classes send (meridian, longitude) to orders (3, 3) and (6, 6), at s850 to (1, 3) and (2, 6), never {6, 3} within one
class. The card's phrase "asymmetric [6, 3] peripheral 2T orders" fits another reading better: the order of the
peripheral image subgroup on each class, 6 on one and 3 on the other. That reading is computed now as J2*, labelled
post hoc and kept out of the verdict; J2 is judged as first written, so the verdict stays false on J2 if J2 fails.
Because J2 then fails in every run, the control could no longer rest on the verdict: it now exits 1 only when each of
its three planted errors is caught by its own check (J1, J3 and J4 each false). The second run (q0047_out_run2.txt)
used the old control rule; its decisive lines are the same as the third run's.

NOT CHECKED HERE: the lock_248 and BD_5 C_4 selections themselves (taken as the card names them), the SL(2, F_25)
parabolic searches and their hit counts, the mod-5 cusp reflection, kills_128 and kills_248, the 6 geometric 248-locks,
the integrality of the squared traces, the SL(3, Z) basis scrambling, m000, the card's controls and float count.

    python3 relays/chat1_2026-11-29_peer_q0047/q0047_check.py            # the check; exits 0, prints the verdict
    python3 relays/chat1_2026-11-29_peer_q0047/q0047_check.py --control  # three inputs made wrong; exits 1
"""
import itertools
import json
import pathlib
import sys
from fractions import Fraction

import flint
import mpmath as mp
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

CONTROL = "--control" in sys.argv


def say(text):
    print("DECISIVE: " + text, flush=True)


DATA = {r["name"]: r for r in json.loads(pathlib.Path(__file__).with_name("q0047_input.json")
                                         .read_text(encoding="utf-8"))["manifolds"]}
LOCK2 = ["m004", "m247", "m266", "s070", "s099", "s136", "s447", "s560", "s820", "s850"]
GEN3 = ["m201", "m207", "m235", "m261", "s051", "s426", "s556", "s573", "s640", "s733", "s754", "s788", "s837",
        "s854", "s882", "s890", "s942", "s961"]
if CONTROL:   # three inputs made wrong on purpose: a relator, a gluing equation, a symmetry flag
    DATA["s136"] = dict(DATA["s136"], relators=[DATA["s136"]["relators"][0] + "a"])
    g = DATA["s850"]["gluing"]
    DATA["s850"] = dict(DATA["s850"], gluing=[[g[0][0], g[0][1], -g[0][2]]] + g[1:])
    DATA["s447"] = dict(DATA["s447"], amphicheiral=True)


# ---------------------------------------------------------------- 2T as Hurwitz units, Ad, Aut
def qmul(p, q):
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
            a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)


def hurwitz():
    h = Fraction(1, 2)
    U = []
    for i in range(4):
        for s in (1, -1):
            v = [Fraction(0)] * 4
            v[i] = Fraction(s)
            U.append(tuple(v))
    U += [tuple(s) for s in itertools.product((h, -h), repeat=4)]
    return U


T2 = hurwitz()
IDX = {q: i for i, q in enumerate(T2)}
MUL = [[IDX[qmul(p, q)] for q in T2] for p in T2]
E = IDX[(1, 0, 0, 0)]
INV = [next(j for j in range(24) if MUL[i][j] == E) for i in range(24)]


def ad(i):
    q, qi = T2[i], T2[INV[i]]
    cols = []
    for e in ((0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)):
        w = qmul(qmul(q, tuple(Fraction(x) for x in e)), qi)
        cols.append(w[1:])
    return [[cols[c][r] for c in range(3)] for r in range(3)]


AD = [ad(i) for i in range(24)]


def order(i):
    n, x = 1, i
    while x != E:
        x, n = MUL[x][i], n + 1
    return n


ORD = [order(i) for i in range(24)]


def closure(gens):
    S, fr = {E}, [E]
    while fr:
        new = []
        for x in fr:
            for g in gens:
                y = MUL[x][g]
                if y not in S:
                    S.add(y)
                    new.append(y)
        fr = new
    return S


def automorphisms():
    x0, y0 = next((x, y) for x in range(24) for y in range(24) if len(closure([x, y])) == 24)
    bfs, par = [E], {E: None}
    for g in bfs:
        for s in (x0, y0):
            h = MUL[g][s]
            if h not in par:
                par[h] = (g, s)
                bfs.append(h)
    auts = []
    for x in range(24):
        for y in range(24):
            if ORD[x] != ORD[x0] or ORD[y] != ORD[y0]:
                continue
            img, phi = {x0: x, y0: y}, [None] * 24
            phi[E] = E
            for g in bfs[1:]:
                pg, s = par[g]
                phi[g] = MUL[phi[pg]][img[s]]
            if len(set(phi)) == 24 and all(phi[MUL[g][s]] == MUL[phi[g]][img[s]] for g in range(24) for s in (x0, y0)):
                auts.append(phi)
    return auts


AUT = automorphisms()


def letters(w, gens):
    return [(gens.index(c.lower()), c.isupper()) for c in w]


def evalw(w, img):
    p = E
    for i, inv in w:
        p = MUL[p][INV[img[i]] if inv else img[i]]
    return p


def surjection_classes(m):
    gens = m["generators"]
    rels = [letters(r, gens) for r in m["relators"]]
    seen, reps = set(), []
    for img in itertools.product(range(24), repeat=len(gens)):
        if img in seen:
            continue
        if all(evalw(r, img) == E for r in rels) and len(closure(list(img))) == 24:
            orb = {tuple(a[x] for x in img) for a in AUT}
            seen |= orb
            reps.append(img)
    return reps


# ---------------------------------------------------------------- linear algebra over Q
def rank(rows):
    M = [list(r) for r in rows if any(r)]
    rk, col = 0, 0
    ncol = len(M[0]) if M else 0
    while rk < len(M) and col < ncol:
        piv = next((i for i in range(rk, len(M)) if M[i][col] != 0), None)
        if piv is None:
            col += 1
            continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][col] != 0:
                f = M[i][col] / M[rk][col]
                M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        rk, col = rk + 1, col + 1
    return rk


def nullspace(rows, n):
    M = [list(r) for r in rows]
    piv_cols, rk = [], 0
    for col in range(n):
        piv = next((i for i in range(rk, len(M)) if M[i][col] != 0), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        f = M[rk][col]
        M[rk] = [x / f for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][col] != 0:
                c = M[i][col]
                M[i] = [a - c * b for a, b in zip(M[i], M[rk])]
        piv_cols.append(col)
        rk += 1
    out = []
    for fcol in (c for c in range(n) if c not in piv_cols):
        v = [Fraction(0)] * n
        v[fcol] = Fraction(1)
        for r, pc in enumerate(piv_cols):
            v[pc] = -M[r][fcol]
        out.append(v)
    return out


def mat_mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def mat_sub_id(A):
    return [[A[i][j] - (1 if i == j else 0) for j in range(3)] for i in range(3)]


I3 = [[Fraction(1 if i == j else 0) for j in range(3)] for i in range(3)]


def fox(word, img, k):
    """the 3 x 3k matrix of z -> z(word) for a cocycle z given on the generators"""
    M = [[Fraction(0)] * (3 * k) for _ in range(3)]
    pre = I3
    for i, inv in word:
        g = INV[img[i]] if inv else img[i]
        if inv:                                       # z(g^-1) = -rho(g^-1) z(g)
            blk = [[-x for x in row] for row in mat_mul(pre, AD[g])]
        else:
            blk = pre
        for r in range(3):
            for c in range(3):
                M[r][3 * i + c] += blk[r][c]
        pre = mat_mul(pre, AD[g])
    return M


def cohomology(m, img):
    gens = m["generators"]
    k = len(gens)
    rels = [letters(r, gens) for r in m["relators"]]
    d1 = [row for r in rels for row in fox(r, img, k)]
    Z1 = nullspace(d1, 3 * k)
    d0 = [row for i in range(k) for row in mat_sub_id(AD[img[i]])]
    h0 = 3 - rank(d0)
    b1 = 3 - h0
    h1 = len(Z1) - b1
    mw, lw = (letters(w, gens) for w in m["peripheral"])
    Fm, Fl = fox(mw, img, k), fox(lw, img, k)
    R = [[sum(F[r][c] * z[c] for c in range(3 * k)) for z in Z1] for F in (Fm, Fl) for r in range(3)]
    Tm, Tl = mat_sub_id(AD[evalw(mw, img)]), mat_sub_id(AD[evalw(lw, img)])
    T = Tm + Tl
    RT = [R[r] + T[r] for r in range(6)]
    par_dim = len(Z1) - rank(RT) + rank(T) if Z1 else 0
    h1par = par_dim - b1
    return h0, h1, h1par, (ORD[evalw(mw, img)], ORD[evalw(lw, img)])


def h1_is_Z(m):
    gens = m["generators"]
    rows = [[sum(1 if c == g else -1 if c == g.upper() else 0 for c in r) for g in gens] for r in m["relators"]]
    S = smith_normal_form(sp.Matrix(rows), domain=sp.ZZ)
    diag = [abs(S[i, i]) for i in range(min(S.shape))]
    nonzero = [d for d in diag if d != 0]
    return len(gens) - len(nonzero) == 1 and all(d == 1 for d in nonzero)


# ---------------------------------------------------------------- trace fields
def refine(m, dps):
    mp.mp.dps = dps
    eqs = m["gluing"]
    z = [mp.mpc(mp.mpf(a), mp.mpf(b)) for a, b in m["shapes"]]
    n = len(z)
    for _ in range(100):
        F, J = [], []
        for A, B, c in eqs:
            v = mp.mpc(1)
            for j in range(n):
                v *= z[j] ** A[j] * (1 - z[j]) ** B[j]
            F.append(v - c)
            J.append([v * (mp.mpf(A[j]) / z[j] - mp.mpf(B[j]) / (1 - z[j])) for j in range(n)])
        Jm, Fm = mp.matrix(J), mp.matrix(F)
        d = mp.lu_solve(Jm.H * Jm, -(Jm.H * Fm))
        z = [z[j] + d[j] for j in range(n)]
        if max(abs(x) for x in d) < mp.mpf(10) ** (-dps + 30):
            break
    res = max(abs(x) for x in F)
    return z, res


def lll_rel(vals, digits):
    C = mp.mpf(10) ** digits
    n = len(vals)
    rows = [[1 if i == k else 0 for i in range(n)] + [int(mp.nint(C * mp.re(v))), int(mp.nint(C * mp.im(v)))]
            for k, v in enumerate(vals)]
    L = flint.fmpz_mat(rows).lll()
    return [[int(L[i, k]) for k in range(n)] for i in range(L.nrows())]


def minpoly(x, D, digits):
    best = None
    for row in lll_rel([x ** k for k in range(D + 1)], digits):
        if not any(row):
            continue
        for f, _ in flint.fmpz_poly(row).factor()[1]:
            val = sum(mp.mpf(int(f[k])) * x ** k for k in range(f.degree() + 1))
            if f.degree() >= 1 and abs(val) < mp.mpf(10) ** (-digits // 2):
                if best is None or f.degree() < best.degree():
                    best = f
        if best is not None:
            return best
    return None


def in_field(y, x, P, digits):
    """y as a polynomial of degree < deg P in x, with rational coefficients, found by LLL; None if not found"""
    d = P.degree()
    for row in lll_rel([y] + [x ** k for k in range(d)], digits):
        if row[0] == 0:
            continue
        if row[0] < 0:
            row = [-c for c in row]
        a = row[0]
        val = mp.fsum(mp.mpf(-c) / a * x ** k for k, c in enumerate(row[1:]))
        if abs(val - y) < mp.mpf(10) ** (-digits // 2):
            return flint.fmpq_poly([flint.fmpq(-c, a) for c in row[1:]])
    return None


def exact_gluing(m, polys, P):
    Pq = flint.fmpq_poly([int(c) for c in P.coeffs()])
    one = flint.fmpq_poly([1])
    for A, B, c in m["gluing"]:
        lhs, rhs = one, flint.fmpq_poly([c])
        for j, (a, b) in enumerate(zip(A, B)):
            z, w = polys[j], one - polys[j]
            for base, e in ((z, a), (w, b)):
                for _ in range(abs(e)):
                    if e > 0:
                        lhs = (lhs * base) % Pq
                    else:
                        rhs = (rhs * base) % Pq
        if ((lhs - rhs) % Pq).degree() >= 0:
            return False
    return True


def trace_field(m):
    z, res = refine(m, 1500)
    if res > mp.mpf("1e-1300"):
        return None
    for x in [z[0], mp.fsum((j + 1) * z[j] for j in range(len(z)))]:
        P = minpoly(x, 40, 1300)
        if P is None:
            continue
        polys = [in_field(y, x, P, 1300) for y in z]
        if any(p is None for p in polys):
            continue
        fac = P.factor()[1]
        if len(fac) == 1 and fac[0][1] == 1:
            ok = exact_gluing(m, polys, P)
            X = sp.Symbol("X")
            r1 = sp.Poly([int(c) for c in reversed(P.coeffs())], X).count_roots()
            return P.degree(), ok, r1, [int(c) for c in P.coeffs()]
    return None


def main():
    n2 = all(len(DATA[n]["generators"]) == 2 for n in LOCK2 + ["m003"])
    n3 = all(len(DATA[n]["generators"]) == 3 for n in GEN3)
    hz2 = [n for n in LOCK2 if h1_is_Z(DATA[n])]
    hz3 = [n for n in GEN3 if h1_is_Z(DATA[n]) and surjection_classes(DATA[n])]
    j1 = n2 and n3 and set(hz2) == {"m004", "m266", "s136", "s447", "s560", "s850"} and \
        set(hz3) == {"s573", "s890", "s754"}
    say("J1 presentations 2-gen: %s, 3-gen: %s; H_1 = Z among the 10: %s; H_1 = Z onto 2T among the 18: %s; as the "
        "card says: %s" % (n2, n3, hz2, hz3, j1))
    j2, per = True, {}
    for n in LOCK2 + ["m003"]:
        reps = surjection_classes(DATA[n])
        rows = [cohomology(DATA[n], img) for img in reps]
        per[n] = sorted({tuple(sorted(r[3])) for r in rows})
        good = bool(reps) and all(r[:3] == (0, 1, 0) for r in rows)
        j2 = j2 and good
        print("  %s: %d classes, (h0, h1, h1_par) %s, peripheral orders %s"
              % (n, len(reps), sorted({r[:3] for r in rows}), per[n]), flush=True)
    coh = j2
    j2 = j2 and per["s447"] == [(3, 6)] and per["s850"] == [(3, 6)]
    say("J2 (h0, h1, h1_par) = (0, 1, 0) on every class of the 10 and m003: %s; peripheral orders {6, 3} at s447 and "
        "s850 as this seat read the card: %s; J2 holds: %s" % (coh, per["s447"] == [(3, 6)] and per["s850"] == [(3, 6)],
                                                             j2))
    sub = {}
    for n in ["m004", "m266", "s136", "s447", "s560", "s850"]:
        m = DATA[n]
        mw, lw = (letters(w, m["generators"]) for w in m["peripheral"])
        sub[n] = sorted((len(closure([evalw(mw, img), evalw(lw, img)])) for img in surjection_classes(m)),
                        reverse=True)
    asym = sorted(n for n, v in sub.items() if len(set(v)) > 1)
    say("J2* (post hoc, not in the condition) the order of the peripheral image subgroup on each class: %s; the "
        "classes differ at %s" % (sub, asym))
    fields = {}
    for n in LOCK2 + ["m003"] + GEN3:
        fields[n] = trace_field(DATA[n])
        f = fields[n]
        print("  %s: degree %s, certified %s, real places %s" % (n, f and f[0], f and f[1], f and f[2]), flush=True)
    want = {"m004": 2, "m266": 15, "s136": 13, "s447": 14, "s560": 14, "s850": 10, "s754": 27}
    j3 = all(fields[n] is not None and fields[n][0] == d and fields[n][1] for n, d in want.items()) and \
        fields["m004"][3] == [1, -1, 1] and fields["m004"][2] == 0 and \
        [n for n in want if fields[n] and fields[n][0] == 2] == ["m004"]
    say("J3 trace-field degrees %s, each certified exactly: %s" % ({n: fields[n] and fields[n][0] for n in want}, j3))
    chi = ["m266", "s136", "s447", "s560", "s850", "s754"]
    j4 = DATA["m004"]["amphicheiral"] and not any(DATA[n]["amphicheiral"] for n in chi) and \
        all(DATA[n]["symmetry_order"] == 2 for n in chi)
    say("J4 SnapPy: m004 amphicheiral, the six chiral with symmetry order 2: %s" % j4)
    for n in ["m004"] + chi:
        print("  %s: Chern-Simons %s, cusp shape %s" % (n, DATA[n]["chern_simons"], DATA[n]["cusp_shape"]))
    verdict = j1 and j2 and j3 and j4
    failing = [k for k, v in (("J1", j1), ("J2", j2), ("J3", j3), ("J4", j4)) if not v]
    if CONTROL:   # each planted error must be caught by its own check: J1, J3 and J4 must each fail
        caught = not j1 and not j3 and not j4
        print("CONTROL: the checks %s the errors made on purpose (J1, J3, J4 each fail: %s)"
              % ("caught" if caught else "MISSED", caught))
        return 1 if caught else 0
    say("VERDICT: the card holds where this seat checks it (J1-J4): %s; failing: %s" % (verdict, failing))
    return 0


if __name__ == "__main__":
    sys.exit(main())
