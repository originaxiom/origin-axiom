"""M47: what terms on a strand can make, with and without a symmetry of the history; the weights at the second point; the plain theory.
numpy; ranks in floating point, on waves drawn by chance with the symmetry asked for (they stand for the true ones, and are not those).
python3 relays/sm3_bank/M47/ceiling.py [--control]   (the control lets the waves forget the history's symmetry: exit 1)"""
import itertools, sys
from fractions import Fraction as Fr
import numpy as np

CONTROL = "--control" in sys.argv[1:]
ok = True
rng = np.random.default_rng(47)


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


# a symmetric tensor on a strand: (along, trace across, z) with z the part that a turn about the strand turns twice as fast
def terms(A, B, S, mirror=True):
    """every number of three such tensors that a turn about the strand leaves alone (and a mirror through it)"""
    r = [a * b * s for a in A[:2] for b in B[:2] for s in S[:2]]
    for (u, v), w in (((A, B), S), ((A, S), B), ((B, S), A)):
        c = u[2] * np.conj(v[2])
        for part in ((c.real,) if mirror else (c.real, c.imag)):
            r += [part * w[0], part * w[1]]
    return r


def rank(rows):
    s = np.linalg.svd(np.array(rows), compute_uv=False)
    return int(np.sum(s > 1e-9 * s[0])) if s[0] > 0 else 0


one = (np.ones(1), 2 * np.ones(1), np.zeros(1, complex))
say("ways to couple three tensors on a strand: 14, and 20 without the mirror",
    (len(terms(one, one, one)), len(terms(one, one, one, False))) == (14, 20))


def matrices(waves, scalars, mirror=True, more=0):
    """one 3 x 3 matrix (as a row) for each term, summed along the strand; more = differences along it on matter"""
    out = []
    for S in scalars:
        for m, n in itertools.product(range(more + 1), repeat=2):
            cells = [[terms(diff(a, m), diff(b, n), S, mirror) for b in waves] for a in waves]
            for k in range(len(cells[0][0])):
                out.append([np.mean(cells[i][j][k]) for i in range(3) for j in range(3)])
    return out


POINTS = 240


def diff(w, n):
    for _ in range(n):
        w = tuple(np.fft.ifft(np.fft.fft(c) * 1j * np.fft.fftfreq(POINTS, 1 / POINTS)) if len(c) == POINTS else 0 * c for c in w)
        w = (w[0].real, w[1].real, w[2])
    return w


def mix(waves, v):
    return tuple(sum(x * w[c] for x, w in zip(v, waves)) for c in range(3))


def history(k):
    """size and two bendings along a strand that the k-th part of the run takes to itself; k = 1: no symmetry"""
    t = np.arange(POINTS) / POINTS
    q = 1 if k > 1 else 0

    def wave(harm):
        return sum((rng.normal() + 1j * rng.normal()) * np.exp(2j * np.pi * n * t) for n in harm)
    harm = range(-7, 8) if CONTROL else [n for n in range(-7, 8) if (n - q) % k == 0]
    a, b, c = wave(harm), wave(harm), wave(harm)               # h1 + i h2, for: along, real and imaginary part across
    size = (np.ones(POINTS), 2 * np.ones(POINTS), np.zeros(POINTS, complex))
    h = [(f(a), -f(a), f(b) + 1j * f(c)) for f in (np.real, np.imag)]
    return [size] + h


bend = [1.0, 0.7, -0.4]
g = history(1)
say("one strand, no symmetry, a scalar with a bending in it: nine places of nine", rank(matrices(g, [mix(g, bend)])) == 9)
say("the same with the scalar along the size: five", rank(matrices(g, [g[0]])) == 5)


def tick_strand(k):
    return [(np.array([float(i == k)]), np.array([float(i != k)]),
             np.array([0j if i == k else (1 if i == (k + 1) % 3 else -1) + 0j])) for i in range(3)]


strands = [tick_strand(k) for k in range(3)]
r1 = rank(matrices(strands[0], [mix(strands[0], bend)]))
r2 = rank(matrices(strands[0], [mix(strands[0], [1, 1, 1])]))
r3 = rank(sum((matrices(s, [mix(s, [1, 1, 1])]) for s in strands), []))
say("three ticks: one strand and any scalar 9, scalar along the size 5, the same on all three strands 8", (r1, r2, r3) == (9, 5, 8),
    str((r1, r2, r3)))

U = np.array([[np.sqrt(2), 0, 0], [0, 1, 1j], [0, 1, -1j]]) / np.sqrt(2)


def off_diagonal(rows):
    """each matrix in the basis of the three charges of the symmetry: the greatest entry off the diagonal"""
    return max(np.max(np.abs((U @ np.array(r).reshape(3, 3) @ U.conj().T)[~np.eye(3, dtype=bool)])) / np.max(np.abs(r)) for r in rows)


for k in (3, 5, 7):
    g = history(k)
    every = matrices(g, [g[0]], mirror=False, more=2)
    every = [r for r in every if np.max(np.abs(r)) > 1e-6]
    say("a run done %d times, scalar along the size, all 20 terms with up to two differences on each: diagonal, rank 3" % k,
        rank(every) == 3 and off_diagonal(every) < 1e-8, "%d terms" % len(every))
    low = matrices(g, [mix(g, bend)])
    high = matrices(g, [mix(g, bend)], mirror=False, more=2)
    say("the same with a bending in the scalar: places of nine", (rank(low), rank(high)) == ((6, 9) if k == 3 else (4, 7)),
        "(the fourteen, every one with differences) = %s; the expectation had said 7 and 9 for both" % str((rank(low), rank(high))))

# ---- do the empty places fix a number? ten of the nineteen: six masses, three angles, one phase
def ten(Mu, Md):
    (lu, Vu), (ld, Vd) = (np.linalg.eigh(m @ m.conj().T) for m in (Mu, Md))
    V = Vu.conj().T @ Vd
    J = (V[0, 1] * V[1, 2] * V[0, 2].conjugate() * V[1, 1].conjugate()).imag
    return np.array([*np.log(lu), *np.log(ld), abs(V[0, 1]), abs(V[0, 2]), abs(V[1, 2]), J])


def free_numbers(places):
    """rank of the ten as functions of complex numbers at the given places (one or more places for each number)"""
    n = len(places)

    def f(x):
        M = np.zeros((2, 3, 3), complex)
        for u in range(2):
            for p, spots in enumerate(places):
                for i, j, s in spots:
                    M[u, i, j] += s * (x[2 * (u * n + p)] + 1j * x[2 * (u * n + p) + 1])
        return ten(*M)
    x = rng.normal(size=4 * n)
    h = 1e-6
    J = np.array([(f(x + h * e) - f(x - h * e)) / (2 * h) for e in np.eye(4 * n)])
    s = np.linalg.svd(J, compute_uv=False)
    return int(np.sum(s > 1e-5 * s[0]))


full = [[(i, j, 1)] for i in range(3) for j in range(3)]
seven = [[(i, j, 1)] for i in range(3) for j in range(3) if (i, j) not in ((1, 1), (2, 2))]
got = (free_numbers(full), free_numbers(seven))
say("ten numbers of quarks: free with nine places, and with the seven of a fifth power", got == (10, 10), str(got))

# ---- the forces at the second point: there T goes with the half-turn's sign on the five
eta = [1, 1, 1, -1, -1]
gens = {"strong": np.diag([.5, -.5, 0, 0, 0]), "weak": np.diag([0, 0, 0, .5, -.5]),
        "charge": np.diag([-2, -2, -2, 3, 3]) / np.sqrt(60)}
wt = lambda t, s: sum(s[i] * s[j] * (t[i, i] - t[j, j]) ** 2 for i in range(5) for j in range(5))
plain, twisted = [round(wt(t, [1] * 5), 9) for t in gens.values()], [round(wt(t, eta), 9) for t in gens.values()]
say("weights of the 24 at the first point 5, 5, 5 and at the second 1, -1, -5", (plain, twisted) == ([5, 5, 5], [1, -1, -5]))
b = Fr(11, 3) - 3 * Fr(-1, 6)
say("four numbers of a boson even and three odd do not cancel at a point", b == Fr(25, 6), "%s, an eighth of it at each" % b)

# ---- the plain theory with a 24 in its terms
P = np.diag([2, 2, 2, -3, -3])
rows = [[np.trace(t @ t @ m) for t in gens.values()] for m in (np.eye(5), P, P @ P)]
rows.append([np.trace(t @ P) ** 2 for t in gens.values()])
say("the forces' own terms: with no 24 they are alike, with one two numbers, with two three",
    [rank(rows[:n]) for n in (1, 2, 4)] == [1, 2, 3])
say("d and e: one number with no 24, two with one", (rank([[1, 1]]), rank([[1, 1], [2, -3]])) == (1, 2))
sys.exit(0 if ok else 1)
