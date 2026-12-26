"""What three places can do that two cannot, on an open history. Own code; whole numbers modulo a prime, so exact but for one chance in 10^9.
python3 relays/sm3_bank/thoughts/what_three_can_do.py [--control]   (the control forgets that an exchange turns the loop round: exit 1)"""
import itertools, random, sys

CONTROL = "--control" in sys.argv[1:]
P = 2 ** 61 - 1
rng = random.Random(3)
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


mul = lambda A, B: [[sum(x * y for x, y in zip(r, c)) % P for c in zip(*B)] for r in A]
tr = lambda A: sum(A[i][i] for i in range(len(A))) % P
eye = lambda n: [[int(i == j) for j in range(n)] for i in range(n)]
rand = lambda n: [[rng.randrange(P) for _ in range(n)] for _ in range(n)]
flip = lambda A: [list(r) for r in zip(*A)]


def inv(A):
    n = len(A)
    M = [list(r) + e for r, e in zip(A, eye(n))]
    for i in range(n):
        p = next(j for j in range(i, n) if M[j][i])
        M[i], M[p] = M[p], M[i]
        k = pow(M[i][i], P - 2, P)
        M[i] = [x * k % P for x in M[i]]
        for j in range(n):
            if j != i and M[j][i]:
                f = M[j][i]
                M[j] = [(x - f * y) % P for x, y in zip(M[j], M[i])]
    return [r[n:] for r in M]


def rank(A):
    M, r = [list(x) for x in A], 0
    for c in range(len(M)):
        p = next((j for j in range(r, len(M)) if M[j][c]), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        k = pow(M[r][c], P - 2, P)
        M[r] = [x * k % P for x in M[r]]
        for j in range(len(M)):
            if j != r and M[j][c]:
                f = M[j][c]
                M[j] = [(x - f * y) % P for x, y in zip(M[j], M[r])]
        r += 1
    return r


loop = lambda a, b: mul(mul(a, b), inv(mul(b, a)))
J = lambda a, b: (tr(loop(a, b)) - tr(inv(loop(a, b)))) % P


def word(w, a, b):
    M = eye(len(a))
    for c in w:
        M = mul(M, a if c == "a" else b)
    return M


def tells(a, b, top=8):
    for n in range(1, top + 1):
        for w in itertools.product("ab", repeat=n):
            if tr(word(w, a, b)) != tr(word(w[::-1], a, b)):
                return "".join(w)
    return None


print("1. Which number of places tells a word from its reverse (words of up to eight letters)")
first = {n: tells(rand(n), rand(n)) for n in (1, 2, 3)}
for n in first:
    a, b = rand(n), rand(n)
    print("   %d places: first word that tells %s; J is nothing: %s" % (n, first[n], J(a, b) == 0))
say("one and two never, three does", first[1] is None and first[2] is None and first[3] is not None)
a, b = rand(3), rand(3)
s = lambda M: tr(M)
detab = (tr(word("aababb", a, b)) - tr(word("bbabaa", a, b))) % P


def det(A):
    return (A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1]) - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0]) + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0])) % P


say("for three places the first word tells just by J times the two sizes", detab in (J(a, b) * det(a) * det(b) % P, -J(a, b) * det(a) * det(b) % P))

print("2. Open histories")
good = kept = True
for _ in range(60):
    n = 3
    a, b = rand(n), rand(n)
    j, hand = J(a, b), 1
    for _ in range(12):
        if rng.random() < 0.5:
            a, b = mul(a, b), b                      # an add
        else:
            a, b = b, a                              # an exchange
            hand = -hand
        now = J(a, b)
        good = good and now == (j if CONTROL else hand * j) % P
say("60 histories of 12 moves: an add keeps J, an exchange turns it; hand times J is kept", good)
made = False
for _ in range(60):
    a, b = rand(3), rand(3)
    a, b = [[(x + y) % P for x, y in zip(r, q)] for r, q in zip(a, flip(a))], [[(x + y) % P for x, y in zip(r, q)] for r, q in zip(b, flip(b))]
    assert J(a, b) == 0
    for _ in range(12):
        a, b = (mul(a, b), b) if rng.random() < 0.5 else (b, a)
        made = made or J(a, b) != 0
say("a state that has none never gets one, by any order of moves", not made)

print("3. The tick itself")
im, back = {"a": "a", "b": "b"}, True
for n in range(1, 9):
    im = {"a": im["b"] + im["a"], "b": im["a"]}
    for k in "ab":
        w = im[k]
        r = w[::-1]
        back = back and any(r == w[i:] + w[:i] for i in range(len(w)))
say("what a record becomes under one to eight ticks reads the same backwards, as a ring", back)
runs = {}
for n in range(1, 13):
    for mv in itertools.product("LP", repeat=n):
        m = "".join(mv)
        ring = min(m[i:] + m[:i] for i in range(n))
        if m != ring or m.count("P") % 2 == 0 or "PP" in m + m[0] and n > 1:
            continue
        rev = m[::-1]
        if min(rev[i:] + rev[:i] for i in range(n)) != ring:
            runs.setdefault(n, []).append(ring)
print("   shortest odd histories that are not their own reverse:", {k: v for k, v in list(runs.items())[:2]})
say("every power of the tick is its own reverse; the first odd history that is not has nine moves", min(runs) == 9)

print("4. Closing the open end")
shut = True
for p, q in ((1, 1), (2, 2), (0, 2), (2, 0)):
    for _ in range(5):
        X, Y = rand(3), rand(3)
        sg = lambda k: [[(-1 if i < k else 1) * int(i == j) % P for j in range(3)] for i in range(3)]
        g, h = mul(mul(X, sg(p)), inv(X)), mul(mul(Y, sg(q)), inv(Y))
        l = mul(h, g)
        shut = shut and (tr(l) - tr(inv(l))) % P == 0 and rank([[(x - int(i == j)) % P for j, x in enumerate(r)] for i, r in enumerate(l)]) <= 2
say("closed along the turn done twice, l is two turns after one another: J is nothing for three places", shut)
say("closed along l there is no loop left, and J is nothing", (tr(eye(3)) - tr(inv(eye(3)))) % P == 0)
print("ALL AS SAID" if ok else "SOMETHING IS NOT AS SAID")
sys.exit(0 if ok else 1)
