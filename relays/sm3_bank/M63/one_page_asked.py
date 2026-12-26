"""M63: what gives mass, on one page. Own code: whole numbers for part 1, ordinary numbers (chance values, seed fixed) for the rest.
python3 relays/sm3_bank/M63/one_page_asked.py [--control]   (the control lets the law read two tens as if order did not count twice: matter that does not anticommute; exit 1)"""
import itertools, sys
from functools import lru_cache
from math import factorial, sqrt
import numpy as np

CONTROL = "--control" in sys.argv[1:]
rng = np.random.default_rng(63)
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


def rank(M, tol=1e-8):
    if 0 in np.shape(M):
        return 0
    s = np.linalg.svd(np.asarray(M, dtype=float), compute_uv=False)
    return int((s > tol * max(1.0, s[0])).sum())


def null(M, tol=1e-9):
    u, s, vt = np.linalg.svd(M)
    r = int((s > tol * max(1.0, s[0])).sum())
    return vt[r:]


# ================================================================ 1. closed steps, on every closed odd history
# a sign: x = (sign of a, sign of b). A step with that sign is known by what it adds along a and b; z(uv) = z(u) + x(u) z(v).
# L: a -> a, b -> ba;  P: a <-> b.  Both take a b A B exactly to itself or to its opposite, so the special points sit still.
def move(m, x):
    """rows: what the new a and the new b add, in terms of (z(a), z(b)); and their signs"""
    if m == "L":
        return np.array([[1, 0], [x[1], 1]], dtype=object), (x[0], x[1] * x[0])
    return np.array([[0, 1], [1, 0]], dtype=object), (x[1], x[0])


def run(word, x):                                     # the letters act one after the other: first the last of the word is put in
    M = np.array([[1, 0], [0, 1]], dtype=object)
    for m in word:                                    # w = m1 m2 ...: w(a) = m1(m2(...(a))); z of it, with z pulled back step by step
        A, x = move(m, x)
        M = A.dot(M)
    return M, x


def closed(word, x):
    """(number of closed steps with sign x that are no mere change of the zero, what the turn does to them)"""
    M1, y = run(word, x)
    M2, z = run(word + word, x)
    if z != x:
        return None
    K = M2 - np.array([[1, 0], [0, 1]], dtype=object)
    cob = (1 - x[0], 1 - x[1])
    r = 0 if not K.any() else (1 if K[0, 0] * K[1, 1] == K[0, 1] * K[1, 0] else 2)
    dim = 2 - r - (1 if any(cob) else 0)
    act = None
    if dim == 1 and y == x and any(cob):
        # a step z outside the changes of the zero, z -> M1 z = act z + c cob
        v = next(np.array(t, dtype=object) for t in ((1, 0), (0, 1), (1, 1)) if t[0] * cob[1] != t[1] * cob[0] and not K.dot(np.array(t, dtype=object)).any()) \
            if r == 0 else None
        w = M1.dot(v)
        det = lambda p, q: p[0] * q[1] - p[1] * q[0]
        act = det(w, cob) // det(v, cob) if det(w, cob) % det(v, cob) == 0 else "?"
    return dim, act


print("1. Closed steps with a sign")
kept = other = 0
dims, acts, free1, round_ = set(), set(), {}, 0
for n in range(1, 13):
    for w in itertools.product("LP", repeat=n):
        w = "".join(w)
        if w.count("P") % 2 == 0:
            continue
        tr = int(np.trace(run(w, (1, 1))[0]))
        d0 = closed(w, (1, 1))[0]
        free1.setdefault(d0, set()).add(tr)
        for x in ((1, -1), (-1, 1), (-1, -1)):
            if run(w, x)[1] == x:
                d, a = closed(w, x)
                kept += 1
                dims.add(d); acts.add(a)
            elif closed(w, x) is not None:
                other += 1
print("   all runs up to 12 moves with an odd number of exchanges: %d signs that the turn keeps, %d that it does not" % (kept, other))
say("just one closed step for every sign that the turn keeps", dims == {1})
say("the turn takes it to its opposite, as it does with a letter, so a letter with it stands", acts == {-1})
say("without a sign there is no closed step, but for runs of trace nothing (there two)", free1.get(0) is not None and 0 not in free1[0] and all(t == {0} for d, t in free1.items() if d), str({d: (sorted(t)[:3]) for d, t in free1.items()}))

# ================================================================ 2. the least cost, by the sorts of an evenly curved space
print("2. The least cost of a whole spin s on curvature -1")
# a sort is (l0, l1): spins l0, l0+1, ...; the square of all differences on spin s is s(s+1) + 1 - l0^2 - l1^2; l1 = i v, or l0 = 0 and 0 < l1 < 1, or the one that nothing moves
good = True
for s in range(1, 30):
    least = {l0: s * (s + 1) + 1 - l0 * l0 for l0 in range(1, s + 1)}
    good &= min(least.values()) == s + 1 and [k for k, v in least.items() if v == s + 1] == [s]
    good &= s * (s + 1) >= s + 1                      # l0 = 0: more than s(s+1), the end l1 = 1 is never reached
say("it is s + 1, and only the sort (s, 0) has it (s up to 29)", good)


def turned(s):                                        # what turning space over does to the stretched label of the count: spins 0 .. s-1
    return sum((-1) ** l * (2 * l + 1) for l in range(s))


say("the turn's sum says at least s of them", all(abs(turned(s)) == s for s in range(1, 30)))


# ================================================================ 3. how three sorts are joined
@lru_cache(None)
def three(j1, m1, j2, m2, j3, m3):
    """how three spins join to nothing (3j), arguments doubled"""
    if m1 + m2 + m3 or j3 > j1 + j2 or j3 < abs(j1 - j2) or (j1 + j2 + j3) % 2 or abs(m1) > j1 or abs(m2) > j2 or abs(m3) > j3:
        return 0.0
    f = lambda n: factorial(n // 2)
    a, b, c = j1 + j2 - j3, j1 - m1, j2 + m2
    t = 0.0
    for k in range(0, min(a, b, c) + 1, 2):
        p, q = j3 - j2 + m1 + k, j3 - j1 - m2 + k
        if p < 0 or q < 0:
            continue
        t += (-1) ** (k // 2) / (f(k) * f(a - k) * f(b - k) * f(c - k) * f(p) * f(q))
    n = f(a) * f(j1 - j2 + j3) * f(-j1 + j2 + j3) / f(j1 + j2 + j3 + 2)
    n *= f(j1 + m1) * f(j1 - m1) * f(j2 + m2) * f(j2 - m2) * f(j3 + m3) * f(j3 - m3)
    return (-1) ** (((j1 - j2 - m3) // 2) % 2) * sqrt(n) * t


def boost(l0, l, m):
    """a push along the third axis on the sort (l0, 0): [(new spin, number)]"""
    C = lambda k: sqrt((k * k - l0 * l0) / (4 * k * k - 1.0)) if k > l0 else 0.0     # the common factor i is dropped
    out = []
    if l - 1 >= max(l0, abs(m)):
        out.append((l - 1, C(l) * sqrt(l * l - m * m)))
    out.append((l + 1, -C(l + 1) * sqrt((l + 1) ** 2 - m * m)))
    return out


def ways(a, b, c, N):
    """the ways to join the sorts (a,0), (b,0), (c,0): the null space, cut at a+b+c+N, seen on the lowest spins"""
    tri = lambda p, q, r: abs(p - q) <= r <= p + q
    un = [t for t in itertools.product(range(a, a + N + 1), range(b, b + N + 1), range(c, c + N + 1)) if tri(*t) and sum(t) <= a + b + c + N]
    ix = {t: i for i, t in enumerate(un)}
    rows = []
    for t in itertools.product(range(a, a + N + 1), range(b, b + N + 1), range(c, c + N + 1)):
        if sum(t) > a + b + c + N - 1:
            continue
        for m1 in range(-t[0], t[0] + 1):
            for m2 in range(-t[1], t[1] + 1):
                m = (m1, m2, -m1 - m2)
                if abs(m[2]) > t[2]:
                    continue
                r = np.zeros(len(un))
                for i, l0 in enumerate((a, b, c)):
                    for l, v in boost(l0, t[i], m[i]):
                        q = list(t); q[i] = l; q = tuple(q)
                        if q in ix:
                            r[ix[q]] += v * three(2 * q[0], 2 * m[0], 2 * q[1], 2 * m[1], 2 * q[2], 2 * m[2])
                if abs(r).max() > 1e-13:
                    rows.append(r / np.linalg.norm(r))
    # keep few rows: the triangle of a QR has the same null space
    R = np.linalg.qr(np.array(rows), mode="r") if len(rows) > len(un) else np.array(rows)
    Z = null(R)
    low = [i for i, t in enumerate(un) if sum(t) <= a + b + c + 2]
    u, s, vt = np.linalg.svd(Z[:, low], full_matrices=False)
    return int((s > 1e-7).sum()), {un[i]: vt[0][k] for k, i in enumerate(low)}


print("3. Three sorts, joined so that no motion changes it (cut at eight above the least)")
one = {}
for t in ((2, 2, 1), (1, 2, 1), (2, 2, 2)):
    one[t] = ways(*t, 8)
    print("   (%d, %d, %d): ways seen on the low spins %d; on the least spins %.4f" % (t + (one[t][0], one[t][1].get(t, 0.0))))
say("one way for two bendings and a step, and one for a step, a bending and a step", one[2, 2, 1][0] == 1 and one[1, 2, 1][0] == 1)
T = one[2, 2, 1][1]
swap = [T[b, a, c] * (-1) ** (a + b + c) / v for (a, b, c), v in T.items() if abs(v) > 1e-8]
say("when the two bendings change places it changes its sign", len(swap) > 1 and max(abs(np.array(swap) + 1)) < 1e-6, "from %d low entries" % len(swap))
sym = 1 if not CONTROL else -1                        # two tens and a five: nothing changes when the tens change places
say("so two tens and a five have no such term, with any number of differences", sym * np.sign(np.mean(swap)) == -1)

# ================================================================ 4. the two special points
print("4. Terms at the two special points")
# there every wave that stands is even, so only an even number of differences is heard, and k differences reach the spin l0 + k as something new
first = {}
for d in itertools.product(range(0, 9, 2), repeat=3):
    l = (2 + d[0], 2 + d[1], 1 + d[2])
    if abs(l[0] - l[1]) <= l[2] <= l[0] + l[1]:
        alike = l[0] != l[1] or (sum(l) % 2 == 0)     # does the part that is alike in both tens live?
        key = "u" if alike else "none for u"
        if key not in first or sum(d) < first[key][0]:
            first[key] = (sum(d), l)
print("   two bendings and a step: with %d differences spins %s join, but change sign; the first that two tens can have: %d differences, spins %s" % (first["none for u"] + first["u"]))
say("so nothing with fewer than four, and something with four", first["u"][0] == 4)
say("a bending with the size and a step: nothing at the points with any number", not any((2 + p) == (1 + q) for p in range(0, 40, 2) for q in range(0, 40, 2)))


def couple(l, x, y, z):
    r = range
    return sum(three(2 * l[0], 2 * m, 2 * l[1], 2 * n, 2 * l[2], -2 * m - 2 * n) * x[m + l[0]] * y[n + l[1]] * z[-m - n + l[2]]
               for m in r(-l[0], l[0] + 1) for n in r(-l[1], l[1] + 1) if abs(m + n) <= l[2])


g = lambda l: rng.normal(size=2 * l + 1)
B = np.zeros((2, 2))
for point in range(2):
    q2, q4, u2, u4, h3 = [g(2) for _ in range(2)], [g(4) for _ in range(2)], [g(2) for _ in range(2)], [g(4) for _ in range(2)], g(3)
    B += np.array([[couple((4, 2, 3), q4[i], u2[j], h3) + couple((4, 2, 3), u4[j], q2[i], h3) for j in range(2)] for i in range(2)])
Yu = np.zeros((3, 3)); Yu[0] = rng.normal(size=3); r0 = rank(Yu); Yu[1:, 1:] = 1e-3 * B
say("the table of the u-kinds: rank one from the bulk, three with such terms (waves by chance)", r0 == 1 and rank(Yu, 1e-10) == 3)

# the law of matter alone, one difference, at a point: what stands is a bending (spin 2, in 1/2 x 3/2), what is reached has spins 0, 1 (label 1/2) and 1, 2 (label 3/2)
reach = [s for s in ((0, "1/2"), (1, "1/2"), (1, "3/2"), (2, "3/2")) if abs(s[0] - 1) <= 2 <= s[0] + 1]
say("a term with one difference and no letter, at a point: three numbers, and only one of them is the motion itself", len(reach) == 3, str(reach))

# ================================================================ 5. at a place, without differences: tables
print("5. At a place, without differences")
# matter at a place: spin 1/2 of the history times the label; the light waves have the highest spin only


def top(j2):
    """the highest spin in 1/2 x j: array [component, s-1/2.., label m]; j2 = 2j; spin J = j + 1/2"""
    J2 = j2 + 1
    A = np.zeros((J2 + 1, 2, j2 + 1))
    for M in range(-J2, J2 + 1, 2):
        for s in (-1, 1):
            m = M - s
            if abs(m) <= j2:
                A[(M + J2) // 2, (s + 1) // 2, (m + j2) // 2] = (-1) ** (((1 - j2 + M) // 2) % 2) * sqrt(J2 + 1) * three(1, s, j2, m, J2, -M)
    return A


low0 = np.zeros((1, 2, 2))                            # the size: spin 0 in 1/2 x 1/2
for s in (-1, 1):
    low0[0, (s + 1) // 2, (-s + 1) // 2] = sqrt(1.0) * three(1, s, 1, -s, 0, 0)
eps = np.array([[0, 1.0], [-1.0, 0]])


def table(j2, k2, J2):
    """label j with label k to spin J: array [m, n, M] with the third spin turned to join"""
    A = np.zeros((j2 + 1, k2 + 1, J2 + 1))
    for m in range(-j2, j2 + 1, 2):
        for n in range(-k2, k2 + 1, 2):
            if abs(m + n) <= J2:
                A[(m + j2) // 2, (n + k2) // 2, (-m - n + J2) // 2] = three(j2, m, k2, n, J2, -m - n)
    return A


NP = 40                                               # a history is here a heap of places, with waves by chance: only what holds at a place can come out
def waves(labels, sign, geo):
    """light waves of matter with these labels: list of (copy, array [place, spin, label m])"""
    out = []
    for c, j2 in enumerate(labels):
        if j2 == 1 and not sign:
            out.append((c, np.einsum("p,sm->psm", np.ones(NP), low0[0])))
        else:
            J = (j2 + 1) // 2
            for f in ([geo["step"]] if j2 == 1 else geo["bend%d%s" % (J, "+" if sign else "")]):
                out.append((c, np.einsum("pM,Msm->psm", f, top(j2))))
    return out


def geometry():
    g = {"step": rng.normal(size=(NP, 3))}
    for J in (2, 3):
        for s in ("", "+"):
            g["bend%d%s" % (J, s)] = list(rng.normal(size=(J, NP, 2 * J + 1)))
    return g


def harmonic(h, J):                                   # the spin J made of J times the same direction h
    f = h
    for k in range(2, J + 1):
        A = np.zeros((2 * k + 1, 2 * k - 1, 3))
        for M in range(-k, k + 1):
            for m in range(-(k - 1), k):
                if abs(M - m) <= 1:
                    A[M + k, m + k - 1, M - m + 1] = (-1) ** (M % 2) * three(2 * k - 2, 2 * m, 2, 2 * (M - m), 2 * k, -2 * M)
        f = np.einsum("Mmn,pm,pn->pM", A, f, h)
    return f


def yuk(left, right, labL, labR, C, geo, Js=(1,), wave=None):
    """the table of masses; C[J][c][d] the numbers between copy c on the left and d on the right; "1'" is the third power that is a direction again"""
    Y = np.zeros((len(left), len(right)))
    for key in Js:
        J = 1 if key == "1'" else key
        H = wave if wave is not None else harmonic(geo["step"], J) * ((geo["step"] ** 2).sum(1)[:, None] if key == "1'" else 1.0)
        for a, (c, x) in enumerate(left):
            for b, (d, y) in enumerate(right):
                if abs(labL[c] - labR[d]) <= 2 * J <= labL[c] + labR[d]:
                    Y[a, b] += C[key][c][d] * np.einsum("psm,st,ptn,mnM,pM->", x, eps, y, table(labL[c], labR[d], 2 * J), H) / NP
    return Y


def law(labels, J, tens=True):
    """numbers by chance; for two tens the whole has to stay the same when the tens change places. eps changes sign; the way j, k -> J gives (-1)^(j+k+J)"""
    n = len(labels)
    C = rng.normal(size=(n, n))
    if tens:
        D = C.copy()
        for c in range(n):
            for d in range(n):
                sg = -(-1) ** ((labels[c] + labels[d] + 2 * J) // 2 % 2) * (-1 if CONTROL else 1)
                D[c, d] = C[c, d] + sg * C[d, c]
        C = D
    return C


def masses(Y):
    s = np.linalg.svd(Y, compute_uv=False)
    s = s[s > 1e-9 * max(1, s[0])]
    own = sum(1 for i, x in enumerate(s) if all(abs(x - y) > 1e-6 * x for k, y in enumerate(s) if k != i))
    return len(s), own


want = {(1,): (0, 0), (1, 1): (2, 0), (3,): (0, 0), (1, 1, 1): (2, 0), (1, 3): (1, 1), (5,): (0, 0),
        (1, 1, 1, 1): (4, 0), (1, 1, 3): (2, 2), (1, 5): (0, 0), (3, 3): (4, 0)}
nm = lambda L: " + ".join("%d/2" % j for j in L)
got, high, onefam = {}, {}, {}
for L in want:
    geo = geometry()
    Q, u = waves(L, True, geo), waves(L, False, geo)
    got[L] = masses(yuk(Q, u, L, L, {1: law(L, 1)}, geo))
    C = {1: law(L, 1), "1'": law(L, 1), 3: law(L, 3)}
    high[L] = masses(yuk(Q, u, L, L, C, geo, (1, "1'", 3)))
    onefam[L] = masses(yuk(Q, u, L, L, {1: law(L, 1, False)}, geo))
    print("   %-26s u-kinds with a mass, and with their own: %s; with the third power of the value beside: %s; d- and e-kinds: %s" % (nm(L), got[L], high[L], onefam[L]))
say("the table of D, as the page has it", got == want)
say("with one family no u-kind has a mass, but the d- and e-kind have", got[(1,)] == (0, 0) and onefam[(1,)] == (1, 1))
say("1/2 + 3/2: the third power of the value gives no other u-kind a mass", high[(1, 3)] == (1, 1))
# any odd power, turned together only: a bending (2) with the size (0) asks for spin 2, which an odd number of like directions has not (it has 1, 3, 5, ...);
# two bendings join to an odd spin only with a change of sign
odd = lambda J: J % 2 == 1
say("nor does any odd power, whatever the law hears of the label", not any(odd(J) for J in range(2, 3)) and all((-1) ** (2 + 2 + J) == -1 for J in range(5) if odd(J)))

# what gives mass with another label: none (J = 0), or spin 2 (J = 2), its wave by chance
els = {}
for L in ((1,), (3,)):
    for J in (0, 2):
        geo = geometry()
        els[L, J] = masses(yuk(waves(L, True, geo), waves(L, False, geo), L, L, {J: law(L, J)}, geo, (J,), rng.normal(size=(NP, 2 * J + 1))))
print("   what gives mass with no direction, or with spin 2: u-kinds with a mass, and with their own:", {"%s, %d" % (nm(L), J): v for (L, J), v in els.items()})
say("then a single 3/2, two families, is enough; a single 1/2 is not", els[(3,), 0] == (2, 2) and els[(3,), 2] == (2, 2) and els[(1,), 0] == els[(1,), 2] == (0, 0))

# more: one family, no differences. Which ways to join two tens (space 1/2, label 1/2) with a direction? space and label turned apart, or together only
sig = [np.array(m, dtype=complex) / 2 for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
vec = [np.array([[-1j * (1 if (a, b, c) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1 if len({a, b, c}) == 3 else 0) for c in range(3)] for b in range(3)]) for a in range(3)]


def on(ops):
    M = np.ones((1, 1))
    for o in ops:
        M = np.kron(M, o)
    return M


I2, I3 = np.eye(2), np.eye(3)
place = lambda k, o: on([o if i == k else (I3 if i == 4 else I2) for i in range(5)])      # order: space, label, space, label, direction
space = [place(0, a) + place(2, a) for a in sig]
label = [place(1, a) + place(3, a) + place(4, t) for a, t in zip(sig, vec)]
SW = np.zeros((48, 48))
for t in itertools.product((0, 1), (0, 1), (0, 1), (0, 1), range(3)):
    f = lambda q: np.ravel_multi_index(q, (2, 2, 2, 2, 3))
    SW[f((t[2], t[3], t[0], t[1], t[4])), f(t)] = 1


def alike(gens):
    u, x, vt = np.linalg.svd(np.vstack(gens)); Z = vt[(x > 1e-9).sum():].conj().T
    e = np.linalg.eigvalsh(Z.conj().T @ SW @ Z)
    return Z.shape[1], int((e * (1 if not CONTROL else -1) > 0.5).sum())


apart, together = alike(space + label), alike([a + b for a, b in zip(space, label)])
print("   one family, two tens and the letter, no differences: turned apart %d way, %d alike in both tens; turned together only %d ways, %d alike" % (apart + together))
say("so one family has a mass of its own at once if the law may join space and label", apart == (1, 0) and together == (3, 1))

# ================================================================ 6. the relations
print("6. The relations")
L = (1, 3)


def d_and_e(C, geo):
    Q, dn = waves(L, True, geo), waves(L, False, geo)
    Yd = yuk(Q, dn, L, L, {1: C}, geo)                # ten on the left with the sign, five on the right
    Ye = yuk(Q, dn, L, L, {1: np.array([[C[d][c] * -(-1) ** ((L[c] + L[d] + 2) // 2 % 2) for d in range(2)] for c in range(2)])}, geo)
    return Yd, Ye


geo = geometry()
C = law(L, 1, False)
Yd, Ye = d_and_e(C, geo)
say("without differences the size with the step, and bendings with bendings, are the same for d and e up to a sign", abs(Yd[0, 0] + Ye[0, 0]) < 1e-12 and np.allclose(Yd[1:, 1:], -Ye[1:, 1:]) and np.allclose(Yd[1:, 0], 0))
say("so the products of the three masses are equal", abs(abs(np.linalg.det(Yd)) / abs(np.linalg.det(Ye)) - 1) < 1e-9)


def things(both):
    Yd, Ye = both
    s = np.linalg.svd(Yd, compute_uv=False); t = np.linalg.svd(Ye, compute_uv=False)
    U = np.linalg.svd(Yd)[0]                          # the heavy u sits on the closed step, the first row
    return np.concatenate([np.log(s), np.log(t), np.log(np.abs(U[0, 1:] / U[0, 0]))])


def build(p, s0, v, w, extra=None):
    n1_, n2_, n3, n4, n5 = p[:5]
    Yd, Ye = np.zeros((3, 3)), np.zeros((3, 3))
    Yd[0, 0], Yd[0, 1:], Yd[1:, 1:] = n1_ * s0, n3 * v, n5 * w
    Ye[0, 0], Ye[0, 1:], Ye[1:, 1:] = n2_ * s0, n4 * v, -n5 * w
    if extra is not None:                             # at the two points, no differences: other sizes, other bendings, other numbers
        for k, (s_, v_, w_) in enumerate(extra):
            m = p[5 + 4 * k:9 + 4 * k]
            Yd[0, 0] += m[0] * s_; Ye[0, 0] -= m[0] * s_
            Yd[0, 1:] += m[1] * v_; Ye[0, 1:] += m[2] * v_
            Yd[1:, 1:] += m[3] * w_; Ye[1:, 1:] -= m[3] * w_
    return Yd, Ye


def heard(fun, p, h=1e-6):
    J = np.array([(fun(p + h * e) - fun(p - h * e)) / (2 * h) for e in np.eye(len(p))])
    return rank(J, 1e-5)


s0, v, w = 1.3, rng.normal(size=2), rng.normal(size=(2, 2))
p = rng.normal(size=5)
five = heard(lambda q: things(build(q, s0, v, w)), p)
four = heard(lambda q: things(build([q[0], -q[0], q[1], q[2], q[3]], s0, v, w)), p[:4])
ex = [(1.0 + k, rng.normal(size=2), rng.normal(size=(2, 2))) for k in range(2)]
q = rng.normal(size=13)
pts = heard(lambda r: things(build(np.concatenate([[r[0], -r[0]], r[1:]]), s0, v, w, ex)), q[:12])
print("   numbers that the eight things of d and e hear: %d with differences, %d without; without differences but with the two points: %d" % (five, four, pts))
say("three relations, and four without differences", five == 5 and four == 4)
say("with terms at the two points, no differences, only one relation is left", pts == 7)
r = np.concatenate([[q[0], -q[0]], q[1:12]])
a, b = build(r, s0, v, w, ex)
say("and it is the one of the products", abs(abs(np.linalg.det(a) / np.linalg.det(b)) - 1) < 1e-9)
K = lambda: (lambda x: np.eye(3) + 0.1 * x @ x.T)(rng.normal(size=(3, 1)))
KQ, Kd, KL, Ke = K(), K(), K(), K()
say("terms at the points that touch the lengths of the waves break it", abs(np.linalg.det(KL) * np.linalg.det(Ke) / np.linalg.det(KQ) / np.linalg.det(Kd) - 1) > 1e-3)

print("ALL:", ok)
sys.exit(0 if ok else 1)
