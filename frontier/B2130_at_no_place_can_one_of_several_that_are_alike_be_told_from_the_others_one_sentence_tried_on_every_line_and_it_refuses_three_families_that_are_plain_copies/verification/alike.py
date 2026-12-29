"""B2130, P-984: the web seat's sentence, at no place can one of several that are alike be told from the others, tried on letters, families and directions.
Whole numbers but for part 5, which counts ranks.   python3 alike.py"""
import itertools, math
N = 5
def products(ns, n=N): return [s for k in ns for s in itertools.combinations(range(n), k)]
X = [x for x in itertools.product(range(-3, 4), repeat=N) if sum(x) == 0]
EVEN = products((0, 2, 4)); ODD = products((1, 3, 5))


def four_dim(states, charge):
    """the sums that four dimensions ask of one more force with this charge: the first and third power, and once and twice beside the force of the letters"""
    return (sum(charge(s) for s in states), sum(charge(s)**3 for s in states), {sum(charge(s) * sum(x[i] for i in s)**2 for s in states) for x in X}, {sum(charge(s)**2 * sum(x[i] for i in s) for s in states) for x in X})


def say(r): return "%d, %d; beside the letters' force %s and %s" % (r[0], r[1], "nothing" if r[2] == {0} else "not nothing", "nothing" if r[3] == {0} else "not nothing")


def line_twelve():
    out = []
    for k in range(N + 1):
        for e in itertools.product((1, -1), repeat=3):
            if all(sum(e[len(s) // 2] * (-1)**sum(i < k for i in s) * sum(x[i] for i in s)**p for s in EVEN) == 0 for x in X for p in (1, 3)): out.append((k,) + e)
    return out


def first_worlds(most=9, widest=12):
    """one half of the products, no letter told from another: pairs (letters, dimensions) for which the sums vanish and something charged is left"""
    good = []
    for n in range(1, most + 1):
        st = products(range(0, n + 1, 2), n); xs = [tuple(j + 1 for j in range(n - 1)) + (-n * (n - 1) // 2,), tuple((-2)**j for j in range(n - 1)) + (-sum((-2)**j for j in range(n - 1)),)]
        for D in range(2, widest + 1, 2):
            top = D // 2 + 1; ok = all(sum(sum(x[i] for i in s)**p for s in st) == 0 for x in xs for p in range(top % 2, top + 1, 2))
            w = sorted(sum(xs[1][i] for i in s) for s in st); left = n > 1 and (top % 2 == 0 or w != sorted(-q for q in w))
            if ok and left: good.append((n, D))
    return good


def ranks():
    import numpy as np
    rng = np.random.default_rng(984)
    def unitary(n): q, r = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))); return q * (np.diag(r) / abs(np.diag(r)))
    def turn():
        q, r = np.linalg.qr(rng.normal(size=(3, 3))); q = q * np.sign(np.diag(r)); q[:, 0] *= np.sign(np.linalg.det(q)); return q
    def commuting(gs): n = len(gs[0]); return int(n * n - np.linalg.matrix_rank(np.vstack([np.kron(g, np.eye(n)) - np.kron(np.eye(n), g.T) for g in gs]), tol=1e-9))
    two = [commuting([np.kron(g, g) for g in (unitary(n), unitary(n), unitary(n))]) for n in (2, 3)]; one = commuting([turn(), turn()])
    pairs = list(itertools.combinations_with_replacement(range(3), 2)); base = [np.array([[1.0 if sorted((i, j)) == list(p) else 0.0 for j in range(3)] for i in range(3)]) for p in pairs]
    M = np.vstack([np.array([(g @ s @ g.T - s).ravel() for s in base]).T for g in (turn(), turn(), turn())]); return two, one, int(6 - np.linalg.matrix_rank(M, tol=1e-9))


if __name__ == "__main__":
    t12 = line_twelve(); print("1. five letters, four dimensions: (letters taken over, signs of none, two, four) for which the sums vanish, %d of 48: %s" % (len(t12), t12))
    print("2. names of letters with a phase for all at once, as one more force. The state without letters hears nothing of names (charge: how many letters): even products %s; odd products %s" % (say(four_dim(EVEN, len)), say(four_dim(ODD, len))))
    print("   the state without letters has half of all five with the other sign (charge: twice the letters less five): even products %s" % say(four_dim(EVEN, lambda s: 2 * len(s) - N)))
    print("   the turnings among the letters themselves: %s" % ("nothing" if all(sum(sum(x[i] for i in s)**p for s in EVEN) == 0 for x in X for p in (1, 3)) else "not nothing"))
    for n in (2, 3, 4):
        ds = [d for d in itertools.product(range(-3, 4), repeat=n) if sum(d) == 0]; cubes = {len(EVEN) * sum(c**3 for c in d) for d in ds}; real = {sum(c**3 for c in d) for d in ds if sorted(d) == sorted(-c for c in d)}
        print("3. %d families that are plain copies, all turnings among them as a force: third power %s; only those that go with real lengths: %s; the phase of all: %d" % (n, "nothing" if cubes == {0} else "not nothing, as far as %d" % max(cubes), "nothing" if real == {0} else "not nothing", len(EVEN) * n))
    g = first_worlds(); print("4. letters and dimensions with something charged left and sums that vanish, up to nine and twelve: %s; first by letters %s, first by dimensions %s" % (g, g[0], min(g, key=lambda p: (p[1], p[0]))))
    two, one, curv = ranks(); print("5. rules between two letters that no change of names hears: %s parts for two and three letters; motions that leave a point and go with every turn: %d, a number; ways to be curved in three directions that tell no direction from another: %d of 6" % (two, one, curv))
