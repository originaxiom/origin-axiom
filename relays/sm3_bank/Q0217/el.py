"""sm3 (fam1-v1-unset-06), Q0217: the jets of the layers, the replay of K_6 on the points mod 729, and EL2's statements."""
import itertools
import numpy as np


def rank3(M):
    M = np.array(M, dtype=np.int64) % 3
    r = 0
    for c in range(M.shape[1] if M.ndim == 2 else 0):
        nz = np.flatnonzero(M[r:, c])
        if not len(nz):
            continue
        M[[r, r + nz[0]]] = M[[r + nz[0], r]]
        M[r] = M[r] * M[r, c] % 3
        o = M[:, c].copy()
        o[r] = 0
        M = (M - np.outer(o, M[r])) % 3
        r += 1
        if r == len(M):
            break
    return r


def jets(ch, T):
    """(constant, affine) dimensions of each layer: the combinations whose Newton coefficients mod 3 vanish in degree
    >= 1, >= 2"""
    deg = np.array([i + j for i, j in ch.nodes])
    out = []
    for j in sorted(T.basis):
        if not T.basis[j]:
            out.append((0, 0))
            continue
        V = np.array([w for _, _, _, w in T.basis[j]])
        F = np.einsum("ij,bcj->bci", ch.D, V.reshape(len(V), 24, len(ch.nodes))) % 3
        out.append(tuple(len(V) - rank3(F[:, :, deg >= d].reshape(len(V), -1)) for d in (1, 2)))
    return [a for a, _ in out], [b for _, b in out]


# ---------- the points themselves
def maps(N, planted=False):
    s = 1 if planted else -1
    return {"C": lambda t: (t[1], t[2], t[0]), "S": lambda t: (t[1], t[0], (t[0] * t[1] + s * t[2]) % N),
            "L": lambda t: (t[0], t[2], (t[0] * t[2] + s * t[1]) % N), "R": lambda t: (t[2], t[1], (t[1] * t[2] - t[0]) % N)}


def orbit(N, planted=False):
    mv = maps(N, planted)
    ix, pts = {(3, 3, 3): 0}, [(3, 3, 3)]
    for t in pts:
        for g in ("L", "R"):                       # finite, so the inverses are words in L, R
            u = mv[g](t)
            if u not in ix:
                ix[u] = len(pts)
                pts.append(u)
    return pts, ix


def perm(N, pts, ix, g, planted=False):
    f = maps(N, planted)[g] if isinstance(g, str) else g
    return np.array([ix.get(f(t), -1) for t in pts])


def replay_k6(ch, T):
    """K_6 on the points mod 729: fixes O_243 pointwise, exponent 3, commutes, rank"""
    gens = [b for _, b, _, _ in T.basis[4]]
    one = ch.one
    fix = all(not (ch.disp(g) % 81).any() for g in gens)                # 3a mod 243 is a mod 81
    exp3 = all(np.array_equal(g[g[g]], one) and not np.array_equal(g, one) for g in gens)
    comm = all(np.array_equal(a[b], b[a]) for a in gens for b in gens)
    return len(one), fix, exp3, comm, rank3([(ch.disp(g) // 81 % 3).ravel() for g in gens])


def fixed_points(k):
    N = 3 ** k
    pts, ix = orbit(N)
    mine = sorted(t for t in pts if t[0] == t[1] == t[2])
    s = 3 ** (k - 2)
    card = [tuple([3 + i * s] * 3) for i in range(3)]
    return len(pts), [t[0] for t in mine], [c[0] for c in card], [c in ix for c in card]


def apply_word(word, t, mv):
    for g, n in reversed(word):
        for _ in range(n):
            t = mv[g](t)
    return t


def fibre_span(m, planted=False):
    """the displacement of (3, 3, 3) mod 3^m by [C, b^(3^(m-4))], b = L^12, and [C, y^(3^(m-4))], y = L^4 R^4, in units
    of 3^(m-1), both commutator conventions; None where the commutator moves (3, 3, 3) at an earlier level"""
    N = 3 ** m
    f = maps(N, planted)
    s = 1 if planted else -1
    inv = {"C": lambda t: (t[2], t[0], t[1]), "L": lambda t: (t[0], (t[0] * t[1] + s * t[2]) % N, t[1]),
           "R": lambda t: ((t[1] * t[0] - t[2]) % N, t[1], t[0])}
    p = 3 ** (m - 4)
    res = []
    for w in ([("L", 12)], [("L", 4), ("R", 4)]):
        def go(t, n):
            for _ in range(n):
                t = apply_word(w, t, f)
            return t

        def back(t, n):
            for _ in range(n):
                t = apply_word([(g, c) for g, c in reversed(w)], t, inv)
            return t
        o = (3, 3, 3)
        c1 = f["C"](go(inv["C"](back(o, p)), p))            # C w C^-1 w^-1
        c2 = inv["C"](back(f["C"](go(o, p)), p))            # C^-1 w^-1 C w
        row = []
        for c in (c1, c2):
            d = [(a - b) % N for a, b in zip(c, o)]
            row.append(tuple(x // 3 ** (m - 1) for x in d) if all(x % 3 ** (m - 1) == 0 for x in d) else None)
        res.append(row)
    return res


# ---------- the map onto S_3 x Z_3
def small_group(k):
    """G_k as permutations of O_(3^k), all elements (k = 2, 3)"""
    N = 3 ** k
    pts, ix = orbit(N)
    P = {g: tuple(perm(N, pts, ix, g)) for g in ("C", "S")}
    e = tuple(range(len(pts)))
    seen, todo = {e}, [e]
    for t in todo:
        for g in P.values():
            n = tuple(g[i] for i in t)
            if n not in seen:
                seen.add(n)
                todo.append(n)
    return P, seen, pts


def comp(a, b):
    return tuple(a[i] for i in b)


def pinv(a):
    r = [0] * len(a)
    for i, j in enumerate(a):
        r[j] = i
    return tuple(r)


def generated(gens, op, e):
    seen, todo = {e}, [e]
    for t in todo:
        for g in gens:
            n = op(g, t)
            if n not in seen:
                seen.add(n)
                todo.append(n)
    return seen


def phi():
    P, G, pts = small_group(3)
    red = lambda g: all(tuple(x % 9 for x in pts[j]) == tuple(x % 9 for x in pts[i]) for i, j in enumerate(g))
    K = [g for g in G if red(g)]
    e = tuple(range(len(pts)))
    com = generated([comp(comp(k, g), comp(pinv(k), pinv(g))) for k in K for g in G], comp, e)
    # the assignment C -> ((1,2,0), 1), S -> ((1,0,2), 0): the graph generated has |G_3| elements iff it is a map
    op = lambda a, b: (comp(a[0], b[0]), comp(a[1], b[1]), (a[2] + b[2]) % 3)
    gens = [(P["C"], (1, 2, 0), 1), (P["S"], (1, 0, 2), 0)]
    graph = generated(gens, op, (e, (0, 1, 2), 0))
    image = {(b, c) for _, b, c in graph}
    kernel = [a for a, b, c in graph if b == (0, 1, 2) and c == 0]
    return dict(G3=len(G), K3=len(K), com=len(com), quotient=len(G) // len(com), graph=len(graph), image=len(image),
                kernel=len(kernel))


def null_mode():
    """W_6 on 2 (x) omega^j: the six moves L, R = S C^2, S C and their conjugates by C; ranks and eigenvalues"""
    w = np.exp(2j * np.pi / 3)
    c3 = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], float)
    s3 = np.array([[0, 1, 0], [1, 0, 0], [0, 0, 1]], float)
    B = np.array([[1, -1, 0], [1, 1, -2]]).T / np.sqrt([2, 6])
    out = {}
    for j in range(3):
        for name, c, s in (("1", np.eye(1), np.eye(1)), ("sgn", np.eye(1), -np.eye(1)), ("2", B.T @ c3 @ B, B.T @ s3 @ B)):
            C = c * w ** j
            Ci = np.linalg.inv(C)
            W = np.zeros_like(C, dtype=complex)
            for m in (s @ C @ C, s @ C):
                for n in range(3):
                    W += np.linalg.matrix_power(C, n) @ m @ np.linalg.matrix_power(Ci, n)
            ev = np.linalg.eigvals(W)
            out[(name, j)] = sorted(round(float(x.real), 9) + 0.0 for x in ev) if np.abs(ev.imag).max() < 1e-9 else list(ev)
    return out


def jv(k):
    """[J_k, V^2] = 0 on O^-: V^2 as a multiset of nine images"""
    N, t = 3 ** k, 3 ** (k - 1)
    pts, ix = orbit(N)
    neg = [p for p in pts if (p[0] * p[1] * p[2] // 27) % 3 == 2]
    s = [lambda p: ((p[1] * p[2] - p[0]) % N, p[1], p[2]), lambda p: (p[0], (p[2] * p[0] - p[1]) % N, p[2]),
         lambda p: (p[0], p[1], (p[0] * p[1] - p[2]) % N)]
    J = lambda p: tuple((x + t * pow(x // 3, -1, 3)) % N for x in p)
    good = all(J(p) in ix for p in neg) and all(f(p) in ix for p in pts for f in s)
    flips = all((np.prod([x // 3 for x in f(p)]) % 3) == 1 for p in neg for f in s)
    V2 = lambda p: sorted(f(g(p)) for f in s for g in s)
    return len(neg), good, flips, all(sorted(J(q) for q in V2(p)) == V2(J(p)) for p in neg)
