"""ANOTHER_ROAD.md, section 3: the numbers g, h, m and N of WHERE_THE_SIGN_IS_HEARD.md again, with every closed way summed over all times from nought on, in closed form.
The program of 2026-12-26 began at the time 0.012 and lost what a very short way does before that. Both are printed.     python3 numbers_again.py [longest way] RUN ..."""
import os, sys, time
import numpy as np
from scipy.special import erfc, exp1
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import one_alone as O
import where_the_sign_is_heard as W
from another_road import below


def again(D, a, b, chi, t0, L, begin=0.):
    """g, h, m, N of the sign chi; every way exactly, from the time 'begin' on"""
    c = np.array(chi); da = np.where((a["rec"] @ c) % 2, -2., 0.); db = np.where((b["rec"] @ c) % 2, -2., 0.); th = np.arccos(a["cos"]); wa = da * a["share"] / a["l"] / (2 * (np.cosh(a["l"]) - a["cos"])); wb = db * b["share"] / b["l"] / (2 * np.sinh(b["l"]))
    part = lambda l, m: below(l, t0, m) - (below(l, begin, m) if begin else 0.)
    tt = np.exp(np.linspace(np.log(.05), np.log(t0), 400)); tail = lambda m: np.trapezoid(.5 * erfc((L - 2 * tt) / (2 * np.sqrt(tt))) * np.exp((1 - m) * tt), np.log(tt))
    A = lambda m: (wa * part(a["l"], m)).sum() - tail(m); B = lambda m: (wb * part(b["l"], m)).sum() - tail(m); C = lambda n, m: (wa * 2 * np.cos(n * th) * part(a["l"], m)).sum()
    z = np.array((0, 0)); w0 = [W.slow_waves(D, a, z, n, s, 2.2) for n, s in ((1, -1), (2, 2))]; w1 = [W.slow_waves(D, a, c, n, s, 2.2) for n, s in ((1, 1), (2, 2))]; E = lambda w, m: 2 * exp1(t0 * (w[0] ** 2 + m)).sum(); late = lambda i, m: E(w1[i], m) - E(w0[i], m)
    g0 = -np.euler_gamma - np.log(t0); IV = .5 * (A(1.) + B(1.)); g = g0 - IV + (IV + .5 * C(1, 0.) + .5 * late(0, 0)) / 22; h = g0 + .5 * (A(1.) - B(1.)) + .5 * C(1, 0.) + .5 * late(0, 0)
    m = A(1.) + A(4.) + .5 * C(1, 0.) + C(1, 3.) + .5 * C(2, 0.) + .5 * late(0, 0) + late(0, 3) + .5 * late(1, 0) + exp1(3 * t0)
    k = np.abs(a["l"] - a["l"][da < 0].min()) < 1e-5; one = (wa[k] * (part(a["l"][k], 1.) + part(a["l"][k], 4.) + np.cos(th[k]) * part(a["l"][k], 0.) + 2 * np.cos(th[k]) * part(a["l"][k], 3.) + np.cos(2 * th[k]) * part(a["l"][k], 0.))).sum()
    return np.array([g, h, m, (22 * (h - g) + 268 * m) / 109, one])


if __name__ == "__main__":
    L = float(sys.argv[1])
    for run in sys.argv[2:]:
        t1 = time.time(); D, m, reach, a, b = W.closed_ways(run, L)
        for chi in ((0, 1), (1, 0), (1, 1)):
            if O.after(run, chi) != chi: continue
            s = (a["rec"] @ np.array(chi)) % 2 == 1; new = np.array([again(D, a, b, chi, t0, L) for t0 in (1.6, 2., 2.4)]); old = again(D, a, b, chi, 2., L, .012)
            print("%-9s sign %d%d, shortest way with it %.3f | begun at 0.012: g %.3f h %.3f m %.3f N %.2f | from nought on: g %.3f h %.3f m %.3f N %.2f (by the end: %s) | that one way alone in m: %.2f | G %.2f H %.2f | m as sm3 counts it %.2f, (9/5) of it %.1f" % (run, *chi, a["l"][s].min(), *old[:4], *new[1][:4], " ".join("%.3f" % x for x in np.ptp(new[:, :4], 0)), new[1][4], np.exp(new[1][0] / 2), np.exp(new[1][1] / 2), 4 * new[1][2] / 3, 12 * new[1][2] / 5), flush=True)
