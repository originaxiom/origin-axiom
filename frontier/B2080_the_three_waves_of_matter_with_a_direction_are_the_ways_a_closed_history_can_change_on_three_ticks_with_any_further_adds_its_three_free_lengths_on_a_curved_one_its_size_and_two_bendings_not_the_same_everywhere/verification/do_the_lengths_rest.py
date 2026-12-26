"""B2080, a remark: do the three lengths of three ticks come to rest, and with which fields? Main's own second computation of M67 (sm3) and M174 (agy-002). One loop, everything without mass in seven dimensions, the volume held at one. Pure numbers.
The motions: shifts; three half-turns R with half a step; space turned over, T, about a point; three mirrors M = T R with half a step. cost(L) = sum over the motions of c_g E_g(L), c_g = (trace on what is a fermion) - (trace on what is a boson); T hears no length.
A check that can fail: the sum of a field's traces over the eight, divided by eight, is how many of its states are light, and that has to be what the page says is light."""
import itertools, math, sys
import numpy as np
from scipy.optimize import minimize
from scipy.special import zeta

N = 7; n1, n2, n3 = (a.ravel().astype(float) for a in np.meshgrid(*[np.arange(-N, N + 1)] * 3, indexing='ij')); keep = (n1**2 + n2**2 + n3**2) > 0; n1, n2, n3 = n1[keep], n2[keep], n3[keep]
K = 24; h, m = (a.ravel().astype(float) for a in np.meshgrid(np.arange(-K, K) + .5, np.arange(-K, K + 1), indexing='ij'))


def shift(L): a, b, c = L; return a * b * c * np.sum((n1**2 * a * a + n2**2 * b * b + n3**2 * c * c)**-3.5)
def mirror(glide, other): return 16 / 15 * glide * other * np.sum((h * h * glide * glide + m * m * other * other)**-3.0)
def turn(l): return 2 * math.pi / 5 * 62 * zeta(5) * l**-4
def cost(L, c): a, b, d = L; return c[0] * shift(L) + c[1] * turn(a) + c[2] * turn(b) + c[3] * turn(d) + c[5] * mirror(b, d) + c[6] * mirror(d, a) + c[7] * mirror(a, b)      # the mirror across 1 glides along 2, and so on round


FORM = {0: (1, 1, 1, 1), 1: (3, -1, -3, 1), 3: (1, 1, -1, -1)}      # traces of a shift, a half-turn, T and a mirror on numbers, on steps, on the volume


def field(k, real, sign, letters):                                  # `real` states on forms of degree k; sign: minus with records 2 and 3; letters: what T does to its letters, + or -
    s, r, t, u = FORM[k]; e = -1 if sign else 1; return real * np.array([s, r, e * r, e * r, letters * t, letters * u, e * letters * u, e * letters * u], float)


def force(parted): return sum(field(0, 2 * 12, s, 1) + field(1, 12, s, 1) for s in (False, parted))          # two waves on numbers and three on steps, for each of the 24
def matter(copies): return np.array([256. * copies] + [0.] * 7)
def light(c): return c.sum() / 8
def scalars(volume, steps, letters): return field(3, 2 * volume[0], False, letters) + field(3, 2 * volume[1], True, letters) + field(1, 2 * steps[0], False, letters) + field(1, 2 * steps[1], True, letters)      # how many without and with the sign, on the volume and on steps


def rest(c, starts=5, span=1.9):
    f = lambda p: cost((math.exp(p[0]), math.exp(p[1]), math.exp(-p[0] - p[1])), c); out = []
    for p in itertools.product(np.linspace(-span, span, starts), repeat=2):
        r = minimize(f, p, method='Nelder-Mead', bounds=[(-2.7, 2.7)] * 2, options=dict(xatol=1e-7, fatol=1e-6, maxiter=700)); L = (math.exp(r.x[0]), math.exp(r.x[1]), math.exp(-r.x[0] - r.x[1])); out.append((r.fun, max(L) > 9 or min(L) < .12, L))
    runs, stays = [o for o in out if o[1]], sorted(o for o in out if not o[1]); return ("rests", stays[0][2], stays[0][0]) if stays and (not runs or min(runs)[0] > stays[0][0] - 1) else ("runs", None, min(runs)[0])


GRAV = np.array([14., 2, 2, 2, 2, 6, 6, 6]); BARE = lambda parted=True, copies=3: matter(copies) - force(parted); NO_MIRROR = np.array([1, 1, 1, 1, 1, 0, 0, 0])
CASES = [("the list of the argument, parted", BARE(), None), ("the same, whole", BARE(False), None), ("the same, with gravity's waves", BARE() - GRAV, None), ("the same, without the mirrors", BARE() * NO_MIRROR, None), ("twelve copies of matter", BARE(copies=12), None), ("thirteen", BARE(copies=13), None),
         ("the 65 of B2101, 33 on the volume and 32 on steps, their letters turned", None, scalars((33, 0), (0, 32), -1)), ("the 33 on the volume alone, their letters turned", None, scalars((33, 0), (0, 0), -1)), ("each of the 65 on the volume and on steps, their letters turned", None, scalars((33, 32), (33, 32), -1)),
         ("the 33 on the volume, letters not turned", None, scalars((33, 0), (0, 0), 1)), ("all 65 on the volume, letters not turned", None, scalars((33, 32), (0, 0), 1)), ("the 65 as B2101 has them, letters not turned", None, scalars((33, 0), (0, 32), 1))]

if __name__ == "__main__":
    one = (1., 1., 1.); print("at equal lengths: a shift counts %.2f, three half-turns %.2f, three mirrors %.2f; the list of the argument, whole %.0f, parted %.0f" % (shift(one), 3 * turn(1.), 3 * mirror(1., 1.), cost(one, BARE(False)), cost(one, BARE())))
    print("light states: the force whole %g, parted %g; gravity %g; matter %g" % (light(force(False)), light(force(True)), light(GRAV), light(matter(3))))
    for name, c, s in CASES:
        c = BARE() - s if c is None else c; how, L, v = rest(c)
        print("%-74s%s shift %5d, mirrors %4d %4d %4d: %s" % (name, "" if s is None else " (light: %g)" % light(s), c[0], c[5], c[6], c[7], "it rests at %.3f, %.3f, %.3f" % L if how == "rests" else "it runs"))
