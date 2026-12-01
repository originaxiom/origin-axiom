#!/usr/bin/env python3
"""The web seat's SnapPy import for the S03 question (roadmap step 1, M100): for every member of row 1's census C5
(relays/chat1_2026-11-29_row1_census/out/c5.json: SnapPy's cusped census to 5 tetrahedra, orientable and not), its
H_1 as SnapPy gives it and, when orientable, whether SnapPy finds it amphicheiral. It writes s03_snappy.json beside
itself. Nothing here is checked or decided; it is the input. It opens no data file of main's.

    python3 relays/chat1_2026-12-01_s03/s03_extract.py
"""
import json
import pathlib
import warnings

warnings.filterwarnings("ignore")
import snappy  # noqa: E402

here = pathlib.Path(__file__).resolve().parent
c5 = json.loads((here.parent / "chat1_2026-11-29_row1_census" / "out" / "c5.json").read_text(encoding="utf-8"))
rows = []
for m in c5["members"]:
    M = snappy.Manifold(m["name"])
    h = M.homology()
    row = {"name": m["name"], "homology": str(h), "betti": h.betti_number(),
           "torsion": [int(x) for x in h.elementary_divisors() if x != 0], "amphicheiral": None}
    if M.is_orientable():
        try:
            row["amphicheiral"] = bool(M.symmetry_group().is_amphicheiral())
        except Exception as exc:  # recorded, not decided
            row["amphicheiral"] = "failed: " + type(exc).__name__
    rows.append(row)
out = {"snappy": snappy.__version__, "members": rows}
(here / "s03_snappy.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
print("wrote s03_snappy.json", len(rows))
