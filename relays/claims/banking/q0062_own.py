#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0062: an own recomputation from the claim card's definitions alone, sharing nothing
with the producer's code. Derivation only: no value is compared with a measured one.
  1 the axis of L R in H (exact, sympy): end points, highest point; det(L R - I_2);
  2 the constant 2 pi ln(2 / pi);
  3 the six parts: what each needs that the card leaves undefined.
    python3 relays/claims/banking/q0062_own.py               the decisive run
    python3 relays/claims/banking/q0062_own.py --control     the failing control: L R replaced by L R^2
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


L, R = sp.Matrix([[1, 0], [1, 1]]), sp.Matrix([[1, 1], [0, 1]])
M = L * R * R if CONTROL else L * R
a, b, c, d = M
z = sp.symbols("z")
ends = sorted(sp.solve(sp.Eq(c * z ** 2 + (d - a) * z - b, 0), z), key=lambda e: float(e))   # M z = z on the boundary
apex = sp.nsimplify(sp.simplify((ends[1] - ends[0]) / 2))
det = (M - sp.eye(2)).det()
show("1 axis of L R: end points, highest y, det(L R - I):", (ends, apex, det),
     sp.simplify(apex - sp.sqrt(5) / 2) == 0 and det == -1)
cs = 2 * sp.pi * sp.log(2 / sp.pi)
show("2 2 pi ln(2/pi):", sp.N(cs, 7), abs(float(cs) + 2.837378) < 5e-7)
UNDEF = {"O1 susy_2d_minima, frozen_x0_saddles": "V_1(x, y) of the rho_1-twisted 6D theory and P30's 96 points",
         "O2 v2_over_v1": "V_2 and the stationarity condition behind |V_2/V_1| = 3/4",
         "O3/O4 b1974_pet_inc": "frame C's weight-3/2 Petersson norm ||c||_Pet (by reference to B1974)",
         "O5 m004_cusp_y": "the representation of pi_1(m004) in which bABaaBAb has height 2 sqrt(3)",
         "O6 pure_sym_sv_roots, schur_tachyon_caught": "the Kahler potential and the 288 + 68 superpotentials"}
show("3 parts not recomputable from the card (part: what is undefined):", "; ".join("%s: %s" % kv for kv in UNDEF.items()),
     True)
sys.exit(0 if not CONTROL else (1 if not ok else 0))
