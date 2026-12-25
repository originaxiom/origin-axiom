"""M44: the changes of the forms, their law, and the two flat histories. Exact (sympy, whole numbers).
python3 relays/sm3_bank/M44/changes.py [--control]   (the control leaves the lengths out of the four-direction rule: exit 1)"""
import itertools, random, sys
import sympy as sp

CONTROL = "--control" in sys.argv[1:]
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


# ---- 1. forms on three places (0,1,2 = dx_i) with two more odd letters (3,4 = matter's index); whole-number polynomials
def add(a, b, s=1):
    r = dict(a)
    for k, v in b.items():
        r[k] = r.get(k, 0) + s * v
    return {k: v for k, v in r.items() if v}


def mul(a, b):
    r = {}
    for (e, i), v in a.items():
        for (f, j), w in b.items():
            if set(i) & set(j):
                continue
            l = list(i + j)
            inv = sum(1 for p in range(len(l)) for q in range(p + 1, len(l)) if l[p] > l[q])
            k = (tuple(x + y for x, y in zip(e, f)), tuple(sorted(l)))
            r[k] = r.get(k, 0) + v * w * (-1) ** inv
    return {k: v for k, v in r.items() if v}


ONE = (0, 0, 0)


def lower(e, i):
    return tuple(n - (k == i) for k, n in enumerate(e))


def d(a):
    r = {}
    for (e, o), v in a.items():
        for i in range(3):
            if e[i]:
                r = add(r, mul({(ONE, (i,)): 1}, {(lower(e, i), o): v * e[i]}))
    return r


def partner(a):
    """the partner of d for equal flat lengths: minus the sum of (take dx_i out)(d/dx_i)"""
    r = {}
    for (e, o), v in a.items():
        for i in range(3):
            if e[i] and i in o:
                p = o.index(i)
                r = add(r, {(lower(e, i), o[:p] + o[p + 1:]): -v * e[i] * (-1) ** p})
    return r


def derive(D, par, a):
    """D = images of x_0..x_2 and of the five odd letters; par its parity; the product rule"""
    r = {}
    for (e, o), v in a.items():
        for i in range(3):
            if e[i]:
                r = add(r, mul(mul({(lower(e, i), ()): v * e[i]}, D[0][i]), {(ONE, o): 1}))
        for p, l in enumerate(o):
            t = mul(mul({(e, o[:p]): v * (-1) ** (par * p)}, D[1][l]), {(ONE, o[p + 1:]): 1})
            r = add(r, t)
    return r


rng = random.Random(44)


def rnd(parity, letters, deg=2, terms=4):
    r = {}
    for _ in range(terms):
        size = rng.choice([s for s in range(len(letters) + 1) if s % 2 == parity])
        o = tuple(sorted(rng.sample(letters, size)))
        e = [0, 0, 0]
        for _ in range(rng.randint(0, deg)):
            e[rng.randrange(3)] += 1
        r = add(r, {(tuple(e), o): rng.choice([-3, -2, -1, 1, 2, 3])})
    return r


def bracket(D, par, law, a):
    return add(derive(D, par, law(a)), law(derive(D, par, a)), -(-1) ** par)


def scale(a, s):
    return {k: v * s for k, v in a.items()}


def change(K, par, index=None):
    """the change with places -> K, made to leave d standing; index = images of the two index letters"""
    return (K, [scale(d(k), (-1) ** par) for k in K] + (index or [{}, {}]))


def inner(K):
    """i_K: places -> 0, dx_i -> K_i"""
    return ([{}] * 3, list(K) + [{}, {}])


tests = [rnd(rng.randint(0, 1), [0, 1, 2, 3, 4], 3) for _ in range(12)]
good = made = True
bent = other = 0
for trial in range(12):
    par = trial % 2
    K = [rnd(par, [0, 1, 2]) for _ in range(3)]
    D = change(K, par)
    good &= all(not bracket(D, par, d, a) for a in tests)
    # each such change is d of something: [i_K, d] = +- L_K
    made &= all(not add(add(derive(inner(K), 1 - par, d(a)), d(derive(inner(K), 1 - par, a)), -(-1) ** (1 - par)),
                        derive(D, par, a), -1) for a in tests)
    E = (K, [rnd(1 - par, [0, 1, 2]) for _ in range(3)] + [{}, {}])      # the dx_i sent anywhere else
    bent += any(bracket(E, par, d, a) for a in tests)
    # with the partner: even a change that is the same everywhere
    C = change([{(ONE, (0,)): 1}, {(ONE, (1,)): trial + 2}, {(ONE, (2,)): 5}], 1)
    other += any(bracket(C, 1, partner, a) for a in tests)
say("forms with one direction leave d standing", good, "12 changes on 12 forms")
say("sent anywhere else, dx_i spoils it", bent == 12)
say("each of them is d of something, [i_K, d]", made)
say("none of the constant ones leaves the partner of d standing", other == 12)

g = h = True
spoil = 0
for trial in range(12):
    par = trial % 2
    K = [rnd(par, [0, 1, 2, 3, 4]) for _ in range(3)]                    # K with values in matter's algebra
    g &= all(not bracket(change(K, par), par, d, a) for a in tests)
    closed = [d(rnd(par, [0, 1, 2, 3, 4], 3)) for _ in range(2)]         # changes of the index: closed images
    h &= all(not bracket(change([{}] * 3, 1 - par, closed), 1 - par, d, a) for a in tests)
    free = [mul({((1, 1, 0), ()): 1}, rnd(par, [2, 3, 4], 0)) for _ in range(2)]
    if any(d(f) for f in free):
        spoil += any(bracket(change([{}] * 3, par, free), par, d, a) for a in tests)
    else:
        spoil += 1
say("with values in matter's algebra they leave d standing too, and carry a charge", g)
say("so do changes of the index itself, if closed", h and spoil == 12)

# ---- 2. the law done twice: curved space, three directions and four
x, y, z = X = sp.symbols("x y z", positive=True)
zero = sp.zeros


def twice(A):
    """A = [A_x, A_y, A_z]; returns the list of the coefficients of dA + A A"""
    return [sp.simplify(sp.diff(A[j], X[i]) - sp.diff(A[i], X[j]) + A[i] * A[j] - A[j] * A[i])
            for i, j in ((0, 1), (0, 2), (1, 2))]


w = [zero(3, 3) for _ in range(3)]
for a in (0, 1):
    w[a][a, 2], w[a][2, a] = -1 / z, 1 / z
torsion = [sp.simplify(sp.diff(sp.eye(3)[:, j] / z, X[i]) - sp.diff(sp.eye(3)[:, i] / z, X[j])
                       + w[i] * sp.eye(3)[:, j] / z - w[j] * sp.eye(3)[:, i] / z) for i, j in ((0, 1), (0, 2), (1, 2))]
say("hyperbolic space: the rule used is the lengths' own", all(t == zero(3, 1) for t in torsion))
say("three directions: done twice it is not nothing", any(c != zero(3, 3) for c in twice(w)))
four = []
for i in range(3):
    m = zero(4, 4)
    m[:3, :3] = w[i]
    if not CONTROL:
        m[i, 3] = m[3, i] = 1 / z
    four.append(m)
say("four directions, those of space-time: done twice it is nothing", all(c == zero(4, 4) for c in twice(four)))

# ---- 3. the two flat histories: translations, and the waves that the turns keep
A, B = sp.diag(1, -1, -1), sp.diag(-1, 1, -1)
ring = sp.Matrix([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
wave = {"x": "yxxyx", "y": "xyx"}      # three ticks
tick = {"x": "yx", "y": "x"}           # one tick
again = {k: "".join(tick[c] for c in "".join(tick[c] for c in tick[k])) for k in tick}
say("the tick three times over", again == wave)


def compose(p, q):
    return (p[0] * q[0], sp.expand(p[0] * q[1] + p[1]))


def flat(run, T, turns):
    s = sp.symbols("a0:3 b0:3")
    g = {"x": (turns[0], sp.Matrix(s[:3])), "y": (turns[1], sp.Matrix(s[3:]))}
    eq, lin = [], True
    for k in "xy":
        v = (sp.eye(3), zero(3, 1))
        for c in run[k]:
            v = compose(v, g[c])
        left = (T * g[k][0] * T.inv(), T * g[k][1])
        lin &= left[0] == v[0]
        eq += list(left[1] - v[1])
    M = sp.Matrix([[sp.diff(e, u) for u in s] for e in eq])
    group = {tuple(sp.eye(3))}
    new = list(group)
    while new:
        fresh = []
        for m in new:
            for t in (T, turns[0], turns[1]):
                n = tuple(sp.Matrix(3, 3, m) * t)
                if n not in group:
                    group.add(n)
                    fresh.append(n)
        new = fresh
    keep = []
    for k in range(4):
        tot = 0
        for m in group:
            m = sp.Matrix(3, 3, m)
            minors = sum(m.extract(list(c), list(c)).det() for c in itertools.combinations(range(3), k)) if k else 1
            tot += minors * m.trace()
        keep.append(sp.Rational(tot, len(group)))
    return lin, 6 - M.rank(), len(group), keep


def search(run, T):
    signs = [A, B, A * B]
    return [flat(run, T, (p, q)) for p, q in itertools.permutations(signs, 2) if flat(run, T, (p, q))[0]]


three = search(wave, -sp.eye(3))
one = search(tick, -ring) + search(tick, -ring.T)
say("three ticks, no axis: free translations 3, waves by degree 0, 3, 0, 0",
    three and all(t[1:] == (3, 8, [0, 3, 0, 0]) for t in three), "turns: 8")
say("the tick, axis of order three: free translations 1, waves by degree 0, 1, 0, 0",
    one and all(t[1:] == (1, 24, [0, 1, 0, 0]) for t in one), "turns: 24; T done twice is a third of a turn: %s"
    % ((-ring) ** 2 != sp.eye(3) and (-ring) ** 6 == sp.eye(3)))
sys.exit(0 if ok else 1)
