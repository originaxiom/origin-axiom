"""M55: B2095 asked hostilely. Own code; whole numbers modulo a prime.
python3 relays/sm3_bank/M55/two_of_five.py [--control]   (the control gives the second sort the hand of the first: exit 1)"""
import itertools, random, sys
from math import comb

CONTROL = "--control" in sys.argv[1:]
H2 = -1 if CONTROL else 1                       # the hand of what has an odd number of letters
P = 2 ** 31 - 1
rng = random.Random(55)
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


def pts(N, n=3):
    out = []
    for _ in range(n):
        x = [rng.randrange(1, P) for _ in range(N - 1)]
        out.append(x + [-sum(x) % P])
    return out


def norm(w):
    m = min(w)
    return tuple(v - m for v in w)


SUB = {N: [tuple((b >> i) & 1 for i in range(N)) for b in range(1 << N)] for N in range(1, 10)}


def z(S, m):                                   # the first m letters are turned
    return (-1) ** sum(S[:m])


def matter(N, m, what):
    """list of (hand, weight)"""
    out = []
    if what in ("places", "all"):
        for S in SUB[N]:
            k = sum(S)
            if k % 2 == 0 and z(S, m) == 1:
                out.append((-1, S))
            if k % 2 == 1 and z(S, m) == -1:
                out.append((H2, S))
        if what == "all":
            out = out * 3
    if what == "even half":
        for S in SUB[N]:
            if sum(S) % 2 == 0:
                out.append((-z(S, m), S))
    if what == "all":
        for S in SUB[N]:
            k = sum(S)
            for i in range(N):
                s = z(S, m) * (-1 if i < m else 1)
                w = tuple(v - (j == i) for j, v in enumerate(S))
                if k % 2 == 0 and s == 1:
                    out.append((1, w))
                if k % 2 == 1 and s == -1:
                    out.append((-1, w))
            if k < N:                           # the part with a divergence, letters' product S times (letter -> itself)
                if k % 2 == 1 and z(S, m) == 1:
                    out.append((0 - 1, S))      # taken away from hand +1
                if k % 2 == 0 and z(S, m) == -1:
                    out.append((1, S))          # taken away from hand -1
    return out


def sums(W, X, top):
    """power sums of degree 0 .. top at every point"""
    tab = {}
    for h, w in W:
        tab[w] = tab.get(w, 0) + h
    res = []
    for x in X:
        r = [0] * (top + 1)
        for w, h in tab.items():
            if h:
                q, p = sum(a * b for a, b in zip(w, x)) % P, h % P
                for d in range(top + 1):
                    r[d] = (r[d] + p) % P
                    p = p * q % P
        res.append(r)
    return res


TOP = 9                                        # D up to 16


def dims(s):
    return [D for D in range(2, 2 * TOP - 1, 2) if all(r[d] == 0 for r in s for d in range(D // 2 + 1, -1, -2))]


def handed(W, D):
    n = {}
    for h, w in W:
        c, cb = norm(w), norm([-v for v in w])
        if c != cb:
            s = h if (c > cb or D % 4 == 2) else -h
            n[max(c, cb)] = n.get(max(c, cb), 0) + s
    return any(n.values())


# ---- 1. the theorem, and three readings of matter
def rule(N, m):
    if (N - m) % 2 == 0:
        return "no end"
    if N % 2:
        return (N - 3) // 2 + max(0, m // 2 - 1)
    return (N - 2) // 2 + max(0, (m - 3) // 2)


X = {N: pts(N) for N in range(2, 10)}
tab, good = {}, True
for N in range(3, 10):
    for m in range(N + 1):
        for what in ("places", "even half") + (("all",) if N < 8 else ()):
            W = matter(N, m, what)
            d = dims(sums(W, X[N], TOP))
            tab[N, m, what] = (d, [D for D in d if handed(W, D)])
        d = tab[N, m, "places"][0]
        r = rule(N, m)
        good = good and (len(d) == 4 and (d == [2, 6, 10, 14] or d == [4, 8, 12, 16]) or len(d) > 4 if r == "no end" else len(d) == r)
say("the theorem, three to nine letters, every m, D to 16", good)


def one(what, hand, mine=False):
    out = []
    for (N, m, w), t in sorted(tab.items()):
        if w == what and len(t[hand]) == 1 and not (mine and m % 2):
            out.append((N, m, t[hand][0]))
    return out


print("  (letters, turned, the one number of dimensions)")
print("    as the page counts:                       %s" % one("places", 0))
print("    and something of one hand asked:          %s" % one("places", 1))
print("      of these, turns that are the force's own: %s" % one("places", 1, True))
print("    matter the even half, no hand asked:      %s" % one("even half", 0))
print("    all odd changes, the letters' as well:    %s (three to seven letters)" % one("all", 0))
say("the page's four cases", one("places", 0) == [(4, 1, 2), (4, 3, 2), (5, 0, 4), (5, 2, 4)])
say("with a hand asked, and a turn of the force's own: five with 0 or 2, and every even number with four turned, in two dimensions",
    one("places", 1, True) == [(4, 4, 2), (5, 0, 4), (5, 2, 4), (6, 4, 2), (8, 4, 2)])
say("even half: two of five leaves none, two of seven leaves four alone", tab[5, 2, "even half"][0] == [] and tab[7, 2, "even half"][0] == [4])
say("with the letters' own odd changes as matter too: of the force's own moves four of five and four of seven, and not two of five", one("all", 0, True) == [(5, 4, 4), (7, 4, 4)])
print("    five letters, all odd changes, by m: %s" % {m: tab[5, m, "all"][0] for m in range(6)})
print("    five letters, places, by m, no hand asked: %s" % {m: tab[5, m, "places"][0] for m in range(6)})

# ---- 2. something else along the history: letters with the signs (first point, second point)
def signs(S, t):
    """t = (turned at both, first alone, second alone)"""
    b, f, s = t
    a = S[:b], S[b:b + f], S[b + f:b + f + s]
    return (-1) ** (sum(a[0]) + sum(a[1])), (-1) ** (sum(a[0]) + sum(a[2]))


def two_points(N, t):
    whole, p1, p2, f1, f2 = [], [], [], [], []
    for S in SUB[N]:
        o = sum(S) % 2
        s = signs(S, t)
        hand, stands = (H2, -1) if o else (-1, 1)
        if s == (stands, stands):
            whole.append((hand, S))
        for s_, lst in ((s[0], p1), (s[1], p2)):
            if s_ == stands:
                lst.append((hand, S))
        if s != (-stands, -stands):            # every field that has an odd change in it, heavy ones too
            f1.append((hand * s[0] * stands, S))
            f2.append((hand * s[1] * stands, S))
    d = lambda W: dims(sums(W, X[N], TOP))
    return d(whole), sorted(set(d(p1)) & set(d(p2))), sorted(set(d(f1)) & set(d(f2)))


res = {}
for N in range(3, 9):
    for b in range(N + 1):
        for f in range(N - b + 1):
            for s in range(f, N - b - f + 1):
                if (b + f) % 2 == 0 and (b + s) % 2 == 0 and f + s:
                    res[N, b, f, s] = two_points(N, (b, f, s))
for i, nm in enumerate(("what stands on the whole", "what the turn leaves at each point by itself", "every field that has an odd change, heavy ones too, at each point")):
    print("  something else along, exactly one number, by %s: %s" % (nm, [(k, v[i][0]) for k, v in sorted(res.items()) if len(v[i]) == 1]))
g = [(k, v[0][0]) for k, v in sorted(res.items()) if len(v[0]) == 1]
say("on the whole: the page's table with five and seven letters", {k[0] for k, _ in g} == {5, 7} and ((7, 0, 0, 2), 4) in g and ((5, 3, 1, 1), 2) in g)
say("each point by itself, with every field that has an odd change in it: the same table; what is heavy adds nothing", [(k, v[2][0]) for k, v in sorted(res.items()) if len(v[2]) == 1] == g)
print("    (my expectation was otherwise: that seven letters fall when each point is asked. That holds only if the heavy fields are forgotten, the second line above)")

# is there a history that has such a field: two letters on which the records do not commute, a -> i s1, b -> i s2
QE, QI, QJ, QK = (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)


def qm(p, q):
    a, b, c, d = p
    e, f, g_, h = q
    return (a * e - b * f - c * g_ - d * h, a * f + b * e + c * h - d * g_, a * g_ - b * h + c * e + d * f, a * h + b * g_ - c * f + d * e)


def words(run):
    im = {"a": QI, "b": QJ}
    # evaluate the run on the pair: L: b -> b a, P: exchange
    for st in run:
        im = {"a": im["a"], "b": qm(im["b"], im["a"])} if st == "L" else {"a": im["b"], "b": im["a"]}
    return im


found = {}
for n in range(1, 9):
    for run in itertools.product("LP", repeat=n):
        if run.count("P") % 2 == 0 or min(run[i:] + run[:i] for i in range(n)) != run or (n > 1 and any(run[i] == run[(i + 1) % n] == "P" for i in range(n))):
            continue
        im = words(run)
        inv = lambda q: (q[0], -q[1], -q[2], -q[3])
        for A in [QE] + [q for q in itertools.product((-1, 0, 1), repeat=4) if q[0] == 0 and sum(v * v for v in q) in (1, 2)]:
            nn = sum(v * v for v in A)
            if all(tuple(v // nn for v in qm(qm(A, r), inv(A))) == im[k] and all(v % nn == 0 for v in qm(qm(A, r), inv(A))) for k, r in (("a", QI), ("b", QJ))):
                kind = "turn does nothing at one point, both letters at the other" if A == QE else "one letter at each point"
                found.setdefault(kind, []).append("".join(run))
for k, v in found.items():
    print("  histories with two letters on which the records do not commute, %s: %s" % (k, ", ".join(sorted(set(v), key=lambda t: (len(t), t))[:5])))

# ---- 3. what is left: the even changes, and their couplings (letters 0, 1 weak and turned; 2, 3, 4 coloured)
T5 = lambda S: (-1) ** (S[0] + S[1])


def peel(W):
    """pieces under SU(3) x SU(2) and the charge: (colour (p, q), weak dimension, 6 Y)"""
    c = {}
    for w in W:
        k = (w[2] - w[3], w[3] - w[4], w[0] - w[1], -2 * (w[2] + w[3] + w[4]) + 3 * (w[0] + w[1]))
        c[k] = c.get(k, 0) + 1
    for r in ((2, -1, 0, 0), (-1, 2, 0, 0), (1, 1, 0, 0), (0, 0, 2, 0)):
        n = {}
        for k, v in c.items():
            n[k] = n.get(k, 0) + v
            q = tuple(a - b for a, b in zip(k, r))
            n[q] = n.get(q, 0) - v
        c = {k: v for k, v in n.items() if v}
    return [((a, b), j + 1, y) for (a, b, j, y), v in sorted(c.items()) if min(a, b, j) >= 0 for _ in range(v)]


dim3 = lambda q: (q[0] + 1) * (q[1] + 1) * (q[0] + q[1] + 2) // 2
sect = {}
for S in SUB[5]:
    k = sum(S)
    for p, kind in ((1, 1), (2, -1)):                               # places
        if T5(S) == kind and (p + k) % 2 == 0:
            sect.setdefault(("places", p, k), []).append(S)
    for p, kind in ((0, 1), (3, -1)):
        if (p + k) % 2 == 1:
            for i in range(5):
                if T5(S) * (-1 if i < 2 else 1) == kind:
                    sect.setdefault(("letters", p, k), []).append(tuple(v - (j == i) for j, v in enumerate(S)))
for S in SUB[5]:                                                    # take the traces away
    for p, kind in ((0, 1), (3, -1)):
        if sum(S) < 5 and (p + sum(S) + 1) % 2 == 1 and T5(S) == kind:
            sect["letters", p, sum(S) + 1].remove(S)
sect = {k: v for k, v in sect.items() if v}
print("  the ordinary changes, two of five turned:")
total, pieces = 0, []
for key in sorted(sect):
    t = 3 if key[0] == "places" else 1
    pc = peel(sect[key])
    assert sum(dim3(q[0]) * q[1] for q in pc) == len(sect[key])
    total += t * len(sect[key])
    pieces += [(q, t, key) for q in pc]
    print("    %-7s degree %d, to %d letters, %d times: %s" % (key[0], key[1], key[2], t, "  ".join("(%d%s, %d) Y=%d/6" % (dim3(q[0]), "b" if q[0][1] > q[0][0] else "", q[1], q[2]) for q in pc)))
like = sum(dim3(q[0]) * q[1] for q, t, key in pieces if key == ("letters", 0, 1))
say("112 in all; 12 of them are like the force and are scalars too by B2088's and B2094's count, so 112 scalars and not 100", total == 112 and like == 12)
doub = [(t, key) for q, t, key in pieces if q[0] == (0, 0) and q[1] == 2 and abs(q[2]) == 3]
say("doublets that can give mass: five", sum(t for t, _ in doub) == 5, str(doub))

FAM = {"Q": ((1, 0), 2, 1), "u": ((0, 1), 1, -4), "d": ((0, 1), 1, 2), "L": ((0, 0), 2, -3), "e": ((0, 0), 1, 6), "n": ((0, 0), 1, 0)}
BAR = {"Q": 1, "u": -1, "d": -1, "L": 0, "e": 0, "n": 0}


def couples(q, f, g):
    """does scalar q with the matter f, g make something that the Standard Model's force leaves alone (small pieces only)"""
    (a, wa, ya), (b, wb, yb), (c, wc, yc) = q, FAM[f], FAM[g]
    if ya + yb + yc:
        return False
    if not (abs(wb - wc) + 1 <= wa <= wb + wc - 1 and (wa + wb + wc) % 2 == 1):
        return False
    prod = {((1, 0), (1, 0)): [(2, 0), (0, 1)], ((0, 1), (0, 1)): [(0, 2), (1, 0)], ((1, 0), (0, 1)): [(1, 1), (0, 0)], ((0, 1), (1, 0)): [(1, 1), (0, 0)]}
    l = prod.get((b, c)) or [tuple(x + y for x, y in zip(b, c))]
    return (a[1], a[0]) in l


danger = {}
for q, t, key in pieces:
    if q[0][0] - q[0][1] and (q[0][0] - q[0][1]) % 3:
        opp = ((q[0][1], q[0][0]), q[1], -q[2])
        ch = {}
        for f, g_ in itertools.combinations_with_replacement(FAM, 2):
            if couples(q, f, g_):
                ch.setdefault(BAR[f] + BAR[g_], []).append(f + g_)
            if couples(opp, f, g_):
                ch.setdefault(-BAR[f] - BAR[g_], []).append(f + g_ + "*")
        kind = "none" if len(ch) < 2 else ("needs the neutral state" if len([1 for v in ch.values() if any("n" not in x for x in v)]) < 2 else "yes")
        danger.setdefault(kind, []).append((q, t, key, ch))
print("  coloured scalars through which three quarks can go:")
for kind in ("yes", "needs the neutral state"):
    for q, t, key, ch in danger.get(kind, []):
        print("    %-24s (%d%s, %d) Y=%d/6, %d times, %s: %s" % (kind, dim3(q[0]), "b" if q[0][1] > q[0][0] else "", q[1], q[2], t, key, "; ".join(",".join(v) for v in ch.values())))
say("without the neutral state just three triples, each with the charge of a doublet's partner", [(t, abs(q[2])) for q, t, _, _ in danger["yes"]] == [(3, 2)])
# the twelve forces that are gone: from what stands as matter to what stands as matter?
st = {S for S in SUB[5] if (sum(S) % 2 == 0) == (T5(S) == 1)}
hit = 0
for S in st:
    for i in range(5):
        for j in range(5):
            if (i < 2) != (j < 2) and S[j] and not S[i]:
                R = tuple(1 if t == i else 0 if t == j else v for t, v in enumerate(S))
                hit += R in st
say("the twelve forces that are gone lead from no light matter to light matter", hit == 0 and len(st) == 16)

# ---- 4. one direction, folded: forms on it times its direction times letters; the fold takes the direction over
same = True
for N in range(3, 8):
    for m in range(N + 1):
        W = []
        for S in SUB[N]:
            for p in (0, 1):
                if (-1) ** p * -1 * z(S, m) == 1 and (p + sum(S)) % 2 == 1:
                    W.append(((-1) ** p if not CONTROL else -1, S))
        same = same and sorted(W) == sorted(matter(N, m, "places"))
say("one folded direction has the very same matter as one direction of a history, for every number of letters and of turned ones", same, "so the same theorem, one family")
sys.exit(0 if ok else 1)
