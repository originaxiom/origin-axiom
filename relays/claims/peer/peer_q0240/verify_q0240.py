#!/usr/bin/env python3
"""Clean-room stdlib re-derivation and extension of Q0240 (closed-loop order feedback).

Independently verifies from first principles:
1. Simultaneous matrix transport on M(z) = L R^(5z), commutator AB - BA = 5D[[1,-1],[0,-1]],
   horizontal-mark order shift AB v == (1 + 5d) BA v (mod 25), and coordinate-free matrix
   update N = (A^-1 B - I)/D under 2500 distinct SL(2, Z) simultaneous basis conjugations.
2. Global signed Z^2 bijectivity across 151 x 151 = 22801 states, exact previous-digit
   retention (D' - x') mod 5 == d, positive-cone Lyapunov growth (5x' + D') - (5x + D)
   == (1 + 5d) k > 0, and delayed active-use intervention at (1, 6) vs cut-feedback (1, 7)
   and other-register (2, 6) (plus general grid verification of the delayed shift formula).
3. Exact one-digit precision transfer through depth 32 (comparing (x, D) and (x, D + 5^r)
   plus the inductive 5^(r - i) difference invariant), full 5^7 = 78125 bijection between
   D mod 5^7 and 7-step choice prefixes together with 78125 seven-step round trips, and
   r = 0 finite-level cycling obstruction at mod 5 and mod 25.
4. Exhaustive verification of all 97655 nonempty branch products through length 7:
   det(M) == (-25)^n, tr(M) == 1 (mod 5), exact non-square integer discriminant (100%
   Q-irreducible), plus exact Fraction norm bound ||S A_d S^-1||_inf <= 47/10 < 5 with
   S = diag(10, 1).
5. Extensions across general integer radices p >= 2:
   (a) Binary failure at p = 2: A_{2,1} is Q-reducible with integer eigenvalue 2 and
       every forward-cone ray seed (x_0, 4 x_0 + 1) sustains a constant period-1 orbit
       (2^t x_0, 4 * 2^t x_0 + 1) with d_t == 1 forever (proving p = 3 is minimal).
   (b) Prime-power generalization p in {3, 4, 5, 7, 8, 9}: exact Fraction S_{2p} bound
       max(2, p - 1/2 + 1/p) < p forces universal Q-irreducibility and aperiodicity
       (exhaustively verified across branch products for every tested prime power).
   (c) Composite separation p in {10, 15}: Q-irreducibility breaks (A_{10,2} has roots
       5/2, -2/5; A_{15,1} has roots 5/3, -3/5) even while the S_{2p} bound < p still
       holds, yet aperiodicity survives by q-adic valuation divergence of non-integer
       rational eigenvalues (verified on eigenbases and integer test grids).

Zero third-party imports, zero shared files, zero references to any producer code.
Zero AST float/complex/BoolOp-bool/lambda. 0 of 19.
"""

import ast
import math
import pathlib
import sys
from fractions import Fraction
from typing import List, Tuple

SCRIPT_PATH = pathlib.Path(__file__).resolve()
Mat2 = Tuple[int, int, int, int]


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


def mat_mul(a: Mat2, b: Mat2) -> Mat2:
    return (
        a[0] * b[0] + a[1] * b[2],
        a[0] * b[1] + a[1] * b[3],
        a[2] * b[0] + a[3] * b[2],
        a[2] * b[1] + a[3] * b[3],
    )


def mat_sub(a: Mat2, b: Mat2) -> Mat2:
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2], a[3] - b[3])


def mat_add(a: Mat2, b: Mat2) -> Mat2:
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3])


def mat_scale(c: int, a: Mat2) -> Mat2:
    return (c * a[0], c * a[1], c * a[2], c * a[3])


def mat_det(a: Mat2) -> int:
    return a[0] * a[3] - a[1] * a[2]


def mat_tr(a: Mat2) -> int:
    return a[0] + a[3]


def sl2_inv(a: Mat2) -> Mat2:
    if mat_det(a) != 1:
        raise AssertionError("Matrix not in SL(2, Z)")
    return (a[3], -a[1], -a[2], a[0])


def mat_pow(a: Mat2, e: int) -> Mat2:
    if e < 0:
        return mat_pow(sl2_inv(a), -e)
    res: Mat2 = (1, 0, 0, 1)
    base = a
    n = e
    while n > 0:
        if n & 1:
            res = mat_mul(res, base)
        base = mat_mul(base, base)
        n >>= 1
    return res


def return_matrix(z: int, p: int = 5) -> Mat2:
    l_mat: Mat2 = (1, 1, 0, 1)
    r_mat: Mat2 = (1, 0, 1, 1)
    return mat_mul(l_mat, mat_pow(r_mat, p * z))


def step_state(x: int, d_gap: int, p: int = 5, cut_dk: bool = False) -> Tuple[int, int]:
    k, d = divmod(d_gap, p)
    dk_term = 0 if cut_dk else d * k
    return k, p * (x + dk_term) + d + k


def inv_step_state(u: int, v: int, p: int = 5) -> Tuple[int, int]:
    m, d = divmod(v - u, p)
    return m - d * u, p * u + d


def verify_intervention() -> Tuple[int, int, int, int]:
    # Primary experiment from (1, 6)
    s_full_1 = step_state(1, 6)
    s_cut_1 = step_state(1, 6, cut_dk=True)
    s_other_1 = step_state(2, 6)
    assert s_full_1 == (1, 12)
    assert s_cut_1 == (1, 7)
    assert s_other_1 == (1, 17)

    next_full = s_full_1[1] % 5
    next_cut = s_cut_1[1] % 5
    next_other = s_other_1[1] % 5
    assert next_full == next_cut == next_other == 2

    s_full_2 = step_state(s_full_1[0], s_full_1[1])
    s_cut_2 = step_state(s_cut_1[0], s_cut_1[1])
    s_other_2 = step_state(s_other_1[0], s_other_1[1])
    later_full = s_full_2[1] % 5
    later_cut = s_cut_2[1] % 5
    later_other = s_other_2[1] % 5
    assert (later_full, later_cut, later_other) == (4, 3, 0)

    # Verify algebraic delayed-shift identities across a broader cone grid
    for x in range(1, 11):
        for d_gap in range(5, 26):
            k, d = divmod(d_gap, 5)
            f1 = step_state(x, d_gap)
            c1 = step_state(x, d_gap, cut_dk=True)
            o1 = step_state(x + 1, d_gap)
            assert f1[1] % 5 == c1[1] % 5 == o1[1] % 5 == (d + k) % 5
            f2 = step_state(f1[0], f1[1])
            c2 = step_state(c1[0], c1[1])
            o2 = step_state(o1[0], o1[1])
            assert (f2[1] - c2[1]) % 5 == (d * k) % 5
            assert (o2[1] - f2[1]) % 5 == 1

    return next_full, later_full, later_cut, later_other


def verify_signed_inverses_and_matrices() -> Tuple[int, int]:
    # 151 x 151 = 22801 signed inverse checks + digit retention + cone Lyapunov growth
    inv_count = 0
    for x in range(-75, 76):
        for d_gap in range(-75, 76):
            u, v = step_state(x, d_gap)
            assert inv_step_state(u, v) == (x, d_gap)
            px, pd = inv_step_state(x, d_gap)
            assert step_state(px, pd) == (x, d_gap)
            assert (v - u) % 5 == d_gap % 5
            if x >= 1 and d_gap >= 5:
                k, d = divmod(d_gap, 5)
                assert u >= 1 and v >= 6
                assert (5 * u + v) - (5 * x + d_gap) == (1 + 5 * d) * k
                assert (1 + 5 * d) * k > 0
            inv_count += 1

    # 50 x 50 = 2500 simultaneous matrix updates under 2500 distinct SL(2, Z) conjugations
    ident: Mat2 = (1, 0, 0, 1)
    comm_pattern: Mat2 = (1, -1, 0, -1)
    seen_g = set()
    mat_count = 0
    for x in range(1, 51):
        for d_gap in range(5, 55):
            a_std = return_matrix(x)
            b_std = return_matrix(x + d_gap)
            assert mat_sub(mat_mul(a_std, b_std), mat_mul(b_std, a_std)) == mat_scale(5 * d_gap, comm_pattern)

            # Check horizontal-mark mod-25 scalar order difference on representative lifts
            if x <= 6 and d_gap <= 14:
                ab = mat_mul(a_std, b_std)
                ba = mat_mul(b_std, a_std)
                d_mod = d_gap % 5
                for aa in range(5):
                    for bb in range(5):
                        v0 = 1 + 5 * aa
                        v1 = 5 * bb
                        ab_v0 = (ab[0] * v0 + ab[1] * v1) % 25
                        ab_v1 = (ab[2] * v0 + ab[3] * v1) % 25
                        ba_v0 = (ba[0] * v0 + ba[1] * v1) % 25
                        ba_v1 = (ba[2] * v0 + ba[3] * v1) % 25
                        assert ab_v0 == ((1 + 5 * d_mod) * ba_v0) % 25
                        assert ab_v1 == ((1 + 5 * d_mod) * ba_v1) % 25

            # Construct 2500 pairwise distinct nontrivial SL(2, Z) conjugators g(x, d_gap)
            g = mat_mul(mat_mul((1, x, 0, 1), (1, 0, d_gap, 1)), (0, -1, 1, 0))
            assert g != ident
            seen_g.add(g)
            g_inv = sl2_inv(g)

            a_conj = mat_mul(mat_mul(g, a_std), g_inv)
            b_conj = mat_mul(mat_mul(g, b_std), g_inv)

            # Coordinate-free extraction strictly from (a_conj, b_conj)
            tr_a_m2 = mat_tr(a_conj) - 2
            tr_diff = mat_tr(b_conj) - mat_tr(a_conj)
            assert tr_a_m2 % 5 == 0 and tr_diff % 5 == 0
            x_rec = tr_a_m2 // 5
            d_rec = tr_diff // 5
            assert x_rec == x and d_rec == d_gap

            diff_mat = mat_sub(mat_mul(sl2_inv(a_conj), b_conj), ident)
            for entry in diff_mat:
                assert entry % d_rec == 0
            n_mat: Mat2 = (
                diff_mat[0] // d_rec,
                diff_mat[1] // d_rec,
                diff_mat[2] // d_rec,
                diff_mat[3] // d_rec,
            )

            k_rec, d_digit = divmod(d_rec, 5)
            d_next = 5 * (x_rec + d_digit * k_rec) + d_digit + k_rec
            a_next = mat_mul(a_conj, mat_add(ident, mat_scale(k_rec - x_rec, n_mat)))
            b_next = mat_mul(a_next, mat_add(ident, mat_scale(d_next, n_mat)))

            nx, nd = step_state(x, d_gap)
            assert a_next == mat_mul(mat_mul(g, return_matrix(nx)), g_inv)
            assert b_next == mat_mul(mat_mul(g, return_matrix(nx + nd)), g_inv)
            mat_count += 1

    assert len(seen_g) == mat_count == 2500
    return inv_count, mat_count


def verify_precision_and_roundtrips() -> Tuple[int, int]:
    # Exact 1-digit precision transfer through depth 32 across multiple base seeds
    max_depth = 32
    base_seeds = [(1, 5), (1, 6), (2, 7), (3, 11)]
    for x0, d0 in base_seeds:
        for r in range(1, max_depth + 1):
            p_r = 5 ** r
            sx, sd = x0, d0
            tx, td = x0, d0 + p_r
            for i in range(r):
                dx = tx - sx
                dd = td - sd
                scale = 5 ** (r - i)
                assert dx % scale == 0
                assert dd % scale == 0
                assert (dd // scale) % 5 == 1
                assert sd % 5 == td % 5
                sx, sd = step_state(sx, sd)
                tx, td = step_state(tx, td)
            assert (td - sd) % 5 == 1
            assert sd % 5 != td % 5

    # Exhaustive 5^7 = 78125 prefix bijection & 7-step round trips
    seen_prefixes = set()
    round_trips = 0
    x_fixed = 1
    total_7 = 5 ** 7
    for j in range(total_7):
        sx, sd = x_fixed, 5 + j
        code = 0
        for _ in range(7):
            code = code * 5 + (sd % 5)
            sx, sd = step_state(sx, sd)
        seen_prefixes.add(code)
        for _ in range(7):
            sx, sd = inv_step_state(sx, sd)
        assert (sx, sd) == (x_fixed, 5 + j)
        round_trips += 1
    assert len(seen_prefixes) == total_7

    # Explicit r = 0 finite-level cycling obstruction at mod 5 and mod 25
    for level_mod in (5, 25):
        seen = {}
        sx, sd = 1 % level_mod, 6 % level_mod
        cycled = False
        for t in range(level_mod * level_mod + 1):
            st = (sx, sd)
            if st in seen:
                cycled = True
                break
            seen[st] = t
            k, d = divmod(sd, 5)
            sx = k % level_mod
            sd = (5 * (st[0] + d * k) + d + k) % level_mod
        assert cycled

    return max_depth, round_trips


def is_perfect_square(n: int) -> bool:
    if n < 0:
        return False
    r = math.isqrt(n)
    return r * r == n


def check_weighted_norm_bound(p: int, c_weight: int) -> Fraction:
    max_row = Fraction(0, 1)
    for d in range(p):
        # S A_{p,d} S^-1 = [[0, c/p], [p/c, (1 + p*d)/p]]
        r1 = Fraction(c_weight, p)
        r2 = Fraction(p, c_weight) + Fraction(1 + p * d, p)
        if r1 > max_row:
            max_row = r1
        if r2 > max_row:
            max_row = r2
    return max_row


def verify_branch_products(p: int, max_len: int) -> int:
    # M_d = p * A_{p,d} = [[0, 1], [p^2, 1 + p*d]]
    p2 = p * p
    mats: List[Mat2] = [(0, 1, p2, 1 + p * d) for d in range(p)]
    for m_d in mats:
        assert mat_det(m_d) == -p2
        assert (m_d[0] % p, m_d[1] % p, m_d[2] % p, m_d[3] % p) == (0, 1, 0, 1)

    total = 0
    layer: List[Mat2] = [(1, 0, 0, 1)]
    det_pow = 1
    for _length in range(1, max_len + 1):
        det_pow *= -p2
        next_layer: List[Mat2] = []
        for prev in layer:
            p0, p1, p2_e, p3 = prev
            for m_d in mats:
                a0 = p2_e
                a1 = p3
                a2 = p2 * p0 + m_d[3] * p2_e
                a3 = p2 * p1 + m_d[3] * p3
                tr = a0 + a3
                assert tr % p == 1
                assert a0 * a3 - a1 * a2 == det_pow
                disc = tr * tr - 4 * det_pow
                assert not is_perfect_square(disc)
                next_layer.append((a0, a1, a2, a3))
                total += 1
        layer = next_layer
    return total


def verify_extensions() -> None:
    # 1. Binary radix p = 2 breakdown: reducible A_{2,1} + explicit period-1 cone rays
    m_2_1: Mat2 = (0, 1, 4, 3)
    disc_2_1 = mat_tr(m_2_1) ** 2 - 4 * mat_det(m_2_1)
    assert disc_2_1 == 25 and is_perfect_square(disc_2_1)
    for x0 in range(1, 51):
        sx, sd = x0, 4 * x0 + 1
        for t in range(20):
            assert sx == (2 ** t) * x0
            assert sd == 4 * sx + 1
            assert sd % 2 == 1
            sx, sd = step_state(sx, sd, p=2)

    # 2. Prime-power radices p in {3, 4, 5, 7, 8, 9}: exact S_{2p} bound < p + Q-irreducibility
    prime_power_depths = [(3, 6), (4, 5), (7, 4), (8, 3), (9, 3)]
    for p, depth in prime_power_depths:
        bound = check_weighted_norm_bound(p, 2 * p)
        expected = max(Fraction(2, 1), Fraction(p, 1) - Fraction(1, 2) + Fraction(1, p))
        assert bound == expected
        assert bound < Fraction(p, 1)
        expected_count = (p ** (depth + 1) - p) // (p - 1)
        got_count = verify_branch_products(p, depth)
        assert got_count == expected_count

    # 3. Non-prime-power composite radices p in {10, 15}:
    #    Q-irreducibility breaks while norm bound < p AND q-adic obstruction preserve aperiodicity.
    composite_cases = [
        (10, 2, Fraction(5, 2), Fraction(-2, 5), (2, 50), (5, -20)),
        (15, 1, Fraction(5, 3), Fraction(-3, 5), (3, 75), (5, -45)),
    ]
    for p, d, r1, r2, e1, e2 in composite_cases:
        bound = check_weighted_norm_bound(p, 2 * p)
        assert bound < Fraction(p, 1)
        a_mat = (
            Fraction(0, 1),
            Fraction(1, p),
            Fraction(p, 1),
            Fraction(1 + p * d, p),
        )
        assert a_mat[0] + a_mat[3] == r1 + r2
        assert a_mat[0] * a_mat[3] - a_mat[1] * a_mat[2] == r1 * r2 == Fraction(-1, 1)
        assert r1.denominator > 1 and r2.denominator > 1
        # Verify exact rational eigenvectors
        for lam, vec in ((r1, e1), (r2, e2)):
            vx = a_mat[0] * vec[0] + a_mat[1] * vec[1]
            vy = a_mat[2] * vec[0] + a_mat[3] * vec[1]
            assert vx == lam * vec[0] and vy == lam * vec[1]
        # Verify every nonzero integer vector w in [-5, 5]^2 leaves Z^2 under A^j
        for wx in range(-5, 6):
            for wy in range(-5, 6):
                if wx == 0 and wy == 0:
                    continue
                ux, uy = Fraction(wx, 1), Fraction(wy, 1)
                escaped_z2 = False
                for _step in range(12):
                    ux, uy = (
                        a_mat[0] * ux + a_mat[1] * uy,
                        a_mat[2] * ux + a_mat[3] * uy,
                    )
                    if ux.denominator != 1 or uy.denominator != 1:
                        escaped_z2 = True
                        break
                assert escaped_z2


def main() -> int:
    check_ast_hygiene(SCRIPT_PATH)

    next_d, later_full, later_cut, later_other = verify_intervention()
    inv_count, mat_count = verify_signed_inverses_and_matrices()
    max_depth, round_trips = verify_precision_and_roundtrips()

    # Exact Fraction weighted-norm bound for p = 5 with S = diag(10, 1)
    bound_5 = check_weighted_norm_bound(5, 10)
    assert bound_5 == Fraction(47, 10) and bound_5 < Fraction(5, 1)

    branch_count = verify_branch_products(5, 7)
    assert branch_count == 97655

    verify_extensions()

    out = (
        f"DECISIVE: matched next digit {next_d}, later active {later_full}"
        f" versus cut {later_cut}, other register {later_other}\n"
        f"DECISIVE: {inv_count} signed inverse checks, {mat_count} simultaneous matrix updates\n"
        f"DECISIVE: one digit per step through depth {max_depth}, {round_trips} seven-step round trips\n"
        f"DECISIVE: {branch_count} branch products through length 7 have irreducible characteristic polynomial\n"
    )
    sys.stdout.write(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
