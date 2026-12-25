"""The same energy seen from the waves and not from the closed paths: heat traces on the closed space of three ticks, for a boson of SU(5) with and without a sign, by the plane waves k of the cell and the group's eight parts, against the sum over the group's elements. No data."""
import itertools, math
import numpy as np
L = np.array([1.0, 1.3, 0.8]); X, Y, Z = L; N = 11; r = np.arange(-N, N + 1); grid = np.array(list(itertools.product(r, repeat=3)))
parts = {'one': ((1, 1, 1), (0, 0, 0)), 'half-turn x': ((1, -1, -1), (X/2, -Y/2, 0)), 'half-turn y': ((-1, 1, -1), (0, Y/2, Z/2)), 'half-turn z': ((-1, -1, 1), (X/2, 0, -Z/2)), 'minus one': ((-1, -1, -1), (0, 0, 0)), 'mirror x': ((-1, 1, 1), (-X/2, Y/2, 0)), 'mirror y': ((1, -1, 1), (0, -Y/2, -Z/2)), 'mirror z': ((1, 1, -1), (-X/2, 0, Z/2))}
sign = {'x': {'x': 1, 'y': -1, 'z': -1}, 'y': {'x': -1, 'y': 1, 'z': -1}, 'z': {'x': -1, 'y': -1, 'z': 1}}
k = grid / L; kept = {}
for n, (d, v) in parts.items(): keep = np.all(np.isclose(k*np.array(d), k), axis=1); kept[n] = (2 + sum(d), np.cos(2*math.pi*k[keep] @ np.array(v)), np.sum(k[keep]**2, axis=1))      # the plane waves a part keeps, its trace on the five polarisations, its phase
def waves(par, t): return sum((1 if par is None or n in ('one', 'minus one') else sign[par][n[-1]])*tr*np.sum(ph*np.exp(-4*math.pi**2*t*k2)) for n, (tr, ph, k2) in kept.items())/8
far = np.sum((grid*L)**2, axis=1)
def paths(par, t):                                                                               # the same by closed paths: sum over g of (trace) x integral of the heat kernel (x, g x)
    g = lambda d2, dim: np.exp(-d2/(4*t))/(4*math.pi*t)**(dim/2); tot = 5*np.prod(L)*np.sum(g(far, 3)) + (2 - 3)
    for i, c in enumerate('xyz'):
        s = 1 if par is None else sign[par][c]; j, l = (i + 1) % 3, (i + 2) % 3; tot += s*L[i]*np.sum(g(((r + .5)*L[i])**2, 1)) + s*3*L[j]*L[l]*np.sum(g(((r[:, None] + .5)*L[j])**2 + (r*L[l])**2, 2))
    return tot/8
print('heat traces, waves against closed paths, worst difference over 12 cases below 1e-9:', max(abs(waves(p, t) - paths(p, t)) for p in (None, 'x', 'y', 'z') for t in (.012, .03, .1)) < 1e-9)
print('a sign lowers the heat trace at every t tried, for each parity:', all(waves(p, t) < waves(None, t) for p in 'xyz' for t in np.geomspace(.01, 2, 25)))
