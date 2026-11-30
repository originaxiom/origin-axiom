#!/usr/bin/env python3
"""The web seat's SnapPy import for its peer check of Q0126: it writes q0126_snappy.json beside itself, holding, for the
14 named manifolds, SnapPy 3.3.2's default fundamental-group presentation, H_1, tetrahedra, cusps and orientability,
and for the seven with H_1 = Z the high-precision cusp shape (ManifoldHP, cusp 0) as decimal strings. The decisive
script reads that file, because main's rerun allows no snappy import. Nothing here is checked; it is the input.

    python3 relays/chat1_2026-11-30_peer_q0126/q0126_extract.py
"""
import json
import pathlib
import warnings

warnings.filterwarnings("ignore")
import snappy  # noqa: E402

NAMES = ["m004", "m247", "m266", "s070", "s099", "s136", "s447", "s560", "s820", "s850",
         "m207", "s556", "s754", "s882"]
H1Z = ["m004", "m266", "s136", "s447", "s560", "s850", "s754"]
out = {"snappy": snappy.__version__, "manifolds": {}}
for name in NAMES:
    M = snappy.Manifold(name)
    G = M.fundamental_group()
    row = {"generators": list(G.generators()), "relators": list(G.relators()), "homology": str(M.homology()),
           "tetrahedra": M.num_tetrahedra(), "cusps": M.num_cusps(), "orientable": bool(M.is_orientable())}
    if name in H1Z:
        sh = snappy.ManifoldHP(name).cusp_info()[0]["shape"]
        row["cusp_shape_hp"] = [str(sh.real()).replace(" ", ""), str(sh.imag()).replace(" ", "")]
    out["manifolds"][name] = row
p = pathlib.Path(__file__).with_name("q0126_snappy.json")
p.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
print("wrote", p.name, "for", len(out["manifolds"]), "manifolds, SnapPy", out["snappy"])
