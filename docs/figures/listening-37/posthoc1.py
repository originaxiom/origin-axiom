"""Listening 37, post hoc 1 (see POSTHOC.md): within each isospectral class that crosses leaves, is each orbit
isomorphic to the class's first, (i) as an unlabelled multigraph and (ii) with the edges coloured by the move? Orbits
come from listen37.orbit_points and the moves from B2015's six() formulas, as in listen37.py. Writes posthoc1_run.json.
    python3 -B posthoc1.py"""
import json, pathlib, collections
import networkx as nx
from networkx.algorithms import isomorphism as iso
import listen37 as L37

HERE = pathlib.Path(__file__).resolve().parent
run = json.loads((HERE / "listen37_run.json").read_text())


def graph(N, v):
    pts = L37.orbit_points(N, v)
    mv = [lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N),
          lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]), lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0]),
          lambda v: (v[1], (v[1] * v[2] - v[0]) % N, v[2]), lambda v: ((v[0] * v[2] - v[1]) % N, v[0], v[2])]
    G = nx.MultiDiGraph()
    G.add_nodes_from(pts)
    for u in pts:
        for j, m in enumerate(mv):
            G.add_edge(u, m(u), move=j)
    return G


out = {"note": "Listening 37 post hoc 1; data-free", "levels": []}
for lev in run["levels"]:
    N = lev["N"]
    cls = collections.defaultdict(list)
    for r in lev["rows"]:
        if not r.get("left_out"):
            cls[r["spectrum_key"]].append(r)
    rows = []
    for key, v in cls.items():
        if len({r["leaf"] for r in v}) < 2:
            continue
        G0 = graph(N, tuple(v[0]["point"]))
        U0 = nx.MultiGraph(G0)
        plain = labelled = 0
        for r in v[1:]:
            G = graph(N, tuple(r["point"]))
            if nx.is_isomorphic(U0, nx.MultiGraph(G)):
                plain += 1
            em = iso.categorical_multiedge_match("move", None)
            if nx.is_isomorphic(G0, G, edge_match=em):
                labelled += 1
        rows.append({"size": v[0]["size"], "orbits": len(v), "leaves": sorted({r["leaf"] for r in v}),
                     "compared": len(v) - 1, "isomorphic_unlabelled": plain, "isomorphic_by_move": labelled})
        print(N, rows[-1], flush=True)
    out["levels"].append({"N": N, "classes": rows})
json.dump(out, open(HERE / "posthoc1_run.json", "w"), indent=1)
