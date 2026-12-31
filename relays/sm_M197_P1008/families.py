"""When one row grows long: how much the run done twice changes the eight numbers, at the sign where it changes them least.   python3 families.py which"""
import sys, warnings
import numpy as np
import os
for f in ("sm_M191_B2144", "sm_M196_P1007"): sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", f))
warnings.simplefilter("ignore")
import one_alone as O, shapes65 as H
from shapes import letters
FAM = {"1,2,1,3,k": lambda k: (1, 2, 1, 3, k), "1,1,k,2,2": lambda k: (1, 1, k, 2, 2), "1,1,1,2,1,2,k": lambda k: (1, 1, 1, 2, 1, 2, k), "2,2,k": lambda k: (2, 2, k), "1,1,1,1,k": lambda k: (1, 1, 1, 1, k), "1,3,3,2,k": lambda k: (1, 3, 3, 2, k), "3,3,k": lambda k: (3, 3, k), "1,1,1,2,k": lambda k: (1, 1, 1, 2, k)}
def table(r):
    a, b, c, d = 1, 0, 0, 1
    for n in r: a, b, c, d = c, d, a + n * c, b + n * d
    return a, b, c, d
def signs(r):
    run = letters(r); t = table(r)[0] + table(r)[3]; got = H.close(r, 0.)
    if got is None: return t, None
    X, sg, off, _ = got; G, A, B, _, _ = O.turn(run, X, sg); T = O.lorentz(G) @ O.CONJ; LA, LB = O.lorentz(A), O.lorentz(B); va, vb = np.array([1, 0]), np.array([0, 1]); out = []
    for m in run: va, vb = (va, va + vb) if m == "L" else (va + vb, va)
    for x, y in ((0, 1), (1, 0), (1, 1)):
        if (va[0] * x + va[1] * y - x) % 2 or (vb[0] * x + vb[1] * y - y) % 2: continue
        M, N = (-1.) ** x * LA, (-1.) ** y * LB; DA, DB = np.hstack([np.eye(4), np.zeros((4, 4))]), np.hstack([np.zeros((4, 4)), np.eye(4)])
        for m in run:
            DC, C = DB + N @ DA, N @ M; M, N, DA, DB = (M, C, DA, DC) if m == "L" else (C, M, DC, DA)
        E = np.vstack([T @ DA, T @ DB]); s = np.linalg.svd(E @ E - np.eye(8), compute_uv=False); out.append((s[0], s[1], np.trace(E), (x, y)))
    return t, sorted(out)
which = sys.argv[1]; ks = [int(k) for k in sys.argv[2].split(",")]
for k in ks:
    t, o = signs(FAM[which](k)); print("%-14s k=%-3d t=%-4d %s" % (which, k, t, "no shape" if o is None else "  ".join("sign %s: %.5f %.5f N %+.5f" % (p, a, b, n) for a, b, n, p in o)), flush=True)
