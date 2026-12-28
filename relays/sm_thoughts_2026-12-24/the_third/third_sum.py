"""THE_THIRD.md: adds the sums by time of the_third.py over dT/T, with the weights of the force for d and e, and checks the short times.  In the measure: over the size with the step, times X and the square of the shortest length (curvature - 1), for a term as strong as the law's own.     python3 third_sum.py third.pkl letter.pkl ..."""
import sys, json, pickle
import numpy as np
import by_time as BT
from corner import CASES
from moved import whole, SET
G = dict(mm=("mm4", "mms"), h10=("hs",), h5=("hp",), C10=("mixs4", "mixss"), C5=("mixp4", "mixps"))
for f, g in zip(sys.argv[1::2], sys.argv[2::2]):
    z, y = pickle.load(open(f, "rb")), pickle.load(open(g, "rb")); Ts = z["T"]; tag, l0, l1, los = CASES[z["run"], z["chi"]]; a00 = abs(y["size_step"]); C0 = y["C"].T; C = (C0 / (lambda t: t / abs(t))(C0[np.unravel_index(np.abs(C0).argmax(), (2, 2))])).real; p = y["row_d"]; pr = (p / (lambda t: t / abs(t))(p[np.abs(p).argmax()])).real; u, x, vt = np.linalg.svd(C); i = int(np.argmin(np.abs(vt @ pr))); al, be = np.array([u[:, 1 - i], u[:, i]]), np.array([vt[1 - i], vt[i]]); s = dict(SET, hi=.2); print("== %s, %s (first the family that the force's corner feeds, 'other', then the lone one)" % (z["run"], z["chi"])); res = {}
    for kind in "de":
        ce, co = BT.EVEN[kind], BT.ODD[kind]; no = yes = 0
        for k, names in G.items(): e, o = (sum(z["out"][kind][1][ev, n] for n in names) for ev in ("even", "odd")); no = no + (ce[k] + co[k]) * (e + o) / 2; yes = yes + (ce[k] - co[k]) * (e - o) / 2
        rot = (lambda M: np.einsum("bj,Tji,ai->Tab", be, M, al)) if kind == "d" else (lambda M: np.einsum("ai,Tij,bj->Tab", al, M, be)); no, yes = rot(no) / a00, rot(yes) / a00                                                      # rows: the bending with the sign, columns: the one without; other, lone
        ph = (no + yes).ravel()[np.abs(no + yes).argmax()]; ph /= abs(ph); no, yes = no / ph, yes / ph; g_ = lambda T, l: T[:, None] ** (np.arange(3) - 1.5) * np.exp(-l * l / 4 / T)[:, None]; fit = (Ts >= los[1] * .999) & (Ts <= .2); b = Ts < los[1] * .999
        for lab, q, l in (("without the sign", no, l0), ("with it", yes, l1)): j = np.unravel_index(np.abs(q).max(0).argmax(), (2, 2)); v = q[:, j[0], j[1]].real; c = np.linalg.lstsq(g_(Ts[fit], l), v[fit], rcond=None)[0]; print("   %s, ways %-17s largest %.3f | below the fit: there %s, by the shortest way %s" % (kind, lab, np.abs(v).max(), np.round(v[b], 3), np.round(g_(Ts[b], l) @ c, 3)))
        v = np.array([[[whole(Ts, no[:, a, b_], yes[:, a, b_], 0., 0., l0, l1, lo, **dict(s, hi=hi))[0] for b_ in (0, 1)] for a in (0, 1)] for lo in los for hi in (.15, .2, .29)]); res[kind] = v[4]; sp = np.abs(v - v[4]).max(0)
        print("   %s: other-other %s (%.1f), other-lone %s (%.1f), lone-other %s (%.1f), lone-lone %s (%.1f)" % (kind, *sum((["%+.2f%+.2fi" % (v[4][a, b_].real, v[4][a, b_].imag), sp[a, b_]] for a in (0, 1) for b_ in (0, 1)), [])))
    print("   lone-lone, d over e: %.2f | determinant, d over e: %.2f" % (abs(res["d"][1, 1] / res["e"][1, 1]), abs(np.linalg.det(res["d"]) / np.linalg.det(res["e"]))))
