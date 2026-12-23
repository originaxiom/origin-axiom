#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0259 (fam3-v1-high-02; refiles Q0255, which this seat's note returned): the 3-steps of the Markoff
congruence tower to k = 9, the jets of the kernels, and the halving, now with a new proof for every level. This seat's own code; nothing of the producer's, its referee's or the banking
seats' was read or run. Data-free, integers only but for one 2 x 2 matrix.

    python3 relays/chat1_2026-12-23_peer_q0259/q0259_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-23_peer_q0259/q0259_check.py --control    # each plant in turn; exits 1 if all are caught

METHOD. x = 3 y divides the action by 3; an element is stored by where it sends the 36 nodes u + v <= 7 of each of the 8 corners, modulo 3^8,
with its inverse, and evaluated elsewhere by Newton's forward differences. Next to it runs its permutation of all 52,488 points
of O_729, composed from the generators' permutations and never from the nodes, so the two can be compared. The kernels are closed
as a polycyclic group: Schreier generators, conjugates by C and S, cubes and commutators are sifted until nothing is new.

THE CONDITION, written before the first run. The card holds where this seat checks it iff:
  F1. |O_(3^k)| = 8 * 9^(k-2) for k = 3..7 (listed). The nodes decide the maps: on 2000 random points, 40 random words agree with their node
      form modulo 3^8.
  F2. The ranks of K_3..K_9 are 2, 2, 3, 7, 7, 7, 12, |G_2| = 24, so |G_9| = 24 * 3^40. After the closure 3000 random words of G, cut down by the 24
      elements of G_2, all sift to the identity (a test of the closure itself).
  F3. Constant fields have dimensions 2, 2, 2, 4, 4, 4, 4, affine fields 2, 2, 3, 7, 7, 7, 10; so 2 directions at k = 9 are not affine, and these
      are of degree 2 (all third differences vanish).
  F4. On all points of O_729 the 7 elements of K_6 fix O_243 pointwise, have order 3, commute, and are independent (rank 7 from the
      displacements at all points); and every kept element's permutation equals its node form at all 52,488 points.
  F5. C -> ((1 2 0), 1), S -> ((1 0 2), 0) extends to G_3 (order 216) with image of order 18; so G_9 has abelianisation Z/6 (it is a quotient of
      Z/3 x Z/2 and maps onto both).
  F6. C fixes exactly 3 points of O_(3^k), k = 3..7; the sectors at 729 are 17498 and 17495. The walk W_6 is 0 in the representation 2 x omega.
  F7. With b = L^12 and y = L^4 R^4, the commutators of C with b^(3^(m-4)) and y^(3^(m-4)) move (3, 3, 3) by two independent vectors modulo 3 at depth
      m, for m = 4..12, each fixing it modulo 3^(m-1); without y the span has dimension 1. For m <= 9 both are in K_m.
  F8. J_k commutes with V^2 on the odd half of O_(3^k), k = 4, 5, 6.
NEW FOR Q0259 (F1 to F8 are the lines of this seat's Q0255 script, unchanged, and known to hold there):
  F9. For every kept e in K_n, n = 4..8, e^3 lies in K_(n+1) with the same displacement modulo 3 at every node. So the cube step holds for K_n, n >= 4, and
      y^3 (y = L^4 R^4) lies in K_4. At n = 3 the step is not claimed by the card; whether it fails there is printed.
  F10. The labelling. T_a = {t in (Z/9)^3 : sum (2 a_i - 3 a_j a_k) t_i = 0}. The pairs (a in O_27 as y mod 9, character of T_a of order 9) number 5184; C fixes none; and there
      is d with values in Z/3, d(C p) = d(p) + 1 and d(S p) = d(p), for all pairs, found by a search along the orbits with every edge checked.
      By hand (the step from here to all m >= 5): y = a + 3^(m-3) t modulo 3^(m-1), 2(m - 3) >= m - 1, so C and S act on the Fourier basis of the fibres
      as monomial matrices over their action on the pairs; w^d then commutes with S and shifts C's eigenvalue.
  F11. Directly, at m = 4 and 5: on the functions on O_(3^m) of sum zero over the fibres to O_(3^(m-1)), C has its three eigenvalues 192 times each, and 1728 times;
      the spectrum of W_6 on C = w equals -1/2 times that on C = 1, to 1e-9, and it is symmetric under a change of sign.
  F12. Of the 8 nontrivial characters of L_m / H_m, C moves 6 in two cycles and fixes 2; none is 1 on both commutators of F7 (m = 4..9).
REPORTED, NOT A CONDITION: the functions new at level m carry characters of L_m from every base point, not only those of L_m / H_m at (3, 3, 3). For the C-fixed ones
among them: how many are 1 on both commutators? If any, the card's sentence on C's eigenvalues does not cover them; the count of C's eigenvalues
follows in any case from |Fix(C)| = 3 at every level (F6), since the trace of C on the new functions is then 0.
Not checked: the producer's code, control, referee and seals.
BEFORE THE RUN: F9 to F12 written with the tower cut at k = 6.
AFTER THE FIRST RUN (kept as *_first_run.txt; F1 to F12 held): the control's new plant, a wrong sign in C's action on the characters, was not caught, since that
action has a labelling too. It is replaced by one that must fail. No condition and no line of the check changed.
"""
import itertools
import random
import sys

import numpy as np

K = 9


def setup(k):
    global K, M, DEG, NODES, CORN, BIN, PTS, U0, V0
    K, M, DEG = k, 3 ** (k - 1), k - 2
    NODES = [(a, b) for a in range(DEG + 1) for b in range(DEG + 1 - a)]
    CORN = list(itertools.product((1, 2), repeat=3))
    H = 3 ** (k - 2)
    BIN = np.ones((DEG + 1, H), dtype=np.int64)                              # binomials modulo 3^(k-1)
    for u in range(H):
        c = 1
        for a in range(1, DEG + 1):
            c = c * (u - a + 1) // a
            BIN[a, u] = c % M
    PTS = np.array([solve((c[0] + 3 * a) % M, (c[1] + 3 * b) % M, c[2]) for c in CORN for a, b in NODES], dtype=np.int64)
    U0, V0 = np.array([a for a, _ in NODES]), np.array([b for _, b in NODES])


def solve(y0, y1, c2):
    """y2 = c2 modulo 3 with y0^2 + y1^2 + y2^2 = 3 y0 y1 y2 modulo 3^(k-1)"""
    y0, y1, y2 = int(y0), int(y1), int(c2)
    for _ in range(K):
        f = y0 * y0 + y1 * y1 + y2 * y2 - 3 * y0 * y1 * y2
        y2 = (y2 - f * pow(2 * y2 - 3 * y0 * y1, -1, M)) % M
    return y0, y1, y2


C_ = lambda P: P[:, [1, 2, 0]]
S_ = lambda P: np.stack([P[:, 1], P[:, 0], (3 * P[:, 0] * P[:, 1] - P[:, 2]) % M], 1)


class El:
    """an element: images of the nodes, those of its inverse, and its permutation of O_729 (or None)"""
    __slots__ = ("f", "g", "p", "df", "dg")

    def __init__(s, f, g, p):
        s.f, s.g, s.p, s.df, s.dg = f, g, p, None, None

    def table(s, inv=False):
        t = s.dg if inv else s.df
        if t is None:
            A = np.zeros((8, DEG + 1, DEG + 1, 3), dtype=np.int64)
            A[:, U0, V0] = (s.g if inv else s.f).reshape(8, len(NODES), 3)
            for ax in (1, 2):                                                # Newton differences along each direction
                for r in range(1, DEG + 1):
                    if ax == 1:
                        A[:, r:] = A[:, r:] - A[:, r - 1:-1]
                    else:
                        A[:, :, r:] = A[:, :, r:] - A[:, :, r - 1:-1]
            t = A[:, U0, V0] % M
            if inv:
                s.dg = t
            else:
                s.df = t
        return t


def ev(t, P):
    """the map with difference table t at the points P"""
    c = P % 3
    k = (c[:, 0] - 1) * 4 + (c[:, 1] - 1) * 2 + (c[:, 2] - 1)
    u, v = (P[:, 0] - c[:, 0]) // 3, (P[:, 1] - c[:, 1]) // 3
    B = BIN[U0][:, u] * BIN[V0][:, v] % M                                    # nodes x points
    return np.einsum("pni,np->pi", t[k], B) % M


def mul(a, b):
    """first a, then b"""
    return El(ev(b.table(), a.f), ev(a.table(True), b.g), None if a.p is None else b.p[a.p])


inv = lambda a: El(a.g, a.f, None if a.p is None else np.argsort(a.p))


def comm(a, b):
    return mul(mul(a, b), mul(inv(a), inv(b)))


def power(a, n):
    r = None
    while n:
        if n & 1:
            r = a if r is None else mul(r, a)
        a, n = mul(a, a), n >> 1
    return r


def level(a):
    """the least k at which a moves O_(3^k); K + 1 for the identity; and the displacement modulo 3 there"""
    d = (a.f - PTS) % M
    if not d.any():
        return K + 1, None
    k = 2
    while not (d % 3 ** (k - 1)).any():                                      # y is seen modulo 3^(k-1) at level k
        k += 1
    return k, ((d // 3 ** (k - 2)) % 3).ravel()


class Tower:
    def __init__(s):
        s.layer = {k: [] for k in range(3, K + 1)}                           # (pivot, vector, element)

    def sift(s, a):
        while True:
            k, v = level(a)
            if k > K:
                return None
            if k == 2:
                raise ValueError("not in the kernel to level 2")
            for piv, w, e in s.layer[k]:
                c = int(v[piv])
                if c:
                    a = mul(a, inv(e) if c == 1 else e)
                    v = (v - c * w) % 3
            if v.any():
                piv = int(np.flatnonzero(v)[0])
                if v[piv] == 2:
                    a, v = mul(a, a), 2 * v % 3
                s.layer[k].append((piv, v, a))
                return a

    def ranks(s):
        return [len(s.layer[k]) for k in range(3, K + 1)]


def orbit(k):
    """O_(3^k) in the coordinates x, listed from (3, 3, 3) by L, R and their inverses, as codes; the orbit is that of <C, S> too"""
    N = 3 ** k
    y = np.arange(1, 3 ** (k - 1))
    y = y[y % 3 != 0]
    m = 3 ** (k - 1)
    a, b = np.meshgrid(y, y, indexing="ij")
    a, b = a.ravel(), b.ravel()
    out = []
    for c in (1, 2):                                                         # Hensel in the third coordinate
        t = np.full(len(a), c)
        for _ in range(k):
            f = (a * a + b * b + t * t - 3 * a % m * b % m * t) % m
            d = (2 * t - 3 * a * b) % 3
            t = (t - f * d) % m if k < 3 else (t - f * invmod((2 * t - 3 * a % m * b) % m, m)) % m
        out.append(np.stack([a, b, t], 1))
    P = np.concatenate(out)
    good = (P[:, 0] ** 2 + P[:, 1] ** 2 + P[:, 2] ** 2 - 3 * P[:, 0] * P[:, 1] % m * P[:, 2]) % m == 0
    return P[good], N


def invmod(a, m):
    """inverse of units modulo 3^j"""
    x = a % 3
    n = 1
    while 3 ** n < m:
        x = x * (2 - a * x) % m
        n *= 2
    return x


def reach(k):
    """the size of the orbit of (3, 3, 3) under L, R and their inverses, by a direct search"""
    m = 3 ** (k - 1)
    code = lambda p: p[:, 0] * m * m + p[:, 1] * m + p[:, 2]
    seen = np.zeros(m ** 3 if k <= 6 else 1, dtype=bool)
    P = np.array([[1, 1, 1]], dtype=np.int64)
    big = set() if k > 6 else None
    n = 0
    while len(P):
        c = code(P)
        c, i = np.unique(c, return_index=True)
        P = P[i]
        if big is None:
            new = ~seen[c]
            seen[c[new]] = True
        else:
            new = np.array([int(t) not in big for t in c])
            big.update(c[new].tolist())
        P = P[new]
        n += len(P)
        if not len(P):
            break
        x, y, z = P.T
        P = np.concatenate([np.stack(q, 1) for q in (
            (x, z, (3 * x * z - y) % m), (x, (3 * x * y - z) % m, y), (z, y, (3 * y * z - x) % m), ((3 * x * y - z) % m, y, x))])
    return n


def halving(ok):
    fixc = []
    for k in range(3, 8):
        P, _ = orbit(k)
        ok["F1"] &= len(P) == 8 * 9 ** (k - 2) == reach(k)
        fixc.append(int(((P[:, 0] == P[:, 1]) & (P[:, 1] == P[:, 2])).sum()))
    n = 8 * 9 ** 4
    w = np.exp(2j * np.pi / 3)
    c, s = np.diag([np.conj(w), 1]), np.array([[0, 1], [1, 0]])
    l, r = s @ c @ c, s @ c
    W = sum(np.linalg.matrix_power(c, j) @ (l + r) @ np.linalg.inv(np.linalg.matrix_power(c, j)) for j in range(3))
    ok["F6"] = fixc == [3] * 5 and ((n + 6) // 3, (n - 3) // 3) == (17498, 17495) and np.abs(W).max() < 1e-12
    # F5
    P3, _ = orbit(3)
    ix = {tuple(p): i for i, p in enumerate(P3.tolist())}
    pc = tuple(ix[(b, c_, a)] for a, b, c_ in P3.tolist())
    ps = tuple(ix[(b, a, (3 * a * b - c_) % 9)] for a, b, c_ in P3.tolist())
    gens = [(pc, (1, 2, 0), 1), (ps, (1, 0, 2), 0)]
    e = (tuple(range(len(P3))), (0, 1, 2), 0)
    comp = lambda p, q: tuple(q[i] for i in p)
    seen, todo = {e}, [e]
    for g in todo:
        for h in gens:
            x = (comp(g[0], h[0]), comp(g[1], h[1]), (g[2] + h[2]) % 3)
            if x not in seen:
                seen.add(x)
                todo.append(x)
    ok["F5"] = len(seen) == 216 == len({g[0] for g in seen}) and len({g[1:] for g in seen}) == 18
    # F7: the point (1, 1, 1) in y, modulo 3^(m-1), as exact integers
    inv_ = lambda word: tuple({"L": "l", "l": "L", "R": "r", "r": "R", "C": "c", "c": "C"}[t] for t in reversed(word))
    step = {"L": lambda x, y, z: (x, z, 3 * x * z - y), "l": lambda x, y, z: (x, 3 * x * y - z, y), "R": lambda x, y, z: (z, y, 3 * y * z - x),
            "r": lambda x, y, z: (3 * x * y - z, y, x), "C": lambda x, y, z: (y, z, x), "c": lambda x, y, z: (z, x, y)}

    def run(word, p, m):
        for t in word:
            p = tuple(v % m for v in step[t](*p))
        return p

    def disp(base, m, q):
        g = base * q
        a = run(("C",) + g + ("c",) + inv_(g), (1, 1, 1), 3 ** (m - 1))
        d = [(u - 1) % 3 ** (m - 1) for u in a]
        return all(t % 3 ** (m - 2) == 0 for t in d), [t // 3 ** (m - 2) for t in d]
    b, y = ("L",) * 12, ("L",) * 4 + ("R",) * 4
    good, spans = True, []
    for m in range(4, 13):
        t1, d1 = disp(b, m, 3 ** (m - 4))
        t2, d2 = disp(y, m, 3 ** (m - 4))
        rk = lambda vs: next(r for r in (0, 1, 2) if len({tuple(sum(c * v[i] for c, v in zip(cs, vs)) % 3 for i in range(3)) for cs in itertools.product(range(3), repeat=len(vs))}) == 3 ** r)
        good &= t1 and t2
        spans.append((rk([d1, d2]), rk([d1])))
    ok["F7"] = good and all(s_ == (2, 1) for s_ in spans)
    # F8
    f8 = True
    for k in (4, 5, 6):
        m = 3 ** (k - 1)
        P, _ = orbit(k)
        H = P[(P[:, 0] * P[:, 1] * P[:, 2]) % 3 == 2]
        code = lambda q: (q[:, 0] % m) * m * m + (q[:, 1] % m) * m + q[:, 2] % m
        sv = (lambda q: np.stack([(3 * q[:, 1] * q[:, 2] - q[:, 0]) % m, q[:, 1], q[:, 2]], 1), lambda q: np.stack([q[:, 0], (3 * q[:, 0] * q[:, 2] - q[:, 1]) % m, q[:, 2]], 1),
              lambda q: np.stack([q[:, 0], q[:, 1], (3 * q[:, 0] * q[:, 1] - q[:, 2]) % m], 1))
        Jm = lambda q: (q + 3 ** (k - 2) * (q % 3)) % m                      # x + 3^(k-1) (x/3)^-1: units modulo 3 are their own inverses
        a = np.sort(np.stack([code(sv[i](sv[j](Jm(H)))) for i in range(3) for j in range(3)]), 0)
        c_ = np.sort(np.stack([code(Jm(sv[i](sv[j](H)))) for i in range(3) for j in range(3)]), 0)
        on = np.isin(code(Jm(H)), code(P)).all()
        f8 &= bool((a == c_).all() and on)
    ok["F8"] = f8


def tower(k, full=True, plant=None):
    setup(k)
    rnd = random.Random(255)
    m6 = 3 ** 5
    if full:
        P6, _ = orbit(6)
        code = lambda q: q[:, 0] * m6 * m6 + q[:, 1] * m6 + q[:, 2]
        srt = np.argsort(code(P6))
        cs = code(P6)[srt]
        find = lambda q: srt[np.searchsorted(cs, code(q))]
        pC = find(P6[:, [1, 2, 0]])
        pS = find(np.stack([P6[:, 1], P6[:, 0], (3 * P6[:, 0] * P6[:, 1] - P6[:, 2]) % m6], 1))
    else:
        P6 = pC = pS = None
    Cinv = lambda P: P[:, [2, 0, 1]]
    C, S = El(C_(PTS), Cinv(PTS), pC), El(S_(PTS), S_(PTS), pS)
    if plant == "generator":                                                 # S followed by a wrong sign in the last coordinate
        S = El(S_(PTS)[:, [1, 0, 2]], S_(PTS)[:, [1, 0, 2]], pS)
    one = El(PTS.copy(), PTS.copy(), None if pC is None else np.arange(len(P6)))
    f1 = True
    for _ in range(40):                                                      # the nodes decide the map
        i = np.array([[rnd.randrange(3 ** (k - 2)), rnd.randrange(3 ** (k - 2)), rnd.randrange(8)] for _ in range(50)])
        Q = np.array([solve((CORN[c][0] + 3 * u) % M, (CORN[c][1] + 3 * v) % M, CORN[c][2]) for u, v, c in i], dtype=np.int64)
        g, q = one, Q
        for _ in range(rnd.randrange(3, 40)):
            t = rnd.random() < .5
            g = mul(g, C if t else S)
            q = C_(q) if t else S_(q)
        f1 &= bool((ev(g.table(), Q) == q).all())
    # G_2 on the corners
    cor = lambda a: tuple(((a.f % 3)[::len(NODES)] @ np.array([4, 2, 1]) - 7).tolist())
    T, todo = {cor(one): one}, [one]
    schreier = []
    for g in todo:
        for h in (C, S):
            x = mul(g, h)
            if cor(x) not in T:
                T[cor(x)] = x
                todo.append(x)
    for g in list(T.values()):
        for h in (C, S):
            x = mul(g, h)
            schreier.append(mul(x, inv(T[cor(x)])))
    tw = Tower()
    queue = schreier
    kept = []
    iC, iS = inv(C), inv(S)
    while queue:
        a = tw.sift(queue.pop())
        if a is not None:
            queue += [mul(mul(iC, a), C), mul(mul(iS, a), S), mul(mul(a, a), a)] + [comm(a, b) for b in kept]
            kept.append(a)
    sound = True
    for _ in range(3000 if full else 300):
        g = one
        for _ in range(rnd.randrange(20, 60)):
            g = mul(g, C if rnd.random() < .5 else S)
        g = mul(g, inv(T[cor(g)]))
        before = tw.ranks()
        sound &= tw.sift(g) is None and tw.ranks() == before
    return tw, len(T), f1, sound, (P6, C, S)


def jets(tw):
    """dimensions of the constant, affine and degree-2 fields in each layer"""
    out = []
    pos = {n: i for i, n in enumerate(NODES)}

    def diffs(order):
        rows = []
        for a, b in NODES:
            for i in range(order + 1):
                j = order - i
                if a + i + b + j <= DEG:
                    r = {}
                    for s in range(i + 1):
                        for t in range(j + 1):
                            c = (-1) ** (i - s + j - t) * int(np.prod(range(i - s + 1, i + 1)) // max(1, np.prod(range(1, s + 1)))) * int(
                                np.prod(range(j - t + 1, j + 1)) // max(1, np.prod(range(1, t + 1))))
                            r[pos[(a + s, b + t)]] = c % 3
                    rows.append([r.get(q, 0) for q in range(len(NODES))])
        return np.array(rows, dtype=np.int64)
    for k in range(3, K + 1):
        B = np.array([v for _, v, _ in tw.layer[k]]).reshape(-1, 8, len(NODES), 3)
        dims = []
        for order in (1, 2, 3):
            A = np.einsum("rn,bcnj->bcjr", diffs(order), B).reshape(len(B), -1) % 3
            dims.append(len(B) - rank3(A))
        out.append(tuple(dims))
    return out


def rank3(A):
    A, r = A.copy() % 3, 0
    for c in range(A.shape[1]):
        p = next((i for i in range(r, len(A)) if A[i, c]), None)
        if p is None:
            continue
        A[[r, p]] = A[[p, r]]
        A[r] = A[r] * A[r, c] % 3
        for i in range(len(A)):
            if i != r and A[i, c]:
                A[i] = (A[i] - A[i, c] * A[r]) % 3
        r += 1
        if r == len(A):
            break
    return r


def cubes(tw):
    good, bad3 = True, 0
    for n in range(3, K):
        for _, v, e in tw.layer[n]:
            k, w = level(power(e, 3))
            same = k == n + 1 and bool((w == v).all())
            if n >= 4:
                good &= same
            else:
                bad3 += not same
    return good, bad3


def labels(report=False, plant=None):
    """the potential d on the pairs (a, character of T_a of order 9)"""
    pts = [p for p in itertools.product(range(9), repeat=3) if all(x % 3 for x in p) and (sum(x * x for x in p) - 3 * p[0] * p[1] * p[2]) % 9 == 0]
    grad = lambda a: tuple((2 * a[i] - 3 * a[(i + 1) % 3] * a[(i + 2) % 3]) % 9 for i in range(3))
    plane = {a: [t for t in itertools.product(range(9), repeat=3) if sum(g * x for g, x in zip(grad(a), t)) % 9 == 0] for a in pts}
    # a character is a row c in (Z/9)^3 modulo the multiples of the gradient; named by its least representative
    name = lambda a, c: min(tuple((x + k * g) % 9 for x, g in zip(c, grad(a))) for k in range(9))
    pairs = {(a, name(a, c)) for a in pts for c in itertools.product(range(9), repeat=3)}
    order9 = {(a, c) for a, c in pairs if any(3 * sum(x * y for x, y in zip(c, t)) % 9 for t in plane[a])}
    # the maps on points and tangent vectors: C (y0,y1,y2) -> (y1,y2,y0); S -> (y1, y0, 3 y0 y1 - y2)
    cp = lambda a: (a[1], a[2], a[0])
    sp = lambda a: (a[1], a[0], (3 * a[0] * a[1] - a[2]) % 9)
    # the pushed character c' satisfies c'(dg t) = c(t): c = c' dg, so c' = c dg^-1
    cc = lambda a, c: (c[1], c[2], c[0])
    if plant == "all":                                                       # with the characters of order 1 and 3 kept, C fixes pairs, so no labelling can exist
        order9 = pairs

    def sc(a, c):                                                            # dS: s0 = t1, s1 = t0, s2 = 3 a1 t0 + 3 a0 t1 - t2, so t0 = s1, t1 = s0, t2 = 3 a1 s1 + 3 a0 s0 - s2
        return ((c[1] + 3 * a[0] * c[2]) % 9, (c[0] + 3 * a[1] * c[2]) % 9, -c[2] % 9)
    act = {p: ((cp(p[0]), name(cp(p[0]), cc(*p))), (sp(p[0]), name(sp(p[0]), sc(*p)))) for p in order9}
    closed = all(q in order9 for v in act.values() for q in v)
    fixed = sum(v[0] == p for p, v in act.items())
    d, orbits, good = {}, 0, closed
    if closed:
        for p in sorted(order9):
            if p in d:
                continue
            orbits += 1
            d[p] = 0
            todo = [p]
            for q in todo:
                for r, step in zip(act[q], (1, 0)):
                    if r not in d:
                        d[r] = (d[q] + step) % 3
                        todo.append(r)
        good = all((d[v[0]] - d[p] - 1) % 3 == 0 and d[v[1]] == d[p] for p, v in act.items())
    if report:
        print("  report: %d points modulo 9, %d pairs, %d of them fixed by C, %d orbits, labelling exists: %s" % (len(pts), len(order9), fixed, orbits, good))
    return len(pts) == 72 and len(order9) == 5184 and fixed == 0 and good


def direct(m):
    """W_6 on the functions new at level m"""
    P, _ = orbit(m)
    q = 3 ** (m - 1)
    ix = {tuple(p): i for i, p in enumerate(P.tolist())}
    n = len(P)
    pc = np.array([ix[(b, c, a)] for a, b, c in P.tolist()])
    ps = np.array([ix[(b, a, (3 * a * b - c) % q)] for a, b, c in P.tolist()])
    fib = {}
    for i, p in enumerate(P.tolist()):
        fib.setdefault(tuple(x % (q // 3) for x in p), []).append(i)
    w = np.exp(2j * np.pi / 3)
    # the new functions with C = z: for each cycle of C on fibres, an orthonormal basis of the sum-zero functions, carried round
    spec, dims = {}, []
    for z in (1, w, np.conj(w)):
        cols = []
        done = set()
        for f, mem in fib.items():
            if f in done:
                continue
            cyc = [f, (f[1], f[2], f[0]), (f[2], f[0], f[1])]
            done.update(cyc)
            X = np.zeros((n, len(mem)), complex)
            for j, i in enumerate(mem):                                      # the projection of each point's function to C = z, minus the fibre means
                k = i
                for r in range(3):
                    X[k, j] += np.conj(z) ** r / 3
                    k = pc[k]
            for g in set(cyc):
                X[fib[g]] -= X[fib[g]].mean(0)
            u, s, _ = np.linalg.svd(X[sorted({i for g in set(cyc) for i in fib[g]})], full_matrices=False)
            rk = int((s > 1e-9).sum())
            full = np.zeros((n, rk), complex)
            full[sorted({i for g in set(cyc) for i in fib[g]})] = u[:, :rk]
            cols.append(full)
        B = np.concatenate(cols, 1)
        dims.append(B.shape[1])
        c1 = lambda V: V[pc]                                                 # f -> f after C, and its powers
        c2 = lambda V: V[pc][pc]
        s1 = lambda V: V[ps]
        ident = lambda V: V
        WB = 0
        for a, b in ((ident, ident), (c1, c2), (c2, c1)):
            WB = WB + a(s1(c1(b(B)))) + a(s1(c2(b(B))))
        spec[z] = np.sort(np.linalg.eigvalsh(B.conj().T @ WB))
    want = {4: 192, 5: 1728}[m]
    e0, e1, e2 = spec[1], spec[w], spec[np.conj(w)]
    gap = max(np.abs(e1 - np.sort(-e0 / 2)).max(), np.abs(e2 - np.sort(-e0 / 2)).max()) if dims == [want] * 3 else 9.0
    sym = np.abs(e0 + e0[::-1]).max()
    print("  report: level %d: new functions by C's eigenvalue %s, largest gap to the half spectrum below 1e-9: %s, symmetric: %s, largest |W_6| %.6f" % (m, dims, gap < 1e-9, sym < 1e-9, np.abs(e0).max()))
    return dims == [want] * 3 and gap < 1e-9 and sym < 1e-9


def characters(tw, C, b, y, levels):
    good, rep = True, []
    iC = inv(C)
    for m in levels:
        L = tw.layer[m]
        if not L:
            continue

        def coords(a):
            k, v = level(a)
            if k > m:
                return np.zeros(len(L), dtype=np.int64)
            assert k == m
            out = []
            v = v.copy()
            for piv, w_, _ in L:
                c = int(v[piv])
                out.append(c)
                v = (v - c * w_) % 3
            assert not v.any()
            return np.array(out)
        A = np.array([coords(mul(mul(iC, e), C)) for _, _, e in L])          # rows: the conjugate of each basis element
        g = [coords(comm(C, power(h, 3 ** (m - 4)))) for h in (b, y)]
        D = np.array([v for _, v, _ in L]).reshape(len(L), 8, len(NODES), 3) # displacements at the nodes
        use = [i for i, (p, q) in enumerate(NODES) if p < 3 and q < 3]
        chi = {}
        for c in range(8):
            for i in use:
                for f in itertools.product(range(3), repeat=3):
                    x = tuple(((D[:, c, i] @ np.array(f)) % 3).tolist())
                    if any(x):
                        chi.setdefault(x, set()).add((c, i))
        base = [x for x, w_ in chi.items() if (0, 0) in w_]                  # the corner (1, 1, 1), node (0, 0): the point (3, 3, 3)
        mv = lambda x: tuple(((A @ np.array(x)) % 3).tolist())
        fx = [x for x in base if mv(x) == x]
        cyc = {frozenset((x, mv(x), mv(mv(x)))) for x in base if mv(x) != x}
        dead = lambda x: all(int(np.array(x) @ t) % 3 == 0 for t in g)
        good &= len(base) == 8 and len(fx) == 2 and len(cyc) == 2 and not any(dead(x) for x in base)
        allfx = [x for x in chi if mv(x) == x]
        rep.append((m, len(chi), len(allfx), sum(dead(x) for x in allfx)))
    print("  report: (level, characters on the new functions, fixed by C, of these 1 on both commutators):", rep)
    return good


RANKS, CONST, AFF = [2, 2, 3, 7, 7, 7, 12], [2, 2, 2, 4, 4, 4, 4], [2, 2, 3, 7, 7, 7, 10]


def main():
    if "--control" in sys.argv:
        got = {}
        try:
            tw, g2, f1, sound, _ = tower(6, full=False, plant="generator")
            got["a wrong generator"] = not (f1 and sound and tw.ranks() == RANKS[:4] and g2 == 24)
        except Exception as ex:
            got["a wrong generator"] = True
        tw, g2, f1, sound, _ = tower(6, full=False)
        got["one rank less asked at k = 6"] = tw.ranks() != [2, 2, 3, 6]
        drop = tw.layer[5].pop()
        got["a kept element dropped"] = tw.sift(drop[2]) is not None
        ok = {"F1": True}
        halving(ok)
        got["(the halving lines hold, unplanted)"] = all(bool(v) for v in ok.values())
        got["characters of order 1 and 3 let in"] = not labels(plant="all")
        got["(the labelling holds, unplanted)"] = labels()
        print("CONTROL: each planted fault fails its line:", all(got.values()), got)
        return 1 if all(got.values()) else 0
    ok = {"F1": True}
    halving(ok)
    tw, g2, f1, sound, (P6, C, S) = tower(9)
    ok["F1"] &= f1
    rk = tw.ranks()
    print("  report: |G_2| = %d, ranks %s, cumulative %s, |G_9| = %d" % (g2, rk, list(itertools.accumulate(rk)), 24 * 3 ** sum(rk)))
    ok["F2"] = g2 == 24 and rk == RANKS and 24 * 3 ** sum(rk) == 291783971017366291224 and sound
    j = jets(tw)
    print("  report: constant, affine, degree <= 2:", j)
    ok["F3"] = [a for a, _, _ in j] == CONST and [b for _, b, _ in j] == AFF and [c for _, _, c in j] == RANKS
    six = [e for _, _, e in tw.layer[6]]
    idp = np.arange(len(P6))
    m5 = 3 ** 4
    f4 = len(six) == 7
    disp = []
    for e in six:
        d = P6[e.p] - P6
        f4 &= not (d % m5).any() and (e.p[e.p[e.p]] == idp).all() and not (e.p == idp).all()
        disp.append(((d // m5) % 3).ravel())
    f4 &= all((a.p[b.p] == b.p[a.p]).all() for a in six for b in six) and rank3(np.array(disp)[:, ::7]) == 7
    full = np.array([solve(int(a), int(b), int(c) % 3) for a, b, c in P6], dtype=np.int64)   # lifts of the points of O_729 to modulo 3^8
    same = all((ev(e.table(), full) % 243 == P6[e.p]).all() for k in tw.layer for _, _, e in tw.layer[k])
    ok["F4"] = bool(f4 and same)
    # F7's membership: the commutators lie in K_m for m <= 9
    want = lambda p: np.stack([p[:, 0], p[:, 2], (3 * p[:, 0] * p[:, 2] - p[:, 1]) % M], 1)
    cand = (mul(mul(S, C), C), mul(mul(C, C), S), mul(S, C), mul(C, S))      # whichever order gives L and R
    Lg = next(a for a in cand if (a.f == want(PTS)).all())
    wr = lambda p: np.stack([p[:, 2], p[:, 1], (3 * p[:, 1] * p[:, 2] - p[:, 0]) % M], 1)
    Rg = next(a for a in cand if (a.f == wr(PTS)).all())
    b, y = power(Lg, 12), mul(power(Lg, 4), power(Rg, 4))
    ok["F7"] &= all(level(comm(C, power(g, 3 ** (m - 4))))[0] == m for g in (b, y) for m in range(4, 10))
    ok["F9"], bad3 = cubes(tw)
    print("  report: cubes of kept elements of K_3 whose displacement is not carried up: %d of %d" % (bad3, len(tw.layer[3])))
    ok["F10"] = labels(True)
    ok["F11"] = direct(4) and direct(5)
    ok["F12"] = characters(tw, C, b, y, range(4, 10))
    for k in sorted(ok, key=lambda t: int(t[1:])):
        print("DECISIVE: %s holds: %s" % (k, bool(ok[k])))
    print("DECISIVE: VERDICT: the card holds where this seat checks it (F1 to F12): %s" % all(bool(v) for v in ok.values()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
