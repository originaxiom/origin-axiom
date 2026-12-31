"""M207: the shortest way round on each of the 65 rooms, from the motions themselves (length = the shift along the axis). python3 shortest.py part of"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sm_M198_P1011"))
import json
import numpy as np
import sheets as S
k, of = int(sys.argv[1]), int(sys.argv[2]); T = [tuple(o["run"]) for o in json.load(open(os.path.join(S.HERE, "..", "sm_M197_P1008", "shapes65.json"))) if o["way"] == "forwards"]
for r in T[k::of]:
    G = S.Room(r, 4.6).G; G = G[G[:, 0, 0] > 1 + 1e-9]; w = np.linalg.eigvals(G); print(",".join(map(str, r)), "%.3f" % np.log(np.abs(w).max(1)).min(), flush=True)
