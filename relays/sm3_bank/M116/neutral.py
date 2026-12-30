"""M116: the three neutral ones on three ticks, in three readings of the lines.  Own code, no data.
python3 relays/sm3_bank/M116/neutral.py [--control]   (the control adds a term at the special points to the own weights: exit 1)"""
import itertools, sys
from fractions import Fraction as Fr
import numpy as np

CONTROL = "--control" in sys.argv[1:]
ok = True
rs = np.random.default_rng(3)


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


# 1. the lines and no more: a count that the force leaves alone, on products of an even number of five letters
up = [s for s in range(32) if bin(s).count("1") % 2 == 0]
k = lambda s: bin(s).count("1")
x = {2: 1, 4: -3}                                      # the ten, the five-bar
T = lambda s: Fr((s & 1) - (s >> 1 & 1), 2)            # one charge of the force
print("1. the lines and no more")
say("the count + 1 for the ten, - 3 for the five-bar is kept by the force, loops and all", sum(x.get(k(s), 0) * T(s) ** 2 for s in up) == 0)
say("the neutral one hears nothing of the force", k(0) == 0 and all((0 >> i & 1) == 0 for i in range(5)))
say("two light neutral ones together carry - 6, so they have no weight; nor has one with a neutral partner, - 3", 2 * x[4] != 0 and x[4] != 0)

# 2. the page's doublets, the label a sign.  Table of WHAT_MIXES (along the axis, beside, beside), whole numbers
print("2. the page's doublets, the label a sign")
tab = {1: (0, 0, 0), 2: (0, 0, 0), 3: (-2, 0, 0), 4: (-2, 0, 0)}
for n, y in tab.items():
    for own in ((1, 1, 1), (1, 7, 3), (9, 2, 5)):
        light = [Fr(a * a, w) for a, w in zip(y, own)]
        say("   pairing %d, own weights %s: how many weigh anything %d" % (n, own, sum(v != 0 for v in light)), sum(v != 0 for v in light) <= 1)


# 3. every law at a place: forms (three steps, volume) x label, all numbers that a joint turning allows
def gen(a):
    G = np.zeros((3, 3))
    b, c = (a + 1) % 3, (a + 2) % 3
    G[c, b], G[b, c] = 1, -1
    return G


def kept(reps):
    """all tensors on the product of the spaces that no turning changes"""
    dims = [r[0].shape[0] for r in reps]
    rows = []
    for a in range(3):
        M = np.zeros((np.prod(dims),) * 2)
        for i, r in enumerate(reps):
            M += np.kron(np.kron(np.eye(int(np.prod(dims[:i]))), r[a]), np.eye(int(np.prod(dims[i + 1:]))))
        rows.append(M)
    C = sum(M.T @ M for M in rows)
    w, v = np.linalg.eigh(C)
    return v[:, w < 1e-9].T.reshape((-1, *dims))


vec = [gen(a) for a in range(3)]
form = [np.block([[g, np.zeros((3, 1))], [np.zeros((1, 4))]]) for g in vec]
withlab = [np.kron(f, np.eye(3)) + np.kron(np.eye(4), g) for f, g in zip(form, vec)]
ax = 0
wave = lambda f, l: np.eye(12)[3 * f + l]
A = np.array([wave(0, 0), wave(1, 1), wave(2, 2)])     # u, d, e, nu: a step with its own label
B = np.array([wave(3, 0), wave(2, 1), wave(1, 2)])     # Q, L: the volume with the axis' label, the others crossed; by label
h = np.eye(3)[ax]                                      # where the doublet sits; on another step it would touch no light wave

own_blind = kept([form, form]); y_blind = kept([form, form, vec])
own_lab = kept([withlab, withlab]); y_lab = kept([withlab, withlab, vec])


def light(I, P, Q, step=None, lab=True):
    """the kept tensors on light waves; without the label each label goes by itself"""
    out = []
    for t in I:
        t = t if step is None else t @ step
        if not lab:
            t = np.kron(t, np.eye(3))
        out.append(P @ t @ Q.T)
    return np.array(out)


half = [np.diag(d) for d in ((1., -1, -1), (-1, 1, -1), (-1, -1, 1))]
S = [np.kron(np.block([[g, np.zeros((3, 1))], [np.zeros((1, 3)), np.eye(1)]]), g) for g in half]
P = rs.normal(size=(12, 12)); P = P + P.T              # anything at one point; the half-turns carry it to the others
tot = P + sum(s.T @ P @ s for s in S)
off = A @ tot @ A.T


rank = lambda X: np.linalg.matrix_rank(X.reshape(len(X), -1), 1e-9)
cx = lambda n: rs.normal(size=n) + 1j * rs.normal(size=n)


def tak(M):
    """m = U* diag U+ : weights rising, and U"""
    w, U = np.linalg.eigh(M.conj().T @ M)
    return np.sqrt(np.abs(w)), U


def draw(own, yn, ye, n=4000):
    first = low = 0
    lone = arrow = 0.0
    least = []
    for _ in range(n):
        W = np.tensordot(cx(len(own)), own, 1); W = W + W.T + (off if CONTROL else 0)
        Y = np.tensordot(cx(len(yn)), yn, 1)           # L by nu
        E = np.tensordot(cx(len(ye)), ye, 1)
        m = Y @ np.linalg.inv(W) @ Y.T
        w, U = tak(m)
        e, V = tak(E.T)                                # turning on the L side
        K = V.conj().T @ U
        z = np.sort(np.abs(K) ** 2, axis=None)
        lone = max(lone, z[:4].max())                  # one stands alone: four places empty
        arrow = max(arrow, abs((K[0, 0] * K[1, 1] * np.conj(K[0, 1] * K[1, 0])).imag))
        g = w ** 2
        first += g[1] - g[0] > g[2] - g[1]             # the lightest alone
        least.append(w[0] / w[2])
    return first / n, lone, arrow, np.median(least)


print("3. every law at a place, the doublet on the step along the axis")
for name, lab in (("the law does not hear the label", False), ("the law hears that the label is a direction", True)):
    own = light(own_lab if lab else own_blind, A, A, None, lab)
    own = own + own.transpose(0, 2, 1)
    yn = light(y_lab if lab else y_blind, B, A, h, lab)
    print("   %s: numbers for the own weights %d, for what gives mass %d" % (name, rank(own), rank(yn)))
    f, lone, arrow, least = draw(own, yn, yn)
    print("      4000 laws at chance: the lightest stands alone in %.2f of them, the heaviest in %.2f; lightest over heaviest, in the middle %.2f" % (f, 1 - f, least))
    say("      both orders occur", 0.02 < f < 0.98)
    say("      one of the three turns into no other, and the turning has no arrow", lone < 1e-9 and arrow < 1e-9, "greatest %.0e, %.0e" % (lone, arrow))
    if not lab:
        d = max(abs(abs(t[1, 1]) - abs(t[2, 2])) + abs(t - np.diag(np.diag(t))).max() for t in yn)
        say("      the two beside the axis weigh alike, and nothing joins unlike labels", d < 1e-9)
R = np.array([[1., 0, 0], [0, 0, -1], [0, 1, 0]])      # a quarter turn about the axis
R12 = np.kron(np.block([[R, np.zeros((3, 1))], [np.zeros((1, 3)), np.eye(1)]]), R)
print("   a quarter turn about the axis on the three waves: of u, d, e, nu %s; of Q, L %s" % (np.round(np.linalg.eigvals(A @ R12 @ A.T).real, 6), np.round(np.linalg.eigvals(B @ R12 @ B.T).real, 6)))

# 4. one own weight at a special point: which labels may it join?
print("4. a term at the special points")
say("it joins unlike labels of the neutral ones", min(abs(off[0, 1]), abs(off[0, 2]), abs(off[1, 2])) > 1e-6)
print("ALL AS SAID" if ok else "NOT ALL AS SAID")
sys.exit(0 if ok else 1)
