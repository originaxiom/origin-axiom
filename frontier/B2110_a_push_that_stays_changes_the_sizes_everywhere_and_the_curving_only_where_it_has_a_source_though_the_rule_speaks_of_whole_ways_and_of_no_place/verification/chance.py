"""In a plane and in a space: send ways through a point in all directions; how many meet a straight line (a flat surface) at the distance r?  And is that harmonic?   python3 chance.py"""
import numpy as np
def in_a_plane(r, n=20000):
    t = (np.arange(n) + .5)*np.pi/n; z = 1j*np.tanh(r/2); a, b = [((np.exp(1j*x) + z)/(1 + np.conj(z)*np.exp(1j*x))).imag > 0 for x in (t, t + np.pi)]; return np.mean(a != b)
def in_a_space(r, n=20000):
    c = (np.arange(n) + .5)/n*2 - 1; a = np.tanh(r/2); height = lambda c: ((1 - a*a)*c + (2 + 2*a*c)*a)/(1 + 2*a*c + a*a); return np.mean((height(c) > 0) != (height(-c) > 0))     # directions spread evenly: their height is
if __name__ == '__main__':
    import sympy as sp
    for r in (.1, .5, 1., 2.): print('distance %.1f : a line in a plane %.4f, 2/pi arctan(1/sinh r) %.4f ; a flat surface in a space %.4f, 1 - tanh r %.4f' % (r, in_a_plane(r), 2/np.pi*np.arctan(1/np.sinh(r)), in_a_space(r), 1 - np.tanh(r)))
    r = sp.symbols('r', positive=True); print('Laplace of the one %s, of the other %s' % (sp.simplify(sp.diff(sp.cosh(r)*sp.diff(sp.atan(1/sp.sinh(r)), r), r)), sp.simplify(sp.diff(sp.cosh(r)**2*sp.diff(1 - sp.tanh(r), r), r))))
