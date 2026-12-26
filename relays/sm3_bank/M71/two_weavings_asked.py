"""M71, hostile on B2114: does a crowd asked with a history's sizes come down to two weavings, and what does it take? Own code.
python3 relays/sm3_bank/M71/two_weavings_asked.py [--control] [--letters N]   (the control counts by a size that the run changes: exit 1)"""
import sys
from math import sqrt, pi
import numpy as np

CONTROL = "--control" in sys.argv
NMAX = int(sys.argv[sys.argv.index("--letters") + 1]) if "--letters" in sys.argv else 11
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""), flush=True)


from crossings import *

for i, (p, q) in enumerate(SLOPES):                        # simple rings meet as often as their numbers say
    for r, s in SLOPES:
        w = to_a(r, s)[1]
        assert cross_a(apply(MAPS[i], w)) == abs(p * s - q * r)
say("simple rings meet as often as they should, and the ring round the hole meets none", all(cross_a(apply(f, (1, 2, -1, -2))) == 0 for f in MAPS))

tw = [{1: (1,), 2: (2, 1)}, {1: (1,), 2: (1, 2)}, {1: (-1,), 2: (-2,)}, {1: (1,), 2: (-1, 2)}]
say("a twist along a, and a half-turn, change no crossing with a, on all rings of up to 8 letters, crossing themselves or not",
    all(cross_a(apply(f, w)) == cross_a(w) for w in rings(8) for f in tw))

# the two weavings of the tick: lines in the plane of (letters a, letters b) that the run keeps
Mt = np.array([[1, 1], [1, 0]])                            # a -> a b, b -> a
up, down = np.array([K, 1]) / sqrt(K + 2), np.array([-1, K]) / sqrt(K + 2)
say("a run makes the one K times as long and the other K times as short", np.allclose(Mt @ up, K * up) and np.allclose(Mt @ down, -down / K))
xs = np.array(SLOPES, float)
W2 = np.stack([abs(xs[:, 0] * v[1] - xs[:, 1] * v[0]) for v in (up, down)], 1)


def off(y, base):
    """how far y is from the best mixture of the given columns, in the mean of squares of what is left over against y; and the mixture"""
    A = base / y[:, None]
    c = np.linalg.lstsq(A, np.ones(len(y)), rcond=None)[0]
    return 100 * sqrt(np.mean((A @ c - 1) ** 2)), c


# ------------------------------------------------ the tick's space: matrices with traces that the run keeps (up to conjugation, as the tick turns space over)
from scipy.optimize import fsolve


def pair(x, y, z):
    t = (z + np.sqrt(z * z - 4 + 0j)) / 2
    p = (y - x / t) / (t - 1 / t)
    A = np.array([[x - p, (x - p) * p - 1], [1, p]])
    return A, np.array([[A[1, 1], -A[0, 1]], [-A[1, 0], A[0, 0]]]) @ np.diag([t, 1 / t])


# tr a -> tr ab = conj(tr a) up to sign, tr b -> tr a; and x^2 + y^2 + z^2 = x y z
sols = None
for e1 in (1, -1):
    for e2 in (1, -1):
        for x0 in (1.5 + 0.8j, 1.5 - 0.8j, 1.2 + 1.2j, 2 + 1j, 0.5 + 1.5j, 1 - 2j):
            def F(v):
                y = v[0] + 1j * v[1]
                x = e1 * np.conj(y)                         # tr(run b) = tr a
                z = e2 * np.conj(x)                         # tr(run a) = tr ab
                r = x * x + y * y + z * z - x * y * z
                return [r.real, r.imag]
            v, info, ier, _ = fsolve(F, [x0.real, x0.imag], full_output=True, xtol=1e-14)
            y = v[0] + 1j * v[1]
            if ier == 1 and abs(y) > 0.1 and abs(y.imag) > 1e-3 and sols is None:
                A, B = pair(e1 * np.conj(y), y, e2 * y)
                sols = (A, B, e1, e2)
A, B, e1, e2 = sols
print("   the tick's space: traces of a, b, ab: %s" % np.round([np.trace(A), np.trace(B), np.trace(A @ B)], 6))
inv = lambda m: np.array([[m[1, 1], -m[0, 1]], [-m[1, 0], m[0, 0]]])


def sizer(A, B):
    G = {1: A, 2: B, -1: inv(A), -2: inv(B)}

    def size(w):
        m = np.eye(2, dtype=complex)
        for x in w:
            m = m @ G[x]
        t = np.trace(m) / 2
        return 2 * abs(np.log(abs(t + np.sqrt(t * t - 1 + 0j))))
    return size


size = sizer(A, B)
# an even surface with a hole, the two records equally short and at a right angle: traces x = y, x x = 2 z, so x = 2 sqrt 2, z = 4
A0, B0 = pair(2 * sqrt(2), 2 * sqrt(2), 4.0)
size0 = sizer(A0, B0)
say("the run keeps every size in the tick's space, self-crossing rings too, and none on the even surface",
    all(abs(size(w) - size(apply(TICK, w))) < 1e-6 for w in ((1,), (1, 1, 2), (1, 1, 2, 2), (1, 2, 1, -2, -2), (1, 2, 2, -1, 2))) and abs(size0((1, 2)) - size0(apply(TICK, (1, 2)))) > 0.5)

R = rings(NMAX)
n = np.array([len(w) for w in R])
na = np.array([sum(abs(x) == 1 for x in w) for w in R])
X = np.array([[cross_a(apply(f, w)) for f in MAPS] for w in R], float)
S1, S0 = np.array([size(w) for w in R]), np.array([size0(w) for w in R])
print("   rings of up to %d letters: %d" % (NMAX, len(R)))
even = np.array([size0(to_a(p, q)[1]) for p, q in SLOPES])[:, None]


def least(w):
    """the fewest letters that any number of runs, forwards or backwards, can make of a ring: a count made with no space, and the same all along the row"""
    best = len(w)
    for f in (TICK, BACK):
        v, worse = w, 0
        while worse < 3:
            v = apply(f, v)
            worse = 0 if len(v) < best else worse + 1
            best = min(best, len(v))
    return best


LE = np.array([least(w) for w in R])
if CONTROL:
    S1 = S0
print("2. By letters let in: how far off the two weavings (in a hundred), and their proportion")
print("   letters:                      " + " ".join("%5d" % N for N in range(2, NMAX + 1)))
tab = {}
for nm, weight in (("tick's sizes, e^-2", np.exp(-2 * S1)), ("e^-3", np.exp(-3 * S1)), ("e^-1.5", np.exp(-1.5 * S1)), ("e^-1", np.exp(-S1)), ("no space: 1/9 for a letter", 9.0 ** -LE), ("even surface, e^-2", np.exp(-2 * S0))):
    row = [off((weight[n <= N, None] * X[n <= N]).sum(0), W2) for N in range(2, NMAX + 1)]
    tab[nm] = row
    print("   %-28s  " % nm + " ".join("%5.1f" % r[0] for r in row))
one = [r[1][0] / r[1][1] for r in tab["tick's sizes, e^-2"]]
say("the proportion is one for every number of letters, as the quarter turn asks", max(abs(np.array(one) - 1)) < 1e-6)
print("   by the lengths of the even surface: tick's sizes " + " ".join("%5.1f" % off((np.exp(-2 * S1)[n <= N, None] * X[n <= N]).sum(0), even)[0] for N in range(2, NMAX + 1)))
say("the crowd comes nearer to the two weavings", tab["tick's sizes, e^-2"][-1][0] < 3 and tab["tick's sizes, e^-2"][-1][0] < 0.6 * tab["tick's sizes, e^-2"][2][0])
say("a count made without any space does it as well", tab["no space: 1/9 for a letter"][-1][0] < 3)
# b counted as three letters
n3 = na + 3 * (n - na)
full = [N for N in range(3, NMAX + 1)]
row = [off((np.exp(-2 * S1)[n3 <= N, None] * X[n3 <= N]).sum(0), W2) for N in full]
print("   b counted as three letters:  letters " + " ".join("%5d" % N for N in full))
print("                                off     " + " ".join("%5.1f" % r[0] for r in row))
print("                                proport." + " ".join("%5.2f" % (r[1][0] / r[1][1]) for r in row))
# which two lines fit best, if nobody says which?
y = (np.exp(-2 * S1)[:, None] * X).sum(0)
th = np.linspace(0, pi, 181)[:-1]
best = min((off(y, np.stack([abs(xs[:, 0] * np.sin(t) - xs[:, 1] * np.cos(t)) for t in (s, u)], 1))[0], s, u) for i, s in enumerate(th) for u in th[i + 1:])
tick = sorted(np.degrees(np.arctan2(v[1], v[0])) % 180 for v in (up, down))
print("   the best two lines of all, by whole degrees: %.0f and %.0f, off %.2f; the tick's are %.1f and %.1f, off %.2f" % (np.degrees(best[1]), np.degrees(best[2]), best[0], *tick, off(y, W2)[0]))
say("nobody has to say which two: the best are the tick's, to three degrees", abs(np.degrees(best[1]) - tick[0]) < 3 and abs(np.degrees(best[2]) - tick[1]) < 3)
np.savez("/tmp/claude-0/m71.npz", n=n, X=X, S1=S1, S0=S0, LE=LE) if "--keep" in sys.argv else None
# finitely many rings, by runs: what the theorem says
print("   by runs, a few rings and n runs each way:")
few = [(1,), (1, 1, 2, 2), (1, 2, 1, -2, -2), (1, 1, 2, -1, 2)]
for c in few:
    rows, f, b = [], c, c
    tot = np.array([cross_a(apply(g, c)) for g in MAPS], float)
    for j in range(1, 9):
        f, b = apply(TICK, f), apply(BACK, b)
        tot = tot + [cross_a(apply(g, f)) + cross_a(apply(g, b)) for g in MAPS]
        rows.append(off(tot, W2)[0])
    print("      ring %s: off %s" % ("".join({1: "a", 2: "b", -1: "A", -2: "B"}[x] for x in c), " ".join("%.2f" % r for r in rows)))
    say("      it comes down to the two", rows[-1] < 0.6)
print("ALL:", ok)
sys.exit(0 if ok else 1)
