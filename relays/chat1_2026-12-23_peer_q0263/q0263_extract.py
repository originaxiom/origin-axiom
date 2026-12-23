#!/usr/bin/env python3
"""Input for q0257_check.py, written by SnapPy (this seat's own import; main's frozen census file is not opened). For the 1199 one-cusped
orientable census manifolds with at most 6 tetrahedra: the name, the number of tetrahedra, the cusp shape in double precision and
SnapPy's own answer whether the manifold is amphicheiral. For those it calls amphicheiral: the gluings (neighbours and vertex maps),
the rows (a, b) of the logarithmic gluing equations, edges first and then meridian and longitude, and starting shapes. For
the presentations with three generators: the words. The check solves the shapes again and decides the rest by itself.
    python3 q0257_extract.py        # needs snappy; writes q0257_input.json
"""
import json
import pathlib
import warnings

warnings.filterwarnings("ignore")
import snappy  # noqa: E402

rows, mir, pres = [], [], []
for M in snappy.OrientableCuspedCensus(num_cusps=1):
    if M.num_tetrahedra() > 6:
        break
    t = complex(M.cusp_info(0)["shape"])
    amp = bool(M.symmetry_group().is_amphicheiral())
    rows.append([M.name(), M.num_tetrahedra(), t.real, t.imag, amp])
    if amp:
        L = [s.split() for s in M._to_string().splitlines()]
        k = next(i for i, s in enumerate(L) if s == [str(M.num_tetrahedra())]) + 1
        glue = []
        while len(glue) < M.num_tetrahedra():
            if len(L[k]) == 4 and all(len(s) == 4 for s in L[k + 1]) and len(L[k + 1]) == 4:
                glue.append([[int(n), [int(c) for c in p]] for n, p in zip(L[k], L[k + 1])])
                k += 7
            else:
                k += 1
        mir.append({"name": M.name(), "gluing": glue, "equations": [[list(map(int, a)), list(map(int, b))] for a, b, _ in M.gluing_equations("rect")],
                    "shapes": [[float(complex(z).real), float(complex(z).imag)] for z in M.tetrahedra_shapes("rect")]})
    G = M.fundamental_group()
    if len(G.generators()) == 3:
        pres.append([M.name(), list(G.relators())])
p = pathlib.Path(__file__).with_name("q0257_input.json")
p.write_text(json.dumps({"snappy": snappy.__version__, "census": rows, "mirror": mir, "three_generators": pres}) + "\n", encoding="utf-8")
print("wrote", p.name, len(rows), "manifolds;", len(mir), "with gluings;", len(pres), "presentations")
