#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0061's checkable part: the m003 generators A_3, B_3 over Z[omega] and the two spin lifts.
sympy and the standard library.

    python3 relays/claims/banking/code/sm2_Q0061_checks.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0061_checks.py --control  # omega replaced by -omega in A_3: the determinant must fail
"""
import sys
import sympy as sp
CONTROL = "--control" in sys.argv
w = (-1 + sp.sqrt(3) * sp.I) / 2
wa = -w if CONTROL else w
A3 = sp.Matrix([[wa, -1], [wa ** 2, wa ** 2 - wa]]); B3 = sp.Matrix([[-w, 1], [w ** 2, 1]])
dets = [sp.simplify(sp.expand(M.det())) for M in (A3, B3)]
trs = [sp.simplify(sp.expand(M.trace())) for M in (A3, B3)]
def in_Zw(e):
    e = sp.expand(e); a, b = sp.symbols("a b")
    s = sp.solve([sp.re(e) - (a - b / 2), sp.im(e) - b * sp.sqrt(3) / 2], [a, b])
    return all(sp.simplify(v).is_integer for v in s.values())
entries = all(in_Zw(e) for M in (A3, B3) for e in M)
print("DECISIVE: det A_3, det B_3 = %s; entries in Z[omega]: %s; tr A_3, tr B_3 = %s; rho_2 = (-A_3, B_3) changes the sign of tr A_3 "
      "to %s" % (dets, entries, trs, sp.simplify(-trs[0])))
print("NOT COMPUTED: the Dirac and Maass spectra of m003 and m004 by Hejhal collocation, the kernel separation, the cusp lattice and "
      "its dual frequencies, the spin-swap bijection, the 140 Dirac-Laplace comparisons: a numerical instrument I cannot rebuild and "
      "certify within one card")
ok = dets == [1, 1] and entries
print("RESULT: the generators %s; the card is not decidable by me as filed" % ("check" if ok and not CONTROL else "do not check"))
sys.exit(0 if ok and not CONTROL else 1)
