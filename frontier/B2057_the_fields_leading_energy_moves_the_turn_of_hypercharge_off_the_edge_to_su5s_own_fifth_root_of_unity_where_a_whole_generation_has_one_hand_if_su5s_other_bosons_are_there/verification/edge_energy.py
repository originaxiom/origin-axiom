"""P-895: does the leading energy of the older road's own fields move the turn of hypercharge off the edge? No data; no run picked.

Toward the cusp the one-loop energy of massless fields grows without bound; its leading coefficient is that of the flat Klein bottle there, T: (x, y) -> (x + M/2, -y),
l: y -> y + L, a = T T, times flat dimensions. A field contributes -(its states) x sum over the group's elements g other than 1 of (trace of g on the field) / |x - g x|^p,
bosons with this sign and fermions with the other; p = 7 for four dimensions beside the run's space, p = 4 for time alone.
On a run that leaves the cube unturned, and a state with hypercharge y (T = e(y phi) on it):
  fermions in the common point's doublet: a^m l^n has the trace cos(4 pi m y phi), the longitude's two signs -1 (spin) and -1 (doublet) cancelling; an element that turns the
  orientation is a reflection on spinors, trace 0;
  gauge bosons (no doublet): a^m l^n has 5 cos(4 pi m y phi); T a^m l^n has 3 cos(2 pi (2m+1) y phi), one of the five polarisations being turned round (p = 7; at p = 4, 2 and 0).
    python3 edge_energy.py"""
from fractions import Fraction as Fr
import numpy as np
MATTER = {1: 6, -4: 3, 6: 1, 2: 3, -3: 2, 0: 1}                 # Q, u, e, d, L, nu: 6Y and how many; the conjugates give the same again
BROKEN = {5: 12}                                                 # SU(5)'s bosons outside the Standard Model's group, 6Y = +-5
def lattice(ratio, p, mmax=40, nmax=60, ny=200):
    """even[m] = sum over n of 1/|(m M, n L)|^p, (m, n) not 0; odd[k] = the mean over the bottle of the sum over n of 1/|((2k+1) M/2, 2 y + n L)|^p; M = ratio, L = 1"""
    M = ratio; m = np.arange(0, mmax + 1)[:, None]; n = np.arange(-nmax, nmax + 1)[None]; r2 = (m * M) ** 2 + n ** 2.0; r2[r2 == 0] = np.inf; even = (r2 ** (-p / 2)).sum(1)
    k = np.arange(0, mmax)[:, None, None]; y = ((np.arange(ny) + 0.5) / ny)[None, :, None]; odd = ((((2 * k + 1) * M / 2) ** 2 + (y + n[None]) ** 2) ** (-p / 2)).sum(2).mean(1); return even, odd
def matter(phi, even):
    m = np.arange(1, len(even)); return 2 * sum(d * (np.cos(4 * np.pi * np.multiply.outer(phi * y, m)) @ even[1:]) for y, d in MATTER.items())
def bosons(phi, even, odd, p):
    five, three = (5, 3) if p == 7 else (2, 0); m = np.arange(1, len(even)); k = np.arange(len(odd)); out = 0
    for y, d in BROKEN.items(): out = out - d * (five * 2 * (np.cos(4 * np.pi * np.multiply.outer(phi * y, m)) @ even[1:]) + three * 2 * (np.cos(2 * np.pi * np.multiply.outer(phi * y, 2 * k + 1)) @ odd))
    return out
def lowest(V, grid, tol=1e-6):                                   # the grid holds every candidate exactly; ties are told by the size of the variation, not of the constant
    v = V(grid); lo, hi = v.min(), v.max(); return [float(g) for g, x in zip(grid, v) if x < lo + tol * (hi - lo)]
HANDS = {"Q": 1, "u": -4, "d": 2, "e": 6, "L": -3}
def hands(phi): return ", ".join("%s %s" % (k, {1: "+", -1: "-", 0: "wall"}[int(np.sign(round(np.sin(2 * np.pi * y * phi), 9)))]) for k, y in HANDS.items())
def main():
    grid = np.arange(0, 7200) / 7200.0; name = lambda x: str(Fr(x).limit_denominator(720)); e = 1e-4
    print("The older road's matter once, on runs that leave the cube unturned. Every shape M/L of the cusp's Klein bottle tried; powers p = 7 and p = 4.")
    for p in (7, 4):
        for r in (0.25, 0.5, 1.0, 2.0, 4.0, 8.0):
            even, odd = lattice(r, p, 40 if r >= 0.5 else 80); F = lambda x: matter(np.asarray(x, float), even); G = lambda x: bosons(np.asarray(x, float), even, odd, p); s = np.ptp(F(grid)) / 2
            d1 = float((F([0.25 + e]) - F([0.25 - e]))[0] / 2 / e / s); d2 = float((F([0.25 + e]) + F([0.25 - e]) - 2 * F([0.25]))[0] / e / e / s); b1 = float((G([0.25 + e]) - G([0.25 - e]))[0] / 2 / e / (np.ptp(G(grid)) / 2))
            both = [lowest(lambda x: w * F(x) + G(x), grid) for w in (0.05, 0.5, 1.0, 1.6, 5.0, 50.0)]; assert all(b == both[0] for b in both) or p == 4
            print("p = %d, M/L = %-4s: matter alone: slope at 1/4 %+.0e, second derivative %+.1f, lowest at %s | SU(5)'s other bosons: slope at 1/4 %+.3f | together, six weights of matter to bosons from 0.05 to 50: lowest at %s" % (
                p, r, d1, d2, " ".join(name(x) for x in lowest(F, grid)), b1, " ".join(sorted({" ".join(name(x) for x in b) for b in both}))))
    for x in (Fr(1, 4), Fr(1, 5), Fr(3, 10), Fr(2, 5)): print("phi = %-4s: %s" % (x, hands(float(x))))
if __name__ == "__main__":
    main()
