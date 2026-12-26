"""Three ticks: what goes round the history, and the three families. Own code; exact fractions for the motions, ordinary numbers for the sums.
python3 relays/sm3_bank/thoughts/what_goes_round.py [--control]   (the control leaves the sign out: exit 1)"""
import itertools, sys
from math import gamma, pi, sqrt
from fractions import Fraction as F
import numpy as np

CONTROL = "--control" in sys.argv[1:]
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


# ------------------------------------------------ the flat history with holonomy of the three half turns; a motion is (matrix, shift), shifts in units of the lengths
def mul(p, q):
    A, s = p; B, t = q
    return (tuple(tuple(sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)) for i in range(3)), tuple(sum(A[i][k] * t[k] for k in range(3)) + s[i] for i in range(3)))


def inv(p):
    A, s = p                                          # A is orthogonal, or a turn between equal lengths
    At = tuple(tuple(A[j][i] for j in range(3)) for i in range(3))
    return At, tuple(-sum(At[i][k] * s[k] for k in range(3)) for i in range(3))


diag = lambda *d: tuple(tuple(d[i] if i == j else 0 for j in range(3)) for i in range(3))
h = F(1, 2)
E = (diag(1, 1, 1), (F(0),) * 3)
a = (diag(1, -1, -1), (h, h, F(0)))
b = (diag(-1, 1, -1), (F(0), h, h))
c = (diag(-1, -1, 1), (h, F(0), h))
mod = lambda p: (p[0], tuple(x % 1 for x in p[1]))    # up to whole steps
GROUP = {mod(x) for x in (E, a, b, c)}
say("the records close up: four motions up to whole steps", all(mod(mul(x, y)) in GROUP for x in (E, a, b, c) for y in (E, a, b, c)))
say("none of them leaves a place still", all(any(A[i][i] == 1 and s[i] % 1 != 0 for i in range(3)) for A, s in (a, b, c)))


def keeps(q, G):
    """q takes the group G (up to whole steps) into itself; whole steps go to whole steps as q's matrix is one of signs and places"""
    return all(mod(mul(mul(q, g), inv(q))) in G for g in G)


# ------------------------------------------------ the turn of space, with its special points
quarters = [F(k, 4) for k in range(4)]
eighths = [F(k, 8) for k in range(8)]
turns = []
for s in itertools.product(quarters, repeat=3):
    T = (diag(-1, -1, -1), s)
    if not keeps(T, GROUP):
        continue
    planes = False                                    # does T times a record leave a whole plane still?
    pts = set()
    for g in GROUP:
        A, t = mul(g, T)
        d = [A[i][i] for i in range(3)]
        if d == [-1, -1, -1]:
            pts |= {tuple((t[i] / 2 + F(k[i], 2)) % 1 for i in range(3)) for k in itertools.product((0, 1), repeat=3)}
        elif all(t[i] % 1 == 0 for i in range(3) if d[i] == 1):
            planes = True
    cls = {frozenset(tuple(x % 1 for x in (sum(A[i][k] * p[k] for k in range(3)) + t[i] for i in range(3))) for A, t in GROUP) for p in pts}
    turns.append((T, planes, len(cls)))
good = [T for T, planes, n in turns if not planes and n == 2]
print("   ways to turn space over that go with the records: %d; with two special points and nothing else still: %d" % (len(turns), len(good)))
say("there is such a turn", len(good) > 0)

# ------------------------------------------------ the quarter turn about the axis
Rm = ((1, 0, 0), (0, 0, -1), (0, 1, 0))
found = []
for s in itertools.product(eighths, repeat=3):
    if keeps((Rm, s), GROUP):
        found.append(s)
print("   quarter turns about the axis that go with the records: %d places" % len(found))
say("with alike lengths the quarter turn is a motion of the history", len(found) > 0)
full = lambda T: GROUP | {mod(mul(g, T)) for g in GROUP}
to = {(i, k) for i, T in enumerate(good) for s in found for k, X in enumerate(good) if mod(mul(mul((Rm, s), T), inv((Rm, s)))) in full(X)}
print("   what it does to the two ways of turning space over:", sorted(to))
say("but not of the turn with its two points: it takes the one way into the other", to == {(0, 1), (1, 0)})
third = ((0, 0, 1), (1, 0, 0), (0, 1, 0))             # 1 -> 2 -> 3 -> 1
say("the third part of a turn, 1 to 2 to 3, does keep it", all(any(keeps((third, s), full(T)) for s in itertools.product(quarters, repeat=3)) for T in good))
sign = lambda g: 1 if g[0][0][0] == 1 else -1         # the sign of the records, with its axis along step 1
say("and it keeps the sign", all(sign(mul(mul((Rm, s), g), inv((Rm, s)))) == sign(g) for s in found for g in GROUP))

# ------------------------------------------------ if the law does not hear the direction
sg = [(1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
say("half turns of the direction alone go with all records and tell the three apart", len({tuple(g[i] for g in sg) for i in range(3)}) == 3)

# ------------------------------------------------ what goes round, whole steps: how it tells the two lengths, and what it costs
N = 14
n = np.array([t for t in itertools.product(range(-N, N + 1), repeat=3) if any(t)], dtype=float)


def ways(L, p=7):
    r2 = ((n * L) ** 2).sum(1)
    return (r2 ** (-p / 2)).sum(), np.array([(((n * L)[:, i] ** 2) * r2 ** (-(p + 2) / 2)).sum() for i in range(3)])


print("   what a loop hears of the steps (sum of v_i v_i / |v|^9 over all ways round), as the second and third length part at equal volume")
for r in (1.0, 1.02, 1.1, 1.3):
    f, S = ways(np.array([1.0, r, 1 / r]))
    print("   L2/L3 = %.4f: step 2 less step 3 %+.5f, step 1 %.5f, sum %.5f" % (r * r, S[1] - S[2], S[0], f))
say("alike lengths: the two are heard alike; unlike: not", abs(np.subtract(*ways(np.array([1.0, 1.0, 1.0]))[1][1:])) < 1e-12 and abs(np.subtract(*ways(np.array([1.0, 1.1, 1 / 1.1]))[1][1:])) > 1e-3)
# ------------------------------------------------ ways that turn space over: a turn times a record is a mirror with a slide in its plane
print("   the slides, in units of the lengths:")
slide = []
for T in good:
    row = []
    for g in (a, b, c):
        A, t = mod(mul(g, T))
        k = [i for i in range(3) if A[i][i] == -1][0]
        row.append((k, tuple(t[i] if i != k else None for i in range(3))))
    slide.append(row)
    print("     ", "; ".join("mirror across step %d: along %s" % (k + 1, " and ".join("step %d by %s" % (i + 1, v[i]) for i in range(3) if v[i])) for k, v in row))
sense = [[(v.index(h) - k) % 3 for k, v in row] for row in slide]
say("each mirror slides along one step only: always the next one, or always the one before", sorted(map(tuple, sense)) == [(1, 1, 1), (2, 2, 2)])


def mirrors(L, w, row, p=7, M=30):
    """loops that go round by a mirror with a slide, the place gone through once: (cost, what is heard of the three steps); w: weights by the sign"""
    f, S = 0.0, np.zeros(3)
    for k, v in row:
        i, j = [x for x in range(3) if x != k]
        m = np.arange(-M, M + 1)
        X, Y = np.meshgrid((m + float(v[i])) * L[i], (m + float(v[j])) * L[j], indexing="ij")
        r2 = X ** 2 + Y ** 2
        # across the mirror: integral of (4 x^2 + r2)^(-p/2) dx, and with 4 x^2 on top
        I = lambda q: sqrt(pi) * gamma((q - 1) / 2) / gamma(q / 2) / 2
        area = 1.0 / L[k]                             # for volume one
        f += w[k] * area * I(p) * (r2 ** (-(p - 1) / 2)).sum()
        S[i] += w[k] * area * I(p + 2) * (X ** 2 * r2 ** (-(p + 1) / 2)).sum()
        S[j] += w[k] * area * I(p + 2) * (Y ** 2 * r2 ** (-(p + 1) / 2)).sum()
        S[k] += w[k] * area * (I(p) - I(p + 2)) * (r2 ** (-(p - 1) / 2)).sum()
    return f, S


one, sgn = np.ones(3), np.array([1.0, -1.0, -1.0])
L0 = np.ones(3)
for nm, w in (("no sign", one), ("the sign on the records", sgn)):
    for r, row in enumerate(slide):
        print("   alike lengths, %s, turn %d: heard of the three steps %s" % (nm, r + 1, np.round(mirrors(L0, w, row)[1], 4)))
S1, S2 = mirrors(L0, sgn, slide[0])[1], mirrors(L0, sgn, slide[1])[1]
S0 = mirrors(L0, one, slide[0])[1]
if CONTROL:
    S1 = S2 = S0
say("with no sign the three steps are heard alike", np.ptp(S0) < 1e-9)
say("with the sign the two steps beside the axis are told apart, though their lengths are alike", abs(S1[1] - S1[2]) > 1e-2)
say("and the two turns say the opposite", abs((S1[1] - S1[2]) + (S2[1] - S2[2])) < 1e-9 and abs(S1[1] - S1[2]) > 1e-2)

sec = []
for L1 in (0.5, 0.7, 1.0, 1.4, 2.0, 3.0):
    side = (1 / L1) ** 0.5
    g = lambda t: ways(np.array([L1, side * np.exp(t), side * np.exp(-t)]))[0]
    sec.append((L1, (g(0.01) - 2 * g(0) + g(-0.01)) / 1e-4))
print("   how the sum bends when the two lengths part (volume one):", ", ".join("L1 = %.1f: %+.2f" % x for x in sec))
say("the sum is least at alike lengths, whatever the third is", all(x > 0 for _, x in sec))
t = 0.01
pull = [(mirrors(np.array([1, np.exp(t), np.exp(-t)]), sgn, row)[0] - mirrors(np.array([1, np.exp(-t), np.exp(t)]), sgn, row)[0]) / (2 * t) for row in slide]
print("   with the sign the ways through a mirror pull on the two lengths, at alike lengths: %+.3f and %+.3f" % tuple(pull))
say("so alike lengths are not at rest", min(map(abs, pull)) > 1e-2)
print("ALL:", ok)
sys.exit(0 if ok else 1)
