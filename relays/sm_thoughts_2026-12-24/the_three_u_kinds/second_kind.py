"""THE_THREE_U_KINDS.md: the second u-kind. What goes a whole way round puts a bending of Q (label 3/2) together with the size of u (label 1/2). The pieces by time are those that were summed for the d- and the e-table (round_the_two_tables/drive_t.py; kept here in corners.json: waves of the force without the sign, 'even', and with it, 'odd'), the weights are those of a ten, a ten and a five (weights.py).
python3 second_kind.py [--d]     (--d: with the weights of the d-table instead: has to give the 'corner of d' of round_the_two_tables/final_*.txt)"""
import sys, json, os
import numpy as np
from scipy.interpolate import CubicSpline
np.set_printoptions(precision=3, suppress=True, linewidth=230)
U = {"even": dict(C5=8 / 5, C10=21 / 10, mm=7 / 5, h10=-7 / 10, h5=1 / 5), "odd": dict(C5=2., C10=3 / 2, mm=1., h10=-1 / 2, h5=1.)}       # C10, h10: the leg of Q; C5, h5: the leg of u
D = {"even": dict(C10=21 / 10, C5=7 / 5, mm=13 / 10, h10=-4 / 5, h5=1 / 10), "odd": dict(C10=3 / 2, C5=1., mm=1 / 2, h10=-1., h5=1 / 2)}
for w in (U, D):
    for x in w.values(): assert abs(x["C10"] - x["mm"] + x["h10"]) < 1e-12 and abs(x["C5"] - x["mm"] - x["h5"]) < 1e-12                       # what a leg has, less what goes from it to the two others, is nothing
KEYS = {"mm": ("mm4", "mms"), "h10": ("hs",), "h5": ("hp",), "C10": ("mixs4", "mixss"), "C5": ("mixp4", "mixps")}
def split(piece, col):
    """by time, parted into the ways round without the sign and those with it: a sum over waves without the sign is (these + those), one over waves with it (these - those)"""
    no, yes = 0, 0
    for k, names in KEYS.items(): e, o = (sum(np.array(piece[ev][n]) for n in names) for ev in ("even", "odd")); no = no + (col["even"][k] + col["odd"][k]) * (e + o) / 2; yes = yes + (col["even"][k] - col["odd"][k]) * (e - o) / 2
    return no, yes
def integral(Ts, no, yes, l0, l1, lo, hi=.29):
    """int dT/T R(T); below lo the shape that the shortest way of each kind prescribes: T^(n - 3/2) exp(- l l/4T), n = 0, 1, 2"""
    f = lambda T, l: T[:, None] ** (np.arange(3) - 1.5) * np.exp(-l * l / 4 / T)[:, None]; fit = (Ts >= lo * .999) & (Ts <= hi); c0, c1 = (np.linalg.lstsq(f(Ts[fit], l), y[fit], rcond=None)[0] for l, y in ((l0, no), (l1, yes))); g = np.exp(np.linspace(np.log(.002), np.log(lo), 500)); below = np.trapezoid(f(g, l0) @ c0 + f(g, l1) @ c1, np.log(g)); k = Ts >= lo * .999; R = no + yes; x = np.log(Ts[k]); z = np.linspace(x[0], x[-1], 4001); above = np.trapezoid(CubicSpline(x, R[k])(z), z) + R[-1]; return below + above, below, [(Ts[i], R[i], (f(Ts[i:i + 1], l0) @ c0 + f(Ts[i:i + 1], l1) @ c1)[0]) for i in range(len(Ts)) if Ts[i] < lo * .999]
if __name__ == "__main__":
    col = D if "--d" in sys.argv else U
    for c in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "corners.json"))):
        Ts, p, C = np.array(c["T"]), np.array(c["at_once_p"]), np.array(c["at_once_C"]); no, yes = split(c["pieces"], col); R = no + yes; b1 = p / np.linalg.norm(p); b2 = np.array([-b1[1], b1[0]]); a2 = b2 @ C; a2 = a2 / np.linalg.norm(a2); a1 = np.array([-a2[1], a2[0]])    # a2: the bending of Q that goes with b2, the bending of u without p
        print("== %s, sign %s | at once, step with the bendings of u: |p| = %.4f%s" % (c["run"], c["sign"], np.linalg.norm(p), "   (WEIGHTS OF THE d-TABLE)" if col is D else "")); print("   T            %s\n   along a2     %s\n   along a1     %s" % (Ts, R @ a2, R @ a1))
        for lo in c["begin"]:
            v = [integral(Ts, no[:, j], yes[:, j], c["shortest_without"], c["shortest_with"], lo) for j in (0, 1)]; q = np.array([x[0] for x in v]); chk = [(v[0][2][i][0], *(np.linalg.norm([v[0][2][i][k], v[1][2][i][k]]) for k in (1, 2))) for i in range(len(v[0][2]))]
            print("   fit from %.3f: size of u with the bendings of Q, by one way round: %s, |q| = %.2f strengths over 4 pi (along a2 %.2f, a1 %.2f; below the fit %.2f) | the second u-kind over the first: %.1f | tried below: %s" % (lo, np.round(q, 3), np.linalg.norm(q), q @ a2, q @ a1, np.linalg.norm([x[1] for x in v]), np.linalg.norm(q) / np.linalg.norm(p), " ".join("%.3f: %.2f for %.2f" % x for x in chk[-2:])))
