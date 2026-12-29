"""M105: what alike has to mean, and which turnings of the label a history leaves.  Own code.
python3 one_choice.py [--control]   (the control carries the label along a history that does not bend at all, as plain copies are: exit 1)"""
import itertools, sys
import numpy as np
CONTROL = "--control" in sys.argv
rng = np.random.default_rng(5)
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


# ------------------------------------------------ 1. alike
def E(n, i, j):
    m = np.zeros((n, n), complex); m[i, j] = 1
    return m


def turns(kind, n):
    """hermitian turnings"""
    anti = [1j * (E(n, i, j) - E(n, j, i)) for i in range(n) for j in range(i)]
    sym = [E(n, i, j) + E(n, j, i) for i in range(n) for j in range(i)]
    diag = [E(n, i, i) - E(n, i + 1, i + 1) for i in range(n - 1)]
    if kind == "lengths": return anti
    if kind == "all": return anti + sym + diag + [np.eye(n, dtype=complex)]
    if kind == "all but the phase": return anti + sym + diag
    if kind == "area":                              # T^t J + J T = 0
        J = np.kron(np.array([[0, 1], [-1, 0]]), np.eye(n // 2))
        B = anti + sym + diag
        A = np.array([(b.T @ J + J @ b).ravel() for b in B]).T
        A = np.vstack([A.real, A.imag])
        u, s, v = np.linalg.svd(A)
        r = int((s > 1e-9).sum())
        return [sum(c * b for c, b in zip(row, B)) for row in v[r:]]


def reach(G, n, what):
    """does the set take any mixture to any other? (a compact set does if it moves a mixture in every direction there is)"""
    if not G: return n == 1 and what != "with phase"
    v = rng.normal(size=n) + (0 if what == "real" else 1j * rng.normal(size=n))
    v = v / np.linalg.norm(v)
    M = np.array([1j * (g @ v) for g in G])
    if what == "up to phase": M = M - np.outer(M @ v.conj(), v)
    R = np.hstack([M.real, M.imag])
    need = {"real": n - 1, "with phase": 2 * n - 1, "up to phase": 2 * n - 2}[what]
    return int(np.linalg.matrix_rank(R, 1e-9)) == need


cube = lambda G, n: 0.0 if not G else max(abs(np.trace(np.linalg.matrix_power(sum(c * g for c, g in zip(rng.normal(size=len(G)), G)), 3)).real) for _ in range(4))
one_ = lambda G: 0.0 if not G else max(abs(np.trace(g).real) for g in G)
print("1. which set of names takes any mixture to any other, for n things (waves in the set)")
least = {}
for what in ("real", "with phase", "up to phase"):
    for n in range(1, 7):
        can = []
        for kind in ("lengths", "area", "all but the phase", "all"):
            if kind == "area" and n % 2: continue
            if what == "real" and kind != "lengths": continue
            G = turns(kind, n)
            if reach(G, n, what): can.append((len(G), kind, one_(G) < 1e-9 and cube(G, n) < 1e-9))
        least[what, n] = min(can) if can else None
    print("   %-12s" % what, {n: least[what, n] for n in range(1, 7)})
say("complex, up to a phase, least: 1 asks nothing, 2, 4, 6 pass, 3 and 5 copies do not", [least["up to phase", n][2] for n in range(1, 7)] == [True, True, False, True, False, True] and least["up to phase", 1][0] == 0)
say("the least for five is the 24", least["up to phase", 5][0] == 24)


def letters(G):
    """sums over the sixteen: products of 0, 2, 4 of five letters"""
    P = [S for k in (0, 2, 4) for S in itertools.combinations(range(5), k)]
    worst = 0
    for _ in range(3):
        T = sum(c * g for c, g in zip(rng.normal(size=len(G)), G))
        e = np.linalg.eigvalsh(T)
        w = np.array([sum(e[list(S)]) for S in P])
        worst = max(worst, abs(w.sum()), abs((w ** 3).sum()))
    return worst < 1e-8


print("   the same choices on both sides:")
rows = {}
for what, size in itertools.product(("real", "with phase", "up to phase"), ("least", "largest")):
    big = {"real": "lengths", "with phase": "all", "up to phase": "all but the phase"}[what]
    pick = lambda n: (least[what, n][1] if size == "least" else big)
    Gs = {n: turns(pick(n), n) for n in (1, 2, 3, 4, 5)}
    if what == "real": Gs[1] = []
    fine = {n: one_(Gs[n]) < 1e-9 and cube(Gs[n], n) < 1e-9 for n in (1, 2, 3, 4)}
    rows[what, size] = (len(Gs[5]), letters(Gs[5]), fine)
    print("     %-12s %-8s letters: %2d waves, sums %s; copies that pass: %s" % (what, size, len(Gs[5]), "vanish" if letters(Gs[5]) else "do not", [n for n in fine if fine[n]]))
good = [k for k, (w, s, f) in rows.items() if w == 24 and s and f[1] and not f[3]]
print("   what gives 24 for the letters, leaves one family free and refuses three:", good)
say("only where a phase is no new name", {k[0] for k in good} == {"up to phase"})

# ------------------------------------------------ 2. which turnings of the label alone go with the carrying
def left(carry, group=False):
    """complex 3 x 3 matrices that go with all that the way round does to the label"""
    A = [np.kron(np.eye(3), c.T) - np.kron(c, np.eye(3)) for c in carry]
    A = np.vstack(A) if A else np.zeros((1, 9))
    s = np.linalg.svd(A)[1]
    return 9 - int((s > 1e-9).sum())


L = [np.array([[0, 0, 0], [0, 0, -1], [0, 1, 0]], float), np.array([[0, 0, 1], [0, 0, 0], [-1, 0, 0]], float), np.array([[0, -1, 0], [1, 0, 0], [0, 0, 0]], float)]


def bending(K):
    """what an evenly curved space (curvature K) does to a direction carried round a small square: R(x, y) z = K ((y.z) x - (x.z) y)"""
    e = np.eye(3)
    return [K * (np.outer(e[i], e[j]) - np.outer(e[j], e[i])) for i in range(3) for j in range(i)]


d = lambda *x: np.diag(np.array(x, float))
third = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], float)
cases = {"curved evenly, either way": bending(-1.0), "round": bending(1.0), "three ticks, flat": [d(1, -1, -1), d(-1, 1, -1)], "one tick, flat, with an axis": [third],
         "three signs on the records": [d(1, -1, -1), d(-1, 1, -1)], "plain copies": []}
if CONTROL: cases["curved evenly, either way"] = bending(0.0)
print("2. turnings of the label alone that are left (complex; one of them is the common phase)")
res = {}
for nm, c in cases.items():
    res[nm] = left(c)
    print("   %-30s %d" % (nm, res[nm]))
say("on a curved history nothing but the common phase", res["curved evenly, either way"] == 1 and res["round"] == 1)
say("on three ticks three phases, on plain copies all nine", res["three ticks, flat"] == 3 and res["plain copies"] == 9)
# a history of unlike lengths, curved in one plane only: a surface times a step
flatstep = [bending(-1.0)[0]]
print("   curved in one plane only: %d" % left(flatstep))
# ------------------------------------------------ 3. what is left as names at each place if the label is turned by what turns space
G = [np.kron(np.eye(16), 1j * l) for l in L]
c = max(abs(np.trace(np.linalg.matrix_power(sum(x * g for x, g in zip(rng.normal(size=3), G)), 3))) for _ in range(4))
say("the turnings that carry the label add up by themselves", c < 1e-8)
print("ALL:", ok)
sys.exit(0 if ok else 1)
