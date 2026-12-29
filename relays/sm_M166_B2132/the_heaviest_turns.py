"""M168: how much the heaviest d-kind turns into the two others (T), beside the lightest over the heaviest (L), for each thing that breaks the charge.  Inside the space: the block C, so R = |C p| / |c across . C . p across|, p the row, c the d-table's corner (the force's).  At the two points: the block of the light waves' values there; and matter's own term that turns the label, from relays/sm_M148_B2126/by_that_door_run.txt (kept numbers).
python3 the_heaviest_turns.py LETTER_DIR"""
import sys, pickle, itertools
import numpy as np
d_ = sys.argv[1]; sys.argv = ["x"]
import corner as C, by_time as BT
from moved import whole, SET
from going_round import TW
G = dict(mm=("mm4", "mms"), h10=("hs",), h5=("hp",), C10=("mixs4", "mixss"), C5=("mixp4", "mixps")); f = lambda x: "%.2f (%.2f to %.2f)" % (np.median(x), min(x), max(x)); perp = lambda v: np.array([-v[1], v[0]]) / np.linalg.norm(v); real = lambda v: (v / (lambda t: t / abs(t))(v.ravel()[np.abs(v).argmax()])).real
for (run, chi), (tag, l0, l1, _) in C.CASES.items():
    long_ = run == "FFFFFL"; los = (.075, .09) if long_ else (.15, .18, .22); his = (.18, .29) if long_ else (.33, .41, .52); a = pickle.load(open("%s/lt_%s_%s.pkl" % (d_, run, chi), "rb")); p = real(a["row_d"]); C0 = real(a["C"].T); pn = np.linalg.norm(p); ph = p / pn                         # C0[A, B]
    q = pickle.load(open("T_%s/time_%s_%s_d.pkl" % (run, chi, tag), "rb")); tf = np.array(q["Ts"]); P = q["out"]["d"][1]; ce, co = BT.EVEN["d"], BT.ODD["d"]; no = yes = 0
    for k, names in G.items(): e, o = (sum(P[ev, n] for n in names)[:, 0, 1:] for ev in ("even", "odd")); no = no + (ce[k] + co[k]) * (e + o) / 2; yes = yes + (ce[k] - co[k]) * (e - o) / 2
    R, Rp = [], []
    # the block at the points: values of the light waves there, joined as along the history
    ya, yb, ys = (q[k] for k in ("ya", "yb", "ys")); Ct = np.zeros((2, 2), complex)
    for i in (0, 1):
        for j in (0, 1): Ct[i, j] = np.einsum("pa,aib,pi,pb->", yb[:, j].conj(), TW[1.5, 1.5, 2, 2], np.einsum("pa,ia->pi", ys[:, 0], __import__("fields").vector()), ya[:, i])
    Ct = real(Ct)
    for lo, hi, n in itertools.product(los, his, (2, 3)):
        if np.sum((tf >= lo * .999) & (tf <= hi * 1.001)) < n: continue
        c = real(np.array([whole(tf, no[:, i], yes[:, i], 0., 0., l0, l1, lo, **dict(SET, hi=hi, n=n))[0] for i in (0, 1)])); R.append(np.linalg.norm(C0 @ ph) / abs(perp(c) @ C0 @ perp(p))); Rp.append(np.linalg.norm(Ct @ ph) / abs(perp(c) @ Ct @ perp(p)))
    print("%-9s %s | inside the space: T over L = %s | by a term with labels alike at the points: %s   [block along the history, over the row %s; at the points %s]" % (run, chi, f(R), f(Rp), np.round(C0 / pn, 2).tolist(), np.round(Ct / np.abs(Ct).max(), 2).tolist()))
