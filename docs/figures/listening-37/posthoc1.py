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


MOVES = lambda N: [lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N),
                   lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]), lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0]),
                   lambda v: (v[1], (v[1] * v[2] - v[0]) % N, v[2]), lambda v: ((v[0] * v[2] - v[1]) % N, v[0], v[2])]


def action(N, v):
    pts = L37.orbit_points(N, v); mv = MOVES(N)
    return pts, {u: [m(u) for m in mv] for u in pts}


def labelled_iso(A, B):
    """a bijection carrying each move to the same move exists: try every image of A's first point, propagate, check"""
    pa, fa = A; pb, fb = B
    if len(pa) != len(pb):
        return False
    a0 = pa[0]
    for b0 in pb:
        phi = {a0: b0}; todo = [a0]; ok = True
        while todo and ok:
            nxt = []
            for u in todo:
                for j, w in enumerate(fa[u]):
                    t = fb[phi[u]][j]
                    if w in phi:
                        if phi[w] != t:
                            ok = False; break
                    else:
                        phi[w] = t; nxt.append(w)
                if not ok:
                    break
            todo = nxt
        if ok and len(phi) == len(pa) and len(set(phi.values())) == len(pa):
            return True
    return False


def unlabelled_iso(A, B, cap=60):
    import multiprocessing as mp_
    def g(X):
        G = nx.MultiGraph(); G.add_nodes_from(X[0])
        for u, ws in X[1].items():
            for w in ws:
                G.add_edge(u, w)
        return G
    GA, GB = g(A), g(B)
    gm = iso.MultiGraphMatcher(GA, GB)
    import time as _t
    t0 = _t.time()
    try:
        for _ in gm.isomorphisms_iter():
            return True
        return False
    finally:
        pass


out = {"note": "Listening 37 post hoc 1 (amended method; see POSTHOC.md); data-free", "levels": []}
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
        A0 = action(N, tuple(v[0]["point"]))
        lab = 0; plain = 0; undecided = 0; not_lab = []
        for r in v[1:]:
            B = action(N, tuple(r["point"]))
            if labelled_iso(A0, B):
                lab += 1; plain += 1
            else:
                not_lab.append(r)
        for r in not_lab:
            if v[0]["size"] > 200:
                undecided += 1
                continue
            B = action(N, tuple(r["point"]))
            if unlabelled_iso(A0, B):
                plain += 1
        rows.append({"size": v[0]["size"], "orbits": len(v), "leaves": sorted({r["leaf"] for r in v}),
                     "compared": len(v) - 1, "isomorphic_by_move": lab, "isomorphic_unlabelled": plain,
                     "unlabelled_undecided": undecided})
        print(N, rows[-1], flush=True)
    out["levels"].append({"N": N, "classes": rows})
json.dump(out, open(HERE / "posthoc1_run.json", "w"), indent=1)
