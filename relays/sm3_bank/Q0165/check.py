"""sm3 (fam1-v1-unset-06): banking recomputation for Q0165 (step 5C's audit of frame C's end C05 and channel weight C06),
the parts decidable from its card.

My uniformising end of Q0163 (double precision) and its monodromy (cusp.py: the maximal cusp A = lambda min|c|, the
puncture commutator conjugated to a translation, words up to length 7); L_ell = L_2 + 2 pi (1/ell - 1/2); my frame C at
32 digits with the channel weight N^gamma or truncated (fxw.py).
Readings the card leaves unstated, each the one that gives its numbers: a separation or shift is the largest absolute
difference over the seven outputs; the arc ratios use d_k = L-tilde(1 + k h) - L-tilde(1) along tau = r e^(80 i deg),
h = 1/100; the frame's ell family is based at the card's stated L_0 = 5/2; the Jacobian is by central differences,
h = 1/100.
Plain run: DECISIVE lines, exit 0. --control bases the ell family at the canonical L_2(tau_0) instead; its separations
then miss the card's, exit 1.
"""
import sys, os, warnings
warnings.filterwarnings("ignore")
import numpy as np
import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cusp
import fxw as X

mp.mp.dps = 32
TOL = mp.mpf(10) ** -25


def close(a, b, tol=1e-5):
    return abs(a - b) < tol


def main(control):
    # U1: the cusp areas, L_2(i), covariance and mirror, the arc
    L2i, Ai, _, _, _ = cusp.ends(1j, 0.0)
    L2w, Aw, _, _, _ = cusp.ends(complex(0.5, np.sqrt(3) / 2), 0.0)
    ta = complex(0.25, 1.5)
    La = cusp.ends(ta, 0.3)[0]
    cov = abs(cusp.ends(-1 / ta, 0.3)[0] - La - np.log(abs(ta)))
    mir = abs(cusp.ends(-np.conj(ta), 0.3)[0] - La)
    th, h, f, c0 = np.deg2rad(80), 0.01, {}, 0.0
    for k in (0, 1, 2, 4):
        _, _, Lt2, Ltm, c0 = cusp.ends((1 + k * h) * np.exp(1j * th), c0)
        f[k] = (Lt2, Ltm)
    rat = {}
    for j, nm in ((1, "max"), (0, "2")):
        d = {k: f[k][j] - f[0][j] for k in (1, 2, 4)}
        rat[nm] = (d[2] / d[1], d[4] / d[2])
    print("DECISIVE: U1 (C05): A_cusp(i) within 1e-10 of 4 sqrt 2: %s, A_cusp(omega) of 6: %s; L_2(i) = %.9f, within 3e-8 "
          "of the card's 2.719257651: %s; covariance L(-1/tau) = L(tau) + ln|tau| and mirror invariance at 1/4 + (3/2) i "
          "below 1e-10: %s; on the 80 degree ray (d_k = L-tilde(1 + k h) - L-tilde(1), h = 1/100) L_max's ratios %.4f, "
          "%.4f in [1.97, 2.03]: %s and L_2's %.4f, %.4f in [3.90, 4.06]: %s"
          % (abs(Ai - 4 * np.sqrt(2)) < 1e-10, abs(Aw - 6) < 1e-10, L2i, abs(L2i - 2.719257651) < 3e-8,
             max(cov, mir) < 1e-10, rat["max"][0], rat["max"][1], all(1.97 < r < 2.03 for r in rat["max"]),
             rat["2"][0], rat["2"][1], all(3.90 < r < 4.06 for r in rat["2"])))

    # U1: the frame over ell, based at L_0 (the control: at the canonical L_2(tau_0))
    t0 = mp.mpf("0.23") + 1j * mp.mpf("1.37")
    L0 = mp.mpf(cusp.ends(complex(t0), 0.69)[0]) if control else mp.mpf(5) / 2
    F, inv = {}, mp.mpf(0)
    for ell in (mp.mpf(1) / 2, 1, 2, 3):
        L = L0 + 2 * mp.pi * (mp.mpf(1) / ell - mp.mpf(1) / 2)
        F[ell] = X.frame(t0, L)
        inv = max(inv, max(X.dev(X.frame(*im), F[ell]) for im in X.images(t0, L).values()))
    seps = (X.dev(F[2], F[1]), X.dev(F[2], F[3]), X.dev(F[2], F[mp.mpf(1) / 2]))
    ok = close(seps[0], 0.087965) and close(seps[1], 0.069484) and close(seps[2], 0.13818)
    print("DECISIVE: U1 (C05): frame C over ell in {1/2, 1, 2, 3} invariant under T, S, mirror and swap below 1e-25: %s; "
          "separations from ell = 2 within 1e-5 of 0.087965 (ell = 1), 0.069484 (ell = 3), 0.13818 (ell = 1/2): %s"
          % (inv < TOL, ok))

    # U2 and U3: the truncated weight, the power laws, the Jacobian, the iso-slope pair
    base = F[2]
    tr = X.dev(X.frame(t0, L0, trunc=True), base)
    g0, g1 = X.frame(t0, L0, gamma=0), X.frame(t0, L0, gamma=1)
    invg = max(X.dev(X.frame(*im, gamma=g), v) for g, v in ((0, g0), (1, g1)) for im in X.images(t0, L0).values())
    hh = mp.mpf(1) / 100
    dL = [(a - b) / (2 * hh) for a, b in zip(X.frame(t0, L0 + hh), X.frame(t0, L0 - hh))]
    dg = [(a - b) / (2 * hh) for a, b in zip(X.frame(t0, L0, gamma=mp.mpf(1) / 2 + hh), X.frame(t0, L0, gamma=mp.mpf(1) / 2 - hh))]
    cs = abs(sum(a * b for a, b in zip(dL, dg))) / mp.sqrt(sum(a * a for a in dL) * sum(b * b for b in dg))
    ang = mp.degrees(mp.acos(cs))
    iso = X.dev(X.frame(t0, 2 * L0, gamma=1), base)
    print("DECISIVE: U2 (C06): the truncated weight shifts frame C by 0.0016642 (within 1e-6): %s; U3: N^gamma for gamma = 0 "
          "and 1 invariant under T, S, mirror and swap below 1e-25: %s, shifting by 0.19609: %s and 0.12105: %s; the 2 x 7 "
          "Jacobian [dF/dL, dF/dgamma] at (5/2, 1/2): |cos| within 1e-4 of 0.9989: %s, angle within 1e-3 of 2.7302 "
          "degrees (above 2): %s; (5/2, 1/2) against (5, 1) separated by 0.043361 (within 1e-5): %s"
          % (close(tr, 0.0016642, 1e-6), invg < TOL, close(X.dev(g0, base), 0.19609), close(X.dev(g1, base), 0.12105),
             close(cs, 0.9989, 1e-4), close(ang, 2.7302, 1e-3) and ang > 2, close(iso, 0.043361)))
    print("DECISIVE: not decidable from the card or its named premises: U2's twisted Szego kernel identity (P_s, R_s, K_s and "
          "B1656's bil() named, not defined) and the exact horoball norm N_exact (K_s and the horoball's g(z) not defined), "
          "so its 2.2236e-6, 5.6965e-4, 3.941e-12 and 4.4399e-7; the card is returned")
    return ok


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
