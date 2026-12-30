"""M182, by another way: count the waves themselves on three ticks folded by the turn, level by level, by building the space of waves at each step and
projecting on what all motions leave alone.  No trace formula.   python3 level_by_level.py"""
import itertools
import numpy as np
H = .5; R = [np.diag([1. if b == a else -1. for b in range(3)]) for a in range(3)]; mot = [(np.eye(3), np.zeros(3), 1, None, 0), (R[0], np.array([H, H, 0]), 1, 0, 0), (R[1], np.array([0, H, H]), -1, 1, 0), (R[2], np.array([H, 0, -H]), -1, 2, 0)]
turn = (-np.eye(3), np.array([H, H, H])); mot += [(turn[0] @ r, turn[0] @ v + turn[1], e, a, 1) for r, v, e, a, _ in mot]
s = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]; k = np.kron
def waves(field, p):
    """number of waves on the orbit of the whole step p that all eight motions leave alone; field(motion) is a small matrix"""
    orbit = sorted({tuple((r.T @ np.array(p)).astype(int)) for r, *_ in mot}); idx = {q: i for i, q in enumerate(orbit)}; d = field(mot[0]).shape[0]; A = np.zeros((d * len(orbit),) * 2, complex)
    for m in mot:
        r, v = m[0], m[1]; W = np.zeros((len(orbit),) * 2, complex)
        for q in orbit: W[idx[tuple((r @ np.array(q)).astype(int))], idx[q]] = np.exp(-2j * np.pi * ((r @ np.array(q)) @ v))               # exp(2 pi i q.x) carried by x -> r x + v
        A += k(W, field(m))
    return int(round(np.trace(np.linalg.matrix_power(A / 8, 2)).real))
letters24 = lambda m: np.diag([1.] * 12 + [float(m[2])] * 12)                                                                               # twelve that do not hear the sign, twelve that do
P5 = lambda e: np.diag([1, 1, 1, e, e]).astype(float)
def even(m):                                                                                                                              # products of an even number of five letters
    e = [1, 1, 1, m[2], m[2]]; return np.diag([float(np.prod([e[i] for i in c])) for n in (0, 2, 4) for c in itertools.combinations(range(5), n)])
hand = lambda m: np.diag([1., -1.] if m[4] else [1., 1.]); spin = lambda m: np.eye(2) if m[3] is None else 1j * s[m[3]]
force = lambda m: k(letters24(m), np.diag([1., 1.] + list(np.diag(m[0])))); gravity = lambda m: (lambda v: np.diag([1., 1.] + [v[i] for i in range(3)] * 2 + [v[i] * v[j] for i in range(3) for j in range(i, 3)]))(np.diag(m[0]))
matter = lambda m: k(k(k(hand(m), k(spin(m), spin(m).conj())), m[0]), even(m))                                                             # four's hand, spin along the history, own spin, direction, letters; complex, so twice
sgn = lambda m, c: float(np.prod([m[0][i, i] for i in range(3) if c[i]])); allc = list(itertools.product((0, 1), repeat=3))
def scalars(letters, cs): return lambda m: k(letters(m), np.diag([sgn(m, c) for c in cs]))
steps = [p for p in itertools.product(range(0, 4), repeat=3) if sum(p) <= 5]; print("step      gather: force gravity | exclude: matter (with opposites) | rest"); tot = {}
for p in steps[:14]: f, g, m = waves(force, p), waves(gravity, p), 2 * waves(matter, p); tot[p] = (f, g, m); print(p, "%10d %6d | %10d | %6d" % (f, g, m, f + g - m))
# one list that is nothing for each kind: three more of 24, gravity filled up, and 67 letters more that take every sign once
one = lambda m: np.eye(1); best = ((1, 0, 0), (1, 0, 1), (1, 0, 1))                                                                      # the three found by four_kinds.py
o = {c: sum(sgn(m, c) * np.trace(gravity(m)) for m in mot) / 8 for c in allc}; gfill = [c for c in allc for _ in range(int(round(max(o.values()) - o[c])))]
def rest(p, three):
    f, g, m = tot[p] if p in tot else (waves(force, p), waves(gravity, p), 2 * waves(matter, p))
    return f + g - m + waves(scalars(letters24, three), p) + waves(scalars(one, gfill), p) + 67 * waves(scalars(one, allc), p)
r1 = [rest(p, best) for p in steps]; r2 = [rest(p, best[:2] + ((0, 0, 0),)) for p in steps]; r3 = [rest(p, best) - waves(scalars(one, allc), p) for p in steps]
print("states added:", 24 * len(best), len(gfill), 67 * 8, "; steps tried:", len(steps))
print("with them the rest at every step is nothing:", all(x == 0 for x in r1)); print("one of the three given another sign: %s, up to %d" % (all(x == 0 for x in r2), max(map(abs, r2)))); print("66 letters instead of 67: %s, up to %d" % (all(x == 0 for x in r3), max(map(abs, r3))))
