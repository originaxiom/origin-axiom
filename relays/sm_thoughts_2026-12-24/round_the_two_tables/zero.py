"""each piece by itself: ways without the sign less ways with it (with the one wave that weighs nothing): must go to nothing at short times"""
import sys, pickle, numpy as np
z = pickle.load(open(sys.argv[1], "rb")); Ts = z["Ts"]; print("T                     ", " ".join("%8.3f" % t for t in Ts))
for kind in sys.argv[2]:
    tree, P = z["out"][kind]
    for k in ("ka4", "kas", "kb4", "kbs", "mm4", "mms", "hs", "hp", "mixs4", "mixss", "mixp4", "mixps"):
        for (i, j) in ((0, 0), (0, 1), (1, 0), (1, 1), (2, 2)) if k[0] != "k" else ((0, 0), (1, 1), (2, 2)):
            e, o = P["even", k][:, i, j].copy(), P["odd", k][:, i, j]
            if k in ("ka4", "kb4") and i == j: e += 1
            if k == "mm4": e += 4 * tree[i, j]
            if np.abs(e).max() < 1e-9 and np.abs(o).max() < 1e-9: continue
            f = (lambda x: x.real) if np.abs(e.real).max() + np.abs(o.real).max() > np.abs(e.imag).max() + np.abs(o.imag).max() else (lambda x: x.imag); print(kind, "%-6s" % k, (i, j), "with it", " ".join("%8.3f" % x for x in f(o)), "\n           without less with", " ".join("%8.3f" % x for x in f(e - o)))
