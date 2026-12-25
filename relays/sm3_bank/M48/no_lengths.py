"""M48: terms of two rods and one difference, and the volume. The algebra is exact (whole numbers); the counts of invariants are ranks
in floating point. python3 relays/sm3_bank/M48/no_lengths.py [--control]   (the control gives matter ordinary numbers: exit 1)"""
import itertools, random, sys
import numpy as np

CONTROL = "--control" in sys.argv[1:]
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


# ---- 1. invariants of rod x rod x difference
def algebra(n, kind):
    out = []
    for i in range(n):
        for j in range(n):
            m = np.zeros((n, n))
            if kind == "turns" and i < j:
                m[i, j], m[j, i] = 1, -1
                out.append(m)
            if kind == "volume" and i != j:
                m[i, j] = 1
                out.append(m)
    return out


def act(m, slots, which):
    """the sum over the slots (up: +1, down: -1) named in which"""
    n = len(m)
    tot = 0
    for s in which:
        a = np.eye(1)
        for k, up in enumerate(slots):
            a = np.kron(a, (m if up > 0 else -m.T) if k == s else np.eye(n))
        tot = tot + a
    return tot


SLOTS = (1, -1, 1, -1, -1)       # direction, place; direction, place; the difference


def invariants(n, kind, together):
    """dimension, and how much of it changes its sign / keeps it when the two rods change places"""
    N = n ** 5
    M = np.zeros((N, N))
    groups = [range(5)] if together else [(0, 2), (1, 3, 4)]
    for m in algebra(n, kind):
        for g in groups:
            a = act(m, SLOTS, g)
            M += a.T @ a
    w, v = np.linalg.eigh(M)
    v = v[:, w < 1e-7]
    if not v.shape[1]:
        return (0, 0, 0)
    sw = v.reshape((n,) * 5 + (-1,)).transpose(2, 3, 0, 1, 4, 5).reshape(N, -1)
    e = np.linalg.eigvalsh(v.T @ sw)
    return (v.shape[1], int(np.sum(e < 0)), int(np.sum(e > 0)))


tab = {}
for n in (2, 3, 4):
    for kind in ("turns", "volume"):
        for tog in (False, True):
            tab[n, kind, tog] = invariants(n, kind, tog)
say("no length anywhere: no term for 2, 3 or 4 directions, a place compared with a direction or not",
    all(tab[n, "volume", t][0] == 0 for n in (2, 3, 4) for t in (False, True)))
say("a length among directions and one among places, never compared: 0, 1, 0 terms for 2, 3, 4",
    [tab[n, "turns", False][0] for n in (2, 3, 4)] == [0, 1, 0])
say("turned together", [tab[n, "turns", True][0] for n in (2, 4)] == [0, 0],
    "three directions: %d numbers, %d of them a law for ordinary numbers, %d for anticommuting ones" % tab[3, "turns", True])


# ---- 2. the algebra: n places x, their dx, letters, and numbers of which some anticommute
class El:
    """odd names: ('d', i), ('t', i) letters, ('c', i) anticommuting numbers"""
    def __init__(self, t=None):
        self.t = {k: v for k, v in (t or {}).items() if v}

    def __add__(self, o):
        r = dict(self.t)
        for k, v in o.t.items():
            r[k] = r.get(k, 0) + v
        return El(r)

    def times(self, s):
        return El({k: s * v for k, v in self.t.items()})

    def __mul__(self, o):
        r = {}
        for (e, a), v in self.t.items():
            for (f, b), w in o.t.items():
                l = list(a + b)
                if len(set(l)) < len(l):
                    continue
                inv = sum(1 for p in range(len(l)) for q in range(p + 1, len(l)) if l[p] > l[q])
                k = (tuple(x + y for x, y in zip(e, f)), tuple(sorted(l)))
                r[k] = r.get(k, 0) + v * w * (-1) ** inv
        return El(r)

    def d(self):
        r = El()
        for (e, a), v in self.t.items():
            for i in range(len(e)):
                if e[i]:
                    low = tuple(x - (k == i) for k, x in enumerate(e))
                    r = r + El({((0,) * len(e), (("d", i),)): 1}) * El({(low, a): v * e[i]})
        return r


rng = random.Random(48)
count = itertools.count()


def rod(n, m, ks, deg=1, matter=True, size=4):
    """m directions, one-form (degree deg) on n places; ks = the numbers of letters allowed; matter: an even number of letters goes
    with a number that anticommutes, an odd one with an ordinary number"""
    K = []
    for a in range(m):
        t = El()
        for _ in range(size):
            k = rng.choice(ks)
            odd = [("t", i) for i in rng.sample(range(5), k)] + [("d", i) for i in rng.sample(range(n), deg)]
            if matter and k % 2 == 0:
                odd = [("c", next(count))] + odd
            x = [0] * n
            for _ in range(rng.randint(0, 2)):
                x[rng.randrange(n)] += 1
            mono = El({(tuple(x), ()): rng.choice([-2, -1, 1, 2, 3])})
            for o in odd:
                mono = mono * El({((0,) * n, (o,)): 1})
            t = t + mono
        K.append(t)
    return K


def total(l):
    r = El()
    for x in l:
        r = r + x
    return r


def first(K, L=None):
    return total(a * b.d() for a, b in zip(K, L or K))


def perm_sign(p):
    return (-1) ** sum(1 for i in range(len(p)) for j in range(i + 1, len(p)) if p[i] > p[j])


def volume(*Ks):
    r = El()
    for p in itertools.permutations(range(len(Ks))):
        t = Ks[0][p[0]]
        for K, a in zip(Ks[1:], p[1:]):
            t = t * K[a]
        r = r + t.times(perm_sign(p))
    return r


def is_exact_half(K):
    return not (first(K) + total(a * a for a in K).d().times(-.5)).t


plain = [rod(3, 3, [0], matter=False, size=6) for _ in range(6)]
say("ordinary rods, no letters: the first is no difference of anything, and the volume is there",
    all(not is_exact_half(K) for K in plain) and any(volume(K, K, K).t for K in plain))
right = [rod(3, 3, ks, matter=not CONTROL) for ks in ([0], [0, 1, 2], [0, 1, 2, 3, 4, 5]) for _ in range(6)]
say("numbers as matter has them, no letters, up to two, up to five: the first is half of d(K K)", all(is_exact_half(K) for K in right))
say("and the volume is nothing", all(not volume(K, K, K).t for K in right))
K, L = [rod(3, 3, [2], size=6) for _ in range(2)]
f = [[1, 2, 3], [0, 1, 4]]
say("five letters: what the first would join is one number that anticommutes and one that does not",
    all(sum(o[0] == "c" for o in odd) == 1 for (_, odd) in (first(rod(3, 3, [2], size=8), rod(3, 3, [3], size=8))
        + first(rod(3, 3, [4], size=8), rod(3, 3, [1], size=8))).t))

# other degrees of form, one sort each: which survive
res = {}
for n, k in ((1, 0), (3, 1), (5, 2), (7, 3)):
    for m in (False, True):
        res[n, m] = not all(is_exact_half(rod(n, 2, [0], deg=k, matter=m, size=6)) for _ in range(8))
say("k-forms in 2k+1 places: ordinary numbers keep 3 and 7, anticommuting ones 1 and 5",
    [res[n, False] for n in (1, 3, 5, 7)] == [False, True, False, True] and [res[n, True] for n in (1, 3, 5, 7)] == [True, False, True, False])
say("the number of directions is free in the first term", all(not is_exact_half(rod(3, m, [0], matter=False, size=6)) for m in (1, 2, 4, 5)))


# ---- 3. two of matter with the spin of four dimensions, and one ordinary
def spin_volume(k1, k2, k3, same):
    """the same field twice if same; the two spin values are two draws with the same places but numbers of their own"""
    r = False
    for _ in range(12):
        A = [rod(3, 3, [k1], size=5) for _ in range(2)]
        B = A if same else [rod(3, 3, [k2], size=5) for _ in range(2)]
        C = rod(3, 3, [k3], size=5)
        r |= bool((volume(A[0], B[1], C) + volume(A[1], B[0], C).times(-1)).t)
    return r


names = ["1", "5", "10", "10-bar", "5-bar", "1'"]
found = [(a, b, c) for a, b in itertools.combinations_with_replacement((0, 2, 4), 2) for c in (1, 3, 5) if a + b + c == 5]
say("with spin, five letters: which come back", found == [(0, 0, 5), (0, 2, 3), (0, 4, 1), (2, 2, 1)]
    and all(spin_volume(a, b, c, a == b) for a, b, c in found), ", ".join(" ".join(names[i] for i in t) for t in found))


# ---- 4. T: places and directions turned to their opposites
def turned(K):
    out = []
    for t in K:
        out.append(El({(e, a): -v * (-1) ** (sum(e) + sum(o[0] == "d" for o in a)) for (e, a), v in t.t.items()}))
    return out


def at_opposite(L):
    return El({(e, a): v * (-1) ** sum(e) for (e, a), v in L.t.items()})


say("T: the first term turns its sign against the space's measure, the volume does not",
    all(first(turned(K)).t == at_opposite(first(K)).times(-1).t for K in plain)
    and all(volume(*[turned(K)] * 3).t == at_opposite(volume(K, K, K)).t for K in plain))
unit = [El({((0,) * 3, (("d", i),)): c}) for i, c in enumerate((2, 3, 5))]
say("on the waves of three ticks the first is nothing, the volume their product", not first(unit).t
    and list(volume(unit, unit, unit).t.values()) == [6 * 30])
sys.exit(0 if ok else 1)
