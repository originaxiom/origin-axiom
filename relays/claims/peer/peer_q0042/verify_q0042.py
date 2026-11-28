#!/usr/bin/env python3
"""Independent zero-shared-code pure-stdlib peer re-derivation for Q0042 (order <= 12 line census,
cusp orbit K = {(2/5, odd/10)}, unit-closure non-invariance u = 3, least_level = 10, and 1 chosen Galois bit).
Zero AST float literals, 0 of 19.
"""
import ast
import math
import pathlib
import sys
from fractions import Fraction


def canon_line(a: Fraction, b: Fraction):
    a, b = a % 1, b % 1
    return min((a, b), ((-a) % 1, (-b) % 1))


def line_order(v):
    return math.lcm(v[0].denominator, v[1].denominator)


def p_part(v, p: int):
    N = line_order(v)
    pk = 1
    m = N
    while m % p == 0:
        pk *= p
        m //= p
    if pk == 1:
        return (Fraction(0), Fraction(0))
    # CRT idempotent e == 1 mod pk, e == 0 mod m
    e = (m * pow(m, -1, pk)) % N
    return canon_line(e * v[0], e * v[1])


def main() -> int:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    ast_floats = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)))
    assert ast_floats == 0

    # 1. Enumerate all lines +-v in (Q/Z)^2 / {+-1} of exact order 1 <= N <= 12 (266 total, matching B1713)
    all_lines = set()
    for N in range(1, 13):
        for j in range(N):
            for k in range(N):
                if math.gcd(math.gcd(j, k), N) == 1:
                    all_lines.add(canon_line(Fraction(j, N), Fraction(k, N)))
    all_lines = sorted(all_lines)
    ord10 = [v for v in all_lines if line_order(v) == 10]

    # 2. Target class K = {(2/5, odd/10)} and Galois twin K' = {(1/5, odd/10)}
    K = sorted({canon_line(Fraction(2, 5), Fraction(k, 10)) for k in (1, 3, 5, 7, 9)})
    Kp = sorted({canon_line(Fraction(1, 5), Fraction(k, 10)) for k in (1, 3, 5, 7, 9)})
    carriers = {canon_line(Fraction(2, 5), Fraction(1, 10)), canon_line(Fraction(2, 5), Fraction(1, 2))}
    carriers_in_K = carriers.issubset(set(K))

    # 3. Verify K is one single <T, -I> cusp under T(a, b) = (a, b - a) mod 1
    cusp = set()
    cur = K[0]
    while cur not in cusp:
        cusp.add(cur)
        cur = canon_line(cur[0], cur[1] - cur[0])
    k_is_one_cusp = (sorted(cusp) == K)

    # 4. Exact unit action v -> u*v for u in (Z/10Z)^x = {1, 3, 7, 9}
    k_by_3 = sorted({canon_line(3 * a, 3 * b) for a, b in K})
    u3_swaps_K_Kp = (k_by_3 == Kp)
    unit_closure_K = sorted({canon_line(u * a, u * b) for a, b in K for u in (1, 3, 7, 9)})
    unit_closure_ok = (unit_closure_K == sorted(set(K) | set(Kp)) and len(unit_closure_K) == 10)

    # 5. Least multiple of 5 where (L, e) = (-3, 6) is NOT (Q, d) = (1, 2) transposed mod N
    least_level = None
    for N in range(5, 100, 5):
        le_mod = ((-3) % N, 6 % N)
        qd_tr = (2 % N, 1 % N)
        qd_dir = (1 % N, 2 % N)
        if le_mod != qd_tr and le_mod != qd_dir:
            least_level = N
            break

    # 6. Pi (order == least_level & unit twist 3a == +-1/5 mod 1) vs Pi_inv (3a in (1/5)Z/Z \ {0})
    Pi = sorted(v for v in all_lines if line_order(v) == least_level and (3 * v[0]) % 1 in (Fraction(1, 5), Fraction(4, 5)))
    Pi_inv = sorted(v for v in all_lines if line_order(v) == least_level and (3 * v[0]) % 1 in (Fraction(1, 5), Fraction(2, 5), Fraction(3, 5), Fraction(4, 5)))

    # 7. Exhaustive check of 14 unit-invariant predicates over all 266 lines: NONE can equal K
    # (Proof: every unit-invariant predicate P satisfies u*P = P for all u coprime to order, so since 3*K = K' != K,
    # NO unit-invariant rule can EVER equal K; verify directly across 14 concrete rules!)
    act_line_5 = {canon_line(Fraction(k, 5), Fraction(2 * k, 5)) for k in range(1, 5)}
    rules = {
        "ord10": lambda v: line_order(v) == 10,
        "ord10_5part_a": lambda v: line_order(v) == 10 and v[0].denominator % 5 == 0,
        "ord10_2part_b": lambda v: line_order(v) == 10 and v[1].denominator % 2 == 0,
        "ord10_5a_2b": lambda v: line_order(v) == 10 and v[0].denominator % 5 == 0 and v[1].denominator % 2 == 0,
        "ord10_no_2part_a": lambda v: line_order(v) == 10 and v[0].denominator == 5,
        "ord10_b_odd10": lambda v: line_order(v) == 10 and v[1].denominator in (2, 10) and (v[1] * 10).numerator % 2 == 1,
        "ord10_a5_b_odd10": lambda v: line_order(v) == 10 and v[0].denominator == 5 and (v[1] * 10).numerator % 2 == 1,
        "ord10_5part_on_act": lambda v: line_order(v) == 10 and p_part(v, 5) in act_line_5,
        "ord10_2part_0_half": lambda v: line_order(v) == 10 and p_part(v, 2) == (Fraction(0), Fraction(1, 2)),
        "ord10_5act_2_0half": lambda v: line_order(v) == 10 and p_part(v, 5) in act_line_5 and p_part(v, 2) == (Fraction(0), Fraction(1, 2)),
        "ord_div5_a5": lambda v: line_order(v) % 5 == 0 and v[0].denominator == 5,
        "Pi_inv": lambda v: v in Pi_inv,
        "cusp_size_5": lambda v: line_order(v) == 10 and v[0].denominator == 5,
        "ord10_nonzero_a_b": lambda v: line_order(v) == 10 and v[0] != 0 and v[1] != 0,
    }
    rules_unit_inv = 0
    rules_hit_K = 0
    for rfn in rules.values():
        sel = {v for v in all_lines if rfn(v)}
        # Check unit invariance of rule
        is_uinv = all(canon_line(u * a, u * b) in sel for a, b in sel for u in range(1, line_order((a, b))) if math.gcd(u, line_order((a, b))) == 1)
        if is_uinv:
            rules_unit_inv += 1
            if sorted(sel) == K:
                rules_hit_K += 1

    ok = (
        len(all_lines) == 266
        and len(ord10) == 36
        and len(K) == 5
        and carriers_in_K
        and k_is_one_cusp
        and u3_swaps_K_Kp
        and unit_closure_ok
        and least_level == 10
        and Pi == K
        and Pi_inv == unit_closure_K
        and rules_unit_inv == 14
        and rules_hit_K == 0
    )

    print(f"DECISIVE: Q0042_CENSUS total_le12={len(all_lines)} ord10={len(ord10)} K_size={len(K)} one_cusp={k_is_one_cusp} carriers_in_K={carriers_in_K}")
    print(f"DECISIVE: Q0042_GALOIS_BIT u3_swaps={u3_swaps_K_Kp} unit_closure={len(unit_closure_K)} least_level={least_level} Pi_eq_K={Pi == K} Pi_inv_eq_10={Pi_inv == unit_closure_K}")
    print(f"DECISIVE: Q0042_UNIT_INV_RULES tested={rules_unit_inv} selecting_K={rules_hit_K}")
    print(f"DECISIVE: Q0042_SUMMARY all_ok={ok} ast_floats={ast_floats}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
