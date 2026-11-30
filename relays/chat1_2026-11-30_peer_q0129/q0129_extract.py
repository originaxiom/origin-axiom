#!/usr/bin/env python3
"""The web seat's SnapPy import for its peer check of Q0129: it writes q0129_snappy.json beside itself, holding, for the
six named manifolds and m003, SnapPy 3.3.2's default fundamental-group presentation, its peripheral curves, H_1, and
the symmetry group's order and amphicheirality. The decisive script reads that file, because main's rerun allows no
snappy import. Nothing here is checked; it is the input.

    python3 relays/chat1_2026-11-30_peer_q0129/q0129_extract.py
"""
import json
import pathlib
import warnings

warnings.filterwarnings("ignore")
import snappy  # noqa: E402

out = {"snappy": snappy.__version__, "manifolds": {}}
for name in ["m004", "m266", "s136", "s447", "s560", "s850", "m003"]:
    M = snappy.Manifold(name)
    G = M.fundamental_group()
    sg = M.symmetry_group()
    out["manifolds"][name] = {"generators": list(G.generators()), "relators": list(G.relators()),
                              "peripheral": [list(c) for c in G.peripheral_curves()],
                              "homology": str(M.homology()), "symmetry_order": int(sg.order()),
                              "amphicheiral": bool(sg.is_amphicheiral())}
p = pathlib.Path(__file__).with_name("q0129_snappy.json")
p.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
print("wrote", p.name)
