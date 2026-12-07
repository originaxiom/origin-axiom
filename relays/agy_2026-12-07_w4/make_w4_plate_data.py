#!/usr/bin/env python3
"""Generate M45 plate-data/1 JSON file directly from relays/agy_2026-12-07_w4/w4_out.json.

0 of 19. Pure stdlib only; zero float/complex literals; zero JSON floats.
"""

import json
import pathlib
import sys

DIR = pathlib.Path(__file__).resolve().parent
W4_OUT_PATH = DIR / "w4_out.json"


def build_plates(data: dict) -> list:
    shells = data["S1_Q0008_Q0205_joined_cusp_charge"]["lowest_10_joined_shells"]

    def x_of(s: dict) -> int:
        # nu_squared_rational = [num, 400]; exact integer 400 * nu^2:
        num, den = s["nu_squared_rational"]
        assert den == 400
        return num

    p1 = {
        "format": "plate-data/1",
        "x": {"label": "400 * nu^2 across lowest 10 Q0008 cusp shells"},
        "y": {"label": "shell multiplicity / charge trace"},
        "series": [
            {"name": "total shell degeneracy d", "points": [[x_of(s), s["total_degeneracy"]] for s in shells]},
            {"name": "q = +1 eigenspace dim", "points": [[x_of(s), s["q_plus1_count"]] for s in shells]},
            {"name": "q = -1 eigenspace dim", "points": [[x_of(s), s["q_minus1_count"]] for s in shells]},
            {"name": "compressed T_3 rank", "points": [[x_of(s), s["compressed_T3_rank"]] for s in shells]},
            {"name": "Kramers density Tr(rho T_3)", "points": [[x_of(s), s["kramers_density_Tr_rho_T3"]] for s in shells]},
        ],
        "source": {
            "seat": "agy",
            "script": "relays/agy_2026-12-07_w4/w4_spectral_mirror_probe.py",
            "report": "relays/AGY_W4_2026-12-07_FINDINGS.md",
        },
        "note": "Exact (+1, -1) doublet split, full rank of compressed T_3, and vanishing Kramers density trace across lowest 10 cusp shells",
    }

    return [("w4_q0008_joined_cusp_shells.plate_data.json", p1)]


def main() -> int:
    data = json.loads(W4_OUT_PATH.read_text(encoding="utf-8"))
    for fname, obj in build_plates(data):
        raw = json.dumps(obj, indent=2, sort_keys=True) + "\n"
        (DIR / fname).write_text(raw, encoding="utf-8")
        print(f"WROTE {fname} ({len(obj['series'])} series)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
