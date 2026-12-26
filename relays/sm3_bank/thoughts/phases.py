"""A lead after M70: the five letters parted by phases and not by signs. Own code; closed ways and heat as in M69.
python3 phases.py make DIRECTORY RUN     writes the ways of one history with their records counted
python3 phases.py DIRECTORY [--control]  (the control lets matter forget its phases: exit 1)"""
import itertools, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(HERE, os.pardir, "M69"))
import ways
from words import lift
from heat import Heat, functions, omega

CUT = float(sys.argv[sys.argv.index("--cut") + 1]) if "--cut" in sys.argv else 5.0


def numbers(nm):
    h = lift(tuple(int(c == "F") for c in nm))
    return np.array([[sum(np.sign(x) for x in h[k] if abs(x) == j) for k in (1, 2)] for j in (1, 2)])


def phases(nm):
    """all (u, v) mod N, the phase of a being u/N of a turn and of b v/N, that the run keeps; N = |trace|"""
    H = numbers(nm)
    N = abs(int(np.trace(H)))
    return N, [(u, v) for u in range(N) for v in range(N) if not (np.array([u, v]) @ (H - np.eye(2, dtype=int)) % N).any()]


if sys.argv[1] == "make":
    nm = sys.argv[3]
    ways.MODULUS = phases(nm)[0]
    D = ways.build(nm, CUT)
    Z, total, odd = ways.spectrum(D, CUT)
    np.savez_compressed(os.path.join(sys.argv[2], "phase_%s.npz" % nm), Z=Z, vol=D["vol"], signs=np.array(D["signs"]).reshape(-1, 2), turn=D["turn"], cut=CUT, far=D["far"])
    print(nm, "trace", ways.MODULUS, "ways", len(Z))
    sys.exit(0)

CONTROL = "--control" in sys.argv
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""), flush=True)


class Phased(Heat):
    def sign(s, q):
        n = s.N
        return np.cos(2 * np.pi * (q[0] * (s.tag // n) + q[1] * (s.tag % n)) / n)       # a way and its way back count together


T0 = float(sys.argv[sys.argv.index("--time") + 1]) if "--time" in sys.argv else 0.5
table = []
runs = ["FFFFF", "LFLFLF", "LLFLFLF", "LFFFFF", "LLFFFFF", "LLLFLFLF", "LFFLFFF", "LLFLLFLF", "LFFLFFFL", "LFLFFFF", "LLFLFFFF", "LLLLFLFLF", "FFFFFFF", "LLFLLFLLF", "LFLFLFFF", "LFFFFFFF"]
if "--only" in sys.argv:
    runs = sys.argv[sys.argv.index("--only") + 1].split(",")
for nm in runs:
    f = os.path.join(sys.argv[1], "phase_%s.npz" % nm)
    if not os.path.exists(f):
        continue
    N, ch = phases(nm)
    h = Phased(f)
    h.N = N
    h.lim = {q: (1, 2) for q in ch}
    say("%s: as many phases as the trace, %d" % (nm, N), len(ch) == N)
    F, M, wide, late = {}, {}, 0, []
    for q in ch:
        o = omega(h, None if q == (0, 0) else q, T0)
        F[q], M[q] = o["force"][1] / 12, o["matter"][1] / 16
        wide = max(wide, (o["force"][2] - o["force"][0]) / 24 * 24 + (o["matter"][2] - o["matter"][0]) / 32 * 32)
        if q != (0, 0):
            late.append(functions(h, np.array([0.5, 0.7]), q))
    late = np.array(late)
    say("   with a phase the plain functions go to nothing, and never below", late.min() > -0.02 and (late[:, 1] < late[:, 0]).all(), "at 0.7 between %.4f and %.4f" % (late[:, 1].min(), late[:, 1].max()))
    # the phases are a ring of N, or a product; add them as pairs
    add = lambda *qs: tuple(sum(q[i] for q in qs) % N for i in (0, 1))
    neg = lambda q: tuple(-x % N for x in q)
    res = {}
    for five in itertools.combinations_with_replacement(ch, 5):
        if add(*five) != (0, 0):
            continue
        force = sum(F[add(x, neg(y))] for x in five for y in five) - F[(0, 0)]
        matter = 32 * M[(0, 0)] if CONTROL else sum(M[add(*[five[i] for i in range(5) if S >> i & 1])] if S else M[(0, 0)] for S in range(32))
        heap = "+".join(map(str, sorted((five.count(x) for x in set(five)), reverse=True)))
        val = force - matter
        if heap not in res or val > res[heap][0] + 1e-6:
            res[heap] = (val, five, force, matter)
    top = sorted(res.items(), key=lambda z: -z[1][0])
    whole = 24 * F[(0, 0)] - 32 * M[(0, 0)]
    k = h.c < 1.5
    print("   shortest way %.4f, turns by %.1f; no phase: Omega %.0f; the cheapest: %s, Omega %.0f, phases %s (of %d); range about %.0f" % (h.l[k][0], np.degrees(np.arccos(h.c[k][0])), whole, top[0][0], top[0][1][0], top[0][1][1], N, wide / 2))
    print("   behind it: " + ", ".join("%s %.0f" % (a, b[0] - top[0][1][0]) for a, b in top[1:]))
    # what the five do on the shortest way
    t0 = int(h.tag[k][0])
    e = [np.exp(2j * np.pi * (q[0] * (t0 // N) + q[1] * (t0 % N)) / N) for q in top[0][1][1]]
    print("   on the shortest way the five turn by %s degrees; the force counts %.1f of 24, matter %.1f of 32" % (np.round(np.degrees(np.angle(e))).astype(int).tolist(), abs(sum(e)) ** 2 - 1, np.prod([1 + x for x in e]).real))
    three = max(v[0] for a, v in res.items() if a == "3+2")
    four = max(v[0] for a, v in res.items() if a == "4+1")
    table.append((nm, N, top[0][0], three > four, three - whole))
print("history, trace, cheapest, 3+2 before 4+1:", [(a, b, c, d) for a, b, c, d, e in table])
say("matter that forgets its phases would never want one", any(c != "5" or e > 0 for a, b, c, d, e in table))
print("ALL:", ok)
sys.exit(0 if ok else 1)
