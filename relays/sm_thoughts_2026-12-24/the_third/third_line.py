"""THE_THIRD.md: the weight of the third kind, in d and in e: the block that the force makes with the term of two differences, seen across the row p (among the bendings without the sign) and across the force's corner c (among those with it).  Over the heaviest, times X, times the square of the shortest length (curvature - 1), times the strength of the term beside the law's own number.     python3 third_line.py third.pkl letter.pkl ..."""
import sys, pickle
import numpy as np
import by_time as BT
from corner import CASES
from moved import whole, SET
G = dict(mm=("mm4", "mms"), h10=("hs",), h5=("hp",), C10=("mixs4", "mixss"), C5=("mixp4", "mixps")); s0 = dict(SET, hi=.2)
def ways(piece, kind, ent):
    no = yes = 0
    for k, names in G.items(): e, o = (ent(sum(piece[ev, n] for n in names)) for ev in ("even", "odd")); no = no + (BT.EVEN[kind][k] + BT.ODD[kind][k]) * (e + o) / 2; yes = yes + (BT.EVEN[kind][k] - BT.ODD[kind][k]) * (e - o) / 2
    return no, yes
for f, g in zip(sys.argv[1::2], sys.argv[2::2]):
    z, y = pickle.load(open(f, "rb")), pickle.load(open(g, "rb")); run, chi = z["run"], z["chi"]; tag, l0, l1, los = CASES[run, chi]; p = y["row_d"]; pn = np.linalg.norm(p); perp = lambda v: np.array([-np.conj(v[1]), np.conj(v[0])]) / np.linalg.norm(v); out = []
    for hi in (.15, .2, .29):
        for lo in los:
            r = {}
            for kind in "de":
                q = pickle.load(open("T_%s/time_%s_%s_%s.pkl" % (run, chi, tag, kind), "rb")); tf = np.array(q["Ts"]); no, yes = ways(q["out"][kind][1], kind, (lambda A: A[:, 0, 1:]) if kind == "d" else (lambda A: A[:, 1:, 0])); c = np.array([whole(tf, no[:, i], yes[:, i], 0., 0., l0, l1, lo, **s0)[0] for i in (0, 1)])
                no, yes = ways(z["out"][kind][1], kind, lambda A: A); B = np.array([[whole(z["T"], no[:, a, b], yes[:, a, b], 0., 0., l0, l1, lo, **dict(SET, hi=hi))[0] for b in (0, 1)] for a in (0, 1)])
                # d: rows the bendings without the sign (five-bar's opposite), columns those with it; the row p of d is a column there.  e: rows with the sign, columns without
                pd = p if kind == "d" else y["row_e"]; third = (perp(pd) @ B @ perp(c)) if kind == "d" else (perp(c) @ B @ perp(pd)); r[kind] = abs(third) / pn; r[kind + "2"] = np.linalg.norm(c) / pn
            out.append((r["d"], r["e"], r["d"] / r["e"], r["d2"], r["e2"]))
    out = np.array(out); m = out[4]; lo_, hi_ = out.min(0), out.max(0); print("%-9s %s | second over the heaviest: d %.2f X, e %.2f X | third over the heaviest: d %.2f (%.2f to %.2f) X q q, e %.2f (%.2f to %.2f) X q q | m1 : l1 = %.2f (%.2f to %.2f)" % (run, chi, m[3], m[4], m[0], lo_[0], hi_[0], m[1], lo_[1], hi_[1], m[2], lo_[2], hi_[2]))
