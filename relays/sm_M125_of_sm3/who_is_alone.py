"""Which partings of the five letters leave what gives weight alone, without its coloured companion?  All phases of order up to 24, whole numbers only.   python3 who_is_alone.py
Letters: p on the three, q on the two, 3 p + 2 q = 0 (inside the force of 24).  Over all: a on the ten, b on the five-bar, c on the neutral one, h on the scalar's five, its opposite on the five-bar scalar.
A step has a light wave just if its phase is not nothing (one, nine_phases.py); a plain scalar just if it is nothing (the constant)."""
import itertools
inside = {"step": {}, "plain": {}}; outside = {"step": {}, "plain": {}}
order = lambda x, n: next(k for k in range(1, n + 1) if k * x % n == 0)
for n in range(2, 25):
    for p, q in itertools.product(range(n), repeat=2):
        if (3 * p + 2 * q) % n or p == q: continue
        for a in range(n):
            h = -2 * a % n; b = (-a + h) % n; c = (-b - h) % n                                                                        # u-weights: ten ten five; d and e: ten five-bar and the opposite five; the neutral ones': five-bar, neutral, five
            two, three = (h + q) % n, (h + p) % n
            for kind, alone in (("step", two != 0 and three == 0), ("plain", two == 0 and three != 0)):
                if not alone: continue
                own = 2 * c % n == 0; d = order((q - p) % n, n); (inside if a == 0 else outside)[kind].setdefault((order(p, n), order(q, n)) if a == 0 else d, set()).add(own)
print("inside the force of 24, what gives weight alone:"); [print("   a %-6s orders of the phase on the three and on the two: %s" % (k, {x: "the neutral one may have a weight of its own" if v == {True} else v for x, v in inside[k].items()})) for k in inside]
print("with one phase more over all: order of the difference between the two and the three, and whether the neutral one may have a weight of its own")
for k in outside: print("   a %-6s %s" % (k, {x: sorted(v) for x, v in sorted(outside[k].items())}))
# twice or three times the difference: by the rule
bad = 0
for n in range(2, 25):
    for p, q, a in itertools.product(range(n), repeat=3):
        if (3 * p + 2 * q) % n: continue
        h = -2 * a % n; c = 5 * a % n; bad += ((h + p) % n == 0 and (2 * c + 2 * (q - p)) % n != 0) + ((h + q) % n == 0 and (2 * c - 3 * (q - p)) % n != 0)
print("the neutral one with itself carries the difference twice (backwards) where the coloured companion of a step is mute, three times where a plain doublet is: exceptions", bad)
