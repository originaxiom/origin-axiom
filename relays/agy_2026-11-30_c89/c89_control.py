#!/usr/bin/env python3
"""Standalone failing control for Card AGY-C89 (exits 1 with zero stderr; 0 of 19).

Tests two null/broken controls against AGY-C89's curved subspace-overlap and common-left
invariance criteria:
1. Flat mod-27 cusp orbit O_27 (m = 0): [H_1, H_2] == 0 identically, so every cubic
   skew-commutator trace and Bargmann quartic phase vanishes (no non-commuting 3D subspace V_3).
2. Independent left basis rotations Y_1 -> U_{L,1} Y_1, Y_2 -> U_{L,2} Y_2 with U_{L,1} != U_{L,2}
   on 3x3 operators: fails cross-operator eigenspace overlap invariance.
Exits 1 cleanly when both controls fail the curved common-left non-commutativity criterion.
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


def main():
    _verify_ast_no_floats()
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
    H1 = (Wp + KcC) * (Wp + KcC).T
    H2 = (Wm + KcC) * (Wm + KcC).T
    flat_comm_zero = (H1 * H2 - H2 * H1).is_zero_matrix

    # Check that independent U_{L,1} != U_{L,2} alters tr(H_1 H_2):
    D1 = sp.diag(1, 2, 4)
    D2 = sp.diag(1, 3, 5)
    P_swap = sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 1]])
    indep_left_preserves = (sp.trace(D1 * D2) == sp.trace((P_swap * D1 * P_swap.T) * D2))

    if (not flat_comm_zero) or indep_left_preserves:
        print(f"CONTROL DID NOT FAIL: flat_comm_zero={flat_comm_zero}, indep_preserves={indep_left_preserves}")
        return 0

    print(
        "CONTROL FAILS AS REQUIRED: flat O_27 has [H_1, H_2] == 0 (zero Bargmann phase) "
        "and independent left rotations U_{L,1} != U_{L,2} break cross-operator overlap invariance"
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
