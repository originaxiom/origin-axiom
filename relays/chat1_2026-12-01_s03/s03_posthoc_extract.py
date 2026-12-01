#!/usr/bin/env python3
"""Post hoc, after s03_check.py's run 2 (written after its output was read): SnapPy's amphicheirality of every knot
of row 1's census whose Mahler measure is at most m004's (the D3 members ranked with or ahead of m004), so that S02
read whole (orientable and amphicheiral) can be judged on D3. It writes s03_posthoc_knots.json. Not a condition."""
import json
import pathlib
import warnings
from decimal import Decimal

warnings.filterwarnings("ignore")
import snappy  # noqa: E402

here = pathlib.Path(__file__).resolve().parent
out = here.parent / "chat1_2026-11-29_row1_census" / "out"
knots = [k for i in range(4) for k in json.loads((out / ("knots_%d.json" % i)).read_text())["knots"]]
m4 = next(k for k in knots if k["name"] == "K4a1")
cut = Decimal(m4["mahler"]["value"]) if not m4["mahler"]["exact_one"] else Decimal(1)
rows = []
for k in knots:
    if not k["hyperbolic"]:
        continue
    v = Decimal(1) if k["mahler"]["exact_one"] else Decimal(k["mahler"]["value"])
    if v <= cut * (1 + Decimal("1e-30")):
        M = snappy.Manifold(k["name"])
        try:
            a = bool(M.symmetry_group().is_amphicheiral())
        except Exception as exc:
            a = "failed: " + type(exc).__name__
        rows.append({"name": k["name"], "mahler": str(v)[:30], "amphicheiral": a})
(here / "s03_posthoc_knots.json").write_text(json.dumps({"cut": str(cut)[:30], "knots": rows}, indent=1) + "\n")
print("wrote", len(rows))
