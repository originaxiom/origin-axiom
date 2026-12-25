"""M45: what carries a spin over an odd history, for one spinor and for two. numpy; matrices of small whole numbers, ranks in floating point.
python3 relays/sm3_bank/M45/hand.py [--control]   (the control lets the history's own spin out: exit 1)"""
import itertools, sys
import numpy as np

CONTROL = "--control" in sys.argv[1:]
ok = True
s1, s2, s3 = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)
one = np.eye(2)
PAULI = [s1, s2, s3]


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


def kr(*m):
    r = np.eye(1)
    for a in m:
        r = np.kron(r, a)
    return r


def further(D):
    """D gammas, the first with square -1 (the time), and their hand"""
    n = D // 2
    g = [kr(*([s3] * k + [s] + [one] * (n - k - 1))) for k in range(n) for s in (s1, s2)]
    hand = kr(*([s3] * n))
    return [1j * g[0]] + g[1:], hand


def whole(D, sign=1):
    g, hand = further(D)
    return [np.kron(a, one) for a in g] + [sign * np.kron(hand, p) for p in PAULI], np.kron(hand, one)


def turn(q):
    """the turn of three directions with quaternion q (whole numbers), and its lift, not normed"""
    a, b, c, d = q
    U = a * one - 1j * (b * s1 + c * s2 + d * s3)
    n = a * a + b * b + c * c + d * d
    R = np.array([[np.trace(PAULI[i] @ U @ PAULI[j] @ U.conj().T).real / 2 for j in range(3)] for i in range(3)]) / n
    return R, U / np.sqrt(n)


def carriers(G1, G2, R, e):
    """all C with C G1_a = e (sum_b R_ba G2_b) C"""
    N = len(G1[0])
    rows = [np.kron(np.eye(N), G1[a].T) - e * np.kron(sum(R[b, a] * G2[b] for b in range(len(G2))), np.eye(N))
            for a in range(len(G1))]
    M = sum(r.conj().T @ r for r in rows)
    w, v = np.linalg.eigh(M)
    return [v[:, k].reshape(N, N) for k in range(N * N) if w[k] < 1e-9]


def like(A, B):
    A, B = A.ravel(), B.ravel()
    return abs(abs(np.vdot(A, B)) - np.linalg.norm(A) * np.linalg.norm(B)) < 1e-8


# ---- 1. Theorem 1
turns = [(1, 0, 0, 0), (0, 1, 0, 0), (1, 1, 1, 1), (1, 2, 0, -1), (3, -1, 2, 1)]
for D in (2, 4, 6):
    G, hand = whole(D)
    good = alone = 0
    for q in turns if D < 6 else turns[:3]:
        Q, U = turn(q)
        R = np.eye(D + 3)
        R[D:, D:] = -Q
        plus, minus = carriers(G, G, R, 1), carriers(G, G, R, -1)
        good += len(plus) == 0 and len(minus) == 1 and like(minus[0], hand @ np.kron(np.eye(2 ** (D // 2)), U))
        alone += len(minus) == 1 and like(minus[0], hand)
    say("D = %d, a time among them: one carrier, the hand times the turn's lift, and the law turns its sign" % D,
        good == (5 if D < 6 else 3), "the hand alone in %d" % alone)

# ---- 2. two unlike spinors: the motion can exchange them and the law keeps its sign
G, hand = whole(4)
Gm, _ = whole(4, -1)
R = np.diag([1.0] * 4 + [-1.0] * 3)
prod = lambda g: np.linalg.multi_dot(g)[0, 0]
say("the two spinors of seven directions are unlike", abs(prod(G) + prod(Gm)) < 1e-9 and not carriers(G, Gm, np.eye(7), 1))
say("the motion takes the one to the other and the law keeps its sign", len(carriers(G, Gm, R, 1)) == 1)

# ---- 3. the old field, a spin of four beside all the forms, is the two unlike spinors, each twice
subsets = [c for k in range(4) for c in itertools.combinations(range(3), k)]


def clifford(i):
    m = np.zeros((8, 8), complex)
    for col, c in enumerate(subsets):
        sg = (-1) ** sum(1 for x in c if x < i)
        t = tuple(x for x in c if x != i) if i in c else tuple(sorted(c + (i,)))
        m[subsets.index(t), col] = sg
    return m


g4, h4 = further(4)
degree = np.diag([(-1.0) ** len(c) for c in subsets])
old = [np.kron(a, np.eye(8)) for a in g4] + [np.kron(h4, clifford(i)) for i in range(3)]
P = np.linalg.multi_dot(old)
ev = np.linalg.eigvals(P)
T_old = np.kron(np.eye(4), degree)
split = sorted([int(np.sum(abs(ev - prod(G)) < 1e-8)), int(np.sum(abs(ev + prod(G)) < 1e-8))])
say("four times eight: the product takes both numbers, sixteen each", split == [16, 16])
say("turning the forms over exchanges the two and keeps the law", np.allclose(T_old @ P, -P @ T_old)
    and all(np.allclose(T_old @ old[a] @ T_old, (1 if a < 4 else -1) * old[a]) for a in range(7)))

# ---- 4. the waves that are the same everywhere on the two flat histories
ring = (1, 1, 1, 1)
signs = [(0, 1, 0, 0), (0, 0, 1, 0)]


def waves(gens, N):
    M = sum((g - np.eye(N)).conj().T @ (g - np.eye(N)) for g in gens)
    w, v = np.linalg.eigh(M)
    return v[:, w < 1e-9]


def hands(space, h):
    if not space.shape[1]:
        return (0, 0)
    e = np.linalg.eigvalsh(space.conj().T @ h @ space)
    return (int(np.sum(e > .5)), int(np.sum(e < -.5)))


def second(U):
    return np.eye(2) if CONTROL else U


table = {}
for name, qT in (("three ticks, no axis", (1, 0, 0, 0)), ("the tick, axis of order three", ring)):
    UT = turn(qT)[1]
    Us = [turn(q)[1] for q in signs]
    single = lambda z: [kr(np.eye(4), U, second(U)) for U in Us] + [z * kr(h4, UT, second(UT))]
    H = kr(h4, one, one)
    a = hands(waves(single(1), 16), H)
    b = hands(waves(single(-1), 16), H)
    swap = np.array([[0, 1], [1, 0]])
    two = [kr(one, np.eye(4), U, second(U)) for U in Us] + [kr(swap, np.eye(4), UT, second(UT))]
    c = hands(waves(two, 32), kr(one, h4, one, one))
    table[name] = (a, b, c)
    say("%s: one spinor (2, 0), other sign of the lift (0, 2), two unlike spinors exchanged (2, 2)" % name,
        (a, b, c) == ((2, 0), (0, 2), (2, 2)), str((a, b, c)))

# ---- 5. masses: everything without a further gamma goes with the hand, so the bar's sign is all; for two spinors not
nat = [kr(np.eye(4), one, one), sum(kr(h4, p, p) for p in PAULI), kr(h4, one, one), sum(kr(np.eye(4), p, p) for p in PAULI)]
beta = kr(g4[0], one, one)
T = kr(h4, one, one)
say("one spinor: the bar's product is odd for each of four kinds of mass, the action even",
    all(np.allclose(T.conj().T @ beta @ m @ T, -beta @ m) for m in nat)
    and all(np.allclose(T.conj().T @ beta @ kr(g, one, one) @ T, beta @ kr(g, one, one)) for g in g4)
    and all(np.allclose(T.conj().T @ beta @ kr(h4, p, one) @ T, -beta @ kr(h4, p, one)) for p in PAULI))
T2, b2 = np.kron(swap, np.eye(16)), np.kron(one, beta)
say("two spinors exchanged: a mass is allowed", np.allclose(T2 @ b2 @ T2, b2))

# ---- 6. a strand: half a turn done twice
U = turn((0, 1, 0, 0))[1]
say("half a turn done twice: -1 on one spin, 1 on the two together",
    np.allclose(U @ U, -one) and np.allclose(np.linalg.matrix_power(kr(U, second(U)), 2), np.eye(4)))
sys.exit(0 if ok else 1)
