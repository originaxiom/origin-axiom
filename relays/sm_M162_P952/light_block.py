"""M162: what the letter puts into the light pair in going round, for d, for e, and unlike, from the sums of letter_by_time.py, with short times begun where the sharp end of the list of waves is no longer felt (SIDE_BY_SIDE.md).
In weights: the addition to an entry of the light block is  U a b/(16 pi pi v v) times h,  U the weight of size with step, a and b those of the rows of d and of e, v the value.  h_d = E(A;B)- + E(A;B)+ - 2 [E(B;A)- + E(B;A)+],  h_e = E(A;B)- + 3 E(A;B)+ - 2 E(B;A)-  (A bendings with the sign, B without; the letter with the sign -, without +).
The neutral ones' leg: - E(B;A)+ in d, + E(A;B)- in e, times the weights of the neutral ones.   python3 light_block.py LETTER_DIR [out.json]"""
import sys, pickle, itertools, json
import numpy as np
d_ = sys.argv[1]; dest = sys.argv[2] if len(sys.argv) > 2 else None; sys.argv = ["x"]
import corner as C
from moved import whole, SET
OWN = {("LFLFLFFF", "01"), ("FFFFFL", "11"), ("LFLFFFF", "11")}; out = {}
for (run, chi), (tag, l0, l1, _) in C.CASES.items():
    z = pickle.load(open("%s/lt_%s_%s.pkl" % (d_, run, chi), "rb")); T = z["T"]; long_ = run == "FFFFFL"; los = (.075, .09, .105) if long_ else (.15, .18, .22); his = (.18, .29) if long_ else (.33, .41, .52); fits = [(lo, hi, n) for lo, hi, n in itertools.product(los, his, (2, 3)) if np.sum((T >= lo * .999) & (T <= hi * 1.001)) >= n]
    p = z["row_d"]; pn = np.linalg.norm(p); s = abs(z["size_step"]); rt2 = z["vol"]; VB = np.array([np.conj(p) / pn, [-p[1] / pn, p[0] / pn]]).T                       # B: along the row, across it
    C0 = z["C"].T @ VB                                                                                       # [a, b]
    # A: across what the row's wave meets, so that on an own reverse the block falls apart
    q = C0[:, 1] / np.linalg.norm(C0[:, 1]); VA = np.array([[-np.conj(q[1]), np.conj(q[0])], q]).T; Cb = VA.conj().T @ C0; res = []
    for lo, hi, n in fits:
        I = {}
        for nm in ("E(A;B)", "E(B;A)"):
            for lab, ce, co in (("+", 1, 0), ("-", 0, 1)):
                M = np.array([[whole(T, (ce + co) * (z[nm][i][j]["+"] + z[nm][i][j]["-"]) / 2, (ce - co) * (z[nm][i][j]["+"] - z[nm][i][j]["-"]) / 2, 0., 0., l0, l1, lo, **dict(SET, hi=hi, n=n))[0] for j in (0, 1)] for i in (0, 1)]); I[nm + lab] = VA.conj().T @ M @ VB / (rt2 * s * pn ** 2)
        d = I["E(A;B)-"] + I["E(A;B)+"] - 2 * (I["E(B;A)-"] + I["E(B;A)+"]); e = I["E(A;B)-"] + 3 * I["E(A;B)+"] - 2 * I["E(B;A)-"]; res.append((d, e, -I["E(B;A)+"], I["E(A;B)-"]))
    ph = Cb[1, 1] / abs(Cb[1, 1]); R = np.array(res) / ph; Cr = Cb / ph; off = np.abs(R.imag).max()
    med, lo_, hi_ = np.median(R.real, 0), R.real.min(0), R.real.max(0); un = R.real[:, 0] - R.real[:, 1]; f = lambda k, i, j: "%+.2f (%+.2f to %+.2f)" % (med[k, i, j], lo_[k, i, j], hi_[k, i, j]); g = lambda i, j: "%+.2f (%+.2f to %+.2f)" % (np.median(un[:, i, j]), un[:, i, j].min(), un[:, i, j].max())
    print("== %s, %s%s | size with step %.4f, row %.4f, the block at one place (along, across the row): %s; not real by %.0e" % (run, chi, ", its own reverse" if (run, chi) in OWN else "", s, pn, np.round(Cr.real, 4).tolist(), off))
    for nm, i in (("the lone entry", 1), ("the other one ", 0)): print("   %s: h_d %s, h_e %s | unlike %s | neutral leg: d %s, e %s" % (nm, f(0, i, i), f(1, i, i), g(i, i), f(2, i, i), f(3, i, i)))
    print("   off the diagonal: h_d %s %s, h_e %s %s" % (f(0, 0, 1), f(0, 1, 0), f(1, 0, 1), f(1, 1, 0)))
    out["%s %s" % (run, chi)] = dict(s=s, p=pn, vol=float(rt2), C=Cr.real.tolist(), h_d=med[0].tolist(), h_e=med[1].tolist(), n_d=med[2].tolist(), n_e=med[3].tolist(), h_d_all=R.real[:, 0].tolist(), h_e_all=R.real[:, 1].tolist(), VA=[[complex(x).real, complex(x).imag] for x in VA.ravel()], VB=[[complex(x).real, complex(x).imag] for x in VB.ravel()])
if dest: json.dump(out, open(dest, "w"))
