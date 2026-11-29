#!/usr/bin/env python3
"""Input for the peer check of Q0047 (q0047_check.py), extracted by this seat with SnapPy. Not a test.

For the 29 orientable manifolds the card names (its 10 two-generator lock_248_2T manifolds, m003, and its 18
three-generator BD_5 C_4 manifolds), this writes q0047_input.json beside itself with, per manifold:
  - SnapPy's simplified fundamental-group presentation and its peripheral words (meridian, longitude);
  - the rectangular gluing equations (A, B, c), each meaning prod_j z_j^A_j (1 - z_j)^B_j = c, and the shapes in
    double precision, which the check only uses as Newton's starting point;
  - SnapPy's homology, amphicheirality and symmetry-group order, Chern-Simons invariant and cusp shape, as text.
The card's own input file is not opened. SnapPy is not among the packages the sandbox allows, so this script is run
once, here, and its output committed; the check uses the standard library, mpmath, sympy and python-flint.

    python3 relays/chat1_2026-11-29_peer_q0047/q0047_extract.py
"""
import json
import pathlib
import warnings

warnings.filterwarnings("ignore")
import snappy  # noqa: E402

LOCK2 = ["m004", "m247", "m266", "s070", "s099", "s136", "s447", "s560", "s820", "s850"]
GEN3 = ["m201", "m207", "m235", "m261", "s051", "s426", "s556", "s573", "s640", "s733", "s754", "s788", "s837",
        "s854", "s882", "s890", "s942", "s961"]
rows = []
for name in LOCK2 + ["m003"] + GEN3:
    M = snappy.Manifold(name)
    G = M.fundamental_group()
    S = M.symmetry_group()
    rows.append({
        "name": name, "tets": M.num_tetrahedra(), "generators": G.generators(), "relators": G.relators(),
        "peripheral": list(G.peripheral_curves()[0]),
        "gluing": [[list(map(int, A)), list(map(int, B)), int(c)] for A, B, c in M.gluing_equations(form="rect")],
        "shapes": [[repr(complex(s).real), repr(complex(s).imag)] for s in M.tetrahedra_shapes("rect")],
        "solution": M.solution_type(), "homology": str(M.homology()), "amphicheiral": bool(S.is_amphicheiral()),
        "symmetry_order": int(S.order()), "chern_simons": str(M.chern_simons()),
        "cusp_shape": str(M.cusp_info()[0]["shape"])})
out = {"note": "SnapPy %s; fundamental_group() as simplified; gluing_equations(form='rect')" % snappy.__version__,
       "manifolds": rows}
pathlib.Path(__file__).with_name("q0047_input.json").write_text(json.dumps(out, indent=0) + "\n", encoding="utf-8")
print(len(rows), [r["name"] for r in rows if len(r["generators"]) not in (2, 3)])
