"""M146, section 3 of the answer: N, for laws whose numbers lie further and further apart. On a history that is its own reverse it is one number; on another what goes round fills the corner of the tables, and that is added and not multiplied.
Runs beside round_the_two_tables/final.py, with the sums by time (drive_t.py) in T_<run>/.     python3 wide_laws.py"""
import numpy as np
import final as Fi
from moved import whole, SET
from how_sharp import named
np.seterr(all="ignore")
CASES = [("LFLFLFFF", "01", "48_7.4", .705, .916, .105, dict(n=3, hi=.2), 4.7), ("LFLFFFF", "01", "36_7.4", .651, .651, .105, dict(n=3, hi=.2), 7.8), ("LLFLFFFF", "01", "36_7.4", .357, .736, .105, dict(n=3, hi=.2), 7.1)]
def laws(wide, K, rng): return [10 ** rng.uniform(-wide, 0, K) * np.exp(2j * np.pi * rng.uniform(size=K)) for _ in range(5)]
def tables(y, a, b):
    y1, y2, y3, y4, y1e = y; K = len(y1); D, E = np.zeros((K, 3, 3), complex), np.zeros((K, 3, 3), complex); D[:, 0, 0] = y1 * a[0, 0]; D[:, 0, 1:] = y2[:, None] * a[1:, 0]; D[:, 1:, 0] = y3[:, None] * a[0, 1:]; D[:, 1:, 1:] = y4[:, None, None] * a[1:, 1:].T
    E[:, 0, 0] = y1e * b[0, 0]; E[:, 0, 1:] = y3[:, None] * b[0, 1:]; E[:, 1:, 0] = y2[:, None] * b[1:, 0]; E[:, 1:, 1:] = y4[:, None, None] * b[1:, 1:]; return D, E
def seen(D, E): U, x, _ = np.linalg.svd(D); return x[:, ::-1], np.abs(U[:, 0, ::-1]) ** 2, np.linalg.svd(E, compute_uv=False)[:, ::-1]
for run, chi, tag, l0, l1, lo, mv, less in CASES:
    z = Fi.load("T_%s/time_%s_%s_d.pkl" % (run, chi, tag), "T_%s/time_%s_%s_e.pkl" % (run, chi, tag)); s = dict(SET, **mv); Fi.integral = lambda T_, a_, b_, Ri, R0_, x_, y_, lo_, hi=None, show=None: whole(T_, a_, b_, Ri, R0_, x_, y_, lo_, **s)
    td, te, C0, p, n, d4, _, ac, co, _ = Fi.tables(z, l0, l1, lo, False); d4m = d4 + 3 * Fi.GE * C0; full = Fi.two(td, te, C0, p, n, d4m, ac, co, None); only = Fi.two(td, te, C0, p, n, d4m, ac, co, ("corners",))
    lone = lambda v: np.abs(np.array(v)); u, x, vt = np.linalg.svd(C0); print("%s, sign %s | corner of the d-table %s, of the e-table %s times X (over the size with the step); the row %.3f long" % (" ".join(run), chi, np.round(np.array(co["d"]) / abs(td[0, 0]), 1), np.round(np.array(co["e"]) / abs(td[0, 0]), 1), np.linalg.norm(p) / abs(td[0, 0])))
    for wide in (.5, 1., 2., 3.):
        rng = np.random.default_rng(3); y = laws(wide, 20000, rng); m, t, l = seen(*tables(y, td, te)); far = (m[:, 1] > 4 * m[:, 0]) & (m[:, 2] > 8 * m[:, 1]) & (l[:, 1] > 4 * l[:, 0]) & (l[:, 2] > 8 * l[:, 1]); y = [q[far][:4000] for q in y] if far.sum() > 200 else None
        if y is None: print("     numbers over %.1f powers of ten: masses far apart in %d of 20000, too few" % (wide, far.sum())); continue
        X = 1e-6; row = []
        for (dd, de) in (full, only):
            m, t, l = seen(*tables(y, td + X * dd, te + X * de)); r = named(m ** 2, t, l ** 2); v = np.log(np.where(np.isfinite(r), r, 1e300)); v = v[np.arange(len(v)), np.argmin(np.abs(v), 1)] / X; v = v[np.isfinite(v) & (np.abs(v) < 1e8)]; row.append(np.quantile(v, (.05, .25, .5, .75, .95)))
        no = []
        for X in (.001, .003, .01):
            m, t, l = seen(*tables(y, td + X * full[0], te + X * full[1])); rho = np.exp(X * np.median(row[0][2])); a, b = np.log(rho * l[:, 0] ** 2 / m[:, 0] ** 2) / 2, np.log(rho * l[:, 1] ** 2 / m[:, 1] ** 2) / 2; no.append(1000 * ((a * b < 0) & (np.minimum(abs(a), abs(b)) > np.log(1.1))).mean())
        print("     numbers over %.1f powers of ten, %4d far apart: log rho over X, less the column: middle %6.1f, half between %6.1f and %6.1f, nine in ten between %7.1f and %7.1f | by the corners alone %7.1f to %7.1f | looks like a no by more than 1.1, for X = 0.001, 0.003, 0.01: %.0f %.0f %.0f in a thousand" % (wide, len(y[0]), row[0][2] - less, row[0][1] - less, row[0][3] - less, row[0][0] - less, row[0][4] - less, row[1][0], row[1][4], *no), flush=True)
