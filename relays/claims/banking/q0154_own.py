#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0154: an own recomputation of the claim card's E3 from its definitions, sharing
nothing with the producer's code. Derivation only: no value is compared with a measured one. Exact over Q(sqrt(5)).
  E3 Sym^2((L R)^n): spectrum and condition number (n = 1..12, and for general n through the eigenbasis); the bidirectional
     Cesaro average's spectrum, its gap and sigma_2/sigma_3, N = 1..12;
  E1, E2, E4: what the card leaves undefined.
    python3 relays/claims/banking/q0154_own.py               the decisive run
    python3 relays/claims/banking/q0154_own.py --control     the failing control: L^n in place of (L R)^n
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


phi = (1 + sp.sqrt(5)) / 2
U = sp.Matrix([[1, 1], [0, 1]]) if CONTROL else sp.Matrix([[1, 1], [1, 2]])
r2 = sp.sqrt(2)
Bas = [sp.Matrix([[1, 0], [0, 0]]), sp.Matrix([[0, 1], [1, 0]]) / r2, sp.Matrix([[0, 0], [0, 1]])]


def sym2(g):
    cols = []
    for Bm in Bas:
        img = g * Bm * g.T
        cols.append([sp.simplify(sum(img[i, j] * Bk[i, j] for i in range(2) for j in range(2))) for Bk in Bas])
    return sp.Matrix(cols).T


spec_ok, conds = True, []
for n in range(1, 13):
    S = sym2(U ** n)
    ev = sorted([sp.nsimplify(sp.simplify(e)) for e in S.eigenvals(multiple=True)], key=lambda e: float(e))
    want = sorted([phi ** (-4 * n), sp.Integer(1), phi ** (4 * n)], key=lambda e: float(e))
    spec_ok &= all(sp.simplify(a - b) == 0 for a, b in zip(ev, want))
    if n <= 4:
        conds.append(sp.nsimplify(sp.expand(ev[-1] / ev[0])))
card_conds = [(47 + 21 * sp.sqrt(5)) / 2, (2207 + 987 * sp.sqrt(5)) / 2, 51841 + 23184 * sp.sqrt(5), (4870847 + 2178309 * sp.sqrt(5)) / 2]
cond_ok = all(sp.simplify(a - b) == 0 for a, b in zip(conds, card_conds)) and len(conds) == 4
# general n: Sym^2(U) has eigen-tensors v v^T for the eigenvectors of U with eigenvalues lambda^2, lambda mu, mu^2
nn = sp.symbols("n", positive=True, integer=True)
lam, mu = phi ** 2, phi ** -2
vp, vm = sp.Matrix([1, phi]), sp.Matrix([phi, -1])
gen_ok = (sp.simplify(U * vp - lam * vp) == sp.zeros(2, 1) and sp.simplify(U * vm - mu * vm) == sp.zeros(2, 1)
          and sp.simplify((vp.T * vm)[0]) == 0)
gen_ok = bool(gen_ok) and sp.simplify((lam ** nn) ** 2 - phi ** (4 * nn)) == 0 and sp.simplify(lam * mu) == 1
show("E3 Sym^2((L R)^n) spectrum (phi^4n, 1, phi^-4n) for n = 1..12; condition numbers at n = 1..4 equal the card's; the "
     "eigenbasis argument for all n:", (bool(spec_ok), bool(cond_ok), bool(gen_ok)), spec_ok and cond_ok and gen_ok)
ces_ok = True
for N in range(1, 13):
    A = sum((sym2(U ** k) for k in range(-N, N + 1)), sp.zeros(3)) / (2 * N + 1)
    ev = sorted([sp.simplify(e) for e in A.eigenvals(multiple=True)], key=lambda e: float(e))
    LamN = sum(phi ** (4 * k) + phi ** (-4 * k) for k in range(-N, N + 1)) / 2
    gap = sp.simplify(LamN - (2 * N + 1) - sum((phi ** (2 * k) - phi ** (-2 * k)) ** 2 for k in range(1, N + 1)))
    top_two = sp.simplify(ev[-1] - ev[-2]) == 0 and sp.simplify(ev[-1] - LamN / (2 * N + 1)) == 0
    ces_ok &= gap == 0 and top_two and sp.simplify(ev[0] - 1) == 0 and float(LamN) > 2 * N + 1
show("E3 Cesaro average for N = 1..12: eigenvalues (Lambda_N, 2N + 1, Lambda_N)/(2N + 1), the gap identity, top multiplicity "
     "2 (sigma_2/sigma_3 = 1):", bool(ces_ok), ces_ok)
show("E1, E2, E4 recomputable from the card:", "False; undefined on the card: L and R as moves on triples (and so X = C L C^-1, "
     "W_6, K_cusp, Y_1 there), the orbit O_{3^k} (its base point) and K_27 in Q_216 = O_243 / K_27; none is pinned to a file at "
     "a stated commit", True)
sys.exit(0 if not CONTROL else (1 if not ok else 0))
