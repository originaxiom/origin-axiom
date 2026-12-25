"""A hostile reader's own few lines. The strengths are the sizes of the second derivative of N at v,
N = x^3/(3 r3) - x (y^2 + z^2)/(2 r3) + Re(a w^3 + b w^2 w*), w = y + i z, a complex, b real (the form in B2084, section 4).
Numbers a, b, angle typed from the table of B2084, section 3, all fifteen shapes and three ticks. No data."""
import numpy as np
from scipy.optimize import minimize
r3 = 3**.5
T = {'FFF': (.13608, 0, 0), 'FFFFF': (0, 0, 0), 'LFLFLF': (.1211, 0, 0), 'LLFLFLF': (.1081, .0260, 0), 'LLFFFFF': (.0502, .0837, 0),
     'LLLLFLFLF': (.0907, .0553, 0), 'LFFLFFF': (.0254, .1141, .5), 'LLFLLFLF': (.0929, .0601, .5), 'LLFLFFFF': (.1008, .0322, .206),
     'LFLFLFFF': (.0922, .0356, .5), 'LFFFFFFF': (.0450, .0449, 0),
     '*LLFFLFFF': (.0319, .1270, .404), '*LFLLFLLLF': (.0815, .0848, .433), '*LFLFFFF': (.0898, .0305, .5), '*LLLFLFFFF': (.1029, .0379, .097)}
def cubic(a, b, x, y, z):                                  # C(y, z) as a polynomial with a = p + i q
    p, q = a.real, a.imag
    return p*(y**3 - 3*y*z*z) - q*(3*y*y*z - z**3) + b*(y**3 + y*z*z)
def hess(a, b, v):                                         # second derivatives by hand
    x, y, z = v; p, q = a.real, a.imag
    yy = 6*p*y - 6*q*z + 6*b*y; yz = -6*p*z - 6*q*y + 2*b*z; zz = -6*p*y + 6*q*z + 2*b*y
    return np.array([[2*x, -y, -z], [-y, -x, 0], [-z, 0, -x]])/r3 + np.array([[0, 0, 0], [0, yy, yz], [0, yz, zz]])
S = lambda a, b, v: np.linalg.svd(hess(a, b, v), compute_uv=False)
R = np.random.default_rng(1)
def low(a, b, cplx, k):
    def fun(p):
        v = p[:3] + 1j*p[3:] if cplx else p
        s = S(a, b, v/np.linalg.norm(v)); return s[k]/s[0]
    return min(minimize(fun, R.normal(size=6 if cplx else 3), method='Nelder-Mead', options=dict(maxiter=6000, xatol=1e-9, fatol=1e-12)).fun for _ in range(40 if cplx else 20))
print('shape         middle/greatest: real, complex   its inverse   least/greatest: real   (* not in the twelve)')
for n, (A, b, ang) in T.items():
    a = A*np.exp(2j*np.pi*ang); r, c = low(a, b, False, 1), low(a, b, True, 1); l = low(a, b, False, 2)
    print('%-12s  %.3f  %.3f   %.2f   %.1e' % (n, r, c, 1/c, l), flush=True)
