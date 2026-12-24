"""sm3 (fam1-v1-unset-06), Q0255: which characters of K_m does C fix, and does the halving hold on every new fibre.

A point is (3 y0, 3 y1, 3 y2), y on f = y0^2 + y1^2 + y2^2 - 3 y0 y1 y2 = 0. The new functions at level m are those on
O_(3^m) orthogonal to the functions pulled back from O_(3^(m-1)). S and C act on y; W_6 is six words in S and C, so on
C = 1 it is 6 Q0 S Q0 and on C = omega it is -3 Q1 S Q1. If an invertible D commutes with S up to sign and carries
C = 1 to C = omega, the charged spectrum is half the neutral one.

Argument for m >= 5: the fibre of y mod 3^(m-1) over y mod 3^(m-3) is a plane over Z/9, on which every g acts affinely
(second-order terms carry 3^(2(m-3)), and 2(m-3) >= m-1), with linear part Dg mod 9. The new functions are spanned by the
characters xi of order 9 of these planes, and g permutes the lines (fibre, xi) up to phases. So D may be taken diagonal
as soon as there is d on the pairs (y mod 9, xi) with d(C.) = d + 1, d(S.) = d mod 3: a finite graph, the same for all m.
"""
import itertools
import numpy as np
from flint import nmod_mat, nmod_poly
import el

P = next(q for q in range(2 ** 30 + 1, 2 ** 31) if q % 3 == 1 and all(q % f for f in range(2, 46400)))


def fixed_characters(T, m):
    """over the points p of O_(3^m) with C p = p mod 3^(m-1), and all p: the nonzero characters h -> xi(h's move of p) of
    K_m; how many of the eight at (3, 3, 3) satisfy chi(C h C^-1) = chi(h) for all h in K_m"""
    ch = T.ch
    gens = [b for _, b, _, _ in T.basis[m - 2]]
    C, s = ch.gen["C"], 3 ** (m - 2)
    Ci = np.argsort(C)
    move = lambda g: (ch.disp(g)[:, 0] // s) % 3                       # the point 0 is (3, 3, 3)
    a = np.array([move(g) for g in gens])
    b = np.array([move(C[g[Ci]]) for g in gens])
    assert el.rank3(a) == 2
    chars = {}
    for xi in itertools.product(range(3), repeat=3):
        chars[tuple(a @ xi % 3)] = tuple(b @ xi % 3)
    del chars[(0,) * len(gens)]
    return len(chars), sum(u == v for u, v in chars.items()), el.rank3((b - a) % 3)


def graph(q, planted=False):
    """the pairs (y mod q, xi of order q on the tangent plane mod q), q = 3 or 9, and whether d exists"""
    sg = 1 if planted else -1
    ys = [y for y in itertools.product(range(q), repeat=3)
          if all(t % 3 for t in y) and (sum(t * t for t in y) - 3 * y[0] * y[1] * y[2]) % q == 0]
    grad = lambda y: [(2 * y[i] - 3 * y[(i + 1) % 3] * y[(i + 2) % 3]) % q for i in range(3)]

    def norm(y, xi):                                                  # xi modulo multiples of grad f, a unit in slot 2
        g = grad(y)
        c = xi[2] * pow(g[2], -1, q) % q
        return (y, ((xi[0] - c * g[0]) % q, (xi[1] - c * g[1]) % q))

    def C(n):                                                         # (Cy)_i = y_(i+1): xi moves the same way
        y, (a, b) = n
        return norm((y[1], y[2], y[0]), (b, 0, a))

    def S(n):                                                         # y -> (y1, y0, 3 y0 y1 - y2); xi o (DS)^-1
        y, (a, b) = n
        z = (y[1], y[0], (3 * y[0] * y[1] + sg * y[2]) % q)
        # with xi = (a, b, 0): xi(DS^-1 e) = a e_1 + b e_0
        return norm(z, (b, a, 0))
    nodes = [(y, (a, b)) for y in ys for a in range(q) for b in range(q) if a % 3 or b % 3]
    nodeset = set(nodes)
    assert all(C(n) in nodeset and S(n) in nodeset for n in nodes)
    d, comps, good = {}, 0, True
    for r in nodes:
        if r in d:
            continue
        comps += 1
        d[r] = 0
        todo = [r]
        for n in todo:
            for u, v in ((C(n), (d[n] + 1) % 3), (S(n), d[n])):
                if u not in d:
                    d[u] = v
                    todo.append(u)
                elif d[u] != v:
                    good = False
    return len(ys), len(nodes), comps, good, sum(C(n) == n for n in nodes)


def sector_polys(k):
    """the characteristic polynomials mod P of W_6 on C = 1 and C = omega, on all functions of O_(3^k)"""
    N = 3 ** k
    pts, ix = el.orbit(N)
    f = el.maps(N)
    c = np.array([ix[f["C"](t)] for t in pts])
    ci = np.argsort(c)
    mv = []
    for g in ("L", "R"):
        m = np.array([ix[f[g](t)] for t in pts])
        for _ in range(3):
            mv.append(m)
            m = c[m[ci]]
    n = np.arange(len(pts))
    rep = np.minimum(np.minimum(n, c), c[c])
    reps = n[rep == n]
    pos = np.full(len(pts), -1)
    pos[reps] = np.arange(len(reps))
    w = next(pow(a, (P - 1) // 3, P) for a in range(2, 50) if pow(a, (P - 1) // 3, P) != 1)
    free = c[reps] != reps
    out = []
    for j in (0, 1):
        ph = [1, pow(w, j, P), pow(w, 2 * j, P)]
        M = np.zeros((len(reps), len(reps)), dtype=np.int64)
        for m in mv:
            t = m[reps]
            r = rep[t]
            s = np.where(r == t, 0, np.where(c[r] == t, 1, 2))
            np.add.at(M, (np.arange(len(reps)), pos[r]), np.array(ph)[s])
        if j:
            M = M[free][:, free]
        out.append(nmod_mat((M % P).tolist(), P).charpoly())
    return out


def halved(p0, p1):
    """p0(2x) / 2^deg = p1(x) mod P"""
    n, i2 = p0.degree(), pow(2, -1, P)
    return n == p1.degree() and nmod_poly([int(p0[i]) * pow(i2, n - i, P) % P for i in range(n + 1)], P) == p1


def new_fibres(top):
    """for k = 3..top: the dimensions of the new part in the two sectors, and whether its charged spectrum is half"""
    prev, res = sector_polys(2), []
    for k in range(3, top + 1):
        cur = sector_polys(k)
        q0, r0 = divmod(cur[0], prev[0])
        q1, r1 = divmod(cur[1], prev[1])
        assert r0 == 0 and r1 == 0
        res.append((k, q0.degree(), q1.degree(), halved(q0, q1)))
        prev = cur
    return res


def all_characters(T, m):
    """Q0259: every nonzero character chi of K_m that occurs over some point of O_(3^m), as its values on a basis; which
    of them C fixes; which are among the eight at (3, 3, 3); over which points the other C-fixed ones occur; and, for
    the commutators c = [C, g], g = b_4^(3^(m-4)) and y_3^(3^(m-4)), whether chi(c) != 1 for one of them"""
    ch = T.ch
    gens = [b for _, b, _, _ in T.basis[m - 2]]
    C, S, s = ch.gen["C"], ch.gen["S"], 3 ** (m - 2)
    Ci = np.argsort(C)
    L, R = ch.mul(S, ch.mul(C, C)), ch.mul(S, C)
    n = 3 ** (m - 4)
    com = []
    for g in (ch.power(ch.power(L, 12), n), ch.power(ch.mul(ch.power(L, 4), ch.power(R, 4)), n)):
        com.append(ch.mul(ch.mul(C, g), ch.mul(Ci, np.argsort(g))))
    els = gens + [C[g[Ci]] for g in gens] + com
    D = np.array([(ch.disp(g) // s) % 3 for g in els])                 # element, coordinate, point
    assert not any((ch.disp(g) % s).any() for g in els)
    k = len(gens)
    found = {}
    for xi in itertools.product(range(3), repeat=3):
        V = np.einsum("ecp,c->ep", D, np.array(xi)) % 3
        for p in np.unique(V, axis=1, return_index=True)[1]:
            found.setdefault(tuple(V[:k, p]), tuple(V[k:, p]))
    found.pop((0,) * k)
    at0 = {tuple(D[:k, :, 0] @ xi % 3) for xi in itertools.product(range(3), repeat=3)} - {(0,) * k}
    fixed = [c for c, v in found.items() if v[:k] == c]
    other = [c for c in fixed if c not in at0]
    # the base points (mod 3^(m-1)) that C fixes: which characters occur over them
    X = ch.X % 3 ** (m - 2)
    base = np.flatnonzero((X[0] == X[1]) & (X[1] == X[2]))
    over = {tuple(D[:k, :, p] @ xi % 3) for p in base for xi in itertools.product(range(3), repeat=3)} - {(0,) * k}
    tag = {"y": 0, "n": 0}
    for c in other:
        tag["y" if any(found[c][k:]) else "n"] += 1
    return dict(rank=k, all=len(found), at0=len(at0), fixed0=len([c for c in fixed if c in at0]), other=len(other),
                shifted=all(any(found[c][k:]) for c in at0), other_shifted=tag["y"], other_not=tag["n"],
                over_fixed_points=len(over), over_not_eight=len(over - at0))
