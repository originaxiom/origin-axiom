"""M186: which words can a line in our own space have round it, and what is the least that it has to carry so that it cannot be undone?   python3 one_word.py"""
import itertools
import numpy as np
import sympy as sp
L, R = np.array([[1, 1], [0, 1]]), np.array([[1, 0], [1, 1]]); hits = []; n = 0
for k in range(2, 15):
    for w in itertools.product("LR", repeat=k):
        if len(set(w)) < 2 or min(w[i:] + w[:i] for i in range(k)) != w: continue
        m = np.eye(2, dtype=int); n += 1
        for c in w: m = m @ (L if c == "L" else R)
        t = int(np.trace(m)); hits += [("".join(w), t)] if abs(2 - t) == 1 else []; hits += [("-" + "".join(w), -t)] if abs(2 + t) == 1 else []
print("1. words of adds to the one and to the other, up to 14 letters:", n, "; nothing left over when the line is put back:", hits)
tick = np.array([[1, 1], [1, 0]]); print("   the tick done twice is that word:", (tick @ tick).tolist(), "trace", np.trace(tick @ tick), "; the tick goes with it:", np.array_equal(tick @ (tick @ tick), (tick @ tick) @ tick), "and turns over:", round(np.linalg.det(tick)))
a, b = L, np.array([[1, 0], [-1, 1]]); m = a @ b; print("   the two with t = 1: trace", np.trace(m), ", nothing after six rounds:", np.array_equal(np.linalg.matrix_power(m, 6), np.eye(2, dtype=int)))
# the line as a closed plait of three strands, over and under in turn, twice; the same count from it
t = sp.symbols("t"); s1 = sp.Matrix([[-t, 1], [0, 1]]); s2 = sp.Matrix([[1, 0], [t, -t]]); B = (s1 * s2.inv())**2; al = sp.factor(sp.simplify((sp.eye(2) - B).det() * (1 - t) / (1 - t**3)))
W = sp.Matrix((tick @ tick).tolist()); print("2. plait of three strands: its polynomial", al, "; of the word:", sp.expand((W - t * sp.eye(2)).det()))
# kinds of line: every way to give each piece an element of a group, so that going round goes together at each crossing
def close(gens, mul):
    S = set(gens); fr = list(gens)
    while fr:
        fr = [z for z in {mul(x, y) for x in fr for y in gens} if z not in S]; S |= set(fr)
    return list(S)
pm = lambda p, q: tuple(p[i] for i in q); inv = lambda G, mul, e: {x: next(y for y in G if mul(x, y) == e) for x in G}
def kinds(name, gens, mul):
    G = close(gens, mul); e = next(x for x in G if all(mul(x, y) == y for y in G)); iv = inv(G, mul, e); act = lambda g, x: mul(mul(g, x), iv[g]); good = 0; used = set()
    for x in itertools.product(G, repeat=3):
        y = list(x)
        for _ in range(2):
            y[0], y[1] = act(y[0], y[1]), y[0]                                                                                         # first pair, one way
            y[1], y[2] = y[2], act(iv[y[2]], y[1])                                                                                      # second pair, the other way
        if tuple(y) == x and any(mul(p, q) != mul(q, p) for p in x for q in x): good += 1; used.add(len({act(g, x[0]) for g in G}))
    print("   %-34s %3d elements: ways with pieces that do not commute %4d %s" % (name, len(G), good, "; kinds of piece " + str(sorted(used)) if good else ""))
print("3. what keeps two pieces from passing through each other: groups by size (smaller ones all commute)")
kinds("three things exchanged", [(1, 0, 2), (0, 2, 1)], pm); kinds("the square with its mirrors", [(1, 2, 3, 0), (0, 3, 2, 1)], pm)
q8 = [tuple(map(tuple, m)) for m in (((1j, 0), (0, -1j)), ((0, 1), (-1, 0)))]; kinds("the quaternions' eight", q8, lambda x, y: tuple(tuple(sum(x[i][k] * y[k][j] for k in range(2)) for j in range(2)) for i in range(2)))
kinds("the five-corner with its mirrors", [(1, 2, 3, 4, 0), (0, 4, 3, 2, 1)], pm); kinds("the turnings of the four-corner solid", [(1, 2, 0, 3), (1, 0, 3, 2)], pm)
M = np.zeros((5, 5)); [M.__setitem__((p, i), 1) for i, p in enumerate((0, 4, 3, 2, 1))]; print("4. one mirror of the five-corner, on its five corners: signs", sorted(np.round(np.linalg.eigvalsh(M)).astype(int).tolist()), "; as a matrix its determinant is", round(np.linalg.det(M)))
