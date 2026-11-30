#!/usr/bin/env python3
"""
Card A2-PEER-SM-R384 (refiles Q0022, V1 split) — Blind Cross-Family Verification of
SM-R384 (P-384, P-845): 2/5 cusp K = {(2/5, odd/10)} and universal u = 3 Galois bit.

Seat code: fam3-v1-high-03 (verifying fam1-v1-unset-04 SM-R384 on origin/sm/cards @ 1c5b13d0a).
Factored without modification of mathematical logic from blind sealed V1 module
(pre-committed 819fe7129, sealed e4bc5685e; zero sm/cards scripts or outputs opened prior to seal).
Standard library only. Zero AST/JSON float literals. Read-only default run.
"""
import ast
import math
import pathlib
import sys
from fractions import Fraction


def canon_line(a: Fraction, b: Fraction):
    """Canonical representative of (a, b) in (Q/Z)^2 / {+-1}."""
    a = a - math.floor(a)
    b = b - math.floor(b)
    na = (-a) - math.floor(-a)
    nb = (-b) - math.floor(-b)
    return min((a, b), (na, nb))


def line_order(v):
    return math.lcm(v[0].denominator, v[1].denominator)


def p_part(v, p: int):
    """Return the p-part e*v where e == 1 mod p^k and e == 0 mod N/p^k."""
    N = line_order(v)
    pk = 1
    m = N
    while m % p == 0:
        pk *= p
        m //= p
    if pk == 1:
        return (Fraction(0, 1), Fraction(0, 1))
    if m == 1:
        return v
    inv_m = pow(m, -1, pk)
    e = (m * inv_m) % N
    return canon_line(e * v[0], e * v[1])


def act_T(v):
    """B1733 row convention: T(a, b) = (a, b - a) mod 1."""
    return canon_line(v[0], v[1] - v[0])


def run_v1():
    # 1. Enumerate all lines in (Q/Z)^2 / {+-1} of exact order 1 <= N <= 12
    all_lines = set()
    for N in range(1, 13):
        for i in range(N):
            for j in range(N):
                v = canon_line(Fraction(i, N), Fraction(j, N))
                if line_order(v) <= 12:
                    all_lines.add(v)
    all_lines = sorted(all_lines)
    by_order = {}
    for v in all_lines:
        n = line_order(v)
        by_order[n] = by_order.get(n, 0) + 1

    # 2. Target class K = {(2/5, odd/10)} and Galois twin K' = {(1/5, odd/10)}
    K = sorted({canon_line(Fraction(2, 5), Fraction(k, 10)) for k in (1, 3, 5, 7, 9)})
    K_prime = sorted({canon_line(Fraction(1, 5), Fraction(k, 10)) for k in (1, 3, 5, 7, 9)})
    K_set = set(K)
    K_union = sorted(set(K) | set(K_prime))

    # 3. Single-cusp checks: <T, -I> orbits of (2/5, 1/10) and (1/5, 1/10)
    orb = set()
    cur = canon_line(Fraction(2, 5), Fraction(1, 10))
    while cur not in orb:
        orb.add(cur)
        cur = act_T(cur)
    k_is_single_cusp = (sorted(orb) == K)

    orb_p = set()
    cur = canon_line(Fraction(1, 5), Fraction(1, 10))
    while cur not in orb_p:
        orb_p.add(cur)
        cur = act_T(cur)
    kp_is_single_cusp = (sorted(orb_p) == K_prime)

    # 4. Unit closure of K under (Z/10Z)^x = {1, 3, 7, 9} and universal u = 3 swap K -> K'
    unit_closure_K = sorted({
        canon_line(u * v[0], u * v[1])
        for v in K for u in (1, 3, 7, 9)
    })
    unit_closure_is_10 = (unit_closure_K == K_union and len(unit_closure_K) == 10)
    unit3_maps_K_to_Kp = (sorted({canon_line(3 * v[0], 3 * v[1]) for v in K}) == K_prime)

    # 5. Least level N (multiple of 5) where (L, e) = (-3, 6) is NOT (Q, d) = (1, 2) transposed mod N
    non_transposed_mult5 = [
        N for N in range(5, 65, 5)
        if not ((-3 - 2) % N == 0 and (6 - 1) % N == 0)
    ]
    least_level = non_transposed_mult5[0]

    # 6. Check Pi and Pi_inv on all 266 lines
    def is_unit_twist(v):
        t = (3 * v[0]) - math.floor(3 * v[0])
        return t in (Fraction(1, 5), Fraction(4, 5))

    def is_inv_twist(v):
        t = (3 * v[0]) - math.floor(3 * v[0])
        return t in (Fraction(1, 5), Fraction(2, 5), Fraction(3, 5), Fraction(4, 5))

    Pi_set = sorted([v for v in all_lines if line_order(v) == least_level and is_unit_twist(v)])
    Pi_inv_set = sorted([v for v in all_lines if line_order(v) == least_level and is_inv_twist(v)])
    pi_equals_K = (Pi_set == K)
    pi_inv_equals_K_union = (Pi_inv_set == K_union)

    # 7. Exhaustive check of 14 natural unit-invariant rules on all 266 lines
    act_line = {canon_line(Fraction(k, 5), Fraction(2 * k, 5)) for k in (1, 2, 3, 4)}
    carriers = {canon_line(Fraction(2, 5), Fraction(1, 10)), canon_line(Fraction(2, 5), Fraction(1, 2))}

    def is_unit_closed(subset):
        s = set(subset)
        for v in s:
            N = line_order(v)
            for u in range(1, N):
                if math.gcd(u, N) == 1:
                    if canon_line(u * v[0], u * v[1]) not in s:
                        return False
        return True

    def has_a_order_5(v):
        return v[0].denominator == 5

    def has_b_order_2_or_10(v):
        return v[1].denominator in (2, 10)

    def has_5part_on_act(v):
        return p_part(v, 5) in act_line

    def has_5part_nonzero(v):
        return p_part(v, 5) != (Fraction(0, 1), Fraction(0, 1))

    def has_2part_nonzero(v):
        return p_part(v, 2) != (Fraction(0, 1), Fraction(0, 1))

    def has_2part_0_half(v):
        return p_part(v, 2) == canon_line(Fraction(0, 1), Fraction(1, 2))

    ui_rules = {
        "U01_ord10": [v for v in all_lines if line_order(v) == 10],
        "U02_5div": [v for v in all_lines if line_order(v) % 5 == 0],
        "U03_ord10_inv_twist": Pi_inv_set,
        "U04_ord10_a_den5": [v for v in all_lines if line_order(v) == 10 and has_a_order_5(v)],
        "U05_ord10_b_even_den": [v for v in all_lines if line_order(v) == 10 and has_b_order_2_or_10(v)],
        "U06_ord10_2part_0half": [v for v in all_lines if line_order(v) == 10 and has_2part_0_half(v)],
        "U07_5part_act": [v for v in all_lines if has_5part_on_act(v)],
        "U08_ord10_5part_act": [v for v in all_lines if line_order(v) == 10 and has_5part_on_act(v)],
        "U09_ord10_5part_act_2part_0half": [v for v in all_lines if line_order(v) == 10 and has_5part_on_act(v) and has_2part_0_half(v)],
        "U10_ord10_not_act": [v for v in all_lines if line_order(v) == 10 and not has_5part_on_act(v)],
        "U11_5part_nz_2part_nz": [v for v in all_lines if has_5part_nonzero(v) and has_2part_nonzero(v)],
        "U12_ord10_inv_twist_2part_0half": [v for v in all_lines if line_order(v) == 10 and is_inv_twist(v) and has_2part_0_half(v)],
        "U13_inv_twist_all": [v for v in all_lines if is_inv_twist(v)],
        "U14_a_den5_all": [v for v in all_lines if has_a_order_5(v)],
    }
    ui_all_unit_closed = all(is_unit_closed(s) for s in ui_rules.values())
    ui_matching_K = [nm for nm, s in ui_rules.items() if set(s) == K_set]
    ui_min_carriers = min(len(s) for s in ui_rules.values() if carriers.issubset(set(s)))
    k_is_unit_closed = is_unit_closed(K)

    # Planted controls
    pf1_ord5_misses = (len([v for v in K if line_order(v) == 5]) == 0)
    pf2_unit3_escapes = (canon_line(3 * Fraction(2, 5), 3 * Fraction(1, 10)) not in K_set)
    pf_caught = int(pf1_ord5_misses) + int(pf2_unit3_escapes)

    ok = (
        len(all_lines) == 266
        and by_order[10] == 36
        and len(K) == 5
        and k_is_single_cusp
        and kp_is_single_cusp
        and unit_closure_is_10
        and unit3_maps_K_to_Kp
        and (not k_is_unit_closed)
        and least_level == 10
        and pi_equals_K
        and pi_inv_equals_K_union
        and ui_all_unit_closed
        and len(ui_matching_K) == 0
        and ui_min_carriers == 10
        and pf_caught == 2
    )
    return {
        "ok": ok,
        "lines": len(all_lines),
        "ord10": by_order[10],
        "K": len(K),
        "cusp": k_is_single_cusp,
        "cusp_p": kp_is_single_cusp,
        "uclos": len(unit_closure_K),
        "u3_swap": unit3_maps_K_to_Kp,
        "level": least_level,
        "Pi_K": pi_equals_K,
        "Pi_inv": len(Pi_inv_set),
        "ui_tested": len(ui_rules),
        "ui_hit": len(ui_matching_K),
        "ui_min_car": ui_min_carriers,
        "pf_caught": pf_caught,
    }


def count_ast_floats(path: pathlib.Path) -> int:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return sum(
        1 for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex))
    )


def run_control():
    """Failing control: wrong level N=5 misses K and unit u=3 escapes K; exits 1 with 0 stderr."""
    K = {canon_line(Fraction(2, 5), Fraction(k, 10)) for k in (1, 3, 5, 7, 9)}
    k_at_n5 = [v for v in K if line_order(v) == 5]
    u3_img = canon_line(3 * Fraction(2, 5), 3 * Fraction(1, 10))
    ok_planted = (len(k_at_n5) == 5) and (u3_img in K)
    print(
        "CONTROL_FAIL: wrong_level_N5_hits=%d u3_in_K=%s ok=%s"
        % (len(k_at_n5), u3_img in K, ok_planted)
    )
    return 0 if ok_planted else 1


def main():
    if "--control" in sys.argv[1:]:
        sys.exit(run_control())
    ast_floats = count_ast_floats(pathlib.Path(__file__).resolve())
    v1 = run_v1()
    all_ok = bool(v1["ok"] and ast_floats == 0)
    print(
        "DECISIVE: V1_SM_R384 ok=%s lines=%d ord10=%d K=%d cusp=%s cusp_p=%s uclos=%d u3_swap=%s "
        "level=%d Pi_K=%s Pi_inv=%d ui_tested=%d ui_hit=%d ui_min_car=%d PF=%d/2 floats=%d"
        % (
            all_ok, v1["lines"], v1["ord10"], v1["K"], v1["cusp"], v1["cusp_p"],
            v1["uclos"], v1["u3_swap"], v1["level"], v1["Pi_K"], v1["Pi_inv"],
            v1["ui_tested"], v1["ui_hit"], v1["ui_min_car"], v1["pf_caught"], ast_floats,
        )
    )
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
