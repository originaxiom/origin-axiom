"""The web seat's core for the tower O_{3^k}: exact permutations and a filtered 3-group. numpy only.
L(x, y, z) = (x, z, x z - y), R(x, y, z) = (z, y, y z - x), C = R^-1 o L : (x, y, z) -> (y, z, x), on the orbit of (3, 3, 3) modulo 3^k. (a o b)(x) = a(b(x)); a permutation is an array p with p[i] = the index of the image of point i."""
import numpy as np


class Tower:
    def __init__(s, k):
        s.k, s.n = k, 3 ** k
        n = s.n
        code = lambda P: (P[:, 0] * n + P[:, 1]) * n + P[:, 2]
        s.code = code
        pts = np.array([[3, 3, 3]], dtype=np.int64)
        seen, new = code(pts), pts
        while len(new):
            img = np.concatenate([s.Lm(new), s.Rm(new)])
            c, i = np.unique(code(img), return_index=True)
            keep = ~np.isin(c, seen)
            new = img[i[keep]]
            seen = np.union1d(seen, c[keep])
            pts = np.concatenate([pts, new])
        c = code(pts)
        o = np.argsort(c)
        s.pts, s.codes = pts[o], c[o]
        s.size = len(s.pts)
        s.id = np.arange(s.size, dtype=np.int32)
        s.L, s.R = s.perm(s.Lm(s.pts)), s.perm(s.Rm(s.pts))
        s.C = s.perm(s.pts[:, [1, 2, 0]])
        assert (s.o(s.R, s.C) == s.L).all()

    def Lm(s, P):
        return np.stack([P[:, 0], P[:, 2], (P[:, 0] * P[:, 2] - P[:, 1]) % s.n], 1)

    def Rm(s, P):
        return np.stack([P[:, 2], P[:, 1], (P[:, 1] * P[:, 2] - P[:, 0]) % s.n], 1)

    def perm(s, img):
        i = np.searchsorted(s.codes, s.code(img))
        assert (s.codes[i] == s.code(img)).all()
        return i.astype(np.int32)

    def index(s, p):
        return int(s.perm(np.array([p], dtype=np.int64) % s.n)[0])

    @staticmethod
    def o(*ps):
        r = ps[-1]
        for p in ps[-2::-1]:
            r = p[r]
        return r

    @staticmethod
    def inv(p):
        r = np.empty_like(p)
        r[p] = np.arange(len(p), dtype=p.dtype)
        return r

    def pw(s, p, e):
        if e < 0:
            p, e = s.inv(p), -e
        r = s.id
        while e:
            if e & 1:
                r = p[r]
            p = p[p]
            e >>= 1
        return r

    def com(s, a, b):
        """[a, b] = a o b o a^-1 o b^-1"""
        return s.o(a, b, s.inv(a), s.inv(b))

    def level(s, g):
        """the largest j with g trivial modulo 3^j"""
        d = (s.pts[g] - s.pts) % s.n
        if not d.any():
            return s.k
        lo, hi = 0, s.k                                                      # trivial at lo, not at hi: by halves
        while hi - lo > 1:
            m = (lo + hi) // 2
            if (d % 3 ** m).any():
                hi = m
            else:
                lo = m
        return lo

    def vector(s, g, j):
        """g trivial modulo 3^(j-1): its shift at level j, as a vector over F_3"""
        d = (s.pts[g] - s.pts) % s.n
        assert not (d % 3 ** (j - 1)).any()
        return ((d // 3 ** (j - 1)) % 3).astype(np.int8).ravel()


class Filtered:
    """a subgroup of the kernel of reduction modulo 3^lo, given by generators: a basis for each layer, found by sifting; closed under
    cubes, commutators and conjugation by the given elements, so its order is 3^(number of basis elements)"""

    def __init__(s, T, gens, lo, conj=(), target=None):
        s.T, s.lo = T, lo
        s.basis = []                                                         # (layer j, element, reduced vector, pivot, history)
        todo = [g for g in gens]                                             # target: the known order of a group that holds all the generators; reached, nothing is left to add
        while todo and (target is None or 3 ** len(s.basis) < target):
            g = todo.pop()
            r = s.sift(g)[0]
            j = T.level(r)
            if j == T.k:
                continue
            assert j >= lo
            v = T.vector(r, j + 1)
            p = int(np.flatnonzero(v)[0])
            if v[p] == 2:
                r = T.inv(r)
                v = T.vector(r, j + 1)
            assert v[p] == 1
            new = (j + 1, r, v, p)
            for (_, b, _, _) in s.basis:
                todo.append(T.com(r, b))
            s.basis.append(new)
            s.basis.sort(key=lambda q: q[0])
            todo.append(T.pw(r, 3))
            for c in conj:
                todo.append(T.o(c, r, T.inv(c)))
                todo.append(T.o(T.inv(c), r, c))
        s.order = 3 ** len(s.basis)

    def sift(s, g):
        """g = (product of basis powers) o remainder; the exponents in the basis' order"""
        T, exps = s.T, {}
        while True:
            j = T.level(g)
            if j == T.k:
                return g, exps
            v = T.vector(g, j + 1)
            hit = False
            for q, (l, b, _, p) in enumerate(s.basis):
                if l == j + 1 and v[p]:
                    e = int(v[p])
                    g = T.o(T.pw(b, -e), g)
                    v2 = T.vector(g, j + 1)
                    assert v2[p] == 0
                    exps[q] = (exps.get(q, 0) + e)
                    v = v2
                    hit = True
                    break
            if not hit:
                return g, exps

    def has(s, g):
        return s.T.level(s.sift(g)[0]) == s.T.k

    def layers(s):
        out = {}
        for q in s.basis:
            out[q[0]] = out.get(q[0], 0) + 1
        return out

    def elements(s):
        """all elements, one permutation per row (small groups only)"""
        E = [s.T.id]
        for (_, b, _, _) in reversed(s.basis):
            b2 = b[b]
            E = [x for e in E for x in (e, b[e], b2[e])]
        return np.array(E)


def kernel(T, j, extra=()):
    """ker(G_k -> G_j): Schreier generators over the finite group G_j, then sifting closed under conjugation by L and R"""
    small = Tower(j)
    red = small.perm(T.pts % small.n)                                       # point -> its reduction
    first = np.array([np.flatnonzero(red == i)[0] for i in range(small.size)])
    key = lambda g: red[g[first]].tobytes()
    reps, todo, gens = {key(T.id): T.id}, [T.id], []
    while todo:
        t = todo.pop()
        for g in (T.L, T.R):
            u = g[t]
            q = key(u)
            if q not in reps:
                reps[q] = u
                todo.append(u)
            else:
                gens.append(T.o(T.inv(reps[q]), u))
    return len(reps), gens
