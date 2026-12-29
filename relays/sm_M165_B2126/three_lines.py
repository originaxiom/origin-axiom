"""M165: three lines for L F L F L F F F, sign 01: what goes round does to each of the three pairs, log(d over e) at the size of the curving.
1. the force, for the lone light pair (known: 8.6 X) and for the heaviest; 2. the letter, for the heaviest, its growth at short times taken off (letter_on_heaviest.py).   python3 three_lines.py light_block.json heaviest.pkl"""
import sys, json, pickle, itertools
import numpy as np
fz, fh = sys.argv[1:3]; sys.argv = ["x"]
import corner as C, final as Fi
from moved import whole, SET
GE = np.euler_gamma; run, chi = "LFLFLFFF", "01"; tag, l0, l1, _ = C.CASES[run, chi]; Zb = json.load(open(fz))["%s %s" % (run, chi)]; re = lambda v: (lambda u: u.real / np.linalg.norm(u.real))(v / (lambda t: t / abs(t))(v[np.abs(v).argmax()])); VA, VB = (np.array([complex(*x) for x in Zb[k]]).reshape(2, 2) for k in ("VA", "VB")); a_, b_ = (np.array([re(M[:, i]) for i in (0, 1)]) for M in (VA, VB))
z = Fi.load("T_%s/time_%s_%s_d.pkl" % (run, chi, tag), "T_%s/time_%s_%s_e.pkl" % (run, chi, tag)); T = np.array(z["Ts"]); td, md, hd = Fi.split(z, "d"); te, me, he = Fi.split(z, "e"); HA, HB, HS = z["HA"], z["HB"], z["HS"][0, 0]; c = 7 / 64 * 6 / 5; C0 = td[1:, 1:].T.imag; p = td[1:, 0].real; pe = te[0, 1:].real
fits = lambda t: [(lo, hi, n) for lo, hi, n in itertools.product((.15, .18, .22), (.33, .41, .52), (2, 3)) if np.sum((t >= lo * .999) & (t <= hi * 1.001)) >= n]; f = lambda v: "%+.1f (%+.1f to %+.1f)" % (np.median(v), min(v), max(v))
def force(name, no, yes, tree, R0):
    v = np.array([whole(T, no, yes, -3 * tree, R0 * tree, l0, l1, lo, **dict(SET, hi=hi, n=n))[0] for lo, hi, n in fits(T)]) / tree + 3 * GE; R = (no + yes) / tree; print("   the force, %-22s e less d %s X, so log(d over e) %s X | R at T = 0.105, 0.15, 0.27, 0.52, 1.3, 7: %s | log part at the points %+.3f" % (name, f(v), f(-v), " ".join("%+.2f" % np.interp(t, T, R) for t in (.105, .15, .27, .52, 1.3, 7.)), R0)); return -v
four = [(-x[:, 1:, 1:] - y[:, 1:, 1:].transpose(0, 2, 1)).imag for x, y in ((me, md), (he, hd))]; ha, hb, cc = a_ @ HA @ a_.T, b_ @ HB @ b_.T, a_ @ C0 @ b_.T
for nm, i in (("the lightest (lone):", 1), ("the other light one:", 0)): force(nm, *(np.einsum("a,tab,b->t", a_[i], x, b_[i]) for x in four), cc[i, i], c * (hb[i, i] - ha[i, i]))
row = [(np.einsum("ti,i->t", x[:, 0, 1:].real, pe) / (pe @ pe) - np.einsum("ti,i->t", y[:, 1:, 0].real, p) / (p @ p)) for x, y in ((me, md), (he, hd))]; force("the heaviest:", *row, 1., c * (hb[0, 0] - HS))
# the letter on the heaviest pair
q = pickle.load(open(fh, "rb")); t, X = q["T"], q["X"]; g = lambda nm, ch, w: sum(k * np.real(X[nm, ch][n_]) for n_, k in w.items()); F1, F2 = dict(Z=.5, L=1.), dict(Z=.5, L=1., V=1.); k0 = .25 / (Zb["p"] ** 2 * (4 * np.pi) ** 1.5)
ev = lambda nm, n_: np.real(X[nm, "+"][n_] + X[nm, "-"][n_]) / 2; print("   the letter, both signs' middle, over the short way's %.4f T^(-3/2): own leg of the step, of the bending; between, from either side" % k0); print("      T " + " ".join("%6.3f" % x for x in t[:10])); [print("      %s " % nm + " ".join("%6.2f" % x for x in y[:10])) for nm, y in (("Z step   ", ev("A", "Z") / (k0 * t ** -1.5)), ("Z bending", ev("B", "Z") / (k0 * t ** -1.5)), ("V step   ", ev("A", "V") / (k0 * t ** -1.5)), ("V bending", ev("B", "V") / (k0 * t ** -1.5)))]
def letter(name, w, F, Rinf, grow):
    """w: (A+, A-, B+, B-); grow: how many k0 T^(-3/2)"""
    pl = {nm: (g(nm, "+", F), g(nm, "-", F)) for nm in "AB"}; no = sum((w[2 * i] + w[2 * i + 1]) * (pl[nm][0] + pl[nm][1]) / 2 for i, nm in enumerate("AB")); yes = sum((w[2 * i] - w[2 * i + 1]) * (pl[nm][0] - pl[nm][1]) / 2 for i, nm in enumerate("AB")); no = no - grow * k0 * t ** -1.5; out = []
    for lo, hi in itertools.product((.105, .15, .18), (.33, .52)):
        s = (t >= lo * .999) & (t <= hi * 1.001); M = np.stack([t[s] ** -.5, np.ones(s.sum()), t[s] ** -.5 * np.exp(-l0 ** 2 / 4 / t[s])], 1); co = np.linalg.lstsq(M, no[s], rcond=None)[0]; My = np.stack([t[s] ** (k - 1.5) * np.exp(-l1 ** 2 / 4 / t[s]) for k in (0, 1)], 1); cy = np.linalg.lstsq(My, yes[s], rcond=None)[0]
        u = np.exp(np.linspace(np.log(.002), np.log(lo), 600)); below = np.trapezoid(co[2] * u ** -.5 * np.exp(-l0 ** 2 / 4 / u) + (u[:, None] ** (np.arange(2) - 1.5) * np.exp(-l1 ** 2 / 4 / u)[:, None]) @ cy, np.log(u)) - 2 * co[0] * lo ** -.5 + co[1] * np.log(lo); k = t >= lo * .999; x = np.log(t[k]); gg = np.linspace(x[0], x[-1], 4001); from_ = np.trapezoid(np.interp(gg, x, (no + yes)[k]), gg) - Rinf * x[-1] + ((no + yes)[-1] - Rinf); grown = grow * k0 * (2 / 3) * lo ** -1.5
        out.append(below + from_ + 0 * grown + (-(2 / 3) * grow * k0 * lo ** -1.5 + (2 / 3) * grow * k0 * lo ** -1.5) - Rinf * GE)
    print("   the letter, the heaviest, by the %-16s grows as %+.1f x %.4f/a^3, and beside that %s | R less the growth at T = 0.105, 0.15, 0.27, 0.52, 1.3, 7: %s" % (name, grow, 2 / 3 * k0, f(out), " ".join("%+.2f" % np.interp(x, t, no + yes) for x in (.105, .15, .27, .52, 1.3, 7.))))
letter("d- and e-kinds':", (2, 0, -2, 0), F1, 0., 1.); letter("u-kinds':", (-2, -1, 3, 0), F2, .75, -1.5); letter("neutral ones':", (0, 1, -1, 0), F2, -.75, .5)
