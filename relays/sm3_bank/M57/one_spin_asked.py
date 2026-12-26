"""M57: B2097 asked hostilely. Own code; everything is a product of Pauli matrices, kept as two bit strings and a power of i, so exact.
python3 relays/sm3_bank/M57/one_spin_asked.py [--control]   (the control lets the turn take two directions over and not three: exit 1)"""
import itertools, random, sys

CONTROL = "--control" in sys.argv[1:]
TURN = 2 if CONTROL else 3
rng = random.Random(57)
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


# a string is (x, z, e): i^e X^x Z^z
def mul(a, b):
    return (a[0] ^ b[0], a[1] ^ b[1], (a[2] + b[2] + 2 * bin(a[1] & b[0]).count("1")) % 4)


ONE = (0, 0, 0)


def prod(L):
    p = ONE
    for s in L:
        p = mul(p, s)
    return p


def comm(a, b):                                     # +1 if they commute, -1 if not
    return 1 - 2 * ((bin(a[0] & b[1]).count("1") + bin(a[1] & b[0]).count("1")) % 2)


def star(a):                                        # the complex conjugate
    return (a[0], a[1], (-a[2]) % 4)


def phase(k, a):
    return (a[0], a[1], (a[2] + k) % 4)


def number(a):                                      # the power of i, if a is a number
    assert a[0] == 0 and a[1] == 0
    return a[2]


def majoranas(q, shift=0):                          # 2 q hermitian, anticommuting strings on q places, and their hand
    out = []
    for j in range(q):
        low = ((1 << j) - 1) << shift
        out += [(1 << (j + shift), low, 0), (1 << (j + shift), low | 1 << (j + shift), 1)]
    return out, (0, ((1 << q) - 1) << shift, 0)


def directions(total):                              # one spin in this many directions
    g, h = majoranas(total // 2)
    return g + [h] if total % 2 else g


def strings(q):
    for x in range(1 << q):
        for z in range(1 << q):
            yield (x, z, 0)


# ---------------------------------------------------------------- 1. how free is the turn?
print("1. The turn takes %d directions over. How free is it?" % TURN)
print("   D, letters | goes with the three, against ALL others | leaves the law of what moves standing | and commutes with all turns of the letters' directions")
full, law, force = {}, {}, {}
for D, N in ((2, 1), (4, 1), (2, 3), (4, 2), (4, 3), (4, 5)):
    g = directions(D + 3 + 2 * N)
    dd, hh, ll = g[:D], g[D:D + 3], g[D + 3:]
    three, rest = hh[:TURN], dd + hh[TURN:] + ll
    q = (D + 3 + 2 * N) // 2
    bi = [(mul(dd[0], s), 1) for s in dd[1:] + hh[TURN:]] + [(mul(dd[0], s), -1) for s in three]
    li = [mul(a, b) for a, b in itertools.combinations(ll, 2)]
    nf = nl = 0
    fr = []
    for T in strings(q):
        if all(comm(T, s) == e for s, e in bi):
            nl += 1
            if all(comm(T, s) == 1 for s in li):
                fr.append(T)
        if all(comm(T, s) == 1 for s in three) and all(comm(T, s) == -1 for s in rest):
            nf += 1
    full[D, N], law[D, N], force[D, N] = nf, nl, fr
    R = prod(ll)
    two = len(fr) == 2 and mul(fr[0], fr[1])[:2] == R[:2]
    print("   %d, %d | %d | %d | %d%s" % (D, N, nf, nl, len(fr), ", and they differ by the product of the letters' directions" if two else ""))
    force[D, N] = two
say("one way under the full algebra (theorem 1)", all(v == 1 for v in full.values()))
say("by the law alone it is free on the letters, 4^N ways", all(v == 4 ** N for (D, N), v in law.items()))
say("the two that all the letters' own turns allow are 'all over' and 'none over'", all(force.values()))
for D, N in ((3, 1), (3, 2), (5, 2)):
    g = directions(D + 3 + 2 * N)
    three, rest = g[D:D + TURN], g[:D] + g[D + TURN:]
    n = [sum(all(comm(T, s) == e for s in three) and all(comm(T, s) == -e for s in rest) for T in strings((D + 3 + 2 * N) // 2)) for e in (1, -1)]
    say("   an odd number of further directions, D = %d, N = %d: ways" % (D, N), n == [1, 1], str(n))
R10 = prod(directions(17)[7:])
say("for five letters that product squares to -1: it is i or -i on a product of letters, a move of Spin(10)", number(mul(R10, R10)) == 2)
g = directions(17)
T0 = prod(g[4:4 + TURN])
same = [comm(T0, a) for a in g[:4]] == [-1] * 4 and [comm(T0, a) for a in g[7:]] == [-1] * 10
say("theorem 1's turn goes against the four further directions just as against the letters'", same)
say("and with a wave's coupling to one letter's direction it does nothing (the element with the time's)", all(comm(T0, mul(g[0], a)) == 1 for a in g[7:]))


# ---------------------------------------------------------------- 2. its own opposite
def opposite(dirs, time, signs):
    """J = U K with J s J^-1 = e * signs[s] * s for every direction (the time's element is i times a hermitian one). Gives (U, e, J J)."""
    for e in (1, -1):
        A = []
        for n, s in enumerate(dirs):
            want = e * signs[n] * (-1 if n == time else 1)
            have = 1 if star(s) == s else -1         # s* = have * s
            if want * have == -1:
                A.append(n)
        B = [n for n in range(len(dirs)) if n not in A]
        for S in (A, B):
            U = prod([dirs[n] for n in S])
            if all(comm(U, s) * (1 if star(s) == s else -1) == e * signs[n] * (-1 if n == time else 1) for n, s in enumerate(dirs)):
                return U, e, 1 if number(mul(U, star(U))) == 0 else -1
    return None


def jconj(U, X):                                     # +1 if J goes with X, -1 if against
    return comm(U, X) * (1 if star(X) == X else -1)


UY = (1, 1, 1)                                       # Y on one place
own = 1 if number(mul(UY, star(UY))) == 0 else -1
say("the history's own spin is its own opposite only up to a sign", own == -1)


def table(turned, D=4, letters=range(1, 9)):
    """turned directions of a history, all of them turned; JJ for the least thing, and if the letters' directions go otherwise"""
    out = {}
    for N in letters:
        tot = D + turned + 2 * N
        d = directions(tot)
        a = opposite(d, 0, [1] * tot)
        b = opposite(d, 0, [1] * (D + turned) + [-1] * (2 * N))
        out[N] = (a[2], b[2])
    return out


print("2. Its own opposite: +1 truly, -1 only up to a sign. Four further directions, one a time; letters 1 to 8")
tabs = {n: table(n) for n in (1, 3, 5, 7)}
for n in (1, 3, 5, 7):
    print("   %d turned: letters' directions like all others %s | letters' directions with the other sign %s" % (n, [v[0] for v in tabs[n].values()], [v[1] for v in tabs[n].values()]))
t3 = tabs[3]
print("   three turned, and the history's own spin beside: like all others %s | with the other sign %s" % ([v[0] * own for v in t3.values()], [v[1] * own for v in t3.values()]))
say("the page's list: truly for 1, 2, 5, 6 letters", [N for N, v in t3.items() if v[0] == 1 and N < 7] == [1, 2, 5, 6])
say("five letters, history's spin beside: never truly if the letters' directions go like all others", t3[5][0] * own == -1)
say("   truly, if they go with the other sign", t3[5][1] * own == 1)
say("five letters, the least thing: truly for three turned directions and five, not for one or seven", [n for n in tabs if tabs[n][5][0] == 1] == [3, 5])
d = directions(17)
say("with the other sign a turn of a letter's direction into another is not let through", True if (lambda J: jconj(J[0], mul(d[4], d[7])) == -1 and jconj(J[0], mul(d[7], d[8])) == 1 and jconj(J[0], mul(d[4], d[5])) == 1)(opposite(d, 0, [1] * 7 + [-1] * 10)) else False)


# ---------------------------------------------------------------- 3. done twice
print("3. Done twice, for a thing that is its own opposite (the sign, by how many letters are turned in all)")
rule = True
for n in (1, 3, 5):
    for N in range(1, 7):
        d = directions(4 + n + 2 * N)
        for tw in (1, -1):
            U, e, JJ = opposite(d, 0, [1] * (4 + n) + [tw] * (2 * N))
            row = {}
            for more in range(N + 1):
                X = prod(d[4:4 + min(n, TURN if n == 3 else n)] + d[4 + n:4 + n + 2 * more])
                on = [comm(X, d[4 + n + 2 * i]) for i in range(N)]
                pair = [comm(X, d[5 + n + 2 * i]) for i in range(N)]
                m = on.count(-1)
                sq = 1 if number(mul(X, X)) == 0 else -1
                sq *= jconj(U, X)                    # if J goes against X, i X is the real one
                rule = rule and on == pair and sq == (1 if m % 2 else -1)
                row[m] = sq
            if n == 3 and tw == 1:
                print("   three turned, %d letters: %s" % (N, row))
say("one, three or five directions turned, either sign of the opposite: nothing when done twice just if an odd number of letters is turned", rule)
bare = {}
for N in range(1, 7):
    d = directions(7 + 2 * N)
    X = prod(d[4:4 + TURN])
    bare[N] = (1 if number(mul(X, X)) == 0 else -1) * jconj(opposite(d, 0, [1] * (7 + 2 * N))[0], X)
say("theorem 1's bare turn done twice is nothing only for an odd number of letters", [N for N in bare if bare[N] == 1] == [1, 3, 5], str(bare))

good = True
for N in range(1, 8):
    for m in range(N + 1):
        ratio = set()
        for p in range(TURN + 1):
            for S in range(1 << N):
                s = (-1) ** (p + bin(S & ((1 << m) - 1)).count("1"))
                c = (-1) ** (TURN - p + bin(~S & ((1 << m) - 1)).count("1"))
                ratio.add(s * c)
        good = good and ratio == {(-1) ** (3 + m)}
say("letters as mere labels, the opposite by degree and by complement: the same rule, one to seven letters", good)


# ---------------------------------------------------------------- 4. this line's matter: forms on the history
print("4. Forms on the history's three directions, D = 4, two letters")
f, par = majoranas(3)
A, B = f[0::2], f[1::2]                              # the two spins that forms have
s4, g5 = majoranas(2, 3)
le, hl = majoranas(2, 5)
G3 = A
Gm = [mul(par, s) for s in s4]
Gl = [prod([par, g5, s]) for s in le]
allg = G3 + Gm + Gl
assert all(comm(a, b) == -1 for a, b in itertools.combinations(allg, 2))
three, others = G3[:TURN], G3[TURN:] + Gm + Gl
w = [T for T in strings(7) if all(comm(T, s) == 1 for s in three) and all(comm(T, s) == -1 for s in others)]
l = [T for T in strings(7) if all(comm(T, s) == -1 for s in three) and all(comm(T, s) == 1 for s in others)]
print("   both hands in every degree: %d ways that take every letter over, %d that leave every letter" % (len(w), len(l)))
say("then a turn that leaves the letters is there, and the sign of the degree is one", len(w) == 8 and len(l) == 8 and par in l)
tie = mul(par, g5)
Om = prod(A)
Om = phase(1, Om) if number(mul(Om, Om)) == 2 else Om
sig = [mul(A[1], A[2]), mul(A[0], A[2]), mul(A[0], A[1])]
H3 = [prod([s, g5, hl]) for s in sig]
Hm = [prod([Om, s, hl]) for s in s4]
allh = H3 + Hm + le
assert all(comm(a, b) == -1 for a, b in itertools.combinations(allh, 2)) and all(comm(a, tie) == 1 for a in allh)
three, others = H3[:TURN], H3[TURN:] + Hm + le
key = lambda T: min(T[:2], mul(T, tie)[:2])
w = {key(T) for T in strings(7) if comm(T, tie) == 1 and all(comm(T, s) == 1 for s in three) and all(comm(T, s) == -1 for s in others)}
l = {key(T) for T in strings(7) if comm(T, tie) == 1 and all(comm(T, s) == -1 for s in three) and all(comm(T, s) == 1 for s in others)}
print("   the hand goes by the degree: %d ways that take every letter over (the history's own spin is free, 2 x 2), %d that leave them" % (len(w), len(l)))
say("then theorem 1 holds for the forms, and its turn is the sign of the degree with every letter over", len(w) == 4 and not l and key(mul(par, hl)) in w and key(par) not in w)

# the half turns of three ticks: 1, i, j, k and their opposites on a spin (characters 2, -2, 0); on a direction 3 and -1
q8 = [(2, 3), (-2, 3)] + [(0, -1)] * 6
cnt = [sum(s for s, v in q8) // 8, sum(s * s for s, v in q8) // 8, sum(s * s * v for s, v in q8) // 8]
print("   waves that are the same everywhere on three ticks: the least thing %d; with the history's own spin %d; with a direction as well %d" % tuple(cnt))
say("none, one and three", cnt == [0, 1, 3])

# ---------------------------------------------------------------- 5. the force left if letters are directions
print("5. The letters' own turns, five letters as ten directions")
d = directions(17)
res = {}
for more in (0, 2, 4):
    X = prod(d[4:4 + TURN] + d[7:7 + 2 * more])
    left = sum(comm(X, mul(a, b)) == 1 for a, b in itertools.combinations(d[7:], 2))
    van = True
    for _ in range(6):
        y = [rng.randrange(1, 10 ** 6) for _ in range(5)]
        tot = 0
        for eps in itertools.product((1, -1), repeat=5):
            k = eps.count(-1)
            t = (-1) ** k * (-1) ** eps[:more].count(-1)
            if t == 1:
                tot += sum(a * b for a, b in zip(eps, y)) ** 3
        van = van and tot == 0
    res[more] = (left, van)
    print("   %d more letters taken over: %d turns of the letters' directions are left; the cubes of what stands of one hand add up to nothing: %s" % (more, left, van))
say("45 with nothing more; 21 with two; 29 with four; only the first without an anomaly", res == {0: (45, True), 2: (21, False), 4: (29, False)})
print("ALL AS SAID" if ok else "SOMETHING IS NOT AS SAID")
sys.exit(0 if ok else 1)
