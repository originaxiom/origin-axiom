"""Listening 33 (main, 2026-12-02; data-free): finite-time Lyapunov exponents of M = R o L on the SU(2) leaves of F_2's
character variety, kappa from -1.98 to 1.98 in steps of 0.02. Per kappa: up to 400 points sampled on the leaf (x, y
uniform in [-2, 2], z a real root of z^2 - xyz + x^2 + y^2 - 2 - kappa = 0 within [-2, 2]), M iterated 3000 times, the
tangent vector pushed by the Jacobians and renormalised; the exponent is its mean log growth. Vectorised over points.
Writes lyapunov_run.json.
    python3 -B lyapunov.py"""
import json, pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
rng = np.random.default_rng(20261202)
def sample(kappa, n):
    x = rng.uniform(-2, 2, 20 * n); y = rng.uniform(-2, 2, 20 * n)
    b = -x * y; c = x * x + y * y - 2 - kappa; d = b * b - 4 * c
    ok = d >= 0
    x, y, b, d = x[ok], y[ok], b[ok], d[ok]
    s = np.where(rng.random(len(x)) < 0.5, 1.0, -1.0)
    z = (-b + s * np.sqrt(d)) / 2
    ok = np.abs(z) <= 2
    return x[ok][:n], y[ok][:n], z[ok][:n]
rows = []
for i in range(199):
    kappa = round(-1.98 + 0.02 * i, 4)
    x, y, z = sample(kappa, 400)
    n = len(x)
    v = rng.normal(size=(3, n)); v /= np.linalg.norm(v, axis=0)
    s = np.zeros(n)
    for _ in range(3000):
        # L: (x, y, z) -> (x, z, xz - y); its Jacobian on v: (v0, v2, z v0 - v1 + x v2)
        v = np.stack([v[0], v[2], z * v[0] - v[1] + x * v[2]])
        x, y, z = x, z, x * z - y
        # R: (x, y, z) -> (z, y, yz - x); its Jacobian on v: (v2, v1, -v0 + z v1 + y v2)
        v = np.stack([v[2], v[1], -v[0] + z * v[1] + y * v[2]])
        x, y, z = z, y, y * z - x
        nv = np.linalg.norm(v, axis=0); s += np.log(nv); v /= nv
    e = s / 3000
    row = {"kappa": kappa, "points": int(n), "share_positive": float(np.mean(e > 0.02)), "mean_exponent": float(np.mean(e)),
           "median_exponent": float(np.median(e)), "max_exponent": float(np.max(e))}
    rows.append(row)
    print(row, flush=True)
json.dump({"note": "Listening 33: finite-time Lyapunov exponents of R o L by leaf; data-free", "seed": 20261202, "iterations": 3000,
           "points_per_leaf": 400, "threshold": 0.02, "rows": rows}, open(HERE / "lyapunov_run.json", "w"), indent=1)
