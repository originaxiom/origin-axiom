"""M150: the law has nothing for the bendings with the bendings. Then d = [y11 a, y13 p; y31 X cd, 0], e = [y11 a, y13 X ce; y31 p, 0]: what the force makes by going once round, on the five computed cases. Every number below is free of how the law's pieces are counted.
Runs beside round_the_two_tables/final.py, with the sums by time (drive_t.py) in T_<run>/.     python3 by_the_force.py"""
import numpy as np
import final as Fi
from moved import whole, SET
CASES = [("LFLFLFFF", "01", "48_7.4", .705, .916, (.09, .105, .125)), ("FFFFFL", "11", "38_10.8", .863, .431, (.05, .06, .075)), ("LFLFFFF", "11", "36_7.4", .834, .651, (.09, .105, .125)), ("LFLFFFF", "01", "36_7.4", .651, .651, (.09, .105, .125)), ("LLFLFFFF", "01", "36_7.4", .357, .736, (.09, .105, .125))]; N = np.linalg.norm; rng = np.random.default_rng(150); K = 60000; keep = {}
for run, chi, tag, l0, l1, los in CASES:
    z = Fi.load("T_%s/time_%s_%s_d.pkl" % (run, chi, tag), "T_%s/time_%s_%s_e.pkl" % (run, chi, tag)); got = []
    for hi in (.15, .2, .3):
        s = dict(SET, hi=hi); Fi.integral = lambda T_, a_, b_, Ri, R0_, x_, y_, lo_, hi=None, show=None: whole(T_, a_, b_, Ri, R0_, x_, y_, lo_, **s)
        for lo in los: td, te, C0, p, n, d4, _, ac, co, _ = Fi.tables(z, l0, l1, lo, False); d, e, pd, pe = np.array(co["d"]), np.array(co["e"]), td[1:, 0], te[0, 1:]; got.append((N(d) / N(pe), N(e) / N(pd), N(pd) * N(d) / (N(pe) * N(e)), N(pd) / N(pe), d, e, td, te))
    mid = got[4]; sp = lambda k: "%.2f (%.2f to %.2f)" % (mid[k], min(g[k] for g in got), max(g[k] for g in got)); keep[run, chi] = mid
    print("%-9s %s | m2 m3 : l2 l3 = %s | with y(1/2,1/2) = 0 as well: m2 : l3 = %s X, l2 : m3 = %s X | the rows of d and e are counted alike to %.0e" % (run, chi, sp(2), sp(0), sp(1), abs(mid[3] - 1)), flush=True)
print("tables at random (laws over two powers of ten, any phases), with a rest h in the block beside what the force makes of the second kind: m2 m3 : l2 l3 over its number, one, five, nine of ten below; and the lightest over the second")
sv = lambda M: np.linalg.svd(M, compute_uv=False); law = lambda: 10 ** rng.uniform(-2, 0, K) * np.exp(2j * np.pi * rng.uniform(size=K)); X = 1e-3
for (run, chi), (_, _, want, _, d, e, td, te) in list(keep.items())[:3]:
    y11, y13, y31 = law(), law(), law()
    for h in (0., .01, .1, 1.):
        D, E = np.zeros((K, 3, 3), complex), np.zeros((K, 3, 3), complex); D[:, 0, 0] = y11 * td[0, 0]; D[:, 0, 1:] = y13[:, None] * td[1:, 0]; D[:, 1:, 0] = X * 1j * y31[:, None] * d; E[:, 0, 0] = y11 * te[0, 0]; E[:, 0, 1:] = y31[:, None] * te[0, 1:]; E[:, 1:, 0] = X * 1j * y13[:, None] * e
        rest = h * sv(D)[:, 1] / N(td[1:, 1:], 2); D[:, 1:, 1:] = rest[:, None, None] * td[1:, 1:].T; E[:, 1:, 1:] = rest[:, None, None] * te[1:, 1:]; m, l = sv(D), sv(E); r = m[:, 0] * m[:, 1] / (l[:, 0] * l[:, 1]) / want; q = lambda x: " ".join("%.3f" % v for v in np.quantile(x, (.1, .5, .9))); print("   %-9s %s h %.2f | %s | d %s, e %s" % (run, chi, h, q(r), q(m[:, 2] / m[:, 1]), q(l[:, 2] / l[:, 1])))
