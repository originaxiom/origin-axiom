#!/usr/bin/env python3
"""Generate M45 plate-data/1 JSON files directly from committed relays/agy_2026-12-02_w2/w2_out.json.

0 of 19. Pure stdlib only; zero float/complex literals; zero JSON floats.
"""

import json
import pathlib
import sys

DIR = pathlib.Path(__file__).resolve().parent
W2_OUT_PATH = DIR / "w2_out.json"


def build_plates(data: dict) -> list:
    # Plate 1: PSL(2, Z) parity & V_4 sector share vs trace bound T_max
    shells = data["W1_parity_weave"]["shell_summaries"]
    p1 = {
        "format": "plate-data/1",
        "x": {"label": "trace bound T_max"},
        "y": {"label": "primitive PSL(2, Z) threads"},
        "series": [
            {"name": "P-paired threads", "points": [[s["max_trace"], s["p_paired_threads"]] for s in shells]},
            {"name": "P_inv_only (antireciprocal)", "points": [[s["max_trace"], s["v4_sector_counts"]["P_inv_only"]] for s in shells]},
            {"name": "trivial_chiral4 (chiral)", "points": [[s["max_trace"], s["v4_sector_counts"]["trivial_chiral4"]] for s in shells]},
            {"name": "inv_only (reciprocal non-P-self)", "points": [[s["max_trace"], s["v4_sector_counts"]["inv_only"]] for s in shells]},
            {"name": "P-self-dual (V4_full + P_only)", "points": [[s["max_trace"], s["p_self_dual_singletons"]] for s in shells]},
        ],
        "source": {
            "seat": "fam3-v1-high-01",
            "script": "relays/agy_2026-12-02_w2/w2_weave_parity_producer.py",
            "report": "relays/AGY_W2_2026-12-02_FINDINGS.md",
        },
        "note": "Klein-four symmetry sector counts and P-paired vs P-self-dual share up to trace 200",
    }

    # Plate 2: det = -1 classes & palindromic vs non-palindromic split past trace 50
    d_shells = data["W2_det_minus1_past_trace_50"]["shell_progression"]
    p2 = {
        "format": "plate-data/1",
        "x": {"label": "trace bound |tr(g)|"},
        "y": {"label": "primitive det = -1 classes"},
        "series": [
            {"name": "total det = -1", "points": [[s["max_abs_trace_t"], s["total_det_minus1"]] for s in d_shells]},
            {"name": "palindromic (V4_full square)", "points": [[s["max_abs_trace_t"], s["palindromic_reciprocal_square"]] for s in d_shells]},
            {"name": "non-palindromic (P_only square)", "points": [[s["max_abs_trace_t"], s["non_palindromic_chiral_square"]] for s in d_shells]},
        ],
        "source": {
            "seat": "fam3-v1-high-01",
            "script": "relays/agy_2026-12-02_w2/w2_weave_parity_producer.py",
            "report": "relays/AGY_W2_2026-12-02_FINDINGS.md",
        },
        "note": "Non-palindromic det = -1 classes switch on at t = 12 (square trace 146)",
    }

    # Plate 3: Punctured-torus (LR)^k signed/unsigned Epi(2T) & Epi(2O) tower (k = 1..12)
    tower = data["W3_m207_and_monodromy_family"]["lr_power_tower_k_1_to_12"]
    pos = [b for b in tower if not b["negated"]]
    neg = [b for b in tower if b["negated"]]
    p3 = {
        "format": "plate-data/1",
        "x": {"label": "exponent k on (LR)^k"},
        "y": {"label": "Epi(pi_1(M_phi), G)"},
        "series": [
            {"name": "Epi(2T) on +(LR)^k", "points": [[b["word_len"] // 2, b["epi_2T"]] for b in pos]},
            {"name": "Epi(2T) on -(LR)^k", "points": [[b["word_len"] // 2, b["epi_2T"]] for b in neg]},
            {"name": "Epi(2O) on +(LR)^k", "points": [[b["word_len"] // 2, b["epi_2O"]] for b in pos]},
            {"name": "Epi(2O) on -(LR)^k", "points": [[b["word_len"] // 2, b["epi_2O"]] for b in neg]},
        ],
        "source": {
            "seat": "fam3-v1-high-01",
            "script": "relays/agy_2026-12-02_w2/w2_weave_parity_producer.py",
            "report": "relays/AGY_W2_2026-12-02_FINDINGS.md",
        },
        "note": "Period-12 Gamma(3) and Gamma(6) congruence cycle including m207 = -(LR)^2 at k = 2",
    }

    return [
        ("w2_weave_shells.plate_data.json", p1),
        ("w2_det_minus1_shells.plate_data.json", p2),
        ("w2_lr_tower_epi.plate_data.json", p3),
    ]


def main() -> int:
    data = json.loads(W2_OUT_PATH.read_text(encoding="utf-8"))
    for fname, obj in build_plates(data):
        raw = json.dumps(obj, indent=2, sort_keys=True) + "\n"
        (DIR / fname).write_text(raw, encoding="utf-8")
        print(f"WROTE {fname} ({len(obj['series'])} series)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
