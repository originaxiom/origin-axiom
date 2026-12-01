"""sm3 (fam1-v1-unset-06): banking recomputation for Q0146 (correction 1: the census read from its file at main's path), the parts the card defines (standard library, sympy, mpmath),
from the census on main (the record; read under M3).

alpha, the longitudes, the Alexander polynomial by Fox calculus, its Mahler measure, the Nielsen reduction and Brown's
end counts, surjections onto 2T, 2O, D_5, 2I, SL(2, F_25) (counted with a over class representatives, b over the group,
surjectivity by closure stopped past half the group) and their conjugacy orbits, the parabolic SL(2, F_25) longitudes,
2T's longitudinal orders. The E_8 spectrum taken from Q0008 is not defined on the card and is not computed. Plain run:
DECISIVE lines, exit 0. --control plants m015's relator with two letters swapped (abbAAbabBBB, the exponent sums kept); its Alexander polynomial,
Mahler measure and counts then differ from the card's and the run exits 1.
"""
import json
import subprocess
import sys
from math import gcd
import mpmath as mp
import sympy as sp

mp.mp.dps = 60
CENSUS_SHA = "217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d"
CARD = {"m004": ("aaabABBAb", "ab", "aBAbABab"), "m015": ("abbAAbbaBBB", "bA", "abbAAAbb"),
        "s447": ("aabbbbaabbbbABBBAbbbb", "Ba", "bbbaaabbbb")}
INV = {"a": "A", "A": "a", "b": "B", "B": "b"}


def census():
    """the census file at main's path (data/census/, present on this branch as on main), else through git; the SHA-256
    is checked either way"""
    import hashlib
    import os
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "data", "census", "census_le6_one_cusped.json")
    if os.path.exists(path):
        with open(path, "rb") as f:
            raw = f.read()
    else:
        raw = subprocess.run(["git", "show", "origin/main:data/census/census_le6_one_cusped.json"], capture_output=True,
                             check=True).stdout
    sha = hashlib.sha256(raw).hexdigest()
    d = json.loads(raw)
    rec = {r["name"]: r for r in d["manifolds"] if r["name"] in CARD}
    return sha, rec


def esum(w, g):
    return w.count(g) - w.count(g.upper())


def inverse(w):
    return "".join(INV[c] for c in reversed(w))


def power(w, n):
    return w * n if n >= 0 else inverse(w) * (-n)


def reduce_(w):
    out = []
    for c in w:
        if out and out[-1] == INV[c]:
            out.pop()
        else:
            out.append(c)
    return "".join(out)


def topology(R, mer, lon):
    ra, rb = esum(R, "a"), esum(R, "b")
    al = {"a": -rb, "b": ra}
    val = lambda w: sum(al[c.lower()] * (1 if c.islower() else -1) for c in w)
    if val(mer) < 0:
        al = {"a": rb, "b": -ra}
    wm, wl = val(mer), val(lon)
    lon_hom = reduce_(power(mer, -wl) + power(lon, wm))
    best = None
    for p in range(-20, 21):
        for q in range(-20, 21):
            if p * wm + q * wl == 1 and (best is None or abs(p) + abs(q) < abs(best[0]) + abs(best[1])):
                best = (p, q)
    if best is None:
        best = (0, 0)
    mu_hom = reduce_(power(mer, best[0]) + power(lon, best[1]))
    # Alexander polynomial by Fox calculus
    t = sp.symbols("t")
    gen = "b" if al["b"] != 0 else "a"
    other = "a" if gen == "b" else "b"
    fox, pre = sp.Integer(0), 0
    for c in R:
        if c == other:
            fox += t ** pre
            pre += al[other]
        elif c == other.upper():
            pre -= al[other]
            fox -= t ** pre
        else:
            pre += al[c.lower()] * (1 if c.islower() else -1)
    k = abs(al[gen])
    num = sp.expand(fox * (t - 1))
    den = t ** k - 1
    q_, r_ = sp.div(sp.Poly(sp.expand(num * t ** 40), t), sp.Poly(den, t))
    assert r_.is_zero
    c = q_.all_coeffs()
    while c and c[-1] == 0:
        c.pop()
    while c and c[0] == 0:
        c.pop(0)
    if c[0] < 0:
        c = [-x for x in c]
    poly = sp.Poly(c, t)
    d1 = abs(poly.eval(-1))
    roots = mp.polyroots([mp.mpf(int(x)) for x in c], maxsteps=400, extraprec=400)
    mahler = abs(c[0]) * mp.fprod([abs(z) for z in roots if abs(z) > 1])
    # Nielsen reduction: generators as values (va, vb); expressions of a, b in the current basis (symbols 1, 2)
    basis_val = [al["a"], al["b"]]
    expr = {"a": [(0, 1)], "b": [(1, 1)]}            # lists of (symbol, +-1)

    def subst(e, i, j, kk):
        # basis symbol i becomes i' = i * j^kk, so i = i' * j^-kk
        out = []
        for s, e_ in e:
            if s == i:
                piece = [(i, 1)] + [(j, -1 if kk > 0 else 1)] * abs(kk)
                out += piece if e_ == 1 else [(x, -y) for x, y in reversed(piece)]
            else:
                out.append((s, e_))
        return out
    while 0 not in basis_val:
        i, j = (0, 1) if abs(basis_val[0]) >= abs(basis_val[1]) else (1, 0)
        kk = -(basis_val[i] // basis_val[j]) if basis_val[i] % basis_val[j] == 0 else -int(basis_val[i] / basis_val[j])
        basis_val[i] += kk * basis_val[j]
        for g in expr:
            expr[g] = subst(expr[g], i, j, kk)
    xi = basis_val.index(0)
    ti = 1 - xi
    tsign = 1 if basis_val[ti] == 1 else -1
    assert abs(basis_val[ti]) == 1
    letters = []
    for ch in R:
        e = expr[ch.lower()]
        e = e if ch.islower() else [(s, -y) for s, y in reversed(e)]
        letters += [("x" if s == xi else "t", y * (tsign if s == ti else 1)) for s, y in e]
    red = []
    for l in letters:
        if red and red[-1][0] == l[0] and red[-1][1] == -l[1]:
            red.pop()
        else:
            red.append(l)
    while len(red) > 1 and red[0][0] == red[-1][0] and red[0][1] == -red[-1][1]:
        red = red[1:-1]
    h, lev = 0, []
    for g, y in red:
        if g == "t":
            h += y
        else:
            lev.append(h)
    kmin, kmax = min(lev), max(lev)
    ends = (lev.count(kmin), lev.count(kmax))
    span = kmax - kmin
    genus = span // 2 if ends == (1, 1) else -1
    return dict(alpha=(al["a"], al["b"]), wm=wm, wl=wl, lon_hom=lon_hom, mu_hom=mu_hom, alex=c, ctop=c[0], d1=int(d1),
                mahler=mahler, span=span, ends=ends, genus=genus)


# ---------- finite fields and groups
class Field:
    def __init__(self, p, k, poly):
        """F_p[x]/(poly), poly a monic list of coefficients low to high of degree k; elements are ints in base p"""
        self.p, self.k, self.q = p, k, p ** k
        dig = lambda n: [(n // p ** i) % p for i in range(k)]
        num = lambda v: sum(x * p ** i for i, x in enumerate(v))
        self.add = [[num([(x + y) % p for x, y in zip(dig(a), dig(b))]) for b in range(self.q)] for a in range(self.q)]
        def pm(a, b):
            A, B = dig(a), dig(b)
            prod = [0] * (2 * k - 1)
            for i, x in enumerate(A):
                for j, y in enumerate(B):
                    prod[i + j] = (prod[i + j] + x * y) % p
            for dd in range(2 * k - 2, k - 1, -1):
                cf = prod[dd]
                if cf:
                    for i in range(k + 1):
                        prod[dd - k + i] = (prod[dd - k + i] - cf * poly[i]) % p
            return num(prod[:k])
        self.mul = [[pm(a, b) for b in range(self.q)] for a in range(self.q)]
        self.neg = [next(b for b in range(self.q) if self.add[a][b] == 0) for a in range(self.q)]
        self.one = 1


def sl2(F):
    M, A = F.mul, F.add
    els = []
    for a in range(F.q):
        for b in range(F.q):
            for c in range(F.q):
                for d in range(F.q):
                    if A[M[a][d]][F.neg[M[b][c]]] == 1:
                        els.append((a, b, c, d))
    return els


def matgroup(F, gens=None):
    M, A, N = F.mul, F.add, F.neg

    def mul(X, Y):
        a, b, c, d = X
        e, f, g, h = Y
        return (A[M[a][e]][M[b][g]], A[M[a][f]][M[b][h]], A[M[c][e]][M[d][g]], A[M[c][f]][M[d][h]])

    def inv(X):
        a, b, c, d = X
        return (d, N[b], N[c], a)
    I = (1, 0, 0, 1)
    if gens is None:
        els = sl2(F)
    else:
        seen, todo = {I}, [I]
        while todo:
            g = todo.pop()
            for s in gens:
                n = mul(g, s)
                if n not in seen:
                    seen.add(n)
                    todo.append(n)
        els = list(seen)
    tr = lambda X: A[X[0]][X[3]]
    return els, mul, inv, I, tr


def dihedral5():
    els = [(s, c) for s in (1, 4) for c in range(5)]           # x -> s x + c
    mul = lambda X, Y: ((X[0] * Y[0]) % 5, (X[0] * Y[1] + X[1]) % 5)
    inv = lambda X: (X[0], (-X[0] * X[1]) % 5)
    return els, mul, inv, (1, 0), None


def evaluate(w, x, y, mul, inv, I):
    g = I
    ix, iy = inv(x), inv(y)
    for ch in w:
        g = mul(g, {"a": x, "b": y, "A": ix, "B": iy}[ch])
    return g


def gen_size(gens, mul, I, cap):
    seen, todo = {I}, [I]
    while todo:
        g = todo.pop()
        for s in gens:
            n = mul(g, s)
            if n not in seen:
                seen.add(n)
                if len(seen) > cap:
                    return len(seen)
                todo.append(n)
    return len(seen)


def surjections(R, G):
    els, mul, inv, I, tr = G
    n = len(els)
    # conjugacy classes
    cls, seen = [], set()
    for g in els:
        if g in seen:
            continue
        c = {mul(mul(h, g), inv(h)) for h in els}
        seen |= c
        cls.append((g, len(c)))
    center = sum(1 for g in els if all(mul(g, h) == mul(h, g) for h in els[:60]) and all(mul(g, h) == mul(h, g) for h in els))
    homs, reps = 0, []
    for g, size in cls:
        for h in els:
            if evaluate(R, g, h, mul, inv, I) == I and gen_size([g, h], mul, I, n // 2) > n // 2:
                homs += size
                reps.append((g, h))
    return homs, homs * center // n, reps, center


def main(control):
    sha, rec = census()
    match = sha == CENSUS_SHA and all((rec[m]["relators"][0], rec[m]["meridian"], rec[m]["longitude"]) == CARD[m] for m in CARD)
    if control:
        CARD["m015"] = ("abbAAbabBBB",) + CARD["m015"][1:]
    T = {m: topology(*CARD[m]) for m in CARD}
    print("DECISIVE: the census on main (SHA-256 %s) agrees with the card's presentations and peripheral words: %s"
          % (sha[:16], match))
    for m in CARD:
        x = T[m]
        print("DECISIVE: %s: alpha(a, b) = %s, w_mer = %d, w_lon = %d; Delta = %s (c_top %d), |Delta(-1)| = %d, round(10^15 Mahler) "
              "= %d; levels span %d with end counts %s, fibre genus %d"
              % (m, x["alpha"], x["wm"], x["wl"], x["alex"], x["ctop"], x["d1"], int(mp.nint(x["mahler"] * 10 ** 15)), x["span"],
                 x["ends"], x["genus"]))
    F3 = Field(3, 1, [0, 1])
    F5 = Field(5, 1, [0, 1])
    F9 = Field(3, 2, [1, 0, 1])          # i^2 = -1
    F25 = Field(5, 2, [3, 0, 1])         # d^2 = 2
    i_ = 3                                # the element i = x in F_9 (digits (0, 1))
    one_plus_i, two_plus_i = 1 + 3, 2 + 3
    G2T = matgroup(F3)
    G2O = matgroup(F9, gens=[(one_plus_i, 0, 0, two_plus_i), (1, 1, 1, 2)])
    GD5 = dihedral5()
    G2I = matgroup(F5)
    G25 = matgroup(F25)
    orders = [len(G[0]) for G in (G2T, G2O, GD5, G2I, G25)]
    counts, para, hol = {}, {}, {}
    for m in CARD:
        R = CARD[m][0]
        counts[m] = {}
        for name, G in (("2T", G2T), ("2O", G2O), ("D5", GD5), ("2I", G2I), ("SL(2,25)", G25)):
            homs, orbits, reps, center = surjections(R, G)
            counts[m][name] = (homs, orbits)
            els, mul, inv, I, tr = G
            if name == "2T":
                ords = set()
                for g, h in reps:
                    L = evaluate(T[m]["lon_hom"], g, h, mul, inv, I)
                    o, P = 1, L
                    while P != I:
                        P, o = mul(P, L), o + 1
                    ords.add(o)
                hol[m] = sorted(ords)
            if name == "SL(2,25)":
                trs = set()
                for g, h in reps:
                    if tr(evaluate(CARD[m][1], g, h, mul, inv, I)) in (2, 3):        # +-2 in F_5 inside F_25
                        trs.add(tr(evaluate(T[m]["lon_hom"], g, h, mul, inv, I)))
                para[m] = sorted(trs)
    print("DECISIVE: group orders 2T, 2O, D_5, 2I, SL(2, F_25): %s; surjections (homomorphisms, conjugacy orbits): %s"
          % (orders, {m: counts[m] for m in CARD}))
    print("DECISIVE: on the parabolic SL(2, F_25) surjections tr(lon_hom) takes %s (3 is -2 mod 5); 2T orders of lon_hom: %s"
          % (para, hol))
    mah = [T["s447"]["mahler"], T["m015"]["mahler"], T["m004"]["mahler"]]
    ok = (match and mah[0] < mah[1] < mah[2] and abs(mah[0] - mp.mpf("1.447258819735331")) < 1e-14 and abs(mah[1] - 2) < 1e-14
          and abs(mah[2] - mp.mpf("2.618033988749895")) < 1e-14 and T["m015"]["ctop"] == 2 and T["m015"]["ends"] == (2, 2)
          and T["m015"]["genus"] == -1 and T["s447"]["genus"] == 9 and T["s447"]["span"] == 18 and T["m004"]["genus"] == 1
          and T["m015"]["d1"] == 7 and all(counts["m015"][g][0] == 0 for g in ("2T", "2O", "D5"))
          and all(v == [3] for v in para.values() if v))
    print("DECISIVE: the card's topological and finite-target statements hold: %s; its E_8 boundary statements (taken from "
          "Q0008, not defined on the card) are not computed" % ok)
    return ok


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
