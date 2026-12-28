"""adds the runs of on_the_leg.py: by whole time T, and summed over dT/T from 0.05 to 0.4 (the trapezoid; ends count half).     python3 add_up.py run.txt"""
import re, sys
import numpy as np
R = {}; cur = None; num = re.compile(r"([+-]\d\.\d+)([+-]\d\.\d+)i\((\d\.\d+)\)")
for l in open(sys.argv[1]):
    m = re.match(r"(\w+) (\d\d) T (\d\.\d+)", l)
    if m: cur = R.setdefault(m.group(1), {}).setdefault(float(m.group(3)), {}); continue
    v = [(complex(float(a), float(b)) * (1 + .4443j) / 1.0943, float(s)) for a, b, s in num.findall(l)]
    if v: cur[l.split("(")[0].split(",")[0].strip()] = v
nm = ("other-other", "other-lone", "lone-other", "lone-lone")
for run, d in R.items():
    Ts = sorted(d); w = np.array([.5 if i in (0, len(Ts) - 1) else 1. for i in range(len(Ts))]) * np.log(2)
    print("%s | straight back, largest over its error: %.1f; largest %.4f | the rest of the common phase: %.0e" % (run, max(abs(z) / max(s, 1e-4) for T in Ts for z, s in d[T]["straight back"]), max(abs(z) for T in Ts for z, s in d[T]["straight back"]), max(abs(z.imag) for T in Ts for z, s in d[T]["unlike"])))
    for j in (0, 3, 1, 2): z, s = np.array([d[T]["unlike"][j][0].real for T in Ts]), np.array([d[T]["unlike"][j][1] for T in Ts]); print("   unlike, %-11s by T %s: %s | summed %+.2f (%.2f)" % (nm[j], Ts, "  ".join("%+.3f(%.0f)" % (a, 1e3 * b) for a, b in zip(z, s)), z @ w, np.sqrt(((s * w) ** 2).sum())))
print("the whole block, d: E- + E+ (A; B) - 2 [E- + E+ (B; A) turned]; e, turned and with a minus: E- + 3 E+ (A; B) - 2 [E- (B; A) turned]; summed over dT/T")
for run, d in R.items():
    Ts = sorted(d); w = np.array([.5 if i in (0, len(Ts) - 1) else 1. for i in range(len(Ts))]) * np.log(2); val = lambda key, j, k: np.array([[d[T][key][j + 4 * k][0].real, d[T][key][j + 4 * k][1]] for T in Ts]).T
    for j in (0, 3):
        (pa, ea), (pb, eb), (ma, fa), (mb, fb) = (val(key, j, k) for key in ("E+", "E-") for k in (0, 1)); D, E = ma + pa - 2 * (mb + pb), ma + 3 * pa - 2 * mb; eD, eE = (np.sqrt(((np.sqrt(q)) ** 2 * w ** 2).sum()) for q in (fa ** 2 + ea ** 2 + 4 * (fb ** 2 + eb ** 2), fa ** 2 + 9 * ea ** 2 + 4 * fb ** 2)); print("   %-9s %-11s d %+.2f (%.2f)   e %+.2f (%.2f)   e over d %+.2f" % (run, nm[j], D @ w, eD, E @ w, eE, (E @ w) / (D @ w)))
