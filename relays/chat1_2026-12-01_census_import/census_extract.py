#!/usr/bin/env python3
"""The web seat's SnapPy import of the census for its peer checks of Q0138, Q0139 and Q0146: it writes
census_snappy.json beside itself, holding, for every orientable one-cusped census manifold with at most 6 tetrahedra,
SnapPy 3.3.2's name, tetrahedra, default fundamental-group presentation (generators, relators), peripheral words
(meridian, longitude) and H_1. The checks read that file, because main's rerun allows no snappy import. Nothing here
is checked; it is the input. It does not read main's frozen census file (this seat does not open data/).

    python3 relays/chat1_2026-12-01_census_import/census_extract.py
"""
import json
import pathlib
import warnings

warnings.filterwarnings("ignore")
import snappy  # noqa: E402

rows = []
for M in snappy.OrientableCuspedCensus(num_cusps=1):
    if M.num_tetrahedra() > 6:
        break
    G = M.fundamental_group()
    (mer, lon), = G.peripheral_curves()
    rows.append({"name": M.name(), "tetrahedra": M.num_tetrahedra(), "generators": list(G.generators()),
                 "relators": list(G.relators()), "meridian": mer, "longitude": lon, "homology": str(M.homology())})
out = {"snappy": snappy.__version__, "manifolds": rows}
p = pathlib.Path(__file__).with_name("census_snappy.json")
p.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
print("wrote", p.name, len(rows))
