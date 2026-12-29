"""M165: what the letter does to the weight of the heaviest pair (closed step with the bending along the row), in d and not in e, as a factor.  Sums over all waves of the history, by the whole time T, with the waves and rules of letter_by_time.py.
python3 letter_on_heaviest.py RUN chi nq nr top light_block.json out.pkl [T,T,...]"""
import sys, json, pickle, time
import numpy as np
args = sys.argv[1:]; run, chi, nq, nr, top = args[0], args[1], args[2], args[3], args[4]; Tlist = args[7] if len(args) > 7 else ("0.05,0.06,0.075,0.09,0.105,0.125,0.15,0.18,0.22,0.27,0.33,0.41,0.52,0.68,0.9,1.3,2,3.5,7" if run == "FFFFFL" else "0.09,0.105,0.125,0.15,0.18,0.22,0.27,0.33,0.41,0.52,0.68,0.9,1.3,2,3.5,7")
src = open("letter_by_time.py").read(); src = src[:src.index("row = lambda b, a")]; sys.argv = ["x", run, chi, nq, nr, top, Tlist]; exec(src)
from by_time import EX
Zb = json.load(open(args[5]))["%s %s" % (run, chi)]; VA, VB = (np.array([complex(*x) for x in Zb[k]]).reshape(2, 2) for k in ("VA", "VB")); re = lambda v: (lambda u: u.real / np.linalg.norm(u.real))(v / (lambda t: t / abs(t))(v[np.abs(v).argmax()])); qa, qb = re(VA[:, 1]), re(VB[:, 1])
qo = re(VB[:, 0]); A = (.5, 1, M.step); B = (1.5, 2, sum(q * P.bend[:, i] for i, q in enumerate(qo)))      # A: the closed step, class -; B: the bending along the row, class +
meet = lambda b, a: (w[:, None] * b[2].conj() * yuk(b[0], a[0], {a[1]: a[2]}, H)[b[1]]).sum()                     # <b | W(H) a>
ta, tb = np.conj(meet(A, B)), np.conj(meet(B, A)); p2 = Zb["p"] ** 2 * vol; print("%s %s: the row %.4f (kept: %.4f); the two orders %s" % (run, chi, abs(tb), Zb["p"], np.round(ta / tb, 3)))
# the tables turned about and conjugate are themselves (labels): so K and V come in as they stand
assert all(np.allclose(R.LAB[k[1], k[0]], R.LAB[k].conj().transpose(0, 2, 1)) for k in R.LAB)
def own(a, ca, inner):
    ja, sa, ga = a; out = {}
    for ch in "+-": mu, h_ = cls[ch].h; I = cls[mul(ca, ch)].matter[inner]; G = np.abs(rt * with_L(I, yuks(inner, ja, {sa: ga}, h_), w)) ** 2; out[ch] = np.array([(EX(T * mu ** 2, T * I["m"][:, None] ** 2) * G).sum() for T in Ts])
    return out
def heavy_sign(ca, inner, ch, i):
    """a heavy bending by itself: the leg from its one hand into the other over its weight, beside its own leg; has to be of one sign"""
    Ext = cls[ca].matter[1.5]; mu, h_ = cls[ch].h; I = cls[mul(ca, ch)].matter[inner]; L = {s: (Ext["L"][s][:, list(Ext["Li"][s]).index(i)] if i in Ext["Li"][s] else np.zeros((len(w), 2 * s + 1))) for s in Ext["L"]}; o = Ext["U"][:, i]; Rf = {s: np.tensordot(Ext["O"][s].transpose(0, 2, 1), o[Ext["Oi"][s]], 1) for s in Ext["O"]}; Ga, Ge = rt * with_L(I, yuks(inner, 1.5, L, h_), w), rt * with_R(I, yuks(inner, 1.5, Rf, h_), w); m = I["m"][:, None]; T = .15; return (Ge.conj() * E1(T * m ** 2, T * mu ** 2) * m * Ga).sum() / Ext["m"][i], (EX(T * mu ** 2, T * m ** 2) * np.abs(Ga) ** 2).sum()
e_ = cls["-"].matter[1.5]; order_ = np.argsort(e_["m"]); print("heavy bendings by themselves, leg over its weight and own leg at T = 0.15: " + "; ".join("%.2f: %+.1f %+.1f" % (e_["m"][i], x.real, y) for i in order_[[3, 6, 12]] for x, y in [heavy_sign("-", .5, "+", i)]), flush=True)
X = {}
for nm, a, ca, b, cb, t, inner, outer in (("A", A, "-", B, "+", ta, 1.5, .5), ("B", B, "+", A, "-", tb, .5, 1.5)):
    Zz = own(a, ca, inner); L = leg(a, ca, inner, outer, b, cb); V = between(a, ca, inner, outer, b, cb)
    for ch in "+-": X[nm, ch] = dict(Z=Zz[ch] / p2, L=L[ch] / t / p2, V=V[ch] / t / p2)
    print("%s done (%.0f s)" % (nm, time.time() - t0), flush=True)
pickle.dump(dict(run=run, chi=chi, T=Ts, X=X, top=top), open(args[6], "wb"))
