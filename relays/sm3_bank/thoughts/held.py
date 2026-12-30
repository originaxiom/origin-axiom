"""Three ticks held by a field with a direction? (EXPECT_HELD).  Own code, exact in the loops of M67; no data.
python3 relays/sm3_bank/thoughts/held.py [--control]      (the control lets the field run through one face alone: exit 1)
Everything in M67's unit: eight times the energy, one state's worth.  V = (loops + f sum L_i^2/v + w + d v)/v^2, v = L1 L2 L3."""
import itertools, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, os.pardir, "M67", "do_they_rest.py")).read()
src = src.split("w0, w1 = World(sign=False)")[0].replace('CONTROL = "--control" in sys.argv[1:]', "CONTROL = False")
exec(src)
CONTROL = "--control" in sys.argv
ok = True
print()

# 1. which fields may run, which states of them are light
half = [np.diag(d) for d in ((1, -1, -1), (-1, 1, -1), (-1, -1, 1))]
Tt = -np.eye(3)
faces = [(1, 2), (2, 0), (0, 1)]
signs = np.array([[1, -1, -1], [-1, 1, -1], [-1, -1, 1]])         # sign i on the half-turn about j
runs, light1, light4 = [], [], []
for i in [None, 0, 1, 2]:
    s = np.ones(3) if i is None else signs[i]
    keep = [k for k, (a, b) in enumerate(faces) if all(abs(s[j] * half[j][a, a] * half[j][b, b] - 1) < 1e-9 for j in range(3))]
    runs.append(keep)
    light1.append([a for a in range(3) if all(s[j] * half[j][a, a] == 1 for j in range(3)) and Tt[a, a] == 1])
    light4.append(all(s == 1))
print("1. through which faces a field may run: plain", runs[0], "; with the sign of a direction", runs[1:])
say("a plain one through none, each of the three through its own", runs == [[], [0], [1], [2]])
say("and none of the three leaves anything light: no force more, no scalar", not any(light4[1:]) and not any(light1[1:]))


# 2. rest
def loops(w, x):
    return w.cost(np.exp(x))


def flux(f, x):
    L = np.exp(np.asarray(x, float))
    return (np.array(f) * L ** 2).sum() / L.prod()


def rest_at(w, f):
    """ratios where nothing pulls at volume one; then w and d by hand; then the second change in the three logarithms"""
    full = lambda y: loops(w, y) + flux(f, y)
    vec = lambda u: np.array([u[0], u[1], -u[0] - u[1]])
    e = 1e-3
    g = lambda u: full(vec(u)) / sum(np.abs(f))
    best = None
    for s in ([0, 0], [.08, -.08]):
        r = minimize(g, s, method="Nelder-Mead", options=dict(xatol=1e-6, fatol=1e-11, maxiter=300, initial_simplex=np.array([[0, 0], [.02, 0], [0, .02]]) + s))
        u = r.x
        if abs(u).max() < 1.0 and (best is None or np.abs(u).sum() < np.abs(best).sum() - 1e-6):
            best = u
    if best is None:
        return None
    x0 = vec(best)
    one = np.ones(3)
    S = lambda t: full(x0 + t * one)
    s0, s1 = S(0), (S(e) - S(-e)) / (2 * e)
    # V = 0 and slope 0:  s0 + w + d = 0;  s1 + 3 d = 0  (volume one, the measure's factor drops where V = 0)
    d = -s1 / 3
    wt = -s0 - d
    V = lambda x: (full(x) + wt + d * np.exp(x.sum())) * np.exp(-2 * x.sum())
    H = np.zeros((3, 3))
    I = np.eye(3) * 4e-3
    for a, b in itertools.product(range(3), repeat=2):
        H[a, b] = (V(x0 + I[a] + I[b]) - V(x0 + I[a] - I[b]) - V(x0 - I[a] + I[b]) + V(x0 - I[a] - I[b])) / (4 * 16e-6)
    return x0, wt, d, np.linalg.eigvalsh((H + H.T) / 2), -loops(w, x0), flux(f, x0), V


print("2. the field together (F) beside what goes round (P, a pull), at volume one")
worlds = {"three copies, the sign": World(), "the same, the other way of turning space over": World(way=-1), "with gravity's own waves": World(gravity=True), "force whole": World(sign=False)}
np.seterr(all="ignore")
for name, w in worlds.items():
    P = -w.cost(np.ones(3))
    lo = None
    print("   %s: P at equal lengths %.0f" % (name, P))
    for g in (1, 7, 8, 10, 20, 40, 50, 60, 65, 70, 75, 80, 90, 100, 200):
        f = np.array([0, 0, 3.]) * g * P / 3 if CONTROL else np.ones(3) * g * P / 3
        r = rest_at(w, f)
        if r is None:
            print("      F = %3d P: no bottom for the ratios near by, they run" % g)
            continue
        x0, wt, d, ev, p, F, V = r
        good = ev.min() > 0
        if good and lo is None:
            lo = g
        print("      F = %3d P: lengths %.3f %.3f %.3f; the points cost %8.0f (%.1f of P); second changes %s %s" % (g, *np.exp(x0), wt, wt / P, np.array2string(ev, precision=0, floatmode="fixed"), "VALLEY" if good else ""))
    say("a valley in all three lengths once the field is strong enough", lo is not None, "from about F = %s P" % lo)

if CONTROL:
    sys.exit(0 if ok else 1)
# 3. how deep: along straight ways out, in the logarithms of the three lengths
w = worlds["three copies, the sign"]
P = -w.cost(np.ones(3))
rng = np.random.default_rng(1)
dirs = rng.normal(size=(300, 3)); dirs /= np.linalg.norm(dirs, axis=1)[:, None]
for g in (100, 1000):
    x0, wt, d, ev, p, F, V = rest_at(w, np.ones(3) * g * P / 3)
    neg = []
    for u in dirs:
        for s in np.arange(.1, 5, .1):
            if V(x0 + s * u) < 0:
                neg.append((s, tuple(float(z) for z in np.round(u, 2)))); break
    print("3. at F = %d P: of 300 straight ways out %d come below nothing within e^5; the first at e^%.1f, toward %s" % (g, len(neg), min(neg)[0], min(neg)[1]) if neg else "3. at F = %d P: none of 300 ways out comes below nothing within e^5" % g)
# 4. by hand, for the size alone
print("4. by hand, for the size alone: second change 4 F - 28 P, w = (7 P - 4 F)/3")
print("ALL:", ok)
sys.exit(0 if ok else 1)
