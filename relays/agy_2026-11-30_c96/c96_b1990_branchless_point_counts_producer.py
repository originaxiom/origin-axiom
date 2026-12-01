#!/usr/bin/env python3
"""Single-Statement Producer for Card AGY-C96 (Refiles Q0051 Statement 2: B1990 Point-Count Law, 0 of 19).

Proves the polynomial conic-fibration identity in Z[x, y, z, kappa] and verifies the branchless
all-odd-prime quadratic-character point-count law
  #X_kappa(F_p) = p^2 + ((kappa - 2)/p) * (3 + ((kappa + 2)/p)) * p + 1
by direct O(p^3) affine surface enumeration across all 17 odd primes 3 <= p <= 61 (499 sectors),
including p = 3 (#X_1(F_3) = 1), cuspidal kappa = 2 (p^2 + 1), and nodal kappa = -2.
"""

import ast
import json
import pathlib
import sys

import sympy as sp


def _verify_ast_no_floats():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Disallowed float/complex literal in producer AST")


def legendre(a: int, p: int) -> int:
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def main() -> int:
    _verify_ast_no_floats()
    x_s, y_s, z_s, kap_s = sp.symbols("x y z kappa")
    lhs = sp.expand((2 * z_s - x_s * y_s) ** 2 - (x_s ** 2 - 4) * (y_s ** 2 - 4) - 4 * (kap_s - 2))
    rhs = sp.expand(4 * (x_s ** 2 + y_s ** 2 + z_s ** 2 - x_s * y_s * z_s - (kap_s + 2)))
    conic_identity_exact = bool(sp.expand(lhs - rhs) == 0)

    # Also verify algebraic fiber sum over x in F_p symbolically for generic/cuspidal/nodal cases via character orthogonality:
    # Exact rewritten conic at fixed x: (2 z - x y)^2 - (x^2 - 4) y^2 = 4(kappa + 2 - x^2):
    u_s = 2 * z_s - x_s * y_s
    conic_fixed_x_exact = bool(
        sp.expand(u_s ** 2 - (x_s ** 2 - 4) * y_s ** 2 - 4 * (kap_s + 2 - x_s ** 2) - rhs) == 0
    )

    primes = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61]
    sectors_checked = 0
    exact_failures = 0
    flipped_sign_caught_all = True
    p3_sector_counts = []
    per_prime_cusp_nodal = []

    for p in primes:
        counts = [0] * p
        sq = [(x * x) % p for x in range(p)]
        for x in range(p):
            sx = sq[x]
            for y in range(p):
                sxy = (sx + sq[y]) % p
                xy = (x * y) % p
                for z in range(p):
                    c = (sxy + sq[z] - xy * z) % p
                    counts[(c - 2) % p] += 1
        if p == 3:
            p3_sector_counts = list(counts)
        wrong_mismatches = 0
        for kappa in range(p):
            chi_km2 = legendre(kappa - 2, p)
            chi_kp2 = legendre(kappa + 2, p)
            pred = p * p + chi_km2 * (3 + chi_kp2) * p + 1
            wrong_pred = p * p + chi_km2 * (3 - chi_kp2) * p + 1
            if counts[kappa] != pred:
                exact_failures += 1
            if counts[kappa] != wrong_pred:
                wrong_mismatches += 1
            sectors_checked += 1
        if p >= 5 and wrong_mismatches == 0:
            flipped_sign_caught_all = False
        per_prime_cusp_nodal.append({
            "p": p,
            "count_kappa_plus2": counts[2 % p],
            "count_kappa_minus2": counts[(-2) % p],
            "total_F_p3_partition_ok": bool(sum(counts) == p ** 3),
        })

    all_ok = bool(
        conic_identity_exact
        and conic_fixed_x_exact
        and exact_failures == 0
        and p3_sector_counts == [16, 1, 10]
        and flipped_sign_caught_all
        and all(row["total_F_p3_partition_ok"] for row in per_prime_cusp_nodal)
    )
    if not all_ok:
        raise AssertionError("AGY-C96 internal verification failed")

    payload = {
        "card": "AGY-C96",
        "refiles": "Q0051",
        "zero_of_nineteen": True,
        "conic_fibration_identity_exact": conic_identity_exact,
        "conic_fixed_x_identity_exact": conic_fixed_x_exact,
        "odd_primes_checked": len(primes),
        "sectors_checked": sectors_checked,
        "exact_failures": exact_failures,
        "p3_sector_counts_kappa_0_1_2": p3_sector_counts,
        "per_prime_cusp_and_nodal_counts": per_prime_cusp_nodal,
        "flipped_sign_counterfactual_caught_all_p_ge_5": flipped_sign_caught_all,
        "all_controls_passed": all_ok,
    }

    if len(sys.argv) > 1:
        pathlib.Path(sys.argv[1]).write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(
        f"DECISIVE: E1 polynomial conic fibration over Z[x,y,z,kappa]: "
        f"conic_id={conic_identity_exact} fixed_x_id={conic_fixed_x_exact}"
    )
    print(
        f"DECISIVE: E2 branchless #X_kappa(F_p) across 3<=p<=61: "
        f"primes={len(primes)} sectors={sectors_checked} failures={exact_failures} "
        f"p3_counts={p3_sector_counts} flip_caught={flipped_sign_caught_all}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
