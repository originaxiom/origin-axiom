import os, glob, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for _b in ('B2035', 'B2038', 'B2041', 'B2045'):
    sys.path.insert(0, glob.glob(os.path.normpath(os.path.join(HERE, '..', '..', _b + '_*', 'verification')))[0])
sys.path.insert(0, HERE)
"""Audit: the cusp coefficients of one level-4 wave, at two settings, keyed by kappa = k/(pi/3) = x + y sqrt-3 (x, y may be fractions)."""
import json, sys, time, numpy as np
from fractions import Fraction as Fr
import level4 as L
from dirac import smallest
import table as T
_svd = np.linalg.svd
np.linalg.svd = lambda X, compute_uv=True, full_matrices=False: _svd(X, full_matrices=full_matrices, compute_uv=compute_uv)
P, S3 = np.pi/3, 3**.5
def coeffs(R, cut, Y, nx, ny):
    t = time.time(); s, ks, x = smallest(R, 0., cut, Y, nx, ny, 3, vector=True); i, out = 0, {}
    for j, k in enumerate(ks):
        c = x[i:i+len(k)]*np.exp(np.abs(k)*Y); i += len(k)
        for a, v in zip(k, c): out[(j, Fr(round(24*(a/P).real), 24), Fr(round(24*(a/P).imag/S3), 24))] = v
    print("  cut %.0f Y %.2f: %.0f s, singular values %s" % (cut, Y, time.time()-t, " ".join("%.1e" % v for v in s)), flush=True); return out
if __name__ == "__main__":
    f, i, cut = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); n, irr = L.irreps(); R = {k: np.kron(T.FAM[f][k], irr[i][0][k]) for k in ("a", "b")}
    print("family %s x level-4 no. %d, rank %d" % (f, i, len(R["a"])))
    a, b = coeffs(R, cut, .70, 16, 58), coeffs(R, cut, .76, 16, 58)
    big = max(a, key=lambda q: abs(a[q]) if float(q[1]**2+3*q[2]**2) < 4 else 0); c1, d1 = a[big], b[big]; rows = []
    for q in sorted(a, key=lambda q: (q[1]**2+3*q[2]**2, q)):
        if q not in b: continue
        v, w = a[q]/c1, b[q]/d1; nm = q[1]**2+3*q[2]**2
        if abs(v) < 1e-5 and abs(w) < 1e-5: continue
        rows.append({"part": q[0], "x": str(q[1]), "y": str(q[2]), "norm": str(nm), "c": [v.real, v.imag], "differs": abs(v-w)})
    json.dump({"family": f, "irrep": i, "normalised at": [str(big[1]), str(big[2])], "rows": rows}, open("level4_digits_%s_%d.json" % (f.replace("'", "p"), i), "w"), indent=1)
    for r in rows[:60]: print("part %d  kappa = %6s %+6s sqrt-3  norm %8s | |c/c1|^2 = %.6f  phase/pi %+.4f | settings differ by %.0e" % (r["part"], r["x"], r["y"], r["norm"], abs(complex(*r["c"]))**2, np.angle(complex(*r["c"]))/np.pi, r["differs"]))
