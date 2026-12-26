"""The same rule on a flat surface with two ways round: one stands at a place and keeps away from its own images. Which shape of the surface is the least?
The shape is (x, y): one way round goes 1 along, the other x along and y up; the size is kept.  Known for every rule that fades evenly in the square of the way: Montgomery 1988.   python3 three_alike.py"""
import math
import numpy as np
RULES = {'e^-d': lambda r2: np.exp(-np.sqrt(r2)), '1/d^6': lambda r2: r2**-3.0, 'e^(-d^2)': lambda r2: np.exp(-r2)}
m, k = np.meshgrid(np.arange(-30, 31), np.arange(-30, 31)); ok = (m != 0) | (k != 0); m, k = m[ok], k[ok]
def cost(x, y, f): return float(f(((m + k*x)**2 + (k*y)**2)/y).sum())
def least(f):
    best = min((cost(x, y, f), x, y) for x in np.linspace(0, .5, 26) for y in np.linspace(.7, 2.2, 61) if x*x + y*y >= 1 - 1e-9); c, x, y = best; d = .02
    while d > 1e-7:
        c2, x2, y2 = min((cost(a, b, f), a, b) for a in (x - d, x, x + d) for b in (y - d, y, y + d))
        if c2 < c - 1e-15: c, x, y = c2, x2, y2
        else: d /= 2
    return x, y
if __name__ == '__main__':
    for name, f in RULES.items(): x, y = least(f); print('keeping away as %-8s: least at x = %.4f, y = %.4f ; the three simplest ways round are %.4f, %.4f and %.4f long' % (name, x, y, 1/math.sqrt(y), math.hypot(x, y)/math.sqrt(y), math.hypot(x - 1, y)/math.sqrt(y)))
