import sys, os, json, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m4_build import *
M2, M4 = multiplets(2), multiplets(4)
M6 = []  # weight 6 not needed: (2,4,4) is the least total, see the argument in FINDINGS_4
rep = lambda m: (m["S"], m["T"])
trips = {m["rep"]: m for m in M4 if m["S"].shape[0] == 3}
for Lrep in ("3", "3'"):
    rL = rep(trips[Lrep])
    for m in M2:
        Nall = invariants([m["S"], rL[0], rL[0]], [m["T"], rL[1], rL[1]])
        print(Lrep, "x", m["rep"], "all invariants", Nall.shape[1], "symmetric", len(tensor_invariants_sym(rep(m), rL)))
    # charged-lepton rows: (E^c rep, form multiplet) giving an invariant
    rows = []
    for E in ("1", "1'"):
        for m in M2 + M4 + M6:
            if m["S"].shape[0] != 3: continue
            n = len(tensor_invariants_e(SING[E], rL, rep(m)))
            if n: rows.append((m["k"], E, m["rep"], n))
    print("rows available:", rows)
