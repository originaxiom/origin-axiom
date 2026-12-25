#!/usr/bin/env python3
"""Added 2026-12-25, after the web seat's check (A153): the pair against weaker ticks. python3 threshold.py"""
import numpy as np
from multiprocessing import Pool
from pair import job
from pair_bound import bound
g0 = (np.sqrt(24 - 6 * np.sqrt(3)) - np.sqrt(6)) / 6; G = (0.05, 0.1, 0.15, 0.2, g0 - 1e-3, g0 + 1e-3, 0.21, 0.25)
if __name__ == "__main__":
    with Pool(4) as p: b = p.starmap(bound, [(1, g) for g in G]); r = p.map(job, [(1, g, (1, 2, 3), 6, 31) for g in G])
    print("the web seat's threshold: %.6f" % g0)
    for g, x, y in zip(G, b, r): v = 2 * np.cos(np.pi / 12) + 2 * g; print("g = %.4f: the pair %.6f; bound for every dimension %.6f; found by member dimension %s; the pair is the largest: %s" % (g, v, x, {n: round(float(z), 6) for n, z in y[2].items()}, x - v < 1e-6))
