#!/usr/bin/env python3
"""Input for q0250_check.py, written by SnapPy (this seat's own import; main's frozen census file is not opened). For the one-cusped
orientable census manifolds with at most 4 tetrahedra and s447, s772, s779: the gluing and peripheral equations, integers,
the rows (a, b) of sum a log z + b log(1 - z) (edges first, then meridian and longitude), and double-precision starting shapes. For those with at most 3 tetrahedra
and the three: a presentation, the peripheral words, double-precision starting matrices, and H_1. Nothing here is
trusted beyond the integers and the words: the check solves everything again to 50 digits.
    python3 q0250_extract.py        # needs snappy; writes q0250_input.json
"""
import json
import pathlib
import warnings

warnings.filterwarnings("ignore")
import snappy  # noqa: E402

names = []
for M in snappy.OrientableCuspedCensus(num_cusps=1):
    if not M.name().startswith("m"):                                         # m...: at most 5 tetrahedra, ordered by volume
        break
    if M.num_tetrahedra() <= 4:
        names.append(M.name())
rows = []
for n in names + ["s447", "s772", "s779"]:
    M = snappy.Manifold(n)
    k = M.num_tetrahedra()
    row = {"name": n, "tetrahedra": k, "gluing": [[list(map(int, a)), list(map(int, b))] for a, b, _ in M.gluing_equations("rect")],
           "shapes": [[float(complex(z).real), float(complex(z).imag)] for z in M.tetrahedra_shapes("rect")]}
    if k <= 3 or n in ("s447", "s772", "s779"):
        G = M.fundamental_group()
        (mer, lon), = G.peripheral_curves()
        row.update({"generators": list(G.generators()), "relators": list(G.relators()), "meridian": mer, "longitude": lon,
                    "matrices": {g: [[[float(complex(G.SL2C(g)[i, j]).real), float(complex(G.SL2C(g)[i, j]).imag)] for j in (0, 1)]
                                     for i in (0, 1)] for g in G.generators()}, "homology": str(M.homology())})
    rows.append(row)
p = pathlib.Path(__file__).with_name("q0250_input.json")
p.write_text(json.dumps({"snappy": snappy.__version__, "manifolds": rows}) + "\n", encoding="utf-8")
print("wrote", p.name, len(rows), "manifolds;", sum("generators" in r for r in rows), "with a group")
