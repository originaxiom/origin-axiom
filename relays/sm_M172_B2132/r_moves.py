"""M172: by how much what goes round once moves R on L F L F L F F F, sign 01.  R is the other entry over the lone one of the light block of d; so what counts is what goes round does to the one less what it does to the other, each beside the entry itself.
Sums by time: the force's from drive_t.py (T_<run>/), the letter's from letter_factor.py for the lone entry and for the other one, letter_by_time.py's (lt) and the two differences' (third) for sections 4 and 5.
python3 r_moves.py light_block.json LONE.pkl OTHER.pkl lt.pkl third.pkl"""
import sys, json, pickle, itertools
import numpy as np
fz, f1, f0, fl, f3 = sys.argv[1:6]; sys.argv = ["x"]
import corner as C, final as Fi, by_time as BT, second_kind as K2
from moved import whole, SET
run, chi = "LFLFLFFF", "01"; tag, l0, l1, _ = C.CASES[run, chi]; Zb = json.load(open(fz))["%s %s" % (run, chi)]; real = lambda v: (lambda u: u.real / np.linalg.norm(u.real))(v / (lambda t: t / abs(t))(v[np.abs(v).argmax()]))
VA, VB = (np.array([complex(*x) for x in Zb[k]]).reshape(2, 2) for k in ("VA", "VB")); a_, b_ = (np.array([real(M[:, i]) for i in (0, 1)]) for M in (VA, VB)); show = (.15, .18, .22, .27, .33, .52, .9, 2., 7.)
def summed(name, T, no, yes, Rinf=0.):
    """int dT/T (no + yes), Rinf taken off above T = 1.  no: all ways alike; yes: the ways with the sign.  Below the first time used, the shape that the shortest ways prescribe"""
    v = [whole(T, no, yes, Rinf, 0., l0, l1, lo, **dict(SET, hi=hi, n=n))[0] - Rinf * np.euler_gamma for lo, hi, n in itertools.product((.15, .18, .22), (.33, .41, .52), (2, 3)) if np.sum((T >= lo * .999) & (T <= hi * 1.001)) >= n]
    print("   %-62s %+6.1f (%+.1f to %+.1f) | at T = %s: %s" % (name, np.median(v), min(v), max(v), " ".join("%g" % x for x in show), " ".join("%+.2f" % np.interp(x, T, no + yes) for x in show))); return np.array([np.median(v), min(v), max(v)])
z = Fi.load("T_%s/time_%s_%s_d.pkl" % (run, chi, tag), "T_%s/time_%s_%s_e.pkl" % (run, chi, tag)); T = np.array(z["Ts"]); td, md, hd = Fi.split(z, "d"); C0 = a_ @ td[1:, 1:].T.imag @ b_.T; pn = np.linalg.norm(td[1:, 0].real); size = abs(td[0, 0])
print("R at one place %.4f / %.4f = %.4f; the row %.4f; size with step %.4f" % (abs(C0[0, 0]), abs(C0[1, 1]), abs(C0[0, 0] / C0[1, 1]), pn, size))
one = lambda q, i: np.einsum("a,tab,b->t", a_[i], q[:, 1:, 1:].transpose(0, 2, 1).imag, b_[i]) / C0[i, i]
print("1. The force, times X"); summed("other less lone", T, one(md, 0) - one(md, 1), one(hd, 0) - one(hd, 1))
q = {0: pickle.load(open(f0, "rb")), 1: pickle.load(open(f1, "rb"))}; t = q[0]["T"]
def piece(i, terms):
    """i: 0 other, 1 lone. terms: (leg A = ten with the sign or B = the five-bar's bending, key, weight by the letter with the sign, without)"""
    no = yes = 0
    for nm, key, m, p in terms: x, y = (np.real(q[i]["X"][nm, ch][key]) for ch in "+-"); no = no + (m + p) * (x + y) / 2; yes = yes + (p - m) * (x - y) / 2
    return np.array([no, yes])
legs = lambda A, B, s=-1: [(nm, k, s * c * w[0], s * c * w[1]) for nm, w in (("A", A), ("B", B)) for k, c in (("Z", .5), ("L", 1.)) if any(w)]
u = legs((1, 2), (0, 0)) + [("A", "V", -1, -2)]; n = legs((0, 0), (0, 1)) + [("B", "V", 0, -1)]
print("2. What gives mass, times the square of the weight of the heaviest over 4 pi v"); summed("u-kinds, U: other less lone", t, *(piece(0, u) - piece(1, u))); summed("neutral ones, N': other less lone", t, *(piece(0, n) - piece(1, n)))
own = legs((1, 1), (2, 2)); parts = [("legs, other less lone", piece(0, own) - piece(1, own), -.5), ("break on the five-bar's leg, other (d less u)", piece(0, [("B", "K", -2, 0)]), 0.), ("break on the legs, lone, taken off", -piece(1, [("A", "K", -1, -1), ("B", "K", -2, -2)]), 0.), ("what goes between the legs of u, other, taken off", -piece(0, [("B", "V", -1, -1), ("A", "V", 0, 2)]), -1.)]
print("3. The d-kinds' own number, Y; it runs on below the history by - 3/2 for each factor e in T, taken off from T = 1"); [summed(nm, t, *v, Rinf=r) for nm, v, r in parts]; summed("Y, all", t, *sum(v for _, v, _ in parts), Rinf=-1.5)
lt = pickle.load(open(fl, "rb")); print("4. A break of a 1/2 with a 1/2, y11 beside y33: comes in by the corner, size with step over the other entry = %.2f for each 1 of the corner; by the force %.1f X, by what gives mass %.1f U, %.1f Y, %.1f N'. If both breaks are the label's own turning, times %.2f" % (size / abs(C0[0, 0]), 6.0 * size / abs(C0[0, 0]), *(k * size / abs(C0[0, 0]) for k in (4.2, 8.5, 1.3)), (4 / 15) ** .5 / (2 / 1.5) ** .5))
E_ = {(nm, ch): np.array([[lt[nm][i][j][ch] for j in (0, 1)] for i in (0, 1)]) for nm in ("E(A;B)", "E(B;A)") for ch in "+-"}; tl = lt["T"]; rel = {k: [np.einsum("i,ijt,j->t", VA[:, i].conj(), v, VB[:, i]) / (Zb["vol"] * pn ** 2 * abs(C0[i, i])) for i in (0, 1)] for k, v in E_.items()}
ph = lambda v: v * np.conj(v[np.abs(v).argmax()]) / abs(v[np.abs(v).argmax()]); big = lambda nm, i, m, p: abs(summed("   on a leg, %s, %s entry, letter %d with the sign %d without" % (nm, ("other", "lone")[i], m, p), tl, *[np.real(ph((m * rel[nm, "-"][i] + p * rel[nm, "+"][i]) + 0j)) if k == 0 else 0 * tl for k in (0, 1)])[0]); [big(*x) for x in (("E(B;A)", 0, 2, 0), ("E(A;B)", 1, 1, 1), ("E(B;A)", 1, 2, 2))]
z3 = pickle.load(open(f3, "rb")); G = dict(mm=("mm4", "mms"), h10=("hs",), h5=("hp",), C10=("mixs4", "mixss"), C5=("mixp4", "mixps")); W = {"d": (BT.EVEN["d"], BT.ODD["d"]), "u": (K2.U["even"], K2.U["odd"])}; V = lt["vol"] / 2; B = {}
for kind in "du":
    ce, co = W[kind]; P = z3["out"]["d"][1]; no = yes = 0
    for k, names in G.items(): e, o = (sum(P[ev, x] for x in names) for ev in ("even", "odd")); no = no + (ce[k] + co[k]) * (e + o) / 2; yes = yes + (ce[k] - co[k]) * (e - o) / 2
    for i in (0, 1): v = [np.einsum("a,tab,b->t", b_[i], w, a_[i]) for w in (no, yes)]; f = lambda w: np.real(w) if np.abs(np.real(w)).max() > np.abs(np.imag(w)).max() else np.imag(w); B[kind, i] = np.median([whole(z3["T"], f(v[0]), f(v[1]), 0., 0., l0, l1, lo, **dict(SET, hi=hi, n=n_))[0] for lo in (.15, .18) for hi in (.33, .41, .52) for n_ in (2, 3) if np.sum((z3["T"] >= lo * .999) & (z3["T"] <= hi * 1.001)) >= n_])
s = {k: B[k] / (.0647 * V * abs(C0[k[1], k[1]])) for k in B}; print("5. Two differences by the way round, beside the count that the force makes of them, times a^5: in d, other %+.1f, lone %+.1f; in u, other %+.1f. So R moves by at the most %.1f a^5 (all in one direction %.1f a^5)" % (s["d", 0], s["d", 1], s["u", 0], max(abs(s["d", 0] - s["u", 0] + x * s["d", 1]) for x in (1, -1)), abs(s["d", 0]) + abs(s["u", 0]) + abs(s["d", 1])))
