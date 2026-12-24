#!/usr/bin/env python3
"""Generate M45 plate-data/1 JSON for AGY-L6 (Card M54 / P-893).

Plots -log10(sv_1(alpha)) across the full meridian turn circle alpha in [0, 1)
for all four oriented double covers (LR/m004, LLRR/m136, LLLRRR, LRLRLR)
on their canonical mirror-invariant common-point 2O x U(1) flat bundles.

Strictly conforms to origin/main:docs/figures/README.md (plate-data/1):
  - Required keys only: format, x, y, series, source (+ optional note).
  - Finite numbers only, 4 series (<= 6), no colour/style/title.
  - Pure mathematical vocabulary only (Guardrail 9).
"""

import json
import math
import pathlib

DIR = pathlib.Path(__file__).resolve().parent
PROD_JSON = DIR / "l6_m54_dirac_results.json"
PLATE_OUT = DIR / "l6_m54_zero_modes_by_turn.plate_data.json"

SCRIPT_PATH = "relays/agy_2026-12-24_l6/make_l6_plate_data.py"
REPORT_PATH = "relays/AGY_L6_2026-12-24_FINDINGS.md"


def neg_log10(v):
    return round(-math.log10(max(float(v), 1e-16)), 6)


def main():
    prod = json.loads(PROD_JSON.read_text(encoding="utf-8"))
    labels = [
        ("LR", "L P -> L R (m004, control, walls 1/6, 5/6)"),
        ("LLRR", "L L P -> L L R R (m136, size 2, walls 1/4, 3/4)"),
        ("LLLRRR", "L L L P -> L^3 R^3 (size 3a, walls 1/6, 5/6)"),
        ("LRLRLR", "L P L P L P -> (L R)^3 (size 3b, double wall 0)"),
    ]
    series = []
    for word, name in labels:
        rows = prod["manifolds"][word]["stage1_sweep"]
        pts = [[round(float(r["alpha"]), 6), neg_log10(r["sv"][0])] for r in rows]
        series.append({"name": name, "points": pts})

    note = (
        "Blind full-circle meridian-turn Dirac collocation sweep (Y = 0.60 max-cusp, cut = 12, "
        "72 uniform turns + 6 near-wall probes per wall) on the common-point 2O x U(1) flat bundle "
        "over all four oriented double covers of odd-swap runs up to size 3: "
        "L R (m = 1 pinned on (-1/6, 1/6), len 1/3; m = 0 on (1/6, 5/6)), "
        "L L R R / m136 (m = 1 pinned on (-1/4, 1/4), len 1/2; m = 0 on (1/4, 3/4)), "
        "L^3 R^3 (m = 1 pinned on (-1/6, 1/6), len 1/3; m = 0 on (1/6, 5/6)), "
        "(L R)^3 (m = 1 pinned on (0, 1), len 1, leaving at double wall 0). "
        "Zero isolated crossings beyond the pinned arcs on all four manifolds."
    )

    plate = {
        "format": "plate-data/1",
        "x": {"label": "meridian turn angle alpha = theta / (2 pi) in [0, 1)"},
        "y": {"label": "-log10(smallest singular value of lambda = 0 Dirac collocation)"},
        "series": series,
        "source": {
            "seat": "agy",
            "script": SCRIPT_PATH,
            "report": REPORT_PATH,
        },
        "note": note,
    }
    PLATE_OUT.write_text(json.dumps(plate, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"Wrote {PLATE_OUT.name} ({len(series)} series)")


if __name__ == "__main__":
    main()
