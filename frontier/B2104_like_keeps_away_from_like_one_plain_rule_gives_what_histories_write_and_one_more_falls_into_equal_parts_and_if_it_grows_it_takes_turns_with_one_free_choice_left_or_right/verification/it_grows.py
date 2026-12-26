"""Like keeps away from like, and it grows: one after the other, round a stem that gets slowly crowded.  Which way does it go?
Letter n stands at the angle n x (in whole turns) and the height n h.  Each keeps away from all others by a rule that fades evenly.  h is made smaller very slowly and x goes where the keeping away takes it; x is never chosen but once.
Known: Levitov 1991; Douady and Couder 1992 (plants).   python3 it_grows.py"""
import math
import numpy as np
def cost(x, h, f, N=220):
    n = np.arange(1, N + 1); a = n*x; a = a - np.round(a); s = 0.0
    for m in (-1, 0, 1): s += f(np.sqrt((a + m)**2 + (n*h)**2)).sum()
    return s
RULES = {'1/d^2': lambda d: d**-2.0, 'e^(-3d)/d': lambda d: np.exp(-3*d)/d, '1/d^6': lambda d: d**-6.0}
def down(x, h, f, step):
    """to the nearest place of rest"""
    c = cost(x, h, f)
    while step > 1e-9:
        d, y = min((cost(y, h, f), y) for y in (x - step, x + step))
        if d < c - 1e-15: x, c = y, d
        else: step *= 0.5
    return x
def nearest(x, h, k=2):
    n = np.arange(1, 220); a = n*x; a = a - np.round(a); d = np.hypot(a, n*h); return sorted(int(i) for i in n[np.argsort(d)[:k]])
def grow(f, first=-1, stop=2.6e-3, shrink=0.985):
    h = 1.0; x = 0.5; pairs = []
    while h > stop:
        x = down(x + (first*1e-3 if abs(x - 0.5) < 1e-6 else 0), h, f, 0.2*h if h < .2 else 0.01); p = nearest(x, h)
        if not pairs or pairs[-1] != p: pairs.append(p)
        h *= shrink
    return x, pairs
if __name__ == '__main__':
    g = (3 - 5**0.5)/2
    for name, f in RULES.items():
        for first in (-1, 1):
            x, pairs = grow(f, first); print('keeping away as %-9s, first step to the %s: it ends at %.4f of a turn (golden: %.4f or %.4f); the two nearest neighbours on the way: %s' % (name, 'left ' if first < 0 else 'right', x, g, 1 - g, ' '.join('%d,%d' % tuple(p) for p in pairs)))
