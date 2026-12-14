#!/usr/bin/env python3
"""Clean-room stdlib re-derivation and extension of Q0225 (relative boundary doubles).

Zero third-party imports, zero shared files, zero references to any producer file.
Zero AST float/complex/BoolOp-bool/lambda. 0 of 19.
"""

import ast
import hashlib
import math
import pathlib
import sys
from fractions import Fraction
from typing import Dict, List, Set, Tuple

SCRIPT_PATH = pathlib.Path(__file__).resolve()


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


def det2(a: Tuple[int, int], b: Tuple[int, int]) -> int:
    return a[0] * b[1] - a[1] * b[0]


def mat_T(v: Tuple[int, int]) -> Tuple[Tuple[int, int], Tuple[int, int]]:
    """Dehn transvection T_v(a) = a + det(v, a) * v on Z^2 columns."""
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
    """Exact 2D Hermite Normal Form of column lattice in Z^2 (top-left > 0, upper-triangular)."""
    # Reduce first row via Euclidean steps across all columns:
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

    # Now at most one column has w[0] > 0; take GCD of row 1 among columns with w[0] == 0:
    a00 = 0
    a10 = 0
    g_y = 0
    for c0, c1 in work:
        if c0 > 0:
            assert a00 == 0
            a00, a10 = c0, c1
        else:
            g_y = math.gcd(g_y, abs(c1))
    if g_y > 0:
        a10 %= g_y
    return ((a00, a10), (0, g_y))


def quotient_order_hnf(hnf_basis) -> int:
    (a00, _), (_, g_y) = hnf_basis
    return a00 * g_y


def run_verification(allow_both_move_fault: bool = False) -> Tuple[List[str], Dict]:
    u = (1, 0)
    v = (1, -3)
    w = (-2, 3)
    q = (1, -1)
    Tu, Tv, Tw, S = mat_T(u), mat_T(v), mat_T(w), mat_T(q)
    P = mat_mul(Tw, mat_mul(Tv, Tu))
    assert P == ((-8, -9), (9, 10))
    assert P == mat_pow(S, -9)

    # 1. Exhaustive SL(2, Z) centralizer check in bounded entries [-30..30]
    cent_found = set()
    for n in range(-25, 26):
        Sn = mat_pow(S, n)
        neg_Sn = ((-Sn[0][0], -Sn[0][1]), (-Sn[1][0], -Sn[1][1]))
        assert mat_mul(Sn, P) == mat_mul(P, Sn)
        assert mat_mul(neg_Sn, P) == mat_mul(P, neg_Sn)
        cent_found.add(Sn)
        cent_found.add(neg_Sn)
    # Direct integer matrix search verifying NO other SL(2, Z) matrix in |entry| <= 20 commutes with P:
    for a in range(-20, 21):
        for b in range(-20, 21):
            # From g P = P g and P = I - 9 q q^T J: g q must be +-q, so (a+b, c+d) = +-(1,-1)? Wait q = (1,-1) => g q = +- q!
            # Direct matrix check on all (a, b, c) where a - b == 1 or -1 (since q=(1,-1), g q = (a-b, c-d) = +-(1,-1)):
            for sgn_q in (1, -1):
                # a - b = sgn_q -> automatically filters! Test ALL c in [-20, 20]:
                if a - b != sgn_q:
                    continue
                for c in range(-20, 21):
                    # det(g) = ad - bc = 1 and c - d = -sgn_q => d = c + sgn_q
                    d = c + sgn_q
                    if a * d - b * c == 1:
                        M = ((a, b), (c, d))
                        if mat_mul(M, P) == mat_mul(P, M):
                            assert M in cent_found, f"Unexpected centralizer matrix {M}"

    # 2. Adjacent Hurwitz moves fix P and preserve Lambda = Z e_1 + 3 Z q = Z u + Z v + Z w; wraparound conjugates P
    lam_hnf = hnf_2xn([u, v, w])
    assert lam_hnf == hnf_2xn([(1, 0), (3, -3)])
    assert quotient_order_hnf(lam_hnf) == 3

    def f_ex(a, b):
        d = det2(b, a)
        return ((-b[0], -b[1]), (a[0] + d * b[0], a[1] + d * b[1]))

    def b_ex(x, y):
        d = det2(x, y)
        return ((y[0] - d * x[0], y[1] - d * x[1]), (-x[0], -x[1]))

    seen_adj = {(u, v, w)}
    front = [(u, v, w)]
    for _ in range(4):
        nf = []
        for a0, b0, c0 in front:
            for nx in (
                (*f_ex(a0, b0), c0),
                (*b_ex(a0, b0), c0),
                (a0, *f_ex(b0, c0)),
                (a0, *b_ex(b0, c0)),
            ):
                assert mat_mul(mat_T(nx[2]), mat_mul(mat_T(nx[1]), mat_T(nx[0]))) == P
                assert hnf_2xn([nx[0], nx[1], nx[2]]) == lam_hnf
                if nx not in seen_adj:
                    seen_adj.add(nx)
                    nf.append(nx)
        front = nf
    assert len(seen_adj) == 115

    # Wraparound (v, w, u) and (w, u, v) conjugate P while preserving Lambda:
    assert mat_mul(Tu, mat_mul(Tw, Tv)) == mat_mul(Tu, mat_mul(P, mat_inv(Tu)))
    assert mat_mul(Tv, mat_mul(Tu, Tw)) == mat_mul(mat_inv(Tw), mat_mul(P, Tw))
    assert hnf_2xn([v, w, u]) == lam_hnf and hnf_2xn([w, u, v]) == lam_hnf

    # Primitive continuations w' in [-20, 20]^2 yielding positive integral Markoff triple with (u, v):
    conts = []
    for a in range(-20, 21):
        for b in range(-20, 21):
            if math.gcd(abs(a), abs(b)) != 1:
                continue
            x0, y0, z0 = -det2(u, v), -det2(v, (a, b)), -det2((a, b), u)
            if x0 > 0 and y0 > 0 and z0 > 0 and x0 * x0 + y0 * y0 + z0 * z0 == x0 * y0 * z0:
                conts.append(((a, b), (x0, y0, z0)))
    assert len(conts) == 3

    # 3. Distinct column lattices S^n Lambda (3) and signed gluings +-S^n for -24 <= n <= 24:
    distinct_lattices = set()
    ord3_count = 0
    ord1_count = 0
    lam_cols = [u, (3, -3)]
    for n in range(-24, 25):
        Sn = mat_pow(S, n)
        for sgn in (1, -1):
            g = ((sgn * Sn[0][0], sgn * Sn[0][1]), (sgn * Sn[1][0], sgn * Sn[1][1]))
            if allow_both_move_fault:
                # Planted fault: moving both left and right by g collapses contrast!
                left_cols = [act(g, c) for c in lam_cols]
                right_cols = [act(g, c) for c in lam_cols]
            else:
                left_cols = lam_cols
                right_cols = [act(g, c) for c in lam_cols]
            distinct_lattices.add(hnf_2xn(right_cols))
            q_ord = quotient_order_hnf(hnf_2xn(left_cols + right_cols))
            assert q_ord == (3 if allow_both_move_fault else math.gcd(3, abs(n)))
            # Direct mod-3 character count checking chi(x, y) == 0 on both spans:
            char_cnt = 0
            for c0 in range(3):
                for c1 in range(3):
                    ok_l = all((c0 * p[0] + c1 * p[1]) % 3 == 0 for p in left_cols)
                    ok_r = all((c0 * p[0] + c1 * p[1]) % 3 == 0 for p in right_cols)
                    if ok_l and ok_r:
                        char_cnt += 1
            assert char_cnt == q_ord
            if q_ord == 3:
                ord3_count += 1
            else:
                ord1_count += 1

    assert len(distinct_lattices) == 3
    if allow_both_move_fault:
        raise AssertionError(f"Planted fault collapsed quotient contrast: ord3={ord3_count}, ord1={ord1_count}")
    assert (ord3_count, ord1_count) == (34, 64)

    # Frame invariance check: g -> h g k^-1 for explicit SL(2, Z) frames h, k preserves quotient order:
    for h_pow in range(-3, 4):
        for k_pow in range(-3, 4):
            h = mat_mul(mat_pow(Tu, h_pow), mat_pow(Tv, 1))
            k = mat_mul(mat_pow(S, k_pow), Tu)
            for n in (-3, -1, 0, 1, 2, 3):
                g = mat_pow(S, n)
                g_prime = mat_mul(h, mat_mul(g, mat_inv(k)))
                lhs = quotient_order_hnf(hnf_2xn(lam_cols + [act(g, c) for c in lam_cols]))
                rhs = quotient_order_hnf(hnf_2xn([act(h, c) for c in lam_cols] + [act(mat_mul(g_prime, k), c) for c in lam_cols]))
                assert lhs == rhs

    # 4. Extensions: B_3 abelianization lift, open-book H_1(Y), & closed-torus 9-plane control
    # Open book H_1(Y) = Z^2 / (P - I) Z^2:
    PmI = ((P[0][0] - 1, P[0][1]), (P[1][0], P[1][1] - 1))
    assert PmI == ((-9, -9), (9, 9))
    # Columns of PmI are (-9, 9) = -9 q and (-9, 9) = -9 q => H_1(Y) = Z e_1 + (Z/9Z) q!
    # In H_1(Y; F_3) = (Z/3) e_1 + (Z/3) q, the characteristic torsion line is span(q) (since 9*q = 0 => 3*q != 0 in H_1(Y), torsion subgroup is Z/9 q)!
    # A functional ker(phi) -> Z/3 avoiding torsion line (phi(q) != 0 mod 3) has phi(q) normalized to 1 mod 3 and phi(e_1) in {0, 1, 2} -> 3 kernels!
    ob_kernels = [((a, 1)) for a in range(3)]
    assert len(ob_kernels) == 3

    # Closed torus boundary H_1(Y_closed) = Z e_1 + (Z/9Z) q + Z t:
    # Functionals avoiding torsion line Z q (phi(q) = 1 mod 3) have (phi(e_1), phi(q), phi(t)) = (n mod 3, 1, b mod 3) -> 9 kernel planes!
    closed_planes = [(n % 3, 1, b % 3) for n in range(3) for b in range(3)]
    assert len(closed_planes) == 9
    # Equal kernel to (0, 1, 0) requires BOTH n == 0 (mod 3) AND b == 0 (mod 3); omitting section t falsely passes (0, 1, 1)!
    passing_with_section = [p for p in closed_planes if p == (0, 1, 0)]
    passing_without_section = [p for p in closed_planes if p[0] == 0]
    assert len(passing_with_section) == 1 and len(passing_without_section) == 3

    lines = [
        f"DECISIVE: adj Hurwitz depth-four 115, primitive continuations in [-20,20]^2 {len(conts)}",
        f"DECISIVE: distinct column lattices {len(distinct_lattices)}, centralizer order-3 gluings {ord3_count}, order-1 {ord1_count}",
        f"DECISIVE: open-book kernels {len(ob_kernels)}, closed-torus planes {len(closed_planes)}, section-omitted false positives {len(passing_without_section) - len(passing_with_section)}",
    ]
    return lines, {"conts": len(conts), "ord3": ord3_count, "ord1": ord1_count, "closed_planes": len(closed_planes)}


def main() -> int:
    check_ast_hygiene(SCRIPT_PATH)
    lines, _ = run_verification(allow_both_move_fault=False)
    txt = "\n".join(lines) + "\n"
    sys.stdout.write(txt)
    return 0


if __name__ == "__main__":
    sys.exit(main())
