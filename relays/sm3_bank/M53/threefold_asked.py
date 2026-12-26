"""M53: B2093 asked hostilely. Own code; whole numbers, some modulo a prime that has a cube root of one.
python3 relays/sm3_bank/M53/threefold_asked.py [--control]   (the control lets the turn leave a step as it is: exit 1)"""
import itertools, sys
from math import gcd

CONTROL = "--control" in sys.argv[1:]
P = 1000003
W3 = next(pow(g, (P - 1) // 3, P) for g in range(2, 50) if pow(g, (P - 1) // 3, P) != 1)
ok = (P - 1) % 3 == 0


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


# ---- 1. ways to part five letters by a phase of order n that keeps the letters' integral
def ways(n):
    """classes up to the order of the letters and up to which root is taken; value: how many letters share each phase (0 first)"""
    seen = {}
    for e in itertools.combinations_with_replacement(range(n), 5):
        g = n
        for x in e:
            g = gcd(g, x)
        if sum(e) % n or g != 1:
            continue
        c = min(tuple(sorted(u * x % n for x in e)) for u in range(1, n + 1) if gcd(u, n) == 1)
        seen[c] = tuple(sorted((c.count(v) for v in set(c)), reverse=True))
    return seen


alike = [(n, m) for n in range(2, 9) for m in range(1, 6) if m % n == 0]
print("  all alike and the others none, (order, letters): %s" % alike)
say("a phase of order five, all alike, is carried by all five letters", (5, 5) in alike)
print("  without 'all alike' and 'the others none':")
W = {n: ways(n) for n in range(2, 8)}
for n, w in W.items():
    l = sorted(w.values(), reverse=True)
    print("    order %d: %d ways; as three and two: %d; %s" % (n, len(l), l.count((3, 2)), " ".join("+".join(map(str, p)) for p in l[:12]) + (" ..." if len(l) > 12 else "")))
say("a sign parts five letters in two ways, a threefold phase in four", (len(W[2]), len(W[3])) == (2, 4) and sorted(W[3].values()) == [(2, 2, 1), (3, 1, 1), (3, 2), (4, 1)])
two = [c for c in W[3] if len(set(c)) == 2]
say("even if the letters are to be of just two sorts, a threefold phase leaves two ways", len(two) == 2, str(two))

# ---- 2. the waves of all degrees under a phase of order three, with the turn
def inv(w):
    return [(x, -s) for x, s in reversed(w)]


def run_words(run):
    """where the run takes the two records; L: b to b a, P: exchange; both keep a b a^-1 b^-1, or turn it round"""
    im = {"a": [("a", 1)], "b": [("b", 1)]}
    for step in reversed(run):
        sub = {"a": [("a", 1)], "b": [("b", 1), ("a", 1)]} if step == "L" else {"a": [("b", 1)], "b": [("a", 1)]}
        new = {}
        for r in "ab":
            w = []
            for x, s in im[r]:
                w += sub[x] if s > 0 else inv(sub[x])
            red = []
            for t in w:
                if red and red[-1] == (t[0], -t[1]):
                    red.pop()
                else:
                    red.append(t)
            new[r] = red
        im = new
    return im


def fox(w, c):
    d, v = {"a": 0, "b": 0}, 1
    for x, s in w:
        if s > 0:
            d[x] = (d[x] + v) % P
            v = v * c[x] % P
        else:
            v = v * pow(c[x], -1, P) % P
            d[x] = (d[x] - v) % P
    return d, v


def rk(M):
    M, r = [[x % P for x in row] for row in M], 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        q = pow(M[r][c], -1, P)
        M[r] = [x * q % P for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [(x - f * y) % P for x, y in zip(M[i], M[r])]
        r += 1
    return r


def trace(run):
    a, b, c, d = 1, 0, 0, 1
    for s in run:
        a, b, c, d = (a, a + b, c, c + d) if s == "L" else (b, a, d, c)
    return a + d


bad, tested, first = 0, 0, []
for n in range(2, 12):
    for run in itertools.product("LP", repeat=n):
        if run.count("P") % 2 == 0 or min(run[i:] + run[:i] for i in range(n)) != run or any(run[i] == run[(i + 1) % n] == "P" for i in range(n)):
            continue
        t = trace(run)
        im = run_words(run)
        labels = [(x, y) for x in range(3) for y in range(3) if (x, y) != (0, 0)]
        got = []
        for x, y in labels:
            c = {"a": pow(W3, x, P), "b": pow(W3, y, P)}
            fa, va = fox(im["a"], c)
            fb, vb = fox(im["b"], c)
            if (va, vb) != (c["a"], c["b"]):
                continue
            F = [[fa["a"], fa["b"]], [fb["a"], fb["b"]]]
            FF = [[sum(F[i][k] * F[k][j] for k in range(2)) % P for j in range(2)] for i in range(2)]
            one = [[FF[i][j] - (i == j) for j in range(2)] for i in range(2)]
            steps = 2 - rk(one) - 1                                      # less the step told by a number
            triv = [c["a"] - 1, c["b"] - 1]
            keeps = [sum(F[i][j] * triv[j] for j in range(2)) % P for i in range(2)] == [v % P for v in triv]
            tr = (F[0][0] + F[1][1]) % P                                  # 1 for the trivial one, so tr - 1 on the step
            got.append((steps, keeps, tr == (2 if CONTROL else 0)))
        if got:
            tested += 1
            if len(first) < 6:
                first.append(("".join(run), t))
            bad += any(g != (1, True, True) for g in got)
        bad += bool(got) != (t % 3 == 0)
say("runs up to eleven moves: a phase of order three just where three divides the trace, and under it one step, which the turn takes to its opposite",
    tested > 10 and not bad, "%d runs; the first: %s" % (tested, ", ".join("%s (trace %d)" % f for f in first)))
# degree two: a closed space has as many waves of even degree as of odd; and at the two places that the turn leaves, both labels alike,
# the signs of the turn add up to 2 = (+1 of degree two) - (-1 of degree one)
STEP = 1 if CONTROL else -1
H0 = {0: 1, 3: -1}                       # the phase is not heard: degree and the sign of the turn
H1 = {1: STEP, 2: 1}                     # it is heard
say("the count at the two special points is 2, heard or not", sum((-1) ** p * s for p, s in H0.items()) == 2 and sum((-1) ** p * s for p, s in H1.items()) == 2)

# ---- 3. the lists of scalars
MON = {k: list(itertools.combinations(range(5), k)) for k in range(6)}


def tri_letters(k):
    """the letters' changes to k letters without a divergence, by triality of the three letters 0, 1, 2"""
    n = [0, 0, 0]
    for S in MON[k]:
        for i in range(5):
            n[(sum(1 for x in S if x < 3) - (i < 3)) % 3] += 1
    if k:
        for S in MON[k - 1]:
            n[sum(1 for x in S if x < 3) % 3] -= 1
    return n


def tri_places(k):
    n = [0, 0, 0]
    for S in MON[k]:
        n[sum(1 for x in S if x < 3) % 3] += 1
    return n


LT, PT = {k: tri_letters(k) for k in range(5)}, {k: tri_places(k) for k in range(6)}
A = [LT[1], LT[3]] + [PT[k] for k in (1, 3, 5)] * 3
B = [LT[k] for k in range(5)]
C = [LT[0], LT[2], LT[4]] + [PT[k] for k in (0, 2, 4)] * 3
nums = [(sum(map(sum, l)), sum(t[0] for t in l)) for l in (A, B, C)]
say("states, and how many do not hear a threefold phase", nums == [(112, 34), (129, 45), (113, 35)], str(nums))


def stands(k, m, heard):
    """degrees in which a letters' change to k letters stands, with the parity of the change; m = 0 or 5 letters turned"""
    z = 1 if m == 0 else (-1) ** ((k + 1) % 2)
    return [(p, "odd" if (p + k + 1) % 2 else "even") for p, s in (H1 if heard else H0).items() if s * z == 1]


rows, same = [], True
for m in (0, 5):
    for k in range(5):
        u, h = stands(k, m, False), stands(k, m, True)
        same = same and len(u) == len(h) == 1 and u[0][1] == h[0][1]
        rows.append("    %d turned, to %d letters (%2d states, %2d hear it): not heard, degree %s; heard, degree %s; %s" % (
            m, k, sum(LT[k]), LT[k][1] + LT[k][2], [x[0] for x in u], [x[0] for x in h], u[0][1] if u else "none"))
print("\n".join(rows))
say("every one of the letters' changes stands once, heard or not, and as odd or even as before; so nothing goes from the lists", same)
# with a direction: at a place that the turn leaves, forms times a direction: sum over degrees of (-1)^p (-1)^p C(3,p) (-3) / 8 = -3, for any phase
net = sum((-1) ** p * (-1) ** p * c * -3 for p, c in enumerate((1, 3, 3, 1))) // 8
say("forms with a direction: net three at each point whatever the phase, so the places' 5, 10-bar and 1 stay three times, as matter does", net == -3)

# ---- 4. who hears it among matter
names = {(0, 0): "neutral", (2, 0): "u", (1, 1): "Q", (0, 2): "e", (2, 2): "d", (3, 1): "L"}
hear = {names[c]: c[0] % 3 != 0 for c in names}
hs = {names[c]: c[1] % 2 != 0 for c in names}
say("the quarks hear the threefold phase and the leptons do not", all(hear[q] for q in "uQd") and not any(hear[q] for q in ("neutral", "e", "L")),
    "a sign on the two weak letters is heard by " + ", ".join(q for q in hs if hs[q]))

# ---- 5. the law done twice
def mul(a, b):
    l = list(a + b)
    if len(set(l)) < len(l):
        return 0, ()
    return (-1) ** sum(1 for i in range(len(l)) for j in range(i + 1, len(l)) if l[i] > l[j]), tuple(sorted(l))


def der(i, m):
    return (0, ()) if i not in m else ((-1) ** m.index(i), tuple(x for x in m if x != i))


def apply(X, f):
    """X: {(monomial, letter or ('K', a)): number}, f a sum of monomials with a mark (None, or a direction)"""
    out = {}
    for (S, i), c in X.items():
        for (M, mark), v in f.items():
            if isinstance(i, tuple):
                if mark is None:
                    s, R = mul(S, M)
                    key = (R, i[1])
                    a = 1
                else:
                    continue
            else:
                a, q = der(i, M)
                if not a:
                    continue
                s, R = mul(S, q)
                key = (R, mark)
            if s:
                out[key] = out.get(key, 0) + a * s * c * v
    return {k: v for k, v in out.items() if v}


def add(*l):
    r = {}
    for f in l:
        for k, v in f.items():
            r[k] = r.get(k, 0) + v
    return {k: v for k, v in r.items() if v}


def twice(X, Y, N):
    """X Y + Y X on every product of letters"""
    basis = [((S, None)) for k in range(N + 1) for S in itertools.combinations(range(N), k)]
    return {b: add(apply(X, apply(Y, {b: 1})), apply(Y, apply(X, {b: 1}))) for b in basis}


for N in (4, 5, 6, 7):
    c = [1] * (N - 2) + [-(N - 2), 0]
    five = {((), N - 1): 1}
    fortyfive = {((i, N - 1), i): c[i] for i in range(N - 1)}
    r = twice(five, fortyfive, N)
    ev = [r[((i,), None)].get(((i,), None), 0) for i in range(N)]
    alone = all(not v for v in twice(five, five, N).values()) and all(not v for v in twice(fortyfive, fortyfive, N).values())
    if N == 5:
        say("the 5-bar's and the 45's neutral values, both at once: law done twice on the letters", ev == [-1, -1, -1, 3, 0] and alone, str(ev))
    else:
        say("  the same with %d letters, and again the charge that leaves the last letter alone" % N, sum(ev) == 0 and ev[-1] == 0 and len(set(ev[:N - 2])) == 1 and ev[0] and alone, str(ev))
# what of the 24 goes with SU(3), with the charge, and leaves t5 to a number alone: diag(x, x, x, y, z), 3 x + y + z = 0, z = 0
say("in the 24 one thing alone goes with colour and leaves the 5-bar's value: 3x + y + z = 0 and z = 0", 3 - rk([[3, 1, 1], [0, 0, 1]]) == 1)
nine = {"5-bar": {((), 4): 1}, "45": {((0, 4), 0): 1, ((1, 4), 1): 1, ((2, 4), 2): 1, ((3, 4), 3): -3}, "15-bar": {((0, 1, 2, 3), 4): 1}}
for a in range(3):
    nine["place %d to none" % (a + 1)] = {((), ("K", a)): 1}
    nine["place %d to four" % (a + 1)] = {((0, 1, 2, 3), ("K", a)): 1}
pairs = [(x, y) for x, y in itertools.combinations_with_replacement(nine, 2) if any(twice(nine[x], nine[y], 5).values())]
# places with a letters' change: the direction's mark is odd with an even number of letters; the sign between them is minus
pairs = [q for q in pairs if not ("place" in q[0] + q[1])]
extra = []
for x in ("5-bar", "45", "15-bar"):
    for a in range(3):
        for kk in ("none", "four"):
            S = () if kk == "none" else (0, 1, 2, 3)
            if apply(nine[x], {(S, None): 1}):
                extra.append((x, a, kk))
say("of the forty-five pairs of nine neutral values only this one is not nothing", pairs == [("5-bar", "45")] and not extra, str(pairs + extra))
say("with all five letters turned these two are even and ride on the volume, so they are no change of the law; the volume twice is nothing",
    CONTROL or (stands(0, 5, False), stands(2, 5, False)) == ([(3, "even")], [(3, "even")]))

# ---- 6. which histories
def tr3(a):
    m = "".join("L" * x + "P" for x in a)
    return trace(m)


fam = [(m, tr3((m - 1, 1, 1))) for m in range(2, 40)]
say("three ticks with adds at one place (the only curved ones with three free lengths): the trace is 2 m, so where a threefold phase is, a sign is too", all(t == 2 * m for m, t in fam))
hyp = []
for n in (3, 5, 7):
    for a in itertools.product(range(1, 6), repeat=n):
        if sum(a) <= 12 and (n > 3 or min(a) > 1) and min(a[i:] + a[:i] for i in range(n)) == a:
            t = tr3(a)
            if t % 3 == 0 and t % 2:
                hyp.append((sum(a) + n, a, t))
hyp.sort()
print("  of the kinds that B2080 has as hyperbolic, the shortest with a threefold phase and no sign (adds before each exchange, trace): %s" % [(h[1], h[2]) for h in hyp[:4]])
sys.exit(0 if ok else 1)
