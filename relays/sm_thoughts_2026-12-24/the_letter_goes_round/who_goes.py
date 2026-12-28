"""THE_LETTER_GOES_ROUND.md: ten - letter - ten - outer letter - ten - letter - five-bar: how much of it has the doublet of the letter's five on the inner line and how much the triplet, for d (Q with d) and for e (e with L), beside the law's own term.  From the invariant tensors of SU(5) alone.     python3 who_goes.py"""
import itertools
import numpy as np
from math import prod
pairs = list(itertools.combinations(range(5), 2)); eps = np.zeros((5,) * 5)
for p in itertools.permutations(range(5)): eps[p] = prod(np.sign(p[j] - p[i]) for i in range(5) for j in range(i + 1, 5))
Yu = np.array([[[eps[a, b, c, d, e] for e in range(5)] for c, d in pairs] for a, b in pairs]); Yd = np.zeros((10, 5, 5))        # ten ten five; ten five-bar five-bar; each part of a field of unit size
for i, (a, b) in enumerate(pairs): Yd[i, a, b], Yd[i, b, a] = 1, -1
D, T = [3, 4], [0, 1, 2]; chain = lambda inner, out: np.einsum("ije,jk,kae->ia", Yu[:, :, inner], Yu[:, :, out], Yd[:, :, inner]); out = 4
for name, ten, five in (("d", pairs.index((0, 4)), 0), ("e", pairs.index((3, 4)), 3)):
    tree = Yd[ten, five, out]; two, three = chain(D, out)[ten, five] / tree, chain(T, out)[ten, five] / tree; print("%s: over the law's own term: doublet inside %+.0f, triplet inside %+.0f, together %+.0f" % (name, two, three, two + three))
