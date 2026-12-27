"""sm3's rule beside main's. sm3: two rings x (kept), y (newer), z laid down last, x x + y y + z z = x y z; the next is z' = x y - z; an add keeps x, a tick keeps y. Main: two records p, q."""
import math, random, cmath
from fractions import Fraction as Q
# 1. the share is handed on whole, exactly; by eight letters
def step(s, w): x, y, z = s; n = x * y - z; return (x, n, y) if w == 'add' else (y, n, x)
f = lambda s: s[2] / (s[0] * s[1]); S = [(Q(3), Q(3), Q(3))]; ok = True
for _ in range(8): ok &= all(f(s) == f(step(s, 'add')) + f(step(s, 'tick')) for s in S); S = [step(s, w) for s in S for w in ('add', 'tick')]
print('sm3: handed on whole through eight letters, exactly:', ok, '; an add has the chance y y/(x x + y y):', all(f(step(s, 'add')) / f(s) == s[1]**2 / (s[0]**2 + s[1]**2) for s in S))
# 2. how many ticks before the endless row, from three rings alike
def ticks(rnd):
    x, y, z = 3.0, 3.0, 3.0; n = 0
    for _ in range(60):
        if y > 1e150: break
        if rnd.random() < y * y / (x * x + y * y): x, y, z = x, x * y - z, y
        else: x, y, z = y, x * y - z, x; n += 1
    return n
rnd = random.Random(5); N = 60000; T = [ticks(rnd) for _ in range(N)]; print('sm3: ticks in the mean %.3f; none %.3f, one %.3f, two %.3f, three %.3f' % (sum(T) / N, *[T.count(k) / N for k in range(4)]))
# 3. with real lengths the rule is by e to the length: x = 2 cosh(p/2)
for p, q in ((1, 2), (4, 6), (9, 12)): x, y = 2 * math.cosh(p / 2), 2 * math.cosh(q / 2); print('lengths %g and %g: by squares %.4f, by e to the length %.4f, by the share %.4f' % (p, q, y * y / (x * x + y * y), math.exp(q) / (math.exp(p) + math.exp(q)), q / (p + q)))
# 3b. sm3's own next thought: both are one question on two surfaces. The flat one: go straight on from a point, every direction alike; between the ways u and v lies u + v
rng = random.Random(4); worst = 0
for _ in range(20000):
    u, v = (1.0, 0.0), (0.3, 0.9)
    for _ in range(rng.randint(12, 30)): u, v = ((u[0] + v[0], u[1] + v[1]), v) if rng.random() < .5 else (u, (u[0] + v[0], u[1] + v[1]))
    w = (u[0] + v[0], u[1] + v[1]); ang = lambda a, b: abs(math.atan2(a[0] * b[1] - a[1] * b[0], a[0] * b[0] + a[1] * b[1])); p, q = math.hypot(*u), math.hypot(*v); worst = max(worst, abs(ang(w, v) / ang(u, v) - p / (p + q)))
print('straight ahead on a flat surface, all directions alike: the share p/(p + q), off by less than 1e-4 after a dozen steps:', worst < 1e-4)
# 4. in a history's own numbers: the tick, x = y' and so on: a fixed point of the tick up to one round
import numpy as np
x, y, z = 1j * cmath.sqrt(3) * 0 + 0, 0, 0
# the tick (x, y, z) -> (y, x y - z, x) done twice gives back the same rings: x = z', solve by Newton from random starts, x x + y y + z z = x y z, none of them nothing
def F(v): x, y, z = v; a = (y, x * y - z, x); b = (a[1], a[0] * a[1] - a[2], a[0]); return np.array([b[0] - x, b[1] - y, b[2] - z, x * x + y * y + z * z - x * y * z])
rng = np.random.default_rng(3); seen = set()
for _ in range(400):
    v = rng.normal(size=3) * 2 + 1j * rng.normal(size=3) * 2
    for _ in range(80):
        J = np.array([(F(v + 1e-7 * e) - F(v)) / 1e-7 for e in np.eye(3)]).T; d = np.linalg.lstsq(J, -F(v), rcond=None)[0]; v = v + d
        if abs(d).max() < 1e-13: break
    if abs(F(v)).max() < 1e-9 and min(abs(v)) > .1: x, y, z = v; seen.add((round((x * x / (x * x + y * y)).real, 4), round((x * x / (x * x + y * y)).imag, 4)))
print('the tick in its own numbers: the weight of a tick is one of', sorted((float(x), float(y)) for x, y in seen), '; exp(i pi/3) is', (round(.5, 4), round(3**.5 / 2, 4)))
