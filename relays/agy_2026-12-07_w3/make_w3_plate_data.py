#!/usr/bin/env python3
"""Generate M45 plate-data/1 JSON files directly from relays/agy_2026-12-07_w3/w3_out.json.

0 of 19. Pure stdlib only; zero float/complex literals; zero JSON floats.
"""

import json
import pathlib
import sys

DIR = pathlib.Path(__file__).resolve().parent
W3_OUT_PATH = DIR / "w3_out.json"


def build_plates(data: dict) -> list:
    tower = data["tower_1_to_12_T_system_decomps"]
    pos = [r for r in tower if r["label"].startswith("+")]
    neg = [r for r in tower if r["label"].startswith("-")]

    def k_of(row: dict) -> int:
        return int(row["label"].split("^")[1])

    p1 = {
        "format": "plate-data/1",
        "x": {"label": "exponent k on (LR)^k"},
        "y": {"label": "Epi(pi_1(M_phi), G) decomposition"},
        "series": [
            {"name": "2I G-fiber epi on +(LR)^k", "points": [[k_of(r), r["2I_SL2_F5"]["g_fiber_epi"]] for r in pos]},
            {"name": "2I proper-sub epi on +(LR)^k", "points": [[k_of(r), r["2I_SL2_F5"]["proper_subgroup_fiber_epi"]] for r in pos]},
            {"name": "2O G-fiber epi on +(LR)^k", "points": [[k_of(r), r["2O_bin_oct"]["g_fiber_epi"]] for r in pos]},
            {"name": "2O proper-sub epi on +(LR)^k", "points": [[k_of(r), r["2O_bin_oct"]["proper_subgroup_fiber_epi"]] for r in pos]},
            {"name": "2T G-fiber epi on -(LR)^k", "points": [[k_of(r), r["2T_SL2_F3"]["g_fiber_epi"]] for r in neg]},
            {"name": "2T G-fiber epi on +(LR)^k", "points": [[k_of(r), r["2T_SL2_F3"]["g_fiber_epi"]] for r in pos]},
        ],
        "source": {
            "seat": "agy",
            "script": "relays/agy_2026-12-07_w3/w3_out_f2_family_map.py",
            "report": "relays/AGY_W3_2026-12-07_FINDINGS.md",
        },
        "note": "G-fiber vs proper-subgroup fiber epimorphisms for 2T, 2O, and 2I across k = 1..12; 2I has zero proper-subgroup leaks",
    }

    p2 = {
        "format": "plate-data/1",
        "x": {"label": "exponent k on (LR)^k"},
        "y": {"label": "fixed Inn(G)-orbits per T-system"},
        "series": [
            {"name": "2I T1 (ord 10, size 40) on +(LR)^k", "points": [[k_of(r), r["2I_SL2_F5"]["fixed_inn_orbits_by_T_system"][0]] for r in pos]},
            {"name": "2I T3 (ord 6, size 72) on +(LR)^k", "points": [[k_of(r), r["2I_SL2_F5"]["fixed_inn_orbits_by_T_system"][2]] for r in pos]},
            {"name": "2O unique T (size 36) on +(LR)^k", "points": [[k_of(r), r["2O_bin_oct"]["fixed_inn_orbits_by_T_system"][0]] for r in pos]},
            {"name": "2T unique T (size 32) on +(LR)^k", "points": [[k_of(r), r["2T_SL2_F3"]["fixed_inn_orbits_by_T_system"][0]] for r in pos]},
            {"name": "2T unique T (size 32) on -(LR)^k", "points": [[k_of(r), r["2T_SL2_F3"]["fixed_inn_orbits_by_T_system"][0]] for r in neg]},
        ],
        "source": {
            "seat": "agy",
            "script": "relays/agy_2026-12-07_w3/w3_out_f2_family_map.py",
            "report": "relays/AGY_W3_2026-12-07_FINDINGS.md",
        },
        "note": "Exact T-system orbit counts fixed by (LR)^k and -(LR)^k across k = 1..12 for 2T, 2O, and 2I",
    }

    return [
        ("w3_lr_tower_tsystems.plate_data.json", p1),
        ("w3_lr_tower_2i_tsystems.plate_data.json", p2),
    ]


def main() -> int:
    data = json.loads(W3_OUT_PATH.read_text(encoding="utf-8"))
    for fname, obj in build_plates(data):
        raw = json.dumps(obj, indent=2, sort_keys=True) + "\n"
        (DIR / fname).write_text(raw, encoding="utf-8")
        print(f"WROTE {fname} ({len(obj['series'])} series)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
