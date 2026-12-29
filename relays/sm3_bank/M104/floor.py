"""M104: has a parting a floor among histories, once gravity's own waves are counted?  Own code, own closed ways (make_ways.py).
python3 floor.py DIRECTORY_OF_WAYS [--control]    (the control lets gravity's waves count for nothing: exit 1)
More than nothing is cheap, less is dear, as in B2131.  One loop, everything without mass; what the curving adds to a wave's mass is left out (it does nothing on a short way)."""
import glob, os, sys
from fractions import Fraction as F
from math import gamma, pi
import numpy as np

CONTROL = "--control" in sys.argv
where = [a for a in sys.argv[1:] if not a.startswith("--")][0]
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""), flush=True)


zeta = lambda s: sum(n ** -float(s) for n in range(1, 4000)) + 4000.0 ** (1 - s) / (s - 1) - 0.5 * 4000.0 ** -s * 0 + 0.5 * 4000.0 ** -s
Z7 = zeta(7)
EVEN, ODD = Z7 / 128, Z7 * 127 / 128
GRAV = 0 if CONTROL else 14

print("1. the short ring: a growing number times this")


def ring(N, m, fam=3, neutral=0):
    """N letters, m of them with a minus on the ring; matter: every product of letters, 8 waves for each family"""
    odd = 5 * ((N - 2 * m) ** 2 - 1) - (8 * fam * 2 ** N if m == 0 else 0) + neutral
    even = 5 * (N ** 2 - 1) - 8 * fam * 2 ** N + neutral
    return odd * ODD + even * EVEN


for m, nm in ((0, "none"), (2, "two"), (4, "four")):
    print("   minus on %-4s: %8.2f; with gravity's %d: %8.2f" % (nm, ring(5, m), GRAV, ring(5, m, neutral=GRAV)))
say("B2131's three numbers", all(abs(ring(5, m) - x) < 0.06 for m, x in ((0, -653.4), (2, -5.10), (4, 34.9))))
say("with gravity's waves two has no floor either, and none has one", ring(5, 2, neutral=GRAV) > 0 and ring(5, 4, neutral=GRAV) > 0 and ring(5, 0, neutral=GRAV) < 0)
print("   neutral waves without mass that turn the sign for two: more than %.3f" % (-ring(5, 2) / Z7), "=", F(648, 128))
print("   families from which two has a floor, gravity counted:", next(f for f in range(1, 99) if ring(5, 2, f, 14) < 0), "; four:", next(f for f in range(1, 99) if ring(5, 4, f, 14) < 0))
print("   three families, gravity counted, partings with a floor (an even number of minuses):", {N: [m for m in range(2, N + 1, 2) if ring(N, m, 3, 14) < 0] for N in range(3, 10)})
print("   the same without gravity:", {N: [m for m in range(2, N + 1, 2) if ring(N, m) < 0] for N in range(3, 10)})
# ways of standing of a wave of spin two on a way that turns by x: symmetric, trace taken away, on two turned directions and three flat ones
for x in (0.0, 0.7, 2.0):
    v = np.array([1, 1, 1, np.exp(1j * x), np.exp(-1j * x)])
    c = np.cos(x)
    assert abs((v.sum() ** 2 + (v ** 2).sum()) / 2 - 1 - (4 + 6 * c + 4 * c * c)) < 1e-12

print("2. whole histories (all ways up to the cut)")


def worth(Z, a=0.0):
    """each way: 6 w / (l^5 (cosh l - cos x)) times its waves; a: a shortest length, l^2 -> l^2 + a^2"""
    l, c, w, tag = Z.T
    k = c < 1.5
    l, c, w, tag = l[k], c[k], w[k], tag[k].astype(int)
    g = 6 * w / ((l * l + a * a) ** 2.5 * (np.cosh(l) - c))
    c2 = 2 * c * c - 1
    return g, 3 + 2 * c, 2 * (4 + 6 * c + 2 * c2), 4 + 6 * c + 4 * c * c, tag


def three(f, a=0.0):
    d = np.load(f)
    g, force, matter, grav, tag = worth(d["Z"], a)
    if CONTROL:
        grav = 0 * grav
    G = float((g * grav).sum())
    out = {"none": float((g * (24 * force - 32 * matter)).sum())}
    for nm, m in (("two", 2), ("four", 4)):
        best = None
        for q in d["signs"]:
            minus = (q[0] * (tag & 1) + q[1] * (tag >> 1 & 1)) % 2 == 1
            v = float((g * np.where(minus, ((5 - 2 * m) ** 2 - 1) * force, 24 * force - 32 * matter)).sum())
            best = v if best is None else max(best, v)
        if best is not None:
            out[nm] = best
    k = d["Z"][:, 1] < 1.5
    return out, G, d["Z"][k][0], float(d["vol"])


fam = {"L^k then F L F F F F": ["LFLFFFF", "LLFLFFFF", "LLLFLFFFF", "LLLLLFLFFFF"], "L^k then F F F F F": ["LFFFFF", "LLLFFFFF"], "L^k then F L F L F": ["LFLFLF", "LLLFLFLF", "LLLLLLLFLFLF"]}
rises = []
for name, runs in fam.items():
    print("   " + name)
    row = []
    for r in runs:
        o, G, s, vol = three(os.path.join(where, "w_%s.npz" % r))
        print("     %-13s shortest %.4f at %5.1f | none %11.4g two %11.4g four %11.4g | gravity %10.4g | with it: none %11.4g two %11.4g four %11.4g"
              % (r, s[0], np.degrees(np.arccos(s[1])), o["none"], o["two"], o["four"], G, o["none"] + G, o["two"] + G, o["four"] + G))
        if r != "LLFLFFFF":
            row.append((o["two"], o["two"] + G, o["four"] + G, o["none"] + G))
    rises.append(row)
say("on every row of three or more that hears the sign two is worth more with gravity's waves than on the row before", all(b[1] > a[1] and b[1] > 0 for r in rises for a, b in zip(r, r[1:])))
say("and the undivided force less and less", all(b[3] < a[3] for r in rises for a, b in zip(r, r[1:])))
print("   ring alone over the whole, two with gravity:")
for r in ("LLLFLFFFF", "LLLLLFLFFFF", "LLLLLLLFLFLF"):
    o, G, s, vol = three(os.path.join(where, "w_%s.npz" % r))
    print("     %-13s %.3f" % (r, 2 * 12 / (2 * s[0] ** 4 * np.arccos(s[1]) ** 2) * ring(5, 2, neutral=GRAV) / (o["two"] + G)))

print("3. with a shortest length put in, gravity counted: the cheapest of all in hand")
for a in (0.0, 0.05, 0.1, 0.2, 0.3, 0.5):
    best = {}
    for f in sorted(glob.glob(os.path.join(where, "w_*.npz"))):
        o, G, s, vol = three(f, a)
        for nm, v in o.items():
            if nm not in best or v + G > best[nm][0]:
                best[nm] = (v + G, os.path.basename(f)[2:-4])
    print("     %.2f: " % a + ", ".join("%s %.4g (%s)" % (nm, *best[nm]) for nm in ("none", "two", "four")))

print("4. the length that the force brings with it: two loops against one on a short ring, the force alone, whole, five letters")
near = lambda e: 2 * zeta(e) * gamma(e / 2) / (4 * pi ** (e / 2 + 1))     # a wave's meeting with itself round the ring, in e + 2 dimensions, times l^e
four_d = 2 * zeta(2) * gamma(1) / (4 * pi ** 2)
assert abs(four_d - 1 / 12) < 1e-6                                         # the known T^2/12
one = 24 * 5 * gamma(3.5) / pi ** 3.5 * Z7
two = 5 * 24 * (5 / 2) ** 2 / 1 * near(5) ** 2 / 1
r = two / one
print("   two loops / one loop = %.5f g^2 / l^3: equal at l = %.3f, a third at l = %.3f, in units of (g^2)^(1/3)" % (r, r ** (1 / 3), (3 * r) ** (1 / 3)))
print("   g^2 = (strength in four dimensions) x volume.  For the ring to be sound down to a tenth of the curving, volume 5, that strength has to be below %.4f" % (1e-3 / (r * 5)))
print("ALL:", ok)
sys.exit(0 if ok else 1)
