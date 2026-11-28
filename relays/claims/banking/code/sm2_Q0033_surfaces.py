#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0033's failure conditions (the golden substitution on the four surfaces with group F2). sympy and
the standard library, exact.

    python3 relays/claims/banking/code/sm2_Q0033_surfaces.py            # the conditions
    python3 relays/claims/banking/code/sm2_Q0033_surfaces.py --control  # sigma replaced by a -> b, b -> a^-1 (finite order): must fail
"""
import sys
import sympy as sp
CONTROL = "--control" in sys.argv
M = sp.Matrix([[0, -1], [1, 0]]) if CONTROL else sp.Matrix([[1, 1], [1, 0]])     # columns: images of a, b in H_1 = Z^2
eig = list(M.eigenvals())
roots_of_unity = [e for e in eig if any(sp.simplify(e ** k - 1) == 0 for k in range(1, 13))]
surfaces = {"S(1,1)": [(0, 0)], "S(0,3)": [(1, 0), (0, 1), (1, 1)], "N(1,2)": [(0, 1), (2, 1)], "N(2,1)": [(2, 2)]}
def realizable(A, classes, kmax=60):
    nz = [sp.Matrix(c) for c in classes if c != (0, 0)]
    if not nz: return True
    for k in range(1, kmax + 1):
        P = A ** k
        if all(P * v == v or P * v == -v for v in nz): return True
    return False
res = {name: (realizable(M, cl), realizable(M ** 2, cl)) for name, cl in surfaces.items()}
print("DECISIVE: sigma's abelianization %s, eigenvalues %s; roots of unity among them: %d" % (list(M), [sp.nsimplify(e) for e in eig], len(roots_of_unity)))
print("DECISIVE: realizable (sigma, sigma^2) by the card's criterion, powers to 60: %s" % res)
closed = {"S^2": (0, 0), "T^2": (2, 0), "genus 2": (4, 0), "RP^2": (0, 1), "Klein bottle": (1, 1), "N_3": (2, 1)}   # (b_1, 2-torsion)
f2_like = [n for n, (b, t) in closed.items() if b == 2 and t == 0 and n != "T^2"]
print("DECISIVE: closed surfaces with b_1 = 2 and no torsion other than the torus (abelian): %s; N_g has 2-torsion, genus >= 2 has b_1 >= 4" % f2_like)
ok = not roots_of_unity and res == {"S(1,1)": (True, True), "S(0,3)": (False, False), "N(1,2)": (False, False), "N(2,1)": (False, False)} and not f2_like
print("RESULT: none of the card's failure conditions %s" % ("occurs" if ok else "is absent: one occurs"))
sys.exit(0 if ok else 1)
