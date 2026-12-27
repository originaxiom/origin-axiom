"""M146, section 3 of the answer: on the two computed histories that are not their own reverse, is it the corners' own direction that keeps the light pair from harm? The corners as they are, and turned.
Runs beside round_the_two_tables/final.py, with the sums by time (drive_t.py) in T_<run>/.     python3 turned_corners.py"""
import numpy as np
import final as Fi
from moved import whole, SET
rng = np.random.default_rng(9); K = 60000; sv = lambda M: np.sort(np.linalg.svd(M, compute_uv=False), 1); turn = lambda v, t: np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]]) @ v
s = dict(SET, hi=.2); Fi.integral = lambda T_, a_, b_, Ri, R0_, x_, y_, lo_, hi=None, show=None: whole(T_, a_, b_, Ri, R0_, x_, y_, lo_, **s)
def noes(td, te, vd, ve, X, wide):
    """laws at random, masses far apart; the corners alone are put in: how many of a thousand right tables look like a no by more than 1.1, by more than 1.5"""
    y1, y2, y3, y4, y1e = (10 ** rng.uniform(-wide, 0, K) * np.exp(2j * np.pi * rng.uniform(size=K)) for _ in range(5)); D, E = np.zeros((K, 3, 3), complex), np.zeros((K, 3, 3), complex)
    D[:, 0, 0] = y1 * td[0, 0]; D[:, 0, 1:] = y2[:, None] * td[1:, 0]; D[:, 1:, 1:] = y4[:, None, None] * td[1:, 1:].T; E[:, 0, 0] = y1e * te[0, 0]; E[:, 0, 1:] = y3[:, None] * te[0, 1:]; E[:, 1:, 1:] = y4[:, None, None] * te[1:, 1:]; m, l = sv(D), sv(E)
    k = (m[:, 1] > 4 * m[:, 0]) & (m[:, 2] > 8 * m[:, 1]) & (l[:, 1] > 4 * l[:, 0]) & (l[:, 2] > 8 * l[:, 1]); D[:, 1:, 0] += X * y3[:, None] * vd; E[:, 1:, 0] += X * y2[:, None] * ve; m, l = sv(D[k]), sv(E[k]); a, b = np.log(l[:, 0] / m[:, 0]), np.log(l[:, 1] / m[:, 1]); return "%3.0f %3.0f" % tuple(1000 * ((a * b < 0) & (np.minimum(abs(a), abs(b)) > np.log(f))).mean() for f in (1.1, 1.5))
CASES = [("LFLFLFFF", "01", "48_7.4", .705, .916, .105), ("LFLFFFF", "11", "36_7.4", .834, .651, .105), ("FFFFFL", "11", "38_10.8", .863, .431, .06), ("LFLFFFF", "01", "36_7.4", .651, .651, .105), ("LLFLFFFF", "01", "36_7.4", .357, .736, .105)]
for run, chi, tag, l0, l1, lo in CASES:
    z = Fi.load("T_%s/time_%s_%s_d.pkl" % (run, chi, tag), "T_%s/time_%s_%s_e.pkl" % (run, chi, tag)); td, te, C0, p, n, d4, _, ac, co, _ = Fi.tables(z, l0, l1, lo, False); d, e = np.array(co["d"]), np.array(co["e"]); N = np.linalg.norm; a00 = abs(td[0, 0]); between = np.degrees(np.arccos(min(1, abs(d @ e) / N(d) / N(e))))
    print("%s, %s | the corners, over the size with the step: %.1f X in d, %.1f X in e; %.0f degrees between them" % (" ".join(run), chi, N(d) / a00, N(e) / a00, between), flush=True)
    if (run, chi) not in (("LFLFFFF", "01"), ("LLFLFFFF", "01")): continue
    vd, ve = 1j * d, 1j * e; r = np.radians
    for X in (.001, .003, .01):
        for wide in (2, 3): print("     X %.3f, laws over %d powers of ten, in a thousand by more than 1.1 and 1.5: as they are %s | both turned by 30, 60, 90, 120, 150 degrees: %s | that of e alone by 30, 60, 90: %s" % (X, wide, noes(td, te, vd, ve, X, wide), "  ".join(noes(td, te, turn(vd, r(t)), turn(ve, r(t)), X, wide) for t in (30, 60, 90, 120, 150)), "  ".join(noes(td, te, vd, turn(ve, r(t)), X, wide) for t in (30, 60, 90))), flush=True)
