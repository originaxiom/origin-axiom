"""M119, question 1: the one count that can be left on the whole, modulo two: the waves of a multiplet of SU(5) in the smallest knot of the force. Is it odd just where the sum of the cubes is? All multiplets with up to seven boxes, by their tableaux. Exact. No data. python3 knot.py"""
from fractions import Fraction as F
def shapes(n, rows, most):
    if n == 0: yield (); return
    if rows == 0: return
    for a in range(min(n, most), 0, -1):
        for r in shapes(n - a, rows - 1, a): yield (a,) + r
def rows_of(length, above, low=1):
    """weakly growing rows over 1..5, strictly larger than the row above"""
    def go(i, last):
        if i == length: yield (); return
        for v in range(max(last, above[i] + 1 if above else 1), 6):
            for r in go(i + 1, v): yield (v,) + r
    yield from go(0, low)
def weights(shape):
    """how often each letter is there, for every tableau; row by row, merged as it goes"""
    layer = {((), (0,) * 5): 1}
    for L in shape:
        new = {}
        for (above, w), m in layer.items():
            for r in rows_of(L, above): k = (r, tuple(x + r.count(i + 1) for i, x in enumerate(w))); new[k] = new.get(k, 0) + m
        layer = new
    out = {}
    for (_, w), m in layer.items(): out[w] = out.get(w, 0) + m
    return out
def count(shape):
    W = weights(shape); dim = sum(W.values()); waves = F(sum(m * (w[0] - w[1]) ** 2 for w, m in W.items()), 2); q = lambda w: sum(w) - 5 * w[4]; cubes = F(sum(m * q(w) ** 3 for w, m in W.items()), 4 - 64)      # one letter: 4 of charge 1, one of -4
    assert waves.denominator == cubes.denominator == 1; return dim, int(waves), int(cubes)
five, ten = count((1,)), count((1, 1)); fbar = count((1, 1, 1, 1)); print("states, waves in the smallest knot, sum of the cubes in units of a five: five %s, five-bar %s, ten %s | one family: %d waves, cubes %d" % (five, fbar, ten, ten[1] + fbar[1], ten[2] + fbar[2]))
bad = tot = odd = big = 0
for n in range(1, 8):
    for s in shapes(n, 4, n): d, w, c = count(s); tot += 1; odd += w % 2; bad += (w - c) % 2; big = max(big, d)
print("multiplets with up to seven boxes: %d (up to %d states); with an odd number of waves: %d; where waves and cubes are not odd together: %d" % (tot, big, odd, bad))
