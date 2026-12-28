"""WHAT_SOMEBODY_NEEDS_FOR_THE_CORNER.md, point 6 in both readings: the corners |c|/|p| of d and e, first reading (- D D - 2), second (d d* + d* d of a one-form).     python3 other_reading_sum.py TIMES other.json ...      TIMES: the folder with T_RUN/time_...pkl of by_time.py"""
import sys, json, pickle
import numpy as np
import by_time as BT
from moved import whole, SET
CASES = {("LFLFLFFF", "01"): ("48_7.4", .705, .916, (.09, .105, .125)), ("FFFFFL", "11"): ("38_10.8", .863, .431, (.05, .06, .075)), ("LFLFFFF", "11"): ("36_7.4", .834, .651, (.09, .105, .125)), ("LFLFFFF", "01"): ("36_7.4", .651, .651, (.09, .105, .125)), ("LLFLFFFF", "01"): ("36_7.4", .357, .736, (.09, .105, .125))}
G = dict(mm=("mm4", "mms"), h10=("hs",), h5=("hp",), C10=("mixs4", "mixss"), C5=("mixp4", "mixps")); cx = lambda a: np.array(a)[..., 0] + 1j * np.array(a)[..., 1]
def ways(kind, piece, keys):
    no = yes = 0
    for k in keys: e, o = (piece(ev, k) for ev in ("even", "odd")); no = no + (BT.EVEN[kind][k] + BT.ODD[kind][k]) * (e + o) / 2; yes = yes + (BT.EVEN[kind][k] - BT.ODD[kind][k]) * (e - o) / 2
    return no, yes
for f in sys.argv[2:]:
    z = json.load(open(f)); run, chi = z["run"], z["chi"]; tag, l0, l1, los = CASES[run, chi]; Tn = np.array(z["T"]); line = []
    for kind in "de":
        q = pickle.load(open("%s/T_%s/time_%s_%s_%s.pkl" % (sys.argv[1], run, chi, tag, kind), "rb")); P = q["out"][kind][1]; T = np.array(q["Ts"]); pn = np.linalg.norm(q["out"]["d"][0][1:, 0]) if kind == "d" else np.linalg.norm(q["out"]["e"][0][0, 1:]); pick = (lambda A: A[:, 0, 1:]) if kind == "d" else (lambda A: A[:, 1:, 0])
        a = ways(kind, lambda ev, k: pick(sum(P[ev, n] for n in G[k])) / pn, G); b = ways(kind, lambda ev, k: cx(z["pieces"]["%s new %s" % (kind, ev)])[:, :, 0 if k == "h10" else 1], ("h10", "h5")); S = lambda t, w, lo, hi: np.array([whole(t, w[0][:, j], w[1][:, j], 0., 0., l0, l1, lo, **dict(SET, hi=hi))[0] for j in (0, 1)]); r = []
        for lo in los:
            for hi in (.2, .29): A, B = S(T, a, lo, hi), S(Tn, b, lo, hi); r.append((np.linalg.norm(A), np.linalg.norm(A + B), np.linalg.norm(B)))
        r = np.array(r); m = np.median(r, 0); line.append("%s: %.2f, and %.2f (%.2f to %.2f); the new term by itself %.2f" % (kind, m[0], m[1], r[:, 1].min(), r[:, 1].max(), m[2])); globals()["_" + kind] = m
    print("%-9s %s | %s | m2 : l2 = %.3f, and %.3f" % (run, chi, " | ".join(line), _d[0] / _e[0], _d[1] / _e[1]))
