"""The same three kinds, one after the other: each new place takes the kind that is pushed least by its like that has come before, less a pull of its own.  The push is halved with every step.
Which amounts come out, for a square of pulls?   python3 one_after_the_other.py"""
from collections import Counter
import numpy as np
def run(half=2.2, n=150, warm=1000, look=840, fade=0.5):
    g = np.linspace(-half, half, n); x, y = np.meshgrid(g, g); h = np.stack([x/2**.5 + y/6**.5, -x/2**.5 + y/6**.5, -2*y/6**.5], 0); m = np.zeros((3, n, n)); m[1] += 1e-9; m[2] += 2e-9; c = np.zeros((3, n, n), np.int32); i = np.arange(3)[:, None, None]
    for t in range(warm + look):
        one = i == np.argmin(m - h, axis=0); m = fade*(m + one)
        if t >= warm: c += one
    out = Counter()
    for v in c.reshape(3, -1).T:
        v = sorted(map(int, v), reverse=True)
        if v[2]: out[next((tuple(q*N//look for q in v) for N in range(1, 17) if look % N == 0 and all(q*N % look == 0 for q in v)), None)] += 1
    return out
if __name__ == '__main__':
    R = run(); s = sum(R.values()); print('one after the other: the largest patches: %s' % ', '.join('%s %.0f%%' % (':'.join(map(str, p)), 100*v/s) for p, v in sorted(R.items(), key=lambda q: -q[1])[:6] if p))
