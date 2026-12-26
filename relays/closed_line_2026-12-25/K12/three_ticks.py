"""K12, on three ticks (Pbca with the edges X, Y, Z): sums over the space's own motions, exact but for the last integral. (1) What hears a sign: half-turns with a shift and mirrors with a shift; and on them
matter's trace is nothing, with a direction and without. (2) The size at which the three strengths meet: the heavy bosons that hear the sign, as if they were all of one mass. No data."""
import itertools, sys
import numpy as np
from fractions import Fraction as Q
from scipy.integrate import quad
# (1) g = diag(s) with the sign of the parity x; what T does is in s = -1, -1, -1 as well
R = list(itertools.product((1, -1), repeat=3)); sign = lambda s: s[1]*s[2]                 # +1 on the half-turn about x and on what T makes of it; a, b, ab and T times them
def matter(s, carried):                                                                    # forms of all degrees, those left by T counted with their hand: det(1 + g), or times the trace on what is carried
    d = (1 + s[0])*(1 + s[1])*(1 + s[2]); return d*(sum(s) if carried else 1)
hear = [s for s in R if sign(s) < 0]; ok = all(matter(s, c) == 0 for s in hear for c in (0, 1))
print('motions that hear the sign: %d of %d kinds; matter on every one of them, as forms and with a direction: %s' % (len(hear), len(R), sorted({matter(s, c) for s in hear for c in (0, 1)})))
assert all(sign(s) == 1 for s in ((1, 1, 1), (-1, -1, -1)))
# (2) bosons of the force: -11/3 for each function (four fields less two ghosts, and their spin), 1/6 for each one-form, T-even, by index one
def heard(t, X, Y, Z):
    e = (X, Y, Z); p = lambda u: np.exp(-u*u/4/t)/np.sqrt(4*np.pi*t); s = 0; N = int(12*np.sqrt(t)/min(e)) + 3; n = np.arange(-N, N)
    half = lambda L: L*p((n + .5)*L).sum(); full = lambda L: L*p(n*L).sum()
    for i in (1, 2): s += (-11/3 - 1/6)*half(e[i])                                         # half-turn about edge i, screw by half of it
    for i in (1, 2): s += (-11/3 + 1/6)*half(e[(i + 1) % 3])*full(e[(i + 2) % 3])          # mirror across edge i, glide by half of the next
    return -2*s/8                                                                          # sign less no sign: -2; one eighth of the cell
def step(t, X, Y, Z):
    """a scalar in the five that is a step: one-forms that T turns round, 1/3 for each complex one by index; the trace on every motion that hears the sign is -1"""
    e = (X, Y, Z); p = lambda u: np.exp(-u*u/4/t)/np.sqrt(4*np.pi*t); N = int(12*np.sqrt(t)/min(e)) + 3; n = np.arange(-N, N); half = lambda L: L*p((n + .5)*L).sum(); full = lambda L: L*p(n*L).sum()
    return -2/8*(1/3)*sum(-half(e[i]) - half(e[(i + 1) % 3])*full(e[(i + 2) % 3]) for i in (1, 2))
def meets(X, Y, Z, heard=heard, top=11/3):
    """heard(t) goes from 0 to 11/3; the mass m with the same integral of dt/t: 11/3 (gamma + ln m^2 + ...) """
    f = lambda u: heard(np.exp(u), X, Y, Z); a = quad(f, -9, 0, limit=300)[0]; b = quad(lambda u: top - f(u), 0, 9, limit=300)[0]; return np.exp(-(np.euler_gamma - (a - b)/top)/2)
print('goes to 11/3: %.6f' % heard(60., 1, 1, 1)); m = meets(1, 1, 1); print('equal edges: the three strengths meet at %.4f over the edge, that is %.4f times (2 pi over the edge)' % (m, m/2/np.pi))
for e in ((1, 1, 2), (2, 1, 1), (1, 2, 3)): print('   edges %s: %.4f over the first' % (e, meets(*e)*e[0]/1))
md = meets(1, 1, 1, step, 1/3); print('with a scalar that is a step: its light doublet counts from %.4f over the edge, %.4f times the size at which the three meet (goes to 1/3: %.6f)' % (md, md/m, step(60., 1, 1, 1)))
print('scales as it should: %s' % (abs(meets(2, 2, 2)*2 - m) < 1e-6)); ok &= abs(heard(60., 1, 1, 1) - 11/3) < 1e-6
# (3) the weights: index of strong, weak, charge
half = Q(1, 2); fam = {'Q': (3, 2, Q(1, 6), 1), 'u': (3, 1, Q(2, 3), 0), 'd': (3, 1, Q(1, 3), 0), 'L': (1, 2, Q(1, 2), 1), 'e': (1, 1, Q(1), 0)}
ind = lambda c, w, y: (half*w if c == 3 else 0, half*c if w == 2 else 0, Q(3, 5)*y*y*c*w); add = lambda L: tuple(sum(x) for x in zip(*L))
on, off = add([ind(*v[:3]) for v in fam.values() if v[3]]), add([ind(*v[:3]) for v in fam.values() if not v[3]]); XY = tuple(2*x for x in ind(3, 2, Q(5, 6)))
print('weights (strong, weak, charge): matter that hears the sign %s, that does not %s; the force that hears it %s, that does not %s' % tuple(tuple(str(x) for x in v) for v in (on, off, XY, tuple(5 - x for x in XY))))
r = (2, -3, 1); dot = lambda v: sum(a*b for a, b in zip(r, v)); ok &= dot((1, 1, 1)) == dot(XY) == dot((3, 2, 0)) == dot((2, 2, 2)) == 0
print('twice the strong, less three times the weak, and once the charge (of inverse strengths): what is alike for all %s, the force that hears the sign %s, the light forces %s, a light family %s; so it is nothing at every size' % (dot((1, 1, 1)), dot(XY), dot((3, 2, 0)), dot((2, 2, 2))))
print('   matter that hears the sign %s, matter that does not %s: so a history turns it by %s E; a light weak doublet %s' % (dot(on), dot(off), dot(on), dot((0, half, Q(3, 10)))))
print('DECISIVE: on three ticks no motion that hears the sign has a trace on matter: %s' % ('yes' if ok else 'NO')); sys.exit(0 if ok else 1)
