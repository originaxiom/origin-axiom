"""What the sign of an induced strength can and cannot tell. Heavy charged levels on a plain cubic box of edge 1 (unit of length), a stand-in for a history. No data.
Each charged matter level m adds, with one positive factor, the integral of e^(-t m m) dt/t from the cut e on. With the powers of the cut thrown away (zeta) the same sum is zeta'(0),
and with the one light wave down to the momentum q the finite part is zeta'(0) - ln(q q)."""
import numpy as np
from scipy.integrate import quad
n = np.arange(-9, 10); N2 = (n[:, None, None]**2 + n[None, :, None]**2 + n[None, None, :]**2).ravel(); N2 = N2[N2 > 0]
heavy = lambda t: np.exp(-4*np.pi**2*N2*t).sum(); images = lambda t: (4*np.pi*t)**-1.5*np.exp(-N2/(4*t)).sum()
for t0 in (.05, .08, .12):                                          # the split must not matter
    F = quad(lambda u: heavy(np.exp(u)), np.log(t0), 4, limit=200)[0] + quad(lambda u: images(np.exp(u)), -12, np.log(t0), limit=200)[0] - (4*np.pi)**-1.5*t0**-1.5/1.5
    z = F - np.log(t0) - np.euler_gamma; print('split %.2f: zeta(0) = -1, zeta\'(0) = %.4f' % (t0, z))
print('with a cut e, heavy levels only (always positive):', ['%.3g' % quad(lambda u: heavy(np.exp(u)), np.log(e), 4, limit=200)[0] for e in (.1, .03, .01)])
print('with zeta and the light wave, q = 0.1, 1, 10 over the edge:', ['%.2f' % (z - 2*np.log(q)) for q in (.1, 1, 10)])
print('light waves, forces\' own waves counted, n whole generations: -11 + 4n/3, -22/3 + 4n/3, 4n/3; n = 3: %.2f %.2f %.2f' % (-11 + 4, -22/3 + 4, 4))
