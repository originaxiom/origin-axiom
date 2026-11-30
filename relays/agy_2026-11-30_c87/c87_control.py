#!/usr/bin/env python3
"""Standalone failing control for Card AGY-C87 (exits 1 with zero stderr; 0 of 19).

Evaluates the walk-holonomy pair (Y_1, Y_2) and Hermitian skew-commutator
K_skew = (2 omega + 1)[H_1, H_2] independently on BOTH unentangled factors:
1. Base O_27 (x) 1_triv (72 x 72 permutation matrices over Z), and
2. Fiber 1_pt (x) Weil(5, 1) (5 x 5 cyclotomic matrices over Q[z]/<1 + z + z^2 + z^3 + z^4>),
verifying that without tensor-bundle entanglement or mod-243 curvature [H_1, H_2] vanishes
identically on each standalone factor, failing the composite non-commutativity criterion
and exiting 1 cleanly.
"""

import ast
from collections import deque
import pathlib
import sys

import sympy as sp


def _verify_ast_no_floats():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Disallowed float/complex literal in control AST")


def _build_o27():
    mod = 27
    seed = (3, 3, 3)
    pts = [seed]
    idx = {seed: 0}
    dq = deque([seed])
    while dq:
        x, y, z = dq.popleft()
        for w in (
            (x, z, (x * z - y) % mod),
            (z, y, (y * z - x) % mod),
            (x, (x * y - z) % mod, y),
            ((x * y - z) % mod, y, x),
        ):
            if w not in idx:
                idx[w] = len(pts)
                pts.append(w)
                dq.append(w)
    pts.sort()
    idx = {w: i for i, w in enumerate(pts)}
    return {
        "L": tuple(idx[(x, z, (x * z - y) % mod)] for (x, y, z) in pts),
        "R": tuple(idx[(z, y, (y * z - x) % mod)] for (x, y, z) in pts),
        "Linv": tuple(idx[(x, (x * y - z) % mod, y)] for (x, y, z) in pts),
        "Rinv": tuple(idx[((x * y - z) % mod, y, x)] for (x, y, z) in pts),
        "X": tuple(idx[(y, (y * z - x) % mod, z)] for (x, y, z) in pts),
        "Xinv": tuple(idx[((x * z - y) % mod, x, z)] for (x, y, z) in pts),
        "C": tuple(idx[(y, z, x)] for (x, y, z) in pts),
    }


def _comp(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def _check_base_o27_commutes():
    P3 = _build_o27()
    Kc = _comp(P3["Rinv"], _comp(P3["Linv"], _comp(P3["R"], P3["L"])))

    def perm_mat(p):
        m = sp.zeros(72, 72)
        for j, i in enumerate(p):
            m[i, j] = 1
        return m

    Wp = perm_mat(P3["L"]) + perm_mat(P3["X"]) + perm_mat(P3["Rinv"])
    Wm = perm_mat(P3["R"]) + perm_mat(P3["Linv"]) + perm_mat(P3["Xinv"])
    C_m = perm_mat(P3["C"])
    C2_m = C_m * C_m
    Kc_m = perm_mat(Kc)
    KcC = Kc_m + C_m * Kc_m * C2_m + C2_m * Kc_m * C_m
    Y1 = Wp + KcC
    Y2 = Wm + KcC
    H1 = Y1 * Y1.T
    H2 = Y2 * Y2.T
    return (H1 * H2 - H2 * H1).is_zero_matrix


def _check_fiber_weil5_commutes():
    z = sp.Symbol("z")
    phi5 = 1 + z + z ** 2 + z ** 3 + z ** 4

    def red(e):
        return sp.rem(sp.expand(e), phi5, z)

    def mm5(A, B):
        return sp.Matrix(5, 5, lambda i, j: red(sum(A[i, k] * B[k, j] for k in range(5))))

    def conj_T_5(A):
        return sp.Matrix(5, 5, lambda i, j: red(A[j, i].subs(z, z ** 4)))

    G_1 = red(sum(z ** ((-3 * b * b) % 5) for b in range(5)))
    L5 = sp.diag(*[red(z ** ((3 * j * j) % 5)) for j in range(5)])
    Linv5 = sp.diag(*[red(z ** ((-3 * j * j) % 5)) for j in range(5)])
    S5 = sp.Matrix(5, 5, lambda a, c: red(G_1 * (z ** ((a * c) % 5))) / 5)
    Sinv5 = sp.Matrix(5, 5, lambda a, c: red(G_1 * (z ** ((-a * c) % 5))) / 5)
    C5 = mm5(Linv5, Sinv5)
    C5_sq = mm5(C5, C5)
    R5 = mm5(S5, mm5(Linv5, Sinv5))
    Rinv5 = mm5(S5, mm5(L5, Sinv5))
    X5 = mm5(C5, mm5(L5, C5_sq))
    Xinv5 = mm5(C5, mm5(Linv5, C5_sq))
    Kc5 = mm5(Rinv5, mm5(Linv5, mm5(R5, L5)))
    KcC5 = Kc5 + mm5(C5, mm5(Kc5, C5_sq)) + mm5(C5_sq, mm5(Kc5, C5))
    Y1_f = L5 + X5 + Rinv5 + KcC5
    Y2_f = R5 + Linv5 + Xinv5 + KcC5
    H1_f = mm5(Y1_f, conj_T_5(Y1_f))
    H2_f = mm5(Y2_f, conj_T_5(Y2_f))
    diff = mm5(H1_f, H2_f) - mm5(H2_f, H1_f)
    return all(red(diff[i, j]) == 0 for i in range(5) for j in range(5))


def main():
    _verify_ast_no_floats()
    base_ok = _check_base_o27_commutes()
    fib_ok = _check_fiber_weil5_commutes()
    if not (base_ok and fib_ok):
        print(f"CONTROL DID NOT FAIL: base_comm={base_ok}, fib_comm={fib_ok}")
        return 0

    print(
        "CONTROL FAILS AS REQUIRED: unentangled O_27 (x) 1_triv and 1_pt (x) Weil(5, 1) "
        "both satisfy [H_1, H_2] == 0 (skew-commutator vanishes without entanglement)"
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
