"""M199, question 1: how many numbers does the law keep for the tens, whatever the force does, and how many things without weight are left over when all three families have weight from pairs?
A number is kept for each table on (the history's own spin) x (what tells the families apart) that comes back to itself on every way round the room; the force does not see these labels.
python3 kept_numbers.py      --control: ways that only turn about one line"""
import itertools, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); I2 = np.eye(2); PAULI = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
SPIN1 = [np.array([[-1j * ((i, j, k) in ((0, 1, 2), (1, 2, 0), (2, 0, 1))) + 1j * ((i, j, k) in ((0, 2, 1), (2, 1, 0), (1, 0, 2))) for k in range(3)] for j in range(3)]) for i in range(3)]
def turning(g):
    """what is left of a motion of the saddle when it is carried back along the straight way: a turning, for the spin (2 x 2) and for a direction (3 x 3)"""
    w, v = np.linalg.eigh(g @ g.conj().T); k = v @ np.diag(w ** -.5) @ v.conj().T @ g; return k, np.array([[np.trace(PAULI[i] @ k @ PAULI[j] @ k.conj().T).real / 2 for j in range(3)] for i in range(3)])
def tables(ways, also=()):
    """how many tables X have way X = X way for all ways (and for the further things)"""
    n = len(ways[0]); Q = np.zeros((n * n, n * n), complex)
    for r in itertools.chain(ways, also): M = np.kron(r, np.eye(n)) - np.kron(np.eye(n), r.T); Q += M.conj().T @ M
    w = np.linalg.eigvalsh(Q); k = int((w < 1e-8).sum()); assert w[k] > 1e-3, w[:k + 2]; return k
SIGNS = [(1, 0), (0, 1), (1, 1)]; BAD = "--control" in sys.argv
def counts(ways):
    """ways: (spin turning, direction turning, how often a and b are gone round)"""
    sign = tables([np.kron(k, np.diag([(-1.) ** (q[0] * e[0] + q[1] * e[1]) for q in SIGNS])) for k, _, e in ways]); d = [np.kron(k, R) for k, R, _ in ways]; alone = tables(d, [np.kron(I2, L) for L in SPIN1]); assert BAD or alone == tables(d, [np.kron(L, np.eye(3)) for L in PAULI]); return sign, tables(d), alone          # the direction heard without the spin, or the spin without the direction: the same
def left_over(kept):
    """kept = how many families each kept number has. Over all patterns of pairs: how many families get a weight, and how many broken numbers there are, less the one that the weak force takes up"""
    kind = [k for k, n in enumerate(kept) for _ in range(n)]; n = len(kind); all_ = [(i, j) for i in range(n) for j in range(i, n)]; best, own = {}, {}
    rng = np.random.default_rng(1); W = rng.normal(size=(n, n)); W = W + W.T
    for bits in range(1, 2 ** len(all_)):
        pairs = [p for b, p in enumerate(all_) if bits >> b & 1]; M = np.zeros((n, n))
        for i, j in pairs: M[i, j] = M[j, i] = W[i, j]
        w = int(np.linalg.matrix_rank(M)); r = int(np.linalg.matrix_rank(np.array([[(kind[i] == k) + (kind[j] == k) for k in range(len(kept))] for i, j in pairs]))) - 1; best[w] = min(best.get(w, 9), r)
        if all(kind[i] == kind[j] for i, j in pairs): own[w] = min(own.get(w, 9), r)
    return own, best
if BAD:
    z = [(np.diag(np.exp([.5j * a, -.5j * a])), np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]]), e) for a, e in ((.7, (1, 0)), (1.9, (0, 1)), (2.6, (1, 1)))]; c = counts(z); print("ways that only turn about one line keep: with signs %d, with a direction %d, heard alone %d" % c); sys.exit(1 if c != (3, 2, 1) else 0)
flat = [(1j * PAULI[i], np.diag([1. if j == i else -1. for j in range(3)]), e) for i, e in enumerate(SIGNS)]
# on three ticks the three signs are the three that a direction takes: a half turn about step i leaves the label i and changes the two others
own = [(1j * PAULI[i], np.diag([1. if j == i else -1. for j in range(3)]), None) for i in range(3)]; d = [np.kron(k, R) for k, R, _ in own]; print("three ticks, flat: %d tables for a direction, which is there the same as the three signs; heard alone %d" % (tables(d), tables(d, [np.kron(I2, L) for L in SPIN1])))
rooms, seen, keeps = json.load(open(os.path.join(HERE, "..", "sm_M197_P1008", "shapes65.json"))), {}, 0
for o in rooms:
    x, y, z = [complex(*v) for v in o["X"]]; u = (z + np.sqrt(z * z - 4 + 0j)) / 2; A, B = np.array([[x, -1], [1, 0]], complex), np.array([[0, u], [-1 / u, y]], complex); g = {"a": (A, (1, 0)), "b": (B, (0, 1)), "A": (np.linalg.inv(A), (-1, 0)), "B": (np.linalg.inv(B), (0, -1))}; ways = []
    for n in (1, 2, 3):
        for w in itertools.product("abAB", repeat=n):
            if any(p != q and p.lower() == q.lower() for p, q in zip(w, w[1:])): continue
            M, e = np.eye(2, dtype=complex), np.zeros(2, int)
            for c in w: M, e = M @ g[c][0], e + g[c][1]
            ways.append((*turning(M), e))
    m = np.eye(2, dtype=int)
    for n in o["run"]: m = m @ np.array([[n, 1], [1, 0]])
    all_signs = bool(((m - np.eye(2, dtype=int)) % 2 == 0).all()); c = counts(ways); keeps += all_signs; k = (c[0] if all_signs else "-", c[1], c[2]); seen[k] = seen.get(k, 0) + 1
print("rooms %d, of them %d keep all three signs. (tables with signs, with a direction, with a direction that hears the curving alone): rooms" % (len(rooms), keeps))
for k, n in sorted(seen.items(), key=str): print("  %s: %d" % (k, n))
print("left over at the least, if so many families get a weight from pairs; first: every pair stays within a label; then: any pattern")
for name, kept in (("three signs", (1, 1, 1)), ("a direction: one and two", (1, 2)), ("one number for all three", (3,)), ("four families, four signs", (1, 1, 1, 1))):
    own, best = left_over(kept); print("  %-26s %s | %s" % (name, "  ".join("%d families: %d" % x for x in sorted(own.items())), "  ".join("%d families: %d" % x for x in sorted(best.items()))))
