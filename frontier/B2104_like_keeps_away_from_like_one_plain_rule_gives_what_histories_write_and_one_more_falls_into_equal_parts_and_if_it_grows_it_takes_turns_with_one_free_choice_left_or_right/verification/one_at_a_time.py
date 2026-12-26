"""The same with nothing said about equal steps: each new one simply comes where the others keep it away least.
All stand round a middle and move outward; each new one comes in at the rim of a small disc, at the angle where the keeping away from all earlier ones is least.  Growth gets slower and slower, so that it gets crowded.
Known: Douady and Couder 1992.   python3 one_at_a_time.py"""
import math
import numpy as np
def grow(rule, side, steps=420, first=1.0, last=0.06, grid=1440, keep=130):
    """side: a push of a thousandth of a turn for the third one, left or right; nothing else is chosen"""
    R, T = np.array([1.0]), np.array([0.0]); turns = []; A = np.arange(grid)*2*math.pi/grid
    for k in range(1, steps):
        g = first*(last/first)**(k/steps); R = R*math.exp(g); X, Y = R*np.cos(T), R*np.sin(T)
        def keepaway(a): return rule(np.hypot(np.cos(a)[:, None] - X, np.sin(a)[:, None] - Y)).sum(axis=1)
        e = keepaway(A); i = int(np.argmin(e)); w = 2*math.pi/grid
        if k == 1: a = math.pi
        elif k == 2: a = 2*math.pi + side*2*math.pi/1000 if abs((A[i] + math.pi) % (2*math.pi) - math.pi) < 2*w else A[i]
        else:
            B = A[i] + np.linspace(-w, w, 41); a = B[int(np.argmin(keepaway(B)))]
        turns.append(((a - T[-1])/(2*math.pi)) % 1); R, T = np.append(R, 1.0)[-keep:], np.append(T, a)[-keep:]
    return turns
RULES = {'1/d': lambda d: 1/d, '1/d^3': lambda d: d**-3.0, 'e^(-3d)': lambda d: np.exp(-3*d)}
if __name__ == '__main__':
    g = (3 - 5**0.5)/2
    for name, f in RULES.items():
        for side in (-1, 1): t = grow(f, side); print('keeping away as %-8s pushed %s: the step from one to the next, in turns, at the 3rd, 20th, 60th, 200th: %s ; over the last fifty: %.3f, spread %.4f (golden: %.4f, %.4f)' % (name, 'left ' if side < 0 else 'right', ' '.join('%.3f' % t[i] for i in (1, 20, 60, 200)), np.mean(t[-50:]), np.std(t[-50:]), g, 1 - g))
