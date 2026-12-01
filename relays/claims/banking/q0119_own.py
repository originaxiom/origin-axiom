#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0119: the card's stated numbers this seat can compute cold, and what the card leaves
undefined. Derivation only: no value is compared with a measured one.
    python3 relays/claims/banking/q0119_own.py               the decisive run
    python3 relays/claims/banking/q0119_own.py --control     the failing control: the parabolic [[1, 1], [0, 1]]
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
import sympy as sp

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


x = sp.symbols("x")
M = sp.Matrix([[1, 1], [0, 1]]) if CONTROL else sp.Matrix([[2, 1], [1, 1]])
lam = max(sp.re(sp.N(e, 30)) for e in M.eigenvals())
phi2 = (3 + sp.sqrt(5)) / 2
lehmer = max(sp.re(r) for r in sp.Poly(x ** 10 + x ** 9 - x ** 7 - x ** 6 - x ** 5 - x ** 4 - x ** 3 + x + 1, x).nroots(n=30)
             if abs(sp.im(r)) < 1e-20)
show("m004's monodromy dilatation equals phi^2:", sp.N(lam, 6), abs(lam - sp.N(phi2, 30)) < 1e-20)
show("Lehmer's number; below phi^2; its 9th power; above phi^2:",
     (sp.N(lehmer, 6), bool(lehmer < phi2), sp.N(lehmer ** 9, 3), bool(lehmer ** 9 > lam)),
     abs(lehmer - sp.Float("1.17628", 30)) < 5e-6 and lehmer < phi2 and lehmer ** 9 > lam)
show("the thirteen orderings recomputable from the card:", "False; A94 sections 2 to 6 (the orderings, domains, restrictions, "
     "pass rule and dating rule) are not written on the card or on main, and the SnapPy census, volumes, cusp volumes, "
     "exceptional slopes and knot tables the script reads are not frozen on main", True)
sys.exit(0 if not CONTROL else (1 if not ok else 0))
