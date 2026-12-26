"""M136, questions 1 and 2, on L^k F L F F F F for k = 1 to 4 (rows.json, made by shapes_of_rows.py). The ring that the add leaves alone, there is one in each half of the double run; what it is worth, round after round, for the partings; and what ALL other ways are worth at the very most, up to the time 1: those that keep space's sense and those that turn it over.   python3 the_others_too.py [longest way, 3.2]"""
import sys, json
import numpy as np
import one_alone as O, where_the_sign_is_heard as W
rows = json.load(open("rows.json")); longest = float(sys.argv[1]) if len(sys.argv) > 1 else 3.2; u, q = np.polynomial.legendre.leggauss(160)
def times(l, end=1.0, shift=0.):
    """int over dT / T^3 up to end of exp(- shift T - l^2 / 4 T) / sqrt(4 pi T)"""
    lo = np.log(np.minimum(l, 1) ** 2 / 400); hi = np.log(end); T = np.exp(lo[:, None] + (u + 1) / 2 * (hi - lo[:, None])); return ((q / 2 * (hi - lo[:, None])) * np.exp(-shift * T - l[:, None] ** 2 / 4 / T) / np.sqrt(4 * np.pi * T) / T ** 2).sum(1)
def force(l, x): return 3 * times(l, shift=1.) + 2 * np.cos(x) * times(l)
def matter(l, x): return 2 * times(l, shift=1.) + 2 * np.cos(x) * times(l) + 2 * times(l, shift=4.) + 4 * np.cos(x) * times(l, shift=3.) + 2 * np.cos(2 * x) * times(l)
def rounds(l, x, five, n=60):
    """the ring gone round 1, 2, ... n times, both ways"""
    j = np.arange(1, n + 1); p = np.exp(2j * np.pi * np.outer(j, five)); w = 2 * l / (2 * (np.cosh(j * l) - np.cos(j * x))); return w * (force(j * l, j * x) * (np.abs(p.sum(1)) ** 2 - 1) - 2 * matter(j * l, j * x) * np.prod(1 + p, 1).real)
part = {"no phase": [0] * 5, "a sign on two": [0, 0, 0, .5, .5], "a sign on four": [0, .5, .5, .5, .5], "a fifth each": [.2] * 5}
for run, (X, sg) in rows.items():
    k = len(run) - 6; O.FOUND[run] = ([complex(*z) for z in X], tuple(sg)); D, m, reach, a, b = W.closed_ways(run, longest); l, x, s = a["l"], np.arccos(np.clip(a["cos"], -1, 1)), a["share"]; l0 = l.min(); x0 = x[l.argmin()]; j = np.round(l / l0); mine = (np.abs(l - j * l0) < 2e-4 * j) & (np.abs(np.cos(j * x0) - np.cos(x)) < 2e-3 * j); one = rounds(l0, x0, [0] * 5)
    rest = ~mine; w = s * l / (2 * (np.cosh(l) - np.cos(x))); keep = (w * (24 * np.abs(force(l, x)) + 64 * np.abs(matter(l, x))))[rest]; lb = b["l"]; over = b["share"] * lb / (2 * np.sinh(lb)) * 3 * times(lb, shift=1.) * 24; band = lambda y, z: "%.0f, last quarter of it %.0f" % (z.sum(), z[y > longest - .8].sum())
    print("%-10s the ring %.5f, %.2f degrees; %.1f copies of it in the lists (2 rings, 2 ways round: 4) | the others: shortest that keeps space's sense %.3f, that turns it over %.3f | at the very most, up to the time 1: keeping %s; turning over %s" % (run, l0, np.degrees(x0), s[mine & (j == 1)].sum() / l0, l[rest].min(), lb.min(), band(l[rest], keep), band(lb, over)), flush=True)
    print("           one ring, up to the time 1: " + "; ".join("%s %.3g (first round %.3g, second %.3g)" % (nm, (r := rounds(l0, x0, v)).sum(), r[0], r[1]) for nm, v in part.items()), flush=True)
z7 = sum(1 / n ** 7 for n in range(1, 2000)); br = lambda v, n: 5 * (abs(sum(np.exp(2j * np.pi * n * np.array(v)))) ** 2 - 1) - 24 * np.prod(1 + np.exp(2j * np.pi * n * np.array(v))).real
print("the theorem's number with all rounds in it, sum of bracket(n) / n^7: " + "; ".join("%s %.2f (first round alone %.2f)" % (nm, sum(br(v, n) / n ** 7 for n in range(1, 400)), br(v, 1)) for nm, v in part.items()))
