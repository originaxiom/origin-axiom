#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): an independent recomputation for card Q0070 (the six H_1 = Z survivors: 2T counts, Alexander polynomials
by Fox calculus, |Delta(-1)|, and amphicheirality). sympy and the standard library; my own SnapPy 3.3.2 presentations
(sm2_Q0026_census.json) and SnapPy's symmetry-group answer frozen in sm2_Q0070_snappy.json, both beside this script.

    python3 relays/claims/banking/code/sm2_Q0070_alexander.py            # the card's statements
    python3 relays/claims/banking/code/sm2_Q0070_alexander.py --control  # the abelianization's sign flipped on b: Delta must change
"""
import itertools, json, pathlib, sys
from fractions import Fraction as Fr
import sympy as sp

CONTROL = "--control" in sys.argv
HERE = pathlib.Path(__file__).resolve().parent
DATA = {m["name"]: m for m in json.loads((HERE / "sm2_Q0026_census.json").read_text())["manifolds"]}
SNAP = json.loads((HERE / "sm2_Q0070_snappy.json").read_text())["rows"]
NAMES = ["m004", "m266", "s136", "s447", "s560", "s850"]
t = sp.symbols("t")
def abel(m):
    E = [[sum(1 if c == chr(97 + k) else -1 if c == chr(65 + k) else 0 for c in w) for k in range(len(m["gens"]))] for w in m["rels"]]
    ns = sp.Matrix(E).nullspace()
    v = ns[0]; v = v * sp.ilcm(*[sp.fraction(x)[1] for x in v]); g = sp.igcd(*[int(x) for x in v]); v = [int(x) // g for x in v]
    if CONTROL: v[1] = -v[1]
    return v
def fox(w, k, wv):
    """the Fox derivative d w / d x_k under the abelianization x_j -> t^wv[j]"""
    out = 0; pref = 0
    for c in w:
        j = ord(c.lower()) - 97; e = wv[j]
        if c.islower():
            if j == k: out += t ** pref
            pref += e
        else:
            pref -= e
            if j == k: out -= t ** pref
    return sp.expand(out * t ** (len(w) * max(abs(x) for x in wv)))     # a power of t clears the negative exponents
def alexander(m):
    wv = abel(m); g = len(m["gens"])
    assert g == 2 and len(m["rels"]) == 1, "a two-generator one-relator presentation"
    w = m["rels"][0]
    # Fox's fundamental formula: (dR/da)(t^wa - 1) + (dR/db)(t^wb - 1) = 0 under the abelianization, and for a deficiency-one
    # presentation Delta = (dR/da) (t - 1)/(t^wb - 1) = -(dR/db) (t - 1)/(t^wa - 1), up to units
    if wv[1] != 0:
        G = sp.cancel(fox(w, 0, wv) * (t - 1) / (t ** wv[1] - 1)) if wv[1] > 0 else sp.cancel(fox(w, 0, wv) * (t - 1) * t ** (-wv[1]) / (1 - t ** (-wv[1])))
    else:
        G = sp.cancel(fox(w, 1, wv) * (t - 1) / (t ** wv[0] - 1)) if wv[0] > 0 else sp.cancel(fox(w, 1, wv) * (t - 1) * t ** (-wv[0]) / (1 - t ** (-wv[0])))
    P = sp.Poly(sp.expand(G), t)
    while P.degree() > 0 and P.eval(0) == 0: P = sp.Poly(sp.cancel(P.as_expr() / t), t)
    c = P.all_coeffs()
    if c[0] < 0: P = -P
    return P
# 2T = SL(2, 3): surjections from my own presentations, modulo |Aut(2T)| = 24
EL = [((a, b), (c, d)) for a, b, c, d in itertools.product(range(3), repeat=4) if (a * d - b * c) % 3 == 1]
MUL = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) % 3 for j in range(2)) for i in range(2))
IX = {g: i for i, g in enumerate(EL)}; TAB = [[IX[MUL(A, B)] for B in EL] for A in EL]
E0 = IX[((1, 0), (0, 1))]; INV = [next(j for j in range(24) if TAB[i][j] == E0) for i in range(24)]
def two_t(m):
    cnt = 0
    for img in itertools.product(range(24), repeat=len(m["gens"])):
        ok = True
        for w in m["rels"]:
            x = E0
            for c in w:
                g = img[ord(c.lower()) - 97]; x = TAB[x][g if c.islower() else INV[g]]
            if x != E0: ok = False; break
        if not ok: continue
        S = {E0} | set(img); fr = list(S)
        while fr:
            nx = []
            for a in fr:
                for g in img:
                    b = TAB[a][g]
                    if b not in S: S.add(b); nx.append(b)
            fr = nx
        if len(S) == 24: cnt += 1
    return cnt // 24
TT = {n: two_t(DATA[n]) for n in NAMES}
print("DECISIVE: 2T classes on the six: %s" % [TT[n] for n in NAMES])
res = {}
for n in NAMES + ["m003"]:
    P = alexander(DATA[n]); c = P.all_coeffs()
    res[n] = (P.degree(), abs(int(P.eval(-1))), c == c[::-1], sp.rem(P.as_expr(), t ** 2 - 3 * t + 1, t) == 0)
for n in NAMES + ["m003"]:
    d, dm1, pal, gold = res[n]
    print("   %s: deg Delta = %d, |Delta(-1)| = %d, palindromic %s, t^2 - 3t + 1 divides it %s; amphicheiral (SnapPy) %s"
          % (n, d, dm1, pal, gold, SNAP[n].get("amphicheiral")))
degs = [res[n][0] for n in NAMES]; vals = [res[n][1] for n in NAMES]
print("DECISIVE: degrees %s; |Delta(-1)| %s; all divisible by 5: %s; all palindromic: %s" % (degs, vals, all(v % 5 == 0 for v in vals), all(res[n][2] for n in NAMES)))
gold = [n for n in NAMES if res[n][3]]; amph = [n for n in NAMES if SNAP[n].get("amphicheiral")]
print("DECISIVE: t^2 - 3t + 1 divides Delta only for %s; amphicheiral among the six: %s" % (gold, amph))
ok = all(TT[n] == 2 for n in NAMES) and degs == [2, 40, 24, 18, 30, 12] and vals == [5, 5, 5, 15, 15, 5] and all(res[n][2] for n in NAMES) and gold == ["m004"] and amph == ["m004"]
print("RESULT: the card's claim %s" % ("holds" if ok and not CONTROL else "does not come out"))
sys.exit(0 if ok and not CONTROL else 1)
