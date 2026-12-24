"""At the common point, for every closed run of moves with an odd number of swaps: on what share of the circle of turns (the phase of
the lift X = e(t) U) does a net one-handed wave stand? S(t) = sgn sin 2 pi (t + b) + sgn sin 2 pi (t - b), tr U = 2 cos 2 pi b. No data."""
from collections import Counter
from fractions import Fraction as Fr
import numpy as np, common_point as cp
def share(U):
    tr = abs(np.trace(U)); k = min((2.0, np.sqrt(2), 1.0, 0.0), key=lambda v: abs(v - tr)); assert abs(k - tr) < 1e-9
    want = {2.0: Fr(1), np.sqrt(2): Fr(1, 2), 1.0: Fr(1, 3), 0.0: Fr(0)}[k]; n = 5040; hit = 0
    ev = np.linalg.eigvals(U)
    for i in range(n):                                                      # the circle sampled between the walls
        y = np.exp(2j * np.pi * (i + 0.5) / n) * ev; hit += abs(np.sign(y.imag).sum()) == 2
    assert abs(hit / n - want) < 2e-3; return want
if __name__ == "__main__":
    cache = {}
    for n in range(1, 13):
        ms = {min(m[i:] + m[:i] for i in range(k)) for k in range(1, n + 1, 2) for m in cp.compositions(n, k)}; c = Counter()
        for m in ms:
            U = cp.lift("".join("L" * x + "P" for x in m)); key = round(abs(np.trace(U)), 6)
            if key not in cache: cache[key] = share(U)
            c[cache[key]] += 1
        print("size %2d: %4d members; share of the circle: %s; mean %.4f" % (n, len(ms), ", ".join("%s on %d" % (k, c[k]) for k in sorted(c, reverse=True)), float(sum(k * v for k, v in c.items())) / len(ms)))
    print("limits, uniform on the 12 rotations of one parity: odd sizes 1/12, 8/12, 3/12 for shares 1, 1/3, 0 (mean 11/36); even sizes 6/12, 6/12 for 1/2, 0 (mean 1/4)")
