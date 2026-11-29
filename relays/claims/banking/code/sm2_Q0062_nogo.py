#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0062's checkable part: the axis of LR and its top, m004's longitude and cusp height, det(LR - I), and
2 pi ln(2/pi). sympy and the standard library.

    python3 relays/claims/banking/code/sm2_Q0062_nogo.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0062_nogo.py --control  # the axis of RL^2 in place of LR: the top must move off sqrt 5/2
"""
import sys
import sympy as sp
CONTROL = "--control" in sys.argv
z = sp.symbols("z")
M = sp.Matrix([[3, 2], [1, 1]]) if CONTROL else sp.Matrix([[2, 1], [1, 1]])
fixed = sp.solve(sp.Eq(z * (M[1, 0] * z + M[1, 1]), M[0, 0] * z + M[0, 1]), z)
top = sp.simplify(abs(fixed[0] - fixed[1]) / 2)
w = (-1 + sp.sqrt(3) * sp.I) / 2
a = sp.Matrix([[1, 1], [0, 1]]); b = sp.Matrix([[1, 0], [-w, 1]])
def word(s):
    g = {"a": a, "b": b, "A": a.inv(), "B": b.inv()}; out = sp.eye(2)
    for ch in s: out = out * g[ch]
    return out.applyfunc(lambda e: sp.nsimplify(sp.expand(e)))
l = word("bABaaBAb")
comm = (a * l - l * a).applyfunc(lambda e: sp.simplify(sp.expand(e))) == sp.zeros(2, 2)
cusp = sp.simplify(sp.Abs(sp.expand(l[0, 1])))
det = (sp.Matrix([[2, 1], [1, 1]]) - sp.eye(2)).det()
cs = 2 * sp.pi * sp.log(2 / sp.pi)
print("DECISIVE: Axis(LR) has fixed points %s and top Im = %s; m004 longitude bABaaBAb = %s commutes with a: %s, cusp height |l_12| = %s; "
      "det(LR - I) = %s; 2 pi ln(2/pi) = %s" % (fixed, top, l.tolist(), comm, cusp, det, sp.N(cs, 7)))
ok = sp.simplify(top - sp.sqrt(5) / 2) == 0 and comm and sp.simplify(cusp - 2 * sp.sqrt(3)) == 0 and det == -1 and abs(sp.N(cs) + 2.837378) < 1e-6
print("NOT COMPUTED: the 6D Scherk-Schwarz 1- and 2-loop potentials and their 96 points, the Ray-Singer superharmonicity, B1974's Petersson "
      "norm, the coupled (S, tau) Schur tachyon and the Shifman-Vainshtein roots: the card does not define these closely enough to rebuild")
print("RESULT: the checkable parts %s; the card is not decidable as filed" % ("hold" if ok and not CONTROL else "do not come out"))
sys.exit(0 if ok and not CONTROL else 1)
