"""Theorem 1's last two steps, as numbers: twice the integral of F(x) arctan(1/x), where ((1 + x x) F')' = -L F and F(0) = 1, against 2/L; and the same from the angles and distances themselves.   python3 pull.py"""
import numpy as np
from scipy.integrate import quad, solve_ivp
def wave(L, far=36): o = solve_ivp(lambda r, y: [y[1], -L*y[0] - np.tanh(r)*y[1]], (0, far), [1, 0], rtol=1e-11, atol=1e-13, dense_output=True); return lambda r: o.sol(r)[0]
def by_the_formula(L, far=36): return solve_ivp(lambda r, y: [y[1], -L*y[0] - np.tanh(r)*y[1], y[0]*np.cosh(r)*(np.arctan2(1, np.sinh(r)))], (0, far), [1, 0, 0], rtol=1e-11, atol=1e-13).y[2, -1]*2
def by_hand(L, far=14):
    """all distances r to 14 and all angles t: the integral of sin t F(asinh(sinh r sin t)), four quarters of a turn over two"""
    F = wave(L); t, w = np.polynomial.legendre.leggauss(160); t = (t + 1)*np.pi/4; w = w*np.pi/4; ring = lambda r: float((w*np.sin(t)*F(np.arcsinh(np.sinh(r)*np.sin(t)))).sum()); r, v = np.polynomial.legendre.leggauss(260); r = (r + 1)*far/2; v = v*far/2; return 2*float(sum(b*ring(a) for a, b in zip(r, v)))
if __name__ == '__main__':
    for L in (2.0, 6.0, 30.0, 91.1413): print('L %-8g two over L %.6f ; by the formula %.6f ; from angles and distances %.4f' % (L, 2/L, by_the_formula(L), by_hand(L)), flush=True)
