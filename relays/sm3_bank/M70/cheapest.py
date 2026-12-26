"""M70: which parting of the five letters costs least on a curved history? Own code; the closed ways and the heat are those of M69 beside it.
python3 cheapest.py DIRECTORY_OF_WAYS [--control]   (the control lets matter count one for every product of letters whatever its sign: exit 1)"""
import itertools, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CONTROL = "--control" in sys.argv
where = [a for a in sys.argv[1:] if not a.startswith("--")][0]
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""), flush=True)


# ------------------------------------------------ 1. the heaps, by going through all signs of five letters on two records
letters = list(itertools.product((0, 1), repeat=2))            # what a letter does on records a and b
seen, odd = {}, 0
for five in itertools.combinations_with_replacement(letters, 5):
    if any(sum(x[k] for x in five) % 2 for k in (0, 1)):       # the five signs multiply to plus on each record
        odd += 1
        continue
    heap = tuple(sorted((five.count(x) for x in set(five)), reverse=True))
    seen.setdefault(heap, []).append(five)
print("1. heaps:", {"+".join(map(str, k)): len(v) for k, v in sorted(seen.items(), reverse=True)}, "in all", sum(map(len, seen.values())), "; struck for an odd number of minuses:", odd)
say("six kinds, fourteen ways", len(seen) == 6 and sum(map(len, seen.values())) == 14)
# the same heaps come if a common sign is let in for the force and mended by the rule: five letters, an odd number, so just one common sign mends it
CL = [(0, 0), (1, 0), (0, 1), (1, 1)]                          # classes of ways by their record: (a odd, b odd)


def counts(five):
    """for each class: what the force counts, and what matter counts"""
    out = []
    for g in CL:
        s = [(-1) ** (x[0] * g[0] + x[1] * g[1]) for x in five]
        m = np.prod([1 + e for e in s])
        by_hand = sum(np.prod([s[i] for i in range(5) if S >> i & 1]) for S in range(32))
        assert m == by_hand
        out.append((sum(s) ** 2 - 1, 32 if CONTROL else int(m)))
    return out


for heap, v in sorted(seen.items(), reverse=True):
    print("   %-10s force and matter by class (even; a; b; a and b): %s" % ("+".join(map(str, heap)), counts(v[0])))
say("matter is all or nothing, the force 24, 8 or nothing", {c for v in seen.values() for f in v for c in counts(f)} == {(24, 32), (8, 0), (0, 0)})

# ------------------------------------------------ 2. what each class costs
sys.path.append(os.path.join(HERE, os.pardir, "M69"))
from heat import Heat, omega, late, early, RT, points
from words import lift
T0 = 0.55
EIGHT = ["LFFFFF", "LLLFLFLF", "LFLFFFF", "LFLFLF", "LFLFLFFF", "LFFLFFFL", "LLFLFFFF", "LLFLLFLF"]
MORE = ["LFFFFFFF", "LLFLLFLLF", "LLLLFFLFFF", "LLLLFFFLFF", "LLLLFLLFLLF"]
win, neg, three, more = {}, [], 0, {}
print("2. Omega (more than nothing pulls), so the greatest is the cheapest")
for nm in EIGHT + MORE:
    h = Heat(os.path.join(where, "ways_%s.npz" % nm))
    if not h.signs:
        o = omega(h, None, T0)
        print("%-12s no sign on its records: 5 alone, Omega %.0f" % (nm, 2 * o["all"][1]))
        win[nm] = "5"
        continue
    h.lim = {q: (1, 2) for q in h.signs}                       # one closed step with each sign (M69), two of spin two
    got = {(0, 0): omega(h, None, T0)}
    got.update({q: omega(h, q, T0) for q in h.signs})
    qs = list(got)
    # classes that the kept signs can tell apart: X_class = mean over the signs of q(class) S_q; per one force wave, per one product of letters
    cls = {}
    for g in CL:
        cls.setdefault(tuple((-1) ** (q[0] * g[0] + q[1] * g[1]) for q in qs), []).append(g)
    X = {}
    for ch, gs in cls.items():
        F = sum(c * got[q]["force"][1] / 12 for c, q in zip(ch, qs)) / len(qs)
        M = sum(c * got[q]["matter"][1] / 16 for c, q in zip(ch, qs)) / len(qs)
        dF = sum((got[q]["force"][2] - got[q]["force"][0]) / 12 for q in qs) / len(qs)
        dM = sum((got[q]["matter"][2] - got[q]["matter"][0]) / 16 for q in qs) / len(qs)
        X[ch] = (F, M, dF, dM, gs)
    res, wide = {}, {}
    for heap, v in seen.items():
        for five in v:
            if any(x != (0, 0) and x not in h.signs for x in five):
                continue
            c = dict(zip(CL, counts(five)))
            tot = sum(c[gs[0]][0] * F - c[gs[0]][1] * M for F, M, dF, dM, gs in X.values())
            name = "+".join(map(str, heap))
            if name not in res or tot > res[name]:
                res[name] = tot
                wide[name] = five
    who = max(res, key=res.get)
    win[nm] = who
    rng_ = sum(24 * dF + 32 * dM for F, M, dF, dM, gs in X.values())
    print("%-12s signs kept: %s" % (nm, ", ".join({(1, 0): "a", (0, 1): "b", (1, 1): "ab"}[q] for q in h.signs)))
    for ch, (F, M, dF, dM, gs) in X.items():
        if (0, 0) in gs:
            continue
        neg.append((nm, gs, F, dF, 24 * F - 32 * M))
        print("     ways with a minus (record %s): one force wave %+.2f (give or take %.2f), one product of matter %+.2f; whole there %+.0f give or take %.0f" % (" and ".join("ab"[:1] * g[0] + "b" * g[1] for g in gs), F, dF / 2, M, 24 * F - 32 * M, 12 * dF + 16 * dM))
    top = sorted(res.values())[-1]
    # what else could be there, on the ways with a minus: functions (a scalar), even or odd under the turn of space; fermions with an own spin and no direction
    for ch, (F, M, dF, dM, gs) in X.items():
        if (0, 0) in gs or len(X) > 2:
            continue
        q = h.signs[0]
        def part(i):
            return lambda t: (h.parts(t)[i] - h.parts(t, q)[i]) / 2
        k0, k1, ov = part(0), part(1), part(3)
        def whole(f, const):
            g = lambda t: float(np.atleast_1d(f(t))[0])
            e = early(f, T0)
            x = np.linspace(0, 1, 2)
            a = g(T0) - const
            return e + const / (2 * T0 ** 2) + a / (2 * T0 ** 2) * 0.6     # the falling rest, 0.6 of its most; it is small
        even = whole(lambda t: np.exp(-t) * (k0(t) + ov(t)), 0.5)
        odd_ = whole(lambda t: np.exp(-t) * (k0(t) - ov(t)), 0.0)
        own = 2 * whole(lambda t: 2 * np.exp(-t) * k0(t) + k1(t), 0.5)
        more[nm] = (F, M, even, odd_, own)
    print("     beside the cheapest: " + ", ".join("%s %.0f" % (k, r - top) for k, r in sorted(res.items(), key=lambda z: -z[1])) + "; the cheapest: %s, Omega %.0f (give or take %.0f)" % (who, res[who], rng_ / 2))
    if "3+2" in res:
        three += res["3+2"] > res["4+1"]
say("the force pulls on the ways with a minus, in every class of every history", all(F - dF > 0 for _, _, F, dF, _ in neg), "least %.2f" % min(F for _, _, F, _, _ in neg))
say("so 4 + 1 is cheaper than 3 + 2 on every one", three == 0)
say("three and two is never the cheapest", "3+2" not in win.values())
# four spellings of one history: other places, other cells, the same sum
import glob
same = []
for f in ("LFFLFFFL", "FFLFFFLL", "FLFFFLLF", "FFFLLFFL"):
    if os.path.exists(os.path.join(where, "ways_%s.npz" % f)):
        h = Heat(os.path.join(where, "ways_%s.npz" % f))
        h.lim = {q: (1, 2) for q in h.signs}
        same.append(omega(h, None, T0)["all"][1] + omega(h, h.signs[0], T0)["all"][1])
say("one history in %d spellings: the same Omega" % len(same), np.ptp(same) < 0.02 * abs(np.mean(same)), str(np.round(same, 1)))

print("3. What would let 3 + 2 win (histories with one sign; the parts of the ways with a minus)")
for nm, (F, M, ev, od, own) in more.items():
    t1 = "%.2f" % (F / M) if M > 0 else "never"
    t2 = "%.2f" % (F / own) if own > 0 else "never"
    lo, hi = F / ev, (4 * M - 3 * F) / ev
    print("   %-12s force %.1f, matter %.1f, scalar even %.1f, odd %.1f, own spin alone %.1f; fields of the force's kind that are matter: %s with a direction, %s without; plain scalar fives: %s"
          % (nm, F, M, ev, od, own, t1, t2, "more than %.1f and fewer than %.1f" % (lo, hi) if hi > lo else "no number will do"))
print("the cheapest:", win)
print("ALL:", ok)
sys.exit(0 if ok else 1)
