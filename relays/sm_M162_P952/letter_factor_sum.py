"""M162, second half: the three numbers of EXPECT_FACTOR.md from the sums of letter_factor.py.   python3 letter_factor_sum.py FILE.pkl ..."""
import sys, pickle, itertools
import numpy as np
files = sys.argv[1:]; sys.argv = ["x"]
import corner as C
from moved import whole, SET
for f in files:
    z = pickle.load(open(f, "rb")); run, chi, T, X = z["run"], z["chi"], z["T"], z["X"]; tag, l0, l1, _ = C.CASES[run, chi]; long_ = run == "FFFFFL"; los = (.075, .09, .105) if long_ else (.15, .18, .22); his = (.18, .29) if long_ else (.33, .41, .52); fits = [(lo, hi, n) for lo, hi, n in itertools.product(los, his, (2, 3)) if np.sum((T >= lo * .999) & (T <= hi * 1.001)) >= n]
    g = lambda nm, ch, parts: sum(c * np.real(X[nm, ch][k]) for k, c in parts.items()); F1 = dict(Z=.5, L=1., K=1.); F2 = dict(Z=.5, L=1., V=1.)
    def pair(parts, wa, wb):
        """weights on A+, A-, B+, B-: as even and odd in the sign, (+ and -)/2"""
        ev, od = {}, {}
        for nm in "AB": p, m = g(nm, "+", parts), g(nm, "-", parts); ev[nm], od[nm] = (p + m) / 2, (p - m) / 2
        return sum(q * ev[nm] for nm, (x, y) in (("A", wa), ("B", wb)) for q in [x + y]), sum((x - y) * od[nm] for nm, (x, y) in (("A", wa), ("B", wb)))
    print("== %s, %s (waves to %s)), V over Z without the sign at T = 0.15: %+.2f, %+.2f" % (run, chi, z["top"], *(np.interp(.15, T, np.real(X[n_, "+"]["V"] + X[n_, "-"]["V"]) / np.real(X[n_, "+"]["Z"] + X[n_, "-"]["Z"])) for n_ in "AB")))
    for name, parts, wa, wb in (("d- and e-kinds'", F1, (2, 0), (-2, 0)), ("u-kinds'", F2, (-2, -1), (3, 0)), ("neutral ones'", F2, (0, 1), (-1, 0))):
        no, yes = pair(parts, wa, wb); v = np.array([whole(T, no, yes, 0., 0., l0, l1, lo, **dict(SET, hi=hi, n=n))[0] for lo, hi, n in fits]); each = []
        for k in parts: a, b = pair({k: parts[k]}, wa, wb); each.append("%s %+.2f" % (k, np.median([whole(T, a, b, 0., 0., l0, l1, lo, **dict(SET, hi=hi, n=n))[0] for lo, hi, n in fits])))
        print("   by the %-16s %+.2f (%+.2f to %+.2f)   of it %s | R at T = 0.15, 0.27, 0.52, 1.3, 7: %s" % (name + ":", np.median(v), v.min(), v.max(), ", ".join(each), " ".join("%+.3f" % np.interp(t, T, no + yes) for t in (.15, .27, .52, 1.3, 7.))))
