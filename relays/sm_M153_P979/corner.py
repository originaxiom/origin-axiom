"""M153, 2: the corner that what gives mass fills by going round, for d, e and u, beside the corner that the force fills; and the light block's unlike part again, now with the ways that turn space over.  From the sums by time of letter_by_time.py and drive_t.py.
All in one measure: second kind over the heaviest = | X c + (strength of u)/(16 pi pi) k_u + (strength of y)/(16 pi pi) k_y |, strengths as squares of the weight that the heaviest kind of that term has over the value.     python3 corner.py file.pkl ..."""
import sys, json, pickle
import numpy as np
import by_time as BT, second_kind as K2
from moved import whole, SET
CASES = {("LFLFLFFF", "01"): ("48_7.4", .705, .916, (.09, .105, .125)), ("FFFFFL", "11"): ("38_10.8", .863, .431, (.05, .06, .075)), ("LFLFFFF", "11"): ("36_7.4", .834, .651, (.09, .105, .125)), ("LFLFFFF", "01"): ("36_7.4", .651, .651, (.09, .105, .125)), ("LLFLFFFF", "01"): ("36_7.4", .357, .736, (.09, .105, .125))}
COR = {(c["run"].replace(" ", ""), c["sign"]): c for c in json.load(open("corners.json"))}
# who goes round: with the sign (the doublet), without (the triplet). VB: between the legs, from the bending; VS: from the size; LA: leg of the bending; LS: leg of the size
W = {"d": {"u": dict(VB=(-1, -2), LA=(1, 2)), "y": dict(LA=(1, 1), LS=(2, 2)), "n": dict(VS=(0, -1), LS=(0, 1))},
     "e": {"u": dict(VS=(0, -3), LS=(0, 3)), "y": dict(LS=(2, 0), LA=(1, 3)), "n": dict(VB=(-1, 0), LA=(1, 0))},
     "u": {"u": dict(LA=(1, 2), LS=(2, 1)), "y": dict(VB=(-1, -1), VS=(0, -2), LA=(1, 1), LS=(0, 2))}}
KEY = dict(VB="between, from the bending", VS="between, from the size", LA="leg of the bending with the sign, corner", LS="leg of the size, corner")
for f in (sys.argv[1:] if __name__ == "__main__" else []):
    z = pickle.load(open(f, "rb")); run, chi, Ts = z["run"], z["chi"], z["T"]; tag, l0, l1, los = CASES[run, chi]; rt = z["vol"] ** .5; p = z["row_d"]; pn = np.linalg.norm(p); s = dict(SET, hi=.2)
    def summed(even, odd, ce, co, conj=False):
        """over dT/T, for amplitudes with the letter (or the force) without the sign (even) and with it (odd), weights ce, co; and how it moves with the settings"""
        v = []
        for hi in (.15, .2, .29):
            for lo in los:
                r = [whole(Ts, (ce + co) * (e + o) / 2, (ce - co) * (e - o) / 2, 0., 0., l0, l1, lo, **dict(s, hi=hi))[0] for e, o in zip(even, odd)]; v.append(np.array(r))
        return v[4], max(np.linalg.norm(x - v[4]) for x in v)
    rows = {}
    for kind in "deu":
        for law, parts in W[kind].items():
            tot, err = np.zeros(2, complex), 0.
            for name, (co, ce) in parts.items(): a = z[KEY[name]]; q, e = summed([a[i]["+"] for i in (0, 1)], [a[i]["-"] for i in (0, 1)], ce, co); tot += np.conj(q) if name in ("VS", "LS") else q; err += e      # from the size's side the amplitude is read the other way round
            rows[kind, law] = (tot / pn / (rt * pn) ** 2, err / pn / (rt * pn) ** 2)
    g = pickle.load(open("T_%s/time_%s_%s_d.pkl" % (run, chi, tag), "rb")), pickle.load(open("T_%s/time_%s_%s_e.pkl" % (run, chi, tag), "rb")); force = {}
    for kind, q in zip("de", g):
        tree, piece = q["out"][kind]; tf = np.array(q["Ts"]); ce, co = BT.EVEN[kind], BT.ODD[kind]; ent = (lambda A: [A[:, 0, 1 + i] for i in (0, 1)]) if kind == "d" else (lambda A: [np.conj(A[:, 1 + i, 0]) for i in (0, 1)]); no, yes = np.zeros((2, len(tf)), complex), np.zeros((2, len(tf)), complex)
        for k, names in dict(mm=("mm4", "mms"), h10=("hs",), h5=("hp",), C10=("mixs4", "mixss"), C5=("mixp4", "mixps")).items(): e, o = (np.array(ent(sum(piece[ev, x] for x in names))) for ev in ("even", "odd")); no += (ce[k] + co[k]) * (e + o) / 2; yes += (ce[k] - co[k]) * (e - o) / 2
        T0 = Ts; v = [np.array([whole(tf, no[i], yes[i], 0., 0., l0, l1, lo, **s)[0] for i in (0, 1)]) for lo in los]
        Ts = T0; force[kind] = v[1] / pn
    c = COR[run, chi]; tc = np.array(c["T"]); no, yes = K2.split(c["pieces"], K2.U); force["u"] = 1j * np.array([whole(tc, no[:, j], yes[:, j], 0., 0., l0, l1, los[1], **s)[0] for j in (0, 1)]) / np.linalg.norm(c["at_once_p"])
    print("== %s, %s" % (run, chi))
    for kind in "deu":
        c = force[kind]; u = c / np.linalg.norm(c); print("   %s: the force %.2f X | along it, of the strength over 16 pi pi: %s | across it: %s" % (kind, np.linalg.norm(c), "  ".join("%s %+.3f (%.3f)" % (law, (np.vdot(u, rows[kind, law][0])).real, rows[kind, law][1]) for law in W[kind]), "  ".join("%.3f" % np.linalg.norm(rows[kind, law][0] - np.vdot(u, rows[kind, law][0]).real * u) for law in W[kind])))
    # the light block again: what is in d and not in e, - 2 [E+(A; B) + E+(B; A) turned], and the whole blocks; in the measure of on_the_leg.py (over the size with the step; the law's pieces counted alike)
    if __name__ == "__main__":
        q = np.load("%s.npz" % run) if (run, chi) in (("LFLFLFFF", "01"), ("FFFFFL", "11"), ("LFLFFFF", "11")) else None
        if q is None: continue
        pm = np.linalg.norm(q["p"]); f11, f13 = rt * abs(z["size_step"]) / .7071, rt * pn / (.866 * pm); fac = rt / (f13 ** 2 * f11) / .7071; C0 = z["C"].T; C1 = (C0 / (C0[np.unravel_index(np.abs(C0).argmax(), (2, 2))])).real; pr = (p / p[np.abs(p).argmax()]).real; u, x, vt = np.linalg.svd(C1); i = int(np.argmin(np.abs(vt @ pr))); al, be = np.array([u[:, 1 - i], u[:, i]]), np.array([vt[1 - i], vt[i]]); I = {}
        for nm in ("E(A;B)", "E(B;A)"):
            for lab, ce, co in (("+", 1, 0), ("-", 0, 1)):
                M = np.zeros((2, 2), complex); err = 0
                for a in (0, 1): v, e = summed([z[nm][a][b]["+"] for b in (0, 1)], [z[nm][a][b]["-"] for b in (0, 1)], ce, co); M[a] = v; err = max(err, e)
                I[nm + lab] = al @ M @ be.T * fac, err * fac
        # E(B; A) has the other phase, minus the first (exchange of the two rows); found by the drawing as well
        ph = lambda M: M / (lambda t: t / abs(t))(M.ravel()[np.abs(M).argmax()]); s1 = I["E(B;A)+"][0]; unit_ = (lambda t: t / abs(t))(s1.ravel()[np.abs(s1).argmax()]) * np.sign(1 if abs(s1[0, 0]) > abs(s1[1, 1]) else -1); r = {k: ((M / unit_).real, e) for k, (M, e) in I.items()}
        un = -2 * (r["E(A;B)+"][0] + r["E(B;A)+"][0]); D = r["E(A;B)-"][0] + r["E(A;B)+"][0] - 2 * (r["E(B;A)-"][0] + r["E(B;A)+"][0]); E = r["E(A;B)-"][0] + 3 * r["E(A;B)+"][0] - 2 * r["E(B;A)-"][0]; er = 2 * (r["E(A;B)+"][1] + r["E(B;A)+"][1])
        print("   light block, turned space: unlike other-other %+.2f, lone-lone %+.2f, off %.2f (settings %.2f) | whole block of d %+.2f %+.2f, of e %+.2f %+.2f" % (un[0, 0], un[1, 1], np.abs(un[[0, 1], [1, 0]]).max(), er, D[0, 0], D[1, 1], E[0, 0], E[1, 1]))
