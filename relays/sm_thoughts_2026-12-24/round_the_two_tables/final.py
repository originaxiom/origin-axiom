"""ROUND_THE_TWO_TABLES.md: from the pieces by time to the numbers.   python3 final.py d.pkl e.pkl shortest-without shortest-with [first time used in the fit]
Everything 'over a strength over 4 pi'. Only what the long relation can feel: how the bendings join each other (e less d), how the two rows of the step differ in direction, and the corners where the law puts nothing"""
import sys, pickle, numpy as np
from by_time import EVEN, ODD
from effect import shift
np.set_printoptions(precision=3, suppress=True, linewidth=200); GE = np.euler_gamma
def load(fd, fe):
    a, b = pickle.load(open(fd, "rb")), pickle.load(open(fe, "rb")); a["out"].update(b["out"]); return a
def split(z, kind):
    """the whole of one table by time: (all ways alike, ways with the sign), with the one wave of the force that weighs nothing"""
    t, P = z["out"][kind]; res = {}
    def one(ev, col, light):
        g = lambda k: P[ev, k]; e = np.eye(3)[None] if light else 0; return {"a": [(col["C10"], -.5 * t @ (g("ka4") + g("kas") + e)), (col["C10"], g("mixs4") + g("mixss")), (col["h10"], g("hs"))], "b": [(col["C5"], -.5 * (g("kb4") + g("kbs") + e) @ t), (col["C5"], g("mixp4") + g("mixps")), (col["h5"], g("hp"))], "m": [(col["mm"], g("mm4") + g("mms") + (4 * t if light else 0))]}
    A, B = one("even", EVEN[kind], True), one("odd", ODD[kind], False); mean = sum((x[0] + y[0]) * (x[1] + y[1]) / 2 for k in A for x, y in zip(A[k], B[k])); half = sum((x[0] - y[0]) * (x[1] - y[1]) / 2 for k in A for x, y in zip(A[k], B[k])); return t, mean, half
def integral(Ts, mean, half, Rinf, R0, l0, l1, lo, hi=.29, show=None):
    """int dT/T (R - R0 below 1 - Rinf above 1); below 'lo' the shape that the shortest ways prescribe"""
    f = lambda T, l, n=3: T[:, None] ** (np.arange(n) - 1.5) * np.exp(-l * l / 4 / T)[:, None]; fit = (Ts >= lo * .999) & (Ts <= hi); c0 = np.linalg.lstsq(f(Ts[fit], l0), mean[fit] - R0, rcond=None)[0]; c1 = np.linalg.lstsq(f(Ts[fit], l1), half[fit], rcond=None)[0]
    u = np.exp(np.linspace(np.log(.002), np.log(lo), 400)); below = np.trapezoid(f(u, l0) @ c0 + f(u, l1) @ c1, np.log(u)); k = Ts >= lo * .999; R = (mean + half)[k]; x = np.log(Ts[k]); g = np.linspace(x[0], x[-1], 4001); from scipy.interpolate import CubicSpline
    y = CubicSpline(x, R)(g); above = np.trapezoid(y, g) + R0 * np.log(lo) - Rinf * x[-1] + (R[-1] - Rinf); chk = [(Ts[i], (mean + half)[i], (f(Ts[i:i + 1], l0) @ c0 + f(Ts[i:i + 1], l1) @ c1)[0] + R0) for i in range(len(Ts)) if Ts[i] < lo * .999]; return below + above, below, chk
def tables(z, l0, l1, lo=.105, loud=True):
    Ts = np.array(z["Ts"]); td, md, hd = split(z, "d"); te, me, he = split(z, "e"); HA, HB, HS = z["HA"], z["HB"], z["HS"][0, 0]; c = 7 / 64 * 6 / 5; C0 = td[1:, 1:].T.imag; p = td[1:, 0].real; log4 = c * (C0 @ HB - HA @ C0); res = {}
    four_m, four_h = [(-x[:, 1:, 1:] - y[:, 1:, 1:].transpose(0, 2, 1)).imag for x, y in ((me, md), (he, hd))]; d4 = np.zeros((2, 2)); worst = 0
    for i in (0, 1):
        for j in (0, 1): d4[i, j], b, chk = integral(Ts, four_m[:, i, j], four_h[:, i, j], -3 * C0[i, j], log4[i, j], l0, l1, lo); worst = max(worst, max([abs(q[1] - q[2]) for q in chk if q[0] > .07] + [0])); loud and print("bendings %d %d: tree %.4f | R by time %s | fit below %.3f %s | whole %.3f, of it below %.3f" % (i, j, C0[i, j], np.round((four_m + four_h)[:, i, j], 3), lo, " ".join("%.3f:%.3f/%.3f" % q for q in chk), d4[i, j], b))
    # the direction of the step's row: e's row across p, less d's
    n = np.array([-p[1], p[0]]) / np.linalg.norm(p); row = lambda m, h, who: [(m[:, 0, 1:] if who == "e" else m[:, 1:, 0]).real @ n, (h[:, 0, 1:] if who == "e" else h[:, 1:, 0]).real @ n]; across = {}
    for who, m, h, w in (("d", md, hd, 18 / 5 * 0 - 0), ("e", me, he, 0)):
        r = row(m, h, who); lg = 7 / 64 * ((12 / 5 if who == "d" else 18 / 5) * (HB @ p) @ n); across[who], b, chk = integral(Ts, r[0], r[1], 0., lg, l0, l1, lo); loud and print("row of the step in %s, across its direction (the row itself is %.4f long): R %s | whole %.3f, below %.3f, log %.3f" % (who, np.linalg.norm(p), np.round(r[0] + r[1], 3), across[who], b, lg))
    corner = {}
    for who, m, h in (("d", md, hd), ("e", me, he)):
        v = np.zeros(2)
        for j in (0, 1): q = [(x[:, 0, 1 + j] if who == "d" else x[:, 1 + j, 0]).imag for x in (m, h)]; v[j], b, chk = integral(Ts, q[0], q[1], 0., 0., l0, l1, lo); loud and print("corner of %s, bending %d: R %s | whole %.3f, below %.3f" % (who, j, np.round(q[0] + q[1], 3), v[j], b))
        corner[who] = v
    return td, te, C0, p, n, d4, log4, across, corner, worst
def two(td, te, C0, p, n, d4, across, corner, only=None):
    """what the long relation feels, as corrections to the two tables (rows as in going_round): all differences put on the e-table"""
    dd, de = np.zeros((3, 3), complex), np.zeros((3, 3), complex); on = lambda k: only is None or k in only
    if on("bendings"): de[1:, 1:] = -1j * d4
    if on("row"): de[0, 1:] = n * across["e"]; dd[1:, 0] = n * across["d"]
    if on("corners"): dd[0, 1:] = 1j * corner["d"]; de[1:, 0] = 1j * corner["e"]
    return dd, de
if __name__ == "__main__":
    z = load(sys.argv[1], sys.argv[2]); l0, l1 = float(sys.argv[3]), float(sys.argv[4]); lo = float(sys.argv[5]) if len(sys.argv) > 5 else .105; td, te, C0, p, n, d4, log4, across, corner, worst = tables(z, l0, l1, lo)
    # to the strengths as they are given in the theory below, at the size of the curving: R at long times is the ordinary slide
    d4m = d4 + 3 * GE * C0; al = (d4m * C0).sum() / (C0 ** 2).sum(); print("bendings, e less d, at the size of the curving: %.2f times the table itself, and beside it %s (the table is %s)" % (al, np.round(d4m - al * C0, 3).tolist(), np.round(C0, 3).tolist()))
    q = lambda x: "middle %6.1f, half of them between %6.1f and %6.1f, nine in ten between %6.1f and %6.1f" % tuple(np.quantile(x, (.5, .25, .75, .05, .95)))
    for wide in (0., .5, 1.):
        print("law's numbers over %.1f powers of ten. log rho over a strength over 4 pi:" % wide)
        for name, only in (("all", None), ("bendings", ("bendings",)), ("row of the step", ("row",)), ("corners", ("corners",))): dd, de = two(td, te, C0, p, n, d4m, across, corner, only); x = shift(td, te, dd, de, wide, K=3000, X=1e-5, differences=True); print("   %-16s %s" % (name, q(x[np.isfinite(x)])))
    one = np.zeros((3, 3), complex); one[1:, 1:] = te[1:, 1:]; x = shift(td, te, one * 0, one, .5, K=500, X=1e-5, differences=True); print("check: bendings of e larger by one part: log rho %.4f (%.4f to %.4f)" % tuple(np.quantile(x, (.5, .02, .98))))
