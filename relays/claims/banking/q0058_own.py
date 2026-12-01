#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0058: an own recomputation from the claim card's definitions alone, sharing nothing
with the producer's code. Derivation only: no value is compared with a measured one. Exact over Z.
  1-3 for the card's relation read as written (lhs rhs^-1 = 1) and with its halves joined (lhs rhs = 1): the Alexander
     polynomial (Fox calculus), the surjections onto D_5 up to Aut(D_5), H_1 of K_10 = ker(phi), H_5 = phi^-1(Z_2) and the
     cyclic C_5 from the lifted presentation 2-complex (Smith normal form), and the cusp partitions with a taken as a
     meridian (the card names no peripheral words);
  4 J_CKM / Y_B: checked for what the card leaves undefined.
    python3 relays/claims/banking/q0058_own.py               the decisive run
    python3 relays/claims/banking/q0058_own.py --control     the failing control: the relator's last letter changed
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
from itertools import product
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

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


# two readings of the card's relation "a b^-1 a^-1 b a = b^-1 a b a^-1 b^-1": as written (lhs rhs^-1 = 1), and with "=" read
# as joining the two halves into one relator (lhs rhs = 1)
LHS, RHS = "aBAba", ("BabAb" if CONTROL else "BabAB")
INVL = {"a": "A", "A": "a", "b": "B", "B": "b"}
READINGS = [("as written, lhs rhs^-1", LHS + "".join(INVL[c] for c in reversed(RHS))), ("joined, lhs rhs", LHS + RHS)]

# D_5 as the affine maps x -> s x + t of Z/5, s = +-1
D5 = [(s, t) for s in (1, -1) for t in range(5)]
def mul(g, h):                      # first g, then h (right action)
    return (g[0] * h[0], (h[0] * g[1] + h[1]) % 5)
def inv(g):
    return (g[0], (-g[0] * g[1]) % 5)
E = (1, 0)


def word(w, img):
    x = E
    for c in w:
        x = mul(x, img[c])
    return x


def gen_closure(gs):
    S, front = {E}, [E]
    while front:
        x = front.pop()
        for g in gs:
            y = mul(x, g)
            if y not in S:
                S.add(y); front.append(y)
    return S


def aut(g, u, v):                   # conjugation by x -> u x + v
    s, t = g
    return (s, (u * t + v - s * v) % 5)


def coset_action(gimg, sub):
    G = gen_closure(list(gimg.values()))
    cos, idx = [], {}
    for g in sorted(G):
        c = frozenset(mul(h, g) for h in sub)
        if c not in idx:
            idx[c] = len(cos); cos.append(c)
    return len(cos), {x: [idx[frozenset(mul(y, gx) for y in c)] for c in cos] for x, gx in gimg.items()}


def h1(n, perm, rel):
    gens = ["a", "b"]
    full = dict(perm)
    for x in gens:
        q = [0] * n
        for i in range(n):
            q[perm[x][i]] = i
        full[INVL[x]] = q
    col = {(c, x): c * 2 + k for c in range(n) for k, x in enumerate(gens)}
    d2 = []
    for c0 in range(n):
        row = [0] * (2 * n); c = c0
        for ch in rel:
            if ch in gens:
                row[col[(c, ch)]] += 1; c = full[ch][c]
            else:
                c = full[ch][c]; row[col[(c, INVL[ch])]] -= 1
        assert c == c0
        d2.append(row)
    M = Matrix(d2)
    snf = smith_normal_form(M, domain=ZZ)
    tors = sorted(abs(snf[i, i]) for i in range(min(snf.shape)) if abs(snf[i, i]) > 1)
    return 2 * n - (n - 1) - M.rank(), tors


def cusps(n, perm):
    seen, out = set(), []
    for i in range(n):
        if i in seen:
            continue
        j, k = i, 0
        while True:
            seen.add(j); k += 1; j = perm["a"][j]
            if j == i:
                break
        out.append(k)
    return sorted(out)


def alexander(rel):
    """the Alexander polynomial from the Fox derivative in a, up to units, as integer coefficients"""
    ea = sum((c == "a") - (c == "A") for c in rel); eb = sum((c == "b") - (c == "B") for c in rel)
    from math import gcd
    g = gcd(ea, eb); p, q = eb // g, -ea // g
    poly = {}; e = 0
    for c in rel:
        if c == "a":
            poly[e] = poly.get(e, 0) + 1
        if c == "A":
            poly[e - p] = poly.get(e - p, 0) - 1
        e += {"a": p, "A": -p, "b": q, "B": -q}[c]
    ks = [k for k in sorted(poly) if poly[k]]
    cf = [poly[k] for k in range(ks[0], ks[-1] + 1)]
    return (cf if cf[-1] > 0 else [-x for x in cf]), (p, q)


out = {}
for name, rel in READINGS:
    homs = [(A, B) for A, B in product(D5, D5)
            if word(rel, {"a": A, "b": B, "A": inv(A), "B": inv(B)}) == E and len(gen_closure([A, B])) == 10]
    ncls = len({min((aut(A, u, v), aut(B, u, v)) for u in (1, 2, 3, 4) for v in range(5)) for A, B in homs})
    cf, (p, q) = alexander(rel)
    r = {"Alexander": cf, "D5 surjections, classes": (len(homs), ncls)}
    if homs:
        A, B = homs[0]
        img = {"a": A, "b": B}
        nK, pK = coset_action(img, [E])
        nH, pH = coset_action(img, [E, A])
        r["ord phi(a)"] = 2 if (mul(A, A) == E and A != E) else 5
        r["K10"] = (nK,) + h1(nK, pK, rel) + (cusps(nK, pK),)
        r["H5"] = (nH,) + h1(nH, pH, rel) + (cusps(nH, pH),)
    pC = {"a": [(i + p) % 5 for i in range(5)], "b": [(i + q) % 5 for i in range(5)]}
    r["C5"] = (5,) + h1(5, pC, rel) + (cusps(5, pC),)
    out[name] = r
w, j = out[READINGS[0][0]], out[READINGS[1][0]]
claim = lambda r: (r.get("K10", (0, 0))[1] == 5 and r.get("H5", (0, 0))[1] == 3 and r["C5"][1:3] == (1, [11, 11])
                   and r.get("K10", [0] * 4)[3] == [2] * 5 and r.get("H5", [0] * 4)[3] == [1, 2, 2])
show("1 as written (lhs rhs^-1 = 1): Alexander coefficients, D_5 surjections and classes, (degree, b_1, torsion, cusps) "
     "of K_10, H_5, C_5:", (w["Alexander"], w["D5 surjections, classes"], w.get("K10"), w.get("H5"), w["C5"]), True)
show("2 joined (lhs rhs = 1): the same:", (j["Alexander"], j["D5 surjections, classes"], j.get("K10"), j.get("H5"), j["C5"]),
     claim(j))
show("3 the card's cover homology holds as written / joined:", (claim(w), claim(j)), claim(j))
show("4 J_CKM / Y_B mirror invariance computable from the card:",
     "False; undefined on the card: J_CKM's matrices, Y_B_proxy and the two-flavor sign convention (frame C flavored "
     "leptogenesis, by reference); and its selection by Y_B > 0 uses the measured sign, which this seat does not evaluate", True)
sys.exit(0 if not CONTROL else (1 if not ok else 0))
