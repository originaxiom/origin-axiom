"""A push that stays.  A round push P on the evenly curved plane; the sizes that agree with themselves are lengths and e times the sum of u along the way, (Laplace - 2) u = Laplace P.
Is that so, counted by who meets whom?  And how is the surface curved whose lengths they are?   python3 push.py"""
import numpy as np
from scipy.integrate import solve_bvp
def solve(P, far=14., n=6000):
    """u from (Laplace - 2) u = Laplace P, that is u = P - 2 v with - Laplace v + 2 v = P; round, at rest in the middle and dying out"""
    r = np.linspace(1e-4, far, n); s = solve_bvp(lambda r, y: [y[1], -y[1]/np.tanh(r) + 2*y[0] - P(r)], lambda a, b: [a[1], b[1] + 2*b[0]], r, np.zeros((2, n)), tol=1e-9, max_nodes=200000); assert s.success; return lambda x: P(x) - 2*s.sol(np.clip(x, 1e-4, far))[0]
def met(u, b, far=12.):
    """what one use of the rule gives back of u along the straight way that passes the middle at the distance b: - the sum over the plane of u times arctan(1/sinh d), d the distance to the way (B2109, theorem 1)"""
    r, w = np.polynomial.legendre.leggauss(400); r = (r + 1)*far/2; w = w*far/2; t = (np.arange(720) + .5)*np.pi/360; R, T = np.meshgrid(r, t, indexing='ij')
    sd = np.cosh(b)*np.sinh(R)*np.cos(T) - np.sinh(b)*np.cosh(R)                                    # sinh of the distance to the way, the way crossing the axis at b
    return -(w*np.sinh(r)*u(r)*np.arctan2(1., abs(sd)).sum(axis=1)*np.pi/360).sum()
def along(u, b, far=12.):
    s, w = np.polynomial.legendre.leggauss(1200); s = s*far; w = w*far; return (w*u(np.arccosh(np.cosh(b)*np.cosh(s)))).sum()
def curving(u, r, h=1e-3):
    """how much the curving is off from -1, for each e: - Laplace u + 2 u"""
    d1 = (u(r - 2*h) - 8*u(r - h) + 8*u(r + h) - u(r + 2*h))/(12*h); d2 = (-u(r - 2*h) + 16*u(r - h) - 30*u(r) + 16*u(r + h) - u(r + 2*h))/(12*h*h); return -(d2 + d1/np.tanh(r)) + 2*u(r)
"""The better form, the SM seat's (M127): the push in the counting.  (Laplace - 2) u = - 2 p, and the size is what is given back of u - p"""
def in_the_counting(p, far=14., n=6000): r = np.linspace(1e-4, far, n); s = solve_bvp(lambda r, y: [y[1], -y[1]/np.tanh(r) + 2*y[0] - 2*p(r)], lambda a, b: [a[1], b[1] + 2*b[0]], r, np.zeros((2, n)), tol=1e-9, max_nodes=200000); assert s.success; return lambda x: s.sol(np.clip(x, 1e-4, far))[0]
bump = lambda r: np.where(np.asarray(r) < 1.5, (1 - np.minimum(np.asarray(r)/1.5, 1)**2)**4, 0.)
if __name__ == '__main__':
    u = solve(bump); print('a push that is nought from 1.5 on')
    for b in (0., .7, 1.2, 1.8, 2.5): print('  way at %.1f : the size changes by %+.6f ; given back by those who meet it %+.6f, and the push itself %+.6f, together %+.6f' % (b, along(u, b), met(u, b), along(bump, b), met(u, b) + along(bump, b)), flush=True)
    for r in (.5, 1., 1.4, 1.6, 2., 3.): print('  at %.1f : the sizes there are off by %+.5f, the curving by %+.5f, minus Laplace of the push %+.5f' % (r, u(r), curving(u, r), curving(bump, r) - 2*bump(r)), flush=True)
    v = in_the_counting(bump); print('the same push in the counting')
    for b in (0., .7, 1.8): print('  way at %.1f : the size changes by %+.6f ; given back by a crowd that counts with the push %+.6f' % (b, along(v, b), met(lambda r: v(r) - bump(r), b)), flush=True)
    for r in (.5, 1., 1.6, 2.5): print('  at %.1f : the curving is off by %+.5f, twice the push %+.5f' % (r, curving(v, r), 2*bump(r)), flush=True)
