import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m4_build import *
M2, M4 = multiplets(2), multiplets(4)
rep = lambda m: (m["S"], m["T"])
print("weight 2:", [(m["rep"], m["imag_coeff"], m["S_imag"], m["T_offdiag"]) for m in M2])
print("weight 4:", [(m["rep"], m["imag_coeff"], m["S_imag"], m["T_offdiag"]) for m in M4])
for m in M2 + M4:
    print(m["k"], m["rep"], "S=", np.round(m["S"].real, 4).tolist(), "Tdiag=", np.round(np.diag(m["T"]), 4).tolist())
trips = {m["rep"]: m for m in M2 + M4 if m["S"].shape[0] == 3 and m["k"] == 4}
for Lrep in ("3", "3'"):
    rL = rep(trips[Lrep])
    # Weinberg at k_L = 0: constant (trivial) coupling
    c0 = tensor_invariants_sym(SING["1"], rL)
    w = [(m["rep"], len(tensor_invariants_sym(rep(m), rL))) for m in M2]
    print("L~", Lrep, " k_L=0 constant invariants:", len(c0), " k_L=1 (weight-2 forms):", w)
