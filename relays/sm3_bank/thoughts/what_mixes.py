"""What do the two doublets of B2101 do to the three families on three ticks? Own code, whole numbers; J at the end in floating numbers.
python3 relays/sm3_bank/thoughts/what_mixes.py [--control]   (the control lets the doublets turn the direction as well: exit 1)"""
import itertools, sys
import numpy as np

CONTROL = "--control" in sys.argv[1:]
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


# one algebra: 0, 1, 2 the steps dx; 3 to 7 the five letters (6 and 7 carry the sign); a monomial is a set of bits, in this order
FULL = 255
bits = lambda s: bin(s).count("1")
deg = lambda s: bits(s & 7)
let = lambda s: bits(s >> 3)


def put(i, s):
    return (0, 0) if s >> i & 1 else ((-1) ** bits(s & ((1 << i) - 1)), s | 1 << i)


def take(i, s):
    return ((-1) ** bits(s & ((1 << i) - 1)), s ^ 1 << i) if s >> i & 1 else (0, 0)


def chain(ops, s):                                   # the last one acts first
    c = 1
    for kind, i in reversed(ops):
        d, s = (put if kind == "+" else take)(i, s)
        c *= d
        if not c:
            return 0, 0
    return c, s


def join(s, t):                                      # the top part of s times t
    if s & t or s | t != FULL:
        return 0
    c = 1
    for i in range(8):
        if t >> i & 1:
            c *= (-1) ** bits(s >> (i + 1))
    return c


L = [s for s in range(256) if deg(s) % 2 == 1]       # one hand: odd degree
pos = {s: i for i, s in enumerate(L)}


def matrix(terms, sg):
    """entries (s, t): the pairing of s with what the terms make of t; terms: list of (number, ops)"""
    M = np.zeros((len(L), len(L)), dtype=int)
    for t in L:
        for c0, ops in terms:
            c, r = chain(ops, t)
            if c:
                s = FULL ^ r
                if s in pos:
                    M[pos[s], pos[t]] += c0 * c * join(s, r) * sg[deg(s), let(s)]
    return M


free = []
for signs in itertools.product((1, -1), repeat=12):
    if signs[0] == -1:
        continue
    sg = {(p, k): signs[6 * (p // 2) + k] for p in (1, 3) for k in range(6)}
    good = True
    for i in range(3):
        N = matrix([(1, [("+", i)]), (-1, [("-", i)])], sg)
        if (N != -N.T).any():
            good = False
            break
    if good:
        free.append(sg)
print("1. Ways to pair a thing with its opposite that the free law allows, up to one sign for all: %d" % len(free))
say("the free law leaves some signs open", len(free) > 0)

# ---------------------------------------------------------------- the waves
axis = 0                                             # the sign's own axis
name = {(0, 0): "nu", (0, 2): "e", (1, 1): "Q", (2, 0): "u", (3, 1): "L", (2, 2): "d"}
flips = lambda s: bits(s >> 6) % 2                   # does this product carry the sign?
chi = [[1, -1, -1], [-1, 1, -1], [-1, -1, 1]]        # half turn g about axis g: what it does to direction i


def waves(S):
    """constant waves on the letters S (bits 3 to 7), of odd degree, a direction beside: list of (monomial, direction)"""
    out = []
    for f in range(8):
        for v in range(3):
            if bits(f) % 2 == 0:
                continue
            if all(np.prod([chi[g][i] for i in range(3) if f >> i & 1] + [chi[g][v]]) * (chi[g][axis] if flips(S) else 1) == 1 for g in range(3)):
                out.append((f | S, v))
    return out


fam = {}
for S5 in range(32):
    if bits(S5) % 2 == 0:
        key = name[bits(S5 & 7), bits(S5 >> 3)]
        fam.setdefault(key, []).append((S5 << 3, waves(S5 << 3)))
say("three waves for every product with an even number of letters, one for each direction", all(sorted(v for _, v in w) == [0, 1, 2] for q in fam.values() for _, w in q))
print("   where they sit: a product without the sign %s, with it %s   (steps, direction)" % (
    [(format(m & 7, "03b")[::-1], v) for m, v in fam["u"][0][1]], [(format(m & 7, "03b")[::-1], v) for m, v in fam["Q"][0][1]]))

# ---------------------------------------------------------------- the two doublets, on the step along the axis; the part with letter 6
up5 = [(1, [("+", axis), ("-", 6)])]                 # 5-bar: letter 6 goes to nothing
op5 = [(1, [("+", 6), ("-", axis)])]                 # and its opposite
d45 = [(1, [("+", axis), ("+", 6), ("+", i), ("-", i)]) for i in (3, 4, 5)] + [(-3, [("+", axis), ("+", 6), ("+", 7), ("-", 7)])]
o45 = [(c, [("+" if k == "-" else "-", i) for k, i in reversed(ops)]) for c, ops in d45]
SC = {"5-bar, step put in": up5, "5-bar, step taken": op5, "45, step put in": d45, "45, step taken": o45}


def mass(M, A, B, turn=None):
    """three by three, by direction, between a state of kind A and one of kind B"""
    best = np.zeros((3, 3), dtype=int)
    for SA, wa in fam[A]:
        for SB, wb in fam[B]:
            X = np.zeros((3, 3), dtype=int)
            for m1, v1 in wa:
                for m2, v2 in wb:
                    X[v1, v2] = (M[pos[m1], pos[m2]] + M[pos[m2], pos[m1]]) * (int(v1 == v2) if turn is None else turn[v1][v2])
            if X.any():
                return X
    return best


print("2. The mass matrices, by direction (rows Q or L, columns the partner), for every way of pairing")
pairs = {"u": ("Q", "u"), "d": ("Q", "d"), "e": ("L", "e"), "nu": ("L", "nu")}
between, patterns, touch = 0, set(), {}
allM = []
for n, sg in enumerate(free):
    mats = {}
    for nm, terms in SC.items():
        M = matrix(terms, sg)
        for k, (A, B) in pairs.items():
            X = mass(M, A, B)
            if X.any():
                between += int(np.count_nonzero(X - np.diag(np.diag(X))))
                patterns.add((nm.split(", ")[1], tuple(int(x != 0) for x in np.diag(X)), len({abs(int(x)) for x in np.diag(X) if x}) == 1))
                mats[nm, k] = X
    allM.append(mats)
    key = tuple(sorted({nm.split(",")[0] for nm, k in mats}))
    touch[key] = touch.get(key, 0) + 1
for n, mats in enumerate(allM):
    print("   pairing %d (signs by letters, degree 1: %s):" % (n + 1, [free[n][1, k] for k in range(6)]))
    for nm, k in sorted(mats, key=lambda q: (q[1], q[0])):
        print("      %-3s from %-19s: along the axis %d, beside it %d and %d" % (k, nm, *[int(x) for x in np.diag(mats[nm, k])]))
say("nothing between unlike directions, in any way of pairing", between == 0)
say("put in, the step reaches the two directions beside the axis, alike; taken away, the one along it", patterns == {("step put in", (0, 1, 1), True), ("step taken", (1, 0, 0), True)}, str(sorted(patterns)))
print("   which doublets touch matter, by the way of pairing:", touch)


def arrow(Mu, Md):
    Hu, Hd = Mu @ Mu.conj().T, Md @ Md.conj().T
    C = Hu @ Hd - Hd @ Hu
    return np.linalg.norm(C) / (np.linalg.norm(Hu) * np.linalg.norm(Hd) + 1e-300), abs(np.linalg.det(C)) / (np.linalg.norm(Hu) * np.linalg.norm(Hd) + 1e-300) ** 3


print("3. Mixing and the arrow, with complex values by chance")
rs = np.random.default_rng(1)
worst = [0.0, 0.0]
for mats in allM:
    for _ in range(20):
        h = {q: complex(*rs.normal(size=2)) for q in ("5-bar", "45")}
        turn = rs.normal(size=(3, 3)) if CONTROL else None

        def total(k):
            T = np.zeros((3, 3), complex)
            for (nm, kk), X in mats.items():
                if kk == k:
                    v = h[nm.split(",")[0]]
                    T += X * (v if "put in" in nm else v.conjugate())
            return T if turn is None else T @ turn if k == "u" else T @ turn.T
        a = arrow(total("u"), total("d"))
        worst = [max(worst[0], a[0]), max(worst[1], a[1])]
say("the two doublets of the page mix nothing and give no arrow, whatever their values", worst[0] < 1e-12 and worst[1] < 1e-12, "greatest %.0e, %.0e" % tuple(worst))

# ---------------------------------------------------------------- 4. scalars that turn the direction
room = {p: [] for p in (1, 3)}
for f in range(8):
    p = bits(f)
    if p % 2 == 0:
        continue
    for i, j in itertools.product(range(3), repeat=2):
        if all(np.prod([chi[g][x] for x in range(3) if f >> x & 1]) * chi[g][i] * chi[g][j] * chi[g][axis] == 1 for g in range(3)):
            room[p].append((format(f, "03b")[::-1], i, j))
print("4. A doublet that also turns the direction j into i, the same everywhere: on one step %s; on the volume %s" % (room[1], room[3]))
mix = {tuple(sorted((i, j))) for p in room for _, i, j in room[p] if i != j}
say("all three pairs of directions can be mixed by such ones", mix == {(0, 1), (0, 2), (1, 2)})
sg = free[0]
parts = []                                           # every doublet of this kind, put in and taken away, as a pairing without the direction
for p in room:
    for f, i, j in room[p]:
        steps = [("+", x) for x in range(3) if f[x] == "1"]
        back = [("-", x) for _, x in reversed(steps)]
        parts.append(("5-bar", matrix([(1, steps + [("-", 6)])], sg), matrix([(1, [("+", 6)] + back)], sg), i, j))
        t45 = [(1, [("+", 6), ("+", q), ("-", q)]) for q in (3, 4, 5)] + [(-3, [("+", 6), ("+", 7), ("-", 7)])]
        parts.append(("45", matrix([(c, steps + o) for c, o in t45], sg), matrix([(c, [("+" if k == "-" else "-", q) for k, q in reversed(o)] + back) for c, o in t45], sg), i, j))
res4 = {}
for which in (("5-bar",), ("45",), ("5-bar", "45")):
    got = []
    use = [q[1:] for q in parts if q[0] in which]
    for _ in range(20):
        val = [complex(*rs.normal(size=2)) for _ in use]
        T = {}
        for k in ("u", "d"):
            A, B = pairs[k]
            for (SA, wa), (SB, wb) in itertools.product(fam[A], fam[B]):
                X = np.zeros((3, 3), complex)
                for v, (M1, M2, i, j) in zip(val, use):
                    for M, z, (r, c) in ((M1, v, (i, j)), (M2, v.conjugate(), (j, i))):
                        for m1, v1 in wa:
                            for m2, v2 in wb:
                                X[v1, v2] += z * (M[pos[m1], pos[m2]] * ((v1, v2) == (r, c)) + M[pos[m2], pos[m1]] * ((v2, v1) == (r, c)))
                if abs(X).max() > 1e-12:
                    T[k] = X
                    break
        got.append(arrow(T["u"], T["d"]) if len(T) == 2 else (0.0, 0.0))
    res4[which] = (sum(g[0] > 1e-6 for g in got), sum(g[1] > 1e-12 for g in got), max(g[1] for g in got))
    print("   turning the direction, from %s: mixing in %d of 20, an arrow in %d of 20 (greatest %.1e)" % (" and ".join(which), *res4[which]))
say("with both of them turning the direction there is mixing, and an arrow", res4["5-bar", "45"][:2] == (20, 20))
print("ALL AS SAID" if ok else "SOMETHING IS NOT AS SAID")
sys.exit(0 if ok else 1)
