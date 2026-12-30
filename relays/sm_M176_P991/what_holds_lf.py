"""M176 (P-991): L F, a sphere (size b) times a line s, turned over.  Records: (-x, -s) and (-x, 2 l - s), each with the sign; turn: (half a round about the axis, l - s).  Fields in seven directions without mass: the force (24), matter (16 states, own spin with a direction), what gives mass (5 letters, 3 directions); gravity's own waves are left out.
Letters and pure numbers.   python3 what_holds_lf.py"""
import math
import numpy as np
N = 260; l_ = np.arange(N); lam = l_ * (l_ + 1.); mult = 2 * l_ + 1.; alt = (-1.) ** l_; pi = math.pi
u = np.linspace(math.log(3e-4), math.log(4e3), 6000); t = np.exp(u); heat = lambda c, e: np.exp(-np.outer(t, e)) @ c; small = t < 4e-3
functions = np.where(small, 1 / t + 1 / 3 + t / 15, heat(mult, lam)); tangent = np.where(small, (functions - 1) * np.exp(np.minimum(t, 1.)), heat(mult[1:], lam[1:] - 1))              # on the unit sphere: functions; one of the two sorts of ways along it, without what they cost by the curving
def spinor(Q):
    """a spinor of charge Q: 2 Q waves that cost nothing, then twice 2 Q + 2 k at k k + 2 Q k"""
    k = np.arange(1., N); return np.where(small, 2 / t - 1 / 3, 2 * Q + heat(2 * (2 * Q + 2 * k), k * k + 2 * Q * k))
force = 24 * (5 * functions - 2); matter = 16 * 4 * 2 * sum(spinor(Q) for Q in (1.5, .5, .5)); giver = 10 * (functions + 2 * tangent); mirror = heat(np.ones(N), lam); mirror = np.where(small, np.sqrt(pi / t) / 2, mirror)
print("light on the sphere, by the shift 2 l: force %.0f, matter %.0f, what gives mass %.0f" % (force[-1], matter[-1], 10 * functions[-1])); far = t < 3e-2; chk = np.argmin(abs(t - .01)); print("matter's heat at a short time beside 768/t: %.3f" % (matter[chk] * t[chk] / 768))
def F(l, sign=True):
    """what goes round along the line, in 1/b^4, l in b.  Shift by l with the mirror: force 12 - 12, matter nothing, what gives mass 4 - 6; shift by 2 l: all"""
    tot = 0.
    for n in range(1, 41): th = force - matter + giver if n % 2 == 0 else mirror * (-2. if sign else 72 - 10.); tot += np.trapezoid((4 * pi * t) ** -2.5 * np.exp(-(n * l) ** 2 / 4 / t) * th, u)
    return -l / 2 * tot
print("what goes round along the line, times l^4 (above nothing: it pushes), l in b:", "; ".join("%g: %.2f" % (l, F(l) * l ** 4) for l in (.3, .5, 1, 2, 3, 6, 12)))
z5 = 1.0369278; print("by hand at long l: %.2f; force and matter alone %.2f" % tuple(-math.gamma(2.5) / 2 / pi ** 2.5 * (o * 31 / 32 + e / 32) * z5 for o, e in ((-2, 72 - 640 + 10), (0, 72 - 640))))
flips = heat(alt, lam); ends = 24 * (3 * flips - 2) + 10 * flips - 20 * heat(alt[1:], lam[1:] - 1) - 2 * heat(alt * mult, lam); w0 = 1 / (128 * pi ** 2)                                  # the turn: force, what gives mass; the records: what gives mass alone, 6 - 4
print("heat of what turns the line round at time 0.004, 0.02: %.3f, %.3f (3 at none, by hand: two points, 30 - 24, over 4)" % tuple(np.interp(x, t, ends) for x in (.004, .02)))
for x in (4, 8, 16): s = t > 1 / x ** 2; print("   the ends weigh, b = %d a: %.5f/a^4, of it by the leading power %.5f" % (x, -w0 * np.trapezoid(ends[s] / t[s] ** 2, u[s]) / x ** 4, -w0 * 1.5))
def rest(x):
    """x = b over the shortest length a: the length at which the line rests, F - l F' = what the ends weigh below nothing; the constant is fitted so that the four are flat"""
    s = t > 1 / x ** 2; w = w0 * np.trapezoid(ends[s] / t[s] ** 2, u[s]); G = lambda l: F(l) - l * (F(l * 1.005) - F(l * .995)) / (.01 * l); lo, hi = .1, 40.
    for _ in range(26): m = (lo * hi) ** .5; lo, hi = (m, hi) if G(m) > w else (lo, m)
    l = (lo * hi) ** .5; return l, F(l * 1.02) - 2 * F(l) + F(l * .98) > 0
for x in (3, 4, 6, 8, 12): l, ok = rest(x); print("   b = %2d a: the line rests at l = %.1f a = %.2f b, %s; the label's own force holds the sphere there (l below pi b): %s" % (x, l * x, l, "a valley" if ok else "a top", l < pi))
# the sphere: Einstein's law with a field through it, curving 1/(b b) on the sphere, nothing on the line and in the four (b = kk = 1)
ff, La = 1., .5; R = 2.; need = {"four": 0 - R / 2, "sphere": 1 - R / 2, "line": 0 - R / 2}; have = {"four": -ff / 2 - La, "sphere": ff / 2 - La, "line": -ff / 2 - La}; print("the sphere with a field through it, kk f f = 1/(b b), and the constant 1/(2 b b): the law holds along the four, the sphere, the line:", all(abs(need[k] - have[k]) < 1e-12 for k in need))
half = {m: math.cos(pi * m) for m in (1, 0, -1)}; print("light matter that the records keep, turning number and what the turn does (+ one hand, - the other): 3/2:", {m: int(-round(half[m])) for m in half}, "and {0: 1}; 1/2: {0: 1}; net", sum(int(-round(v)) for v in half.values()) + 2)
