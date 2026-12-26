"""the shift of log rho over a strength over 4 pi, at the size of the curving: how it hangs on where the fit begins, and on the law"""
import sys, numpy as np
from final import *
def go(run, chi, l0, l1, los=(.09, .105, .125), tag="36_7.4", K=2500):
    z = load("T_%s/time_%s_%s_d.pkl" % (run, chi, tag), "T_%s/time_%s_%s_e.pkl" % (run, chi, tag)); out = []
    for lo in los: td, te, C0, p, n, d4, log4, across, corner, worst = tables(z, l0, l1, lo, loud=False); dd, de = two(td, te, C0, p, n, d4 + 3 * GE * C0, across, corner); x = shift(td, te, dd, de, .5, K=K, X=1e-5, differences=True); x = x[np.isfinite(x)]; out.append(np.quantile(x, (.5, .05, .95)))
    # without the bulk of the short times: only what the tones themselves carry
    print("%-9s %s %s | fit from %s: %s" % (run, chi, tag, "/".join("%.3f" % x for x in los), "; ".join("%.1f (%.1f to %.1f)" % tuple(q) for q in out)), flush=True); return out
if __name__ == "__main__":
    for a in (("LFLFLFFF", "01", .70501, .916, (.09, .105, .125), "48_7.4"), ("LFLFFFF", "11", .8335, .6513), ("LFLFFFF", "01", .6513, .6513), ("LLFLFFFF", "01", .357, .7363), ("FFFFFL", "11", .8626, .4313)): go(*a)
