#!/usr/bin/env python3
"""Generate M45 plate-data/1 JSON directly from relays/agy_2026-12-15_w6/w6_out.json.

0 of 19. Pure stdlib only; zero float/complex literals; zero JSON floats.
"""

import json
import pathlib
import sys

DIR = pathlib.Path(__file__).resolve().parent
W6_OUT = DIR / "w6_out.json"


def main() -> int:
    data = json.loads(W6_OUT.read_text(encoding="utf-8"))
    lad = data["symmetry_ladder"]
    p1 = {
        "format": "plate-data/1",
        "x": {"label": "cumulative symmetry stage index (0=raw .. 5=full Aut_joint)"},
        "y": {"label": "exact count (orbits / automorphism order)"},
        "series": [
            {"name": "surviving equivalence classes |Omega / Aut|", "points": [[i, r["orbit_count"]] for i, r in enumerate(lad)]},
            {"name": "joint automorphism group order |Aut|", "points": [[i, r["group_order"]] for i, r in enumerate(lad)]},
        ],
        "source": {
            "seat": "agy",
            "script": "relays/agy_2026-12-15_w6/w6_irreducible_bits_producer.py",
            "report": "relays/AGY_W6_2026-12-15_FINDINGS.md",
        },
        "note": "Exact reduction of 1,152 joint discrete switch states to 192 (L-anchored Regime II) and 24 (full Aut_joint Regime I, |Aut|=480)",
    }
    out_path = DIR / "w6_irreducible_bit_lattice.plate_data.json"
    out_path.write_text(json.dumps(p1, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"WROTE {out_path.name} ({len(p1['series'])} series)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
