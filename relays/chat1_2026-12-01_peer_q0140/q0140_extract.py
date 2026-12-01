#!/usr/bin/env python3
"""The web seat's SnapPy import for its peer check of Q0140: it writes q0140_snappy.json beside itself, holding, for
the card's 12 manifolds (m003, m004, m247, m266, s070, s099, s136, s447, s560, s820, s850, s754), SnapPy 3.3.2's
census triangulation's number of tetrahedra and cusps, its gluing equations in rectangular form (rows (A, B, c) for
prod z^A (1 - z)^B = c: the edges, then the cusp's meridian and longitude), its double-precision shapes, its own cusp
shape (reported by the check, not used in it) and H_1. The decisive script reads that file, because main's rerun
allows no snappy import. Nothing here is checked; it is the input. It does not read main's frozen census file.

    python3 relays/chat1_2026-12-01_peer_q0140/q0140_extract.py
"""
import json
import pathlib
import warnings

warnings.filterwarnings("ignore")
import snappy  # noqa: E402

NAMES = ["m003", "m004", "m247", "m266", "s070", "s099", "s136", "s447", "s560", "s820", "s850", "s754"]
rows = []
for name in NAMES:
    M = snappy.Manifold(name)
    eqs = [[list(map(int, A)), list(map(int, B)), int(c)] for (A, B, c) in M.gluing_equations("rect")]
    shapes = [[repr(float(complex(z).real)), repr(float(complex(z).imag))] for z in M.tetrahedra_shapes("rect")]
    cs = complex(M.cusp_info("shape")[0])
    rows.append({"name": name, "tetrahedra": M.num_tetrahedra(), "cusps": M.num_cusps(), "equations": eqs,
                 "shapes": shapes, "snappy_cusp_shape": [repr(cs.real), repr(cs.imag)],
                 "homology": str(M.homology())})
out = {"snappy": snappy.__version__, "manifolds": rows}
p = pathlib.Path(__file__).with_name("q0140_snappy.json")
p.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
print("wrote", p.name)
