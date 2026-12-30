"""M113: what goes round on L F, a round sphere times a line, turned over (EXPECT_M113).  Own code, no data.
python3 round_and_line.py [--control]     (the control counts matter for an eighth: exit 1)
Sphere of radius 1, line of length L for a full shift; seven directions in all; cost = - Omega/(32 pi^2), Omega = int dt t^-3 (K_force - K_matter)."""
import itertools, os, sys
from math import pi
import mpmath as mp
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(HERE, os.pardir, "M69"))
from words import lift

CONTROL = "--control" in sys.argv
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""), flush=True)


# ------------------------------------------------ 1. the group: (matrix on the sphere, e, x) sends s to e s + x, L = 1
I3, Ru = np.eye(3), np.diag([-1., -1, 1])
mul = lambda g, h: (g[0] @ h[0], g[1] * h[1], g[1] * h[2] + g[2])
inv = lambda g: (g[0].T, g[1], -g[1] * g[2])
same = lambda g, h: np.allclose(g[0], h[0]) and g[1] == h[1] and abs(g[2] - h[2]) < 1e-12


def word(w, G):
    out = (I3, 1, 0.)
    for x in w:
        out = mul(out, G[x] if x > 0 else inv(G[-x]))
    return out


h = lift((0, 1))
print("1. L F sends the records to", h)
shift, op, T = (I3, 1, 1.), (-I3, -1, 0.), (Ru, -1, .5)
found = []
for x, y in itertools.product([(I3, 1, n * 1.) for n in (-1, 1)] + [(-I3, -1, n * 1.) for n in range(-2, 3)], repeat=2):
    for z in [(Ru, -1, .5 * k) for k in range(-3, 4)]:
        G = {1: x, 2: y}
        if all(same(mul(mul(z, G[k]), inv(z)), word(h[k], G)) for k in (1, 2)) and len({x[1], y[1]}) == 2:
            found.append((x, y, z))
say("the closing holds with one record a shift, the other the opposite point with the line turned round, and T a half-turn", len(found) > 0, "%d ways to write it" % len(found))
x, y, z = found[0]
print("   shift: record", 1 if x[1] == 1 else 2, "; the sign: carried by record", 2 if x[1] == 1 else 1, "; T keeps two points of the sphere at one place of the line; det of T on the three directions", np.linalg.det(z[0]) * z[1])

# ------------------------------------------------ 2. states on the sphere
lmax = 400
l = np.arange(lmax)
E = l * (l + 1.)
F = lambda t: ((2 * l + 1) * np.exp(-t * E)).sum()
A = lambda t: ((-1.) ** l * np.exp(-t * E)).sum()               # T on functions
B = lambda t: ((-1.) ** l * (2 * l + 1) * np.exp(-t * E)).sum()     # b
C = lambda t: np.exp(-t * E).sum()                              # b T
kn = np.arange(-400, 401)


def line(t, L):
    """over whole shifts, over half shifts"""
    if t < L * L / 4 / pi:
        w = L / np.sqrt(4 * pi * t)
        return w * np.exp(-(kn * L) ** 2 / (4 * t)).sum(), w * np.exp(-((kn + .5) * L) ** 2 / (4 * t)).sum()
    e = np.exp(-t * (2 * pi * kn / L) ** 2)
    return e.sum(), ((-1.) ** kn * e).sum()


charges = [1.5, .5, .5, -.5, -.5, -1.5]


def M(t, zero=True):
    s = 0
    for q in charges:
        nu = abs(q) + np.arange(1, lmax)
        s += (4 * nu * np.exp(-t * (nu ** 2 - q * q))).sum() + (2 * abs(q) if zero else 0)
    return s


# the law on the sphere, tried by matrices: spin with charge q on a grid of the angle is slow; the square is checked by the heat's first terms and by the whole curving
t = .002
say("matter's heat begins as twelve plain states", abs(M(t) * t / 12 - 1) < 2e-3, "%.5f" % (M(t) * t / 12))
# second term of the heat of the law's square: for charge q it is 2 (1/t) (1 + t (1/3 - 1/2) + ...) with no first power of q
s2 = np.array([(4 * (abs(q) + np.arange(1, 4000)) * np.exp(-1e-4 * ((abs(q) + np.arange(1, 4000)) ** 2 - q * q))).sum() + 2 * abs(q) for q in charges])
say("and each charge has the next term -1/3, as the curving asks", np.allclose((s2 - 2e4), -1 / 3, atol=2e-3))
print("   (2/t) x (1 - t/6): R/6 less R/4 with R = 2")


def force(t, L, sign):
    """for one plain wave (sign = 1) or one that b hears (-1); a quarter for the four sorts"""
    a, hlf = line(t, L)
    return ((5 * F(t) - 2) * a + (3 * A(t) - 2) + sign * (B(t) + 3 * C(t) * hlf)) / 4


print("   light states of a wave of the force: %.6f plain, %.6f with the sign" % (force(60, 1.3, 1), force(60, 1.3, -1)))
say("two and none", abs(force(60, 1.3, 1) - 2) < 1e-9 and abs(force(60, 1.3, -1)) < 1e-9)
say("each special point is heard as -1 of one state an eighth, for either sort", abs((3 * A(1e-3) - 2) + .5) < 2e-3)

# ------------------------------------------------ 3. light matter, by matrices
# zero ones on the sphere: |2q| for each q, spin of the round j = |q| - 1/2, sitting on the spin that goes with the sign of q
tot, trT = 0, 0.
hands = {1: [], -1: []}
for s_, d in itertools.product((1, -1), (1, 0, -1)):               # label: the history's spin, the direction (0: along the line)
    q = s_ / 2 + d
    j = abs(q) - .5
    # half-turn about the axis: the sum of cos(pi m); line turned round: the sign of the spin, of the label's spin, and -1 on the direction along the line
    chi = sum(np.cos(pi * m) for m in np.arange(-j, j + 1))
    tot += int(2 * abs(q))
    if q > 0:                                                      # b joins q with -q: one of each two is left
        for m in np.arange(-j, j + 1):
            hands[int(round(np.sign(q) * s_ * (-1 if d == 0 else 1) * np.cos(pi * m)))].append(int(m))
    trT += np.sign(q) * s_ * (-1 if d == 0 else 1) * chi
print("3. light ones on the sphere: %d; b changes q for -q, so half of them are left: %d; T has the trace %+.0f there" % (tot, tot // 2, trT / 2))
n1, n2 = (tot / 2 + abs(trT) / 2) / 2, (tot / 2 - abs(trT) / 2) / 2
say("four of the one hand and one of the other: three net, and one pair beside", (n1, n2) == (4, 1))

print("   their charges under the turning of the sphere about the axis: the one hand", sorted(hands[-1]), ", the other", sorted(hands[1]))
say("net: + 1, - 1 and 0; the pair beside them has none", sorted(hands[-1]) == [-1, 0, 0, 1] and hands[1] == [0])
turn = lambda a: np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1.]])
say("that turning goes along with all four sorts of motion", all(np.allclose(turn(.7) @ g, g @ turn(.7)) for g in (I3, -I3, Ru, -Ru)))
print("   a field that runs through the sphere comes back with the sign of the motion's determinant there: shift %+.0f, b %+.0f, T %+.0f, b T %+.0f" % tuple(np.linalg.det(g) for g in (I3, -I3, Ru, -Ru)))
say("so it has to carry the sign of the records itself", [round(np.linalg.det(g)) for g in (I3, -I3, Ru, -Ru)] == [1, -1, 1, -1])

# ------------------------------------------------ 4. what hears the length of the line
U = np.linspace(np.log(1e-6), np.log(400), 6001)
TT = np.exp(U)


def heard(L, sign_on=True):
    """Omega's part that hears L and is not plain L: shifts and half shifts; force and matter"""
    f = m = g = 0.
    keep = TT > L * L / 700
    for t in TT[keep]:
        a, hlf = line(t, L)
        a -= L / np.sqrt(4 * pi * t)
        w = t ** -2
        f += w * 24 * (5 * F(t) - 2) * a / 4
        m += w * (8 if CONTROL else 64) * M(t) * a / 4
        g += 0 if sign_on else w * 24 * 3 * C(t) * hlf / 4
    # beyond the last t only the light ones: a -> 1 - L/sqrt(4 pi t)
    t1 = TT[-1]
    tail = 1 / (2 * t1 ** 2) - L / np.sqrt(4 * pi) / (2.5 * t1 ** 2.5)
    d = U[1] - U[0]
    f, m, g = f * d + 24 * 3 * tail / 4, m * d + 64 * 10 * tail / 4, g * d + (0 if sign_on else 72 / 4 / (2 * t1 ** 2))
    return f, m, g


z7 = float(mp.zeta(7))
short = heard(.05)
flat = lambda N, L: N * 4 * pi * L / 4 * (2 * z7 / L ** 7) * 4 ** 3.5 * float(mp.gamma(3.5)) / (4 * pi) ** 1.5
print("4. a short line, L = 0.05: force %.4g and matter %.4g, by flat space %.4g and %.4g" % (short[0], short[1], flat(120, .05), flat(768, .05)))
say("for a short line it is M67's 120 and 768", abs(short[0] / flat(120, .05) - 1) < .02 and abs(short[1] / flat(768, .05) - 1) < .02)
print("   L (in sphere radii) | force, shifts | matter, shifts | force, half shifts | cost that hears L, x 32 pi^2: with the sign | force whole")
Ls = [.5, 1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10, 14, 20]
ws, ww = [], []
for L in Ls:
    f, m, g = heard(L, False)
    ws.append(m - f); ww.append(m - f - g)
    print("   %5.1f  %12.4g %12.4g %12.4g   %12.4g %12.4g" % (L, f, m, g, ws[-1], ww[-1]))
say("with the sign it pushes the line open, at every length tried, and bends upward",
    all(x > 0 for x in ws) and all(x > y for x, y in zip(ws, ws[1:])) and all((ws[i + 1] - ws[i]) / (Ls[i + 1] - Ls[i]) < (ws[i + 2] - ws[i + 1]) / (Ls[i + 2] - Ls[i + 1]) for i in range(len(Ls) - 2)))
i = int(np.argmin(ww))
say("with the force whole it pushes when short and pulls when long", ww[0] > 0 and ww[-1] < 0 and 0 < i < len(Ls) - 1, "least cost near L = %.1f" % Ls[i])
say("for a long line by powers: 4630 against 1178", abs(-(ww[-1] - ws[-1]) / ws[-1] / (72 * 2 * 31 / 568 / 2) - 1) < .03, "%.3f and %.3f" % (-(ww[-1] - ws[-1]) / ws[-1], 72 * 31 / 568))

if CONTROL:
    sys.exit(0 if ok else 1)
# ------------------------------------------------ 5. what does not hear L
mp.mp.dps = 30


def zeta_sum(nu0, q, mult):
    """sum over nu = nu0, nu0 + 1, ... of mult nu (nu^2 - q^2)^(5/2), in the known sense"""
    N = 30
    s = sum(mult * (nu0 + k) * mp.mpf((nu0 + k) ** 2 - q * q) ** mp.mpf('2.5') for k in range(N))
    a = nu0 + N
    return s + sum(mult * mp.binomial(mp.mpf('2.5'), k) * (-q * q) ** k * mp.zeta(-6 + 2 * k, a) for k in range(0, 26) if -6 + 2 * k != 1)


pref = mp.gamma(mp.mpf('-2.5')) / mp.sqrt(4 * mp.pi) / 4
half = mp.mpf(1) / 2
fb = 24 * 5 * pref * zeta_sum(3 * half, half, 2)
mb = 64 * pref * sum(zeta_sum(mp.mpf(abs(q)) + 1, mp.mpf(q), 4) for q in charges)
print("5. the part that goes as L, for each unit of L: force %.4f, matter %.4f; cost %.4f x L / (32 pi^2)" % (float(fb), float(mb), float(mb - fb)))
tt = np.array([.01, .02])
coef = [(A(t) - .5 - t / 4) / t ** 2 for t in tt]
print("   the two points: 3 A - 2 with A = 1/2 + t/4 + %.4f t^2" % (2 * coef[0] - coef[1]))
say("so a logarithm of the size, 9/2 ln r", abs(2 * coef[0] - coef[1] - .125) < 1e-3)


def points(t0=1.):
    """24/4 int t^-3 (3 A - 2), the powers left out in the known sense, the logarithm counted from t = 1"""
    u = np.linspace(np.log(1e-2), np.log(60), 8001)
    t = np.exp(u)
    y = np.array([3 * A(v) - 2 - (-.5 + .75 * v + (.375 * v * v if v < 1 else 0) if v < 1 else 0) for v in t]) * t ** -2
    v = (y.sum() - (y[0] + y[-1]) / 2) * (u[1] - u[0]) + 1 / (2 * 60 ** 2)
    # the powers from 0 to 1 in the known sense: -.5 t^-3 -> .25 ; .75 t^-2 -> -.75 ; t^-1 -> 0 from t = 1; below 0.01 the rest is small
    return 6 * (v + .25 - .75)


def opposite():
    u = np.linspace(np.log(1e-2), np.log(60), 8001)
    t = np.exp(u)
    y = np.array([B(v) for v in t]) * t ** -2
    return 6 * ((y.sum() - (y[0] + y[-1]) / 2) * (u[1] - u[0]) + 1 / (2 * 60 ** 2))


p0, o0 = points(), opposite()
print("   at the two points: Omega %.3f (+ 9/2 ln of the size over that of the term at the points); the opposite point: %.3f with the force whole, 0 with the sign" % (p0, o0))

# ------------------------------------------------ 6. what holds the line: (e L + w + c(L))/L^2, flat and at rest
print("6. the sphere held, one constant fitted, the four flat: w = L c' - c, in 1/(32 pi^2) of the sphere's size")
from numpy.polynomial import polynomial as P
x = np.log(Ls)
lc = np.log(ws)
co = P.polyfit(x, lc, 6)
c = lambda L: np.exp(P.polyval(np.log(L), co))
dc = lambda L: (c(L * 1.001) - c(L * .999)) / (.002 * L)
good = True
for L in (1, 2, 3, 5, 8):
    w = L * dc(L) - c(L)
    e = -dc(L)
    V = lambda y: (e * y + w + c(y)) / y ** 2
    d2 = (V(L * 1.02) - 2 * V(L) + V(L * .98)) / (.02 * L) ** 2
    good &= w < 0 and d2 > 0 and abs(V(L)) < 1e-6 * c(L)
    print("   L = %.0f: the points have to cost %.4g; the second change is %.3g" % (L, w, d2))
say("a valley, and only if the two points weigh less than nothing", good)
from scipy.optimize import brentq
print("   if nothing is put in at the points, w = - (%.2f + 9/2 ln(r/a)), a the length at which that is said:" % p0)
for g in (0, 2, 5, 10):
    w = -(p0 + 4.5 * g)
    print("      ln(r/a) = %2d: the line rests at L = %.2f sphere radii" % (g, brentq(lambda L: L * dc(L) - c(L) - w, .6, 19)))
fine = np.arange(.3, 1.6, .05)
cw = np.array([(lambda f, m, g: m - f - g)(*heard(L, False)) for L in fine])
sp = P.polyfit(fine, cw * fine ** 7, 8)
cc = lambda L: P.polyval(L, sp) / L ** 7
dcc = lambda L: (cc(L * 1.001) - cc(L * .999)) / (.002 * L)
L0 = brentq(lambda L: L * dcc(L) - cc(L), .35, .9)
curv = (cc(L0 * 1.01) - 2 * cc(L0) + cc(L0 * .99)) / (.01 * L0) ** 2
print("   force whole: with next to nothing at the points it rests at L = %.3f, second change %.3g; there what sits at the points (%.1f) is nothing beside c = %.3g" % (L0, curv, -(p0 + o0), cc(L0)))
say("a valley there as well", curv > 0)
print("ALL:", ok)
sys.exit(0 if ok else 1)
