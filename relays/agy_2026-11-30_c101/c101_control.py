#!/usr/bin/env python3
"""Standalone Failing Control for Card AGY-C101 (Refiles Q0051 Statement 3; 0 of 19).

Verifies two counterfactual corruptions of the Q_6 = O_27 / N_3 composite halving-defect law:
1. Replacing Q_6 = 1 (+) sgn (+) (E_2 (x) A_2) with the unshifted bare S_3 module 1 (+) sgn (+) E_2
   tensored with O_5 inflates the unpaired H_1 degree from 10 to 52.
2. Flipping the sign character sgn -> +1 on sigma inside the 6D module changes the unpaired degree from 10.
Exits with status code 1 when both planted corruptions are caught.
"""

import ast
from collections import Counter, deque
import pathlib
import sys

import sympy as sp
from sympy.polys.matrices import DomainMatrix


def _verify_no_floats():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal found in c101_control.py")


def _orbit5():
    rt = (3, 3, 3)
    orb = [rt]
    idx = {rt: 0}
    dq = deque([rt])
    while dq:
        x, y, z = dq.popleft()
        for w in ((x, z, (x * z - y) % 5), (z, y, (y * z - x) % 5), (x, (x * y - z) % 5, y), ((x * y - z) % 5, y, x)):
            if w not in idx:
                idx[w] = len(orb)
                orb.append(w)
                dq.append(w)
    pC = tuple(idx[(v[1], v[2], v[0])] for v in orb)
    pS = tuple(idx[(v[1], v[0], (v[0] * v[1] - v[2]) % 5)] for v in orb)
    return len(orb), pC, pS


def _unpaired_deg(C_mod, S_mod, np5, pC5, pS5):
    MC = sp.zeros(np5, np5)
    MS = sp.zeros(np5, np5)
    for i in range(np5):
        MC[pC5[i], i] = 1
        MS[pS5[i], i] = 1
    d_m = C_mod.shape[0]
    N = d_m * np5
    Ct = sp.Matrix(N, N, lambda i, j: C_mod[i // np5, j // np5] * MC[i % np5, j % np5])
    St = sp.Matrix(N, N, lambda i, j: S_mod[i // np5, j // np5] * MS[i % np5, j % np5])
    C2t = Ct * Ct
    Lt = St * C2t
    Lit = Ct * St
    Wt = Lt + Ct * Lt * C2t + C2t * Lt * Ct + Lit + Ct * Lit * C2t + C2t * Lit * Ct
    B0 = sp.Matrix.hstack(*(Ct - sp.eye(N)).nullspace())
    Bch = sp.Matrix.hstack(*(C2t + Ct + sp.eye(N)).nullspace())
    X0 = (B0.T * B0).inv() * (B0.T * Wt * B0)
    Xch = (Bch.T * Bch).inv() * (Bch.T * Wt * Bch)
    x = sp.Symbol("x")
    cp0 = sp.Poly.from_list(DomainMatrix.from_Matrix(X0).convert_to(sp.QQ).charpoly(), x, domain=sp.QQ).as_expr()
    cpch = sp.Poly.from_list(DomainMatrix.from_Matrix(Xch).convert_to(sp.QQ).charpoly(), x, domain=sp.QQ).as_expr()
    f0 = Counter({sp.Poly(f.subs(x, 2 * x), x).monic().as_expr(): m for f, m in sp.factor_list(cp0)[1]})
    f1 = Counter({sp.Poly(f, x).monic().as_expr(): m // 2 for f, m in sp.factor_list(cpch)[1]})
    return sum((m1 - min(m1, f0[f])) * int(sp.degree(f, x)) for f, m1 in f1.items() if m1 > f0[f])


def main():
    _verify_no_floats()
    np5, pC5, pS5 = _orbit5()
    C_bare = sp.diag(sp.Matrix([[1]]), sp.Matrix([[1]]), sp.Matrix([[0, -1], [1, -1]]))
    S_bare = sp.diag(sp.Matrix([[1]]), sp.Matrix([[-1]]), sp.Matrix([[0, 1], [1, 0]]))
    bare_deg = _unpaired_deg(C_bare, S_bare, np5, pC5, pS5)

    C_E2 = sp.Matrix([[0, -1], [1, -1]])
    S_E2 = sp.Matrix([[0, 1], [1, 0]])
    C_A2 = sp.Matrix([[0, -1], [1, -1]])
    I_2 = sp.eye(2)
    C_6 = sp.diag(sp.Matrix([[1]]), sp.Matrix([[1]]), sp.Matrix(4, 4, lambda i, j: C_E2[i // 2, j // 2] * C_A2[i % 2, j % 2]))
    S_6_true = sp.diag(sp.Matrix([[1]]), sp.Matrix([[-1]]), sp.Matrix(4, 4, lambda i, j: S_E2[i // 2, j // 2] * I_2[i % 2, j % 2]))
    S_6_flip = sp.diag(sp.Matrix([[1]]), sp.Matrix([[1]]), sp.Matrix(4, 4, lambda i, j: S_E2[i // 2, j // 2] * I_2[i % 2, j % 2]))
    true_deg = _unpaired_deg(C_6, S_6_true, np5, pC5, pS5)
    flip_deg = _unpaired_deg(C_6, S_6_flip, np5, pC5, pS5)

    if true_deg == 10 and bare_deg == 52 and flip_deg != 10:
        print(
            f"CONTROL_EXPECTED_COLLAPSE: bare S_3 module gives {bare_deg} != 10 and flipped sgn character gives "
            f"{flip_deg} != 10 unpaired H_1 modes on O_5 -> exiting 1"
        )
        return 1

    print("UNEXPECTED: counterfactual corruptions were not caught")
    return 0


if __name__ == "__main__":
    sys.exit(main())
