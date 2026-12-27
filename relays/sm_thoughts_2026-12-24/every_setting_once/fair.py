"""EVERY_SETTING_ONCE.md: the ranges of its two tables. A setting of the fit is fair if, at the two times just below its beginning (sums that it has not seen), it misses by no more than 1.5 times what the best one with the same beginning misses.
Runs beside round_the_two_tables/final.py and the_three_u_kinds/second_kind.py, with the sums by time (drive_t.py) in T_<run>/.     python3 fair.py corners.json"""
import sys, json
import numpy as np
import final as Fi, second_kind as K
from moved import whole, SET
FITS = [("3 terms to %.2f" % h, dict(hi=h)) for h in (.20, .24, .29, .35, .45)] + [("2 terms to 0.29", dict(n=2)), ("4 terms to 0.29", dict(n=4))]
f = lambda T, l, n: T[:, None] ** (np.arange(n) - 1.5) * np.exp(-l * l / 4 / T)[:, None]
def miss(Ts, no, yes, l0, l1, lo, hi, n):
    k = (Ts >= lo * .999) & (Ts <= hi * 1.001)
    if k.sum() < n: return np.inf
    c0 = np.linalg.lstsq(f(Ts[k], l0, n), no[k], rcond=None)[0]; c1 = np.linalg.lstsq(f(Ts[k], l1, n), yes[k], rcond=None)[0]; t = np.flatnonzero(Ts < lo * .999)[-2:]; return np.linalg.norm(f(Ts[t], l0, n) @ c0 + f(Ts[t], l1, n) @ c1 - no[t] - yes[t]) / np.linalg.norm(no[t] + yes[t])
def say(head, stands, los, value, off):
    best = {lo: min(off[name, lo] for name, _ in FITS) for lo in los}; fair = {(name, lo): value[name, lo] for name, _ in FITS for lo in los if off[name, lo] <= 1.5 * best[lo]}; out = sorted({name for name, _ in FITS for lo in los if off[name, lo] > 1.5 * best[lo]})
    print("%s | as it stands %.2f | fair settings, %d of %d: from %.2f (%s) to %.2f (%s) | not fair somewhere: %s" % (head, stands, len(fair), len(FITS) * len(los), min(fair.values()), "%s, begun at %g" % min(fair, key=fair.get), max(fair.values()), "%s, begun at %g" % max(fair, key=fair.get), ", ".join(out) or "none"), flush=True)
CASES = [("LFLFLFFF", "01", "48_7.4", .705, .916, (.09, .105, .125)), ("LFLFFFF", "11", "36_7.4", .834, .651, (.09, .105, .125)), ("LFLFFFF", "01", "36_7.4", .651, .651, (.09, .105, .125)), ("LLFLFFFF", "01", "36_7.4", .357, .736, (.09, .105, .125)), ("FFFFFL", "11", "38_10.8", .863, .431, (.05, .06, .075))]
print("LOG RHO OVER X")
for run, chi, tag, l0, l1, los in CASES:
    z = Fi.load("T_%s/time_%s_%s_d.pkl" % (run, chi, tag), "T_%s/time_%s_%s_e.pkl" % (run, chi, tag)); Ts = np.array(z["Ts"]); td, md, hd = Fi.split(z, "d"); te, me, he = Fi.split(z, "e"); C0 = td[1:, 1:].T.imag; R0 = 7 / 64 * 6 / 5 * (C0 @ z["HB"] - z["HA"] @ C0); m, h = [(-x[:, 1:, 1:] - y[:, 1:, 1:].transpose(0, 2, 1)).imag.reshape(len(Ts), 4) for x, y in ((me, md), (he, hd))]; val, off = {}, {}
    for name, mv in FITS:
        s = dict(SET, **mv); Fi.integral = lambda T_, a_, b_, Ri, R0_, x_, y_, lo, hi=None, show=None: whole(T_, a_, b_, Ri, R0_, x_, y_, lo, **s)
        for lo in los:
            off[name, lo] = miss(Ts, m - R0.ravel(), h, l0, l1, lo, s["hi"], s["n"])
            if np.isfinite(off[name, lo]): a, b, C, p, n, d4, _, ac, co, _ = Fi.tables(z, l0, l1, lo, False); dd, de = Fi.two(a, b, C, p, n, d4 + 3 * Fi.GE * C, ac, co, None); x = Fi.shift(a, b, dd, de, .5, K=1500, X=1e-5, differences=True); val[name, lo] = np.median(x[np.isfinite(x)])
    say("%-9s %s" % (run, chi), val["3 terms to 0.29", los[1]], los, val, off)
print("THE SECOND U-KIND OVER THE FIRST, OVER X")
for c in json.load(open(sys.argv[1])):
    Ts, p = np.array(c["T"]), np.array(c["at_once_p"]); no, yes = K.split(c["pieces"], K.U); los = [x for x in c["begin"] if x < .13][:5]; val, off = {}, {}
    for name, mv in FITS:
        s = dict(SET, **mv)
        for lo in los:
            off[name, lo] = miss(Ts, no, yes, c["shortest_without"], c["shortest_with"], lo, s["hi"], s["n"])
            if np.isfinite(off[name, lo]): val[name, lo] = np.linalg.norm([whole(Ts, no[:, j], yes[:, j], 0., 0., c["shortest_without"], c["shortest_with"], lo, **s)[0] for j in (0, 1)]) / np.linalg.norm(p)
    say("%-15s %s" % (c["run"], c["sign"]), val["3 terms to 0.29", los[1]], los, val, off)
