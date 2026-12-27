"""EVERY_SETTING_ONCE.md, second part: the chances of HOW_SHARP_THE_SENTENCE_IS.md, section 3, for other values of rho than 3. Everything is drawn at random; the program knows no measured number.     python3 how_sharp_moved.py"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from how_sharp import named, near
rng = np.random.default_rng(1911); k = 40000; ASK = (1., 2., 3., 5., 10.)
print("one blind draw in so many comes within a tenth of the rho that is asked for (in brackets: within a fiftieth), for rho = " + ", ".join("%g" % a for a in ASK))
for wide in (1., 3., 6., 10.):
    for name, share in (("any direction", None), ("near the third", .01)):
        m, l = (np.sort(10 ** rng.uniform(-wide, 0, (k, 3)), 1) for _ in range(2)); v = rng.normal(size=(k, 6)); v = v[:, :3] ** 2 + v[:, 3:] ** 2
        if share: v[:, 0] *= share ** 2; v[:, 1] *= share
        r = named(m, v / v.sum(1, keepdims=True), l); f = lambda a, e: 1 / max(near(r, a, e).mean(), 1e-9); print("   squares over %4.1f powers of ten, %-15s %s" % (wide, name, "   ".join("%4.0f (%4.0f)" % (f(a, .1), f(a, .02)) for a in ASK)), flush=True)
