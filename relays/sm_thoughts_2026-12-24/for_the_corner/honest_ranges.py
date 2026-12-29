"""SIDE_BY_SIDE.md: what the letter fills (M153) and the third kind (THE_THIRD.md) with ranges that do not lean on the times at which the sharp end of the list of waves is felt: short times from 0.15 or 0.18 on (F F F F F L, waves to 10.8: 0.075 or 0.09), the shape of the shortest ways below with two or three terms.     python3 honest_ranges.py LETTER_DIR   (lt_RUN_chi.pkl, third_RUN_chi.pkl; T_RUN/ here)"""
import sys, pickle, itertools
import numpy as np
d_ = sys.argv[1]; sys.argv = ["x"]
import corner as C
from moved import whole, SET
from third_line import ways
perp = lambda v: np.array([-np.conj(v[1]), np.conj(v[0])]) / np.linalg.norm(v)
for (run, chi), (tag, l0, l1, _) in C.CASES.items():
    long_ = run == "FFFFFL"; los = (.075, .09) if long_ else (.15, .18); his = (.18, .29) if long_ else (.33, .41, .52); a = pickle.load(open("%s/lt_%s_%s.pkl" % (d_, run, chi), "rb")); pn = np.linalg.norm(a["row_d"]); rt = a["vol"] ** .5; out = []
    fits = [(lo, hi, n) for lo, hi, n in itertools.product(los, his, (2, 3)) if np.sum((a["T"] >= lo * .999) & (a["T"] <= hi * 1.001)) >= n]
    for kind in "deu":
        for law, parts in C.W[kind].items():
            if law == "n": continue
            r = []
            for lo, hi, n in fits:
                t = np.zeros(2, complex)
                for name, (co, ce) in parts.items():
                    for i in (0, 1): e, o = a[C.KEY[name]][i]["+"], a[C.KEY[name]][i]["-"]; q = whole(a["T"], (ce + co) * (e + o) / 2, (ce - co) * (e - o) / 2, 0., 0., l0, l1, lo, **dict(SET, hi=hi, n=n))[0]; t[i] += np.conj(q) if name in ("VS", "LS") else q
                r.append(np.linalg.norm(t) / pn / (rt * pn) ** 2)
            out.append("%s by %s %.1f (%.1f to %.1f)" % (kind, law, np.median(r), min(r), max(r)))
    print("%-9s %s | the letter: %s" % (run, chi, ", ".join(out)))
    z = pickle.load(open("%s/third_%s_%s.pkl" % (d_, run, chi), "rb")); T = z["T"]; R = {}
    for kind in "de":
        q = pickle.load(open("T_%s/time_%s_%s_%s.pkl" % (run, chi, tag, kind), "rb")); tf = np.array(q["Ts"]); cn, cy = ways(q["out"][kind][1], kind, (lambda A: A[:, 0, 1:]) if kind == "d" else (lambda A: A[:, 1:, 0])); bn, by = ways(z["out"][kind][1], kind, lambda A: A); r = []
        for lo, hi, n in fits:
            c = np.array([whole(tf, cn[:, i], cy[:, i], 0., 0., l0, l1, lo, **dict(SET, hi=hi, n=n))[0] for i in (0, 1)]); B = np.array([[whole(T, bn[:, i, j], by[:, i, j], 0., 0., l0, l1, lo, **dict(SET, hi=hi, n=n))[0] for j in (0, 1)] for i in (0, 1)]); r.append(abs((perp(a["row_d"]) @ B @ perp(c)) if kind == "d" else (perp(c) @ B @ perp(a["row_e"]))) / pn)
        R[kind] = np.array(r)
    m = R["d"] / R["e"]; print("             the third: d %.2f (%.2f to %.2f), e %.2f (%.2f to %.2f) X q q r; m1 : l1 %.2f (%.2f to %.2f)" % (*(f(R[k]) for k in "de" for f in (np.median, np.min, np.max)), np.median(m), m.min(), m.max()))
