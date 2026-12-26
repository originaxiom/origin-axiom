"""the waves that stand (v = 0): bendings with and without the sign, the closed step with it"""
import sys, numpy as np, math
import tones2 as T
run, signs = sys.argv[1], sys.argv[2].split(); C = T.Cell(run, 30)
for chi in signs:
    c = (int(chi[0]), int(chi[1])); w2, X2 = C.at(2, 0., c, 0, L=28); w1, X1 = C.at(1, 0., c, 0, L=28); print(run, chi, "bendings close to", " ".join("%.1e" % x for x in w2[:3]), "| steps", " ".join("%.1e" % x for x in w1[:2])); np.savez("T_%s/stand_%s.npz" % (run, chi), bend=X2[:2], step=X1[:1] if chi != "00" else X1[:0], L=C.L)
