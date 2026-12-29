"""M153, section 2, mended: the corner that what gives mass fills by going round, with the legs of the letter coming in with a minus (EXPECT_FACTOR.md of M162).  Short times from 0.15 on (F F F F F L: 0.075).  Second over heaviest = | X c + U k_u + Y k_y + N k_n |, U, Y, N the squares of the weights of the heaviest u-kind, d- or e-kind and neutral one over 4 pi v; all beside the direction of the force's corner, and across it.
python3 corner_right_sign.py LETTER_DIR      (lt_RUN_chi.pkl; T_RUN/ here)"""
import sys, pickle, itertools
import numpy as np
d_ = sys.argv[1]; sys.argv = ["x"]
import corner as C, by_time as BT, second_kind as K2
from moved import whole, SET
LEG = ("LA", "LS"); K = dict(mm=("mm4", "mms"), h10=("hs",), h5=("hp",), C10=("mixs4", "mixss"), C5=("mixp4", "mixps"))
for (run, chi), (tag, l0, l1, _) in C.CASES.items():
    long_ = run == "FFFFFL"; los = (.075, .09, .105) if long_ else (.15, .18, .22); his = (.18, .29) if long_ else (.33, .41, .52); z = pickle.load(open("%s/lt_%s_%s.pkl" % (d_, run, chi), "rb")); T = z["T"]; pn = np.linalg.norm(z["row_d"]); rt = z["vol"] ** .5; print("== %s, %s" % (run, chi))
    fits = lambda t: [(lo, hi, n) for lo, hi, n in itertools.product(los, his, (2, 3)) if np.sum((t >= lo * .999) & (t <= hi * 1.001)) >= n]
    for kind in "deu":
        if kind == "u": cu = C.COR[run, chi]; tf = np.array(cu["T"]); no, yes = K2.split(cu["pieces"], K2.U); no, yes = 1j * no.T, 1j * yes.T; pk = np.linalg.norm(cu["at_once_p"])
        else:
            pk = pn
            q = pickle.load(open("T_%s/time_%s_%s_%s.pkl" % (run, chi, tag, kind), "rb")); tree, piece = q["out"][kind]; tf = np.array(q["Ts"]); ce, co = BT.EVEN[kind], BT.ODD[kind]; ent = (lambda A: [A[:, 0, 1 + i] for i in (0, 1)]) if kind == "d" else (lambda A: [np.conj(A[:, 1 + i, 0]) for i in (0, 1)]); no, yes = np.zeros((2, len(tf)), complex), np.zeros((2, len(tf)), complex)
            for k, names in K.items(): e, o = (np.array(ent(sum(piece[ev, x] for x in names))) for ev in ("even", "odd")); no += (ce[k] + co[k]) * (e + o) / 2; yes += (ce[k] - co[k]) * (e - o) / 2
        c = np.array([[whole(tf, no[i], yes[i], 0., 0., l0, l1, lo, **dict(SET, hi=hi, n=n))[0] for i in (0, 1)] for lo, hi, n in fits(tf)]); c = c[len(c) // 2] / pk; u = c / np.linalg.norm(c); line = ["force %.1f" % np.linalg.norm(c)]
        for law, name in (("u", "u-kinds'"), ("y", "d- and e-kinds'"), ("n", "neutral ones'")):
            if law not in C.W[kind]: continue
            res = {}
            for sign in (+1, -1):
                r = []
                for lo, hi, n in fits(T):
                    t = np.zeros(2, complex)
                    for nm, (wo, we) in C.W[kind][law].items():
                        s = sign if nm in LEG else 1
                        for i in (0, 1): e, o = z[C.KEY[nm]][i]["+"], z[C.KEY[nm]][i]["-"]; v = whole(T, s * (we + wo) * (e + o) / 2, s * (we - wo) * (e - o) / 2, 0., 0., l0, l1, lo, **dict(SET, hi=hi, n=n))[0]; t[i] += np.conj(v) if nm in ("VS", "LS") else v
                    r.append(t / pn / (rt * pn) ** 2)
                r = np.array(r); al = (r @ u.conj()).real; ac = np.linalg.norm(r - (r @ u.conj())[:, None] * u[None], axis=1); res[sign] = "%+.1f (%+.1f to %+.1f)" % (np.median(al), al.min(), al.max()) + (", across %.1f" % np.median(ac))
            line.append("%s: %s  [with the old sign %s]" % (name, res[-1], res[1].split(",")[0]))
        print("   %s: %s" % (kind, " | ".join(line)))
