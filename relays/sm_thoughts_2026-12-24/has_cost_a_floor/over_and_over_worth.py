"""The worth of the argument's sign for a run done m times, from its rows' rings and the ring where the hole was closed (over_and_over.py); volumes by SnapPy. On the cases that the full lists have, the rest of the ways is worth nothing to speak of.   python3 over_and_over_worth.py RUN hears(1 or 0 for each row)"""
import sys, json, warnings; warnings.filterwarnings("ignore")
sys.path[:0] = ["../without_the_waves"]
import numpy as np, snappy
from least import twice
u, q = np.polynomial.legendre.leggauss(400); lo, hi = np.log(1e-7), 0.; ts = np.exp(lo + (u + 1) / 2 * (hi - lo)); dt = q / 2 * (hi - lo) / ts ** 2; e = np.exp(-ts)
def ring(l0, x0, s):
    n = np.arange(1, int(min(4000, 8 / l0)) + 1); l, x, sg = n * l0, n * x0, np.where(n % 2 == 1, s, 1.); E = np.exp(-l[:, None] ** 2 / 4 / ts) / np.sqrt(4 * np.pi * ts) * dt; c, c2 = np.cos(x)[:, None], np.cos(2 * x)[:, None]; f = 1.5 * e + c; m = 2 * (2 * e + 2 * c) + 2 * (2 * e ** 4 + 4 * c * e ** 3 + 2 * c2); return (2 * l0 / (2 * (np.cosh(l) - np.cos(x))) * ((E * f).sum(1) * (12 + 12 * sg) - (E * m).sum(1) * (8 + 8 * sg))).sum()
w, h = sys.argv[1], [int(c) for c in sys.argv[2]]; D = json.load(open("over_%s.json" % w)); top = int(sys.argv[3]) if len(sys.argv) > 3 else 15
for m in sorted(map(int, D)):
    if m > top: break
    R, c = D[str(m)]; M = snappy.Manifold("b++" + twice(w * m)); M.dehn_fill((0, 1)); v = 0.
    for _ in range(30):
        if M.solution_type() in ("all tetrahedra positively oriented", "contains negatively oriented tetrahedra"): v = float(M.volume()); break
        M.randomize()
    rows = 2 * m * sum(ring(l, x, -1. if hh else 1.) for (k, l, x), hh in zip(R, h)); cl = ring(c[0], 0., 1.); W = rows + cl - 1.456 * v; print("%-10s x %2d  %3d moves, volume %8.3f | rows' rings %9.0f, closing ring %11.0f | together %11.0f | times vol^(4/3) %.4g" % (w, m, m * len(w), v, rows, cl, W, W * v ** (4 / 3)), flush=True)
