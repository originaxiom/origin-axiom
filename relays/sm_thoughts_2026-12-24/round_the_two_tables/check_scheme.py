"""letters only: what changes if strengths and masses are taken in the books' usual scheme instead of the one that keeps all directions"""
from fractions import Fraction as f
c3, c2, y = f(4, 3), f(3, 4), lambda q: f(3, 5) * q * q                                                               # weights of the three forces, the first in its unified measure
d = [c3 + c3, c2, y(f(1, 6)) + y(f(1, 3))]; e = [0, c2, y(f(1, 2)) + y(f(1))]; diff = sum(d) - sum(e)
print("d less e, sum of the legs' weights:", diff, "-> d over e grows by half of it, rho by all of it:", diff); g = f(20, 37); print("the three strengths: 4 pi/x grows by a third of the force's own weight, 3 for the third, 0 for the first: rho by", g, "| together", diff + g, float(diff + g))
F, gg, h, m = 17.22, 2 * 0.4637, 2 * 0.4637, 2.00; print("N for the long relation: %.2f - 20/37 (11 g + h/10 - 4 m/5) = %.2f - %.2f = %.1f; in the books' scheme %.1f" % (F, F, float(g) * (11 * gg + h / 10 - .8 * m), F - float(g) * (11 * gg + h / 10 - .8 * m), F - float(g) * (11 * gg + h / 10 - .8 * m) + float(diff + g)))
