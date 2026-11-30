#!/usr/bin/env python3
"""The web seat's SnapPy import for its peer check of Q0132: it writes q0132_snappy.json beside itself, holding, for
every orientable one-cusped census manifold with at most 6 tetrahedra, SnapPy 3.3.2's name, tetrahedra, default
fundamental-group presentation (minimize_number_of_generators, simplify_presentation,
fillings_may_affect_generators and try_hard_to_shorten_relators all True, SnapPy's defaults, stated here explicitly)
and H_1. The decisive script reads that
file, because main's rerun allows no snappy import. Nothing here is checked; it is the input. It does not read main's
frozen census file.

    python3 relays/chat1_2026-11-30_peer_q0132/q0132_extract.py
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
    G = M.fundamental_group(simplify_presentation=True, fillings_may_affect_generators=True,
                            minimize_number_of_generators=True, try_hard_to_shorten_relators=True)
    rows.append({"name": M.name(), "tetrahedra": M.num_tetrahedra(), "generators": list(G.generators()),
                 "relators": list(G.relators()), "homology": str(M.homology())})
out = {"snappy": snappy.__version__, "manifolds": rows}
p = pathlib.Path(__file__).with_name("q0132_snappy.json")
p.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
print("wrote", p.name)
