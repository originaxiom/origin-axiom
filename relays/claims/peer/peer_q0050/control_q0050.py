#!/usr/bin/env python3
"""Standalone exit-1 failing control for PEER_Q0050 (0 of 19).

Verifies three planted/false hypotheses fail as required:
1. Applying X1's exact-equality check to m004's readout across two distinct seeds (20261130 vs 777)
   fails exact equality (reproducing the card's own control check on clean-room code).
2. Testing the false claim that SL(2, F_3) is perfect fails (|[SL(2, F_3), SL(2, F_3)]| = 8 != 24).
3. Testing the false claim that same-branch overlaps |U_0^H U_1|_{i!=j} are non-zero at level p = 3 fails
   because (1, -4) == (1, 2) mod 3 forces all 12 S|S and St|St off-diagonal overlaps to vanish (< 10^-14).
Exits 1 with zero stderr when all three planted checks fail as expected.
"""

import ast
from collections import deque
import pathlib
import sys
import numpy as np

from verify_q0050 import ONE, TWO, THREE, HALF, IU, eval_nodes_48, readout_from_words, sample_words, compare_readouts


def _assert_no_float_literals():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal in AST")


def main():
    _assert_no_float_literals()
    five_f = np.float64(5)
    r1 = readout_from_words((ONE / five_f, TWO / five_f), sample_words((1, 2), 5, 20261130, (12, 16), 4))
    r2 = readout_from_words((ONE / five_f, TWO / five_f), sample_words((1, 2), 5, 777, (12, 16), 4))
    c_seed = compare_readouts(r2, r1)
    exact_eq_false = not c_seed["exact_equal"]

    # Check |[SL(2, F_3), SL(2, F_3)]| == 8 != 24
    id_m = (1, 0, 0, 1)
    gL, gR = (1, 1, 0, 1), (1, 0, 1, 1)
    seen = {id_m}
    dq = deque([id_m])
    mul3 = lambda x, y: ((x[0]*y[0]+x[1]*y[2])%3, (x[0]*y[1]+x[1]*y[3])%3, (x[2]*y[0]+x[3]*y[2])%3, (x[2]*y[1]+x[3]*y[3])%3)
    inv3 = lambda x: (x[3]%3, (-x[1])%3, (-x[2])%3, x[0]%3)
    while dq:
        u = dq.popleft()
        for g in (gL, gR):
            v = mul3(u, g)
            if v not in seen:
                seen.add(v)
                dq.append(v)
    c_gens = {mul3(mul3(a, b), mul3(inv3(a), inv3(b))) for a in seen for b in seen}
    der = {id_m}
    dq = deque([id_m])
    while dq:
        u = dq.popleft()
        for g in c_gens:
            v = mul3(u, g)
            if v not in der:
                der.add(v)
                dq.append(v)
    sl2_f3_not_perfect = (len(seen) == 24 and len(der) == 8)

    # Check (1, -4) == (1, 2) mod 3 forces all 12 same-branch off-diagonal overlaps to vanish at p = 3
    t_arr = np.array([np.float64(19) / np.float64(100) + IU * (np.float64(137) / np.float64(100))], dtype=np.complex128)
    o_p3 = eval_nodes_48(t_arr, np.array([ONE / THREE]), np.array([TWO / THREE]), -HALF * np.log(np.imag(t_arr)))[0]
    same_cols = [24, 25, 26, 33, 34, 35, 36, 37, 38, 45, 46, 47]
    same_br_vanishes_p3 = bool(np.max(o_p3[same_cols]) < float(ONE / (np.float64(10) ** 14)))

    if exact_eq_false and sl2_f3_not_perfect and same_br_vanishes_p3:
        print(
            f"CONTROL_CAUGHT: two_seed_max_diff={c_seed['max_abs_diff']:.4f} "
            f"sl2_f3_derived={len(der)}/24 p3_12_same_branch_max={float(np.max(o_p3[same_cols])):.2e}"
        )
        return 1
    print("CONTROL_FAILED_TO_FAIL")
    return 0


if __name__ == "__main__":
    sys.exit(main())
