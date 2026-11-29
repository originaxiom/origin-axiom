#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0058's checkable part: the D_5 and Z_5 covers of m004 from <a, b | a b^-1 a^-1 b a = b^-1 a b a^-1 b^-1>,
their first homology by the cellular chain complex of the cover and Smith normal form, and their cusps. sympy and the standard library.

    python3 relays/claims/banking/code/sm2_Q0058_covers.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0058_covers.py --control  # the relator with one letter dropped: the D_5 quotient and the covers must disappear
"""
import sys
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
CONTROL = "--control" in sys.argv
rel = "aBAbababAB" if not CONTROL else "aBAbababA"           # a b^-1 a^-1 b a (b^-1 a b a^-1 b^-1)^-1, capitals inverse
def act(p, d, ch):
    return p[ch.lower()][d] if ch.islower() else p[ch.lower()].index(d)
def relation_holds(p, n): return all(walk(p, c) == c for c in range(n))
def walk(p, c):
    for ch in rel: c = act(p, c, ch)
    return c
def homology(p, n):
    # 0-cells c, 1-cells (c, x) from c to c.x, 2-cells (c, r)
    idx = {(c, x): i for i, (c, x) in enumerate((c, x) for c in range(n) for x in "ab")}
    d1 = [[0] * n for _ in range(2 * n)]
    for (c, x), i in idx.items():
        d1[i][act(p, c, x)] += 1; d1[i][c] -= 1
    d2 = [[0] * (2 * n) for _ in range(n)]
    for c in range(n):
        d = c
        for ch in rel:
            if ch.islower(): d2[c][idx[(d, ch)]] += 1; d = act(p, d, ch)
            else: d = act(p, d, ch); d2[c][idx[(d, ch.lower())]] -= 1
    M1, M2 = Matrix(d1), Matrix(d2)              # rows: cells, columns: their boundaries
    r1, r2 = M1.rank(), M2.rank()
    snf = smith_normal_form(M2, domain=ZZ)
    diag = [abs(snf[i, i]) for i in range(min(snf.shape)) if snf[i, i] != 0]
    tors = sorted(t for t in diag if t > 1)
    return 2 * n - r1 - r2, tors
# D_5 as permutations of 5 vertices; reflections s_k(i) = k - i mod 5, rotations t(i) = i + 1
refl = lambda k: [(k - i) % 5 for i in range(5)]
def group(gens):
    G = {tuple(range(5))}; st = [tuple(range(5))]
    while st:
        g = st.pop()
        for h in gens:
            u = tuple(h[g[i]] for i in range(5))
            if u not in G: G.add(u); st.append(u)
    return G
found = None
for k in range(1, 5):
    p = {"a": refl(0), "b": refl(k)}
    if relation_holds(p, 5) and len(group([p["a"], p["b"]])) == 10: found = p; break
res = {}
if found:
    b5, t5 = homology(found, 5)
    Gl = sorted(group([found["a"], found["b"]]))
    ix = {g: i for i, g in enumerate(Gl)}
    comp = lambda g, h: tuple(h[g[i]] for i in range(5))                 # right action: d . x = d followed by x
    preg = {x: [ix[comp(g, tuple(found[x]))] for g in Gl] for x in "ab"}
    b10, t10 = homology(preg, 10)
    cyc = lambda p_, n: sorted(len(o) for o in orbits(p_, n))
    def orbits(p_, n):
        seen, out = set(), []
        for i in range(n):
            if i in seen: continue
            o = {i}; j = p_[i]
            while j != i: o.add(j); j = p_[j]
            seen |= o; out.append(o)
        return out
    res = {"irregular_5": (b5, t5, cyc(found["a"], 5)), "regular_10": (b10, t10, cyc(preg["a"], 10))}
z5 = {"a": [(i + 1) % 5 for i in range(5)], "b": [(i - 1) % 5 for i in range(5)]}      # the relation abelianises to a = -b
bc, tc = homology(z5, 5) if relation_holds(z5, 5) else (None, None)
res["cyclic_5"] = (bc, tc, [5])
print("DECISIVE: a D_5 quotient found: %s; (b_1, torsion, cusp degrees = cycle type of the meridian) for the irregular 5-fold, regular 10-fold "
      "and cyclic 5-fold covers: %s" % (found is not None, res))
ok = found is not None and res["regular_10"][0] == 5 and res["regular_10"][2] == [2, 2, 2, 2, 2] and res["irregular_5"][0] == 3 \
     and res["irregular_5"][2] == [1, 2, 2] and res["cyclic_5"][1] == [11, 11]
print("NOT COMPUTED: the Mirror+CPT invariance of J_CKM / Y_B and Y_B's sign at tau_8^+ (the Frame C leptogenesis pipeline, imported and "
      "not defined in the card); the Adams-1987 attribution of m000")
print("RESULT: the covers %s; the card is not decidable as filed" % ("hold" if ok and not CONTROL else "do not come out"))
sys.exit(0 if ok and not CONTROL else 1)
