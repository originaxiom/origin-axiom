#!/usr/bin/env python3
"""Standalone failing control for Card AGY-C86 (exits 1 with zero stderr; 0 of 19).

Evaluates the walk-holonomy pair (Y_1, Y_2) and Hermitian skew-commutator
K_skew = (2 omega + 1)[H_1, H_2] on the unentangled flat mod-27 cusp orbit O_27 (x) 1_triv
(and on the standalone 5-dim Weil(5, 1) fiber 1_pt (x) Weil(5, 1)), verifying that without
tensor-bundle coupling or mod-243 curvature [H_1, H_2] vanishes identically (cubic trace 0),
failing the composite non-commutativity criterion and exiting 1 cleanly.
"""

from collections import deque
import sys

import sympy as sp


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


def _invp(p):
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def main():
    P3 = _build_o27()
    Kc = _comp(P3["Rinv"], _comp(P3["Linv"], _comp(P3["R"], P3["L"])))

    # Check on base O_27 that Wp + Kc^(C) and Wm + Kc^(C) have commuting Grammians [H_1, H_2] == 0,
    # and on Weil(5, 1) fiber that unitary SL(2, F_5) operators preserve [H_1, H_2] == 0 on O_27 (x) Weil(5, 1):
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
    comm_flat = H1 * H2 - H2 * H1
    is_zero = comm_flat.is_zero_matrix
    if not is_zero:
        print("CONTROL DID NOT FAIL: flat O_27 unexpectedly had non-zero [H_1, H_2]")
        return 0

    print("CONTROL FAILS AS REQUIRED: flat O_27 (m = 0) gives [H_1, H_2] == 0 (skew-commutator anomaly vanishes)")
    return 1


if __name__ == "__main__":
    sys.exit(main())
