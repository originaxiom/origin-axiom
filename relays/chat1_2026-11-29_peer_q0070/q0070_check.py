#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0070 (fam3-v1-high-02): a second computation in other code, by other means.

The card proves four things about the six census survivors m004, m266, s136, s447, s560, s850: two 2T classes each,
their Alexander polynomials (degrees, values at -1, m004's golden factor and its coprimality), m004's Eisenstein
parabolic holonomy with cusp modulus squared -12, and m004 as the only amphicheiral one. This script checks each, by its
own route where it can:
  - 2T classes: 2T as the 24 Hurwitz unit quaternions (the card takes SL(2, F_3)), Aut(2T) by brute force;
  - the Alexander polynomial computed twice, from each of the two Fox derivatives of the one relator, which must agree;
  - m004's parabolic holonomy from the figure-eight's 2-bridge presentation b(5, 3), not from SnapPy's presentation:
    the Riley polynomial, the longitude w w*, and its translation c relative to the meridian's, exactly in Q[t]/(f);
  - chirality from SnapPy's Chern-Simons values (mod 1/2, as SnapPy gives them): an amphicheiral manifold has
    CS = -CS mod 1/2, so CS in {0, 1/4} mod 1/2; a value at least 0.01 away from both is an obstruction. The card uses
    PSL(2, F_p) trace tuples instead; this is another obstruction, not the card's.
Presentations, peripheral words and Chern-Simons values are this seat's own SnapPy extraction (census_input.json, the
same bytes as relays/chat1_2026-11-29_peer_q0047/q0047_input.json). Standard library and sympy. It imports nothing of
the producer's and reads no file of theirs.

THE CONDITION, written before any of this was run. The card holds where this seat checks it if and only if all of:
  N1. Each of the six has exactly 2 classes of surjection onto 2T modulo Aut(2T), with |Aut(2T)| = 24.
  N2. For each of the six, the two Fox routes give the same polynomial up to a unit; it is monic and palindromic; the
      degrees are [2, 40, 24, 18, 30, 12] and |Delta(-1)| = [5, 5, 5, 15, 15, 5] in the order m004, m266, s136, s447,
      s560, s850; m004's is t^2 - 3t + 1, and it is coprime to each of the other five.
  N3. The figure-eight's parabolic representations a -> [[1, 1], [0, 1]], b -> [[1, 0], [t, 1]] are cut out by an
      irreducible quadratic f (the card's x_3^2 - x_3 + 1 up to t -> -t); the longitude is -[[1, c], [0, 1]] there, and
      c^2 = -12 in Q[t]/(f).
  N4. SnapPy's Chern-Simons value of m004 lies within 0.01 of {0, 1/4} mod 1/2, and those of the other five lie at
      least 0.01 away from it, so m004 is the only one not obstructed from amphicheirality.
  Any one failing is a fault in the card as this seat reads it, or in this seat's reading; the note says which.
  Printed, not judged: m003's Alexander polynomial and value at -1.

THE FIRST RUN, AND WHAT CHANGED AFTER IT (post hoc; the condition is unchanged). The first run, at commit 657d6bb7d
(output q0070_out_run1.txt), printed N1 and N2 and then stopped with a traceback in N3: it handed sympy's gcd_list a
list of Poly objects, which that function does not take. The list now holds expressions; nothing else changed.

NOT CHECKED HERE: the PSL(2, F_p) obstruction primes [17, 17, 13, 13, 11] and the card's Bezout slope-shift rule; the
Groebner derivation as the card does it; the D_5 -> BD_5 spinor lifting it says 5 | |Delta(-1)| explains; fiberedness
beyond the monic Alexander polynomial (monic is necessary for a fibration, not sufficient); the card's controls.

    python3 relays/chat1_2026-11-29_peer_q0070/q0070_check.py            # the check; exits 0, prints the verdict
    python3 relays/chat1_2026-11-29_peer_q0070/q0070_check.py --control  # one input made wrong per part; exits 1
"""
import itertools
import json
import pathlib
import sys
from fractions import Fraction

import sympy as sp

CONTROL = "--control" in sys.argv
SIX = ["m004", "m266", "s136", "s447", "s560", "s850"]
DATA = {r["name"]: r for r in json.loads(pathlib.Path(__file__).with_name("census_input.json")
                                         .read_text(encoding="utf-8"))["manifolds"]}
if CONTROL:   # one input made wrong per part
    DATA["s136"] = dict(DATA["s136"], relators=[DATA["s136"]["relators"][0] + "a"])           # N1
    DATA["s447"] = dict(DATA["s447"], relators=[DATA["s447"]["relators"][0] + "bb"])          # N2
    DATA["s850"] = dict(DATA["s850"], chern_simons="0.25000001")                               # N4


def say(text):
    print("DECISIVE: " + text, flush=True)


# ---------------------------------------------------------------- 2T as Hurwitz units
def qmul(p, q):
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
            a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)


h = Fraction(1, 2)
T2 = []
for i in range(4):
    for s in (1, -1):
        v = [Fraction(0)] * 4
        v[i] = Fraction(s)
        T2.append(tuple(v))
T2 += [tuple(x) for x in itertools.product((h, -h), repeat=4)]
IDX = {q: i for i, q in enumerate(T2)}
MUL = [[IDX[qmul(p, q)] for q in T2] for p in T2]
E = IDX[(1, 0, 0, 0)]
INV = [next(j for j in range(24) if MUL[i][j] == E) for i in range(24)]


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
            k = MUL[g][s]
            if k not in par:
                par[k] = (g, s)
                bfs.append(k)
    out = []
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
                out.append(phi)
    return out


AUT = automorphisms()


def classes_onto_2t(m):
    gens = m["generators"]
    rels = [[(gens.index(c.lower()), c.isupper()) for c in r] for r in m["relators"]]
    seen, n = set(), 0
    for img in itertools.product(range(24), repeat=len(gens)):
        if img in seen:
            continue
        ok = True
        for r in rels:
            p = E
            for i, inv in r:
                p = MUL[p][INV[img[i]] if inv else img[i]]
            if p != E:
                ok = False
                break
        if ok and len(closure(list(img))) == 24:
            seen |= {tuple(a[x] for x in img) for a in AUT}
            n += 1
    return n


# ---------------------------------------------------------------- Alexander polynomials by Fox calculus
t = sp.Symbol("t")


def alexander(m):
    gens = m["generators"]
    rel = m["relators"][0]
    ea = sum(1 if c == gens[0] else -1 if c == gens[0].upper() else 0 for c in rel)
    eb = sum(1 if c == gens[1] else -1 if c == gens[1].upper() else 0 for c in rel)
    g = sp.igcd(ea, eb)
    wa, wb = eb // g, -ea // g                     # w : pi_1 ->> Z with w(R) = wa ea + wb eb = 0
    w = {gens[0]: wa, gens[1]: wb}

    def fox(x):
        out, pos = 0, 0
        for c in rel:
            if c == x:
                out += t ** pos
                pos += w[x]
            elif c == x.upper():
                pos -= w[x]
                out -= t ** pos
            else:
                pos += w[c.lower()] * (1 if c.islower() else -1)
        return sp.together(out)

    def route(d, wo):
        if wo == 0:
            return None
        q = sp.cancel(d * (t - 1) / (t ** wo - 1))
        num, den = sp.fraction(sp.together(q))
        P = sp.Poly(sp.expand(num), t)
        if not sp.Poly(den, t).is_monomial:
            return None
        coeffs = P.all_coeffs()
        while coeffs and coeffs[-1] == 0:
            coeffs = coeffs[:-1]
        P = sp.Poly(coeffs, t)
        if P.LC() < 0:
            P = -P
        return P
    P1 = route(fox(gens[0]), wb)
    P2 = route(-fox(gens[1]), wa)
    if P1 is None:
        P1 = P2
    if P2 is None:
        P2 = P1
    return P1, P2


# ---------------------------------------------------------------- the figure-eight's parabolic representation
def m004_parabolic():
    x = sp.Symbol("x")
    a = sp.Matrix([[1, 1], [0, 1]])
    b = sp.Matrix([[1, 0], [x, 1]])
    ai, bi = a.inv(), b.inv()
    L = {"a": a, "A": ai, "b": b, "B": bi}
    W = "bABa"
    if CONTROL:                                    # wrong on purpose: a different relator word
        W = "baBa"

    def word(s):
        M = sp.eye(2)
        for c in s:
            M = M * L[c]
        return M
    D = sp.expand(word("a" + W) - word(W + "b"))
    nz = [e for e in D if e != 0]
    if not nz:
        return False, None, None
    g = sp.gcd_list(nz)
    f = [fa for fa, _ in sp.factor_list(g)[1] if sp.Poly(fa, x).degree() >= 1 and fa != x]
    if len(f) != 1 or sp.Poly(f[0], x).degree() != 2:
        return False, f, None
    f = sp.Poly(f[0], x)
    lam = word(W + W[::-1])
    red = lambda e: sp.rem(sp.Poly(sp.expand(e), x), f).as_expr()
    lr = [[red(lam[i, j]) for j in range(2)] for i in range(2)]
    shape_ok = lr[0][0] == -1 and lr[1][1] == -1 and lr[1][0] == 0
    c = -lr[0][1]
    c2 = red(c * c)
    card_form = sp.Poly(x ** 2 - x + 1, x) in (f, sp.Poly(f.as_expr().subs(x, -x), x))
    return shape_ok and c2 == -12 and f.is_irreducible and card_form, f.as_expr(), c2


def cs_dist(v):
    r = float(str(v).replace(" E", "E")) % 0.5
    return min(abs(r - 0.0), abs(r - 0.25), abs(r - 0.5))


def main():
    r = {}
    cls = {n: classes_onto_2t(DATA[n]) for n in SIX}
    r["N1"] = len(AUT) == 24 and all(cls[n] == 2 for n in SIX)
    say("N1 |Aut(2T)| = %d; classes onto 2T %s; as the card says: %s" % (len(AUT), [cls[n] for n in SIX], r["N1"]))
    al = {n: alexander(DATA[n]) for n in SIX + ["m003"]}
    agree = all(al[n][0] == al[n][1] for n in SIX)
    pals = {}
    for n in SIX:
        P = al[n][0]
        cs = P.all_coeffs()
        pals[n] = P.LC() == 1 and cs == cs[::-1]
    deg = [al[n][0].degree() for n in SIX]
    val = [abs(al[n][0].eval(-1)) for n in SIX]
    gold = al["m004"][0] == sp.Poly(t ** 2 - 3 * t + 1, t)
    copr = all(sp.gcd(al["m004"][0], al[n][0]).degree() == 0 for n in SIX[1:])
    r["N2"] = agree and all(pals.values()) and deg == [2, 40, 24, 18, 30, 12] and val == [5, 5, 5, 15, 15, 5] and \
        gold and copr
    say("N2 the two Fox routes agree: %s; monic palindromic: %s; degrees %s; |Delta(-1)| %s; m004 t^2 - 3t + 1: %s, "
        "coprime to the others: %s; as the card says: %s" % (agree, all(pals.values()), deg, val, gold, copr, r["N2"]))
    print("  m003: Delta = %s, |Delta(-1)| = %s" % (al["m003"][0].as_expr(), abs(al["m003"][0].eval(-1))))
    ok3, f, c2 = m004_parabolic()
    r["N3"] = ok3
    say("N3 figure-eight parabolic: f = %s, longitude translation squared = %s; as the card says: %s" % (f, c2, ok3))
    d = {n: cs_dist(DATA[n]["chern_simons"]) for n in SIX}
    r["N4"] = d["m004"] < 0.01 and all(d[n] >= 0.01 for n in SIX[1:])
    say("N4 distance of SnapPy's Chern-Simons from {0, 1/4} mod 1/2: %s; only m004 unobstructed: %s"
        % ({n: round(d[n], 4) for n in SIX}, r["N4"]))
    if CONTROL:
        caught = not any(r.values())
        print("CONTROL: the checks %s the errors made on purpose (N1-N4 each fail: %s)"
              % ("caught" if caught else "MISSED", caught))
        return 1 if caught else 0
    say("VERDICT: the card holds where this seat checks it (N1-N4): %s; failing: %s"
        % (all(r.values()), [k for k, v in r.items() if not v]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
