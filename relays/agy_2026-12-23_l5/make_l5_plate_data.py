#!/usr/bin/env python3
"""Generate M45 plate-data/1 JSON for AGY-L5 (1,008 strictly level-8 SL(2, Z[w]/(8)) x 2T bundles).

Strictly conforms to origin/main:docs/figures/README.md (plate-data/1):
  - Required keys only: format, x, y, series, source (+ optional note).
  - Finite numbers only, at most 6 series, no colour/style/title.
  - Pure mathematical vocabulary only (Guardrail 9).
"""
import json
import math
import pathlib

DIR = pathlib.Path(__file__).resolve().parent
PROD_JSON = DIR / "l5_level8_dirac_results.json"
PLATE_OUT = DIR / "l5_level8_sv_min.plate_data.json"

SCRIPT_PATH = "relays/agy_2026-12-23_l5/make_l5_plate_data.py"
REPORT_PATH = "relays/AGY_L5_2026-12-23_FINDINGS.md"


def neg_log10(v):
    return round(-math.log10(max(float(v), 1e-16)), 6)


def main():
    prod = json.loads(PROD_JSON.read_text(encoding="utf-8"))
    all_b = prod["all_1078_bundles_stage1"]
    l8p = [b for b in all_b if b["level"] == 8 and b["sector"] == "PSL"]
    l8s = [b for b in all_b if b["level"] == 8 and b["sector"] == "SL_spin"]
    assert len(l8p) == 504 and len(l8s) == 504

    idx_l8p = {b["bundle_id"]: i + 1 for i, b in enumerate(l8p)}
    idx_l8s = {b["bundle_id"]: i + 1 for i, b in enumerate(l8s)}

    series = [
        {
            "name": "Block A strictly level-8 PSL (504 bundles) Stage 1 sv_1 (Y = 0.74)",
            "points": [[i + 1, neg_log10(b["s1_sv1"])] for i, b in enumerate(l8p)],
        },
        {
            "name": "Block B strictly level-8 SL_spin (504 bundles) Stage 1 sv_1 (Y = 0.74)",
            "points": [[i + 1, neg_log10(b["s1_sv1"])] for i, b in enumerate(l8s)],
        },
    ]

    hits_l8 = prod["confirmed_level8_hits"]
    pts_s3_p = [[idx_l8p[h["bundle_id"]], neg_log10(h["stage3_Y070_sv"][0])] for h in hits_l8 if h["sector"] == "PSL"]
    pts_s3_s = [[idx_l8s[h["bundle_id"]], neg_log10(h["stage3_Y070_sv"][0])] for h in hits_l8 if h["sector"] == "SL_spin"]
    if pts_s3_p:
        series.append({"name": "Confirmed level-8 PSL hits Stage 3 sv_1 (Y = 0.70)", "points": pts_s3_p})
    if pts_s3_s:
        series.append({"name": "Confirmed level-8 SL_spin hits Stage 3 sv_1 (Y = 0.70)", "points": pts_s3_s})

    s = prod["summary"]
    diag = prod.get("low_lying_nonzero_eigenvalue_diagnostic") or {}
    lam_an = abs(float(diag.get("nonzero_eigenvalue_lam1", 0.054942)))
    note = (
        f"Complete 1,008-bundle strictly level-8 blind sweep of im(Gamma_m004 -> SL(2, Z[w]/(8))) x 2T on m004 "
        f"(504 PSL + 504 SL_spin; plus 70 level-4 SL_spin calibration bundles): "
        f"{s['block_a_l8p_hits']} PSL hit(s) ({s['block_a_l8p_modes']} mode(s)), "
        f"{s['block_b_l8s_hits']} SL_spin hit(s) ({s['block_b_l8s_modes']} mode(s)), "
        f"0 unresolved anomalies ({s['anomalies_count']} Stage-1 triggers resolved as m = 0 nonzero-eigenvalue cluster at |lambda_1| = {lam_an:.5f}); "
        f"non-triggering level-8 Stage-1 sv_1 floor = {s['level8_null_s1_sv1_min']:.4f}."
    )

    plate = {
        "format": "plate-data/1",
        "x": {"label": "strictly level-8 bundle index 1..504 per sector (72 irreps x 7 irreps of 2T, rank-sorted)"},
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
