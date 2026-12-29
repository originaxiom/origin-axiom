"""M164, (b) and (c): the lightest of d, e and u over the heaviest: by the way round with two differences (THE_THIRD.md, the curving's part of the term; now for u as well), and by the count that the force makes at one place.  Short times as in for_the_corner/honest_ranges.py.
python3 which_is_larger.py LETTER_DIR        (lt_RUN_chi.pkl, third_RUN_chi.pkl; T_RUN/ here)"""
import sys, pickle, itertools
import numpy as np
d_ = sys.argv[1]; sys.argv = ["x"]
import corner as C, by_time as BT, second_kind as K2
from moved import whole, SET
G = dict(mm=("mm4", "mms"), h10=("hs",), h5=("hp",), C10=("mixs4", "mixss"), C5=("mixp4", "mixps")); perp = lambda v: np.array([-np.conj(v[1]), np.conj(v[0])]) / np.linalg.norm(v)
W = {"d": (BT.EVEN["d"], BT.ODD["d"]), "e": (BT.EVEN["e"], BT.ODD["e"]), "u": (K2.U["even"], K2.U["odd"])}; f = lambda x: "%.2f (%.2f to %.2f)" % (np.median(x), min(x), max(x))
def ways(piece, kind, ent):
    ce, co = W[kind]; no = yes = 0
    for k, names in G.items(): e, o = (ent(sum(piece[ev, n] for n in names)) for ev in ("even", "odd")); no = no + (ce[k] + co[k]) * (e + o) / 2; yes = yes + (ce[k] - co[k]) * (e - o) / 2
    return no, yes
for (run, chi), (tag, l0, l1, _) in C.CASES.items():
    long_ = run == "FFFFFL"; los = (.075, .09) if long_ else (.15, .18); his = (.18, .29) if long_ else (.33, .41, .52); a = pickle.load(open("%s/lt_%s_%s.pkl" % (d_, run, chi), "rb")); z = pickle.load(open("%s/third_%s_%s.pkl" % (d_, run, chi), "rb")); T = z["T"]; p = a["row_d"]; pn = np.linalg.norm(p); V = a["vol"] / 2; res = {}; loc = {}
    fits = [(lo, hi, n) for lo, hi, n in itertools.product(los, his, (2, 3)) if np.sum((a["T"] >= lo * .999) & (a["T"] <= hi * 1.001)) >= n]
    for kind in "deu":
        src = "e" if kind == "e" else "d"; q = pickle.load(open("T_%s/time_%s_%s_%s.pkl" % (run, chi, tag, src), "rb")); tf = np.array(q["Ts"]); cn, cy = ways(q["out"][src][1], kind, (lambda A: A[:, 0, 1:]) if src == "d" else (lambda A: A[:, 1:, 0])); bn, by = ways(z["out"][src][1], kind, lambda A: A); r, l = [], []
        for lo, hi, n in fits:
            s = dict(SET, hi=hi, n=n); c = np.array([whole(tf, cn[:, i], cy[:, i], 0., 0., l0, l1, lo, **s)[0] for i in (0, 1)]); B = np.array([[whole(T, bn[:, i, j], by[:, i, j], 0., 0., l0, l1, lo, **s)[0] for j in (0, 1)] for i in (0, 1)]); r.append(abs((perp(p) @ B @ perp(c)) if src == "d" else (perp(c) @ B @ perp(a["row_e"]))) / pn); C0 = a["C"]; l.append(abs(perp(p) @ C0 @ perp(c) if src == "d" else perp(c) @ C0.T @ perp(a["row_e"])) / pn)
        res[kind], loc[kind] = np.array(r), np.array(l)
    print("== %s, %s (V %.2f)" % (run, chi, V)); print("   by the way round, over X a a r: d %s, e %s, u %s" % tuple(f(res[k]) for k in "deu"))
    print("   by the count that the force makes at one place, over X r/a^3: d %s, e %s, u none; d over e %s" % (*(f(.0647 * V * loc[k]) for k in "de"), f(loc["d"] / loc["e"])))
    ab = lambda k: (.0647 * V * loc[k] / res[k]) ** .2; print("   both alike at a = %s for d, %s for e; at a = 1/3 of the curving the count is %s times the other for d, %s for e; the u-kinds' lightest over the d-kinds', both beside their heaviest, there: %s" % (f(ab("d")), f(ab("e")), "%.0f" % np.median(.0647 * V * loc["d"] / res["d"] * 243), "%.0f" % np.median(.0647 * V * loc["e"] / res["e"] * 243), "%.4f" % np.median(res["u"] / (.0647 * V * loc["d"]) / 243)))
