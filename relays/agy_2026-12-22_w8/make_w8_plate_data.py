#!/usr/bin/env python3
"""Generate M45 plate-data/1 JSON for AGY-W8 (B2031 F(tau) - 4 A(tau) Closed-Form Convergence).

Strictly conforms to origin/main:docs/figures/README.md (plate-data/1):
  - Required keys only: format, x, y, series, source (+ optional note).
  - Finite numbers only, at most 6 series, no colour/style/title.
"""

import json
import math
import pathlib

DIR = pathlib.Path(__file__).resolve().parent
PROD_JSON = DIR / "w8_b2031_closed_form_results.json"
PLATE_OUT = DIR / "w8_b2031_closed_form_convergence.plate_data.json"

SCRIPT_PATH = "relays/agy_2026-12-22_w8/make_w8_plate_data.py"
REPORT_PATH = "relays/AGY_W8_2026-12-22_FINDINGS.md"


def main():
    prod = json.loads(PROD_JSON.read_text(encoding="utf-8"))
    # Select the canonical height sweep tx = "0.13", L2 = "2.2505", ty in {6, 8, 10, 12}
    sweep = [r for r in prod["cusp_verification_cases"] if r["tx"] == "0.13" and r["L2"] == "2.2505"]
    sweep.sort(key=lambda r: r["ty"])

    def neg_log10(v):
        return round(-math.log10(v), 6)

    plate = {
        "format": "plate-data/1",
        "x": {"label": "cusp height Im(tau) at Re(tau) = 0.13, L_2 = 2.2505"},
        "y": {"label": "-log10(relative residual vs closed-form formula)"},
        "series": [
            {
                "name": "channel k (|q|^{1/5} Kahler cross-term, a = 1, 4)",
                "points": [[r["ty"], neg_log10(r["rel_err_k"])] for r in sweep],
            },
            {
                "name": "channel 1 on a = 0 row (sqrt(y) q^{1/4} F_u pole)",
                "points": [[r["ty"], neg_log10(r["rel_err_1_a0"])] for r in sweep],
            },
            {
                "name": "channel i on a = 0 row (sqrt(y) q^{1/4} F_u pole)",
                "points": [[r["ty"], neg_log10(r["rel_err_i_a0"])] for r in sweep],
            },
            {
                "name": "channel 1 on a != 0 rows (q^{1/4} hol + Kahler)",
                "points": [[r["ty"], neg_log10(r["rel_err_1_nz"])] for r in sweep],
            },
            {
                "name": "channel i on a != 0 rows (q^{1/4} hol + Kahler)",
                "points": [[r["ty"], neg_log10(r["rel_err_i_nz"])] for r in sweep],
            },
        ],
        "source": {
            "seat": "agy",
            "script": SCRIPT_PATH,
            "report": REPORT_PATH,
        },
        "note": "Exponential convergence (-log10 relative error) of all closed-form channel laws for B2031 F(tau) - 4 A(tau) across cusp height y = 6..12 (reaching 6.6 digits on j, k and 13 to 15.9 digits on 1, i at y = 12).",
    }

    PLATE_OUT.write_text(json.dumps(plate, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"Wrote {PLATE_OUT.name}")


if __name__ == "__main__":
    main()
