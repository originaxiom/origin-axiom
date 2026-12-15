#!/usr/bin/env python3
"""Generate M45 plate-data/1 JSON directly from relays/agy_2026-12-15_w5/w5_out.json.

0 of 19. Pure stdlib only; zero float/complex literals; zero JSON floats.
"""

import json
import pathlib
import sys

DIR = pathlib.Path(__file__).resolve().parent
W5_OUT = DIR / "w5_out.json"


def main() -> int:
    data = json.loads(W5_OUT.read_text(encoding="utf-8"))
    lv = data["M2_scale_ceiling"]["levels"]
    p1 = {
        "format": "plate-data/1",
        "x": {"label": "integer spectral parameter z in {6, 7, 8, 9, 10, 12}"},
        "y": {"label": "10^6 * kappa(Sigma_DN) condition ratio (ceiling 12,000,000)"},
        "series": [
            {"name": "O_27 W_6 Schur kappa*1e6", "points": [[r["z"], r["W6"]["kappa_scaled_1e6"]] for r in lv["O_27"]["z_sweep"]]},
            {"name": "O_81 W_6 Schur kappa*1e6", "points": [[r["z"], r["W6"]["kappa_scaled_1e6"]] for r in lv["O_81"]["z_sweep"]]},
            {"name": "Q_216 W_6 Schur kappa*1e6", "points": [[r["z"], r["W6"]["kappa_scaled_1e6"]] for r in lv["Q_216"]["z_sweep"]]},
            {"name": "Q_216 Y_1 Schur kappa*1e6", "points": [[r["z"], r["Y1"]["kappa_scaled_1e6"]] for r in lv["Q_216"]["z_sweep"]]},
            {"name": "Q_216 Y_1 skew/re*1e6", "points": [[r["z"], r["Y1"]["skew_over_re_scaled_1e6"]] for r in lv["Q_216"]["z_sweep"]]},
        ],
        "source": {
            "seat": "agy",
            "script": "relays/agy_2026-12-15_w5/w5_mirror_scale_producer.py",
            "report": "relays/AGY_W5_2026-12-15_FINDINGS.md",
        },
        "note": "Exact Fix(C) Dirichlet-to-Neumann Schur condition ratios stay bounded below 12 across O_27, O_81, and Q_216 for all tested integer z in {6, 7, 8, 9, 10, 12}",
    }
    out_path = DIR / "w5_schur_spectral_ceiling.plate_data.json"
    out_path.write_text(json.dumps(p1, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"WROTE {out_path.name} ({len(p1['series'])} series)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
