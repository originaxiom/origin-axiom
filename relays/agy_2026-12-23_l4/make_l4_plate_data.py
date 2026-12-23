#!/usr/bin/env python3
"""Generate M45 plate-data/1 JSON for AGY-L4 (42 Flat Bundles G_160 5D x 2T on m004).

Strictly conforms to origin/main:docs/figures/README.md (plate-data/1):
  - Required keys only: format, x, y, series, source (+ optional note).
  - Finite numbers only, at most 6 series, no colour/style/title.
"""
import json
import math
import pathlib

DIR = pathlib.Path(__file__).resolve().parent
PROD_JSON = DIR / "l4_g160_2t_dirac_results.json"
PLATE_OUT = DIR / "l4_42bundles_sv_min.plate_data.json"

SCRIPT_PATH = "relays/agy_2026-12-23_l4/make_l4_plate_data.py"
REPORT_PATH = "relays/AGY_L4_2026-12-23_FINDINGS.md"


def main():
    prod = json.loads(PROD_JSON.read_text(encoding="utf-8"))
    bundles = sorted(prod["bundles"], key=lambda b: b["index"])
    assert len(bundles) == 42

    def neg_log10(v):
        return round(-math.log10(v), 6)

    plate = {
        "format": "plate-data/1",
        "x": {"label": "bundle index 1..42 in canonical EXPECTATIONS_AGY_L4 order (6 x 7 = G_160 5D x 2T)"},
        "y": {"label": "-log10(smallest singular values of lambda = 0 Dirac collocation)"},
        "series": [
            {
                "name": "Stage 1 sv_1 (Y = 0.74, cut = 13/12/11)",
                "points": [[b["index"], neg_log10(b["stage1"]["sv"][0])] for b in bundles],
            },
            {
                "name": "Stage 2 sv_1 (Y = 0.70, cut = 15/14/13)",
                "points": [[b["index"], neg_log10(b["stage2"]["sv"][0])] for b in bundles],
            },
            {
                "name": "Stage 2 sv_2 (Y = 0.70, cut = 15/14/13)",
                "points": [[b["index"], neg_log10(b["stage2"]["sv"][1])] for b in bundles],
            },
        ],
        "source": {
            "seat": "agy",
            "script": SCRIPT_PATH,
            "report": REPORT_PATH,
        },
        "note": "Full 42-bundle blind sweep of G_160 5D x 2T on m004: 40 bundles remain bounded away from zero (sv_1 >= 0.390 at Stage 2), while bundle #7 (5A+ x 3, rank 15) exhibits a degenerate zero-mode pair (sv_1 = sv_2 = 1.18e-5 at Stage 2, 5.77e-7 at Stage 3) and bundle #11 (5A- x 2, rank 10) exhibits a single zero mode (sv_1 = 4.41e-6, sv_2 = 0.560 at Stage 2; 1.12e-7 at Stage 3).",
    }

    PLATE_OUT.write_text(json.dumps(plate, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"Wrote {PLATE_OUT.name}")


if __name__ == "__main__":
    main()
