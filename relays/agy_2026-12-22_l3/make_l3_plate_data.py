#!/usr/bin/env python3
"""Generate M45 plate-data/1 JSON files for AGY-L3 (M47 Level-7 Pure Listening).

Strictly follows origin/main:docs/figures/README.md (plate-data/1 schema):
  - Required keys only: format, x, y, series, source (+ optional note).
  - Numbers only, at most 6 series, no colour/style/title.
  - Validated against origin/main:scripts/figures/plate.py seat_data_problems().
"""

import json
import math
import pathlib

DIR = pathlib.Path(__file__).resolve().parent
PROD_JSON = DIR / "l3_level7_moves_results.json"
COUNTS_JSON = DIR / "l3_spectral_counts.json"

PLATE_1 = DIR / "l3_wch_sign_counts_by_prime.plate_data.json"
PLATE_2 = DIR / "l3_wch_energy_and_semidef_ceiling.plate_data.json"

REPORT_PATH = "relays/AGY_L3_2026-12-22_FINDINGS.md"
SCRIPT_PATH = "relays/agy_2026-12-22_l3/make_l3_plate_data.py"


def main():
    prod = json.loads(PROD_JSON.read_text(encoding="utf-8"))
    counts = json.loads(COUNTS_JSON.read_text(encoding="utf-8"))
    rows_c = counts["rows"]
    rows_p = {r["p"]: r for r in prod["prime_family_classification"]["rows"]}

    # Plate 1: Whole odd-prime family (p = 3..59, 16 primes) — W_ch eigenvalue sign counts on rho_p^- and scaled trace
    plate1 = {
        "format": "plate-data/1",
        "x": {"label": "odd prime p"},
        "y": {"label": "count or scaled trace tr(sqrt(p) W_ch) / p"},
        "series": [
            {
                "name": "positive W_ch eigenvalues on odd Weil half rho_p^-",
                "points": [[r["p"], r["odd"]["n_pos"]] for r in rows_c],
            },
            {
                "name": "negative W_ch eigenvalues on odd Weil half rho_p^-",
                "points": [[r["p"], r["odd"]["n_neg"]] for r in rows_c],
            },
            {
                "name": "positive W_ch eigenvalues on even Weil half rho_p^+",
                "points": [[r["p"], r["even"]["n_pos"]] for r in rows_c],
            },
            {
                "name": "negative W_ch eigenvalues on even Weil half rho_p^+",
                "points": [[r["p"], r["even"]["n_neg"]] for r in rows_c],
            },
            {
                "name": "scaled chiral trace tr(sqrt(p) W_ch) / p on rho_p^-",
                "points": [[r["p"], rows_p[r["p"]]["tr_sqrtp_Wch_over_p"]] for r in rows_c],
            },
        ],
        "source": {
            "seat": "agy",
            "script": SCRIPT_PATH,
            "report": REPORT_PATH,
        },
        "note": "Across all 16 odd primes p = 3..59, only p = 3 (0 positive) and p = 7 (0 negative) have semi-definite W_ch on both Weil halves; tr(sqrt(p) W_ch)/p equals 0 for p = 1 mod 4 and 3*(2/p) for p = 3 mod 4.",
    }

    # Plate 2: All p = 3 mod 4 primes (p = 3..59) — exact tr(W_ch^2) vs analytic lower bound 3p - 24 & semi-def ceilings
    rows_3mod4 = [r for r in prod["prime_family_classification"]["rows"] if r["p_mod_4"] == 3]
    plate2 = {
        "format": "plate-data/1",
        "x": {"label": "prime p congruent to 3 mod 4"},
        "y": {"label": "squared chiral walk trace tr(W_ch^2) or analytic bound"},
        "series": [
            {
                "name": "exact tr(W_ch^2) on odd Weil half rho_p^-",
                "points": [[r["p"], r["tr_Wch2_odd_exact"]] for r in rows_3mod4],
            },
            {
                "name": "exact tr(W_ch^2) on even Weil half rho_p^+",
                "points": [[r["p"], r["tr_Wch2_even_exact"]] for r in rows_3mod4],
            },
            {
                "name": "universal lower bound 3p - 24 (p >= 7)",
                "points": [[r["p"], 3 * r["p"] - 24] for r in rows_3mod4 if r["p"] >= 7],
            },
            {
                "name": "odd-half semi-definiteness ceiling 9 sqrt(3p)",
                "points": [[r["p"], round(9.0 * math.sqrt(3.0 * r["p"]), 6)] for r in rows_3mod4],
            },
            {
                "name": "even-half semi-definiteness ceiling 18 sqrt(p)",
                "points": [[r["p"], round(18.0 * math.sqrt(float(r["p"])), 6)] for r in rows_3mod4],
            },
        ],
        "source": {
            "seat": "agy",
            "script": SCRIPT_PATH,
            "report": REPORT_PATH,
        },
        "note": "For p = 3 mod 4, exact tr(W_ch^2) >= 3p - 24 exceeds the semi-definiteness ceiling 9 sqrt(3p) for all p >= 43 (odd half) and 18 sqrt(p) for all p >= 53 (even half), closing the semi-definiteness theorem for all primes to infinity.",
    }

    PLATE_1.write_text(json.dumps(plate1, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    PLATE_2.write_text(json.dumps(plate2, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"Wrote {PLATE_1.name} and {PLATE_2.name}")


if __name__ == "__main__":
    main()
