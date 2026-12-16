#!/usr/bin/env python3
"""3-Fault Planted-Control for PEER_Q0240 (Exits 1, 0 stderr).

Fault 1: Cutting the d*k feedback term on step 1 from (1, 6) matches next digit 2 yet shifts
         the delayed choice one step later from 4 to 3 (failing delayed-effect equality).
Fault 2: Restricting updates to zero extra base-5 digits (r = 0, truncating states mod 25)
         forces the forward orbit from (1, 6) into a finite periodic cycle.
Fault 3: Lowering the radix from p = 5 to binary p = 2 yields a Q-reducible branch matrix
         A_{2,1} (integer eigenvalue 2) and an explicit period-1 constant-digit-1 cone orbit
         starting at (1, 5) -> (2, 9) -> (4, 17) -> ...

Zero third-party imports, zero shared files. Zero AST float/complex/BoolOp-bool/lambda. 0 of 19.
"""

import ast
import math
import pathlib
import sys
from typing import Tuple

SCRIPT_PATH = pathlib.Path(__file__).resolve()


def check_ast_hygiene(path: pathlib.Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
            raise AssertionError("Float/complex cast forbidden")
        if isinstance(node, ast.BoolOp) and any(
            isinstance(val, ast.Constant) and isinstance(val.value, bool) for val in node.values
        ):
            raise AssertionError("BoolOp constant bool forbidden")
        if isinstance(node, ast.Lambda):
            raise AssertionError("Lambda forbidden")


def step_rule(x: int, d_gap: int, p: int, cut_dk: bool) -> Tuple[int, int]:
    k, d = divmod(d_gap, p)
    term = 0 if cut_dk else d * k
    return k, p * (x + term) + d + k


def main() -> int:
    check_ast_hygiene(SCRIPT_PATH)
    faults = 0

    # Fault 1: Cut d*k feedback at (1, 6) -> next digit matches (2) but delayed choice breaks (3 != 4)
    f1 = step_rule(1, 6, 5, False)
    c1 = step_rule(1, 6, 5, True)
    f2 = step_rule(f1[0], f1[1], 5, False)
    c2 = step_rule(c1[0], c1[1], 5, False)
    if f1[1] % 5 == c1[1] % 5 and f2[1] % 5 != c2[1] % 5:
        sys.stdout.write(
            f"FAULT1_DETECTED: cut feedback keeps next={c1[1] % 5} but breaks later ({c2[1] % 5} != {f2[1] % 5})\n"
        )
        faults += 1

    # Fault 2: r = 0 fixed-level truncation mod 25 forces eventual cycling from (1, 6)
    seen = {}
    sx, sd = 1, 6
    period = 0
    for t in range(626):
        st = (sx, sd)
        if st in seen:
            period = t - seen[st]
            break
        seen[st] = t
        k, d = divmod(sd, 5)
        sx = k % 25
        sd = (5 * (st[0] + d * k) + d + k) % 25
    if period > 0:
        sys.stdout.write(f"FAULT2_DETECTED: r=0 mod-25 truncation cycles with period={period}\n")
        faults += 1

    # Fault 3: Binary radix p = 2 breaks both irreducibility and cone aperiodicity
    # Derive M_{2,1} = 2 * A_{2,1} directly from finite differences of step_rule on d = 1
    b0 = step_rule(1, 3, 2, False)
    bx_step = step_rule(2, 3, 2, False)
    bd_step = step_rule(1, 5, 2, False)
    m00 = 2 * (bx_step[0] - b0[0])
    m10 = 2 * (bx_step[1] - b0[1])
    m01 = bd_step[0] - b0[0]
    m11 = bd_step[1] - b0[1]
    tr_2_1 = m00 + m11
    det_2_1 = m00 * m11 - m01 * m10
    disc_2_1 = tr_2_1 * tr_2_1 - 4 * det_2_1
    is_sq = disc_2_1 >= 0 and math.isqrt(disc_2_1) ** 2 == disc_2_1
    bx, bd = 1, 5
    all_ones = True
    for _ in range(12):
        if bd % 2 != 1:
            all_ones = False
        bx, bd = step_rule(bx, bd, 2, False)
    if is_sq and all_ones:
        sys.stdout.write(
            f"FAULT3_DETECTED: radix p=2 has reducible A_{{2,1}} (disc={disc_2_1}) and period-1 digit-1 cone orbit\n"
        )
        faults += 1

    return 1 if faults == 3 else 0


if __name__ == "__main__":
    sys.exit(main())
