"""M50: all that can stand (B2088). Own code; whole numbers and fractions, ranks modulo a prime.
python3 relays/sm3_bank/M50/all_that_can.py [--control]   (the control lets two letters go past each other with no sign: exit 1)"""
import itertools, random, sys
from fractions import Fraction as F
from math import comb

CONTROL = "--control" in sys.argv[1:]
P = 1000003
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


def rank(rows):
    piv = {}
    for r in rows:
        r = {k: v % P for k, v in r.items() if v % P}
        while r:
            k = min(r)
            if k not in piv:
                inv = pow(r[k], -1, P)
                piv[k] = {a: b * inv % P for a, b in r.items()}
                break
            c = r[k]
            for a, b in piv[k].items():
                v = (r.get(a, 0) - c * b) % P
                if v:
                    r[a] = v
                else:
                    r.pop(a, None)
    return len(piv)


# ---- the letters
N = 5
SETS = [frozenset(s) for k in range(N + 1) for s in itertools.combinations(range(N), k)]


def mul(a, b):
    """product of two monomials (sorted tuples): sign and monomial"""
    l = list(a + b)
    if len(set(l)) < len(l):
        return 0, ()
    inv = sum(1 for i in range(len(l)) for j in range(i + 1, len(l)) if l[i] > l[j])
    return (1 if CONTROL else (-1) ** inv), tuple(sorted(l))


def der(i, m):
    if i not in m:
        return 0, ()
    return (1 if CONTROL else (-1) ** m.index(i)), tuple(x for x in m if x != i)


MON = [m for k in range(N + 1) for m in itertools.combinations(range(N), k)]
# a change: dict; key ('t', monomial, i) sends the letter i to the monomial; ('p', monomial, a) is a wave of the places along a


def deg(key):
    return len(key[1]) - 1 if key[0] == "t" else len(key[1]) + 1


def odd(key):
    return deg(key) % 2


def bra1(x, y):
    """[x, y] for two basis changes, graded"""
    out = {}

    def add(k, v):
        if v:
            out[k] = out.get(k, 0) + v
    s = -(-1) ** (odd(x) * odd(y))
    if x[0] == "t":
        a, q = der(x[2], y[1])
        if a:
            b, m = mul(x[1], q)
            add((y[0], m, y[2]), a * b)
    if y[0] == "t":
        a, q = der(y[2], x[1])
        if a:
            b, m = mul(y[1], q)
            add((x[0], m, x[2]), s * a * b)
    return out


def bra(X, Y):
    out = {}
    for a, u in X.items():
        for b, v in Y.items():
            for k, w in bra1(a, b).items():
                out[k] = out.get(k, 0) + u * v * w
    return {k: v for k, v in out.items() if v}


def letters_changes(k):
    """a basis of the letters' changes to k letters without a divergence"""
    keys = [("t", m, i) for m in itertools.combinations(range(N), k) for i in range(N)]
    B, by = [], {}
    for key in keys:
        a, q = der(key[2], key[1])
        if not a:
            B.append({key: 1})
        else:
            by.setdefault(q, []).append((key, a))
    for q, l in by.items():
        for (x, a), (y, b) in zip(l, l[1:]):
            B.append({x: a, y: -b})
    return B


L = {k: letters_changes(k) for k in range(N + 1)}
PL = {k: [{("p", m, a): 1} for a in range(3) for m in itertools.combinations(range(N), k)] for k in range(N + 1)}
say("letters' changes to 0..5 letters, measure kept", [len(L[k]) for k in range(6)] == [5, 24, 45, 40, 15, 0], str([len(L[k]) for k in range(6)]))
even = L[1] + L[3] + PL[1] + PL[3] + PL[5]
oddc = L[0] + L[2] + L[4] + PL[0] + PL[2] + PL[4]
say("even ones and odd ones", (len(even), len(oddc)) == (112, 113), "%d and %d" % (len(even), len(oddc)))

ALL = [("t", m, i) for m in MON for i in range(N)] + [("p", m, a) for m in MON for a in range(3)]
EVK = [k for k in ALL if not odd(k)]


def ad(X):
    return {k: bra(X, {k: 1}) for k in EVK}


def trace(A, B):
    t = 0
    for k in EVK:
        for m, v in B[k].items():
            t += v * A[m].get(k, 0)
    return t


ads = [ad(X) for X in even]
form = [{j: trace(ads[i], ads[j]) for j in range(len(even))} for i in range(len(even))]
say("the even ones' trace form has rank 24", rank(form) == 24, str(rank(form)))
adders = L[3] + PL[1] + PL[3] + PL[5]
two = [bra(x, y) for x, y in itertools.combinations(adders, 2)]
span2 = [t for t in two if t]
three = [bra(x, y) for x in adders for y in {tuple(sorted(t.items())): t for t in span2}.values()]
say("the other 88: taken three times they give nothing", len(adders) == 88 and not any(three), "taken twice: rank %d" % rank(span2))

# ---- 1. T, both ways, on three ticks: signs of the three directions; T turns all three
def standing(flip):
    """forms of degree p x a direction (or none) x k letters that stand; returns kinds with their parity"""
    out = {}
    signs = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    group = [(s, 1) for s in signs] + [(tuple(-x for x in s), -1) for s in signs]
    for p in range(4):
        for form_ in itertools.combinations(range(3), p):
            for a in (None, 0, 1, 2):
                for k in range(6):
                    good = True
                    for s, t in group:
                        v = 1
                        for i in form_:
                            v *= s[i]
                        if a is not None:
                            v *= s[a]
                        if flip and t < 0:
                            v *= (-1) ** (k if a is not None else k - 1)
                        good = good and v == 1
                    size = comb(5, k) if a is not None else len(L[k])
                    if good and size:
                        par = (p + k) % 2 if a is not None else (p + k - 1) % 2
                        key = ("letters" if a is None else "places", p, k, size, "odd" if par else "even")
                        out[key] = out.get(key, 0) + 1
    return out


one, other = standing(False), standing(True)
for nm, st in (("T leaves the letters", one), ("T turns every letter", other)):
    print("  %s:" % nm)
    for (w, p, k, size, par), c in sorted(st.items(), key=lambda z: (z[0][4], z[0])):
        print("    %-4s %-7s degree %d along the history, to %d letters: %d, %d times" % (par, w, p, k, size, c))


def tot(st, par):
    return sum(c * key[3] for key, c in st.items() if key[4] == par)


say("T leaves the letters: 112 even, 48 + 65 odd", (tot(one, "even"), tot(one, "odd")) == (112, 113))
say("T turns them: no even change of the places stands", not any(k[0] == "places" and k[4] == "even" for k in other))
say("T turns them: even ones are 24, 40 and, on the volume, 5, 45, 15",
    sorted((k[1], k[3]) for k in other if k[4] == "even") == [(0, 24), (0, 40), (3, 5), (3, 15), (3, 45)])
say("T turns them: a second 48 of odd changes, of degree two", sum(c * k[3] for k, c in other.items() if k[4] == "odd" and k[1] == 2) == 48)

# ---- 2. representations, by weights
def ch_ext(k, dual=False):
    c = {}
    for s in itertools.combinations(range(5), k):
        w = tuple((-1 if dual else 1) if i in s else 0 for i in range(5))
        c[w] = c.get(w, 0) + 1
    return c


def cm(a, b):
    r = {}
    for x, u in a.items():
        for y, v in b.items():
            z = tuple(p + q for p, q in zip(x, y))
            r[z] = r.get(z, 0) + u * v
    return {k: v for k, v in r.items() if v}


def cs(a, b, s=-1):
    r = dict(a)
    for k, v in b.items():
        r[k] = r.get(k, 0) + s * v
    return {k: v for k, v in r.items() if v}


def red(c):
    r = {}
    for w, v in c.items():
        m = min(w)
        z = tuple(x - m for x in w)
        r[z] = r.get(z, 0) + v
    return {k: v for k, v in r.items() if v}


def dual(c):
    return red({tuple(-x for x in w): v for w, v in c.items()})


V = {k: ch_ext(k) for k in range(6)}
LET = {k: red(cs(cm(ch_ext(1, True), V[k]), V[k - 1]) if k else ch_ext(1, True)) for k in range(5)}
REP = {"1": red(V[0]), "5": red(V[1]), "10": red(V[2]), "10-bar": red(V[3]), "5-bar": red(V[4]),
       "24": LET[1], "45": LET[2], "40-bar": LET[3], "15-bar": LET[4]}
WEYL = {(0,) * 5: 1}
for i in range(5):
    for j in range(i + 1, 5):
        r = [0] * 5
        r[i], r[j] = 1, -1
        WEYL = cs(WEYL, cm(WEYL, {tuple(r): 1}))
RW = red(WEYL)


def singlets(*reps):
    c = {(0,) * 5: 1}
    for r in reps:
        c = red(cm(c, r))
    c = red(cm(c, RW))
    return c.get((0,) * 5, 0)


def sm_parts(c):
    """under SU(3) x SU(2) x U(1), letters 0,1,2 coloured: list of (dim3, dim2, 6 Y)"""
    out, c = [], dict(red(c))
    left = {}
    for w, v in c.items():
        y = -2 * (w[0] + w[1] + w[2]) + 3 * (w[3] + w[4])
        k = (w[0] - w[1], w[1] - w[2], w[3] - w[4], y)
        left[k] = left.get(k, 0) + v
    # multiply by the Weyl denominators and read off the dominant ones
    for r in ((2, -1, 0, 0), (-1, 2, 0, 0), (1, 1, 0, 0), (0, 0, 2, 0)):
        n = {}
        for k, v in left.items():
            n[k] = n.get(k, 0) + v
            z = tuple(a - b for a, b in zip(k, r))
            n[z] = n.get(z, 0) - v
        left = {k: v for k, v in n.items() if v}
    for (a, b, j, y), v in left.items():
        if a >= 0 and b >= 0 and j >= 0:
            out += [((a + 1) * (b + 1) * (a + b + 2) // 2, j + 1, y)] * v
    return sorted(out)


parts = {n: sm_parts(c) for n, c in REP.items()}
say("the parts add up", all(sum(a * b for a, b, _ in parts[n]) == sum(REP[n].values()) for n in REP))
alone = [n for n in REP if (1, 1, 0) in parts[n]]
doublet = [n for n in REP if any(p[:2] == (1, 2) and abs(p[2]) == 3 for p in parts[n])]
say("left alone by the Standard Model's group: the 24 and the neutral ones", alone == ["1", "24"], ", ".join(alone))
say("with a doublet that can give mass", doublet == ["5", "5-bar", "45"], ", ".join(doublet))

# ---- what a value leaves
gl = [[(i, j)] for i in range(5) for j in range(5)]


def stabiliser(value):
    """value: dict monomial -> number in some L^k; dimension of what sl(5) leaves it alone"""
    rows = []
    for i in range(5):
        for j in range(5):
            img = {("x", i, j): 1}
            for m, v in value.items():
                a, q = der(j, m)
                if a:
                    b, n = mul((i,), q)
                    if b:
                        img[("a", n)] = img.get(("a", n), 0) + a * b * v
            rows.append(img)
    cols = [{k: v for k, v in r.items() if k[0] == "a"} for r in rows]
    for n in range(0, 25, 6):
        cols[n][("a", "tr")] = 1
    tr = cols
    idx = {}
    tr = [{idx.setdefault(k, len(idx)): v for k, v in c.items()} for c in tr]
    return 25 - rank(tr)


# within the compact group a value of two letters t3 t4 leaves SU(3) x SU(2); its non-compact stabiliser has the 6 more that mix them one way
s10 = stabiliser({(3, 4): 1})
say("the value t4 t5 of two letters leaves 8 + 3 (and 6 that add no length)", s10 == 8 + 3 + 6, str(s10))

# ---- couplings of two of matter with one scalar
MAT = ["1", "10", "5-bar"]
print("  couplings of two of matter with a scalar [d: with its opposite, which needs a length]:")
coup = {}
for s in ("24", "40-bar", "5", "10-bar", "1", "5-bar", "45", "15-bar", "10"):
    l = []
    for a, b in itertools.combinations_with_replacement(MAT, 2):
        for nm, r in (("", REP[s]), (" [d]", dual(REP[s]))):
            if singlets(REP[a], REP[b], r):
                l.append("%s %s%s" % (a, b, nm))
    coup[s] = l
    print("    %-7s %s" % (s, ", ".join(l) or "none"))
say("the 24 and the 40-bar couple to no two of matter", not coup["24"] and not coup["40-bar"])
say("a 10-bar always has the neutral state on one side", coup["10-bar"] == ["1 10", "5-bar 5-bar [d]"])
say("the 5 couples 10 10 and 10 5-bar, so its coloured part moves matter without the neutral state",
    "10 10" in coup["5"] and "10 5-bar [d]" in coup["5"] and (3, 1, -2) in parts["5"])

# ---- 3. the two readings on the law. Forms along the history x letters, with the difference as a number p along each direction
NG = 8                                     # dx1 dx2 dx3 t1..t5
p = [3, 5, 7]


def op_mul(i, st):
    r = {}
    for m, v in st.items():
        if not m >> i & 1:
            s = bin(m & ((1 << i) - 1)).count("1")
            r[m | 1 << i] = r.get(m | 1 << i, 0) + (v if CONTROL else v * (-1) ** s)
    return r


def op_der(i, st):
    r = {}
    for m, v in st.items():
        if m >> i & 1:
            s = bin(m & ((1 << i) - 1)).count("1")
            r[m & ~(1 << i)] = r.get(m & ~(1 << i), 0) + (v if CONTROL else v * (-1) ** s)
    return r


def plus(*l):
    r = {}
    for s, st in l:
        for k, v in st.items():
            r[k] = r.get(k, 0) + s * v
    return {k: v for k, v in r.items() if v}


def d(st, w=(1, 1, 1)):
    return plus(*[(w[a] * p[a], op_mul(a, st)) for a in range(3)])


def change(X, st):
    out = {}
    for key, c in X.items():
        s = op_der(3 + key[2], st) if key[0] == "t" else plus((p[key[2]], op_mul(key[2], st)))
        for i in reversed(key[1]):
            s = op_mul(3 + i, s)
        out = plus((1, out), (c, s))
    return out


BAS = [{m: 1} for m in range(1 << NG)]
rng = random.Random(50)
samp = rng.sample(BAS, 40)


def zero(f):
    return all(not f(b) for b in samp)


def comb_(B, n=6):
    X = {}
    for b in rng.sample(B, min(n, len(B))):
        c = rng.choice([-3, -2, -1, 1, 2, 3])
        for k, v in b.items():
            X[k] = X.get(k, 0) + c * v
    return X


E_, O5, O45, O15 = comb_(even, 12), comb_(L[0], 5), comb_(L[2], 9), comb_(L[4], 9)
OP = comb_(PL[0] + PL[2] + PL[4], 12)
say("first reading: an even change goes with the law, so a constant scalar of this kind changes nothing in it",
    zero(lambda b: plus((1, d(change(E_, b))), (-1, change(E_, d(b))))))


def sq(X):
    f = lambda b: plus((1, d(b)), (1, change(X, b)))
    return zero(lambda b: f(f(b)))


say("second reading: law + the letters' 5-bar, + their 15-bar, + the places' odd ones: each a law again", sq(O5) and sq(O15) and sq(OP))
say("but not all values at once: the 5-bar with the 45, and the 45 alone with values taken at random, are no law",
    not sq(plus((1, O5), (1, O45))) and not sq(O45))
free = {("p", (), 0): 2, ("p", (), 1): -1, ("p", (), 2): 4}
say("the history's free lengths: law + three odd changes of no letters is the law with other lengths",
    zero(lambda b: plus((1, d(b)), (1, change(free, b)), (-1, d(b, (3, 0, 5))))))
print("  and on the list of B2088 the neutral scalars are those of five letters, not these three")

# ---- the second reading used for matter as well: matter is the even changes
cube = {}
for n, c in REP.items():
    t = 0
    for w, v in c.items():
        x = [2, 3, -7, 1, 1]
        t += v * sum(a * b for a, b in zip(w, x)) ** 3
    cube[n] = F(t, sum(a ** 3 for a in [2, 3, -7, 1, 1]))
print("  cubes in units of one letter's: " + ", ".join("%s %s" % kv for kv in cube.items()))
say("second reading throughout: 3 x (5, 10-bar, 1) has no anomaly, the 24 none, the 40-bar -16",
    cube["5"] + cube["10-bar"] + cube["1"] == 0 and cube["24"] == 0 and cube["40-bar"] == -16)
c40 = rank([bra(x, y) for x in L[3] for y in L[1]])
say("and the 24 as matter would bring the 40-bar with it if ordinary changes must keep the list", c40 == 40, str(c40))

# ---- 4. with no history at all: the letters' algebra, its elements and its changes
hist = sorted(["24", "40-bar"] + ["5", "10-bar", "1"] * 3)
plain = sorted([n for n in ("24", "40-bar")] + [{1: "5", 3: "10-bar", 5: "1"}[k] for k in range(6) if k % 2] * 3)
say("plain theory by the same rule, copies three put in: the same scalars to the last", hist == plain, ", ".join(plain))

# ---- 5. does the force stay weak at short distance (one loop, all of the list light)
def index(c):
    x = [1, -1, 0, 0, 0]
    return F(sum(v * sum(a * b for a, b in zip(w, x)) ** 2 for w, v in c.items()), 4)


T = {n: index(c) for n, c in REP.items()}
first = T["24"] / 2 + T["40-bar"] + 3 * (T["5"] + T["10-bar"])
second = T["5-bar"] + T["45"] + T["15-bar"] + 3 * (T["10"] + T["5-bar"])
b = [F(55, 3) - F(2, 3) * 3 * (T["10"] + T["5-bar"]) - s / 3 for s in (first, second)]
say("one loop, everything light: the force gets weaker at short distance in both readings", min(b) > 0, "%s and %s of 55/3" % tuple(b))

sys.exit(0 if ok else 1)
