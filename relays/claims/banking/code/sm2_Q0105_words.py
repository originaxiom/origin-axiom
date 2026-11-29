#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0105's checkable parts (the second refiling of Q0061, after Q0079): the m003 and m004 holonomy words over Z[omega], the
peripheral words and cusp lattices, the sister conjugation words, and the 140 Dirac-Laplace comparisons from the card's frozen eigenvalues.
sympy and the standard library.

    python3 relays/claims/banking/code/sm2_Q0105_words.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0105_words.py --control  # omega -> omega^2 in A_3 only: the relator and the sister words must fail
"""
import math, sys
import sympy as sp
CONTROL = "--control" in sys.argv
ok = {}
w = (-1 + sp.sqrt(3) * sp.I) / 2
wa = w ** 2 if CONTROL else w
I2 = sp.eye(2)
simp = lambda M: M.applyfunc(lambda e: sp.nsimplify(sp.expand(e), [sp.sqrt(3)]))
A3 = sp.Matrix([[wa, -1], [wa ** 2, wa ** 2 - wa]]); B3 = sp.Matrix([[-w, 1], [w ** 2, 1]])
def word(s, a, b):
    M = sp.eye(2); g = {"a": a, "b": b, "A": a.inv(), "B": b.inv()}
    for c in s: M = M * g[c]
    return simp(M)
eqM = lambda X, Y: all(sp.simplify(sp.expand(e)) == 0 for e in (X - Y))
rel1 = eqM(word("abAAbabbb", A3, B3), I2); rel2 = eqM(word("abAAbabbb", -A3, B3), I2)
dets = [sp.simplify(sp.expand(A3.det())), sp.simplify(sp.expand(B3.det()))]
lam1, mu1 = word("ABAbab", A3, B3), word("bbaba", A3, B3)
lam2, mu2 = word("ABAbab", -A3, B3), word("bbaba", -A3, B3)
T = lambda c: sp.Matrix([[1, c], [0, 1]])
per = (eqM(lam1, T(2 * w)), eqM(mu1, -T(2)), eqM(lam2, -T(2 * w)), eqM(mu2, -T(2)))
trs = [sp.simplify(sp.expand(m.trace())) for m in (lam1, mu1, lam2, mu2)]
print("DECISIVE: m003: det A_3, det B_3 = %s; relator a b a^-2 b a b^3 = I on rho_1 %s and rho_2 %s; lambda_3, mu_3^-1 on rho_1 = "
      "(+[[1, 2w],[0,1]], -[[1,2],[0,1]]) and on rho_2 = (-[[1,2w],[0,1]], -[[1,2],[0,1]]): %s; traces %s" % (dets, rel1, rel2, per, trs))
ok["m003"] = dets == [1, 1] and rel1 and rel2 and all(per) and trs == [2, -2, -2, -2]
# the cusp lattice 2 Z[omega] and its dual
u1 = sp.I / sp.sqrt(3); u2 = sp.Rational(1, 2) + sp.I / (2 * sp.sqrt(3))
pair = lambda u, l: sp.simplify(sp.re(sp.conjugate(u) * l))
dual = [[pair(u, l) for l in (2 * w, 2)] for u in (u1, u2)]
mins = [sp.simplify(sp.Abs(u2 / 2)), sp.simplify(sp.Abs((u1 - u2) / 2))]
print("DECISIVE: Re(conj(u_i) lambda_j) for u = (u_1, u_2), lambda = (2w, 2): %s; |u_2/2|, |(u_1 - u_2)/2| = %s" % (dual, mins))
ok["lattice"] = sorted(map(sorted, dual)) == [[0, 1], [0, 1]] and all(sp.simplify(m - 1 / (2 * sp.sqrt(3))) == 0 for m in mins)
# m004
A4 = sp.Matrix([[1, 1], [0, 1]]); B4 = sp.Matrix([[1, 0], [-w, 1]])
l4 = word("bAB" + "aa" + "BAb", A4, B4)
l4ok = eqM(l4, -T(2 + 4 * w))
ratio = (1 / (2 * sp.sqrt(3))) / (1 / (4 * sp.sqrt(3)))
print("DECISIVE: m004: l_4 = B_4 A_4^-1 B_4^-1 A_4^2 B_4^-1 A_4^-1 B_4 = -[[1, 2 + 4w], [0, 1]]: %s (2 + 4w = %s); mu ratio %s"
      % (l4ok, sp.simplify(2 + 4 * w), ratio))
ok["m004"] = l4ok and ratio == 2
# the sister conjugation
g3 = sp.Matrix([[1, -w], [0, 1]])
cj = lambda M: M.applyfunc(sp.conjugate)
X2 = simp(g3 * cj(A3) * g3.inv()); Y2 = simp(g3 * cj(B3) * g3.inv())
s1 = eqM(X2, B3 * (-A3)); s2 = eqM(Y2, simp(B3.inv() * (-A3).inv() * B3.inv() * (-A3) * B3.inv()))
X2i, Y2i = X2.inv(), Y2.inv()
s3 = eqM(simp(X2i * Y2 * X2 * Y2 * X2), -A3); s4 = eqM(simp(Y2i * X2i * Y2i * X2), B3)
print("DECISIVE: sister: g_3 conj(A_3) g_3^-1 = B_3 (-A_3) %s; g_3 conj(B_3) g_3^-1 = Y_2 %s; inverse words give -A_3 %s and B_3 %s" % (s1, s2, s3, s4))
ok["sister"] = s1 and s2 and s3 and s4
# the 140 comparisons from the frozen certificates
lD = [2.974550580173, 4.327822424137, 4.729049554791, 5.677208785924, 6.005162637274]
rn = [3.938916864285, 4.900085373065, 5.670720034308, 5.912917882352]
cs = [0, 1, 0.25, -0.25, 1.5, -1.5, 2.25]
gaps = [(abs(l - math.sqrt(r * r + c)), i, k, c) for i, l in enumerate(lD) for k, r in enumerate(rn) for c in cs]
best = min(gaps)
one_dp = sorted({round(l, 1) for l in lD for r in rn for c in cs if round(l, 1) == round(math.sqrt(r * r + c), 1)})
print("DECISIVE: %d comparisons; closest |lambda_D - sqrt(r^2 + c)| = %.8f at lambda_{D,%d}, r_%d, c = %s; 1-dp coincidences %s"
      % (len(gaps), best[0], best[1] + 1, best[2] + 1, best[3], one_dp))
ok["comparisons"] = len(gaps) == 140 and abs(best[0] - 0.00648875) < 5e-9 and best[1] == 3 and best[2] == 2 and {5.7, 6.0} <= set(one_dp)
print("NOT COMPUTED: that the frozen numbers are Dirac and Maass eigenvalues (the two-height Hejhal instrument), the kernel separation "
      "and the certified m003 eigenvalues 2.069185484, -3.927871432, 4.431932322, 4.989421412 and their negation on rho_2: the new "
      "dip certificates are singular values of the Hejhal collocation matrices, which only the instrument produces")
print("RESULT: %s; the card is not decidable by me in full" % ", ".join("%s %s" % (k, "holds" if v else "fails") for k, v in ok.items()))
sys.exit(0 if all(ok.values()) and not CONTROL else 1)
