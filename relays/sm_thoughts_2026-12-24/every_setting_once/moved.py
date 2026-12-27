"""EVERY_SETTING_ONCE.md: the last step of ROUND_THE_TWO_TABLES.md and of THE_THREE_U_KINDS.md again, with each setting moved that had never been moved.
Needs the sums by time (round_the_two_tables/drive_t.py) in T_<run>/, and the_three_u_kinds/corners.json."""
import sys, json, itertools
import numpy as np
from scipy.interpolate import CubicSpline
np.set_printoptions(precision=2, suppress=True, linewidth=200)
SET = dict(hi=.29, n=3, start=.002, end="1/T")


def whole(Ts, no, yes, Rinf, R0, l0, l1, lo, hi, n, start, end):
    """int dT/T (R - R0 below 1 - Rinf above 1), as in final.py, with its settings as arguments"""
    f = lambda T, l: T[:, None] ** (np.arange(n) - 1.5) * np.exp(-l * l / 4 / T)[:, None]; fit = (Ts >= lo * .999) & (Ts <= hi * 1.001); c0 = np.linalg.lstsq(f(Ts[fit], l0), no[fit] - R0, rcond=None)[0]; c1 = np.linalg.lstsq(f(Ts[fit], l1), yes[fit], rcond=None)[0]
    u = np.exp(np.linspace(np.log(start), np.log(lo), 600)); below = np.trapezoid(f(u, l0) @ c0 + f(u, l1) @ c1, np.log(u)); k = Ts >= lo * .999; R = (no + yes)[k]; T = Ts[k]
    if end == "1/T from 3.5": T, R = T[:-1], R[:-1]
    last = {"1/T": R[-1] - Rinf, "1/T from 3.5": R[-1] - Rinf, "1/TT": (R[-1] - Rinf) / 2, "nothing": 0.}[end]
    x = np.log(T); g = np.linspace(x[0], x[-1], 4001); return below + np.trapezoid(CubicSpline(x, R)(g), g) + R0 * np.log(lo) - Rinf * x[-1] + last, below, []


MOVES = [("as it is", {})] + [("fit up to %.2f" % h, dict(hi=h)) for h in (.20, .24, .35, .45)] + [("%d terms" % n, dict(n=n)) for n in (2, 4)] + [("shape from %g" % s, dict(start=s)) for s in (.0005, .01)] + [("end %s" % e, dict(end=e)) for e in ("1/T from 3.5", "1/TT", "nothing")]
if __name__ == "__main__":
    if "--u" in sys.argv:
        import second_kind as K
        for c in json.load(open(sys.argv[sys.argv.index("--u") + 1])):
            Ts, p = np.array(c["T"]), np.array(c["at_once_p"]); no, yes = K.split(c["pieces"], K.U); out = []
            for name, mv in MOVES:
                s = dict(SET, **mv); los = [x for x in c["begin"] if np.sum((Ts >= x * .999) & (Ts <= s["hi"] * 1.001)) >= s["n"]]; v = [np.linalg.norm([whole(Ts, no[:, j], yes[:, j], 0., 0., c["shortest_without"], c["shortest_with"], lo, **s)[0] for j in (0, 1)]) / np.linalg.norm(p) for lo in los]; out.append((name, v))
            print("%-14s sign %s | second u-kind over the first, by where the fit begins %s" % (c["run"], c["sign"], c["begin"]))
            for name, v in out: print("     %-20s %s" % (name, " ".join("%.2f" % x for x in v)))
    else:
        import final as Fi
        CASES = [("LFLFLFFF", "01", "48_7.4", .705, .916, (.09, .105, .125)), ("LFLFFFF", "11", "36_7.4", .834, .651, (.09, .105, .125)), ("LFLFFFF", "01", "36_7.4", .651, .651, (.09, .105, .125)), ("LLFLFFFF", "01", "36_7.4", .357, .736, (.09, .105, .125)), ("FFFFFL", "11", "38_10.8", .863, .431, (.05, .06, .075))]
        for run, chi, tag, l0, l1, los in CASES:
            z = Fi.load("T_%s/time_%s_%s_d.pkl" % (run, chi, tag), "T_%s/time_%s_%s_e.pkl" % (run, chi, tag)); print("%-9s sign %s | log rho at the size of the curving over X (middle of 1500 laws; nine in ten within), by where the fit begins %s" % (run, chi, los), flush=True)
            for name, mv in MOVES:
                s = dict(SET, **mv); Fi.integral = lambda Ts, m, h, Ri, R0, a, b, lo, hi=None, show=None: whole(Ts, m, h, Ri, R0, a, b, lo, **s); row = []
                for lo in los:
                    if np.sum((np.array(z["Ts"]) >= lo * .999) & (np.array(z["Ts"]) <= s["hi"] * 1.001)) < s["n"]: row.append("-"); continue
                    td, te, C0, p, n, d4, log4, across, corner, worst = Fi.tables(z, l0, l1, lo, False); d4m = d4 + 3 * Fi.GE * C0; dd, de = Fi.two(td, te, C0, p, n, d4m, across, corner, None); x = Fi.shift(td, te, dd, de, .5, K=1500, X=1e-5, differences=True); x = x[np.isfinite(x)]; q = np.quantile(x, (.05, .5, .95)); row.append("%.2f (%.2f)" % (q[1], (q[2] - q[0]) / 2))
                print("     %-20s %s" % (name, "   ".join(row)), flush=True)
