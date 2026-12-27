"""Two answers to 'which letter comes next', one question. Own code; many figures (mpmath), since near the flat surface all is small.
python3 one_question.py [--control]   (the control keeps the share of the hole for every angle: exit 1)"""
import sys
import mpmath as mp
import numpy as np
mp.mp.dps = 60
CONTROL = "--control" in sys.argv
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


def share(x, y, z, T):
    """all ways that go on from the two rings x, y, with z laid down last"""
    if T == 0 or CONTROL:
        return z / (x * y)
    return 2 * mp.arg(x * y + (mp.expj(T / 2) - 1) * z)


def alike(T):
    """three rings of one trace: 3 x x - x x x = 4 sin^2(T/4), the greatest root"""
    m = 4 * mp.sin(T / 4) ** 2
    return mp.findroot(lambda x: 3 * x * x - x ** 3 - m, 3 - m / 9 if m < 3.5 else 2 + mp.sqrt((4 - m) / 3) * mp.mpf("0.99"))


print("1. Is the share handed on whole, for every angle that is left round the point?")
worst = 0
for part in ("0.1", "0.4", "0.7", "0.95", "0.9999"):
    T = 2 * mp.pi * mp.mpf(part)
    x = y = z = alike(T)
    for a in (0, 1, 1, 0, 0, 1):
        n = x * y - z
        s, add, tick = share(x, y, z, T), share(x, n, y, T), share(y, n, x, T)
        worst = max(worst, abs((add + tick) / s - 1))
        x, y, z = (x, n, y) if a == 0 else (y, n, x)
say("handed on whole at five angles", worst < mp.mpf(10) ** -30, "off by %s" % mp.nstr(worst, 2))


if CONTROL and not ok:
    print("ALL:", ok)
    sys.exit(1)


def run(T, floor=mp.mpf(10) ** -9):
    """mean number of ticks before the endless row, from three rings alike; and what is left over at the floor"""
    x = alike(T) if T else mp.mpf(3)
    tot = share(x, x, x, T)
    mean = left = mp.mpf(0)
    stack = [(x, x, x, 0)]
    # the mean is the sum over all ticks of their chance: every edge gives the share of its tick
    while stack:
        x, y, z, k = stack.pop()
        while True:
            n = x * y - z
            t = share(y, n, x, T) / tot
            if t < floor:
                left += t
                break
            mean += t
            stack.append((y, n, x, k + 1))
            x, y, z = x, n, y
    return mean, left


print("2. From three rings alike: how often does it tick before it only adds?")
rows = []
for part in ("0", "0.25", "0.5", "0.75", "0.9", "0.97", "0.99", "0.999", "0.9999"):
    T = 2 * mp.pi * mp.mpf(part)
    mp.mp.dps = 30
    m, left = run(T, mp.mpf(10) ** (-7 if part > "0.8" else -9))
    first = alike(T) if T else mp.mpf(3)
    rows.append(m)
    print("   angle left %-9s of a turn: length of the three %.4f, ticks in the mean %.3f" % (part, 2 * mp.acosh(first / 2), m))
say("it grows with the angle, and at the hole it is 0.770", all(b > a for a, b in zip(rows, rows[1:])) and abs(rows[0] - mp.mpf("0.770")) < 1e-3)
up = float(rows[-1] - rows[-2])
say("from there on it goes up by about 0.97 for each tenth part of the angle that is missing, (6 log 2 / pi^2) log 10 by hand", abs(up - 6 * np.log(2) / np.pi ** 2 * np.log(10)) < 0.06, "%.3f" % up)
say("a ten thousandth short of a turn it is far above what the hole gives", rows[-1] > 5 * rows[0])

print("3. The flat surface: the angle between two ways, and main's rule")
u, v = np.array([1.0, 0.0]), np.array([0.5, 3 ** 0.5 / 2])
ang = lambda a, b: abs(np.arctan2(a[0] * b[1] - a[1] * b[0], a @ b))
rng = np.random.default_rng(1)
off = []
old, new = u, v
for i in range(12):
    n = old + new
    add, tick = ang(old, n) / ang(old, new), ang(new, n) / ang(old, new)
    p, q = np.linalg.norm(old), np.linalg.norm(new)
    off.append(abs(add - q / (p + q)))
    if i < 8:
        print("   lengths %.3f %.3f: an add %.5f, main's rule %.5f" % (p, q, add, q / (p + q)))
    old, new = (new, n) if rng.random() < tick else (old, n)
say("the angle is handed on whole, and goes over into main's rule", max(off) < 1e-2 and off[-1] < 1e-4 * max(off), "off by %.0e at the most and %.0e after twelve letters" % (max(off), off[-1]))
# near the flat one the curved rule goes over into the angle
T = 2 * mp.pi * (1 - mp.mpf(10) ** -10)
mp.mp.dps = 60
x = y = z = alike(T)
old, new = np.array([1.0, 0.0]), np.array([0.5, 3 ** 0.5 / 2])
far = 0
for a in (0, 1, 0, 1, 1, 0):
    n, m = x * y - z, old + new
    c = float(share(x, n, y, T) / share(x, y, z, T))
    f = ang(old, m) / ang(old, new)
    far = max(far, abs(c - f))
    x, y, z = (x, n, y) if a == 0 else (y, n, x)
    old, new = (old, m) if a == 0 else (new, m)
say("a ten thousand millionth of a turn short of flat, the curved rule and the angle are one", far < 1e-3, "off by %.0e" % far)
print("ALL:", ok)
sys.exit(0 if ok else 1)
