"""Three ticks: can the history's own shape, with a doublet, mix the three families? Own code, numbers by chance (seed fixed).
python3 relays/sm3_bank/thoughts/can_the_shape_mix.py [--control]   (the control lets something tell the two steps beside the axis apart: exit 1)"""
import itertools, sys
import numpy as np

CONTROL = "--control" in sys.argv[1:]
rng = np.random.default_rng(3)
ok = True


def say(name, good, note=""):
    global ok
    ok = ok and bool(good)
    print("%s: %s%s" % (name, bool(good), ("; " + note) if note else ""))


half = [np.array(m, dtype=complex) / 2 for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
lc = lambda a, b, c: (a - b) * (b - c) * (c - a) / 2
one = [np.array([[-1j * lc(a, b, c) for c in range(3)] for b in range(3)]) for a in range(3)]
I2, I3 = np.eye(2), np.eye(3)


def on(ops):
    M = np.ones((1, 1))
    for o in ops:
        M = np.kron(M, o)
    return M


# ------------------------------------------------ 1. the shape
sg = [(1, -1, -1), (-1, 1, -1), (-1, -1, 1)]          # the records' half turns on the three directions
same = [(i, j) for i in range(3) for j in range(i, 3) if all(g[i] * g[j] == 1 for g in sg)]
say("a change of shape that is the same everywhere is a change of the three lengths and nothing else", same == [(0, 0), (1, 1), (2, 2)])

# ------------------------------------------------ 2. matter at a place: space 1/2, own spin 1/2, direction 1 (twelve numbers); the waves are the same everywhere
turn = [on([a, I2, I3]) + on([I2, a, I3]) + on([I2, I2, t]) for a, t in zip(half, one)]
expm = lambda A: (lambda w, V: V @ np.diag(np.exp(-1j * w)) @ V.conj().T)(*np.linalg.eigh(A))
g = [expm(np.pi * A) for A in turn]


def waves(axis):
    """states on which every half turn about step k gives the sign of the records (axis None: no sign)"""
    R = np.vstack([gk - (1 if axis is None or k == axis else -1) * np.eye(12) for k, gk in enumerate(g)])
    s, vt = np.linalg.svd(R)[1:]
    return vt[(s > 1e-9).sum():].conj()


U, Q = waves(None), waves(0)
say("three light waves without the sign, three with it", U.shape[0] == 3 and Q.shape[0] == 3)
D = [on([I2, I2, np.diag(np.eye(3)[i])]) for i in range(3)]


def by_direction(W):                                  # a basis in which each wave carries one direction
    out = []
    for i in range(3):
        u, s, vt = np.linalg.svd(W.conj() @ D[i] @ W.T)
        out.append(vt[0].conj() @ W if abs(s[0] - 1) < 1e-9 else None)
    return np.array(out)


U, Q = by_direction(U), by_direction(Q)

# ------------------------------------------------ 3. the laws at a place: two of matter and one of what gives mass, a direction (the step)
H = np.array([1.0, 0.0, 0.0])
TELL = np.eye(12) + 0.4 * on([I2, I2, np.diag([0.0, 1.0, -1.0])])     # what would tell the two steps apart


def laws(apart):
    """all ways to join matter, matter and the step, with the direction of matter turned by itself (apart) or only all together"""
    A = [on([a, I2, I3]) + on([I2, a, I3]) for a in half]
    B = [on([I2, I2, t]) for t in one]
    E = np.eye(12)
    gens = []
    for k in range(3):
        a = on([A[k], E, I3]) + on([E, A[k], I3]) + on([E, E, one[k]])
        b = on([B[k], E, I3]) + on([E, B[k], I3])
        gens += [a, b] if apart else [a + b]
    M = sum(x.conj().T @ x for x in gens)             # what no turn changes: the null space
    w, V = np.linalg.eigh(M)
    return V[:, w < 1e-8].T.conj()


def tables(L, tell=False):
    """each law's table between Q (rows) and U (columns); for two tens the part that is alike in both (a doublet of the 5), and the part that changes sign (of the 45)"""
    T = L.reshape(-1, 12, 12, 3) @ H
    if tell:
        T = np.concatenate([T, TELL @ T @ TELL])
    f = lambda X: np.einsum("ax,nxy,by->nab", Q, X, U)
    return f(T), f(T + T.transpose(0, 2, 1)), f(T - T.transpose(0, 2, 1))


def rank(X):
    s = np.linalg.svd(X.reshape(len(X), -1), compute_uv=False)
    return int((s > 1e-9).sum())


pick = lambda X: np.tensordot(rng.normal(size=len(X)) + 1j * rng.normal(size=len(X)), X, 1)
arrow = lambda a, b: abs(np.linalg.det(a @ a.conj().T @ b @ b.conj().T - b @ b.conj().T @ a @ a.conj().T))
res = {}
for apart in (True, False):
    L = laws(apart)
    d, u5, u45 = tables(L, CONTROL)
    Yd = pick(d)
    r = res[apart] = dict(all=list(d) + list(u5) + list(u45), pairs=[(pick(u5), Yd), (pick(u45), Yd), (pick(u5) + pick(u45), Yd + pick(d))])
    r["off"] = max(abs(X[i, j]) for X in r["all"] for i in range(3) for j in range(3) if i != j)
    sv = lambda X: np.round(np.linalg.svd(X, compute_uv=False), 3)
    print("   direction turned %s: %d ways to join; numbers: d and e %d, u with a doublet of the 5 %d, of the 45 %d; masses by chance: d %s, u %s and %s" % (
        "by itself" if apart else "only together with space", len(L), rank(d), rank(u5), rank(u45), sv(Yd), sv(r["pairs"][0][0]), sv(r["pairs"][1][0])))
say("a law that does not hear the direction: like with like, no mixing", res[True]["off"] < 1e-9)
say("a law that joins it with space mixes, with one doublet and nothing new", res[False]["off"] > 1e-2)

# ------------------------------------------------ 4. the quarter turn
q = expm(np.pi / 2 * turn[0])
RU, RQ = U.conj() @ q @ U.T, Q.conj() @ q @ Q.T
say("a quarter turn about the axis takes the light waves into light waves", np.allclose(RU @ RU.conj().T, np.eye(3)) and np.allclose(RQ @ RQ.conj().T, np.eye(3)))
eu, eq = np.round(np.sort_complex(np.linalg.eigvals(RU)), 6), np.round(np.sort_complex(np.linalg.eigvals(RQ)), 6)
print("   it does to them:", eu, eq)
w, V = np.linalg.eig(RQ)
single = [i for i in range(3) if sum(abs(w[i] - x) < 1e-6 for x in w) == 1]
say("two are alike under it and one is not", len(single) == 1)
P = np.outer(V[:, single[0]], V[:, single[0]].conj())
part = 0
for X in res[False]["all"]:
    M = X.conj() @ X.T
    part = max(part, abs(P @ M - M @ P).max())
say("so the one stays by itself, for u, d and e and every law: two families mix and never three", part < 1e-9)
say("and there is no arrow: doublet of the 5, of the 45, or both", all(arrow(a, b) < 1e-9 for a, b in res[False]["pairs"]))

# ------------------------------------------------ 5. what would do it
d, u5, u45 = tables(laws(False), True)
js = [arrow(pick(u), pick(d)) for u in (u5, u45)]
print("5. If something tells the two steps apart: the arrow's number is %.2g (5) and %.2g (45), by chance" % tuple(js))
say("then all three mix, and there is room for an arrow with one doublet", min(js) > 1e-9)
d, u5, u45 = tables(laws(True), True)
say("but not if the law does not hear the direction", max(arrow(pick(u), pick(d)) for u in (u5, u45)) < 1e-9)
print("ALL:", ok)
sys.exit(0 if ok else 1)
