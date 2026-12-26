"""M136, question 1: a sign on two of the five letters, the argument's own parting, on the ring of L^k F L F F F F. The first round is worth nothing, so the later ones decide. Lengths and turnings from B2122/verification/longer_rows_out.txt (SnapPy); k = 1 to 4 agree with this seat's own (shapes_of_rows.py). All times together, as there.
With an even number k of L's the turn keeps no sign that this ring carries (signs kept: 01, 10, 11 for odd k, 01 alone for even k): there the first column holds and not the second and third."""
import math
import numpy as np
g = lambda y: math.exp(-y) * (y * y + 3 * y + 3) / 3
f = lambda l, x: 3 * g(l) + 2 * math.cos(x)
m = lambda l, x: 2 * g(l) + 2 * math.cos(x) + 2 * g(2 * l) + 4 * g(3 ** .5 * l) * math.cos(x) + 2 * math.cos(2 * x)
def worth(l, x, five, n=200): return sum(12 / (j * l) ** 5 * l / (2 * (math.cosh(j * l) - math.cos(j * x))) * (f(j * l, j * x) * (abs(sum(np.exp(2j * np.pi * j * np.array(five)))) ** 2 - 1) - 2 * m(j * l, j * x) * np.prod(1 + np.exp(2j * np.pi * j * np.array(five))).real) for j in range(1, n + 1))
R = {1: (.65128, 108.59), 2: (.35701, 85.39), 3: (.22493, 69.70), 4: (.15474, 58.69), 5: (.11301, 50.61), 6: (.08618, 44.46), 8: (.05489, 35.73), 11: (.03237, 27.57), 15: (.01889, 21.12)}
P = {"no phase": [0] * 5, "sign on two": [0, 0, 0, .5, .5], "sign on four": [0, .5, .5, .5, .5], "a fifth each": [.2] * 5}
print("  k   length turning | " + " | ".join("%12s" % p for p in P) + " | sign on two over 12/(l^4 x^2)")
for k, (l, d) in R.items(): x = math.radians(d); w = {p: worth(l, x, v) for p, v in P.items()}; print("%3d %8.5f %7.2f | " % (k, l, d) + " | ".join("%12.3g" % w[p] for p in P) + " | %.2f" % (w["sign on two"] / (12 / (l ** 4 * x ** 2))))
