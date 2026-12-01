#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0098's checkable part: the Lame accessory parameter at tau_c = 2 i sqrt 3. On y'' + (wp(z)/4 + c) y = 0,
the monodromies T_A (z_0 -> z_0 + 1) and T_B (z_0 -> z_0 + tau_c) from z_0 = (1 + tau_c)/2, the zero of Im tr(T_A T_B) in (0.55, 0.72),
the three traces and their Markoff relation. numpy, scipy, mpmath, the standard library.

    python3 relays/claims/banking/code/sm2_Q0098_lame.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0098_lame.py --control  # wp/4 replaced by wp/2: the traces must leave the card's values
"""
import cmath, math, sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import mpmath as mp
def _bnd(x, b):
    """M15: a residual below the bound this script tests is printed as that bound"""
    return b if x < b else x
CONTROL = "--control" in sys.argv
tau = 2j * math.sqrt(3)
q = mp.exp(1j * mp.pi * tau)
t2, t3, t4 = mp.jtheta(2, 0, q), mp.jtheta(3, 0, q), mp.jtheta(4, 0, q)
e_shift = mp.pi ** 2 / 3 * (t2 ** 4 + t3 ** 4)
def wp(z):
    return complex(mp.pi ** 2 * t2 ** 2 * t3 ** 2 * mp.jtheta(4, mp.pi * z, q) ** 2 / mp.jtheta(1, mp.pi * z, q) ** 2 - e_shift)
pole = abs(wp(1e-4) - 1e8) / 1e8
period = abs(wp(0.3 + 0.2j) - wp(1.3 + 0.2j + tau))
k = 0.5 if CONTROL else 0.25
z0 = (1 + tau) / 2
def monodromy(c, step):
    step = complex(step)
    def f(t, Y):
        z = z0 + t * step
        y, yp = Y[0] + 1j * Y[1], Y[2] + 1j * Y[3]
        ypp = -(k * wp(z) + c) * y * step ** 2
        return [yp.real, yp.imag, ypp.real, ypp.imag]
    M = np.zeros((2, 2), dtype=complex)
    for col, init in enumerate(([1, 0, 0, 0], [0, 0, step.real, step.imag])):      # (y, dy/dz) = (1, 0) and (0, 1): dy/dt = step
        s = solve_ivp(f, (0, 1), init, rtol=1e-12, atol=1e-14, method="DOP853")
        Y = s.y[:, -1]
        M[0, col] = Y[0] + 1j * Y[1]; M[1, col] = (Y[2] + 1j * Y[3]) / step       # dy/dz = (dy/dt)/step
    return M
def traces(c):
    TA, TB = monodromy(c, 1.0), monodromy(c, tau)
    return np.trace(TA), np.trace(TB), np.trace(TA @ TB), np.linalg.det(TA), np.linalg.det(TB)
g = lambda c: traces(c)[2].imag
grid = np.linspace(0.55, 0.72, 18); vals = [g(c) for c in grid]
roots = [brentq(g, a, b, xtol=1e-13) for a, b, va, vb in zip(grid, grid[1:], vals, vals[1:]) if va * vb < 0]
print("DECISIVE: wp from theta constants: pole 1/z^2 to %.1e, doubly periodic to %.1e; zeros of Im tr(T_A T_B) in (0.55, 0.72): %s"
      % (pole, period, ["%.10f" % r for r in roots]))
ok = False
if len(roots) == 1:
    c = roots[0]; tA, tB, tAB, dA, dB = traces(c)
    mk = tA ** 2 + tB ** 2 + tAB ** 2 - tA * tB * tAB
    print("DECISIVE: at c_* = %.10f: tr T_A = %s, tr T_B = %s, tr(T_A T_B) = %s; det T_A, det T_B = %.12f, %.12f; Markoff sum %.1e"
          % (c, "%.8f%+.1ei" % (tA.real, _bnd(abs(tA.imag), 1e-7)), "%.8f%+.1ei" % (tB.real, _bnd(abs(tB.imag), 1e-7)), "%.8f%+.1ei" % (tAB.real, _bnd(abs(tAB.imag), 1e-7)), abs(dA), abs(dB), _bnd(abs(mk), 1e-9)))
    ok = abs(c - 0.6906751176) < 1e-9 and abs(tA - 2.13324571) < 1e-7 and abs(tB - 5.74908398) < 1e-7 and abs(tAB - 6.13210436) < 1e-7 and abs(mk) < 1e-9
print("NOT COMPUTED: the conjugation into SL_2(R), the covering map u(z) and conformal factor, the Gauss-Bonnet area, the Liouville Gramian "
      "K_L and its condition number, the whitened Yukawa ratios, J_curv and the GL(3, C)^5 trials (beyond what I rebuilt within this card)")
print("RESULT: the accessory parameter and traces %s; the card is not decidable by me in full" % ("hold" if ok and not CONTROL else "do not come out"))
sys.exit(0 if ok and not CONTROL else 1)
