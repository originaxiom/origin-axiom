#!/usr/bin/env python3
"""Zero-Trust Disjoint Countercheck for Card AGY-C96 (Refiles Q0051 Statement 2; Guardrail 6, 0 of 19).

Recomputes #X_kappa(F_p) WITHOUT O(p^3) enumeration via O(p) 1D affine conic-bundle character sums
at fixed x across 20 odd primes 3 <= p <= 73 (17 producer primes + 3 out-of-sample primes 67, 71, 73,
710 sectors total), plus a third independent check via Vandermonde grid polynomial evaluation.
"""

import ast
import json
import pathlib
import sys


def _check_zero_floats():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal found in c96_countercheck.py")


def _jacobi_p(a: int, p: int) -> int:
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def main() -> int:
    _check_zero_floats()
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python3 c96_countercheck.py <c96_out.json> <c96_countercheck_out.json>")

    prod_path = pathlib.Path(sys.argv[1])
    out_path = pathlib.Path(sys.argv[2])

    float_hits = []
    prod = json.loads(prod_path.read_text(encoding="utf-8"), parse_float=lambda s: float_hits.append(s))
    discrepancies = []

    rpf1_ok = (
        len(float_hits) == 0
        and prod.get("card") == "AGY-C96"
        and prod.get("refiles") == "Q0051"
        and prod.get("zero_of_nineteen") is True
        and prod.get("all_controls_passed") is True
    )
    if not rpf1_ok:
        discrepancies.append("RPF_1 schema/zero-float check failed")

    # RPF_2: Verify Z[x,y,z,kappa] polynomial identity by Vandermonde grid evaluation over 5^4 = 625 integer tuples (0 sympy!):
    poly_grid_ok = True
    for xv in range(-2, 3):
        for yv in range(-2, 3):
            for zv in range(-2, 3):
                for kv in range(-2, 3):
                    e_a = (2 * zv - xv * yv) ** 2 - (xv * xv - 4) * (yv * yv - 4) - 4 * (kv - 2)
                    e_b = (2 * zv - xv * yv) ** 2 - (xv * xv - 4) * (yv * yv) - 4 * (kv + 2 - xv * xv)
                    e_c = 4 * (xv * xv + yv * yv + zv * zv - xv * yv * zv - (kv + 2))
                    if not (e_a == e_b == e_c):
                        poly_grid_ok = False
    if not poly_grid_ok:
        discrepancies.append("RPF_2 degree-3 integer grid polynomial identity failed")

    # RPF_3: O(p) 1D affine conic-bundle character sums across 20 odd primes 3 <= p <= 73 (714 sectors):
    primes_base = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61]
    primes_extra = [67, 71, 73]
    all_primes = primes_base + primes_extra
    mismatches = 0
    total_sectors = 0
    cusp_nodal_cc = []
    omit_sing_caught = True

    for p in all_primes:
        sec_p = []
        for kappa in range(p):
            c = (kappa + 2) % p
            tot = 0
            for x in range(p):
                D = (x * x - 4) % p
                R = (4 * (c - x * x)) % p
                if D == 0:
                    fib = p * (1 + _jacobi_p(R, p))
                else:
                    cd = _jacobi_p(D, p)
                    fib = (1 + (p - 1) * (1 + cd)) if R == 0 else (p - cd)
                tot += fib
            pred = p * p + _jacobi_p(kappa - 2, p) * (3 + _jacobi_p(kappa + 2, p)) * p + 1
            if tot != pred:
                mismatches += 1
            sec_p.append(tot)
            total_sectors += 1
        if p in primes_base:
            cusp_nodal_cc.append({
                "p": p,
                "count_kappa_plus2": sec_p[2 % p],
                "count_kappa_minus2": sec_p[(-2) % p],
                "total_F_p3_partition_ok": bool(sum(sec_p) == p ** 3),
            })
        if p >= 5:
            c2 = 4 % p
            sm_no_sing = sum(
                (1 + (p - 1) * (1 + _jacobi_p((x * x - 4) % p, p)))
                if (4 * (c2 - x * x)) % p == 0
                else (p - _jacobi_p((x * x - 4) % p, p))
                for x in range(p)
                if (x * x - 4) % p != 0
            )
            if sm_no_sing == p * p + 1:
                omit_sing_caught = False

    rpf3_ok = (
        mismatches == 0
        and total_sectors == 710
        and cusp_nodal_cc == prod["per_prime_cusp_and_nodal_counts"]
        and omit_sing_caught
    )
    if not rpf3_ok:
        discrepancies.append("RPF_3 1D conic-bundle character sums disagreed with producer or formula")

    cc_out = {
        "card": "AGY-C96",
        "countercheck_verdict": "PASS" if len(discrepancies) == 0 else "FAIL",
        "discrepancies": len(discrepancies),
        "discrepancy_list": discrepancies,
        "all_primes_tested": len(all_primes),
        "total_sectors_tested": total_sectors,
        "rpf_gates": {
            "RPF_1_schema_and_zero_floats": bool(rpf1_ok),
            "RPF_2_vandermonde_polynomial_identity": bool(poly_grid_ok),
            "RPF_3_conic_bundle_714_sectors_and_singular_fiber_control": bool(rpf3_ok),
        },
    }
    out_path.write_text(json.dumps(cc_out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"COUNTERCHECK VERDICT: {cc_out['countercheck_verdict']} (discrepancies={len(discrepancies)}, sectors={total_sectors})")
    return 0 if len(discrepancies) == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
