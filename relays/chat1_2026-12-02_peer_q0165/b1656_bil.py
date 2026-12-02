"""Four functions of main's B1656 (th_mp, thc_mp, bil_mp, pair_mp) and the constants they use (QI, QJ, QK, EPS, UNITS,
I, EC), copied verbatim, statement by statement, from main_frame/the_electrons_zero_v1.py (main's
frontier/B1656_the_electrons_zero/design_v1/the_electrons_zero_v1.py, pinned by SHA-256 in q0165_check.py, which checks
each statement below against that file's syntax tree before using them). Nothing else of that file is copied; the
working precision is the caller's."""
import mpmath as mp
import numpy as np

QI = np.array([[1j, 0], [0, -1j]])
QJ = np.array([[0, 1], [-1, 0]], dtype=complex)
QK = QI @ QJ
EPS = QJ
UNITS = {"1": np.eye(2, dtype=complex), "i": QI, "j": QJ, "k": QK}
I = mp.mpc(0, 1)
def th_mp(n, u, t):
    q = mp.exp(I*mp.pi*t); x = mp.pi*u
    if n == 3: return mp.jtheta(3, x, q)
    if n == 4: return mp.jtheta(4, x, q)
    q4 = mp.exp(I*mp.pi*t/4); s = x + mp.pi*t/2
    if n == 2: return q4*mp.exp(I*x)*mp.jtheta(3, s, q)
    return -I*q4*mp.exp(I*x)*mp.jtheta(4, s, q)
def thc_mp(a, b, u, T): return mp.exp(I*mp.pi*a*a*T + 2*I*mp.pi*a*(u + b))*th_mp(3, u + a*T + b, T)
def bil_mp(x, y, u, t):
    (ax, bx), (ay, by) = x, y; T = 2*t; t1 = th_mp(1, u, t)
    den = I*mp.exp(-I*mp.pi*t/2)*mp.exp(-I*mp.pi*u)*t1
    X0, X1, Y0, Y1 = thc_mp(ax, bx, u, T), thc_mp(ax, bx, u + t, T), thc_mp(ay, by, u, T), thc_mp(ay, by, u + t, T)
    return [[X0*Y0/t1, mp.exp(I*mp.pi*by)*X0*Y1/den], [mp.exp(I*mp.pi*bx)*X1*Y0/den, mp.exp(I*mp.pi*(bx + by))*X1*Y1/th_mp(1, u + t, t)]]
EC = {s: (EPS @ C) for s, C in UNITS.items()}
def pair_mp(M, s): return sum(complex(EC[s][m, n])*M[m][n] for m in range(2) for n in range(2))
