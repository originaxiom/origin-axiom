"""M67: do the three lengths of three ticks come to rest? What goes round, one loop, by shape. Own code.
python3 relays/sm3_bank/M67/do_they_rest.py [--control]   (the control gives the parted waves no sign of their own on the two records and drops the matter's sign: exit 1)"""
import sys
from math import gamma, pi, log, exp
import numpy as np
from scipy.optimize import minimize, minimize_scalar, brentq

CONTROL = "--control" in sys.argv[1:]
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""), flush=True)


# ------------------------------------------------ sums over all ways, good for any shape
U = np.arange(-16, 16, 0.08)
T = np.exp(U)
nn = np.arange(-9, 10)


def th(x):
    """sum exp(-pi n^2 x)"""
    x = np.asarray(x, float)
    y = np.where(x < 1, 1 / x, x)
    return np.where(x < 1, 1 / np.sqrt(x), 1) * np.exp(-pi * nn[:, None] ** 2 * y).sum(0)


def th2(x):
    """sum exp(-pi (n + 1/2)^2 x)"""
    x = np.asarray(x, float)
    y = np.where(x < 1, 1 / x, x)
    a = np.exp(-pi * (nn[:, None] + 0.5) ** 2 * y).sum(0)
    b = ((-1.0) ** nn[:, None] * np.exp(-pi * nn[:, None] ** 2 * y)).sum(0) / np.sqrt(x)
    return np.where(x < 1, b, a)


def shifts(L, s=3.5):
    f = np.ones_like(T)
    for l in L:
        f = f * th(T * l * l)
    return pi ** s / gamma(s) * 0.08 * (T ** s * (f - 1)).sum()


def mirror(a, b):
    """across a mirror that slides by half of a: 16/15 a b sum of ((m + 1/2)^2 a^2 + n^2 b^2)^(-3)"""
    return 16 / 15 * a * b * pi ** 3 / 2 * 0.08 * (T ** 3 * th2(T * a * a) * th(T * b * b)).sum()


zeta5 = sum(k ** -5.0 for k in range(1, 4000))
H = 2 * pi / 5 * 2 * 31 * zeta5                  # half-turn about step i: H / L_i^4
one = np.ones(3)
print("1. at equal lengths: shifts %.3f, three half-turns %.1f, three mirrors %.1f" % (shifts(one), 3 * H, 3 * mirror(1, 1)))
say("the same as main's 7.47, 242 and 417", abs(shifts(one) - 7.47) < 0.01 and abs(3 * H - 242) < 0.6 and abs(3 * mirror(1, 1) - 417) < 0.6)


class World:
    """copies of matter, the sign or not, gravity's own waves or not; way: which step the mirror across k slides along"""

    def __init__(self, copies=3, sign=True, gravity=False, way=1):
        g = int(gravity)
        self.N = 5 * 24 + 14 * g - 256 * copies * (-1 if CONTROL else 1)
        force = np.array([24, 0, 0]) if sign and not CONTROL else np.array([24, 24, 24])
        self.h = force * 1 + 2 * g                  # half-turns: trace 1 on a force's wave, 2 on gravity's
        self.m = force * 3 + 6 * g                  # mirrors: 3 and 6
        self.way = way

    def cost(self, L):
        """eight times the energy, in units of one state's; four further dimensions"""
        L = np.asarray(L, float)
        E = self.N * L.prod() * shifts(L) + (self.h * H / L ** 4).sum()
        for k in range(3):
            if self.m[k]:
                a, b = (k + self.way) % 3, (k - self.way) % 3
                E += self.m[k] * mirror(L[a], L[b])
        return -E

    def shape(self, x):
        """at volume one; x: logarithms of L1 and L2"""
        return self.cost(np.exp([x[0], x[1], -x[0] - x[1]]))


w0, w1 = World(sign=False), World()
print("   three copies, equal lengths: force whole %.0f, parted %.0f" % (w0.cost(one), w1.cost(one)))
say("main's numbers again: pulled shut by 31,034 and 7,119", abs(w0.cost(one) + 31034) < 5 and abs(w1.cost(one) + 7119) < 5)

# ------------------------------------------------ the same by the waves: heat, the three further directions
def heat(L, s, tr, sg, way=1):
    """trace of exp(-s k^2) over the waves that are left, by the ways round and by the waves"""
    L = np.asarray(L, float)
    q = L / np.sqrt(4 * pi * s)
    ways = tr[0] * np.prod([q[i] * th(L[i] ** 2 / (4 * pi * s)) for i in range(3)])
    ks = [2 * pi * np.arange(-60, 61) / l for l in L]
    e = [np.exp(-s * k ** 2) for k in ks]
    waves = tr[0] * np.prod([x.sum() for x in e])
    alt = (-1.0) ** np.arange(-60, 61)
    for i in range(3):
        ways += tr[1] * sg[i] * q[i] * th2(L[i] ** 2 / (4 * pi * s))
        waves += tr[1] * sg[i] * (e[i] * alt).sum()
        a, b = (i + way) % 3, (i - way) % 3
        ways += tr[2] * sg[i] * q[a] * th2(L[a] ** 2 / (4 * pi * s)) * q[b] * th(L[b] ** 2 / (4 * pi * s))
        waves += tr[2] * sg[i] * (e[a] * alt).sum() * e[b].sum()
    return (ways + tr[3]) / 8, (waves + tr[3]) / 8


L = (1.0, 0.7, 1.9)
pairs = [heat(L, s, (5, 1, 3, -1), sg) for s in (0.01, 0.05, 0.3) for sg in ((1, 1, 1), (1, -1, -1))]
say("by the waves and by the ways, the same", all(abs(p - q) < 1e-9 * abs(p) for p, q in pairs))
low = [heat(L, 60.0, t, sg)[1] for t, sg in (((5, 1, 3, -1), (1, 1, 1)), ((5, 1, 3, -1), (1, -1, -1)), ((14, 2, 6, 2), (1, 1, 1)))]
print("   light states left of one force wave with the plus: %.4f, with the sign: %.4f, of gravity: %.4f (two of the graviton and three lengths)" % tuple(low))
say("two, none, and five", np.allclose(low, [2, 0, 5], atol=1e-6))
# and by plain adding up at places by chance: the half-turn and the mirror
rng = np.random.default_rng(67)
X = rng.random((40000, 2)) * np.array(L)[1:]
r = np.arange(-6, 7)
d = sum((((m + 0.5) * L[0]) ** 2 + (2 * X[:, 0] + a * L[1]) ** 2 + (2 * X[:, 1] + b * L[2]) ** 2) ** -3.5 for m in r for a in r for b in r).mean() * np.prod(L)
say("the half-turn by adding up at places by chance", abs(d * L[0] ** 4 / H - 1) < 0.03, "%.4f of the closed form" % (d * L[0] ** 4 / H))

# ------------------------------------------------ one volume: is there a bottom? is there a valley?
print("2. The ratios, at volume one")


def valleys(w, wide=3.0, step=0.2):
    out = []
    g = np.arange(-wide, wide + 1e-9, step)
    F = np.array([[w.shape((x, y)) for y in g] for x in g])
    for i in range(1, len(g) - 1):
        for j in range(1, len(g) - 1):
            if F[i, j] <= F[i - 1:i + 2, j - 1:j + 2].min():
                s = minimize(w.shape, (g[i], g[j]), method="Nelder-Mead", options={"xatol": 1e-8, "fatol": 1e-9, "maxiter": 4000, "initial_simplex": np.array([[0, 0], [0.09, 0.02], [-0.03, 0.08]]) + (g[i], g[j])})
                slope = [(w.shape(s.x + d) - w.shape(s.x - d)) / 2e-4 for d in (np.array([1e-4, 0]), np.array([0, 1e-4]))]
                assert abs(s.x).max() > 5 or max(map(abs, slope)) < 1e-2 * (1 + abs(s.fun)), slope
                if abs(s.x).max() < 5 and not any(np.allclose(s.x, o[0], atol=1e-3) for o in out):
                    out.append((s.x, s.fun))
    return out, F


def tube(w, long, r):
    """the cost per length of the long step when the two others are 1 and r (cyclic order), only what survives"""
    i, j = (long + 1) % 3, (long + 2) % 3
    s2 = pi ** 3.5 / gamma(3.5) * 0.08 * (T ** 3.5 * (th(T) * th(T * r * r) - 1)).sum()
    E = w.N * r * s2
    for k, a, b in ((i, 1.0, r), (j, r, 1.0)):
        o = (k + w.way) % 3                         # the mirror across k; if it slides along the long step it is not heard
        if o != long:
            slide, across = (r, 1.0) if o == j else (1.0, r)
            E += w.m[k] * 16 / 15 * slide * 2 * 63 * (pi ** 6 / 945) / slide ** 6
    return -E


NAMES = {}
for nm, w in (("force whole", w0), ("parted by the sign, first way", w1), ("parted, second way", World(way=2)), ("parted, with gravity's waves", World(gravity=True)), ("whole, with gravity's waves", World(sign=False, gravity=True))):
    v, F = valleys(w)
    best = []
    for long in range(3):
        o = min(((tube(w, long, exp(x)) * exp(5 * x / 2) , exp(x)) for x in np.arange(-3, 3.001, 0.01)))   # at one area: per length, cost ~ area^(-5/2)
        best.append(o)
    NAMES[nm] = (v, best)
    print("   %s: valleys %s" % (nm, [tuple([round(float(q), 4) for q in np.exp([a[0], a[1], -a[0] - a[1]])]) + (round(float(b), 1),) for a, b in v] or "none"))
    print("      one step long, the other two together at area one: least cost per length %s, at ratio (next but one)/(next) %s"
          % (", ".join("step %d: %.0f" % (i + 1, b[0]) for i, b in enumerate(best)), ", ".join("%.3f" % b[1] for b in best)))
v1, b1 = NAMES["parted by the sign, first way"]
say("with three copies there is no bottom: a long step 3 with 1 and 2 small together", b1[2][0] < 0 and b1[0][0] > 0 and b1[1][0] > 0)
say("and no valley anywhere on the way", not v1)
# follow it down by the steepest way
x, path = np.zeros(2), []
for i in range(4000):
    h = 1e-4
    g = np.array([w1.shape(x + d) - w1.shape(x - d) for d in (np.array([h, 0]), np.array([0, h]))]) / (2 * h)
    M = np.linalg.inv(np.array([[2.0, 1.0], [1.0, 2.0]]))   # what it costs to move the logarithms at one volume
    s = M @ g
    x = x - 0.02 * s / np.sqrt(s @ np.array([[2.0, 1.0], [1.0, 2.0]]) @ s)
    if i % 40 == 0:
        path.append(np.exp([x[0], x[1], -x.sum()]))
    if -x.sum() > 4:
        break
print("   from equal lengths downhill:", "; ".join("%.2f %.2f %.2f" % tuple(p) for p in path[:9]), "...; the ratio of 1 to 2 at the end %.4f" % exp(x[0] - x[1]))
end = exp(x[0] - x[1])
say("downhill from equal lengths it goes there", -x.sum() > 4 and abs(end / (1 / b1[2][1]) - 1) < 0.1 or abs(end / b1[2][1] - 1) < 0.1)

# ------------------------------------------------ beside B2111: are equal lengths a standstill, and of which kind? (after M68)
def at_equal(w, h=1e-3):
    f = lambda a, b: w.shape((a, b))
    g = np.array([f(h, 0) - f(-h, 0), f(0, h) - f(0, -h)]) / (2 * h)
    H2 = np.array([[f(h, 0) + f(-h, 0) - 2 * f(0, 0), (f(h, h) + f(-h, -h) - f(h, -h) - f(-h, h)) / 4]] * 2) / h ** 2
    H2[1] = H2[0][1], (f(0, h) + f(0, -h) - 2 * f(0, 0)) / h ** 2
    # against what it costs to move the logarithms at one volume, d1^2 + d2^2 + d3^2
    return g, np.linalg.eigvals(np.linalg.solve(np.array([[2.0, 1.0], [1.0, 2.0]]), H2)).real


g0, k0 = at_equal(w0)
g1, k1 = at_equal(w1)
print("   at equal lengths, force whole: slope %s, bend %s; parted: slope %s" % (np.round(g0, 2) + 0.0, np.round(k0), np.round(g1)))
say("force whole, equal lengths are a standstill and a top, the same in every direction; parted, they are none", abs(g0).max() < 1 and max(k0) < 0 and abs(k0[0] / k0[1] - 1) < 1e-2 and abs(g1).max() > 100)

# ------------------------------------------------ how many copies would hold it
print("   how many copies would give a bottom, and where it lies")
X = np.exp(np.arange(-2.4, 2.41, 0.04))


def least(c, kw, mirrors=1):
    w = World(copies=c, **kw)
    w.m = w.m * mirrors
    return min(tube(w, l, x) * x ** 2.5 for l in range(3) for x in X)


def root(f, a, b, *args):
    return brentq(f, a, b, args=args, xtol=1e-3) if f(a, *args) * f(b, *args) < 0 else float("nan")


need = {}
for nm, kw in (("parted", {}), ("whole", {"sign": False}), ("parted, with gravity", {"gravity": True})):
    need[nm] = root(lambda c: least(c, kw), 3, 40)
    print("   %s: a bottom from %.2f copies on" % (nm, need[nm]))
    for c in (12, 13, 14, 16, 24) if nm == "parted" else ():
        v, _ = valleys(World(copies=c, **kw), 1.6, 0.2)
        for a, f in v:
            print("      %d copies: a valley at %s, cost %+.0f, so the size is %s" % (c, np.round(np.exp([a[0], a[1], -a.sum()]), 3), f, "pushed open" if f > 0 else "pulled shut"))
say("three copies are far from enough, twelve too, thirteen do", all(12 < x < 14 for x in need.values()) and need["parted"] < 13)

# ------------------------------------------------ who takes the rest away: the half-turn or the mirror?
w = World()
w.m = w.m * 0
v, _ = valleys(w, 1.6, 0.2)
print("   without the mirrors (space not turned over, and no hand): valleys", [tuple(round(float(q), 4) for q in np.exp([a[0], a[1], -a.sum()])) + (round(float(f), 1),) for a, f in v])
say("without the mirrors three copies hold the ratios", len(v) == 1 and least(3, {}, 0) > 0)
V = World(sign=False)
V.m = V.m * 0
v2, _ = valleys(V, 1.6, 0.2)
print("   the same with the force whole:", [tuple(round(float(q), 4) for q in np.exp([a[0], a[1], -a.sum()])) + (round(float(f), 1),) for a, f in v2])

# ------------------------------------------------ 3. what is light on the long step
print("3. The long step 3, first way: what is left while it is not gone along")
a_ = (np.diag([1, -1, -1]), np.array([.5, .5, 0]), 1)          # the records with their signs; the turn of space with its half-steps
b_ = (np.diag([-1, 1, -1]), np.array([0, .5, .5]), -1)
c_ = (np.diag([-1, -1, 1]), np.array([.5, 0, .5]), -1)
t_ = next((-np.eye(3), np.array(q), 1) for q in [(0.5, 0, 0), (0, 0, 0), (0, .5, 0), (0, 0, .5), (.5, .5, 0), (.5, 0, .5), (0, .5, .5), (.5, .5, .5)]
          if all(sum(((g[0] @ -np.eye(3) + 0)[i, i] == 1) * ((g[0] @ np.array(q) + g[1])[i] % 1) for i in range(3)) == .5
                 and [i for i in range(3) if g[0][i, i] == -1 and (g[0] @ np.array(q) + g[1])[i] % 1 == .5] == [(k + 1) % 3] for k, g in enumerate((a_, b_, c_))))
stay = []
for g in (a_, b_, c_):
    for h in (None, t_):
        A, q, sg = g if h is None else (g[0] @ h[0], g[0] @ h[1] + g[1], g[2])
        if A[2, 2] == 1 and q[2] % 1 == 0:
            stay.append((np.diag(A).astype(int).tolist(), (q % 1).tolist(), sg))
print("   motions that leave the place on step 3 alone:", stay)
say("just one, a mirror across step 1 that slides along step 2, with a plus for all 24 waves: a Klein bottle", len(stay) == 1 and stay[0][0] == [-1, 1, 1] and stay[0][1][1] == .5 and stay[0][2] == 1)
# the two ends: motions that turn step 3 round leave a place on it still, at half their shift
ends = {}
for nm, g in (("record 1", a_), ("record 2", b_), ("record 3", c_), ("nothing", None)):
    for h in (None, t_):
        if g is None and h is None:
            continue
        A, q, sg = h if g is None else (g if h is None else (g[0] @ h[0], g[0] @ h[1] + g[1], g[2]))
        if A[2, 2] == -1:
            ends.setdefault(round(float(q[2] / 2) % 0.5, 6), []).append((nm + ("" if h is None else ", space turned over"), "+" if sg > 0 else "-"))
for z, v in sorted(ends.items()):
    print("   the end at %.2f of step 3: %s" % (z, "; ".join("%s (%s)" % q for q in v)))
say("two ends a quarter of step 3 apart: at the one all signs are plus and both special points lie there, at the other all are minus",
    len(ends) == 2 and sorted(sorted({q[1] for q in v}) for v in ends.values()) == [["+"], ["-"]] and any(q[0].startswith("nothing") for v in ends.values() if v[0][1] == "+" for q in v))
# the parted waves: constant on the small bottle, exp(i k z) with c's half step giving minus one: k = 2 pi (odd) / L3
print("   the parted waves of the force have the least weight 2 pi / L3 there; the known twelve none")

# ------------------------------------------------ 4. a history that cannot be bent: the size alone, four dimensions' measure held
print("4. One length: cost = a/L^5 (curvature; a > 0 hyperbolic, < 0 round) - c/L^10 (what goes round; c > 0 pulls) + l/L^3 (a constant in the law)")


def rests(a, c, l=0.0):
    x = np.exp(np.linspace(-6, 12, 240001))
    f = lambda L: a * L ** -5 - c * L ** -10 + l * L ** -3
    d = -5 * a * x ** 5 + 10 * c - 3 * l * x ** 7             # the slope times L^11
    return [("valley" if d[i] < 0 else "top") + (", four dimensions curved below nothing" if f(x[i]) < 0 else ", above nothing") for i in np.nonzero(np.sign(d[1:]) != np.sign(d[:-1]))[0]]


tab = {}
for nm, a in (("flat", 0.0), ("hyperbolic", 1.0), ("round", -1.0)):
    for nc, c in (("pulls", 0.01), ("pushes", -0.01)):
        for nl, l in (("no constant", 0.0), ("a constant below nothing", -1.0), ("a constant above nothing", 0.2)):
            tab[nm, nc, nl] = rests(a, c, l)
            print("   %-10s, what goes round %-6s, %-24s: %s" % (nm, nc, nl, "; ".join(tab[nm, nc, nl]) or "never at rest"))
say("without a constant: flat never; hyperbolic a top if it pulls, none if it pushes; round a valley just if it pushes",
    not tab["flat", "pulls", "no constant"] and not tab["flat", "pushes", "no constant"] and tab["hyperbolic", "pulls", "no constant"][0].startswith("top")
    and not tab["hyperbolic", "pushes", "no constant"] and tab["round", "pushes", "no constant"][0].startswith("valley") and not tab["round", "pulls", "no constant"])
# which way does a closed way on a curved history go? force 24 (3 + 2 cos), matter 768 cos^2(x/2) (1 + 2 cos)/3, x the angle by which it turns
f = lambda x, F: F * (3 + 2 * np.cos(x)) - 256 * np.cos(x / 2) ** 2 * (1 + 2 * np.cos(x))
x1, x2 = root(f, 1.0, 2.5, 24) * 180 / pi, root(f, 1.0, 2.5, 0) * 180 / pi
print("   a short way that turns by less than %.1f degrees pushes, by more it pulls (record with a plus); %.1f with a minus, where the force adds nothing" % (x1, x2))
say("at no turn matter wins, at the half-turn it is not there", f(0, 24) == 120 - 768 and abs(f(pi, 24) - 24) < 1e-9)
print("ALL:", ok)
sys.exit(0 if ok else 1)
