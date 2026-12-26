#!/usr/bin/env python3
"""M63: what is left when one ring has gone to nothing? numpy, scipy. python3 left.py"""
from crowd import *
from small import third
if __name__ == "__main__":
    tr = SHAPES["three equal"]; A, B = rep(*tr); R = sorted(rings(A, B, 160, 1920), key=lambda w: (len(w), w)); C = crossings(R); l = lengths(R, *tr); a = R.index("A")
    for K in (5., 10., 30.):
        near = lengths(R, 2.9, 3.05, third(2.9, 3.05)); S, e, t = settle(C, K, scale(C, K, l) * near, steps=6000); i0 = int(np.argmin(S)); free = (C[i0] == 0) & (np.arange(len(R)) != i0)
        # lengths on the thing that is left: the ring i0 drawn to a point. By traces: the shape with that ring's trace just above 2
        names = {"A": lambda y: (2.0001, y, third(2.0001, y)), "B": lambda y: (y, 2.0001, third(y, 2.0001))}; nm = R[i0]; T = None
        if nm in names: T = lengths(R, *names[nm](401.))
        o = np.argsort(S[free])[:8]; idx = np.where(free)[0][o]; print("K = %g: ring %s has size %.1e (rule kept to %.0e); the least size of what crosses it %.2f; it is crossed by none of %d others, whose least sizes are %s" % (K, nm, S[i0], e, S[C[i0] > 0].min(), free.sum(), S[idx].round(3).tolist()))
        if T is not None: print("      these over their lengths on the surface that is left:", (S[idx] / T[idx]).round(3).tolist(), "; what comes back there at most:", np.round(-eigsh(K * (C[np.ix_(free, free)] * np.exp(-S[free] / 2)[:, None]) * np.exp(-S[free] / 2), k=1, which="SA", return_eigenvectors=False), 3).tolist())
