import os, glob, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for _b in ('B2035', 'B2038', 'B2041', 'B2045'):
    sys.path.insert(0, glob.glob(os.path.normpath(os.path.join(HERE, '..', '..', _b + '_*', 'verification')))[0])
sys.path.insert(0, HERE)
"""Audit: a bundle with two waves: both null vectors, put in one basis (each is 1 at its own pivot frequency and 0 at the other's), at two heights."""
import json, sys, time, numpy as np
from fractions import Fraction as Fr
import level4 as L
from dirac import smallest
import table as T
CAP = {}
_svd, _qr = np.linalg.svd, np.linalg.qr
def svd(X, compute_uv=True, full_matrices=False):
    out = _svd(X, full_matrices=False, compute_uv=compute_uv)
    if compute_uv: CAP["vh"] = out[2]
    return out
def qr(A, *a, **k):
    q, r = _qr(A, *a, **k); CAP["r"] = r; return q, r
np.linalg.svd, np.linalg.qr = svd, qr
P, S3 = np.pi/3, 3**.5
def both(R, cut, Y, nx, ny):
    t = time.time(); s, ks, _ = smallest(R, 0., cut, Y, nx, ny, 3, vector=True); vs = [np.linalg.solve(CAP["r"], CAP["vh"][-q].conj()) for q in (1, 2)]; outs = []
    for x in vs:
        i, out = 0, {}
        for j, k in enumerate(ks):
            c = x[i:i+len(k)]*np.exp(np.abs(k)*Y); i += len(k)
            for a, v in zip(k, c): out[(j, Fr(round(24*(a/P).real), 24), Fr(round(24*(a/P).imag/S3), 24))] = v
        outs.append(out)
    print("  cut %.1f Y %.2f: %.0f s, singular values %s" % (cut, Y, time.time()-t, " ".join("%.1e" % v for v in s)), flush=True); return outs
def basis(outs, piv=None):
    keys = [q for q in outs[0] if float(q[1]**2+3*q[2]**2) < 8]
    if piv is None:
        best = None
        for a in keys:
            for b in keys:
                if a < b:
                    d = abs(outs[0][a]*outs[1][b]-outs[0][b]*outs[1][a])
                    if best is None or d > best[0]: best = (d, a, b)
        piv = best[1:]
    M = np.array([[outs[0][piv[0]], outs[1][piv[0]]], [outs[0][piv[1]], outs[1][piv[1]]]]); W = np.linalg.inv(M)      # columns: combinations with (1,0) and (0,1) at the pivots
    return piv, [{q: W[0, m]*outs[0][q]+W[1, m]*outs[1][q] for q in outs[0]} for m in (0, 1)]
if __name__ == "__main__":
    f, i, cut = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); n, irr = L.irreps(); R = {k: np.kron(T.FAM[f][k], irr[i][0][k]) for k in ("a", "b")}
    print("family %s x level-4 no. %d, rank %d: two waves" % (f, i, len(R["a"])), flush=True)
    A, B = both(R, cut, .70, 16, 58), both(R, cut, .76, 16, 58); piv, a = basis(A); _, b = basis(B, piv); res = {"family": f, "irrep": i, "pivots": [[str(x) for x in p] for p in piv], "waves": []}
    for m in (0, 1):
        rows = []
        for q in sorted(a[m], key=lambda q: (q[1]**2+3*q[2]**2, q)):
            if q not in b[m]: continue
            v, w = a[m][q], b[m][q]
            if abs(v) < 1e-5 and abs(w) < 1e-5: continue
            rows.append({"part": q[0], "x": str(q[1]), "y": str(q[2]), "norm": str(q[1]**2+3*q[2]**2), "c": [v.real, v.imag], "differs": abs(v-w)})
        res["waves"].append(rows)
        print("wave %d (1 at %s, 0 at %s): worst difference between heights below norm 30: %.1e" % (m, piv[m], piv[1-m], max(r["differs"] for r in rows if Fr(r["norm"]) < 30)))
    json.dump(res, open("level4_digits2_%s_%d.json" % (f.replace("'", "p"), i), "w"), indent=1)
