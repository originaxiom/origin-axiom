"""M166: the corners of the d- and the u-table on Q's two bendings, the other one and the lone one, by the force and by what gives mass going round (signs as mended, relays/sm_M153_P979/corner_right_sign.py), on L F L F L F F F with 01 alone.  The second family turns into the third by the angle between the two corners taken whole.
python3 what_turns_them.py LETTER_DIR light_block.json"""
import sys, pickle, itertools, json
import numpy as np
d_, fz = sys.argv[1:3]; sys.argv = ["x"]
import corner as C, by_time as BT, second_kind as K2
from moved import whole, SET
run, chi = "LFLFLFFF", "01"; tag, l0, l1, _ = C.CASES[run, chi]; z = pickle.load(open("%s/lt_%s_%s.pkl" % (d_, run, chi), "rb")); T = z["T"]; pn = np.linalg.norm(z["row_d"]); rt = z["vol"] ** .5; Zb = json.load(open(fz))["%s %s" % (run, chi)]; re = lambda v: (lambda u: u.real / np.linalg.norm(u.real))(v / (lambda t: t / abs(t))(v[np.abs(v).argmax()])); VA = np.array([complex(*x) for x in Zb["VA"]]).reshape(2, 2); other, lone = re(VA[:, 0]), re(VA[:, 1])
G = dict(mm=("mm4", "mms"), h10=("hs",), h5=("hp",), C10=("mixs4", "mixss"), C5=("mixp4", "mixps")); W = {"d": (BT.EVEN["d"], BT.ODD["d"]), "u": (K2.U["even"], K2.U["odd"])}; q = pickle.load(open("T_%s/time_%s_%s_d.pkl" % (run, chi, tag), "rb")); tf = np.array(q["Ts"]); P = q["out"]["d"][1]
F = [(lo, hi, n) for lo, hi, n in itertools.product((.15, .18, .22), (.33, .41, .52), (2, 3)) if np.sum((T >= lo * .999) & (T <= hi * 1.001)) >= n and np.sum((tf >= lo * .999) & (tf <= hi * 1.001)) >= n]; res = {}
for kind in "du":
    ce, co = W[kind]; no = yes = 0
    for k, names in G.items(): e, o = (sum(P[ev, n] for n in names)[:, 0, 1:] for ev in ("even", "odd")); no = no + (ce[k] + co[k]) * (e + o) / 2; yes = yes + (ce[k] - co[k]) * (e - o) / 2
    res[kind, "X"] = np.array([[whole(tf, no[:, i], yes[:, i], 0., 0., l0, l1, lo, **dict(SET, hi=hi, n=n))[0] for i in (0, 1)] for lo, hi, n in F]) / pn
    for law, nm in (("u", "U"), ("y", "Y"), ("n", "N")):
        if law not in C.W[kind]: res[kind, nm] = 0 * res[kind, "X"]; continue
        out = []
        for lo, hi, n in F:
            t = np.zeros(2, complex)
            for part, (wo, we) in C.W[kind][law].items():
                s = -1 if part in ("LA", "LS") else 1
                for i in (0, 1): e, o = z[C.KEY[part]][i]["+"], z[C.KEY[part]][i]["-"]; v = whole(T, s * (we + wo) * (e + o) / 2, s * (we - wo) * (e - o) / 2, 0., 0., l0, l1, lo, **dict(SET, hi=hi, n=n))[0]; t[i] += np.conj(v) if part in ("VS", "LS") else v
            out.append(t / pn / (rt * pn) ** 2)
        res[kind, nm] = np.array(out)
ph = (lambda t: t / abs(t))(np.median(res["d", "X"].imag, 0) @ other * 1j); f = lambda v: "%+.3f (%+.3f to %+.3f)" % (np.median(v), v.min(), v.max())
print("not in one phase: at the most %.1e" % max(np.abs((v / ph).imag).max() for v in res.values()))
for kind in "du":
    for nm in "XUYN":
        v = (res[kind, nm] / ph).real
        if np.abs(v).max(): print("   corner of %s, times %s: towards the other %s | towards the lone one %s | angle by itself %s" % (kind, nm, f(v @ other), f(v @ lone), f(np.arctan((v @ lone) / (v @ other)))))
rng = np.random.default_rng(166); best = []; S = rng.dirichlet([.4] * 4, 40000)
for i in range(len(F)): c = {k: sum(S[:, j, None] * (res[k, nm][i] / ph).real[None] for j, nm in enumerate("XUYN")) for k in "du"}; a = {k: np.arctan2(c[k] @ lone, c[k] @ other) for k in "du"}; w = np.abs((a["d"] - a["u"] + np.pi / 2) % np.pi - np.pi / 2); best.append((w.max(), S[w.argmax()], np.median(w), np.quantile(w, .99)))
print("the second with the third, the angle between the two corners: by the force alone %s" % f(np.array([np.arctan(((res["d", "X"][i] / ph).real @ lone) / ((res["d", "X"][i] / ph).real @ other)) - np.arctan(((res["u", "X"][i] / ph).real @ lone) / ((res["u", "X"][i] / ph).real @ other)) for i in range(len(F))])))
print("   whatever the four strengths: middle draw %.4f, 99 in 100 below %.4f, the largest of all %.4f at X : U : Y : N = %s" % (np.median([b[2] for b in best]), max(b[3] for b in best), max(b[0] for b in best), np.round(max(best, key=lambda b: b[0])[1], 2)))
C0 = np.array(Zb["C"]); print("heaviest with second by the count: C(other)/C(lone) = %.3f times lightest over heaviest d;  0.0647 V C(other)/p = %.3f times r X/a^3" % (abs(C0[0, 0] / C0[1, 1]), .0647 * Zb["vol"] / 2 * abs(C0[0, 0]) / pn))
# the way round with two differences (THE_THIRD.md): what stands along the row where the bendings meet, towards the other one and the lone one of Q, over the heaviest, times X a a r; d less u turns the heaviest
y = pickle.load(open("%s/third_%s_%s.pkl" % (d_, run, chi), "rb")); pu = z["row_d"] / pn; blk = {}
for kind in "du":
    ce, co = W[kind]; no = yes = 0
    for k, names in G.items(): e, o = (sum(y["out"]["d"][1][ev, n] for n in names) for ev in ("even", "odd")); no = no + (ce[k] + co[k]) * (e + o) / 2; yes = yes + (ce[k] - co[k]) * (e - o) / 2
    blk[kind] = np.array([np.conj(pu) @ np.array([[whole(y["T"], no[:, i, j], yes[:, i, j], 0., 0., l0, l1, lo, **dict(SET, hi=hi, n=n))[0] for j in (0, 1)] for i in (0, 1)]) / pn for lo, hi, n in F]); p2 = (lambda t: t / abs(t))(np.median(blk[kind].imag, 0)[np.abs(np.median(blk[kind].imag, 0)).argmax()] * 1j); v = np.abs(blk[kind]); print("   two differences by the way round, %s: heaviest with second %.2f (%.2f to %.2f), with third %.2f (%.2f to %.2f), times X a a r" % (kind, *(g(v @ np.abs(w)) if False else g(np.abs(blk[kind] @ w)) for w in (other, lone) for g in (np.median, np.min, np.max))))
S2 = S[(S[:, 0] + S[:, 1] > .2)]; big = []
for i in range(len(F)): c = {k: sum(S2[:, j, None] * (res[k, nm][i] / ph).real[None] for j, nm in enumerate("XUYN")) for k in "du"}; a = {k: np.arctan2(c[k] @ lone, c[k] @ other) for k in "du"}; w = np.abs((a["d"] - a["u"] + np.pi / 2) % np.pi - np.pi / 2); big.append(w.max())
print("second with third as long as the force and the u-kinds make a fifth of the four: at the most %.3f (middle setting %.3f)" % (max(big), np.median(big)))
