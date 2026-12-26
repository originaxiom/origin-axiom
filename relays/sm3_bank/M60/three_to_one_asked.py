"""M60: does the single tick ask for three? Own code, whole numbers and fractions.
python3 relays/sm3_bank/M60/three_to_one_asked.py [--control]   (the control forgets the axis's own cells when the crease is made smooth: exit 1)"""
import itertools, sys
from fractions import Fraction as Fr
from math import gcd
import sympy

CONTROL = "--control" in sys.argv[1:]
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


# ---------------------------------------------------------------- 1. the condition
B = [(1, -1, 0, 0, 0), (0, 1, -1, 0, 0), (0, 0, 0, 1, -1), (-2, -2, -2, 3, 3)]
PTS = [tuple(sum(c * b[i] for c, b in zip(cs, B)) for i in range(5)) for cs in ((1, 2, 3, 1), (2, -1, 1, 1), (1, 1, 0, 1), (0, 0, 2, 1), (3, 1, -1, 2), (0, 0, 0, 1), (1, 0, 0, 1), (1, 3, 0, 0), (0, 0, 1, 2))]


def sums(states):
    out = []
    for x in PTS:
        v = [sum(a * b for a, b in zip(w, x)) for w in states]
        out += [sum(a ** 3 for a in v), sum(v)]
    return out


prod = lambda k: [w for w in itertools.product((0, 1), repeat=5) if sum(w) == k]
fam, ten, five = prod(0) + prod(2) + prod(4), prod(2), prod(4)
sym = []
for i, j in itertools.combinations_with_replacement(range(5), 2):
    w = [0] * 5
    w[i] += 1
    w[j] += 1
    sym.append(tuple(w))


def left(states, th, kind):                          # what is left of a field of this kind
    return [w for w in states if (kind + sum(a * b for a, b in zip(w, th))) % 3 == 0]


def null(cols):
    return sympy.Matrix(cols).T.nullspace()


ways = [t for t in itertools.product(range(3), repeat=5) if sorted(t.count(x) for x in range(3)) == [0, 2, 3]]
whole = apart = 0
for t in ways:
    n = null([sums(left(fam, t, k)) for k in range(3)])
    whole += len(n) == 1 and len(set(n[0])) == 1
    pieces = [(nm, k, left(st, t, k)) for nm, st in (("10", ten), ("5b", five)) for k in range(3)]
    empty = [(nm, k) for nm, k, l in pieces if not l]
    n = null([sums(l) for nm, k, l in pieces if l])
    apart += len(n) == 1 and len(set(n[0])) == 1 and len(empty) == 1 and empty[0][0] == "5b"
print("1. Ways to part three and two by thirds: %d" % len(ways))
say("a field that holds a whole family: the sums vanish just if the three kinds are there equally often", whole == 60)
say("10 and 5-bar as fields by themselves: every kind of the 10 equally often, two kinds of the 5-bar as often, the third is not seen", apart == 60)
t = (1, 1, 1, 0, 0)
Q, U, E = left(sym, t, 2), left(ten, t, 1), left(ten, t, 0)
D, L = left(five, t, 1), left(five, t, 0)
got = sums(Q + U + E + D + L)
say("a family from a 15, two 10 and two 5-bar, one kind each: 15 states, the sums vanish", not any(got) and [len(x) for x in (Q, U, E, D, L)] == [6, 3, 1, 3, 2])
say("   the same fields on three ticks, where nothing is folded: the sums do not vanish", any(sums(sym + ten + ten + five + five)))

# ---------------------------------------------------------------- 2. the crease, by counting cells on the flat tick
print("2. The flat tick by cells. A field of forms: numbers on cells, its hand by the degree; what is left, net, is a count of cells")
M4 = lambda v: tuple(x % 4 for x in v)               # quarters of the lattice; an odd entry is an open direction


def motion(perm, sg, sh):
    return lambda v: M4(tuple(sg[i] * v[perm[i]] + sh[i] for i in range(3)))


HWs = [((1, 1, 1), (0, 0, 0)), ((1, -1, -1), (2, 2, 0)), ((-1, 1, -1), (0, 2, 2)), ((-1, -1, 1), (2, 0, 2))]
CY = [(0, 1, 2), (2, 0, 1), (1, 2, 0)]
grp = []
for th, pm in enumerate(CY):
    for sg, sh in HWs:
        for inv in (0, 1):
            f = motion(pm, (1, 1, 1), (0, 0, 0))
            h = motion((0, 1, 2), sg, sh)
            s = -1 if inv else 1
            grp.append(((lambda v, f=f, h=h, s=s: h(f(M4(tuple(s * x for x in v))))), th, inv))
pts = list(itertools.product(range(4), repeat=3))
faces = {}
for v in pts:
    op = [i for i in range(3) if v[i] % 2]
    faces[v] = []
    for r in range(1, len(op) + 1):
        for S in itertools.combinations(op, r):
            for e in itertools.product((1, -1), repeat=r):
                u = list(v)
                for i, x in zip(S, e):
                    u[i] += x
                faces[v].append(M4(u))
flags = []


def grow(fl):
    flags.append(tuple(fl))
    for u in faces[fl[-1]]:
        grow(fl + [u])


for v in pts:
    grow([v])
maps = [({v: f(v) for v in pts}, th, inv) for f, th, inv in grp]
closed = {tuple(m[v] for v in pts) for m, _, _ in maps}
say("24 motions, closed under each other", len(closed) == 24 and all(tuple(a[0][b[0][v]] for v in pts) in closed for a in maps for b in maps))
index = {}
orbs = []
for fl in flags:
    if fl in index:
        continue
    o = {tuple(m[v] for v in fl) for m, _, _ in maps}
    stab = {(th, inv) for m, th, inv in maps if tuple(m[v] for v in fl) == fl}
    for x in o:
        index[x] = len(orbs)
    orbs.append((len(fl) - 1, stab))
axis = [(p, s) for p, s in orbs if any(th for th, inv in s)]
fixed = [(p, s) for p, s in orbs if (0, 1) in s]
print("   cells up to the group %d, on the axis %d, left in place by the cube of the turn %d" % (len(orbs), len(axis), len(fixed)))
say("two points hear the cube of the turn, and both lie on the axis", len(fixed) == 2 and all(p == 0 for p, s in fixed) and all(x in axis for x in fixed))
net = lambda L: sum((-1) ** p for p, s in L)
axisnet = net(axis)
folded = {k: net([x for x in orbs if k == 0 or x not in axis]) for k in range(3)}     # a third k that is not nothing kills the axis's cells
say("folded: a product of letters with no third in all is left once, with a third not at all", folded == {0: 1, 1: 0, 2: 0}, str(folded))
say("what is missing is the count of the axis alone, a line folded once", axisnet == 1, str(axisnet))
smooth = {k: folded[k] + (axisnet if k and not CONTROL else 0) for k in range(3)}
say("the crease made smooth, the field inside it: every product of letters is left once, whatever its third", set(smooth.values()) == {1}, str(smooth))
bound = {}
name = {0: "neutral", 2: "", 4: ""}


def kinds(states):
    c = {}
    for w in states:
        a, b = sum(w[:3]), sum(w[3:])
        c[{(0, 0): "nu", (0, 2): "e", (1, 1): "Q", (2, 0): "u", (3, 1): "L", (2, 2): "d"}[a, b]] = 1
    return sorted(c)


for k in range(3):
    l = left(fam, t, k)
    bound[k] = (kinds(l), kinds([w for w in fam if w not in l]))
    print("   kind %d: spread out %s, bound in the crease %s" % (k, *bound[k]))

# ---------------------------------------------------------------- 3. the tick as an act on three ticks
print("3. The tick as an act on three ticks, one force that is whole: sums modulo three")
two_T = {0: 0, 1: 1, 2: 3, 3: 3, 4: 1, 5: 0}
good = []
for n in itertools.product(range(4), repeat=3):
    mixed = sum(k * n[k] for k in range(3)) * (two_T[2] + two_T[4])
    if any(n) and mixed % 3 == 0:
        good.append(n)
least = min(sum(n) for n in good)
say("copies of the three kinds: only the two that hear a third have to agree modulo three; one copy will do", least == 1 and all((n[1] - n[2]) % 3 == 0 for n in good) and (1, 0, 0) in good)

# ---------------------------------------------------------------- 5. an axis of order nine and its threefold cover of order three
print("5. The tick with an axis of order nine, and three ticks with an axis of order three: known forces on both, nothing on the crease of either")
six = lambda a, b, N: [(-(x * a + y * b)) % N for x, y in ((0, 2), (1, 1), (2, 0), (3, 1), (2, 2))]     # e, Q, u, L, d; the neutral state has no say


def allowed(a, b, top=4):
    """numbers of families on the cover that some list of kinds modulo nine leaves, with the sums vanishing on both; every number of a kind not negative"""
    S = set(six(a, b, 9))
    S3 = set(six(a % 3, b % 3, 3))
    out = set()
    for m in range(0, top + 1):                      # families on the tick itself
        per = {x: m * sum(1 for s in S if s % 3 == x) for x in range(3)}
        free = {x: any(c not in S for c in range(9) if c % 3 == x) for x in range(3)}
        for f in range(0, top + 1):
            if all(per[x] == f or (per[x] < f and free[x]) for x in S3):
                out.add((m, f))
    return out


tab = {}
for a, b in itertools.product(range(9), repeat=2):
    if (a - b) % 3 == 0:
        continue
    al = allowed(a, b)
    one = min(f for m, f in al if m == 1)
    tab.setdefault((one, (3 * a + 2 * b) % 9 == 0), []).append((a, b))
for k, v in sorted(tab.items()):
    print("   one family on the tick: at least %d on the cover%s: %d ways, as %s" % (k[0], ", the measure stands" if k[1] else "", len(v), v[:3]))
asked = {}
for (one, meas), v in tab.items():
    asked[one] = asked.get(one, 0) + len(v)
say("an axis of order nine and its cover have the known forces both, and ask there for one family or two at the least, never for three", asked == {1: 12, 2: 42}, str(asked))
withm = {k[0] for k in tab if k[1]}
say("where the measure stands on the history it asks for two", withm == {2}, str(withm))
print("ALL AS SAID" if ok else "SOMETHING IS NOT AS SAID")
sys.exit(0 if ok else 1)
