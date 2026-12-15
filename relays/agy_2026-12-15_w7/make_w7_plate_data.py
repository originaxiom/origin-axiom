#!/usr/bin/env python3
"""Generate M45 plate-data/1 JSON directly from relays/agy_2026-12-15_w7/w7_out.json.

0 of 19. Pure stdlib only; zero float/complex/BoolOp-bool/lambda; zero JSON floats.
"""

import ast
import json
import pathlib
import sys
from fractions import Fraction

OUT_DIR = pathlib.Path(__file__).resolve().parent
SCRIPT_PATH = pathlib.Path(__file__).resolve()


def check_ast_hygiene(path: pathlib.Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
            raise AssertionError("Float/complex cast forbidden")
        if isinstance(node, ast.BoolOp) and any(
            isinstance(val, ast.Constant) and isinstance(val.value, bool) for val in node.values
        ):
            raise AssertionError("BoolOp bool constant forbidden")
        if isinstance(node, ast.Lambda):
            raise AssertionError("Lambda forbidden")


def check_no_json_floats(obj) -> None:
    if isinstance(obj, float):
        raise AssertionError("JSON float forbidden")
    if isinstance(obj, dict):
        for val in obj.values():
            check_no_json_floats(val)
    elif isinstance(obj, list):
        for val in obj:
            check_no_json_floats(val)


def main() -> int:
    check_ast_hygiene(SCRIPT_PATH)
    w7 = json.loads((OUT_DIR / "w7_out.json").read_text(encoding="utf-8"))
    rad_rows = w7["D1_unified_warped_einstein"]["radiation_profile_crad3"]
    zbf_rows = w7["D3_q0225_topological_partition"]["z_bf_profile_plus_S_n_neg12_to_12"]

    milne_pts = [[row["t"], row["a_sq_milne"]] for row in rad_rows]
    rad_pts = [[row["t"], row["a_sq_rad"]] for row in rad_rows]
    rho_pts = []
    kret_pts = []
    for row in rad_rows:
        rho_f = Fraction(row["rho_num"], row["rho_den"]) * 1000000
        kret_f = Fraction(row["kret_num"], row["kret_den"]) * 1000000
        rho_pts.append([row["t"], (rho_f.numerator + rho_f.denominator // 2) // rho_f.denominator])
        kret_pts.append([row["t"], (kret_f.numerator + kret_f.denominator // 2) // kret_f.denominator])

    zbf_pts = [[row["n"], row["hom_count"]] for row in zbf_rows]

    plate = {
        "format": "plate-data/1",
        "x": {"label": "proper time integer t (C_rad = 3) or gluing index n"},
        "y": {"label": "exact squared scale factor a(t)^2 / scaled invariant / 3*Z_BF"},
        "series": [
            {"name": "vacuum Milne squared scale factor a(t)^2 = t^2", "points": milne_pts},
            {"name": "backreacted radiation a(t)^2 = t(t + 2) at C_rad = 3", "points": rad_pts},
            {"name": "radiation density rho(t) * 10^6 at C_rad = 3", "points": rho_pts},
            {"name": "radiation Kretschmann K(t) * 10^6 at C_rad = 3", "points": kret_pts},
            {"name": "Q0225 topological partition 3*Z_BF(+S^n) for -12 <= n <= 12", "points": zbf_pts},
        ],
        "source": {
            "seat": "agy",
            "script": "relays/agy_2026-12-15_w7/w7_dimension_action_producer.py",
            "report": "relays/AGY_W7_2026-12-15_FINDINGS.md",
        },
        "note": "Step 7 Dimension Gate: radiation backreaction drives singular Milne expansion (K = 24/(t(t+2))^4, zero equilibrium), while Q0225 Z_BF(+S^n) separates 3|n topologically with zero metric scale or signature dependence",
    }
    check_no_json_floats(plate)
    out_path = OUT_DIR / "w7_dimension_gate_profiles.plate_data.json"
    out_path.write_text(json.dumps(plate, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"WROTE {out_path.name} ({len(plate['series'])} series, 0 JSON floats)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
