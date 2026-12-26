"""WHAT_THE_FORCE_CANNOT_GIVE.md, section 3: the energy of the doublet that is the force of six letters seen along three ticks (the crystal Pbca), at one loop: all heavy waves, by exact images, checked against the waves themselves. x is the doublet's value: once along the first length the letters 5 and 6 turn into one another by 2 pi x. No data. python3 its_value.py"""
import math
import numpy as np
pi = math.pi; C = lambda n: math.gamma(n / 2) / pi ** (n / 2)
FORCE0, FORCE1, MATTER = (17, 16, 2), (5, -8, 2), (16, 16, 0)            # traces: number, then the parts that go as cos t and cos 2t; FORCE1 is where the turn and the sign act as well
def coeffs(L, nf, W=24):
    """the energy (in units of 1/2 . 1/8) as a sum of c_m cos(pi m x); nf plain fields of matter, each its own opposite: eight states for each of 32 products"""
    L1, L2, L3 = L; c = {}; w = np.arange(-W, W + 1); b, d = np.meshgrid(w * L2, w * L3, indexing="ij"); q = b * b + d * d
    def put(m, tr, amp):
        for j, t in enumerate(tr): c[j * m] = c.get(j * m, 0) + amp * t
    for a in range(1, W + 1):                                             # by a whole length along the first direction: moves of the lattice, and mirrors with a glide along the third
        s = 2 * float(np.sum(((a * L1) ** 2 + q) ** -3.5)); put(2 * a, FORCE0, -L1 * L2 * L3 * C(7) * 5 * s); put(2 * a, MATTER, L1 * L2 * L3 * C(7) * 8 * nf * s)
        put(2 * a, FORCE1, -L1 * L3 * C(6) * 3 * 2 * float(np.sum(((a * L1) ** 2 + ((w + .5) * L3) ** 2) ** -3.)))
    for k in range(W):                                                    # by a half and more: half-turns with a screw, and mirrors with a glide along the first
        h = (k + .5) * L1; put(2 * k + 1, FORCE0, -L1 * C(5) * 2 / h ** 5); put(2 * k + 1, FORCE1, -L1 * L2 * C(6) * 3 * 2 * float(np.sum((h * h + (w * L2) ** 2) ** -3.)))
    return c
def energy(c, x): return sum(v * np.cos(pi * m * x) for m, v in c.items())
def check(x, L, t):
    """the forces' sum over all waves of exp(-t m m): by the waves, and by the images"""
    L1, L2, L3 = L; n = np.arange(-40, 41); s = np.cos(pi * n); e = lambda p: np.exp(-t * p * p); E2, E3 = float(np.sum(e(2 * pi * n / L2))), float(np.sum(e(2 * pi * n / L3))); G3 = float(np.sum(s * e(2 * pi * n / L3))); modes = 0
    for q, m0, m1 in ((0, 17, 5), (1, 8, -4), (-1, 8, -4), (2, 1, 1), (-2, 1, 1)):
        p1 = e(2 * pi * (n + q * x) / L1); modes += 5 * m0 * float(np.sum(p1)) * E2 * E3 + m0 * float(np.sum(p1 * s)) + 3 * m1 * float(np.sum(p1)) * G3 + 3 * m1 * float(np.sum(p1 * s)) * E2
    f = lambda tr, th: tr[0] + tr[1] * np.cos(th) + tr[2] * np.cos(2 * th); g = lambda d2, dim: (4 * pi * t) ** (-dim / 2) * np.exp(-d2 / (4 * t)); w = np.arange(-9, 10); k = w + .5
    a, b, d = np.meshgrid(w, w, w, indexing="ij"); im = L1 * L2 * L3 * float(np.sum(5 * f(FORCE0, 2 * pi * x * a) * g((a * L1) ** 2 + (b * L2) ** 2 + (d * L3) ** 2, 3))) + L1 * float(np.sum(f(FORCE0, 2 * pi * x * k) * g((k * L1) ** 2, 1)))
    a, b = np.meshgrid(w, k, indexing="ij"); im += L1 * L3 * float(np.sum(3 * f(FORCE1, 2 * pi * x * a) * g((a * L1) ** 2 + (b * L3) ** 2, 2))); a, b = np.meshgrid(k, w, indexing="ij"); im += L1 * L2 * float(np.sum(3 * f(FORCE1, 2 * pi * x * a) * g((a * L1) ** 2 + (b * L2) ** 2, 2)))
    return modes, im
adj = {(1, 1, 1): 35, (1, -1, -1): 35, (-1, 1, -1): 3, (-1, -1, 1): 3, (-1, -1, -1): 15, (-1, 1, 1): 15, (1, -1, 1): -1, (1, 1, -1): -1}
print("light at x = 0: forces %d, real scalars %d: one doublet" % (sum(adj.values()) // 8, sum(v * sum(k) for k, v in adj.items()) // 8))
print("waves against images:", ["%.6f %.6f" % check(x, L, t) for x, L, t in ((.13, (1, 1.2, .9), .02), (.37, (1, .8, 1.5), .03), (.5, (1.3, 1, 1), .05))])
xs = np.linspace(0, 1, 2001); R = (.5, .75, 1, 1.5, 2, 3, 4, 5, 6, 8, 12, 20)
print("where the energy is lowest, by the two other lengths in units of the first; 0: the doublet has no value; 1: it is a sign again; between: it gives mass")
print("%-16s" % "" + "".join("%7g" % r for r in R))
for nf, word in ((0, "no matter"), (1, "one family"), (2, "two families"), (3, "three families")): print("%-16s" % word + "".join("%7.3f" % xs[int(np.argmin(energy(coeffs((1, r, r), nf), xs)))] for r in R))
c = coeffs((1, 1, 1), 3); print("three equal lengths, three families: energy at 0, at 1/2, at 1: %.1f  %.1f  %.1f | bending at 0: %.1f" % (*[energy(c, x) for x in (0, .5, 1)], -sum(v * (pi * m) ** 2 for m, v in c.items())))
