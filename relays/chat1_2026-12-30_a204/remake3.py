"""A204: the curvature line of remake2.py printed False, by rounding (z is 10^-18 beside x = 1). Exactly, with whole
fractions: sign of 2(xy+yz+zx)-x^2-y^2-z^2 = 2 z (x+y) - z^2 - (x-y)^2 at x = 1, y = 1 + k sqrt(z)."""
from fractions import Fraction as F
z = F(1, 10**18); r = F(1, 10**9)
for k in (0, 1, F(19, 10), F(21, 10), 4):
    y = 1+k*r; print('k =', float(k), ' curvature > 0:', 2*z*(1+y)-z*z-(1-y)**2 > 0,
                    '  number:', float(((1-y)**2*(1+y-z)+z*(z-1)*(z-y))/(y*z)))
