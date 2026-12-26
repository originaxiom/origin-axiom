"""M58: B2098 asked hostilely. Own code; whole numbers, and whole numbers modulo a prime with a sixth root of one.
python3 relays/sm3_bank/M58/a_field_asked.py [--control]   (the control turns two directions over and not three: exit 1)"""
import itertools, random, sys
from math import comb, gcd

CONTROL = "--control" in sys.argv[1:]
rng = random.Random(58)
P = 1000003                                          # 1 modulo 6
assert all(P % q for q in range(2, 1001)) and P % 6 == 1
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


def products(N):
    return list(itertools.product((0, 1), repeat=N))


# ---------------------------------------------------------------- 1. the numbers of the page
Y = (-2, -2, -2, 3, 3)                               # six times the charge
t2 = lambda w: (-1) ** (w[3] + w[4])
odd, even = {}, {}
for w in products(5):
    p = 1 if t2(w) == 1 else 2                       # what is left: degree one or two, three times
    kind = (w, p)
    (odd if (p + sum(w)) % 2 else even)[kind] = 1 if p == 1 else -1
mirror = {(tuple(1 - x for x in w), 3 - p) for w, p in odd}
print("1. Two of five turned, all products: %d kinds odd, %d even" % (len(odd), len(even)))
say("sixteen and sixteen", len(odd) == 16 and len(even) == 16)


def onehand(kinds):
    """as fields of one hand: charges (SU(3) x SU(2) x charge weights), those of the other hand by their opposite"""
    out = []
    for (w, p), h in kinds.items():
        v = [h * x for x in w]
        m = min(v)
        out.append(tuple(x - m for x in v))
    return sorted(out)


neg = lambda L: sorted(tuple(max(v) - x for x in v) for v in L)
say("the even ones are the odd ones with the other hand, to the last state", onehand(even) == neg(onehand(odd)))
say("the even products alone: cubes of six times the charge", abs(sum(t2(w) * sum(a * b for a, b in zip(w, Y)) ** 3 for w in products(5) if sum(w) % 2 == 0)) == 96, "96")

# ---------------------------------------------------------------- 2. which numbers of turned letters
print("2. Whole families from whole multiplets: what is left has t(w) times something that does not change when letters are exchanged")
res = {}
for N in (3, 5, 7, 9):
    good = []
    for m in range(N + 1):
        ratio = {}
        for w in products(N):
            if len(set(w)) == 1:
                continue
            f = 1 if sum(w) % 2 == 0 else -1         # an odd product is the opposite of an even one
            t = (-1) ** sum(w[:m])
            ratio.setdefault(sum(w), set()).add(f * t)
        if all(len(s) == 1 for s in ratio.values()):
            good.append(m)
    res[N] = good
say("only none or all", all(res[N] == [0, N] for N in res), str(res))


def gt(lam):
    """weights of the multiplet of SU(5) with rows lam, by Gelfand and Tsetlin"""
    def rec(top):
        if len(top) == 1:
            yield (top[0],)
            return
        for nxt in itertools.product(*[range(top[i + 1], top[i] + 1) for i in range(len(top) - 1)]):
            for r in rec(nxt):
                yield r + (sum(top) - sum(nxt),)
    d = {}
    for w in rec(tuple(lam)):
        d[w] = d.get(w, 0) + 1
    return d


def parts(n, k, mx=None):
    mx = n if mx is None else mx
    if k == 0:
        if n == 0:
            yield ()
        return
    for a in range(min(n, mx), -1, -1):
        for r in parts(n - a, k - 1, a):
            yield (a,) + r


mult = {}
for n in range(1, 8):
    for lam in parts(n, 4):
        lam = lam + (0,)
        con = tuple(lam[0] - x for x in reversed(lam))
        if con != lam and con not in mult:
            mult[lam] = gt(lam)
name = {lam: sum(d.values()) for lam, d in mult.items()}
small = sorted((l for l in mult if name[l] <= 75), key=lambda l: name[l])
B0 = [(1, -1, 0, 0, 0), (0, 1, -1, 0, 0), (0, 0, 0, 1, -1), (-2, -2, -2, 3, 3)]
pts = [tuple(sum(c * b[i] for c, b in zip(cs, B0)) for i in range(5)) for cs in ((1, 2, 3, 1), (2, -1, 1, 1), (1, 1, 0, 1), (0, 0, 2, 1), (3, 1, -1, 2), (0, 0, 0, 1), (1, 0, 0, 1), (1, 3, 0, 0), (0, 0, 1, 2))]


def anomalies(d):
    out = []
    for x in pts:
        s = [(n * (-1) ** (w[3] + w[4]), sum(a * b for a, b in zip(w, x))) for w, n in d.items()]
        out += [sum(n * v ** 3 for n, v in s), sum(n * v for n, v in s)]
    return out


vec = {l: anomalies(mult[l]) for l in small}
import sympy
M = sympy.Matrix([vec[l] for l in small]).T
ns = M.nullspace()
print("   multiplets of SU(5) up to 75 states, opposites left out: %s; conditions that count: %d" % ([name[l] for l in small], M.rank()))
rows = []
for v in ns:
    den = sympy.ilcm(*[x.q for x in v])
    rows.append([int(x * den) for x in v])
from flint import fmpz_mat
L = fmpz_mat(rows).lll()
best = min(([int(L[i, j]) for j in range(L.ncols())] for i in range(L.nrows())), key=lambda r: sum(abs(c) * name[l] for c, l in zip(r, small)))
net = {}
for c, l in zip(best, small):
    for w, n in mult[l].items():
        q = tuple(x - min(w) for x in w)
        o = tuple(max(w) - x for x in w)
        s = c * n * (-1) ** (w[3] + w[4])
        net[q] = net.get(q, 0) + s
        net[o] = net.get(o, 0) - s
net = {q: v for q, v in net.items() if v}
left = [(c, name[l], l) for c, l in zip(best, small) if c]
print("   two of five turned, one hand net, no anomaly: times, states, rows", left)
twice = {}
for w in products(5):
    if sum(w) % 2 == 0 and any(w):
        q = tuple(2 * x for x in w)
        o = tuple(2 - x for x in q)
        twice[q], twice[o] = twice.get(q, 0) + 1, twice.get(o, 0) - 1
flip = {q: -v for q, v in twice.items()}
say("charge by charge what is left is one family with every charge doubled, which a sign cannot hear", net in (twice, flip))
say("so such a field exists, and it is no family", M.nullspace() and net and all(sum(c * vec[l][i] for c, l in zip(best, small)) == 0 for i in range(2 * len(pts))))

# ---------------------------------------------------------------- 3. the first way and the third
print("3. What moves a letter, one commuting field for each change, forms of all degrees; what is the same everywhere has degree 0 or 3")
size = {k: 5 * comb(5, k) - comb(5, k - 1) if k else 5 for k in range(5)}
first = {(k, p): size[k] for k in size for p in (0, 3) if (-1) ** p == 1}
third = {(k, p): size[k] for k in size for p in (0, 3) if (-1) ** (p + k + 1) == 1}
print("   first way  (letters, degree): states", first)
print("   third way  (letters, degree): states", third)
say("129 in both, the same charges", sum(first.values()) == sum(third.values()) == 129 and {k: v for (k, p), v in first.items()} == {k: v for (k, p), v in third.items()})
say("the star (degree p to 3 - p, T's sign turned) takes the one list into the other", {(k, p if k % 2 else 3 - p): v for (k, p), v in third.items()} == first)

# ---------------------------------------------------------------- 4. an axis of order three
g = next(x for x in range(2, 99) if pow(x, (P - 1) // 2, P) != 1 and pow(x, (P - 1) // 3, P) != 1)
z6 = pow(g, (P - 1) // 6, P)
w3 = z6 * z6 % P
inv = lambda a: pow(a, P - 2, P)
E3 = [[int(i == j) for j in range(3)] for i in range(3)]
mm = lambda a, b: [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
C = [[0, 0, 1], [1, 0, 0], [0, 1, 0]]
D2 = [[[s[i] if i == j else 0 for j in range(3)] for i in range(3)] for s in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]
INV = [[(-1 if not (CONTROL and i == 2) else 1) * int(i == j) for j in range(3)] for i in range(3)]
tr = lambda a: a[0][0] + a[1][1] + a[2][2]


def ext(a):
    t1, t2_ = tr(a), tr(mm(a, a))
    det = sum(a[0][i] * (a[1][(i + 1) % 3] * a[2][(i + 2) % 3] - a[1][(i + 2) % 3] * a[2][(i + 1) % 3]) for i in range(3))
    return [1, t1, (t1 * t1 - t2_) // 2, det]


beside = {"no direction": lambda a: 1, "one direction": tr, "two directions": lambda a: tr(a) ** 2,
          "two, unordered": lambda a: (tr(a) ** 2 + tr(mm(a, a))) // 2, "two, as an area": lambda a: (tr(a) ** 2 - tr(mm(a, a))) // 2,
          "spin four": None, "three directions": lambda a: tr(a) ** 3}


def sym(a, n):                                       # trace on n directions without order
    pw = [E3]
    for _ in range(n):
        pw.append(mm(pw[-1], a))
    h = [1]
    for m in range(1, n + 1):
        s = sum(h[m - i] * tr(pw[i]) for i in range(1, m + 1))
        assert s % m == 0
        h.append(s // m)
    return h[n]


beside["spin four"] = lambda a: sym(a, 4) - sym(a, 2)


def left_over(chi, lam, axis):
    """waves the same everywhere on three ticks, by degree, on a product of letters to which T does lam"""
    T = mm(INV, C) if axis else INV
    order = 6 if axis else 2
    out = [0] * 4
    Tj, lj = E3, 1
    for _ in range(order):
        for d in D2:
            a = mm(Tj, d)
            e = ext(a)
            for p in range(4):
                out[p] += lj * e[p] * chi(a)
        Tj, lj = mm(Tj, T), lj * lam % P
    n = inv(4 * order)
    r = [x * n % P for x in out]
    return r


print("4. Three ticks. Waves the same everywhere, degrees 0 to 3, on products with an even number of letters (T's cube takes every letter over)")
tab = {}
for nm, chi in beside.items():
    a = left_over(chi, 1, False)
    b = [left_over(chi, pow(w3, j, P), True) for j in range(3)]
    tab[nm] = (a, b)
    print("   %-16s no axis %s | axis of order three, by thirds %s" % (nm, a, b))
hands = lambda r: (r[0] + r[2], r[1] + r[3])
say("no axis: one wave, three, nine", [hands(tab[k][0]) for k in ("no direction", "one direction", "two directions")] == [(1, 0), (0, 3), (9, 0)])
say("with the axis one direction leaves one for each third, of one hand", [hands(r) for r in tab["one direction"][1]] == [(0, 1)] * 3)
say("with the axis two directions leave THREE for each third, of one hand", [hands(r) for r in tab["two directions"][1]] == [(3, 0)] * 3)
say("two without order leave two, an area one, spin four three", [[hands(r) for r in tab[k][1]] for k in ("two, unordered", "two, as an area", "spin four")] == [[(2, 0)] * 3, [(1, 0)] * 3, [(3, 0)] * 3])
say("no direction leaves only one third, so it hears the axis", [sum(hands(r)) for r in tab["no direction"][1]] == [1, 0, 0])

ways = whole = sm = smw = 0
for a in itertools.product(range(3), repeat=5):
    ways += 1
    good = True
    for w in products(5):
        k = sum(w)
        lam = pow(w3, sum(x * y for x, y in zip(a, w)) % 3, P) * (1 if k % 2 == 0 else P - 1) % P
        good = good and hands(left_over(beside["two directions"], lam, True)) == ((3, 0) if k % 2 == 0 else (0, 3))
    whole += good
    parts_ = sorted(a.count(x) for x in range(3))
    if parts_ == [0, 2, 3]:
        sm += 1
        smw += good
print("   two directions, all %d ways for the letters' threefold part: three whole families in %d; the Standard Model's force in %d of them" % (ways, whole, smw))
say("three whole families in every way, 60 ways with the Standard Model's force", whole == 243 and smw == 60)


# ---------------------------------------------------------------- 5. signs on folded spaces
class Fold:
    """a flat space's group, a motion is (diagonal signs, shift in halves), modulo 4 lattice steps"""
    MOD = 8

    def __init__(self, gens):
        self.g = gens
        self.lat = [((1, 1, 1), tuple(2 * int(i == j) for i in range(3))) for j in range(3)]

    def mul(self, a, b):
        return (tuple(x * y for x, y in zip(a[0], b[0])), tuple((x * v + u) % self.MOD for x, u, v in zip(a[0], a[1], b[1])))

    def label(self, vals, op, one):
        """the homomorphism that takes the generators to vals, or None"""
        e = ((1, 1, 1), (0, 0, 0))
        lab, todo = {e: one}, [e]
        while todo:
            x = todo.pop()
            for h, v in zip(self.g, vals):
                y = self.mul(x, h)
                n = op(lab[x], v)
                if y in lab:
                    if lab[y] != n:
                        return None
                else:
                    lab[y] = n
                    todo.append(y)
        return lab

    def points(self, lab):
        """the turned points up to the group, by what lab gives there"""
        inv_ = {x[1] for x in lab if x[0] == (-1, -1, -1)}
        classes = []
        while inv_:
            s = inv_.pop()
            cl, todo = {s}, [s]
            while todo:
                u = todo.pop()
                for h in self.g:
                    # h (-1, u) h^-1 = (-1, 2 shift(h) + R u)
                    v = tuple((2 * a + r * b) % self.MOD for a, r, b in zip(h[1], h[0], u))
                    if v not in cl:
                        cl.add(v)
                        todo.append(v)
            inv_ -= cl
            classes.append(min(cl))
        return sorted(classes)


X = ((-1, -1, -1), (0, 0, 0))
folds = {
    "the box": Fold([X] + [((1, 1, 1), tuple(2 * int(i == j) for i in range(3))) for j in range(3)]),
    "one screw": Fold([X, ((-1, 1, -1), (0, 1, 1)), ((1, 1, 1), (2, 0, 0)), ((1, 1, 1), (0, 0, 2))]),
    "three ticks": Fold([X, ((1, -1, -1), (1, 1, 0)), ((-1, 1, -1), (0, 1, 1)), ((1, 1, 1), (2, 0, 0)), ((1, 1, 1), (0, 0, 2))]),
}
print("5. Signs, and phases of order four, on flat spaces folded about points")
add4 = lambda a, b: (a + b) % 4
count = {}
for nm, F in folds.items():
    signs = phases = quiet = 0
    evenly = like = True
    npts = None
    for vals in itertools.product(range(4), repeat=len(F.g)):
        lab = F.label(vals, add4, 0)
        if lab is None:
            continue
        pt = F.points(lab)
        npts = len(pt)
        at = [lab[((-1, -1, -1), u)] for u in pt]
        assert all(a in (0, 2) for a in at)
        phases += 1
        evenly = evenly and at.count(2) % 2 == 0
        like = like and len(set(at)) == 1
        if all(v in (0, 2) for v in vals):
            signs += 1
            quiet += (not any(at)) and any(vals)
    count[nm] = (npts, signs, quiet, evenly, like)
    print("   %-12s points %d; signs %d, of these heard by no point (and not nothing) %d; an even number of points is turned %s; all points alike %s" % (nm, npts, signs, quiet, evenly, like))
say("always an even number of points hears a sign or a phase", all(c[3] for c in count.values()))
say("two points are alike, four and eight need not be", count["three ticks"][4] and not count["one screw"][4] and not count["the box"][4])
say("a space with four points has a sign that nobody hears, the box has none", [count[k][2] for k in ("the box", "one screw", "three ticks")] == [0, 1, 3])

# units: 1, i, j, k and their opposites as (sign, name)
Q = {("1", x): (1, x) for x in "1ijk"} | {(x, "1"): (1, x) for x in "1ijk"} | {(x, x): (-1, "1") for x in "ijk"}
for a, b, c in ("ijk", "jki", "kij"):
    Q[a, b], Q[b, a] = (1, c), (-1, c)
qm = lambda a, b: (a[0] * b[0] * Q[a[1], b[1]][0], Q[a[1], b[1]][1])
F = folds["three ticks"]
seen = set()
units = [(s, x) for s in (1, -1) for x in "1ijk"]
for a, b, c, d in itertools.product(units, repeat=4):
    if a[1] == b[1] or "1" in (a[1], b[1]) or c[1] != "1" or d[1] != "1":
        continue
    for T in ((1, "1"), (-1, "1")):
        lab = F.label((T, a, b, c, d), qm, (1, "1"))
        if lab:
            seen.add(tuple(sorted(lab[((-1, -1, -1), u)][0] for u in F.points(lab))))
say("three ticks, two letters that follow the records as units: the turn takes both over at one point and none at the other", seen == {(-1, 1)}, str(seen))
print("ALL AS SAID" if ok else "SOMETHING IS NOT AS SAID")
sys.exit(0 if ok else 1)
