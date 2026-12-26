"""Which letter comes next? Own code.
python3 next_letter.py [--control]   (the control draws in the ratio of the numbers and not of their squares: exit 1)"""
import os, sys
from fractions import Fraction as Q
from math import acosh, exp, sqrt, log
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(HERE, os.pardir, "M69"))
CONTROL = "--control" in sys.argv
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


def add(x, y):
    """the weight of an add: x is kept again; x the older ring, y the newer"""
    return y / (x + y) if CONTROL else y * y / (x * x + y * y)


# ------------------------------------------------ 1. the share is handed on whole, exactly
def shares(x, y, z, depth):
    """all ways of so many letters after (x kept, y newer, z laid down): exact shares of all directions"""
    if depth == 0:
        return [Q(z, x * y)]
    n = x * y - z
    return shares(x, n, y, depth - 1) + shares(y, n, x, depth - 1)


for tri in ((3, 3, 3), (3, 6, 3), (6, 15, 3)):
    x, y, z = tri
    s = [sum(shares(x, y, z, d)) for d in range(0, 9)]
    say("from %s: after 1 to 8 letters all ways together have what the beginning had, %s" % (tri, s[0]), len(set(s)) == 1)
x, y, z = 3, 6, 3
n = x * y - z
say("an add takes y y/(x x + y y) of it", abs(float(Q(y, x * n) / Q(z, x * y)) - add(x, y)) < 1e-12)


# and the same from the rings themselves: 2/(1 + e^l) for every ring behind
def rings_behind(x, y, z, least):
    tot, stack = 0.0, [(x, y, z)]
    while stack:
        x, y, z = stack.pop()
        n = x * y - z
        w = 1 - sqrt(1 - 4 / n ** 2) if n < 1e7 else 2 / n ** 2
        tot += w
        for a, b, c in ((x, n, y), (y, n, x)):
            if 2 / (a * b - c) ** 2 > least:
                stack.append((a, b, c))
    return tot


half = lambda t: (1 - sqrt(1 - 4 / t ** 2)) / 2
for (x, y, z) in ((3.0, 6.0, 3.0), (6.0, 15.0, 3.0), (2.2, 5.1, None)):
    if z is None:                                            # a surface that is not alike: x x + y y + z z = x y z, the smaller z
        z = (x * y - sqrt((x * y) ** 2 - 4 * (x * x + y * y))) / 2
    add_side = rings_behind(x, x * y - z, y, 1e-13)
    tick_side = rings_behind(y, x * y - z, x, 1e-13)
    # behind x the rings of an endless row pile up against x's own gap: half of x's share belongs to each side
    n = x * y - z
    new = (1 - sqrt(1 - 4 / n ** 2)) / 2
    got = (add_side + new + half(x), tick_side + new + half(y))
    want = (y / (x * n), x / (y * n))
    print("   rings behind an add and behind a tick, from %s: %.6f %.6f; by the rule %.6f %.6f" % ((round(x, 3), round(y, 3), round(z, 3)), *got, *want))
    say("the shares added up from the rings fit", max(abs(a - b) for a, b in zip(got, want)) < 2e-4)


# ------------------------------------------------ 2. what a history drawn so does
def ticks(x, y, z, most=14):
    """chance of so many ticks in all, then adds for ever; from (x kept, y newer)"""
    out = np.zeros(most + 1)

    def go(x, y, z, p, k):
        while True:
            if p < 1e-13:
                out[k] += p
                return
            a = add(x, y)
            n = x * y - z
            if k < most:
                go(y, n, x, p * (1 - a), k + 1)
            if y > 1e9 * x or n > 1e100:
                out[k] += p * a
                return
            x, y, z, p = x, n, y, p * a
    go(x, y, z, 1.0, 0)
    return out


print("2. How often does it tick before it only adds?")
for nm, tri in (("three alike", (3.0, 3.0, 3.0)), ("one short ring kept", (2.05, None, None)), ("one very short", (2.0005, None, None))):
    x, y, z = tri
    if y is None:                                            # the two others alike: 2 y y + x x = x y y
        y = z = x / sqrt(x - 2)
    d = ticks(x, y, z)
    print("   %-20s x, y, z = %.4f %.3f %.3f: no tick %.4f, one %.4f, two %.4f, three %.4f, four %.5f, five %.6f; all together %.6f; in the mean %.4f" % (nm, x, y, z, *d[:6], d.sum(), (d * np.arange(len(d))).sum()))
    say("all of the share ends in an endless row", abs(d.sum() - 1) < 1e-6)
p, pr, x, y, z = 1.0, [], 3.0, 3.0, 3.0
for i in range(8):
    p *= 1 - add(x, y)
    pr.append(p)
    x, y, z = y, x * y - z, x
print("   to tick every time, from three alike: chance after 1, 2, ... ticks:", " ".join("%.1e" % v for v in pr))
x, y, z = 3.0, 3.0, 3.0
row = []
for i in range(8):
    row.append(add(x, y))
    x, y, z = x, x * y - z, y
print("   one add more, after a row of 0, 1, 2 ...:", " ".join("%.4f" % v for v in row))
say("an add is never the less likely, and grows with the row", all(b >= a - 1e-12 for a, b in zip(row, row[1:])) and row[0] >= 0.5)

# ------------------------------------------------ 3. in a history's own numbers, the hole open
from spaces import Run, start
print("3. In a history's own numbers")
worst = 0
for nm in ("F", "LF", "LLF", "FFF", "LFF" + "F" * 2, "LLLF", "LFLFF"):
    if nm.count("F") % 2 == 0:
        nm += "F"
    R = Run(tuple(int(c == "F") for c in nm))
    v, eps = start(R, np.random.default_rng(1))
    A, B = R.mats(v)[0][1], R.mats(v)[0][2]
    X = np.trace(A), np.trace(B), np.trace(A @ B)
    # follow the pair of traces along the run: L: (a, b) -> (a b, b), kept b; F: (b a, a), kept a.  the pair, and the third below it
    a, b = X[0], X[1]
    c = X[2]                                                 # tr ab
    w, W = 1.0 + 0j, []
    for ch in (nm + nm)[::-1] if False else (nm + nm):
        # the next ring is ab with trace c; the one behind is a b^-1 with trace a b - c
        # keeping b (an add) leaves a behind; keeping a (a tick) leaves b behind
        wt = (a * a / (a * a + b * b)) if ch == "L" else (b * b / (a * a + b * b))
        if CONTROL:
            wt = (a / (a + b)) if ch == "L" else (b / (a + b))
        W.append(wt)
        w *= wt
        if ch == "L":
            a, b, c = c, b, c * b - a
        else:
            a, b, c = c, a, c * a - b
    back = max(abs(abs(a) - abs(X[0])), abs(abs(b) - abs(X[1])))
    worst = max(worst, abs(w - 1))
    print("   %-7s the pair comes back to %.0e; sizes of the weights %s; their product %.6f %+.6fi" % (nm, back, " ".join("%.3f" % abs(t) for t in W[:len(nm)]), w.real, w.imag))
    if nm == "F":
        say("the tick's own weights are a sixth of a turn and back", abs(abs(W[0]) - 1) < 1e-9 and abs(abs(np.angle(W[0])) - np.pi / 3) < 1e-9, "%s and %s" % (np.round(W[0], 6), np.round(W[1], 6)))
say("over a full return the weights of its own letters multiply to one", worst < 1e-6, "off by %.0e at the worst" % worst)
print("ALL:", ok)
sys.exit(0 if ok else 1)
