"""B2034: the web seat's finding (A131, section 6) on B2032's rule, recomputed exactly with separate code. No data.
W = C^5, modes 0, 1, 2 the block on the 3 and 3, 4 the block on the 2. A down-type or lepton coupling is a trilinear form 10 . 5bar . 5bar_H: here T(alpha, beta, h) with alpha two modes
filled, beta and h four filled. An operator on W acts on each as sum X_xy (a+_x a_y - (c/5) delta_xy). Its invariant part is A (the zero point, the identity on W) and
F (the 24 points: 1/6 on the 3, -1/4 on the 2; B2029). Printed: the coefficients of A and F in the down and the lepton coupling, for each choice of what the operator acts on.
Run: python3 legs.py  (writes legs.json)"""
from fractions import Fraction as Q
from itertools import combinations
import json, os, random, sys
R5 = range(5); B2, B4 = list(combinations(R5, 2)), list(combinations(R5, 4)); hole = lambda b: next(x for x in R5 if x not in b)


def lift(X, k, c):
    B = B2 if k == 2 else B4; ix = {b: i for i, b in enumerate(B)}; tr = sum(X[i][i] for i in R5); M = [[Q(0)]*len(B) for _ in B]
    for j, b in enumerate(B):
        M[j][j] -= c*tr/5
        for y in b:
            rest = [z for z in b if z != y]; s = (-1)**b.index(y)
            for x in R5:
                if x not in rest and X[x][y]: n = tuple(sorted(rest+[x])); M[ix[n]][j] += s*(-1)**n.index(x)*X[x][y]
    return M


def T(i, j, h):
    a, b = hole(B4[j]), hole(B4[h]); return Q(0) if a == b or tuple(sorted((a, b))) != B2[i] else Q((1 if a < b else -1)*(-1)**(a+b))


def legs(X, c):
    M2, M4 = lift(X, 2, c), lift(X, 4, c)
    return lambda i, j, h: (sum(M2[k][i]*T(k, j, h) for k in range(10)), sum(M4[k][j]*T(i, k, h) for k in range(5)), sum(M4[k][h]*T(i, j, k) for k in range(5)))


def diag(d): return [[Q(d[i]) if i == j else Q(0) for j in R5] for i in R5]


H4 = next(k for k in range(5) if hole(B4[k]) == 4)                       # the Higgs doublet's neutral state sits in the 2
DOWN = (B2.index((0, 4)), next(k for k in range(5) if hole(B4[k]) == 0), H4); LEPTON = (B2.index((3, 4)), next(k for k in range(5) if hole(B4[k]) == 3), H4)
CASES = (("the five-bar alone", (0, 1, 0)), ("the ten alone", (1, 0, 0)), ("both matter fields alike", (1, 1, 0)), ("the Higgs alone", (0, 0, 1)))


def table(c, weights):
    a, f = legs(diag([1]*5), c), legs(diag([Q(1, 6)]*3+[Q(-1, 4)]*2), c); return [tuple(sum(w*q(*s)[l] for l, w in enumerate(weights))/T(*s) for q in (a, f)) for s in (DOWN, LEPTON)]


def main():
    random.seed(5); ok = True
    for _ in range(3):                                                   # the reason: for any traceless operator the three legs sum to zero, component by component
        X = [[Q(random.randint(-9, 9)) for _ in R5] for _ in R5]; t = sum(X[i][i] for i in R5)
        for i in R5: X[i][i] -= t/5
        g = legs(X, Q(5, 2)); ok &= all(sum(g(i, j, h)) == 0 for i in range(10) for j in range(5) for h in range(5))
    out = {"any traceless operator: the three legs sum to zero on all 250 components": ok, "table": []}; print("any traceless operator, the three legs sum to zero on all 250 components:", ok)
    for c in (Q(5, 2), Q(0), Q(5)):
        for nm, w in CASES:
            (da, df), (la, lf) = table(c, w); out["table"].append({"ordering constant": str(c), "acts on": nm, "down": [str(da), str(df)], "lepton": [str(la), str(lf)], "one matrix": (da, df) == (la, lf)})
            print("c = %-3s %-26s down %5s A + (%5s) F | lepton %5s A + (%5s) F | the same matrix: %s" % (c, nm, da, df, la, lf, (da, df) == (la, lf)))
    gap = []                                                             # weight a on the ten, b on the five-bar: lepton minus down = (5/12)(b - a) F, at any c
    for c in (Q(5, 2), Q(1, 3)):
        for a, b in ((1, 0), (0, 1), (2, 7), (3, 3)): (da, df), (la, lf) = table(c, (a, b, 0)); gap.append(la == da and lf-df == Q(5, 12)*(b-a))
    out["lepton minus down is (5/12)(b - a) F for weights a on the ten and b on the five-bar"] = all(gap); print("lepton minus down = (5/12)(b - a) F:", all(gap)); json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "legs.json"), "w"), indent=1)


if __name__ == "__main__": sys.exit(main())
