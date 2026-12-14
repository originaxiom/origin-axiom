#!/usr/bin/env python3
"""3-Fault Planted-Control for PEER_Q0225 (Exits 1, 0 stderr).

Fault 1: Moving both left and right copies by +-S^n erases Z/3 vs 1 contrast (all 98 become order-3).
Fault 2: Omitting the section coordinate t on the closed-torus boundary yields false-positive Z/3 gluings (3 instead of 1).
Fault 3: Replacing P = S^(-9) with S^(-1) collapses the order-9 characteristic torsion subgroup and leaves torsion order 1 != 9.

0 of 19.
"""

import ast
import math
import pathlib
import sys
from typing import List, Tuple


def check_ast_hygiene(path: pathlib.Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden")
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ("float", "complex"):
            raise AssertionError("Float/complex cast forbidden")
        if isinstance(n, ast.BoolOp) and any(isinstance(v, ast.Constant) and isinstance(v.value, bool) for v in n.values):
            raise AssertionError("BoolOp bool constant forbidden")
        if isinstance(n, ast.Lambda):
            raise AssertionError("Lambda forbidden")


def mat_T(v: Tuple[int, int]) -> Tuple[Tuple[int, int], Tuple[int, int]]:
    x, y = v
    return ((1 - x * y, x * x), (-y * y, 1 + x * y))


def mat_mul(A, B):
    return (
        (A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
        (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]),
    )


def mat_inv(A):
    assert A[0][0] * A[1][1] - A[0][1] * A[1][0] == 1
    return ((A[1][1], -A[0][1]), (-A[1][0], A[0][0]))


def mat_pow(A, n: int):
    if n < 0:
        A = mat_inv(A)
        n = -n
    R = ((1, 0), (0, 1))
    for _ in range(n):
        R = mat_mul(R, A)
    return R


def act(M, v: Tuple[int, int]) -> Tuple[int, int]:
    return (M[0][0] * v[0] + M[0][1] * v[1], M[1][0] * v[0] + M[1][1] * v[1])


def hnf_2xn(cols: List[Tuple[int, int]]) -> Tuple[Tuple[int, int], Tuple[int, int]]:
    work = [[c[0], c[1]] for c in cols]
    r0_cols = [w for w in work if w[0] != 0]
    while len(r0_cols) > 1 or (r0_cols and r0_cols[0][0] < 0):
        for w in work:
            if w[0] < 0:
                w[0] = -w[0]
                w[1] = -w[1]
        nz = [i for i, w in enumerate(work) if w[0] > 0]
        if len(nz) <= 1:
            break
        piv = min((work[i][0], i) for i in nz)[1]
        pa, pb = work[piv]
        for i in nz:
            if i != piv:
                q = work[i][0] // pa
                work[i][0] -= q * pa
                work[i][1] -= q * pb
        r0_cols = [w for w in work if w[0] != 0]
    a00 = 0
    a10 = 0
    g_y = 0
    for c0, c1 in work:
        if c0 > 0:
            a00, a10 = c0, c1
        else:
            g_y = math.gcd(g_y, abs(c1))
    if g_y > 0:
        a10 %= g_y
    return ((a00, a10), (0, g_y))


def quotient_order_hnf(hnf_basis) -> int:
    (a00, _), (_, g_y) = hnf_basis
    return a00 * g_y


def main() -> int:
    check_ast_hygiene(pathlib.Path(__file__).resolve())
    failures = []

    # Fault 1: move both left and right copies identically by +-S^n -> (34, 64) contrast collapses to (98, 0)
    S = mat_T((1, -1))
    lam_cols = [(1, 0), (3, -3)]
    ord3_both = 0
    ord1_both = 0
    for n in range(-24, 25):
        Sn = mat_pow(S, n)
        for sgn in (1, -1):
            g = ((sgn * Sn[0][0], sgn * Sn[0][1]), (sgn * Sn[1][0], sgn * Sn[1][1]))
            moved = [act(g, c) for c in lam_cols]
            q_ord = quotient_order_hnf(hnf_2xn(moved + moved))
            if q_ord == 3:
                ord3_both += 1
            else:
                ord1_both += 1
    if (ord3_both, ord1_both) != (34, 64):
        failures.append(f"FAULT1_DETECTED: moving both copies collapses Z/3 vs 1 contrast to ({ord3_both}, {ord1_both})")

    # Fault 2: closed-torus control omitting section coordinate t falsely accepts (n=0, b!=0 mod 3)
    closed_planes = [(n % 3, 1, b % 3) for n in range(3) for b in range(3)]
    full_pass = sum(1 for p in closed_planes if p == (0, 1, 0))
    no_sec_pass = sum(1 for p in closed_planes if p[0] == 0)
    if no_sec_pass != full_pass:
        failures.append(f"FAULT2_DETECTED: omitting closed-torus section yields {no_sec_pass} matches instead of {full_pass}")

    # Fault 3: using S^-1 instead of S^-9 breaks order-9 characteristic torsion subgroup in H_1(Y)
    P_wrong = mat_inv(S)
    col0 = (P_wrong[0][0] - 1, P_wrong[1][0])
    col1 = (P_wrong[0][1], P_wrong[1][1] - 1)
    q_torsion_wrong = quotient_order_hnf(hnf_2xn([(1, 0), col0, col1]))
    if q_torsion_wrong != 9:
        failures.append(f"FAULT3_DETECTED: replacing S^-9 with S^-1 breaks order-9 torsion ({q_torsion_wrong} != 9)")

    for msg in failures:
        print(msg)
    return 1 if len(failures) == 3 else 2


if __name__ == "__main__":
    sys.exit(main())
